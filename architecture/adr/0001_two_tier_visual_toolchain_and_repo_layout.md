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
3. **Use-Case-Driven Two-Tier Visual Pipeline + Tracked Parametric Data + 6-Folder Decoupled Layout:** Adopt a Core Tier (Markdown, Mermaid, D2, Python `matplotlib`/`aerosandbox`, and Inkscape layered SVG) for immediate 2D diagrams, cutaways, and plots, paired with an optional Phase-2 Geometry Tier (OpenVSP + CadQuery) driven by citation-backed YAML specs in `data/specs/`, outputting presentation-agnostic `.svg` and `.glb` visuals into `aircraft/visuals/`, consumed by Markdown articles (`aircraft/{planes,systems,concepts}/`) and a zero-build browser 3D viewer (`viewer/`).

## 4. Decision Outcome

**Chosen Option:** Option 3 — **Use-Case-Driven Two-Tier Visual Pipeline + Tracked Parametric Data + 6-Folder Decoupled Layout**.

### 4.1 Adopted Architecture

1. **Core Tier (Day-One, Lightweight 2D Vector Pipeline):**
   * **Markdown + Mermaid:** High-level conceptual flows, stage sequences, and regime transitions inline in Markdown.
   * **D2 (Terrastruct):** Subsystem architectures (propulsion stage maps, airflow/fuel paths, layered functional blocks) compiled to deterministic `.svg`.
   * **Python `scripts/` (`matplotlib`, `aerosandbox`):** Quantitative aerodynamic plots (pressure coefficient $C_p$, drag-divergence curves, airfoil sections, flight envelopes) compiled deterministically to `.svg`.
   * **Inkscape / Layered SVG Annotation (`data/diagrams/`):** Precision 2D engineering illustrations—engine cutaways (J58, F110 afterburner), annotated transonic shockwave overlays (F-106, P-38), and side-by-side control-surface diagrams (wing-warping, ailerons vs. tailerons vs. elevators)—stored as clean, diffable `.svg`.
2. **Geometry Tier (Optional Phase 2 — Parametric 3D & 2D Projections):**
   * **OpenVSP:** Parametric full-aircraft geometry (airfoils, fuselages, nacelles, control surfaces) exporting orthographic 3-views (`EXPORT_SVG`) and compact 3D meshes (`EXPORT_GLTF` → `.glb`) via scripted Python workflows.
   * **CadQuery:** Code-first parametric B-Rep mechanical CAD for aircraft components (wing ribs, spars, afterburner stages, actuators, control-surface linkages) outputting hidden-line-removed `.svg` technical projections and `.glb` 3D models via `scripts/`.
3. **Supported Rendering Outputs (2D SVG & 3D Modeling):**

| Category | Rendering Type | Primary Tool(s) | Output Format | Target Folder | Use-Case Examples |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **2D Diagrams** | Conceptual flows & state transitions | Mermaid (inline) | Markdown / SVG | Inline in `aircraft/` | J58 subsonic vs. Mach 3 mode switching |
| **2D Schematics** | Subsystem & engine stage block diagrams | D2 | `.svg` | `aircraft/visuals/diagrams/` | F110-GE-400 afterburner stages; J58 bleed-bypass flow |
| **2D Plots** | Aerodynamic & performance charts ($C_p$, $C_D$ vs. Mach, airfoil polars) | Matplotlib, AeroSandbox | `.svg` | `aircraft/visuals/plots/` | P-38 compressibility drag rise; airfoil pressure profiles |
| **2D Annotated Illustrations** | Cutaways, shockwave overlays & control-surface comparisons | Inkscape / Layered SVG | `.svg` | `aircraft/visuals/illustrations/` | F-106 transonic shockwaves; wing-warping vs. ailerons vs. tailerons |
| **2D Engineering Projections** | Dimensioned orthographic 3-views & hidden-line CAD cross-sections | OpenVSP, CadQuery | `.svg` | `aircraft/visuals/projections/` | B-25 3-view layout; F-106 area-ruled waist profile |
| **3D Airframe Models** | Interactive full-aircraft outer mold line meshes | OpenVSP | `.glb` | `aircraft/visuals/models/` | Spin/zoom F-106 delta wing & waisting in `viewer/` |
| **3D Component Models** | Interactive mechanical parts & cutaway sub-assemblies | CadQuery | `.glb` | `aircraft/visuals/models/` | Inspect J58 inlet spike or F110 variable nozzle in `viewer/` |

