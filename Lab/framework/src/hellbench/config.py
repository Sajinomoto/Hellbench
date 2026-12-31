"""Load and validate Hellbench project configuration."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

CONFIG_NAME = "hellbench.yml"
REQUIRED_FIELDS = {
    "schema_version",
    "mod_id",
    "name",
    "base_package",
    "version",
    "minecraft",
    "loader",
}
ALLOWED_FIELDS = REQUIRED_FIELDS
_MOD_ID = re.compile(r"^[a-z][a-z0-9_]{0,63}$")
_PACKAGE = re.compile(r"^[A-Za-z_$][A-Za-z\d_$]*(?:\.[A-Za-z_$][A-Za-z\d_$]*)*$")
_SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$"
)


class ConfigError(ValueError):
    """A configuration file could not be loaded or validated."""


def load_config(path: Path) -> dict[str, Any]:
    try:
        import yaml
    except ImportError as exc:
        raise ConfigError("PyYAML is missing; install Hellbench with its declared dependencies") from exc

    try:
        with path.open("r", encoding="utf-8") as stream:
            data = yaml.safe_load(stream)
    except OSError as exc:
        raise ConfigError(f"{path}: cannot read configuration: {exc}") from exc
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        location = f"line {mark.line + 1}, column {mark.column + 1}: " if mark else ""
        raise ConfigError(f"{path}: invalid YAML at {location}{exc}") from exc

    errors = validate_config(data)
    if errors:
        raise ConfigError("\n".join(f"{path}: {error}" for error in errors))
    return data


def validate_config(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["document must be a YAML mapping"]

    for key in sorted(REQUIRED_FIELDS - data.keys()):
        errors.append(f"{key}: required field is missing")
    for key in sorted(data.keys() - ALLOWED_FIELDS):
        errors.append(f"{key}: unknown field")

    if "schema_version" in data:
        value = data["schema_version"]
        if isinstance(value, bool) or not isinstance(value, int):
            errors.append("schema_version: must be an integer")
        elif value != 1:
            errors.append("schema_version: supported value is 1")

    for key in ("mod_id", "name", "base_package", "version", "minecraft", "loader"):
        if key in data and not isinstance(data[key], str):
            errors.append(f"{key}: must be a string")

    if isinstance(data.get("mod_id"), str) and not _MOD_ID.fullmatch(data["mod_id"]):
        errors.append("mod_id: use 1–64 lowercase letters, digits, or underscores; start with a letter")
    if isinstance(data.get("name"), str) and not data["name"].strip():
        errors.append("name: must not be empty")
    if isinstance(data.get("base_package"), str) and not _PACKAGE.fullmatch(data["base_package"]):
        errors.append("base_package: must be a dot-separated Java package name")
    if isinstance(data.get("version"), str) and not _SEMVER.fullmatch(data["version"]):
        errors.append("version: must follow semantic versioning (major.minor.patch)")
    if isinstance(data.get("minecraft"), str) and data["minecraft"] != "1.20.1":
        errors.append("minecraft: MVP supports only 1.20.1")
    if isinstance(data.get("loader"), str) and data["loader"] != "forge":
        errors.append("loader: MVP supports only forge")

    return errors
