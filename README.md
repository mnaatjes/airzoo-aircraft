# Airzoo Aircraft Engineering Documentation

Engineering reference, subsystem explanations, aerodynamic analyses, and technical schematics for aircraft and aircraft components.

## Repository Structure

```text
airzoo-aircraft/
|-- aircraft/              # Aircraft articles, research, bibliography, registry & visuals
|   |-- registry.yaml      # Master list of tracked aircraft & components
|   |-- bibliography.md    # Primary manuals, NASA reports, books & museum sources
|   |-- research/          # Research notes & engineering background
|   |-- catalog/           # Finished aircraft & component Markdown articles
|   \-- visuals/           # Compiled SVG, PNG, and 3D (.glb/.stl) visual outputs
|-- data/                  # Raw inputs read by scripts (specs, airfoils, CAD, D2)
|-- scripts/               # Validation & visual generation scripts
|-- viewer/                # Decoupled zero-build 3D browser viewer (<model-viewer>)
|-- docs/                  # System & toolchain usage guide ONLY (strict Diataxis)
|   |-- tutorials/         # Step-by-step lessons for using this repository
|   |-- how-to/            # Task recipes (e.g., adding a new aircraft spec)
|   |-- reference/         # CLI flags, YAML spec fields & tool options
|   \-- explanation/       # How the validation & rendering pipeline works
\-- architecture/          # Internal engineering governance (Unified Process)
    |-- README.md          # Governance contract & index
    \-- adr/               # Architectural Decision Records (MADR 3.0)
```

## Visual & Engineering Toolchain

Governed by [ADR-0001](architecture/adr/0001_two_tier_visual_toolchain_and_repo_layout.md):

1. **Core Tier:** Markdown, Mermaid (high-level flows), D2 (subsystem architectures), and Python `scripts/` (`matplotlib`, `schemdraw`, `aerosandbox`) compiling vector visuals from `data/` into `aircraft/visuals/`.
2. **Geometry Tier:** OpenVSP (parametric 3-views and aerodynamics) and CadQuery (parametric 3D mechanical components) reading `data/specs/` and outputting SVG projections, PNG renders, and standard `.glb`/`.stl` meshes to `aircraft/visuals/`.

## Governance

* `aircraft/` holds all aircraft facts, research, citations, registry entries, and presentation-agnostic finished visuals (`aircraft/visuals/`).
* `viewer/` is a decoupled presentation layer—assets in `aircraft/visuals/` use open formats (`.svg`, `.png`, `.glb`, `.stl`) usable by Markdown, `viewer/`, or any future renderer.
* `docs/` strictly follows the Diataxis framework for **system and toolchain usage only** (no aircraft facts or research).
* `architecture/` holds internal repository design decisions. See [architecture/README.md](architecture/README.md).
