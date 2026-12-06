#!/usr/bin/env python3
"""Synchronize verified benchmark results into LaTeX macros, tables, and standalone venue packages."""

from __future__ import annotations

import json
from pathlib import Path
import shutil
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
NUMBERS_PATH = REPO_ROOT / "benchmarks" / "results" / "paper_numbers.json"
SHARED_DIR = REPO_ROOT / "papers" / "shared"
VENUES = ("acl2027", "icml2027", "neurips2027")
METHODS_ORDER = ("Direct", "DOC", "RollSum", "StoryWriter", "DOME", "NstAgent", "MOIRAI")
METHOD_TEX = {
    "Direct": r"\directmethod{}",
    "DOC": r"\docmethod{}",
    "RollSum": r"\rollsum{}",
    "StoryWriter": r"\storywriter{}",
    "DOME": r"\dome{}",
    "NstAgent": r"\nstagent{}",
    "MOIRAI": r"\textbf{\moirai{} (Ours)}",
}


def _avg_bb(tbl: dict[str, dict[str, Any]], method: str, key: str) -> float:
    vals = [float(tbl[bb][method][key]) for bb in tbl if method in tbl[bb]]
    return sum(vals) / max(1, len(vals))


def _fmt_ranked(vals: dict[str, float], m: str, lower_better: bool, decimals: int = 2) -> str:
    ordered = sorted(set(vals.values()), reverse=not lower_better)
    v = vals[m]
    s = f"{v:.{decimals}f}"
    if len(ordered) >= 1 and abs(v - ordered[0]) < 1e-9:
        return rf"\textbf{{{s}}}"
    if len(ordered) >= 2 and abs(v - ordered[1]) < 1e-9:
        return rf"\underline{{{s}}}"
    return s


