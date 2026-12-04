---
title: "Use-Case Specification: UC-01 Explore Aircraft History and Verified Specifications"
use_case_id: "UC-01"
status: "draft"
version: "1.0.0"
level: "sea_level"
primary_actor: "Reader / Researcher"
tags: ["use-case", "aircraft-history", "specifications", "provenance"]
created_at: "2026-12-04"
last_updated_at: "2026-12-04"
---

# Use-Case Specification: UC-01 Explore Aircraft History and Verified Specifications

## 1. Overview & Scope

* **System Boundary:** `airzoo-aircraft` knowledge repository and decoupled presentation interfaces (Markdown readers, GitHub UI, browser 3D viewer).
* **Goal in Context:** A reader locates a specific aircraft in the repository to review its historical background, service lineage, verified physical specifications, and authoritative primary sources.
* **Primary Actor:** Reader / Researcher (museum visitor, aviation enthusiast, or engineering student).
* **Stakeholders & Interests:**
  * *Reader / Researcher:* Wants accurate, clearly structured historical facts and dimensions with transparent source attribution.
  * *Maintainer / Curator:* Wants every published figure traceable to a cited authority and clearly marked by accuracy tier (`verified`, `derived`, or `estimated`).

## 2. Illustrative Target Scenarios

* **B-25 Mitchell:** Reader looks up the North American B-25 Mitchell to inspect its development timeline, operational history, variant differences, physical dimensions, and cited historical manuals or museum records.

## 3. Pre-conditions & Post-conditions

### 3.1 Pre-conditions

* The reader has access to the repository (via GitHub, local checkout, or hosted static interface).
* The target aircraft is registered in the master aircraft registry (`aircraft/registry.yaml`).

### 3.2 Post-conditions (Success Guarantee)

* The reader has located the target aircraft profile, reviewed its historical narrative and physical specification table, identified the accuracy tier of each reported value, and verified the primary citations in the bibliography.

### 3.3 Minimal Guarantee

* If the aircraft record is incomplete or missing, the system clearly signals draft/missing status rather than presenting unverified or uncited data as authoritative.

## 4. Basic Flow (Main Success Scenario)

1. The reader opens the master aircraft registry (`aircraft/registry.yaml`) or browses the aircraft catalog (`aircraft/catalog/`) to locate the target aircraft (e.g., B-25 Mitchell).
2. The system presents the aircraft's catalog entry, including a historical summary, development context, service timeline, and variant overview.
3. The reader inspects the aircraft's reference specification section (dimensions, weights, performance figures, and powerplant summary).
4. The system displays each technical value alongside its explicit units and fidelity indicator (`verified`, `derived`, or `estimated`).
5. The reader views any linked orthographic 3-view drawings (`aircraft/visuals/projections/`) to visually orient the aircraft's overall layout.
6. The reader follows citation links from the article to the master bibliography (`aircraft/bibliography.md`) and research notes (`aircraft/research/`) to verify primary authorities (manuals, museum placards, government reports).
7. The reader concludes the session with a complete, source-backed understanding of the aircraft's history and baseline specifications.

## 5. Alternative Flows (Extensions)

* **1a. Target aircraft is not yet cataloged:**
  1. The aircraft does not appear in `aircraft/registry.yaml` or `aircraft/catalog/`.
  2. The reader checks `aircraft/research/` to see whether preliminary research notes exist.
  3. The use case ends with an identified documentation gap to be queued for authoring.
* **3a. Aircraft has multiple historical variants (e.g., B-25B vs. B-25J):**
  1. The system presents a structured variant comparison table highlighting airframe, powerplant, or mission differences rather than conflating variant specifications.
  2. Flow resumes at Step 4.
* **4a. A dimension or performance figure is only available as an estimate:**
  1. The system explicitly tags the parameter as `estimated` and notes the estimation basis (e.g., scaled from archival 3-view).
  2. Flow resumes at Step 5.
* **5a. Orthographic 3-view drawing has not yet been generated:**
  1. The catalog entry omits broken image references and clearly notes that visual projections are pending.
  2. Flow resumes at Step 6.
