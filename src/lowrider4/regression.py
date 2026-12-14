"""Run offline bootstrap checks and retain evidence for the checked tree."""

import json
import os
import platform
import subprocess
import sys
import tempfile
from collections.abc import Callable
from datetime import UTC, datetime
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any
from xml.etree import ElementTree

from .records import (
    baseline_errors,
    capability_errors,
    documentation_errors,
    requirement_errors,
    sha256,
)

BOOTSTRAP_REQUIREMENTS = [
    "R01-02",
    "R01-04",
    "R01-05",
    "R01-16",
    "R01-17",
    "R01-18",
    "R01-21",
]
REQUIRED_CHECKS = {
    "Environment",
    "Requirements",
    "R01 inventory",
    "Capability hold",
    "Documentation links",
    "Ruff lint",
    "Ruff format",
    "mypy",
    "pytest",
    "Worktree",
}
REQUIRED_CASES = {
    "test_original_brief_change",
    "test_removed_requirement",
    "test_missing_inventory_subsystem",
    "test_false_physical_pass",
    "test_release_with_no_qualification",
    "test_unverified_envelope",
    "test_unknown_inventory_evidence",
    "test_missing_evidence_link",
    "test_stale_bootstrap_report[commit]",
    "test_stale_bootstrap_report[tree]",
    "test_stale_bootstrap_report[source_sha256]",
    "test_dirty_bootstrap_report",
    "test_weakened_bootstrap_report",
    "test_empty_pytest_evidence",
    "test_skipped_pytest_evidence",
}
REPORT = Path("reports/bootstrap.json")
LIMITATION = (
    "Commissioning, controller compatibility, CAD/CAM verification and physical manufacturing "
    "qualification require separate evidence and owner acceptance."
)


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(root), *args],
        text=True,
        encoding="utf-8",
        errors="surrogateescape",
    ).rstrip("\n")


def run_local(
    root: Path, *args: str, env: dict[str, str] | None = None
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        cwd=root,
        check=False,
        text=True,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env=env,
        timeout=120,
    )


def environment_errors(root: Path) -> list[str]:
    errors = []
    expected = (root / ".python-version").read_text(encoding="utf-8").strip()
    if (
        platform.python_implementation() != "CPython"
        or platform.python_version() != expected
    ):
        errors.append(
            f"Expected CPython {expected}, found {platform.python_implementation()} {platform.python_version()}."
        )
    if Path(sys.prefix).resolve() != (root / ".venv").resolve():
        errors.append("Run with the project interpreter at .venv/bin/python.")
    return errors


def runtime_versions(root: Path) -> dict[str, str]:
    versions = {
        "Python": f"{platform.python_implementation()} {platform.python_version()}",
        "OS": platform.platform(),
        "Git": git(root, "--version"),
    }
    for package in ("pytest", "ruff", "mypy"):
        try:
            versions[package] = version(package)
        except PackageNotFoundError:
            versions[package] = "missing"
    return versions


def snapshot(root: Path) -> dict[str, Any]:
    sources: dict[str, str | None] = {}
    for name in git(root, "ls-files", "-z").split("\0"):
        if not name:
            continue
        path = root / name
        if path.is_symlink():
            sources[name] = sha256(os.fsencode(os.readlink(path)))
        else:
            sources[name] = sha256(path.read_bytes()) if path.is_file() else None
    tagged = git(root, "ls-files", "-v", "-z").split("\0")
    masked = any(entry and (entry[0] == "S" or entry[0].islower()) for entry in tagged)
    return {
        "commit": git(root, "rev-parse", "HEAD"),
        "tree": git(root, "rev-parse", "HEAD^{tree}"),
        "clean": not masked
        and not git(root, "status", "--porcelain=v1", "--untracked-files=all"),
        "source_sha256": sources,
    }


def check(name: str, errors: list[str], log: str = "") -> dict[str, Any]:
    return {
        "name": name,
        "status": "FAIL" if errors else "PASS",
        "errors": errors,
        "log": log,
    }


def record_check(name: str, verify: Callable[[], list[str]]) -> dict[str, Any]:
    try:
        return check(name, verify())
    except (OSError, ValueError) as error:
        return check(name, [str(error)])


def command_check(
    root: Path, name: str, *args: str, env: dict[str, str] | None = None
) -> dict[str, Any]:
    try:
        result = run_local(root, sys.executable, "-m", *args, env=env)
    except (OSError, subprocess.TimeoutExpired) as error:
        return check(name, [str(error)])
    errors = (
        [f"{name} exited with code {result.returncode}."] if result.returncode else []
    )
    return check(name, errors, result.stdout.strip())


def junit_cases(path: Path) -> list[dict[str, str]]:
    cases = []
    for case in ElementTree.parse(path).iter("testcase"):
        if case.find("failure") is not None or case.find("error") is not None:
            status = "FAIL"
        elif case.find("skipped") is not None:
            status = "NOT RUN"
        else:
            status = "PASS"
        cases.append(
            {"name": f"{case.get('classname')}::{case.get('name')}", "status": status}
        )
    return cases