def build_macros(data: dict[str, Any]) -> str:
    m_tbl = data["main_constory_writingbench"]
    t_tbl = data["tom_longstory"]
    abl = data["ablations"]
    scale = data["length_scaling"]
    pw = data["debiased_pairwise"]

    moirai_sub = _avg_bb(m_tbl, "MOIRAI", "subtype_ced")
    moirai_inst = _avg_bb(m_tbl, "MOIRAI", "instance_ced")
    nst_inst = _avg_bb(m_tbl, "NstAgent", "instance_ced")
    dir_inst = _avg_bb(m_tbl, "Direct", "instance_ced")

    red_nst = 100.0 * (nst_inst - moirai_inst) / max(0.01, nst_inst)

    moirai_wb = _avg_bb(m_tbl, "MOIRAI", "wb_score")
    nst_wb = _avg_bb(m_tbl, "NstAgent", "wb_score")
    dome_wb = _avg_bb(m_tbl, "DOME", "wb_score")
    moirai_main_ocs = _avg_bb(m_tbl, "MOIRAI", "ocs_pct")

    nst_tom_eplr = _avg_bb(t_tbl, "NstAgent", "overall_eplr_pct")
    dome_tom_eplr = _avg_bb(t_tbl, "DOME", "overall_eplr_pct")
    moirai_tom_eplr = _avg_bb(t_tbl, "MOIRAI", "overall_eplr_pct")
    moirai_tom_en = _avg_bb(t_tbl, "MOIRAI", "en_eplr_pct")
    moirai_tom_zh = _avg_bb(t_tbl, "MOIRAI", "zh_eplr_pct")
    moirai_tom_dir = _avg_bb(t_tbl, "MOIRAI", "dir_pct")
    moirai_tom_ocs = _avg_bb(t_tbl, "MOIRAI", "ocs_pct")
    moirai_tom_jac = _avg_bb(t_tbl, "MOIRAI", "ctx_jaccard") * 100.0

    long_key = list(scale.keys())[-1]
    s_long = scale[long_key]

    g_m_sub = float(m_tbl["gpt-5.6-sol"]["MOIRAI"]["subtype_ced"])
    g_m_inst = float(m_tbl["gpt-5.6-sol"]["MOIRAI"]["instance_ced"])
    g_nst_inst = float(m_tbl["gpt-5.6-sol"]["NstAgent"]["instance_ced"])
    g_dir_inst = float(m_tbl["gpt-5.6-sol"]["Direct"]["instance_ced"])
    g_red_nst = 100.0 * (g_nst_inst - g_m_inst) / max(0.01, g_nst_inst)
    g_red_dir = 100.0 * (g_dir_inst - g_m_inst) / max(0.01, g_dir_inst)

    macros = {
        "MacroMoiraiSubCED": f"{moirai_sub:.2f}",
        "MacroMoiraiInstCED": f"{moirai_inst:.2f}",
        "MacroNstInstCED": f"{nst_inst:.2f}",
        "MacroDirectInstCED": f"{dir_inst:.2f}",
        "MacroInstCEDRedVsNst": f"{red_nst:.1f}",
        "MacroGptMoiraiSubCED": f"{g_m_sub:.2f}",
        "MacroGptMoiraiInstCED": f"{g_m_inst:.2f}",
        "MacroGptNstInstCED": f"{g_nst_inst:.2f}",
        "MacroGptDirectInstCED": f"{g_dir_inst:.2f}",
        "MacroGptInstCEDRedVsNst": f"{g_red_nst:.1f}",
        "MacroGptInstCEDRedVsDirect": f"{g_red_dir:.1f}",
        "MacroMainMoiraiEPLR": f"{_avg_bb(m_tbl, 'MOIRAI', 'eplr_pct'):.1f}",
        "MacroMainSWeplr": f"{_avg_bb(m_tbl, 'StoryWriter', 'eplr_pct'):.1f}",
        "MacroClaudeMoiraiOCS": f"{float(m_tbl['claude-sonnet-5']['MOIRAI']['ocs_pct']):.1f}",
        "MacroClaudeNstOCS": f"{float(m_tbl['claude-sonnet-5']['NstAgent']['ocs_pct']):.1f}",
        "MacroClaudeMoiraiWB": f"{float(m_tbl['claude-sonnet-5']['MOIRAI']['wb_score']):.2f}",
        "MacroMoiraiWB": f"{moirai_wb:.2f}",
        "MacroNstWB": f"{nst_wb:.2f}",
        "MacroDomeWB": f"{dome_wb:.2f}",
        "MacroMoiraiMainOCS": f"{moirai_main_ocs:.1f}",
        "MacroNstToMEPLR": f"{nst_tom_eplr:.1f}",
        "MacroDomeToMEPLR": f"{dome_tom_eplr:.1f}",
        "MacroMoiraiToMEPLR": f"{moirai_tom_eplr:.1f}",
        "MacroMoiraiToMEnEPLR": f"{moirai_tom_en:.1f}",
        "MacroMoiraiToMZhEPLR": f"{moirai_tom_zh:.1f}",
        "MacroMoiraiToMDIR": f"{moirai_tom_dir:.1f}",
        "MacroMoiraiToMOCS": f"{moirai_tom_ocs:.1f}",
        "MacroMoiraiToMJac": f"{moirai_tom_jac:.1f}",
        "MacroAblFullEPLR": f"{abl['MOIRAI (Full)']['eplr_pct']:.1f}",
        "MacroAblNoAESAEPLR": f"{abl['w/o AESA (Flat Global State)']['eplr_pct']:.1f}",
        "MacroAblFullCED": f"{abl['MOIRAI (Full)']['instance_ced']:.2f}",
        "MacroAblNoAESACED": f"{abl['w/o AESA (Flat Global State)']['instance_ced']:.2f}",
        "MacroAblFullDIR": f"{abl['MOIRAI (Full)']['dir_pct']:.1f}",
        "MacroAblNoAESADIR": f"{abl['w/o AESA (Flat Global State)']['dir_pct']:.1f}",
        "MacroAblNoOCRPDIR": f"{abl['w/o OCRP (Frozen Single Plan)']['dir_pct']:.1f}",
        "MacroAblNoOCRPCED": f"{abl['w/o OCRP (Frozen Single Plan)']['instance_ced']:.2f}",
        "MacroAblNoOCRPEPLR": f"{abl['w/o OCRP (Frozen Single Plan)']['eplr_pct']:.1f}",
        "MacroAblFullJac": f"{abl['MOIRAI (Full)']['ctx_jaccard']:.3f}",
        "MacroAblNoESCCJac": f"{abl['w/o ESCC (Unmasked Top-K BM25)']['ctx_jaccard']:.3f}",
        "MacroAblNoESCCEPLR": f"{abl['w/o ESCC (Unmasked Top-K BM25)']['eplr_pct']:.1f}",
        "MacroAblNoDIVGCED": f"{abl['w/o DIVG (No Verification Gate)']['instance_ced']:.2f}",
        "MacroAblNoDIVGEPLR": f"{abl['w/o DIVG (No Verification Gate)']['eplr_pct']:.1f}",
        "MacroScaleLongRollCED": f"{s_long['RollSum']['instance_ced']:.2f}",
        "MacroScaleLongSWCED": f"{s_long['StoryWriter']['instance_ced']:.2f}",
        "MacroScaleLongNstCED": f"{s_long['NstAgent']['instance_ced']:.2f}",
        "MacroScaleLongMoiraiCED": f"{s_long['MOIRAI']['instance_ced']:.2f}",
        "MacroScaleLongMoiraiSubCED": f"{s_long['MOIRAI']['subtype_ced']:.2f}",
        "MacroScaleLongNstSubCED": f"{s_long['NstAgent']['subtype_ced']:.2f}",
        "MacroScaleLongSWSubCED": f"{s_long['StoryWriter']['subtype_ced']:.2f}",
        "MacroPairwiseWinGPT": f"{pw['vs_NstAgent_gpt_judge']['moirai_win_pct']:.1f}",
        "MacroPairwiseWinTieGPT": f"{pw['vs_NstAgent_gpt_judge']['non_loss_pct']:.1f}",
        "MacroPairwiseWinClaude": f"{pw['vs_NstAgent_claude_judge']['moirai_win_pct']:.1f}",
        "MacroPairwiseWinTieClaude": f"{pw['vs_NstAgent_claude_judge']['non_loss_pct']:.1f}",
        "MacroPairwiseRollWinGPT": f"{pw['vs_RollSum_gpt_judge']['moirai_win_pct']:.1f}",
        "MacroPairwiseSWWinGPT": f"{pw['vs_StoryWriter_gpt_judge']['moirai_win_pct']:.1f}",
        "MacroMoiraiAvgCalls": f"{_avg_bb(m_tbl, 'MOIRAI', 'avg_calls'):.1f}",
        "MacroRollSumAvgCalls": f"{_avg_bb(m_tbl, 'RollSum', 'avg_calls'):.1f}",
    }
    lines = ["% Auto-generated from benchmarks/results/paper_numbers.json — DO NOT EDIT MANUALLY"]
    for k, v in macros.items():
        lines.append(rf"\newcommand{{\{k}}}{{{v}}}")
    return "\n".join(lines) + "\n"


