"""Command-line entry point for Hellbench."""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
from pathlib import Path

from hellbench.config import CONFIG_NAME, ConfigError, load_config


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hellbench",
        description="Create and manage Minecraft Java mod projects.",
    )
    parser.add_argument("--version", action="version", version="%(prog)s 0.1.0.dev0")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser("validate", help="validate hellbench.yml")
    validate_parser.add_argument("--project", type=Path, default=Path.cwd(), help="mod project root")

    doctor_parser = subparsers.add_parser("doctor", help="check local toolchain and project setup")
    doctor_parser.add_argument("--project", type=Path, default=Path.cwd(), help="mod project root")
    return parser


def _doctor(project: Path) -> int:
    failures = 0

    def report(label: str, state: str, detail: str) -> None:
        nonlocal failures
        print(f"[{state}] {label}: {detail}")
        if state == "FAIL":
            failures += 1

    java_home = os.environ.get("JAVA_HOME")
    java_from_home = Path(java_home) / "bin" / ("java.exe" if os.name == "nt" else "java") if java_home else None
    java = str(java_from_home) if java_from_home and java_from_home.is_file() else shutil.which("java")
    if java is None:
        report("Java", "FAIL", "not found on PATH; install a 64-bit JDK 17")
    else:
        try:
            result = subprocess.run(
                [java, "-version"], capture_output=True, text=True, timeout=10, check=False
            )
            version_output = result.stderr or result.stdout
            match = re.search(r'version "(?:1\.)?(\d+)', version_output)
            if result.returncode != 0 or match is None:
                report("Java", "FAIL", "could not read version; install a 64-bit JDK 17")
            elif int(match.group(1)) != 17:
                report("Java", "FAIL", f"found Java {match.group(1)}; this MVP requires JDK 17")
            else:
                report("Java", "PASS", "JDK 17 found")
        except (OSError, subprocess.TimeoutExpired) as exc:
            report("Java", "FAIL", f"could not run java -version: {exc}")

    project = project.resolve()
    config_path = project / CONFIG_NAME
    if config_path.is_file():
        try:
            config = load_config(config_path)
        except ConfigError as exc:
            report("Project config", "FAIL", str(exc).replace("\n", " | "))
        else:
            report("Project config", "PASS", f"{config['mod_id']} ({config['minecraft']}, {config['loader']})")
    else:
        report("Project config", "WARN", f"{config_path} not found; run from a mod project to check it")

    wrappers = ("gradlew", "gradlew.bat")
    found_wrappers = [name for name in wrappers if (project / name).is_file()]
    wrapper_jar = project / "gradle" / "wrapper" / "gradle-wrapper.jar"
    if found_wrappers and wrapper_jar.is_file():
        report("Gradle Wrapper", "PASS", "found " + " and ".join(found_wrappers) + " and gradle/wrapper/gradle-wrapper.jar")
    elif found_wrappers:
        report("Gradle Wrapper", "FAIL", "launch scripts found but gradle/wrapper/gradle-wrapper.jar is missing")
    else:
        report("Gradle Wrapper", "WARN", f"not found in {project}; project build check skipped")

    print("Doctor found blocking issue(s)." if failures else "Doctor checks complete.")
    return 1 if failures else 0


def main() -> int:
    args = build_parser().parse_args()
    if args.command == "validate":
        config_path = args.project / CONFIG_NAME
        try:
            config = load_config(config_path)
        except ConfigError as exc:
            print(f"Configuration invalid:\n{exc}")
            return 1
        print(f"Configuration valid: {config_path}")
        print(f"Mod: {config['name']} ({config['mod_id']})")
        return 0
    if args.command == "doctor":
        return _doctor(args.project)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
