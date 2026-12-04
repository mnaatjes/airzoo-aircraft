---
title: "Use-Case Specifications Index & Contract"
tags: ["architecture", "use-cases", "rup", "requirements"]
created_at: "2026-12-04"
last_updated_at: "2026-12-04"
---

# Use-Case Specifications Index & Contract

This directory holds functional **Use-Case Specifications** for `airzoo-aircraft`, governed by the Rational Unified Process (RUP) Requirements discipline and Alistair Cockburn's Sea-Level Goal Hierarchy.

## 1. Authoring Invariants

1. **Black-Box System Boundary:** Describe *what* the system does from the reader's or contributor's perspective (inputs, observable responses, and artifacts). Do not describe internal Python classes, script implementation details, or build internals.
2. **Sea-Level (User-Goal) Scoping:** Each use case must pass the *Coffee Break Test*—one primary actor completing one meaningful goal in a single sitting.
3. **Mandatory Sections:** Every use-case specification must include:
   * Scope, Primary Actor, and Stakeholders
   * Illustrative Target Scenarios (concrete aircraft/engineering examples)
   * Pre-conditions and Post-conditions (Success and Minimal Guarantees)
   * Basic Flow (Main Success Scenario)
   * Alternative Flows (Extensions and Failure Recovery Branches)
4. **Sequential Naming Convention:** Files must follow `architecture/use-cases/UC-NN_descriptive_name.md` (zero-padded 2-digit index, lowercase snake_case).

## 2. Use-Case Index

| ID | Title | Primary Actor | Status | Target Examples |
| :--- | :--- | :--- | :--- | :--- |
| [UC-01](UC-01_explore_aircraft_history_and_specs.md) | Explore Aircraft History and Verified Specifications | Reader / Researcher | Draft | B-25 Mitchell historical data |
| [UC-02](UC-02_inspect_propulsion_and_subsystems.md) | Inspect Propulsion and Subsystem Architectures | Reader / Researcher | Draft | SR-71 J58 engine; F-14D GE F110-GE-400 afterburning turbofan |
| [UC-03](UC-03_study_aerodynamic_phenomena.md) | Study Aerodynamic Phenomena on an Airframe | Reader / Researcher | Draft | F-106 Delta Dart transonic shockwave; P-38 Lightning compressibility |
| [UC-04](UC-04_compare_flight_control_concepts.md) | Compare Flight-Control Surfaces and Design Evolution | Reader / Researcher | Draft | Wing-warping evolution; Ailerons vs. tailerons vs. elevators |

## 3. Canonical Frontmatter Template

```yaml
---
title: "Use-Case Specification: UC-NN Descriptive Title"
use_case_id: "UC-NN"
status: "draft" # draft | under_review | approved | superseded
version: "1.0.0"
level: "sea_level" # sea_level | summary | sub_function
primary_actor: "Reader / Researcher"
tags: ["use-case", "domain-tag"]
created_at: "YYYY-MM-DD"
last_updated_at: "YYYY-MM-DD"
---
```
