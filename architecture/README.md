---
title: "Architecture Governance & Directory Contract"
tags: ["architecture", "governance", "unified-process"]
created_at: "2026-12-03"
last_updated_at: "2026-12-04"
---

# Architecture Governance & Directory Contract

This directory serves as the authoritative **Maintainer / Engineering Plane** for `airzoo-aircraft`, governed by Unified Process (UP) documentation invariants and the Dual-Root Documentation Boundary.

## 1. Documentation & Content Boundaries

* **System / Operator Plane (`docs/`):** Living, mutable manuals strictly about **how to install, operate, and use this repository and toolchain**, organized under the four-quadrant Diataxis framework (`tutorials/`, `how-to/`, `reference/`, `explanation/`). **Invariant:** Never place aircraft facts, research notes, or internal engineering decision records here.
* **Domain Content Plane (`aircraft/`):** All aircraft articles, research notes, bibliography, master registry, and compiled output visuals (`aircraft/visuals/`).
* **Maintainer / Engineering Plane (`architecture/`):** Authoritative Single Source of Truth (SSoT) for repository architectural trade-offs, design specifications, and governance records. Never place end-user tutorials or aircraft reference articles here.

## 2. Canonical Directory Taxonomy

Only the six canonical Unified Process architectural document types are permitted under `architecture/`:

```text
architecture/
|-- README.md                      # Directory contract & governance index
|-- risk/                          # Project Management Discipline (Boehm Risk Register)
|-- use-cases/                     # Requirements Discipline (RUP Use-Case Specifications)
|-- adr/                           # Analysis & Design Discipline (MADR 3.0 ADRs)
|   |-- README.md                  # Sequential index & MADR 3.0 contract
|   \-- 0001_*.md                  # Immutable decision records
|-- designs/                       # Software Design Documents (IEEE 1016 SDDs)
|-- rfcs/                          # Collaborative Engineering RFCs
\-- api/                           # Interface & Contract Specifications (OpenAPI / AsyncAPI)
```

Directories are provisioned on demand as disciplines become active.

## 3. Active Disciplines & Indexes

| Discipline | Directory | Status | Contract / Index |
| :--- | :--- | :--- | :--- |
| Analysis & Design (ADRs) | `architecture/adr/` | Active | [ADR Index & Contract](adr/README.md) |
| Analysis & Design (SDDs) | `architecture/designs/` | Provisioned on demand | — |
| Requirements (Use Cases) | `architecture/use-cases/` | Active | [Use-Case Index & Contract](use-cases/README.md) |
| Requirements (RFCs) | `architecture/rfcs/` | Provisioned on demand | — |
| Project Management (Risk) | `architecture/risk/` | Provisioned on demand | — |
| Interface Contracts (API) | `architecture/api/` | Provisioned on demand | — |

## 4. Authoring Invariants

1. **Frontmatter:** Every Markdown document in `architecture/` must include standard YAML frontmatter (`title`, `tags`, `created_at`, `last_updated_at`).
2. **Immutability:** Accepted ADRs under `architecture/adr/` are immutable historical snapshots and must never be rewritten; supersede them with a new sequential ADR instead.
3. **Traceability:** Any future Software Design Document (`architecture/designs/`) must explicitly link its governing ADRs in YAML frontmatter (`related_adrs`).