4. **Decoupled Presentation & Multi-Consumer Asset Contract:**
   * **Presentation-Agnostic Storage Invariant:** All generated outputs in `aircraft/visuals/` must be stored strictly in open, standard formats (`.svg` for 2D, `.glb` for 3D) with **zero presentation-specific wrappers, hardcoded viewer URLs, or UI markup** embedded inside them. Data (`data/`) and aircraft information (`aircraft/`) must remain completely independent of how they are displayed.
   * **Multi-Consumer Access:** Any presentation layer capable of rendering a given format can consume `aircraft/visuals/` directly without modifying the underlying assets:
     * *Markdown Readers & GitHub UI:* Articles in `aircraft/{planes,systems,concepts}/` embed `.svg` visuals natively and link out to `viewer/` for interactive 3D inspection.
     * *Browser 3D Viewer (`viewer/`):* A zero-build, standalone presentation layer (`viewer/index.html`, `viewer/viewer.js`, `viewer/style.css`) using `<model-viewer>` that reads `aircraft/registry.json` natively (no YAML parser or build step) and loads any `.glb` from `aircraft/visuals/models/` via query parameters (e.g., `viewer/?model=<id>`) over local HTTP (`python3 -m http.server`) or GitHub Pages.
     * *Future Presentation Layers:* Static site generators (MkDocs, Quarto), PDF/Typst publications, or desktop CAD/mesh viewers can be added, swapped, or removed without altering `data/`, `scripts/`, or `aircraft/visuals/`.
5. **Parametric Specification & Provenance Tracking (`data/specs/`):**
   * **Scope of Strict YAML Specs:** Hardcoding real aircraft or component dimensions inside Python scripts is prohibited—every real-airframe OpenVSP, CadQuery, or historical-data script must ingest a version-controlled YAML manifest under `data/specs/<aircraft-or-part>.yaml` and reference tracked airfoil `.dat` coordinate files under `data/airfoils/`. Generic conceptual teaching diagrams (e.g., generic aileron vs. elevator sketches) do not require a YAML spec manifest.
   * **Required Spec Categories:**
     * *Historical & Variant Metadata (UC-01):* Development timeline, service dates, variant comparison tables (e.g., B-25B vs. B-25J), and baseline weights/performance.
     * *OpenVSP Geometry (Outer Mold Line & Aerodynamics):* Reference geometry (wingspan $b$, length, height, $S_{\text{ref}}$, MAC $\bar{c}$, taper $\lambda$, sweep $\Lambda_{c/4}$, dihedral $\Gamma$, twist), airfoil designations or `.dat` files, fuselage/nacelle station tables, control surfaces, and datum/CG.
     * *CadQuery Mechanical Dimensions:* Explicit unit declarations (`mm` or `in`—never implicitly mixed), structural profiles, kinematic axes/states, and section-cut planes.
   * **Mandatory Citations & Fidelity Tiers:** Every spec manifest must declare a `sources` block referencing primary authorities recorded in `aircraft/bibliography.md` (FAA TCDS, NASA/NACA Technical Reports, POHs, Flight/Maintenance Manuals, or Air Zoo museum measurements) and tag parameters with an explicit fidelity tier:
     * `verified`: Directly sourced from primary engineering documentation or physical measurement.
     * `derived`: Mathematically computed from verified parameters (e.g., $AR = b^2 / S_{\text{ref}}$).
     * `estimated`: Scaled from 3-views or representative engineering geometry for conceptual illustration.
   * **Automated Validation (`scripts/validate_repo.py`):** A JSON Schema (`data/specs/schema.json`) and repository integrity script validate unit consistency, required citations, fidelity tiers, `aircraft/registry.json` structure, and broken image/viewer links across Markdown articles.
