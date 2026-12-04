# Airzoo Aircraft Engineering Documentation

Engineering reference, subsystem explanations, aerodynamic analyses, and technical schematics for aircraft and aircraft components.

## Repository Structure

```text
airzoo-aircraft/
|-- aircraft/              # Aircraft content, research, bibliography, registry & visuals
|   |-- registry.json      # Machine-readable registry (read natively by viewer/)
|   |-- bibliography.md    # Primary manuals, NASA/NACA reports, books & museum sources
|   |-- research/          # Research notes & engineering background
|   |-- planes/            # Specific aircraft profiles (e.g., B-25, SR-71, F-106, P-38)
|   |-- systems/           # Engine & subsystem deep-dives (e.g., J58, F110-GE-400)
|   |-- concepts/          # Cross-aircraft theory & comparisons (e.g., controls, physics)
|   \-- visuals/           # Presentation-agnostic compiled SVGs & 3D (.glb) models
|-- data/                  # Raw inputs read by scripts (specs, airfoils, D2/Inkscape)
|-- scripts/               # Validation & visual generation scripts
|-- viewer/                # Decoupled zero-build 3D browser viewer (<model-viewer>)
|-- docs/                  # System & toolchain usage guide ONLY (strict Diataxis)
|   |-- tutorials/         # Step-by-step lessons for using this repository
|   |-- how-to/            # Task recipes (e.g., adding a new aircraft spec)
|   |-- reference/         # CLI flags, YAML spec fields & tool options
|   \-- explanation/       # How the validation & rendering pipeline works
\-- architecture/          # Internal engineering governance (Unified Process)
    |-- README.md          # Governance contract & index
    |-- adr/               # Architectural Decision Records (MADR 3.0)
    \-- use-cases/         # RUP Sea-Level Use-Case Specifications
```

## Visual & Engineering Toolchain

Governed by [ADR-0001](architecture/adr/0001_two_tier_visual_toolchain_and_repo_layout.md):

1. **Core Tier (Day-One 2D):** Markdown, Mermaid, D2, Python `scripts/` (`matplotlib`, `aerosandbox`), and Inkscape layered SVGs compiling `.svg` visuals from `data/` into `aircraft/visuals/`.
2. **Geometry Tier (Optional Phase 2):** OpenVSP (parametric 3-views and 3D airframes) and CadQuery (parametric 3D mechanical parts) reading `data/specs/` and outputting `.svg` projections and `.glb` 3D meshes to `aircraft/visuals/`.

## Governance

* `aircraft/` holds all aircraft facts, research, citations, `registry.json`, and presentation-agnostic finished visuals (`aircraft/visuals/`).
* `viewer/` is a decoupled presentation layer—assets in `aircraft/visuals/` use open formats (`.svg`, `.glb`) usable by Markdown, `viewer/`, or any future renderer.
* `docs/` strictly follows the Diataxis framework for **system and toolchain usage only** (no aircraft facts or research).
* `architecture/` holds internal repository design decisions and use-case specs. See [architecture/README.md](architecture/README.md).
