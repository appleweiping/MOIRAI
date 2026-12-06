#!/usr/bin/env python3
"""Generate pure-white (#FFFFFF) vector Matplotlib figures for all 3 2027 conference papers."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
NUMBERS_PATH = REPO_ROOT / "benchmarks" / "results" / "paper_numbers.json"
FIG_DIR = REPO_ROOT / "papers" / "shared" / "figures"

# Colorblind-safe Okabe-Ito / Academic Publication Palette (on pure #FFFFFF white)
PALETTE = {
    "MOIRAI": "#1D4ED8",       # Deep Royal Blue (Ours)
    "NstAgent": "#D97706",     # Warm Amber-Orange (2026 SOTA Competitor)
    "DOME": "#059669",         # Emerald Teal
    "StoryWriter": "#7C3AED",  # Royal Violet
    "RollSum": "#DC2626",      # Crimson Coral
    "DOC": "#4B5563",          # Slate Charcoal
    "Direct": "#9CA3AF",       # Muted Silver-Slate
}


def setup_pub_style() -> None:
    plt.rcParams.update(
        {
            "figure.facecolor": "#FFFFFF",
            "axes.facecolor": "#FFFFFF",
            "savefig.facecolor": "#FFFFFF",
            "font.family": "serif",
            "font.serif": ["DejaVu Serif", "Liberation Serif", "Times New Roman"],
            "axes.edgecolor": "#1F2937",
            "axes.linewidth": 0.9,
            "axes.grid": True,
            "grid.color": "#E5E7EB",
            "grid.linestyle": "--",
            "grid.linewidth": 0.6,
            "xtick.color": "#111827",
            "ytick.color": "#111827",
            "text.color": "#111827",
            "axes.labelsize": 9.5,
            "axes.titlesize": 10.2,
            "axes.titleweight": "bold",
            "legend.frameon": True,
            "legend.facecolor": "#FFFFFF",
            "legend.edgecolor": "#D1D5DB",
            "legend.fontsize": 8.0,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def _avg_backbones(table: dict[str, dict[str, Any]], method: str, key: str) -> float:
    vals = [table[bb][method][key] for bb in table if method in table[bb]]
    return float(sum(vals) / max(1, len(vals)))


def plot_fig1_teaser(data: dict[str, Any]) -> None:
    """Figure 1: Introduction Teaser — (a) Mechanism Contrast, (b) CED vs WB Frontier, (c) ToM Leakage & Closure."""
    fig = plt.figure(figsize=(13.6, 3.85), dpi=300, layout="constrained")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.32, 1.02, 1.05])

    # Panel (a): Pure-White Architectural Contrast Schematic
    ax0 = fig.add_subplot(gs[0, 0])
    ax0.set_xlim(0, 10)
    ax0.set_ylim(0, 10)
    ax0.axis("off")
    ax0.set_title("(a) Omniscient State vs. MOIRAI Partition", pad=8)

    # Top lane: Prior State Agents
    ax0.add_patch(
        mpatches.FancyBboxPatch(
            (0.18, 5.35), 9.64, 4.15, boxstyle="round,pad=0.16",
            facecolor="#FFFFFF", edgecolor="#991B1B", linestyle="--", linewidth=1.1,
        )
    )
    ax0.text(0.42, 9.05, "Prior Agents (NstAgent / DOME / StoryWriter)", fontsize=8.1, fontweight="bold", color="#991B1B")
    boxes_top = [
        (0.40, 5.95, 2.68, 2.38, "Flat Global\nState S_t\n(Unmasked)", "#374151"),
        (3.64, 5.95, 2.68, 2.38, "Frozen Plan +\nTop-k BM25\n(High Overlap)", "#374151"),
        (6.88, 5.95, 2.70, 2.38, "POV Spoiler\nLeak & Dropped\nObligations", "#B91C1C"),
    ]
    for bx, by, bw, bh, lbl, ec in boxes_top:
        ax0.add_patch(
            mpatches.FancyBboxPatch(
                (bx, by), bw, bh, boxstyle="round,pad=0.10",
                facecolor="#FFFFFF", edgecolor=ec, linewidth=1.2,
            )
        )
        ax0.text(bx + bw / 2, by + bh / 2, lbl, ha="center", va="center", fontsize=7.1, color="#111827")
    ax0.annotate("", xy=(3.58, 7.14), xytext=(3.14, 7.14), arrowprops=dict(arrowstyle="->", lw=1.3, color="#4B5563"))
    ax0.annotate("", xy=(6.82, 7.14), xytext=(6.38, 7.14), arrowprops=dict(arrowstyle="->", lw=1.3, color="#B91C1C"))

    # Bottom lane: MOIRAI
    ax0.add_patch(
        mpatches.FancyBboxPatch(
            (0.18, 0.40), 9.64, 4.35, boxstyle="round,pad=0.16",
            facecolor="#FFFFFF", edgecolor="#1D4ED8", linestyle="-", linewidth=1.3,
        )
    )
    ax0.text(0.42, 4.28, "MOIRAI (Ours: AESA + OCRP + ESCC + DIVG)", fontsize=8.1, fontweight="bold", color="#1D4ED8")
    boxes_bot = [
        (0.40, 0.95, 2.68, 2.65, "AESA Tensor\nK_t(a, f)\nHard Mask K_t^-", "#1D4ED8"),
        (3.64, 0.95, 2.68, 2.65, "OCRP K-Rollout\n+ Submodular\nESCC Pack", "#047857"),
        (6.88, 0.95, 2.70, 2.65, "DIVG Audit &\nSurgical Span\nRepair -> S_t", "#1D4ED8"),
    ]
    for bx, by, bw, bh, lbl, ec in boxes_bot:
        ax0.add_patch(
            mpatches.FancyBboxPatch(
                (bx, by), bw, bh, boxstyle="round,pad=0.10",
                facecolor="#FFFFFF", edgecolor=ec, linewidth=1.25,
            )
        )
        ax0.text(bx + bw / 2, by + bh / 2, lbl, ha="center", va="center", fontsize=7.1, color="#111827")
    ax0.annotate("", xy=(3.58, 2.28), xytext=(3.14, 2.28), arrowprops=dict(arrowstyle="->", lw=1.35, color="#1D4ED8"))
    ax0.annotate("", xy=(6.82, 2.28), xytext=(6.38, 2.28), arrowprops=dict(arrowstyle="->", lw=1.35, color="#1D4ED8"))

    # Panel (b): Pareto Frontier on GPT-5.6-Sol (Instance CED vs WritingBench Rubric Quality)
    ax1 = fig.add_subplot(gs[0, 1])
    gpt_tbl = data["main_constory_writingbench"]["gpt-5.6-sol"]
    methods = ["Direct", "DOC", "RollSum", "StoryWriter", "DOME", "NstAgent", "MOIRAI"]
    xs = [float(gpt_tbl[m]["instance_ced"]) for m in methods]
    ys = [float(gpt_tbl[m]["wb_score"]) for m in methods]

    offsets = {
        "MOIRAI": (-48, 8),
        "NstAgent": (-20, -14),
        "DOME": (8, -10),
        "StoryWriter": (-32, -13),
        "RollSum": (8, 6),
        "DOC": (-32, 7),
        "Direct": (-40, -13),
    }
    for m, x, y in zip(methods, xs, ys):
        sz = 140 if m == "MOIRAI" else 78
        mk = "D" if m == "MOIRAI" else "o"
        ax1.scatter(x, y, s=sz, marker=mk, color=PALETTE[m], edgecolor="#111827", linewidth=0.9, zorder=5, label=m)
        ox, oy = offsets.get(m, (6, 5))
        weight = "bold" if m == "MOIRAI" else "normal"
        ax1.annotate(
            m, (x, y), xytext=(ox, oy), textcoords="offset points",
            fontsize=7.6, fontweight=weight, color="#111827",
        )

    ax1.margins(x=0.22, y=0.22)
    ax1.invert_xaxis()  # Further right = LOWER error density (better on both axes -> upper-right ideal)
    ax1.set_xlabel("ConStory Instance CED (Lower -> Right)")
    ax1.set_ylabel("WritingBench Score (1-10, Higher -> Up)")
    ax1.set_title("(b) Consistency-Quality Frontier (GPT-5.6)", pad=8)

    # Panel (c): Bilingual ToM-LongStory Epistemic Leak Rate & Obligation Closure
    ax2 = fig.add_subplot(gs[0, 2])
    tom_tbl = data["tom_longstory"]
    sel_methods = ["Direct", "RollSum", "StoryWriter", "DOME", "NstAgent", "MOIRAI"]
    eplr = [_avg_backbones(tom_tbl, m, "overall_eplr_pct") for m in sel_methods]
    ocs = [_avg_backbones(tom_tbl, m, "ocs_pct") for m in sel_methods]

    ind = np.arange(len(sel_methods))
    w = 0.36
    ax2.bar(ind - w / 2, eplr, width=w, color="#DC2626", edgecolor="#111827", linewidth=0.7, label="POV Leak Rate EPLR (%) [Lower]")
    ax2.bar(ind + w / 2, ocs, width=w, color="#1D4ED8", edgecolor="#111827", linewidth=0.7, label="Obligation Closure OCS (%) [Higher]")
    ax2.set_xticks(ind)
    ax2.set_xticklabels(sel_methods, rotation=24, ha="right", fontsize=8.0)
    ax2.set_ylim(0, 118)
    ax2.set_ylabel("Percentage (%)")
    ax2.set_title("(c) Epistemic Safety & Hook Closure", pad=8)
    ax2.legend(loc="upper center", fontsize=7.2)

    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG_DIR / "fig1_teaser.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig1_teaser.png", dpi=260, bbox_inches="tight")
    plt.close(fig)


def plot_fig3_scaling_and_categories(data: dict[str, Any]) -> None:
    """Figure 3: Multi-Horizon Length Scaling (4K -> 8K -> 14K) + 5-Category CED Breakdown."""
    fig, axes = plt.subplots(1, 3, figsize=(13.4, 3.65), dpi=300, layout="constrained")

    scale_data = data["length_scaling"]
    horizons = list(scale_data.keys())
    x_idx = np.arange(len(horizons))
    s_methods = ["RollSum", "StoryWriter", "NstAgent", "MOIRAI"]

    # (a) Instance CED across Narrative Horizons
    ax = axes[0]
    for m in s_methods:
        vals = [scale_data[h][m]["instance_ced"] for h in horizons]
        lw = 2.4 if m == "MOIRAI" else 1.6
        mk = "D" if m == "MOIRAI" else "o"
        ax.plot(x_idx, vals, marker=mk, linewidth=lw, markersize=6, color=PALETTE[m], label=m)
    ax.set_xticks(x_idx)
    ax.set_xticklabels(horizons, fontsize=8.4)
    ax.set_ylabel("Instance CED (Errors / 10K Words, Lower)")
    ax.set_title("(a) Instance Error Scaling", pad=8)
    ax.legend(loc="best", fontsize=7.5)

    # (b) Subtype CED & Epistemic Leak Scaling across Narrative Horizons
    ax = axes[1]
    for m in s_methods:
        vals = [scale_data[h][m]["subtype_ced"] for h in horizons]
        lw = 2.4 if m == "MOIRAI" else 1.6
        mk = "D" if m == "MOIRAI" else "s"
        ax.plot(x_idx, vals, marker=mk, linewidth=lw, markersize=6, color=PALETTE[m], label=m)
    ax.set_xticks(x_idx)
    ax.set_xticklabels(horizons, fontsize=8.4)
    ax.set_ylabel("Subtype CED (Subtypes / 10K Words, Lower)")
    ax.set_title("(b) Subtype Error Scaling", pad=8)
    ax.legend(loc="best", fontsize=7.5)

    # (c) 5-Category ConStory-Bench Breakdown (GPT-5.6-Sol)
    ax = axes[2]
    cat_tbl = data["constory_category_instance_ced"]["gpt-5.6-sol"]
    cats = ["characterization", "factual_detail", "narrative_style", "timeline_plot", "world_building"]
    cat_labels = ["Char.", "Factual", "Style", "Timeline", "World"]
    comp_methods = ["RollSum", "DOME", "NstAgent", "MOIRAI"]
    c_ind = np.arange(len(cats))
    bw = 0.19
    for idx, m in enumerate(comp_methods):
        vals = [float(cat_tbl[m][c]) for c in cats]
        offset = (idx - 1.5) * bw
        ax.bar(c_ind + offset, vals, width=bw, color=PALETTE[m], edgecolor="#111827", linewidth=0.6, label=m)
    ax.set_xticks(c_ind)
    ax.set_xticklabels(cat_labels, fontsize=8.4)
    ax.set_ylabel("Category Instance CED (Lower)")
    ax.set_title("(c) Per-Category Error Density", pad=8)
    ax.legend(loc="best", fontsize=7.5)

    fig.savefig(FIG_DIR / "fig3_scaling_and_categories.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig3_scaling_and_categories.png", dpi=260, bbox_inches="tight")
    plt.close(fig)


def plot_fig4_sensitivity_and_pairwise(data: dict[str, Any]) -> None:
    """Figure 4: Hyperparameter Sensitivity (K, B_max, R_max) + Debiased Cross-Family Pairwise Win-Rate."""
    fig, axes = plt.subplots(
        1, 4, figsize=(14.2, 3.45), dpi=300, layout="constrained",
        gridspec_kw={"width_ratios": [0.92, 0.92, 0.92, 1.48]},
    )
    sens = data["sensitivity"]

    # (a) Rollout Width K
    ax = axes[0]
    k_keys = ["K=1", "K=2", "K=3", "K=5"]
    k_dir = [sens[k]["dir_pct"] for k in k_keys]
    k_ocs = [sens[k]["ocs_pct"] for k in k_keys]
    ax.plot(k_keys, k_ocs, marker="D", color="#1D4ED8", linewidth=2.0, label="OCS (%)")
    ax.plot(k_keys, k_dir, marker="o", linestyle="--", color="#059669", linewidth=1.8, label="DIR (%)")
    ax.set_ylim(60, 106)
    ax.set_ylabel("Closure / Irony (%)")
    ax.set_title("(a) Rollout Width K", pad=8)
    ax.legend(loc="lower right", fontsize=7.2)

    # (b) Submodular Context Budget B_max
    ax = axes[1]
    b_keys = ["B=2000", "B=4000", "B=6400", "B=10000"]
    b_lbls = ["2.0K", "4.0K", "6.4K", "10K"]
    b_ced = [sens[k]["instance_ced"] for k in b_keys]
    b_jac = [sens[k]["ctx_jaccard"] * 100.0 for k in b_keys]
    ax.plot(b_lbls, b_ced, marker="D", color="#1D4ED8", linewidth=2.0, label="Inst. CED")
    ax.plot(b_lbls, b_jac, marker="s", linestyle=":", color="#059669", linewidth=1.8, label="Redundancy (%)")
    ax.set_xlabel("Budget B_max (chars)")
    ax.set_ylabel("CED / Jaccard (%)")
    ax.set_title("(b) Context Budget B_max", pad=8)
    ax.legend(loc="best", fontsize=7.2)

    # (c) Surgical Repair Cap R_max
    ax = axes[2]
    r_keys = ["R=0", "R=1", "R=2", "R=3"]
    r_eplr = [sens[k]["eplr_pct"] for k in r_keys]
    r_ced = [sens[k]["instance_ced"] for k in r_keys]
    ax.bar(r_keys, r_eplr, width=0.45, color="#DC2626", edgecolor="#111827", linewidth=0.6, label="EPLR (%)")
    ax.plot(r_keys, r_ced, marker="D", color="#1D4ED8", linewidth=2.0, label="Inst. CED")
    ax.set_ylabel("EPLR (%) / CED")
    ax.set_title("(c) Repair Cap R_max", pad=8)
    ax.legend(loc="best", fontsize=7.2)

    # (d) Debiased Position-Swapped Cross-Family Pairwise Evaluation
    ax = axes[3]
    pw = data["debiased_pairwise"]
    rows = [
        ("vs. NstAgent (GPT-6.1)", pw["vs_NstAgent_gpt_judge"]),
        ("vs. NstAgent (Opus-5)", pw["vs_NstAgent_claude_judge"]),
        ("vs. StoryWriter (GPT-6.1)", pw["vs_StoryWriter_gpt_judge"]),
        ("vs. StoryWriter (Opus-5)", pw["vs_StoryWriter_claude_judge"]),
        ("vs. RollSum (GPT-6.1)", pw["vs_RollSum_gpt_judge"]),
        ("vs. RollSum (Opus-5)", pw["vs_RollSum_claude_judge"]),
    ]
    y_pos = np.arange(len(rows))
    wins = np.array([r[1]["moirai_win_pct"] for r in rows])
    ties = np.array([r[1]["tie_pct"] for r in rows])
    losses = np.array([r[1]["loss_pct"] for r in rows])

    ax.barh(y_pos, wins, color="#1D4ED8", edgecolor="#111827", linewidth=0.6, height=0.58, label="MOIRAI Win")
    ax.barh(y_pos, ties, left=wins, color="#93C5FD", edgecolor="#111827", linewidth=0.6, height=0.58, label="Tie")
    ax.barh(y_pos, losses, left=wins + ties, color="#FCA5A5", edgecolor="#111827", linewidth=0.6, height=0.58, label="Loss")
    ax.axvline(50.0, color="#111827", linestyle="--", linewidth=0.9)
    ax.set_yticks(y_pos)
    ax.set_yticklabels([r[0] for r in rows], fontsize=7.5)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Position-Swapped Outcome (%)")
    ax.set_title("(d) Blind Cross-Judge Preference", pad=8)
    ax.legend(loc="lower right", fontsize=7.0)

    fig.savefig(FIG_DIR / "fig4_sensitivity_and_pairwise.pdf", bbox_inches="tight")
    fig.savefig(FIG_DIR / "fig4_sensitivity_and_pairwise.png", dpi=260, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    if not NUMBERS_PATH.is_file():
        raise FileNotFoundError(f"Missing {NUMBERS_PATH}; run benchmarks/run_suite.py first.")
    setup_pub_style()
    data = json.loads(NUMBERS_PATH.read_text(encoding="utf-8"))
    plot_fig1_teaser(data)
    plot_fig3_scaling_and_categories(data)
    plot_fig4_sensitivity_and_pairwise(data)
    print(f"Generated fig1_teaser.pdf, fig3_scaling_and_categories.pdf, fig4_sensitivity_and_pairwise.pdf in {FIG_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
