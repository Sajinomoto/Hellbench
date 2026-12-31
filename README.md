# Hellbench

Hellbench is a toolkit for building and maintaining Minecraft Java mods with a clear, repeatable workflow. It provides project templates, generators, validation, development shortcuts, and release packaging while keeping each generated mod a standard Java and Forge project that works with the official Gradle toolchain and common IDEs.

The initial target is Minecraft 1.20.1 with Forge and Java 17. The Hellbench command-line interface is planned in Python and will work alongside each mod project's Gradle Wrapper rather than replacing it. Optional integrations and libraries can be added per project feature.

## Repository layout

- `Lab/framework/` — Hellbench CLI, templates, and framework tooling.
- `Lab/projects/` — workspace for separately versioned mod repositories.
- `Lab/examples/` — example projects and generator fixtures.
- `Products/` — built release artifacts, organized by mod and version.

Hellbench is currently in its initial planning and repository setup stage.
