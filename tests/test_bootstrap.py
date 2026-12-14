"""Deliberate defects run against copied records and isolated reports."""

import shutil
from pathlib import Path
from typing import Any

import pytest

from lowrider4.records import (
    BASELINE,
    BRIEF,
    CAPABILITY,
    baseline_errors,
    capability_errors,
    documentation_errors,
    requirement_errors,
)
from lowrider4.regression import (
    BOOTSTRAP_REQUIREMENTS,
    REQUIRED_CASES,
    REQUIRED_CHECKS,
    evidence_errors,
    junit_cases,
    pytest_errors,
)

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def candidate(tmp_path: Path) -> Path:
    for record in (
        BRIEF,
        BASELINE,
        CAPABILITY,
        Path("requirements/r01.toml"),
        Path("baselines/README.md"),
    ):
        (tmp_path / record).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / record, tmp_path / record)
    return tmp_path


def change(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def test_original_brief_change(candidate: Path) -> None:
    change(candidate / BRIEF, "24. Initial delivery", "24. Delivery")
    assert requirement_errors(candidate) == ["Original R01 brief SHA-256 changed."]


def test_removed_requirement(candidate: Path) -> None:
    register = candidate / "requirements/r01.toml"
    register.write_text(register.read_text().split('\n[[section]]\nid = "R01-24"')[0])
    assert requirement_errors(candidate) == [
        "Requirement identifiers differ from R01. Missing: R01-24."
    ]


def test_missing_inventory_subsystem(candidate: Path) -> None:
    baseline = candidate / BASELINE
    baseline.write_text(
        baseline.read_text().split('\n[[subsystems]]\nid = "print-manufacture"')[0]
    )
    assert baseline_errors(candidate) == [
        "R01 inventory subsystem set differs from the required inventory."
    ]


def test_false_physical_pass(candidate: Path) -> None:
    change(
        candidate / BASELINE,
        'id = "frame-and-gantry"\nstatus = "BLOCKED"',
        'id = "frame-and-gantry"\nstatus = "PASS"',
    )
    assert baseline_errors(candidate) == [
        "frame-and-gantry has an unsupported physical pass claim."
    ]


def test_release_with_no_qualification(candidate: Path) -> None:
    change(
        candidate / CAPABILITY,
        "release_authorised = false",
        "release_authorised = true",
    )
    assert capability_errors(candidate) == [
        "Manufacturing release remains blocked without qualification evidence."
    ]


def test_unverified_envelope(candidate: Path) -> None:
    manifest = candidate / CAPABILITY
    with manifest.open("a", encoding="utf-8") as output:
        output.write("\n[envelope_mm]\nx = 700\ny = 1500\n")
    assert capability_errors(candidate) == [
        "Unqualified capability fields must be absent."
    ]


def test_unknown_inventory_evidence(candidate: Path) -> None:
    change(candidate / BASELINE, 'evidence = ["E-R01-01"', 'evidence = ["E-R01-99"')
    assert baseline_errors(candidate) == [
        "frame-and-gantry cites an unknown evidence identifier: E-R01-99"
    ]


def test_missing_evidence_link(tmp_path: Path) -> None:
    (tmp_path / "trial.md").write_text("[Measured result](missing.csv)")
    assert documentation_errors(tmp_path, ["trial.md"]) == [
        "trial.md has an invalid local link: missing.csv"
    ]


@pytest.fixture
def bootstrap_report() -> tuple[dict[str, Any], dict[str, Any]]:
    snapshot = {
        "commit": "candidate",
        "tree": "tree",
        "clean": True,
        "source_sha256": {"source": "digest"},
    }
    checks: list[dict[str, Any]] = [
        {"name": name, "status": "PASS"} for name in sorted(REQUIRED_CHECKS)
    ]
    results = next(check for check in checks if check["name"] == "pytest")
    results["cases"] = [
        {"name": f"tests.test_bootstrap::{name}", "status": "PASS"}
        for name in sorted(REQUIRED_CASES)
    ]
    report = {
        **snapshot,
        "schema_version": 1,
        "scope": "R01 repository bootstrap",
        "result": "PASS",
        "requirements": BOOTSTRAP_REQUIREMENTS,
        "physical_qualification": "BLOCKED",
        "checks": checks,
    }
    assert evidence_errors(report, snapshot) == []
    return report, snapshot


@pytest.mark.parametrize("key", ["commit", "tree", "source_sha256"])
def test_stale_bootstrap_report(
    bootstrap_report: tuple[dict[str, Any], dict[str, Any]], key: str
) -> None:
    report, snapshot = bootstrap_report
    snapshot[key] = "different"
    assert evidence_errors(report, snapshot) == [
        "Bootstrap evidence is stale or source hashes changed."
    ]


def test_dirty_bootstrap_report(
    bootstrap_report: tuple[dict[str, Any], dict[str, Any]],
) -> None:
    report, snapshot = bootstrap_report
    snapshot["clean"] = False
    assert evidence_errors(report, snapshot) == [
        "Bootstrap evidence must come from a clean worktree that remains clean."
    ]


def test_weakened_bootstrap_report(
    bootstrap_report: tuple[dict[str, Any], dict[str, Any]],
) -> None:
    report, snapshot = bootstrap_report
    report["checks"] = [
        item for item in report["checks"] if item["name"] != "Capability hold"
    ]
    assert evidence_errors(report, snapshot) == [
        "Mandatory bootstrap check results are missing or duplicated."
    ]


def test_empty_pytest_evidence(tmp_path: Path) -> None:
    junit = tmp_path / "pytest.xml"
    junit.write_text('<testsuites><testsuite tests="0" /></testsuites>')
    assert pytest_errors(junit_cases(junit)) == ["No pytest cases produced evidence."]


def test_report_missing_mandatory_case(
    bootstrap_report: tuple[dict[str, Any], dict[str, Any]],
) -> None:
    report, snapshot = bootstrap_report
    results = next(item for item in report["checks"] if item["name"] == "pytest")
    results["cases"] = [
        case
        for case in results["cases"]
        if not case["name"].endswith("::test_false_physical_pass")
    ]
    assert evidence_errors(report, snapshot) == [
        "Mandatory pytest case test_false_physical_pass is missing."
    ]


def test_report_claiming_qualification(
    bootstrap_report: tuple[dict[str, Any], dict[str, Any]],
) -> None:
    report, snapshot = bootstrap_report
    report["physical_qualification"] = "PASS"
    assert evidence_errors(report, snapshot) == [
        "Bootstrap evidence cannot certify physical qualification."
    ]


def test_skipped_pytest_evidence(tmp_path: Path) -> None:
    junit = tmp_path / "pytest.xml"
    junit.write_text(
        '<testsuite tests="1" skipped="1"><testcase classname="example" name="case">'
        '<skipped message="missing evidence" /></testcase></testsuite>'
    )
    assert pytest_errors(junit_cases(junit)) == [
        "Mandatory pytest case example::case returned NOT RUN."
    ]