def pytest_errors(cases: list[dict[str, str]]) -> list[str]:
    if not cases:
        return ["No pytest cases produced evidence."]
    errors = [
        f"Mandatory pytest case {case['name']} returned {case['status']}."
        for case in cases
        if case["status"] != "PASS"
    ]
    if errors:
        return errors
    present = {
        case["name"].split("::", 1)[1]
        for case in cases
        if case["name"].startswith("tests.test_bootstrap::")
    }
    return [
        f"Mandatory pytest case {name} is missing."
        for name in sorted(REQUIRED_CASES - present)
    ]


def pytest_check(root: Path) -> dict[str, Any]:
    env = {
        name: value
        for name, value in os.environ.items()
        if not name.startswith("PYTEST_")
    }
    env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
    with tempfile.TemporaryDirectory(prefix="lowrider4-") as temp:
        junit = Path(temp) / "pytest.xml"
        result = command_check(
            root, "pytest", "pytest", "-q", "tests", f"--junitxml={junit}", env=env
        )
        try:
            cases = junit_cases(junit)
        except (OSError, ElementTree.ParseError):
            cases = []
    return {
        **check("pytest", result["errors"] + pytest_errors(cases), result["log"]),
        "cases": cases,
    }


def run_regression(root: Path, *, require_clean: bool) -> dict[str, Any]:
    before = snapshot(root)
    docs = git(
        root, "ls-files", "--cached", "--others", "--exclude-standard", "-z"
    ).split("\0")
    checks = [
        record_check("Environment", lambda: environment_errors(root)),
        record_check("Requirements", lambda: requirement_errors(root)),
        record_check("R01 inventory", lambda: baseline_errors(root)),
        record_check("Capability hold", lambda: capability_errors(root)),
        record_check("Documentation links", lambda: documentation_errors(root, docs)),
        command_check(root, "Ruff lint", "ruff", "check", "src", "tests"),
        command_check(root, "Ruff format", "ruff", "format", "--check", "src", "tests"),
        command_check(root, "mypy", "mypy"),
        pytest_check(root),
    ]
    after = snapshot(root)
    worktree_errors = []
    if before != after:
        worktree_errors.append("Source snapshot changed during regression.")
    if require_clean and not after["clean"]:
        worktree_errors.append("An exact-commit run requires a clean worktree.")
    checks.append(check("Worktree", worktree_errors))
    return {
        "schema_version": 1,
        "scope": "R01 repository bootstrap",
        "time_utc": datetime.now(UTC).isoformat(),
        **after,
        "runtime": runtime_versions(root),
        "requirements": BOOTSTRAP_REQUIREMENTS,
        "checks": checks,
        "result": "PASS"
        if all(item["status"] == "PASS" for item in checks)
        else "FAIL",
        "physical_qualification": "BLOCKED",
        "limitations": [LIMITATION],
    }


def write_report(root: Path, report: dict[str, Any]) -> Path:
    path = root / REPORT
    path.parent.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    ) as output:
        temporary = Path(output.name)
        try:
            json.dump(report, output, indent=2, sort_keys=True)
            output.write("\n")
            output.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
    return path


def evidence_errors(report: dict[str, Any], current: dict[str, Any]) -> list[str]:
    if (
        report.get("schema_version") != 1
        or report.get("scope") != "R01 repository bootstrap"
    ):
        return ["Unexpected bootstrap evidence schema or scope."]
    if report.get("physical_qualification") != "BLOCKED":
        return ["Bootstrap evidence cannot certify physical qualification."]
    if report.get("requirements") != BOOTSTRAP_REQUIREMENTS:
        return ["Bootstrap requirement coverage is missing or changed."]
    if report.get("clean") is not True or current.get("clean") is not True:
        return [
            "Bootstrap evidence must come from a clean worktree that remains clean."
        ]
    if any(
        report.get(key) != current[key] for key in ("commit", "tree", "source_sha256")
    ):
        return ["Bootstrap evidence is stale or source hashes changed."]
    checks = report.get("checks")
    if not isinstance(checks, list) or not all(
        isinstance(item, dict) for item in checks
    ):
        return ["Mandatory bootstrap check results are missing."]
    names = [item.get("name") for item in checks]
    if len(names) != len(REQUIRED_CHECKS) or any(
        names.count(name) != 1 for name in REQUIRED_CHECKS
    ):
        return ["Mandatory bootstrap check results are missing or duplicated."]
    if report.get("result") != "PASS" or any(
        item.get("status") != "PASS" for item in checks
    ):
        return ["Mandatory bootstrap checks must all pass."]
    cases = next(item.get("cases") for item in checks if item.get("name") == "pytest")
    if not isinstance(cases, list) or not all(
        isinstance(item, dict)
        and isinstance(item.get("name"), str)
        and isinstance(item.get("status"), str)
        for item in cases
    ):
        return ["Pytest case evidence is missing or invalid."]
    return pytest_errors(cases)
