# Hellbench Mod Template

Minimal Minecraft Forge 1.20.1 project targeting Java 17. Project identity is recorded in `hellbench.yml`; Gradle build versions are in `gradle.properties`.

The Gradle Wrapper distribution is configured for Gradle 8.1.1. This source template currently includes the wrapper configuration; the standard wrapper launch scripts and wrapper JAR must be supplied before this template can build standalone.

After the wrapper is complete, use `./gradlew build` (Windows: `gradlew.bat build`). The runtime JAR is written to `build/libs/`.
