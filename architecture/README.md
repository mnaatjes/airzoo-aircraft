---
title: "Architecture Governance & Directory Contract"
tags: ["architecture", "governance", "unified-process"]
created_at: "2026-12-03"
last_updated_at: "2026-12-03"
---

# Architecture Governance & Directory Contract

This directory serves as the authoritative **Maintainer / Engineering Plane** for `airzoo-aircraft`, governed by Unified Process (UP) documentation invariants and the Dual-Root Documentation Boundary.

## 1. Dual-Root Boundary

* **Customer / Reader Plane (`docs/`):** Living, mutable technical explanations, reference catalogs, tutorials, and how-to guides organized strictly under the four-quadrant Diataxis framework (`explanation/`, `reference/`, `how-to/`, `tutorials/`). Never place internal engineering ledgers or architectural decision records here.
* **Maintainer / Engineering Plane (`architecture/`):** Authoritative Single Source of Truth (SSoT) for architectural trade-offs, design specifications, and governance records. Never place end-user tutorials or aircraft reference articles here.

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
| Requirements (Use Cases) | `architecture/use-cases/` | Provisioned on demand | — |
| Requirements (RFCs) | `architecture/rfcs/` | Provisioned on demand | — |
| Project Management (Risk) | `architecture/risk/` | Provisioned on demand | — |
| Interface Contracts (API) | `architecture/api/` | Provisioned on demand | — |

## 4. Authoring Invariants

1. **Frontmatter:** Every Markdown document in `architecture/` must include standard YAML frontmatter (`title`, `tags`, `created_at`, `last_updated_at`).
2. **Immutability:** Accepted ADRs under `architecture/adr/` are immutable historical snapshots and must never be rewritten; supersede them with a new sequential ADR instead.
3. **Traceability:** Any future Software Design Document (`architecture/designs/`) must explicitly link its governing ADRs in YAML frontmatter (`related_adrs`).