6. **Repository Layout (6 Single-Purpose Top-Level Folders):**
   * Local development path follows Homelab Systems Lifecycle convention: `~/src/github.com/mnaatjes/airzoo-aircraft/`.
   * `aircraft/`: All domain content—JSON master registry (`aircraft/registry.json`), primary bibliography (`aircraft/bibliography.md`), research notes (`aircraft/research/`), articles organized into `planes/`, `systems/`, and `concepts/`, and presentation-agnostic visuals (`aircraft/visuals/`).
   * `data/`: Raw inputs consumed by scripts (`data/specs/`, `data/airfoils/`, `data/diagrams/`).
   * `scripts/`: Reproducible validation (`validate_repo.py`) and visual generation scripts (`diagrams/`, `plots/`, `openvsp/`, `cadquery/`) transforming `data/` into `aircraft/visuals/`.
   * `viewer/`: Decoupled, zero-build browser 3D presentation layer (`index.html`, `viewer.js`, `style.css`) reading `aircraft/registry.json` and `.glb` models from `aircraft/visuals/models/`.
   * `docs/`: Strictly system and toolchain user documentation following the four-quadrant Diataxis framework (`tutorials/`, `how-to/`, `reference/`, `explanation/`). **Invariant:** `docs/` must NEVER contain aircraft facts, research notes, or aircraft articles.
   * `architecture/`: Internal Unified Process governance plane (`architecture/adr/`, `architecture/use-cases/`, plus additional UP disciplines provisioned only when needed).

### 4.2 Full Directory Topology

```text
airzoo-aircraft/
|-- .gitignore                                # Python, CAD/3D cache, OS & editor ignores
|-- README.md                                 # Top-level repository overview & toolchain guide
|-- pyproject.toml                            # Python environment & Core/Geometry dependencies
|-- aircraft/                                 # Domain Content: Aircraft Knowledge & Finished Visuals
|   |-- registry.json                         # Machine-readable registry (read natively by viewer/)
|   |-- bibliography.md                       # Primary manuals, NASA/NACA reports, books & museum sources
|   |-- research/                             # Research notes & engineering background
|   |-- planes/                               # Specific aircraft profiles (e.g., B-25, SR-71, F-106, P-38)
|   |-- systems/                              # Engine & subsystem deep-dives (e.g., J58, F110-GE-400)
|   |-- concepts/                             # Cross-aircraft theory & comparisons (e.g., compressibility, controls)
|   \-- visuals/                              # Presentation-agnostic compiled visual outputs
|       |-- diagrams/                         # Compiled D2 subsystem & stage SVGs
|       |-- plots/                            # Compiled Matplotlib & AeroSandbox SVGs
|       |-- illustrations/                    # Annotated Inkscape / layered SVG cutaways & flow diagrams
|       |-- projections/                      # OpenVSP & CadQuery 2D orthographic SVGs
|       \-- models/                           # Standard 3D meshes (.glb) for interactive viewing
|-- data/                                     # Raw Authoritative Inputs (Read by Scripts)
|   |-- specs/                                # Single-source-of-truth YAML manifests (geometry & variants)
|   |   |-- schema.json                       # JSON Schema enforcing units, citations & fidelity
|   |   \-- <aircraft-or-part>.yaml           # Citation-backed dimensions, variants & lofting tables
|   |-- airfoils/                             # Tracked UIUC / NASA airfoil coordinate files (.dat)
|   \-- diagrams/                             # Raw D2 (.d2) and editable Inkscape SVG sources
|-- scripts/                                  # Reproducible Validation & Rendering Pipeline
|   |-- validate_repo.py                      # Validates specs, citations, registry.json & Markdown links
|   |-- diagrams/                             # D2 schematic build scripts
|   |-- plots/                                # Matplotlib & AeroSandbox plot generators
|   |-- openvsp/                              # Phase 2: OpenVSP parametric 3-view & .glb generators
|   \-- cadquery/                             # Phase 2: CadQuery parametric component & .glb generators
|-- viewer/                                   # Decoupled Presentation Layer (Zero-Build 3D Browser)
|   |-- index.html                            # Loads aircraft/visuals/models/*.glb via <model-viewer>
|   |-- viewer.js                             # Fetches aircraft/registry.json & mounts selected model
|   \-- style.css                             # Layout, camera reset & lighting controls
|-- docs/                                     # System & Toolchain Guide ONLY (Strict Diataxis)
|   |-- tutorials/                            # Step-by-step lessons for using this repository
|   |-- how-to/                               # Task recipes (e.g., adding an aircraft spec)
|   |-- reference/                            # Script CLI flags, YAML spec fields & tool options
|   \-- explanation/                          # How the validation & rendering pipeline works
\-- architecture/                             # Maintainer / Engineering Plane (Unified Process)
    |-- README.md                             # Governance contract & discipline index
    |-- adr/                                  # Architectural Decision Records (MADR 3.0)
    |   |-- README.md                         # MADR 3.0 contract & sequential decision index
    |   \-- 0001_two_tier_visual_toolchain_and_repo_layout.md
    \-- use-cases/                            # RUP Sea-Level Use-Case Specifications (UC-01..UC-04)
        |-- README.md
        \-- UC-NN_*.md
```

