---
title: "ADR-0001: Two-Tier Visual Engineering Toolchain and Repository Layout"
status: "accepted"
decision_makers: ["@mnaatjes"]
tags: ["adr", "toolchain", "visualization", "documentation", "repository-layout"]
supersedes: []
created_at: "2026-12-03"
last_updated_at: "2026-12-03"
---

# ADR-0001: Two-Tier Visual Engineering Toolchain and Repository Layout

## 1. Context and Problem Statement

`airzoo-aircraft` documents aircraft engineering concepts, subsystem architectures, aerodynamic theory, and mechanical component designs primarily in Markdown. While inline Mermaid diagrams adequately represent high-level logical flows and state machines, Mermaid lacks coordinate precision, standardized electrical/hydraulic engineering symbology, quantitative plotting capabilities, and 3D geometric fidelity required to accurately illustrate airfoils, structural assemblies, and full aircraft configurations.

The repository requires a version-controllable, reproducible visual toolchain and directory taxonomy that supports both lightweight text-driven diagrams and accurate 2D/3D aerospace geometry without creating unmaintainable binary bloat or breaking native Markdown rendering.

## 2. Decision Drivers

* **Engineering Accuracy:** Visuals must faithfully represent aerodynamic profiles, quantitative envelopes ($C_L/\alpha$ polars, $V\text{-}n$ diagrams), electrical/hydraulic schematics, and 3D aircraft/component geometry.
* **Reproducibility & Git Diffability:** Diagram and geometry sources should be text-based or parametric scripts stored in version control so changes can be reviewed, regenerated, and audited deterministically.
* **Native Markdown Compatibility:** Compiled visual artifacts (SVG, PNG) must render cleanly in standard GitHub Markdown and static documentation sites without requiring proprietary desktop viewers.
* **Incremental Adoption:** Contributors should be able to author documentation immediately with lightweight CLI tools before installing heavier 3D CAD/geometry dependencies.
* **Unified Process Governance:** Repository structure must enforce the Dual-Root Documentation Boundary separating reader-facing documentation (`docs/`) from engineering governance (`architecture/`).

## 3. Considered Options

1. **Mermaid-Only Markdown:** Rely exclusively on inline Mermaid diagrams and manually sourced external raster images.
2. **Manual GUI CAD & Vector Illustration Only:** Author all diagrams and aircraft drawings manually in GUI tools (Inkscape, Blender, FreeCAD) and commit binary/SVG exports without scripted generation.
3. **Two-Tier Scripted Visual Pipeline + Diataxis/UP Repository Layout:** Adopt a Core Tier (Markdown, Mermaid, D2, Python `matplotlib`/`schemdraw`/`aerosandbox`) for lightweight CLI-reproducible diagrams and plots, paired with an optional Geometry Tier (OpenVSP + CadQuery) for parametric 3D aircraft and mechanical component rendering, organized under a strict Diataxis `docs/` and `scripts/`/`assets/` layout.

## 4. Decision Outcome

**Chosen Option:** Option 3 — **Two-Tier Scripted Visual Pipeline + Diataxis/UP Repository Layout**.

### 4.1 Adopted Architecture

1. **Core Tier (Lightweight, 100% CLI-Reproducible):**
   * **Markdown + Mermaid:** High-level conceptual flows, sequence diagrams, and state transitions inline in documentation.
   * **D2 (Terrastruct):** Complex subsystem architectures (avionics bus topologies, fuel/hydraulic routing, layered system blocks) compiled to deterministic SVG.
   * **Python `scripts/` (`matplotlib`, `schemdraw`, `aerosandbox`):** Quantitative aerodynamic/performance plots, electrical/control schematics, and airfoil analyses compiled deterministically into `docs/assets/generated/`.
2. **Geometry Tier (Accurate 3D & Cutaways):**
   * **OpenVSP:** Parametric full-aircraft geometry (airfoils, fuselages, nacelles, control surfaces) exporting orthographic 3-views, aerodynamic cross-sections, and 3D meshes via scripted workflows.
   * **CadQuery:** Code-first parametric B-Rep mechanical CAD for aircraft components (wing ribs, spars, actuators, turbine blades, landing gear linkages) outputting SVG technical projections and glTF/PNG renders via `scripts/`.
3. **Repository Layout:**
   * Local development path follows Homelab Systems Lifecycle convention: `~/src/github.com/mnaatjes/airzoo-aircraft/`.
   * `docs/`: Reader-facing Diataxis hierarchy (`explanation/`, `reference/`, `how-to/`, `tutorials/`) plus `docs/assets/generated/` for compiled visual outputs.
   * `scripts/`: Reproducible diagram, plot, and parametric CAD generation scripts.
   * `assets/`: Raw vector (SVG) and parametric CAD source definitions.
   * `architecture/`: Internal Unified Process governance plane (`architecture/adr/`, etc.).

### 4.2 Positive Consequences

* Every engineering figure—from aerodynamic polars to 3D component cutaways—is reproducible from version-controlled source code or parametric definitions.
* Clear separation between lightweight Core Tier authoring and heavier Geometry Tier CAD builds prevents onboarding friction.
* Compiled SVG/PNG outputs in `docs/assets/generated/` render natively on GitHub without external build plugins.
* Strict `docs/` vs. `architecture/` partitioning preserves clean reader documentation alongside immutable engineering decisions.

### 4.3 Negative Consequences

* Contributors working on Geometry Tier assets must install additional native dependencies (OpenVSP, CadQuery/OCCT).
* Storing generated SVG/PNG/glTF artifacts under `docs/assets/generated/` requires discipline (or CI verification) to keep generated outputs synchronized with `scripts/` sources.
* Introducing multiple specialized tools (Mermaid, D2, Python libraries, OpenVSP, CadQuery) requires concise contributor reference guides in `docs/how-to/`.

## 5. Validation & Touchpoints

* **Repository Root:** `~/src/github.com/mnaatjes/airzoo-aircraft/` initialized on `main` and synced to `https://github.com/mnaatjes/airzoo-aircraft`.
* **Governance Plane:** `architecture/README.md` and `architecture/adr/README.md` enforce MADR 3.0 and Dual-Root invariants.
* **Future Implementation Touchpoints:**
  * Provision `docs/{explanation,reference,how-to,tutorials}/` and `docs/assets/generated/` when authoring the first aircraft documentation modules.
  * Add Python environment manifest (`pyproject.toml` or `requirements.txt`) and generator scripts under `scripts/` to validate Core Tier (`matplotlib`, `schemdraw`, `aerosandbox`) and D2 compilation.
  * Add Geometry Tier generator scripts (`OpenVSP`, `CadQuery`) and raw model sources under `assets/` when first 3D aircraft/component models are introduced.
