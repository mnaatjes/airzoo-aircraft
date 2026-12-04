# Changelog

All notable changes to `airzoo-aircraft` are documented in this file.

## [Unreleased] — 2026-12-04

* **Gemini AGY CLI Conversation UUID:** `a2970acd-00e0-4ce7-8a81-0e9ffd5c7b6a`

### Added

* **Repository Bootstrap (`main`):** Initialized `airzoo-aircraft` with `.gitignore`, top-level `README.md`, and Unified Process governance under `architecture/`.
* **ADR-0001 (`architecture/adr/0001_two_tier_visual_toolchain_and_repo_layout.md`):** Proposed 6-folder decoupled layout (`aircraft/`, `data/`, `scripts/`, `viewer/`, `docs/`, `architecture/`), Core + Geometry visual toolchain, presentation-agnostic `.svg`/`.glb` asset rules, and supported 2D/3D rendering outputs table.
* **Use-Case Specifications (`architecture/use-cases/`):** Authored RUP Sea-Level specs `UC-01` through `UC-04` covering B-25 history, SR-71 J58 & F-14D F110 propulsion, F-106 shockwaves & P-38 compressibility, and flight-control surface evolution.
* **J58 Parametric SVG Prototype (`prototype/j58-svg-pipeline`, PR #1):**
  * `data/specs/j58.yaml` — Cited Pratt & Whitney J58-P4 envelope, stage counts (`verified`), and cutaway station ratios (`estimated`).
  * `scripts/validate_repo.py` — Validates YAML spec units, citations, fidelity tags, and Markdown image links.
  * `scripts/plots/render_j58.py` — Parametric Matplotlib renderer generating `aircraft/visuals/projections/j58_cutaway.svg`.
  * `aircraft/systems/j58.md` — Prototype J58 system page embedding the generated SVG cutaway and accuracy table.
