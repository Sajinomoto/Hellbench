# Hellbench CLI

Python command-line package for Hellbench. The MVP supports Minecraft 1.20.1 with Forge and JDK 17. The project template is in `templates/forge-1.20.1/`.

## Requirements

- Python 3.10 or newer
- A 64-bit JDK 17 for Forge projects
- Gradle Wrapper files in the mod project for Gradle builds

## Install for development

From this directory, create and activate a virtual environment, then install the package in editable mode:

```sh
python -m venv .venv
# Linux/macOS
. .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e .
hellbench --help
```

For an isolated CLI install with pipx, once the package is available from a package index:

```sh
pipx install hellbench
```

## Commands

Check the current project's config and local prerequisites:

```sh
hellbench doctor
```

Check a specific project:

```sh
hellbench doctor --project /path/to/mod
hellbench validate --project /path/to/mod
```

`doctor` reports whether Java 17 is available, validates `hellbench.yml` when present, and checks for Gradle Wrapper launch scripts. It does not install tools or modify the project. `validate` checks only the Hellbench config.

## Build a Forge project

Use the mod project's wrapper directly so the build remains independent of Hellbench:

```sh
# Linux/macOS
./gradlew build
# Windows
gradlew.bat build
```

The generated runtime JAR is normally placed in `build/libs/`. The current template has the wrapper distribution configuration, but not the wrapper launch scripts or wrapper JAR yet, so it is not independently buildable until those standard wrapper files are supplied.

## IDE setup

Open/import the generated mod folder as a Gradle project in IntelliJ IDEA or Eclipse. Set the project JDK to 17 and allow Gradle to sync the project. Forge's official setup guide documents IDE run configuration generation and supported tasks.
