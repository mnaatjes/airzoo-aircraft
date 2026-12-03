---
title: "Architectural Decision Records (ADR) Index & Contract"
tags: ["architecture", "adr", "madr", "governance"]
created_at: "2026-12-03"
last_updated_at: "2026-12-03"
---

# Architectural Decision Records (ADR) Index & Contract

This directory maintains immutable Architectural Decision Records (ADRs) for `airzoo-aircraft`, governed by **Markdown Architectural Decision Records (MADR 3.0)** and the Unified Process Elaboration discipline.

## 1. Authoring Invariants & Lifecycle

1. **Immutable Historical Snapshot:** Once an ADR reaches `accepted` status and is committed, its decision text must never be rewritten or deleted.
2. **Supersedence Rule:** If requirements or tooling constraints change, author a new sequential ADR that declares `supersedes: ["architecture/adr/NNNN_prior_slug.md"]` in frontmatter and updates the index table below.
3. **Sequential Naming Convention:** Files must follow `architecture/adr/NNNN_descriptive_slug.md` using a zero-padded 4-digit index and lowercase snake_case slug.
4. **Mandatory Sections:** Every ADR must contain:
   * Context and Problem Statement
   * Decision Drivers
   * Considered Options (numbered list)
   * Decision Outcome (including positive and negative consequences)
   * Validation & Touchpoints

## 2. Sequential Decision Index

| ID | Title | Status | Date | Supersedes |
| :--- | :--- | :--- | :--- | :--- |
| [ADR-0001](0001_two_tier_visual_toolchain_and_repo_layout.md) | Two-Tier Visual Engineering Toolchain and Repository Layout | Accepted | 2026-12-03 | — |

## 3. Canonical MADR 3.0 Frontmatter Template

```yaml
---
title: "ADR-NNNN: Concise Decision Title"
status: "proposed" # proposed | accepted | deprecated | superseded
decision_makers: ["@mnaatjes"]
tags: ["adr", "domain-tag"]
supersedes: []
created_at: "YYYY-MM-DD"
last_updated_at: "YYYY-MM-DD"
---
```
