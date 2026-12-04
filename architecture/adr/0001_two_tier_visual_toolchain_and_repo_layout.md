---
title: "ADR-0001: Two-Tier Visual Engineering Toolchain and Repository Layout"
status: "proposed"
decision_makers: ["@mnaatjes"]
tags: ["adr", "toolchain", "visualization", "documentation", "repository-layout", "provenance"]
supersedes: []
created_at: "2026-12-03"
last_updated_at: "2026-12-04"
---

# ADR-0001: Two-Tier Visual Engineering Toolchain and Repository Layout

## 1. Context and Problem Statement

`airzoo-aircraft` documents aircraft engineering concepts, subsystem architectures, aerodynamic theory, and mechanical component designs primarily in Markdown. While inline Mermaid diagrams adequately represent high-level logical flows and state machines, Mermaid lacks coordinate precision, standardized electrical/hydraulic engineering symbology, quantitative plotting capabilities, and 3D geometric fidelity required to accurately illustrate airfoils, structural assemblies, and full aircraft configurations.

The repository requires a version-controllable, reproducible visual toolchain, browser-accessible rendering pipeline, auditable parametric data model, and directory taxonomy that supports both lightweight text-driven diagrams and accurate 2D/3D aerospace geometry without creating unmaintainable binary bloat or breaking native Markdown rendering.

## 2. Decision Drivers

* **Engineering Accuracy & Traceability:** Visuals must faithfully represent aerodynamic profiles, quantitative envelopes ($C_L/\alpha$ polars, $V\text{-}n$ diagrams), electrical/hydraulic schematics, and 3D aircraft/component geometry backed by cited, version-controlled engineering specifications.
* **Reproducibility & Git Diffability:** Diagram sources, parametric specifications, and geometry scripts must be text-based and stored in version control so changes can be reviewed, validated, regenerated, and audited deterministically.
* **Browser & Native Markdown Compatibility:** Compiled 2D artifacts (SVG, PNG) must render cleanly in standard GitHub Markdown, while 3D artifacts (glTF/GLB, STL) must be viewable directly in modern web browsers without proprietary desktop CAD viewers.
* **Incremental Adoption:** Contributors should be able to author documentation immediately with lightweight CLI tools before installing heavier 3D CAD/geometry dependencies.
* **Unified Process & Diataxis Governance:** Repository structure must separate system/toolchain documentation (`docs/`, strict Diataxis—zero aircraft facts or research), domain aircraft content (`aircraft/`), raw inputs (`data/`), and internal repository governance (`architecture/`).

## 3. Considered Options

1. **Mermaid-Only Markdown:** Rely exclusively on inline Mermaid diagrams and manually sourced external raster images.
2. **Manual GUI CAD & Vector Illustration Only:** Author all diagrams and aircraft drawings manually in GUI tools (Inkscape, Blender, FreeCAD) and commit binary/SVG exports without scripted generation or tracked parameter provenance.
3. **Two-Tier Scripted Visual Pipeline + Tracked Parametric Data + 5-Folder Domain/System Layout:** Adopt a Core Tier (Markdown, Mermaid, D2, Python `matplotlib`/`schemdraw`/`aerosandbox`) and Geometry Tier (OpenVSP + CadQuery) driven by citation-backed YAML specs in `data/specs/`, outputting browser-ready visuals into `aircraft/visuals/`, with `aircraft/` holding all aircraft content/research/bibliography/registry, `docs/` strictly holding system/toolchain Diataxis guides, and `architecture/` holding UP governance records.

## 4. Decision Outcome

**Chosen Option:** Option 3 — **Two-Tier Scripted Visual Pipeline + Tracked Parametric Data + 5-Folder Domain/System Layout**.

### 4.1 Adopted Architecture

1. **Core Tier (Lightweight, 100% CLI-Reproducible):**
   * **Markdown + Mermaid:** High-level conceptual flows, sequence diagrams, and state transitions inline in documentation.
   * **D2 (Terrastruct):** Complex subsystem architectures (avionics bus topologies, fuel/hydraulic routing, layered system blocks) compiled to deterministic SVG.
   * **Python `scripts/` (`matplotlib`, `schemdraw`, `aerosandbox`):** Quantitative aerodynamic/performance plots, electrical/control schematics, and airfoil analyses compiled deterministically into `aircraft/visuals/`.
2. **Geometry Tier (Accurate 3D & Cutaways):**
   * **OpenVSP:** Parametric full-aircraft geometry (airfoils, fuselages, nacelles, control surfaces) exporting orthographic 3-views (`EXPORT_SVG`), aerodynamic cross-sections, and 3D meshes (`EXPORT_GLTF`, `EXPORT_OBJ`, `EXPORT_STL`) via scripted Python workflows.
   * **CadQuery:** Code-first parametric B-Rep mechanical CAD for aircraft components (wing ribs, spars, actuators, turbine blades, landing gear linkages) outputting hidden-line-removed SVG technical projections (`exportType='SVG'`), STEP archival solids, and binary glTF (`.glb`) / PNG renders via `scripts/`.