### 4.3 Positive Consequences

* Every folder and tool directly serves UC-01 through UC-04 with zero extraneous dependencies (`schemdraw`, Blender, duplicate `.stl`, unused `architecture/api/` removed).
* Splitting `aircraft/` into `planes/`, `systems/`, and `concepts/` prevents mixing individual aircraft profiles with cross-aircraft comparisons and flight-physics theory.
* Using `aircraft/registry.json` enables `viewer/` to remain 100% zero-build while reading the same registry as validation scripts.
* Full presentation decoupling guarantees that `aircraft/visuals/` (`.svg` and `.glb`) can be consumed simultaneously by Markdown, `viewer/`, or any future renderer without modifying assets.
* Strict Diataxis boundary keeps `docs/` purely focused on operating the repository and toolchain.

### 4.4 Negative Consequences

* Contributors opting into Phase-2 Geometry Tier 3D models must install native OpenVSP and/or CadQuery/OCCT dependencies.
* Authoring and validating citation-backed YAML manifests (`data/specs/`) adds upfront rigor before rendering real aircraft or component specs.
* Editable Inkscape SVG illustrations (`data/diagrams/`) require visual review in addition to text diffs when complex cutaway paths change.
* Local browser inspection of `viewer/` requires serving the repository over HTTP (`python3 -m http.server`) rather than `file://` due to browser CORS restrictions on `.glb` and `.json` fetches.

## 5. Validation & Touchpoints

* **Repository Root:** `~/src/github.com/mnaatjes/airzoo-aircraft/` initialized on `main` and synced to `https://github.com/mnaatjes/airzoo-aircraft`.
* **Governance Plane:** `architecture/README.md`, `architecture/adr/README.md`, and `architecture/use-cases/README.md` enforce MADR 3.0, RUP Sea-Level, and boundary invariants.
* **Future Implementation Touchpoints:**
  * Provision `aircraft/{research,planes,systems,concepts,visuals/{diagrams,plots,illustrations,projections,models}}/`, `aircraft/registry.json`, and `aircraft/bibliography.md`.
  * Provision `data/{specs,airfoils,diagrams}/`, `data/specs/schema.json`, and `scripts/validate_repo.py` to enforce unit, citation, fidelity-tier, and broken-link checks.
  * Provision `viewer/{index.html,viewer.js,style.css}` reading `aircraft/registry.json` and `aircraft/visuals/models/*.glb`.
  * Provision `docs/{tutorials,how-to,reference,explanation}/` strictly for repository and toolchain documentation.
  * Add `pyproject.toml` and Core Tier scripts (`matplotlib`, `aerosandbox`, D2) first, followed by optional Phase-2 Geometry Tier scripts (`OpenVSP`, `CadQuery`).
