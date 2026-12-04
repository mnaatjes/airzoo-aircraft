#!/usr/bin/env python3
"""Minimal repository validator for airzoo-aircraft (ADR-0001 prototype).

Checks:
1. Every YAML spec in data/specs/*.yaml declares required metadata, units,
   non-empty sources, and valid fidelity tags (verified | derived | estimated).
2. Every local image link in aircraft/**/*.md resolves to an existing file.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
SPECS_DIR = REPO_ROOT / "data" / "specs"
AIRCRAFT_DIR = REPO_ROOT / "aircraft"

VALID_FIDELITIES = {"verified", "derived", "estimated"}
REQUIRED_TOP_KEYS = {"id", "name", "units", "sources"}
MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def validate_parameter_dict(
    node: Any, path: str, source_ids: set[str], errors: list[str]
) -> None:
    """Recursively verify fidelity and source references on parameter blocks."""
    if not isinstance(node, dict):
        return

    if "fidelity" in node:
        fidelity = node["fidelity"]
        if fidelity not in VALID_FIDELITIES:
            errors.append(
                f"{path}: invalid fidelity '{fidelity}' (expected one of {sorted(VALID_FIDELITIES)})"
            )
        src = node.get("source")
        if src and src not in source_ids:
            errors.append(f"{path}: unknown source id '{src}'")

    for key, val in node.items():
        if isinstance(val, dict):
            validate_parameter_dict(val, f"{path}.{key}", source_ids, errors)


def validate_specs(errors: list[str]) -> int:
    """Validate all YAML files under data/specs/."""
    spec_files = sorted(SPECS_DIR.glob("*.yaml"))
    if not spec_files:
        errors.append(f"No spec files found in {SPECS_DIR}")
        return 0

    for spec_path in spec_files:
        rel = spec_path.relative_to(REPO_ROOT)
        data = yaml.safe_load(spec_path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            errors.append(f"{rel}: root document must be a YAML mapping")
            continue

        missing = REQUIRED_TOP_KEYS - set(data.keys())
        if missing:
            errors.append(f"{rel}: missing required top-level keys: {sorted(missing)}")

        sources = data.get("sources") or []
        if not isinstance(sources, list) or len(sources) == 0:
            errors.append(f"{rel}: 'sources' must be a non-empty list")
            source_ids: set[str] = set()
        else:
            source_ids = {s["id"] for s in sources if isinstance(s, dict) and "id" in s}

        for section in ("envelope", "architecture", "stations"):
            if section in data:
                validate_parameter_dict(
                    data[section], f"{rel}:{section}", source_ids, errors
                )

    return len(spec_files)


def validate_markdown_links(errors: list[str]) -> int:
    """Verify that local Markdown image links in aircraft/ exist on disk."""
    if not AIRCRAFT_DIR.exists():
        return 0

    md_files = sorted(AIRCRAFT_DIR.rglob("*.md"))
    for md_path in md_files:
        text = md_path.read_text(encoding="utf-8")
        for match in MD_IMAGE_RE.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "#")):
                continue
            resolved = (md_path.parent / target).resolve()
            if not resolved.exists():
                rel_md = md_path.relative_to(REPO_ROOT)
                errors.append(f"{rel_md}: broken image link '{target}'")

    return len(md_files)


def main() -> int:
    errors: list[str] = []
    spec_count = validate_specs(errors)
    md_count = validate_markdown_links(errors)

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: validated {spec_count} spec(s) and {md_count} aircraft Markdown file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