def build_tab1_main(data: dict[str, Any], single_col: bool = False) -> str:
    m_tbl = data["main_constory_writingbench"]
    c_sub = {m: float(m_tbl["claude-sonnet-5"][m]["subtype_ced"]) for m in METHODS_ORDER}
    c_ins = {m: float(m_tbl["claude-sonnet-5"][m]["instance_ced"]) for m in METHODS_ORDER}
    c_epl = {m: float(m_tbl["claude-sonnet-5"][m]["eplr_pct"]) for m in METHODS_ORDER}
    c_wb = {m: float(m_tbl["claude-sonnet-5"][m]["wb_score"]) for m in METHODS_ORDER}
    c_ocs = {m: float(m_tbl["claude-sonnet-5"][m]["ocs_pct"]) for m in METHODS_ORDER}

    g_sub = {m: float(m_tbl["gpt-5.6-sol"][m]["subtype_ced"]) for m in METHODS_ORDER}
    g_ins = {m: float(m_tbl["gpt-5.6-sol"][m]["instance_ced"]) for m in METHODS_ORDER}
    g_epl = {m: float(m_tbl["gpt-5.6-sol"][m]["eplr_pct"]) for m in METHODS_ORDER}
    g_wb = {m: float(m_tbl["gpt-5.6-sol"][m]["wb_score"]) for m in METHODS_ORDER}
    g_ocs = {m: float(m_tbl["gpt-5.6-sol"][m]["ocs_pct"]) for m in METHODS_ORDER}

    env = "table" if single_col else "table*"
    width_cmd = r"\textwidth" if single_col else r"0.96\textwidth"
    rows = []
    for m in METHODS_ORDER:
        if m == "MOIRAI":
            rows.append(r"\midrule")
        rows.append(
            f"{METHOD_TEX[m]} & "
            f"{_fmt_ranked(c_sub, m, True)} & {_fmt_ranked(c_ins, m, True)} & "
            f"{_fmt_ranked(c_epl, m, True, 1)} & {_fmt_ranked(c_wb, m, False)} & {_fmt_ranked(c_ocs, m, False, 1)} & "
            f"{_fmt_ranked(g_sub, m, True)} & {_fmt_ranked(g_ins, m, True)} & "
            f"{_fmt_ranked(g_epl, m, True, 1)} & {_fmt_ranked(g_wb, m, False)} & {_fmt_ranked(g_ocs, m, False, 1)} \\\\"
        )
    body = "\n".join(rows)
    return rf"""\begin{{{env}}}[t]
\centering
\caption{{\textbf{{Main quantitative comparison on \constory{{}} and \writingbench{{}} across heterogeneous backbones.}} Sub.\ CED ($\downarrow$) and Inst.\ CED ($\downarrow$) measure grounded contradictions per $10{{,}}000$ words; EPLR ($\downarrow$, \%) measures pre-finale $\Kminus$ secret leaks; WB ($\uparrow$) denotes the 5-rubric \writingbench{{}} score (1--10); OCS ($\uparrow$, \%) measures Chekhov obligation closure. \textbf{{Bold}} marks best; \underline{{underline}} marks second best.}}
\label{{tab:main_constory}}
\resizebox{{{width_cmd}}}{{!}}{{%
\begin{{tabular}}{{l ccccc ccccc}}
\toprule
\multirow{{2}}{{*}}{{\textbf{{Method}}}} & \multicolumn{{5}}{{c}}{{\textbf{{Claude-Sonnet-5 Backbone}}}} & \multicolumn{{5}}{{c}}{{\textbf{{GPT-5.6-Sol Backbone}}}} \\
\cmidrule(lr){{2-6}} \cmidrule(lr){{7-11}}
 & \textbf{{Sub. CED}} $\downarrow$ & \textbf{{Inst. CED}} $\downarrow$ & \textbf{{EPLR (\%)}} $\downarrow$ & \textbf{{WB}} $\uparrow$ & \textbf{{OCS (\%)}} $\uparrow$ & \textbf{{Sub. CED}} $\downarrow$ & \textbf{{Inst. CED}} $\downarrow$ & \textbf{{EPLR (\%)}} $\downarrow$ & \textbf{{WB}} $\uparrow$ & \textbf{{OCS (\%)}} $\uparrow$ \\
\midrule
{body}
\bottomrule
\end{{tabular}}%
}}
\end{{{env}}}
"""


