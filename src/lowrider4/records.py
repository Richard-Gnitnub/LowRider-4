"""Validate the public R01 bootstrap records."""

import hashlib
import re
import tomllib
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlsplit

BRIEF = Path("requirements/R01-master-brief.md")
BRIEF_SHA256 = "fc9595b6154b86d151e78cdae24655ee942c5b9ba07a265b22260558eb8d698a"
BASELINE = Path("baselines/r01.toml")
CAPABILITY = Path("manufacturing/capability.toml")
INVENTORY_IDS = {
    "frame-and-gantry",
    "motion",
    "controller-and-power",
    "endstops-and-probe",
    "router-and-tooling",
    "table-and-workholding",
    "dust-and-cable-management",
    "print-manufacture",
}
UNQUALIFIED_FIELDS = {
    "qualified_materials",
    "qualified_cutters",
    "qualified_parameters",
    "qualified_operations",
    "workholding_constraints",
    "evidence",
}
LINK = re.compile(r"!?\[[^\]\n]*\]\((<[^>\n]+>|[^()\s]+)\)")


def read_toml(path: Path) -> dict[str, Any]:
    with path.open("rb") as source:
        return tomllib.load(source)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rows(value: object) -> list[dict[str, Any]]:
    if (
        not isinstance(value, list)
        or not value
        or not all(isinstance(row, dict) for row in value)
    ):
        raise ValueError("Expected a non-empty list of tables.")
    return value


def nonempty_strings(value: object) -> bool:
    return (
        isinstance(value, list)
        and bool(value)
        and all(isinstance(item, str) and bool(item.strip()) for item in value)
    )


def requirement_errors(root: Path) -> list[str]:
    source = (root / BRIEF).read_bytes()
    if sha256(source) != BRIEF_SHA256:
        return ["Original R01 brief SHA-256 changed."]
    register = read_toml(root / "requirements/r01.toml")
    if (
        register.get("schema_version"),
        register.get("revision"),
        register.get("source"),
    ) != (
        1,
        "R01",
        BRIEF.as_posix(),
    ):
        return [
            "Requirement register must reference the original R01 brief with schema 1."
        ]

    titles = {
        f"R01-{int(number):02d}": title
        for number, title in re.findall(
            r"^## (\d+)\. (.+)$", source.decode(), re.MULTILINE
        )
    }
    sections = rows(register.get("section"))
    order = [row.get("id") for row in sections]
    if order != list(titles):
        missing = [identifier for identifier in titles if identifier not in order]
        return [
            f"Requirement identifiers differ from R01. Missing: {', '.join(missing) or 'none'}."
        ]

    errors = []
    for section in sections:
        identifier = section["id"]
        if section.get("title") != titles[identifier]:
            errors.append(f"{identifier} title differs from the original brief.")
        if section.get("bootstrap_coverage") not in (
            "implemented",
            "partial",
            "planned",
        ):
            errors.append(f"{identifier} has invalid bootstrap coverage.")
        if (
            not isinstance(section.get("acceptance"), str)
            or not section["acceptance"].strip()
        ):
            errors.append(f"{identifier} has no acceptance criteria.")
        paths = section.get("paths")
        if isinstance(paths, list) and nonempty_strings(paths):
            for path in paths:
                if Path(path).is_absolute() or not (
                    root / path
                ).resolve().is_relative_to(root):
                    errors.append(
                        f"{identifier} trace path escapes the repository: {path}"
                    )
                elif not (root / path).exists():
                    errors.append(f"{identifier} trace path is missing: {path}")
        else:
            errors.append(f"{identifier} has no trace paths.")
    return errors


def baseline_errors(root: Path) -> list[str]:
    baseline = read_toml(root / BASELINE)
    if baseline.get("schema_version") != 1 or baseline.get("revision") != "R01":
        return ["Expected R01 baseline schema 1."]
    if (
        baseline.get("status") != "BLOCKED"
        or baseline.get("as_built_verified") is not False
    ):
        return ["The bootstrap cannot assert a verified as-built baseline."]
    subsystems = rows(baseline.get("subsystems"))
    identifiers = [row.get("id") for row in subsystems]
    if len(identifiers) != len(INVENTORY_IDS) or any(
        identifiers.count(identifier) != 1 for identifier in INVENTORY_IDS
    ):
        return ["R01 inventory subsystem set differs from the required inventory."]
    evidence_register = (root / "baselines/README.md").read_text(encoding="utf-8")
    evidence_ids = set(
        re.findall(r"^\| (E-R01-\d+) \|", evidence_register, re.MULTILINE)
    )
    errors = []
    for subsystem in subsystems:
        identifier = subsystem["id"]
        if subsystem.get("status") != "BLOCKED":
            errors.append(f"{identifier} has an unsupported physical pass claim.")
        record = subsystem.get("record")
        if not isinstance(record, str) or not record.strip():
            errors.append(f"{identifier} lacks a recorded finding.")
        evidence = subsystem.get("evidence")
        if not isinstance(evidence, list) or not nonempty_strings(evidence):
            errors.append(f"{identifier} lacks evidence identifiers.")
        else:
            for reference in evidence:
                if reference not in evidence_ids:
                    errors.append(
                        f"{identifier} cites an unknown evidence identifier: {reference}"
                    )
        if not nonempty_strings(subsystem.get("needed")):
            errors.append(f"{identifier} lacks outstanding verification criteria.")
    return errors


def capability_errors(root: Path) -> list[str]:
    capability = read_toml(root / CAPABILITY)
    if (
        capability.get("schema_version"),
        capability.get("machine_revision"),
        capability.get("units"),
    ) != (
        1,
        "R01",
        "mm",
    ):
        return ["Expected R01 capability schema 1 in mm."]
    if (
        capability.get("status") != "BLOCKED"
        or capability.get("release_authorised") is not False
    ):
        return ["Manufacturing release remains blocked without qualification evidence."]
    expected = {
        "schema_version",
        "machine_revision",
        "units",
        "status",
        "release_authorised",
        "calibration_status",
        "blockers",
        *UNQUALIFIED_FIELDS,
    }
    if capability.keys() - expected:
        return ["Unqualified capability fields must be absent."]
    if capability.get("calibration_status") != "NOT RUN":
        return ["The bootstrap cannot assert a completed calibration."]
    if any(capability.get(field) != [] for field in UNQUALIFIED_FIELDS):
        return ["Unqualified capability lists must be present and empty."]
    return (
        []
        if nonempty_strings(capability.get("blockers"))
        else ["Capability blockers are missing."]
    )


def documentation_errors(root: Path, paths: list[str]) -> list[str]:
    errors = []
    for name in paths:
        path = Path(name)
        if path.suffix != ".md" or path == BRIEF or not (root / path).is_file():
            continue
        for match in LINK.finditer((root / path).read_text(encoding="utf-8")):
            target = urlsplit(match[1].strip("<>"))
            if target.scheme or not target.path:
                continue
            linked = (root / path.parent / unquote(target.path)).resolve()
            if not linked.is_relative_to(root) or not linked.exists():
                errors.append(f"{name} has an invalid local link: {match[1]}")
    return errors
