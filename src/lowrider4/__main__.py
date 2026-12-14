"""Command-line entry point for the LowRider 4 checkout."""

import argparse
import json
import shutil
import subprocess
from pathlib import Path

from .records import BASELINE, CAPABILITY, read_toml
from .regression import (
    LIMITATION,
    REPORT,
    environment_errors,
    evidence_errors,
    git,
    run_local,
    run_regression,
    runtime_versions,
    snapshot,
    write_report,
)


def doctor(root: Path) -> int:
    errors = environment_errors(root)
    for tool, identity in runtime_versions(root).items():
        print(f"{tool}: {identity}")
        if identity == "missing":
            errors.append(f"Locked tool {tool} is missing. Run scripts/setup.sh.")
    if shutil.which("uv"):
        print(run_local(root, "uv", "--version").stdout.strip())
    if shutil.which("flatpak"):
        installed = run_local(
            root, "flatpak", "list", "--app", "--columns=application,version"
        )
        freecad_version = next(
            (
                row.split("\t", 1)[1]
                for row in installed.stdout.splitlines()
                if row.startswith("org.freecad.FreeCAD\t")
            ),
            "unavailable",
        )
        print(f"FreeCAD host: {freecad_version}")
    for error in errors:
        print(f"FAIL  {error}")
    return int(bool(errors))


def status(root: Path) -> int:
    baseline = read_toml(root / BASELINE)
    capability = read_toml(root / CAPABILITY)
    print(f"{baseline['revision']} as-built inventory: {baseline['status']}")
    for subsystem in baseline["subsystems"]:
        print(f"  {subsystem['status']}  {subsystem['id']}")
    print(f"Manufacturing: {capability['status']}")
    for blocker in capability["blockers"]:
        print(f"  {blocker}")
    return 0


def release_check(root: Path) -> int:
    try:
        evidence = json.loads((root / REPORT).read_text(encoding="utf-8"))
        if not isinstance(evidence, dict):
            raise ValueError("Bootstrap report must contain a JSON object.")
        errors = evidence_errors(evidence, snapshot(root))
    except (OSError, ValueError) as exc:
        errors = [f"Bootstrap evidence unavailable: {exc}"]
    for error in errors:
        print(f"BLOCKED  {error}")
    if not errors:
        print("PASS  Bootstrap evidence matches the current clean commit.")
    print(f"BLOCKED  {LIMITATION}")
    return 2


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor", help="inspect the local toolchain")
    commands.add_parser("status", help="show R01 baseline and manufacturing status")
    regression = commands.add_parser(
        "regression", help="run offline bootstrap regression"
    )
    regression.add_argument(
        "--require-clean", action="store_true", help="require a clean Git commit"
    )
    commands.add_parser(
        "release-check", help="show bootstrap evidence freshness and release blockers"
    )
    args = parser.parse_args()

    try:
        root = Path(git(Path.cwd(), "rev-parse", "--show-toplevel")).resolve()
        if args.command == "doctor":
            return doctor(root)
        if args.command == "status":
            return status(root)
        if args.command == "release-check":
            return release_check(root)
        report = run_regression(root, require_clean=args.require_clean)
        path = write_report(root, report)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"FAIL  {exc}")
        return 1

    for item in report["checks"]:
        print(f"{item['status']:<8} {item['name']}")
        for error in item["errors"]:
            print(f"         {error}")
        if item["status"] == "FAIL" and item["log"]:
            print(item["log"])
    print(f"{report['result']}  {path.relative_to(root)}")
    return int(report["result"] != "PASS")


if __name__ == "__main__":
    raise SystemExit(main())