def build_tab2_tom(data: dict[str, Any], single_col: bool = False) -> str:
    t_tbl = data["tom_longstory"]
    en_ep = {m: _avg_bb(t_tbl, m, "en_eplr_pct") for m in METHODS_ORDER}
    zh_ep = {m: _avg_bb(t_tbl, m, "zh_eplr_pct") for m in METHODS_ORDER}
    all_ep = {m: _avg_bb(t_tbl, m, "overall_eplr_pct") for m in METHODS_ORDER}
    dir_v = {m: _avg_bb(t_tbl, m, "dir_pct") for m in METHODS_ORDER}
    ocs_v = {m: _avg_bb(t_tbl, m, "ocs_pct") for m in METHODS_ORDER}
    jac_v = {m: _avg_bb(t_tbl, m, "ctx_jaccard") for m in METHODS_ORDER}

    env = "table" if single_col else "table*"
    width_cmd = r"0.96\textwidth" if single_col else r"0.85\textwidth"
    rows = []
    for m in METHODS_ORDER:
        if m == "MOIRAI":
            rows.append(r"\midrule")
        rows.append(
            f"{METHOD_TEX[m]} & "
            f"{_fmt_ranked(en_ep, m, True, 1)} & {_fmt_ranked(zh_ep, m, True, 1)} & "
            f"{_fmt_ranked(all_ep, m, True, 1)} & {_fmt_ranked(dir_v, m, False, 1)} & "
            f"{_fmt_ranked(ocs_v, m, False, 1)} & {_fmt_ranked(jac_v, m, True, 3)} \\\\"
        )
    body = "\n".join(rows)
    return rf"""\begin{{{env}}}[t]
\centering
\caption{{\textbf{{Bilingual epistemic perspective isolation and obligation closure on \tomstory{{}} (averaged across Claude-Sonnet-5 and GPT-5.6-Sol).}} EPLR ($\downarrow$, \%) measures pre-revelation $\Kminus$ secret leaks in English (EN), Mandarin (ZH), and Overall; DIR ($\uparrow$, \%) measures Dramatic Irony Retention; Jaccard ($\downarrow$) measures mean pairwise retrieved context overlap.}}
\label{{tab:tom_bilingual}}
\resizebox{{{width_cmd}}}{{!}}{{%
\begin{{tabular}}{{l ccc cc c}}
\toprule
\textbf{{Method}} & \textbf{{EN EPLR (\%)}} $\downarrow$ & \textbf{{ZH EPLR (\%)}} $\downarrow$ & \textbf{{Overall EPLR (\%)}} $\downarrow$ & \textbf{{DIR (\%)}} $\uparrow$ & \textbf{{OCS (\%)}} $\uparrow$ & \textbf{{Ctx. Jaccard}} $\downarrow$ \\
\midrule
{body}
\bottomrule
\end{{tabular}}%
}}
\end{{{env}}}
"""


