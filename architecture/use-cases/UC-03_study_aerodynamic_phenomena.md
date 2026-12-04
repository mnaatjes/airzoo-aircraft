---
title: "Use-Case Specification: UC-03 Study Aerodynamic Phenomena on an Airframe"
use_case_id: "UC-03"
status: "draft"
version: "1.0.0"
level: "sea_level"
primary_actor: "Reader / Researcher"
tags: ["use-case", "aerodynamics", "transonic", "compressibility", "plots"]
created_at: "2026-12-04"
last_updated_at: "2026-12-04"
---

# Use-Case Specification: UC-03 Study Aerodynamic Phenomena on an Airframe

## 1. Overview & Scope

* **System Boundary:** `airzoo-aircraft` catalog articles, quantitative aerodynamic plots (`aircraft/visuals/plots/`), geometric flow illustrations (`aircraft/visuals/projections/`, `aircraft/visuals/renders/`), and `viewer/`.
* **Goal in Context:** A reader studies a specific aerodynamic or flight-physics phenomenon as it manifests on a real aircraft—connecting physical theory, quantitative performance/pressure plots, airframe geometry, and historical engineering mitigations.
* **Primary Actor:** Reader / Researcher.
* **Stakeholders & Interests:**
  * *Reader / Researcher:* Wants an intuitive, visually grounded explanation of complex flight physics (such as transonic shockwaves or compressibility tuck) tied directly to a real airframe's shape and flight envelope.
  * *Maintainer / Engineer:* Wants quantitative plots and airfoil profiles computed from tracked airfoil coordinates and verified flight parameters rather than hand-drawn approximations.

## 2. Illustrative Target Scenarios

* **F-106 Delta Dart — Transonic Shockwave Formation:** Reader explores how airflow accelerates over the F-106's area-ruled fuselage and thin delta wing as the aircraft approaches Mach 1, where normal and oblique shockwaves form, and how area ruling reduces wave drag.
* **P-38 Lightning — Compressibility Issues:** Reader learns what aerodynamic compressibility is, why thick airfoils and the P-38's twin-boom/center-pod layout triggered local shockwaves and Mach tuck in high-speed dives, and how dive-recovery flaps resolved the control-loss hazard.

## 3. Pre-conditions & Post-conditions

### 3.1 Pre-conditions

* The target aerodynamic phenomenon article or aircraft case study exists in `aircraft/catalog/`.
* Supporting quantitative plots (`.svg`) and airframe/airfoil geometry visuals exist in `aircraft/visuals/`.

### 3.2 Post-conditions (Success Guarantee)

* The reader understands the physical cause of the aerodynamic phenomenon, how the specific aircraft's geometry amplifies or mitigates it, and what design solutions were engineered in response.

### 3.3 Minimal Guarantee

* All illustrative plots and flow diagrams clearly distinguish between computed aerodynamic data (`verified` / `derived`) and conceptual flow schematics (`estimated`).

## 4. Basic Flow (Main Success Scenario)

1. The reader opens an aircraft case study or aerodynamic topic article in `aircraft/catalog/` (e.g., F-106 transonic shockwaves or P-38 compressibility).
2. The system introduces the core flight-physics mechanism in plain language (e.g., local airflow reaching Mach 1 before free-stream speed reaches Mach 1, causing shock-induced separation and center-of-pressure shift).
3. The reader examines embedded quantitative plots (`aircraft/visuals/plots/*.svg`), such as pressure coefficient ($C_p$) distributions, drag-divergence curves ($C_D$ vs. Mach), or airfoil cross-section profiles generated from tracked `.dat` coordinates.
4. The reader inspects airframe-specific geometry visuals (`aircraft/visuals/projections/*.svg` or `aircraft/visuals/renders/*.png`) showing where the phenomenon acts on the actual aircraft (e.g., shockwave location on the F-106 delta wing/area-ruled waist, or shock formation over the P-38 wing root affecting horizontal stabilizer downwash).
5. The reader reviews the engineering mitigation section explaining how designers solved or managed the issue (e.g., Whitcomb area rule on the F-106; under-wing dive-recovery flaps on the P-38).
6. Optionally, the reader opens the aircraft's 3D model (`aircraft/visuals/models/*.glb`) in `viewer/` to inspect wing sweep, thickness ratio, or fuselage waisting from multiple angles.
7. The reader follows citations to primary NACA/NASA reports and flight-test records listed in `aircraft/bibliography.md`.

## 5. Alternative Flows (Extensions)

* **3a. Quantitative aerodynamic data for a historical airframe is incomplete:**
  1. The system uses representative airfoil coordinates or published NACA wind-tunnel data, explicitly tagging derived vs. representative values so the reader knows the exact scope of accuracy.
  2. Flow resumes at Step 4.
* **6a. Reader wants to compare the phenomenon across two aircraft (e.g., P-38 straight wing vs. F-106 delta wing):**
  1. The reader follows cross-reference links between aircraft catalog entries to compare wing thickness, sweep, and critical Mach behavior side-by-side.
  2. Flow resumes at Step 7.