3. **Rendering & Browser Viewing Contract:**
   * **Static 2D Projections (GitHub & Any Browser):** Compiled `.svg` orthographic views and `.png` shaded/cutaway renders (via headless Blender `bpy` or PyVista/VTK) in `aircraft/visuals/` embed natively in GitHub Markdown and every web browser.
   * **Interactive 3D in Browser (`.glb` / `.gltf`):** Compact binary glTF (`.glb`) exports in `aircraft/visuals/models/` render interactively in any modern browser via WebGL using `<model-viewer>` (orbit, zoom, annotations, lighting) served through GitHub Pages (MkDocs Material or Quarto) or a local static HTTP server (`python3 -m http.server`).
   * **GitHub Native 3D Preview (`.stl`):** Optional `.stl` exports committed under `aircraft/visuals/models/` enable zero-setup interactive 3D inspection directly inside the GitHub repository UI.
4. **Parametric Specification & Provenance Tracking (`data/specs/`):**
   * **Decoupled Data Manifests:** Hardcoding aircraft or component dimensions inside Python scripts is prohibited. Every OpenVSP and CadQuery script must ingest a version-controlled YAML manifest under `data/specs/<aircraft-or-part>.yaml` and reference tracked airfoil `.dat` coordinate files under `data/airfoils/`.
   * **Required Geometry Inputs:**
     * *OpenVSP (Outer Mold Line & Aerodynamics):* Primary reference geometry (wingspan $b$, length, height, $S_{\text{ref}}$, MAC $\bar{c}$, taper $\lambda$, sweep $\Lambda_{c/4}$, dihedral $\Gamma$, incidence/twist), exact airfoil designations or UIUC/NASA `.dat` coordinates, fuselage/nacelle longitudinal station tables, control-surface hinge-line fractions/deflection limits, and aircraft datum/CG stations.
     * *CadQuery (Internal Structure & Mechanical Components):* Explicit unit declarations (`mm` or `in`—never implicitly mixed), spar web/cap profiles, rib pitch, skin gauges, actuator bore/stroke, fastener/lug geometry, kinematic joint axes/states, and section-cut plane definitions.
   * **Mandatory Citations & Fidelity Tiers:** Every spec manifest must declare a `sources` block referencing primary authorities recorded in `aircraft/bibliography.md` (FAA Type Certificate Data Sheets, NASA Technical Reports, Pilot's Operating Handbooks, Flight/Maintenance Manuals, or Air Zoo museum measurements) and tag parameters with an explicit fidelity tier:
     * `verified`: Directly sourced from primary engineering documentation or physical measurement.
     * `derived`: Mathematically computed from verified parameters (e.g., $AR = b^2 / S_{\text{ref}}$).
     * `estimated`: Scaled from 3-views or representative engineering geometry for conceptual illustration.
   * **Automated Pre-Render Validation:** A JSON Schema (`data/specs/schema.json`) enforced by `scripts/validate_specs.py` must verify unit consistency, required source citations, and geometric sanity constraints before any Geometry Tier render executes.
5. **Repository Layout (5 Single-Purpose Top-Level Folders):**
   * Local development path follows Homelab Systems Lifecycle convention: `~/src/github.com/mnaatjes/airzoo-aircraft/`.
   * `aircraft/`: All domain aircraft content—master registry (`aircraft/registry.yaml`), primary bibliography (`aircraft/bibliography.md`), research notes (`aircraft/research/`), finished aircraft & component Markdown articles (`aircraft/catalog/`), and compiled output visuals (`aircraft/visuals/`).
   * `data/`: Raw parametric inputs consumed by scripts (`data/specs/`, `data/airfoils/`, `data/diagrams/`, `data/cad/`).
   * `scripts/`: Reproducible validation (`validate_specs.py`) and visual generation scripts (`diagrams/`, `plots/`, `openvsp/`, `cadquery/`) transforming `data/` into `aircraft/visuals/`.
   * `docs/`: Strictly system and toolchain user documentation following the four-quadrant Diataxis framework (`tutorials/`, `how-to/`, `reference/`, `explanation/`). **Invariant:** `docs/` must NEVER contain aircraft facts, research notes, or aircraft catalog entries.
   * `architecture/`: Internal Unified Process governance plane (`architecture/adr/`, etc.).

### 4.2 Full Directory Topology

```text
airzoo-aircraft/
|-- .gitignore                                # Python, CAD/3D cache, OS & editor ignores
|-- README.md                                 # Top-level repository overview & toolchain guide
|-- pyproject.toml                            # Python environment & Core/Geometry dependencies
|-- aircraft/                                 # Domain Content: Aircraft Knowledge & Finished Visuals
|   |-- registry.yaml                         # Master registry of tracked aircraft & components
|   |-- bibliography.md                       # Primary manuals, NASA reports, books & museum sources
|   |-- research/                             # Research notes & engineering background
|   |-- catalog/                              # Finished aircraft & component Markdown articles
|   \-- visuals/                              # Deterministic compiled visual outputs
|       |-- diagrams/                         # Compiled D2 & Schemdraw SVGs
|       |-- plots/                            # Compiled Matplotlib & AeroSandbox SVGs
|       |-- projections/                      # OpenVSP & CadQuery 2D orthographic SVGs
|       |-- renders/                          # Shaded & cutaway PNGs (Blender/PyVista)
|       \-- models/                           # Browser-ready 3D meshes (.glb, .stl)
|-- data/                                     # Raw Authoritative Inputs (Read by Scripts)
|   |-- specs/                                # Single-source-of-truth YAML manifests
|   |   |-- schema.json                       # JSON Schema enforcing units, citations & fidelity
|   |   \-- <aircraft-or-part>.yaml           # Citation-backed dimensions & lofting tables
|   |-- airfoils/                             # Tracked UIUC / NASA airfoil coordinate files (.dat)
|   |-- diagrams/                             # Raw D2 (.d2) and manual SVG sources
|   \-- cad/                                  # Archival CAD source files (.vsp3, .step)
|-- scripts/                                  # Reproducible Validation & Rendering Pipeline
|   |-- validate_specs.py                     # Pre-render schema, unit & citation validator
|   |-- diagrams/                             # D2 & Schemdraw schematic generators
|   |-- plots/                                # Matplotlib & AeroSandbox plot generators
|   |-- openvsp/                              # OpenVSP parametric 3-view & mesh generators
|   \-- cadquery/                             # CadQuery parametric component & cutaway generators
|-- docs/                                     # System & Toolchain Guide ONLY (Strict Diataxis)
|   |-- tutorials/                            # Step-by-step lessons for using this repository
|   |-- how-to/                               # Task recipes (e.g., adding an aircraft spec)
|   |-- reference/                            # Script CLI flags, YAML spec fields & tool options
|   \-- explanation/                          # How the validation & rendering pipeline works
\-- architecture/                             # Maintainer / Engineering Plane (Unified Process)
    |-- README.md                             # Dual-root governance contract & discipline index
    |-- adr/                                  # Immutable Architectural Decision Records (MADR 3.0)
    |   |-- README.md                         # MADR 3.0 contract & sequential decision index
    |   \-- 0001_two_tier_visual_toolchain_and_repo_layout.md
    |-- designs/                              # Software Design Documents (IEEE 1016, on demand)
    |-- use-cases/                            # RUP Use-Case Specifications (on demand)
    |-- rfcs/                                 # Collaborative Engineering RFCs (on demand)
    |-- risk/                                 # Boehm Master Risk Register (on demand)
    \-- api/                                  # OpenAPI / AsyncAPI Contracts (on demand)
```

### 4.3 Positive Consequences

* Every top-level folder has one clear purpose and unique name—eliminating `assets/` vs. `docs/assets/` ambiguity.
* Strict Diataxis boundary keeps `docs/` purely focused on operating the repository and toolchain, while `aircraft/` cleanly houses all domain research, citations, registry entries, articles, and finished visuals.
* Unidirectional data flow (`data/` → `scripts/` → `aircraft/visuals/` → `aircraft/catalog/`) makes provenance and regeneration obvious.
* Explicit `verified` / `derived` / `estimated` fidelity tags prevent estimated conceptual geometry from being mistaken for primary engineering tolerances.
* Compiled SVG/PNG outputs render natively on GitHub, while `.glb` exports enable interactive browser-based 3D inspection via `<model-viewer>` without requiring desktop CAD software.

### 4.4 Negative Consequences

* Contributors working on Geometry Tier assets must install additional native dependencies (OpenVSP, CadQuery/OCCT, and optionally headless Blender or PyVista).
* Authoring and validating citation-backed YAML manifests (`data/specs/`) adds upfront rigor before rendering new aircraft or components.
* Storing generated SVG/PNG/GLB artifacts under `aircraft/visuals/` requires discipline (or CI verification) to keep generated outputs synchronized with `scripts/` and `data/specs/` sources.
* Supporting interactive browser `.glb` inspection requires a lightweight static site or GitHub Pages layer (e.g., MkDocs Material or Quarto) configured to serve `aircraft/`.

## 5. Validation & Touchpoints

* **Repository Root:** `~/src/github.com/mnaatjes/airzoo-aircraft/` initialized on `main` and synced to `https://github.com/mnaatjes/airzoo-aircraft`.
* **Governance Plane:** `architecture/README.md` and `architecture/adr/README.md` enforce MADR 3.0 and boundary invariants.
* **Future Implementation Touchpoints:**
  * Provision `aircraft/{research,catalog,visuals/{diagrams,plots,projections,renders,models}}/`, `aircraft/registry.yaml`, and `aircraft/bibliography.md`.
  * Provision `data/{specs,airfoils,diagrams,cad}/`, `data/specs/schema.json`, and `scripts/validate_specs.py` to enforce unit, citation, and fidelity-tier invariants prior to rendering.
  * Provision `docs/{tutorials,how-to,reference,explanation}/` strictly for repository and toolchain documentation.
  * Add Python environment manifest (`pyproject.toml`) and generator scripts under `scripts/` for Core Tier (`matplotlib`, `schemdraw`, `aerosandbox`, D2) and Geometry Tier (`OpenVSP`, `CadQuery`) outputs into `aircraft/visuals/`.