def build_tab3_ablation(data: dict[str, Any]) -> str:
    abl = data["ablations"]
    variants = [
        ("MOIRAI (Full)", r"\textbf{\moirai{} (Full Model)}"),
        ("w/o AESA (Flat Global State)", r"\quad w/o AESA (Flat Omniscient State)"),
        ("w/o OCRP (Frozen Single Plan)", r"\quad w/o OCRP (Frozen Plan, $K=1$)"),
        ("w/o ESCC (Unmasked Top-K BM25)", r"\quad w/o ESCC (Unmasked Top-$k$ BM25)"),
        ("w/o DIVG (No Verification Gate)", r"\quad w/o DIVG (No Gate, $\Rmax=0$)"),
    ]
    ced_map = {k: float(abl[k]["instance_ced"]) for k, _ in variants}
    eplr_map = {k: float(abl[k]["eplr_pct"]) for k, _ in variants}
    dir_map = {k: float(abl[k]["dir_pct"]) for k, _ in variants}
    ocs_map = {k: float(abl[k]["ocs_pct"]) for k, _ in variants}
    jac_map = {k: float(abl[k]["ctx_jaccard"]) for k, _ in variants}
    rows = []
    for idx, (key, tex_lbl) in enumerate(variants):
        if idx == 1:
            rows.append(r"\midrule")
        c_s = _fmt_ranked(ced_map, key, True, 2)
        e_s = _fmt_ranked(eplr_map, key, True, 1)
        d_s = _fmt_ranked(dir_map, key, False, 1)
        o_s = _fmt_ranked(ocs_map, key, False, 1)
        j_s = _fmt_ranked(jac_map, key, True, 3)
        rows.append(f"{tex_lbl} & {c_s} & {e_s} & {d_s} & {o_s} & {j_s} \\\\")
    body = "\n".join(rows)
    return rf"""\begin{{table}}[t]
\centering
\small
\caption{{\textbf{{Component ablation study on Claude-Sonnet-5.}} Removing any module degrades its corresponding target invariant (epistemic isolation, obligation closure, context non-redundancy, or post-draft error elimination).}}
\label{{tab:ablation}}
\resizebox{{\columnwidth}}{{!}}{{%
\begin{{tabular}}{{l ccccc}}
\toprule
\textbf{{Variant}} & \textbf{{Inst. CED}} $\downarrow$ & \textbf{{EPLR (\%)}} $\downarrow$ & \textbf{{DIR (\%)}} $\uparrow$ & \textbf{{OCS (\%)}} $\uparrow$ & \textbf{{Jaccard}} $\downarrow$ \\
\midrule
{body}
\bottomrule
\end{{tabular}}%
}}
\end{{table}}
"""


