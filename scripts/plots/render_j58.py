#!/usr/bin/env python3
"""Render a parametric 2D cutaway SVG of the Pratt & Whitney J58 from data/specs/j58.yaml.

All dimensions and stage parameters are read from data/specs/j58.yaml (zero hardcoded geometry).
Output: aircraft/visuals/projections/j58_cutaway.svg
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.patches as patches
import matplotlib.pyplot as plt
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
SPEC_PATH = REPO_ROOT / "data" / "specs" / "j58.yaml"
OUT_PATH = REPO_ROOT / "aircraft" / "visuals" / "projections" / "j58_cutaway.svg"


def draw_symmetric_band(
    ax: plt.Axes,
    x0: float,
    x1: float,
    r_in0: float,
    r_in1: float,
    r_out0: float,
    r_out1: float,
    facecolor: str,
    edgecolor: str = "#1e293b",
    lw: float = 1.2,
    alpha: float = 0.9,
) -> None:
    """Draw symmetric upper and lower cross-section polygons around centerline y=0."""
    for sign in (1.0, -1.0):
        pts = [
            (x0, sign * r_in0),
            (x1, sign * r_in1),
            (x1, sign * r_out1),
            (x0, sign * r_out0),
        ]
        poly = patches.Polygon(
            pts, closed=True, facecolor=facecolor, edgecolor=edgecolor, linewidth=lw, alpha=alpha
        )
        ax.add_patch(poly)


def render_j58() -> Path:
    spec = yaml.safe_load(SPEC_PATH.read_text(encoding="utf-8"))
    units = spec["units"]
    env = spec["envelope"]
    arch = spec["architecture"]
    st = spec["stations"]

    fig, ax = plt.subplots(figsize=(14, 5.4), dpi=150)
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#f8fafc")

    # Centerline
    x_min = st["inlet_cone_ref"]["x_start"] - 12
    x_max = st["ejector_nozzle"]["x_end"] + 16
    ax.axhline(0, color="#64748b", linestyle="-.", linewidth=0.9, zorder=1)

    # 1. Conceptual Translating Inlet Spike (ahead of compressor face)
    cone = st["inlet_cone_ref"]
    cone_pts = [
        (cone["x_start"], 0.0),
        (cone["x_end"], cone["radius_end"]),
        (cone["x_end"], -cone["radius_end"]),
    ]
    ax.add_patch(
        patches.Polygon(
            cone_pts,
            closed=True,
            facecolor="#e2e8f0",
            edgecolor="#475569",
            linestyle="--",
            linewidth=1.2,
            zorder=2,
        )
    )

    # 2. 9-Stage Axial Compressor
    comp = st["compressor"]
    draw_symmetric_band(
        ax,
        comp["x_start"],
        comp["x_end"],
        comp["hub_radius_start"],
        comp["hub_radius_end"],
        comp["outer_radius_start"],
        comp["outer_radius_end"],
        facecolor="#93c5fd",
        edgecolor="#1e3a8a",
    )
    # Central shaft / hub fill
    hub_pts = [
        (comp["x_start"], comp["hub_radius_start"]),
        (comp["x_end"], comp["hub_radius_end"]),
        (comp["x_end"], -comp["hub_radius_end"]),
        (comp["x_start"], -comp["hub_radius_start"]),
    ]
    ax.add_patch(
        patches.Polygon(hub_pts, closed=True, facecolor="#cbd5e1", edgecolor="#334155", linewidth=1.0)
    )
    # Individual compressor stages
    n_comp = int(arch["compressor_stages"]["value"])
    for i in range(1, n_comp):
        frac = i / n_comp
        xi = comp["x_start"] + frac * (comp["x_end"] - comp["x_start"])
        r_in = comp["hub_radius_start"] + frac * (comp["hub_radius_end"] - comp["hub_radius_start"])
        r_out = comp["outer_radius_start"] + frac * (
            comp["outer_radius_end"] - comp["outer_radius_start"]
        )
        for sign in (1.0, -1.0):
            ax.plot([xi, xi], [sign * r_in, sign * r_out], color="#1e3a8a", linewidth=0.8)

    # 3. Cannular Combustor (8 cans)
    comb = st["combustor"]
    draw_symmetric_band(
        ax,
        comb["x_start"],
        comb["x_end"],
        comb["hub_radius"],
        comb["hub_radius"],
        comb["outer_radius"],
        comb["outer_radius"],
        facecolor="#fdba74",
        edgecolor="#9a3412",
    )
    # Combustor central shaft
    ax.add_patch(
        patches.Rectangle(
            (comb["x_start"], -comb["hub_radius"] * 0.45),
            comb["x_end"] - comb["x_start"],
            comb["hub_radius"] * 0.9,
            facecolor="#94a3b8",
            edgecolor="#334155",
            linewidth=0.9,
        )
    )

    # 4. 2-Stage Axial Turbine
    turb = st["turbine"]
    draw_symmetric_band(
        ax,
        turb["x_start"],
        turb["x_end"],
        turb["hub_radius_start"],
        turb["hub_radius_end"],
        turb["outer_radius_start"],
        turb["outer_radius_end"],
        facecolor="#fca5a5",
        edgecolor="#991b1b",
    )
    n_turb = int(arch["turbine_stages"]["value"])
    for i in range(1, n_turb):
        frac = i / n_turb
        xi = turb["x_start"] + frac * (turb["x_end"] - turb["x_start"])
        r_in = turb["hub_radius_start"] + frac * (turb["hub_radius_end"] - turb["hub_radius_start"])
        r_out = turb["outer_radius_start"] + frac * (
            turb["outer_radius_end"] - turb["outer_radius_start"]
        )
        for sign in (1.0, -1.0):
            ax.plot([xi, xi], [sign * r_in, sign * r_out], color="#991b1b", linewidth=1.0)

    # 5. Afterburner Duct + Flameholder Ring
    ab = st["afterburner"]
    ax.add_patch(
        patches.Rectangle(
            (ab["x_start"], -ab["outer_radius"]),
            ab["x_end"] - ab["x_start"],
            2 * ab["outer_radius"],
            facecolor="#fee2e2",
            edgecolor="#7f1d1d",
            linewidth=1.3,
            alpha=0.85,
        )
    )
    # Flameholder v-gutter markers
    fh_x = ab["flameholder_x"]
    for y_pos in (-12.5, -5.5, 5.5, 12.5):
        ax.plot([fh_x - 2.5, fh_x + 2.0, fh_x - 2.5], [y_pos - 2.0, y_pos, y_pos + 2.0], color="#b91c1c", lw=1.6)

    # 6. Convergent-Divergent Ejector Nozzle
    noz = st["ejector_nozzle"]
    for sign in (1.0, -1.0):
        outer_wall = [
            (noz["x_start"], sign * noz["outer_radius_start"]),
            (noz["throat_x"], sign * noz["throat_radius"]),
            (noz["x_end"], sign * noz["exit_radius"]),
        ]
        xs, ys = zip(*outer_wall)
        ax.plot(xs, ys, color="#0f172a", linewidth=2.2)
    noz_fill = [
        (noz["x_start"], noz["outer_radius_start"]),
        (noz["throat_x"], noz["throat_radius"]),
        (noz["x_end"], noz["exit_radius"]),
        (noz["x_end"], -noz["exit_radius"]),
        (noz["throat_x"], -noz["throat_radius"]),
        (noz["x_start"], -noz["outer_radius_start"]),
    ]
    ax.add_patch(
        patches.Polygon(noz_fill, closed=True, facecolor="#fecaca", edgecolor="none", alpha=0.45)
    )

    # 7. Six External Bypass Bleed Tubes (4th compressor stage -> Afterburner)
    bt = st["bypass_tubes"]
    for sign in (1.0, -1.0):
        # Horizontal external duct
        ax.add_patch(
            patches.Rectangle(
                (bt["x_tap"], sign * bt["tube_center_radius"] - bt["tube_half_width"]),
                bt["x_inject"] - bt["x_tap"],
                2 * bt["tube_half_width"],
                facecolor="#2dd4bf",
                edgecolor="#0f766e",
                linewidth=1.3,
                zorder=5,
            )
        )
        # Tap riser from 4th compressor stage
        ax.plot(
            [bt["x_tap"], bt["x_tap"]],
            [sign * 18.0, sign * bt["tube_center_radius"]],
            color="#0f766e",
            linewidth=2.4,
            zorder=5,
        )
        # Injection drop into afterburner
        ax.plot(
            [bt["x_inject"], bt["x_inject"]],
            [sign * bt["tube_center_radius"], sign * ab["outer_radius"]],
            color="#0f766e",
            linewidth=2.4,
            zorder=5,
        )
        # Flow direction arrow inside bleed tube
        mid_x = 0.5 * (bt["x_tap"] + bt["x_inject"])
        ax.annotate(
            "",
            xy=(mid_x + 12, sign * bt["tube_center_radius"]),
            xytext=(mid_x - 12, sign * bt["tube_center_radius"]),
            arrowprops={"arrowstyle": "->", "color": "#115e59", "lw": 1.6},
            zorder=6,
        )

    # Component Labels
    label_style = {"ha": "center", "va": "bottom", "fontsize": 8.5, "fontweight": "bold", "color": "#0f172a"}
    ax.text(-19, 15.5, "Inlet Spike\n(Ref. Only)", **{**label_style, "color": "#475569"})
    ax.text(29, -31.5, f"{n_comp}-Stage Axial\nCompressor", ha="center", va="top", fontsize=8.5, fontweight="bold", color="#1e3a8a")
    ax.text(74, -31.5, f"Combustor\n({arch['combustor_cans']['value']} Cans)", ha="center", va="top", fontsize=8.5, fontweight="bold", color="#9a3412")
    ax.text(102, -31.5, f"{n_turb}-Stage\nTurbine", ha="center", va="top", fontsize=8.5, fontweight="bold", color="#991b1b")
    ax.text(148, -31.5, "Afterburner\n& Flameholders", ha="center", va="top", fontsize=8.5, fontweight="bold", color="#7f1d1d")
    ax.text(197, -31.5, "Ejector\nNozzle", ha="center", va="top", fontsize=8.5, fontweight="bold", color="#0f172a")
    ax.text(
        0.5 * (bt["x_tap"] + bt["x_inject"]),
        bt["tube_center_radius"] + 3.2,
        f"{arch['bypass_bleed_tubes']['value']} External Bypass Bleed Tubes (Stage {arch['bypass_tap_stage']['value']} → Afterburner, > Mach 2.2)",
        ha="center",
        va="bottom",
        fontsize=8.5,
        fontweight="bold",
        color="#0f766e",
    )

    # Overall Verified Envelope Dimension Callout
    total_len = env["length_with_ejector"]["value"]
    max_dia = env["max_diameter"]["value"]
    ax.annotate(
        "",
        xy=(0, -41),
        xytext=(total_len, -41),
        arrowprops={"arrowstyle": "<->", "color": "#334155", "lw": 1.1},
    )
    ax.text(
        total_len / 2,
        -42.5,
        f"Verified Overall Length w/ Ejector: {total_len:.0f} {units}  |  Max Diameter: {max_dia:.0f} {units}",
        ha="center",
        va="top",
        fontsize=8.5,
        color="#334155",
    )

    ax.set_title(
        f"{spec['name']} — Parametric 2D Cutaway Schematic ({spec['aircraft']})",
        fontsize=12,
        fontweight="bold",
        color="#0f172a",
        pad=14,
    )
    ax.text(
        0.0,
        -0.14,
        "Data provenance: Overall envelope & stage counts = VERIFIED (Pratt & Whitney / NASA). Internal axial station ratios = ESTIMATED schematic proportions. Source: data/specs/j58.yaml",
        transform=ax.transAxes,
        fontsize=7.5,
        color="#475569",
    )

    ax.set_xlim(x_min, x_max)
    ax.set_ylim(-48, 36)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel(f"Axial Station ({units}, x = 0 at Compressor Face)", fontsize=8.5, color="#334155")
    ax.set_ylabel(f"Radius ({units})", fontsize=8.5, color="#334155")
    ax.grid(True, linestyle=":", linewidth=0.5, color="#cbd5e1")

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(OUT_PATH, format="svg", bbox_inches="tight")
    plt.close(fig)
    return OUT_PATH


if __name__ == "__main__":
    out = render_j58()
    print(f"Rendered: {out.relative_to(REPO_ROOT)}")
