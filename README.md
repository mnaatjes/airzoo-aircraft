# Airzoo Aircraft Engineering Documentation

Engineering reference, subsystem explanations, aerodynamic analyses, and technical schematics for aircraft and aircraft components.

## Repository Structure

```text
airzoo-aircraft/
|-- architecture/          # Internal engineering governance (Unified Process)
|   |-- README.md          # Dual-root governance contract & index
|   \-- adr/               # Immutable Architectural Decision Records (MADR 3.0)
|-- docs/                  # Operator & reader plane (Diataxis framework)
|   |-- explanation/       # Aerodynamic & subsystem theory
|   |-- how-to/            # Procedural guides & toolchain workflows
|   |-- reference/         # Aircraft specifications, component catalogs, tables
|   |-- tutorials/         # Guided onboarding & walkthroughs
|   \-- assets/generated/  # Compiled SVG, PNG, and glTF visual artifacts
|-- scripts/               # Reproducible diagram, plot, and 3D CAD generators
\-- assets/                # Raw vector (SVG) and parametric CAD sources
```

## Visual & Engineering Toolchain

Governed by [ADR-0001](architecture/adr/0001_two_tier_visual_toolchain_and_repo_layout.md):

1. **Core Tier:** Markdown, Mermaid (high-level flows), D2 (subsystem architectures), and Python `scripts/` (`matplotlib`, `schemdraw`, `aerosandbox`) compiling vector assets to `docs/assets/generated/`.
2. **Geometry Tier:** OpenVSP (parametric 3-views and aerodynamics) and CadQuery (parametric 3D mechanical components) outputting SVG projections and glTF/PNG renders via `scripts/`.

## Governance

* Reader-facing technical documentation resides strictly under `docs/` following the Diataxis framework.
* Architectural decisions and engineering specifications reside strictly under `architecture/`. See [architecture/README.md](architecture/README.md) for invariants.