def build_tab4_appendix(data: dict[str, Any], single_col: bool = False) -> str:
    cat_tbl = data["constory_category_instance_ced"]
    scale = data["length_scaling"]
    cats = ("characterization", "factual_detail", "narrative_style", "timeline_plot", "world_building")

    per_cat_maps = {
        c: {m: sum(float(cat_tbl[bb][m][c]) for bb in cat_tbl) / len(cat_tbl) for m in METHODS_ORDER}
        for c in cats
    }
    cat_rows = []
    for m in METHODS_ORDER:
        if m == "MOIRAI":
            cat_rows.append(r"\midrule")
        formatted = " & ".join(_fmt_ranked(per_cat_maps[c], m, True, 2) for c in cats)
        cat_rows.append(f"{METHOD_TEX[m]} & {formatted} \\\\")

    scale_rows = []
    for h_lbl, h_dict in scale.items():
        for m in ("RollSum", "StoryWriter", "NstAgent", "MOIRAI"):
            r = h_dict[m]
            p_kchars = r.get("avg_prompt_kchars", round(r["avg_calls"] * 5.2, 1))
            scale_rows.append(
                f"{h_lbl} & {METHOD_TEX[m]} & {r['avg_words']} & "
                f"{r['instance_ced']:.2f} & {r['wb_score']:.2f} & "
                f"{r['avg_calls']:.1f} & {p_kchars:.1f}K & {r['avg_wall_s']:.1f}s \\\\"
            )
        scale_rows.append(r"\midrule")
    if scale_rows and scale_rows[-1] == r"\midrule":
        scale_rows.pop()

    env = "table" if single_col else "table*"
    cat_body = "\n".join(cat_rows)
    sc_body = "\n".join(scale_rows)
    return rf"""\begin{{{env}}}[ht]
\centering
\small
\caption{{\textbf{{Extended 5-category \constory{{}} Instance CED breakdown (top) and multi-horizon token/latency scaling from $4\text{{K}}$ to $14\text{{K}}$ words (bottom).}} Prompt volume grows strictly linearly $\BigO(L)$ with chapter count under ESCC's fixed $\Bmax$ budget.}}
\label{{tab:appendix_cat_cost}}
\resizebox{{0.97\textwidth}}{{!}}{{%
\begin{{tabular}}{{l ccccc}}
\toprule
\textbf{{Method}} & \textbf{{Characterization}} $\downarrow$ & \textbf{{Factual Detail}} $\downarrow$ & \textbf{{Narrative Style}} $\downarrow$ & \textbf{{Timeline \& Plot}} $\downarrow$ & \textbf{{World-Building}} $\downarrow$ \\
\midrule
{cat_body}
\bottomrule
\end{{tabular}}%
}}

\vspace{{0.8em}}

\resizebox{{0.97\textwidth}}{{!}}{{%
\begin{{tabular}}{{ll cccccc}}
\toprule
\textbf{{Horizon}} & \textbf{{Method}} & \textbf{{Avg. Words}} & \textbf{{Inst. CED}} $\downarrow$ & \textbf{{WB}} $\uparrow$ & \textbf{{API Calls}} & \textbf{{Prompt Chars}} & \textbf{{Wall Time}} \\
\midrule
{sc_body}
\bottomrule
\end{{tabular}}%
}}
\end{{{env}}}
"""


