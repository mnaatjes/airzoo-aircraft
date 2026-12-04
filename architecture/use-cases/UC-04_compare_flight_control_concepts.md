---
title: "Use-Case Specification: UC-04 Compare Flight-Control Surfaces and Design Evolution"
use_case_id: "UC-04"
status: "draft"
version: "1.0.0"
level: "sea_level"
primary_actor: "Reader / Researcher"
tags: ["use-case", "flight-controls", "comparison", "evolution", "diagrams"]
created_at: "2026-12-04"
last_updated_at: "2026-12-04"
---

# Use-Case Specification: UC-04 Compare Flight-Control Surfaces and Design Evolution

## 1. Overview & Scope

* **System Boundary:** `airzoo-aircraft` comparative engineering articles, side-by-side schematic diagrams (`aircraft/visuals/diagrams/`, `aircraft/visuals/projections/`), and cross-linked aircraft catalog entries (`aircraft/catalog/`).
* **Goal in Context:** A reader compares two or more flight-control concepts—either across historical eras or across modern surface types—to understand how each controls roll/pitch/yaw, their mechanical trade-offs, and which real aircraft use them.
* **Primary Actor:** Reader / Researcher.
* **Stakeholders & Interests:**
  * *Reader / Researcher:* Wants clear side-by-side comparisons showing functional differences, motion axes, and historical progression without wading through scattered articles.
  * *Maintainer / Curator:* Wants reusable concept visuals that cross-link cleanly to specific Air Zoo aircraft examples.

## 2. Illustrative Target Scenarios

* **Wing-Warping to Hinged Control Surfaces:** Reader traces how early aircraft (such as the Wright Flyer) twisted flexible wing structures for roll control, why structural stiffness and higher airspeeds made wing-warping impractical, and how hinged ailerons replaced it.
* **Ailerons vs. Tailerons vs. Elevators:** Reader compares how conventional wing-mounted ailerons (roll) and tail-mounted elevators (pitch) differ from differential all-moving horizontal stabilizers ("tailerons" / stabilators, as on the F-14 Tomcat) that combine pitch and roll authority.

## 3. Pre-conditions & Post-conditions

### 3.1 Pre-conditions

* The target comparative flight-control article exists in `aircraft/catalog/`.
* Supporting comparison diagrams (`.svg`) illustrating deflection directions and aerodynamic moments exist in `aircraft/visuals/`.

### 3.2 Post-conditions (Success Guarantee)

* The reader can clearly distinguish each control surface's location, deflection mechanics, controlled axes (pitch/roll/yaw), advantages, limitations, and historical context.

### 3.3 Minimal Guarantee

* Every comparative table and diagram uses consistent coordinate conventions (roll, pitch, yaw axes and positive/negative deflection directions) across the repository.

## 4. Basic Flow (Main Success Scenario)

1. The reader selects a flight-control concept or comparative article in `aircraft/catalog/` (e.g., wing-warping evolution or ailerons vs. tailerons vs. elevators).
2. The system presents a concise summary table contrasting each control concept by mounting location, primary control axis, actuation mechanism, and typical flight regime.
3. The reader inspects embedded vector diagrams (`aircraft/visuals/diagrams/*.svg` or `aircraft/visuals/projections/*.svg`) showing symmetric vs. differential deflection and the resulting aerodynamic forces and moments.
4. For historical evolution topics (e.g., wing-warping to ailerons), the reader reviews a chronological progression explaining the structural or aerodynamic limitation that drove each transition.
5. The reader inspects linked real-world aircraft examples from `aircraft/catalog/` (e.g., F-14 Tomcat tailerons) to see how the control surfaces integrate into an actual airframe.
6. Optionally, the reader opens a linked aircraft or control-surface assembly in `viewer/` to observe surface placement on the 3D airframe.
7. The reader consults cited aerospace engineering texts and historical references in `aircraft/bibliography.md`.

## 5. Alternative Flows (Extensions)

* **3a. Control surface exhibits secondary coupling effects (e.g., adverse yaw from wing-warping or ailerons):**
  1. The system highlights the coupled aerodynamic effect in the diagram and explains the paired countermeasure (e.g., rudder coordination or differential aileron travel).
  2. Flow resumes at Step 4.
* **5a. A referenced historical aircraft is not yet fully cataloged in `aircraft/catalog/`:**
  1. The comparative article still stands on its own with complete diagrams and citations, noting the uncataloged aircraft as a plain-text historical reference rather than a broken link.
  2. Flow resumes at Step 7.
