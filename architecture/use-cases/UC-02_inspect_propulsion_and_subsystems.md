---
title: "Use-Case Specification: UC-02 Inspect Propulsion and Subsystem Architectures"
use_case_id: "UC-02"
status: "draft"
version: "1.0.0"
level: "sea_level"
primary_actor: "Reader / Researcher"
tags: ["use-case", "propulsion", "subsystems", "schematics", "3d-viewer"]
created_at: "2026-12-04"
last_updated_at: "2026-12-04"
---

# Use-Case Specification: UC-02 Inspect Propulsion and Subsystem Architectures

## 1. Overview & Scope

* **System Boundary:** `airzoo-aircraft` catalog articles, compiled schematics/cutaways (`aircraft/visuals/`), and the decoupled browser 3D viewer (`viewer/`).
* **Goal in Context:** A reader explores an aircraft's propulsion plant or internal subsystem to understand its major components, functional stages, thermodynamic or mechanical flow, and physical layout.
* **Primary Actor:** Reader / Researcher.
* **Stakeholders & Interests:**
  * *Reader / Researcher:* Wants clear, layered explanations that connect abstract engine/subsystem stages to accurate schematics, cross-sections, and interactive 3D component views.
  * *Maintainer / Engineer:* Wants schematics and 3D models stored in open, presentation-agnostic formats driven by cited specifications.

## 2. Illustrative Target Scenarios

* **SR-71 Blackbird — Pratt & Whitney J58:** Reader examines the major components of the J58 turbo-ramjet (inlet spike, compressor, bypass bleed tubes, combustor, turbine, and afterburner) and how airflow paths shift between low-speed and Mach 3+ cruise.
* **F-14D Tomcat — General Electric F110-GE-400:** Reader investigates what an "afterburning turbofan" is, traces core vs. bypass airflow paths, and walks through the distinct stages of an afterburner (diffuser, fuel spray bars, flameholders, liner, and variable convergent-divergent nozzle).

## 3. Pre-conditions & Post-conditions

### 3.1 Pre-conditions

* The target aircraft or engine subsystem article exists in `aircraft/catalog/`.
* Supporting compiled visuals (`.svg` schematics, `.png` cutaways, and/or `.glb` 3D models) exist in `aircraft/visuals/`.

### 3.2 Post-conditions (Success Guarantee)

* The reader understands the subsystem's functional stages, component roles, and spatial arrangement, backed by cited engineering references.

### 3.3 Minimal Guarantee

* Even without a WebGL-capable browser or 3D viewer access, the reader can still inspect the full subsystem explanation and static 2D `.svg`/`.png` schematics directly in Markdown.

## 4. Basic Flow (Main Success Scenario)

1. The reader navigates from an aircraft's catalog entry (e.g., SR-71 or F-14D) or the master registry to the target propulsion/subsystem article in `aircraft/catalog/`.
2. The system presents a plain-language conceptual overview defining the subsystem class (e.g., turbo-ramjet vs. afterburning turbofan).
3. The reader inspects an embedded functional architecture diagram (`aircraft/visuals/diagrams/*.svg`) showing ordered stages, airflow/fuel paths, and component boundaries.
4. The reader reviews the component-by-component breakdown explaining the role, operating conditions, and interactions of each stage (e.g., J58 bypass bleed tubes or F110 afterburner flameholders and variable nozzle).
5. The reader inspects 2D orthographic or cutaway drawings (`aircraft/visuals/projections/*.svg` or `aircraft/visuals/renders/*.png`) to see internal component geometry.
6. The reader selects an optional "Inspect in 3D" link to open the subsystem or component model (`aircraft/visuals/models/*.glb`) in the decoupled browser viewer (`viewer/`), orbiting and zooming to inspect spatial relationships.
7. The reader checks source citations linking to `aircraft/bibliography.md` for further technical reading.

## 5. Alternative Flows (Extensions)

* **6a. Reader is viewing offline or on a device without WebGL support:**
  1. The browser viewer cannot render the `.glb` mesh, or the reader remains in plain Markdown.
  2. The reader relies on the static 2D `.svg` projections and `.png` cutaway renders embedded directly in the article.
  3. Flow resumes at Step 7.
* **6b. No 3D `.glb` model has been generated yet for the subsystem:**
  1. The article omits the 3D viewer link and displays available Core Tier diagrams and 2D projections cleanly.
  2. Flow resumes at Step 7.
* **4a. Subsystem operates in multiple distinct flight regimes (e.g., J58 subsonic vs. Mach 3.2 bleed-bypass mode):**
  1. The system presents comparative stage diagrams or regime-specific flow overlays illustrating how airflow and valve states change between modes.
  2. Flow resumes at Step 5.