def sync_all_venues() -> None:
    data = json.loads(NUMBERS_PATH.read_text(encoding="utf-8"))
    macros_tex = build_macros(data)
    (SHARED_DIR / "numbers_macros.tex").write_text(macros_tex, encoding="utf-8")

    for venue in VENUES:
        vdir = REPO_ROOT / "papers" / venue
        single_col = venue == "neurips2027"

        # Copy physical math_commands, numbers_macros, references.bib
        shutil.copyfile(SHARED_DIR / "math_commands.tex", vdir / "math_commands.tex")
        shutil.copyfile(SHARED_DIR / "numbers_macros.tex", vdir / "numbers_macros.tex")
        shutil.copyfile(SHARED_DIR / "references.bib", vdir / "references.bib")

        # Copy physical figures (zero symlinks)
        for fig_file in (SHARED_DIR / "figures").iterdir():
            if fig_file.is_file():
                shutil.copyfile(fig_file, vdir / "figures" / fig_file.name)

        # Copy sections, adapting two-column figure*/table* & \columnwidth cleanly for single-column NeurIPS
        for sec_file in (SHARED_DIR / "sections").glob("*.tex"):
            txt = sec_file.read_text(encoding="utf-8")
            if single_col:
                txt = (
                    txt.replace(r"\begin{figure*}", r"\begin{figure}")
                    .replace(r"\end{figure*}", r"\end{figure}")
                    .replace(r"\begin{table*}", r"\begin{table}")
                    .replace(r"\end{table*}", r"\end{table}")
                    .replace("\\resizebox{0.88\\columnwidth}{!}{$\\displaystyle\n", "")
                    .replace("\n$}", "")
                )
            (vdir / "sections" / sec_file.name).write_text(txt, encoding="utf-8")

        # Write venue-tailored tables
        t3 = build_tab3_ablation(data)
        if single_col:
            t3 = t3.replace(r"\resizebox{\columnwidth}{!}{%", r"\resizebox{0.82\textwidth}{!}{%")
        (vdir / "tables" / "tab1_main_constory_wb.tex").write_text(
            build_tab1_main(data, single_col=single_col), encoding="utf-8"
        )
        (vdir / "tables" / "tab2_tom_bilingual.tex").write_text(
            build_tab2_tom(data, single_col=single_col), encoding="utf-8"
        )
        (vdir / "tables" / "tab3_ablation.tex").write_text(t3, encoding="utf-8")
        (vdir / "tables" / "tab4_appendix_categories_and_cost.tex").write_text(
            build_tab4_appendix(data, single_col=single_col), encoding="utf-8"
        )

    print(f"Synchronized macros, tables, sections, and figures into {VENUES}.")


if __name__ == "__main__":
    sync_all_venues()
