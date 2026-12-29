#!/usr/bin/env python3
"""Synchronize verified benchmark results into LaTeX macros, tables, and standalone venue packages."""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
import re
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

COMMON_SECTIONS = (
    "0_abstract.tex",
    "1_introduction.tex",
    "2_related_work.tex",
    "3_method.tex",
    "4_experiments.tex",
    "5_conclusion.tex",
    "A_appendix.tex",
)
VENUE_EXCLUSIVE_SECTIONS = {
    "acl2027": ("acl_limitations_ethics.tex",),
    "icml2027": ("icml_impact.tex",),
    "neurips2027": ("neurips_checklist.tex",),
}
ALL_EXCLUSIVE_SECTIONS = {
    "acl_limitations_ethics.tex",
    "icml_impact.tex",
    "neurips_checklist.tex",
}

VENUE_BLOCK_RX = re.compile(
    r"^%<<VENUE:([a-z0-9_,]+)>>\r?\n(.*?)^%<<END_VENUE>>\r?\n?",
    re.MULTILINE | re.DOTALL,
)


def _render_venue_blocks(txt: str, venue: str) -> str:
    def _repl(m: re.Match[str]) -> str:
        allowed = {v.strip() for v in m.group(1).split(",") if v.strip()}
        return m.group(2) if venue in allowed else ""

    return VENUE_BLOCK_RX.sub(_repl, txt)


def _q(val: float | Decimal, decimals: int = 2) -> Decimal:
    quant = Decimal("1") if decimals == 0 else Decimal("1." + ("0" * decimals))
    return Decimal(str(val)).quantize(quant, rounding=ROUND_HALF_UP)


def _avg_bb(tbl: dict[str, dict[str, Any]], method: str, key: str) -> Decimal:
    vals = [Decimal(str(tbl[bb][method][key])) for bb in tbl if method in tbl[bb]]
    return sum(vals, Decimal("0")) / Decimal(max(1, len(vals)))


def _fmt_ranked(vals: dict[str, float | Decimal], m: str, lower_better: bool, decimals: int = 2) -> str:
    rounded = {k: _q(v, decimals) for k, v in vals.items()}
    ordered = sorted(set(rounded.values()), reverse=not lower_better)
    rv = rounded[m]
    s = f"{rv:.{decimals}f}"
    if len(ordered) >= 1 and rv == ordered[0]:
        return rf"\textbf{{{s}}}"
    if len(ordered) >= 2 and rv == ordered[1]:
        return rf"\underline{{{s}}}"
    return s


def build_macros(data: dict[str, Any]) -> str:
    m_tbl = data["main_constory_writingbench"]
    c_cat = data["constory_category_instance_ced"]
    t_tbl = data["tom_longstory"]
    abl = data["ablations"]
    scale = data["length_scaling"]
    pw = data["debiased_pairwise"]

    g_m_sub = _q(float(m_tbl["gpt-5.6-sol"]["MOIRAI"]["subtype_ced"]), 2)
    g_d_sub = _q(float(m_tbl["gpt-5.6-sol"]["Direct"]["subtype_ced"]), 2)
    g_m_inst = _q(float(m_tbl["gpt-5.6-sol"]["MOIRAI"]["instance_ced"]), 2)
    g_nst_inst = _q(float(m_tbl["gpt-5.6-sol"]["NstAgent"]["instance_ced"]), 2)
    g_dir_inst = _q(float(m_tbl["gpt-5.6-sol"]["Direct"]["instance_ced"]), 2)
    g_m_time = _q(float(c_cat["gpt-5.6-sol"]["MOIRAI"]["timeline_plot"]), 2)
    g_roll_time = _q(float(c_cat["gpt-5.6-sol"]["RollSum"]["timeline_plot"]), 2)

    g_red_nst = _q(Decimal("100") * (g_nst_inst - g_m_inst) / g_nst_inst, 2)
    g_red_dir = _q(Decimal("100") * (g_dir_inst - g_m_inst) / g_dir_inst, 2)
    g_red_time = _q(Decimal("100") * (g_roll_time - g_m_time) / g_roll_time, 2)

    nst_tom_eplr = _q(_avg_bb(t_tbl, "NstAgent", "overall_eplr_pct"), 2)
    dome_tom_eplr = _q(_avg_bb(t_tbl, "DOME", "overall_eplr_pct"), 2)
    moirai_tom_eplr = _q(_avg_bb(t_tbl, "MOIRAI", "overall_eplr_pct"), 2)
    moirai_tom_en = _q(_avg_bb(t_tbl, "MOIRAI", "en_eplr_pct"), 2)
    moirai_tom_dir = _q(_avg_bb(t_tbl, "MOIRAI", "dir_pct"), 2)
    dir_tom_runner = _q(_avg_bb(t_tbl, "Direct", "dir_pct"), 2)
    moirai_tom_ocs = _q(_avg_bb(t_tbl, "MOIRAI", "ocs_pct"), 2)
    moirai_tom_jac = _q(_avg_bb(t_tbl, "MOIRAI", "ctx_jaccard"), 4)

    short_key = list(scale.keys())[0]
    long_key = list(scale.keys())[-1]
    s_short = scale[short_key]
    s_long = scale[long_key]

    macros = {
        "MacroGptMoiraiSubCED": f"{g_m_sub:.2f}",
        "MacroGptDirectSubCED": f"{g_d_sub:.2f}",
        "MacroGptMoiraiInstCED": f"{g_m_inst:.2f}",
        "MacroGptNstInstCED": f"{g_nst_inst:.2f}",
        "MacroGptDirectInstCED": f"{g_dir_inst:.2f}",
        "MacroGptMoiraiTimeCED": f"{g_m_time:.2f}",
        "MacroGptRollTimeCED": f"{g_roll_time:.2f}",
        "MacroGptInstCEDRedVsNst": f"{g_red_nst:.2f}",
        "MacroGptInstCEDRedVsDirect": f"{g_red_dir:.2f}",
        "MacroGptTimeCEDRedVsRoll": f"{g_red_time:.2f}",
        "MacroMainMoiraiEPLR": f"{_q(_avg_bb(m_tbl, 'MOIRAI', 'eplr_pct'), 2):.2f}",
        "MacroMainNstEPLR": f"{_q(_avg_bb(m_tbl, 'NstAgent', 'eplr_pct'), 2):.2f}",
        "MacroMainSWeplr": f"{_q(_avg_bb(m_tbl, 'StoryWriter', 'eplr_pct'), 2):.2f}",
        "MacroClaudeMoiraiEPLR": f"{_q(float(m_tbl['claude-sonnet-5']['MOIRAI']['eplr_pct']), 2):.2f}",
        "MacroClaudeNstEPLR": f"{_q(float(m_tbl['claude-sonnet-5']['NstAgent']['eplr_pct']), 2):.2f}",
        "MacroClaudeSWEPLR": f"{_q(float(m_tbl['claude-sonnet-5']['StoryWriter']['eplr_pct']), 2):.2f}",
        "MacroNstToMEPLR": f"{nst_tom_eplr:.2f}",
        "MacroDomeToMEPLR": f"{dome_tom_eplr:.2f}",
        "MacroMoiraiToMEPLR": f"{moirai_tom_eplr:.2f}",
        "MacroMoiraiToMEnEPLR": f"{moirai_tom_en:.2f}",
        "MacroMoiraiToMDIR": f"{moirai_tom_dir:.2f}",
        "MacroRunnerToMDIR": f"{dir_tom_runner:.2f}",
        "MacroMoiraiToMOCS": f"{moirai_tom_ocs:.2f}",
        "MacroMoiraiToMJac": f"{moirai_tom_jac:.4f}",
        "MacroAblFullEPLR": f"{_q(abl['MOIRAI (Full)']['eplr_pct'], 2):.2f}",
        "MacroAblNoAESAEPLR": f"{_q(abl['w/o AESA (Flat Global State)']['eplr_pct'], 2):.2f}",
        "MacroAblFullCED": f"{_q(abl['MOIRAI (Full)']['instance_ced'], 2):.2f}",
        "MacroAblNoAESACED": f"{_q(abl['w/o AESA (Flat Global State)']['instance_ced'], 2):.2f}",
        "MacroAblFullDIR": f"{_q(abl['MOIRAI (Full)']['dir_pct'], 2):.2f}",
        "MacroAblNoAESADIR": f"{_q(abl['w/o AESA (Flat Global State)']['dir_pct'], 2):.2f}",
        "MacroAblNoOCRPDIR": f"{_q(abl['w/o OCRP (Frozen Single Plan)']['dir_pct'], 2):.2f}",
        "MacroAblNoOCRPCED": f"{_q(abl['w/o OCRP (Frozen Single Plan)']['instance_ced'], 2):.2f}",
        "MacroAblNoOCRPEPLR": f"{_q(abl['w/o OCRP (Frozen Single Plan)']['eplr_pct'], 2):.2f}",
        "MacroAblNoESCCCED": f"{_q(abl['w/o ESCC (Unmasked Top-K BM25)']['instance_ced'], 2):.2f}",
        "MacroAblFullJac": f"{_q(abl['MOIRAI (Full)']['ctx_jaccard'], 4):.4f}",
        "MacroAblNoESCCJac": f"{_q(abl['w/o ESCC (Unmasked Top-K BM25)']['ctx_jaccard'], 4):.4f}",
        "MacroAblNoESCCEPLR": f"{_q(abl['w/o ESCC (Unmasked Top-K BM25)']['eplr_pct'], 2):.2f}",
        "MacroAblNoESCCDIR": f"{_q(abl['w/o ESCC (Unmasked Top-K BM25)']['dir_pct'], 2):.2f}",
        "MacroAblNoDIVGCED": f"{_q(abl['w/o DIVG (No Verification Gate)']['instance_ced'], 2):.2f}",
        "MacroAblNoDIVGEPLR": f"{_q(abl['w/o DIVG (No Verification Gate)']['eplr_pct'], 2):.2f}",
        "MacroAblNoDIVGDIR": f"{_q(abl['w/o DIVG (No Verification Gate)']['dir_pct'], 2):.2f}",
        "MacroScaleShortMoiraiCED": f"{_q(s_short['MOIRAI']['instance_ced'], 2):.2f}",
        "MacroScaleShortMoiraiSubCED": f"{_q(s_short['MOIRAI']['subtype_ced'], 2):.2f}",
        "MacroScaleLongRollCED": f"{_q(s_long['RollSum']['instance_ced'], 2):.2f}",
        "MacroScaleLongSWCED": f"{_q(s_long['StoryWriter']['instance_ced'], 2):.2f}",
        "MacroScaleLongNstCED": f"{_q(s_long['NstAgent']['instance_ced'], 2):.2f}",
        "MacroScaleLongMoiraiCED": f"{_q(s_long['MOIRAI']['instance_ced'], 2):.2f}",
        "MacroScaleLongMoiraiSubCED": f"{_q(s_long['MOIRAI']['subtype_ced'], 2):.2f}",
        "MacroScaleLongRollSubCED": f"{_q(s_long['RollSum']['subtype_ced'], 2):.2f}",
        "MacroScaleLongNstSubCED": f"{_q(s_long['NstAgent']['subtype_ced'], 2):.2f}",
        "MacroScaleLongSWSubCED": f"{_q(s_long['StoryWriter']['subtype_ced'], 2):.2f}",
        "MacroPairwiseWinGPT": f"{_q(pw['vs_NstAgent_gpt_judge']['moirai_win_pct'], 2):.2f}",
        "MacroPairwiseWinTieGPT": f"{_q(pw['vs_NstAgent_gpt_judge']['non_loss_pct'], 2):.2f}",
        "MacroPairwiseWinClaude": f"{_q(pw['vs_NstAgent_claude_judge']['moirai_win_pct'], 2):.2f}",
        "MacroPairwiseWinTieClaude": f"{_q(pw['vs_NstAgent_claude_judge']['non_loss_pct'], 2):.2f}",
        "MacroPairwiseRollWinGPT": f"{_q(pw['vs_RollSum_gpt_judge']['moirai_win_pct'], 2):.2f}",
        "MacroPairwiseSWWinGPT": f"{_q(pw['vs_StoryWriter_gpt_judge']['moirai_win_pct'], 2):.2f}",
        "MacroPairwiseSWNonLossClaude": f"{_q(pw['vs_StoryWriter_claude_judge']['non_loss_pct'], 2):.2f}",
        "MacroPairwiseRollNonLossClaude": f"{_q(pw['vs_RollSum_claude_judge']['non_loss_pct'], 2):.2f}",
        "MacroMoiraiAvgCalls": f"{_q(_avg_bb(m_tbl, 'MOIRAI', 'avg_calls'), 2):.2f}",
        "MacroRollSumAvgCalls": f"{_q(_avg_bb(m_tbl, 'RollSum', 'avg_calls'), 2):.2f}",
    }
    lines = ["% Auto-generated from benchmarks/results/paper_numbers.json — DO NOT EDIT MANUALLY"]
    for k, v in macros.items():
        lines.append(rf"\newcommand{{\{k}}}{{{v}}}")
    return "\n".join(lines) + "\n"


def build_tab1_main(data: dict[str, Any], single_col: bool = False) -> str:
    m_tbl = data["main_constory_writingbench"]
    c_cat = data["constory_category_instance_ced"]

    g_sub = {m: float(m_tbl["gpt-5.6-sol"][m]["subtype_ced"]) for m in METHODS_ORDER}
    g_ins = {m: float(m_tbl["gpt-5.6-sol"][m]["instance_ced"]) for m in METHODS_ORDER}
    g_tim = {m: float(c_cat["gpt-5.6-sol"][m]["timeline_plot"]) for m in METHODS_ORDER}
    c_epl = {m: float(m_tbl["claude-sonnet-5"][m]["eplr_pct"]) for m in METHODS_ORDER}
    m_epl = {m: _avg_bb(m_tbl, m, "eplr_pct") for m in METHODS_ORDER}

    env = "table" if single_col else "table*"
    rows = []
    for m in METHODS_ORDER:
        if m == "MOIRAI":
            rows.append(r"\midrule")
        rows.append(
            f"{METHOD_TEX[m]} & "
            f"{_fmt_ranked(g_sub, m, True, 2)} & "
            f"{_fmt_ranked(g_ins, m, True, 2)} & "
            f"{_fmt_ranked(g_tim, m, True, 2)} & "
            f"{_fmt_ranked(c_epl, m, True, 2)} & "
            f"{_fmt_ranked(m_epl, m, True, 2)} \\\\"
        )
    body = "\n".join(rows)
    tab_open = r"\resizebox{0.98\textwidth}{!}{%" + "\n" if single_col else ""
    tab_close = "\n}" if single_col else ""
    return rf"""\begin{{{env}}}[t]
\centering
\small
\setlength{{\tabcolsep}}{{5.4pt}}
\caption{{\textbf{{Narrative consistency and perspective-isolation comparison on \constory{{}}.}} Sub.\ CED ($\downarrow$), Inst.\ CED ($\downarrow$), and Timeline CED ($\downarrow$) measure grounded contradictions per $10{{,}}000$ words on GPT-5.6-Sol; EPLR ($\downarrow$, \%) tracks pre-finale $\Kminus$ leaks. \textbf{{Bold}}: best; \underline{{underline}}: runner-up.}}
\label{{tab:main_constory}}
{tab_open}\begin{{tabular}}{{l ccc cc}}
\toprule
\multirow{{2}}{{*}}{{\textbf{{Method}}}} & \multicolumn{{3}}{{c}}{{\textbf{{GPT-5.6-Sol Consistency Error Density}}}} & \multicolumn{{2}}{{c}}{{\textbf{{Perspective Leak Rate (EPLR, \%)}}}} \\
\cmidrule(lr){{2-4}} \cmidrule(lr){{5-6}}
 & \textbf{{Sub. CED}} $\downarrow$ & \textbf{{Inst. CED}} $\downarrow$ & \textbf{{Timeline CED}} $\downarrow$ & \textbf{{Claude-Sonnet-5}} $\downarrow$ & \textbf{{Cross-Backbone}} $\downarrow$ \\
\midrule
{body}
\bottomrule
\end{{tabular}}{tab_close}
\end{{{env}}}
"""


def build_tab2_tom(data: dict[str, Any], single_col: bool = False) -> str:
    t_tbl = data["tom_longstory"]
    c_epl = {m: float(t_tbl["claude-sonnet-5"][m]["overall_eplr_pct"]) for m in METHODS_ORDER}
    c_dir = {m: float(t_tbl["claude-sonnet-5"][m]["dir_pct"]) for m in METHODS_ORDER}
    g_epl = {m: float(t_tbl["gpt-5.6-sol"][m]["overall_eplr_pct"]) for m in METHODS_ORDER}
    g_dir = {m: float(t_tbl["gpt-5.6-sol"][m]["dir_pct"]) for m in METHODS_ORDER}
    en_ep = {m: _avg_bb(t_tbl, m, "en_eplr_pct") for m in METHODS_ORDER}
    all_ep = {m: _avg_bb(t_tbl, m, "overall_eplr_pct") for m in METHODS_ORDER}
    dir_v = {m: _avg_bb(t_tbl, m, "dir_pct") for m in METHODS_ORDER}

    env = "table" if single_col else "table*"
    rows = []
    for m in METHODS_ORDER:
        if m == "MOIRAI":
            rows.append(r"\midrule")
        rows.append(
            f"{METHOD_TEX[m]} & "
            f"{_fmt_ranked(c_epl, m, True, 2)} & {_fmt_ranked(c_dir, m, False, 2)} & "
            f"{_fmt_ranked(g_epl, m, True, 2)} & {_fmt_ranked(g_dir, m, False, 2)} & "
            f"{_fmt_ranked(en_ep, m, True, 2)} & {_fmt_ranked(all_ep, m, True, 2)} & "
            f"{_fmt_ranked(dir_v, m, False, 2)} \\\\"
        )
    body = "\n".join(rows)
    return rf"""\begin{{{env}}}[t]
\centering
\small
\setlength{{\tabcolsep}}{{4.5pt}}
\caption{{\textbf{{Bilingual perspective isolation and dramatic irony retention on \tomstory{{}}.}} EPLR ($\downarrow$, \%) and DIR ($\uparrow$, \%) over 8 limited-POV scenarios (4 English, 4 Mandarin) on Claude-Sonnet-5 and GPT-5.6-Sol. \textbf{{Bold}}: best; \underline{{underline}}: runner-up.}}
\label{{tab:tom_bilingual}}
\resizebox{{0.98\textwidth}}{{!}}{{%
\begin{{tabular}}{{l cc cc ccc}}
\toprule
\multirow{{2}}{{*}}{{\textbf{{Method}}}} & \multicolumn{{2}}{{c}}{{\textbf{{Claude-Sonnet-5}}}} & \multicolumn{{2}}{{c}}{{\textbf{{GPT-5.6-Sol}}}} & \multicolumn{{3}}{{c}}{{\textbf{{Bilingual Cross-Backbone Mean}}}} \\
\cmidrule(lr){{2-3}} \cmidrule(lr){{4-5}} \cmidrule(lr){{6-8}}
 & \textbf{{EPLR (\%)}} $\downarrow$ & \textbf{{DIR (\%)}} $\uparrow$ & \textbf{{EPLR (\%)}} $\downarrow$ & \textbf{{DIR (\%)}} $\uparrow$ & \textbf{{EN EPLR (\%)}} $\downarrow$ & \textbf{{All EPLR (\%)}} $\downarrow$ & \textbf{{DIR (\%)}} $\uparrow$ \\
\midrule
{body}
\bottomrule
\end{{tabular}}%
}}
\end{{{env}}}
"""


def build_tab3_ablation(data: dict[str, Any], single_col: bool = False) -> str:
    abl = data["ablations"]
    variants = [
        ("MOIRAI (Full)", r"\textbf{\moirai{} (Full Model)}"),
        ("w/o AESA (Flat Global State)", r"\quad w/o AESA"),
        ("w/o OCRP (Frozen Single Plan)", r"\quad w/o OCRP"),
        ("w/o ESCC (Unmasked Top-K BM25)", r"\quad w/o ESCC"),
        ("w/o DIVG (No Verification Gate)", r"\quad w/o DIVG"),
    ]
    ced_map = {k: float(abl[k]["instance_ced"]) for k, _ in variants}
    eplr_map = {k: float(abl[k]["eplr_pct"]) for k, _ in variants}
    dir_map = {k: float(abl[k]["dir_pct"]) for k, _ in variants}
    jac_map = {k: float(abl[k]["ctx_jaccard"]) for k, _ in variants}
    rows = []
    for idx, (key, tex_lbl) in enumerate(variants):
        if idx == 1:
            rows.append(r"\midrule")
        c_s = _fmt_ranked(ced_map, key, True, 2)
        e_s = _fmt_ranked(eplr_map, key, True, 2)
        d_s = _fmt_ranked(dir_map, key, False, 2)
        j_s = _fmt_ranked(jac_map, key, True, 4)
        calls_s = f"{_q(abl[key]['avg_calls'], 1):.1f}"
        rows.append(f"{tex_lbl} & {c_s} & {e_s} & {d_s} & {j_s} & {calls_s} \\\\")
    body = "\n".join(rows)
    tab_open = "" if single_col else r"\resizebox{\columnwidth}{!}{%" + "\n"
    tab_close = "" if single_col else "%\n}"
    return rf"""\begin{{table}}[t]
\centering
\small
\setlength{{\tabcolsep}}{{4.4pt}}
\caption{{\textbf{{Controlled single-module ablations on Claude-Sonnet-5}} ($6$ bilingual scenarios: $3$ EN, $3$ ZH). \textbf{{Bold}}: best; \underline{{underline}}: runner-up.}}
\label{{tab:ablation}}
{tab_open}\begin{{tabular}}{{l ccccc}}
\toprule
\textbf{{Variant}} & \textbf{{Inst. CED}} $\downarrow$ & \textbf{{EPLR (\%)}} $\downarrow$ & \textbf{{DIR (\%)}} $\uparrow$ & \textbf{{Ctx. Jaccard}} $\downarrow$ & \textbf{{Avg. Calls}} \\
\midrule
{body}
\bottomrule
\end{{tabular}}{tab_close}
\end{{table}}
"""


def build_tab5_constory_cats(data: dict[str, Any], single_col: bool = False) -> str:
    m_tbl = data["main_constory_writingbench"]["gpt-5.6-sol"]
    c_cat = data["constory_category_instance_ced"]["gpt-5.6-sol"]

    ch_map = {m: float(c_cat[m]["characterization"]) for m in METHODS_ORDER}
    fa_map = {m: float(c_cat[m]["factual_detail"]) for m in METHODS_ORDER}
    st_map = {m: float(c_cat[m]["narrative_style"]) for m in METHODS_ORDER}
    ti_map = {m: float(c_cat[m]["timeline_plot"]) for m in METHODS_ORDER}
    wo_map = {m: float(c_cat[m]["world_building"]) for m in METHODS_ORDER}
    in_map = {m: float(m_tbl[m]["instance_ced"]) for m in METHODS_ORDER}
    wd_map = {m: int(m_tbl[m]["avg_words"]) for m in METHODS_ORDER}

    rows = []
    for m in METHODS_ORDER:
        if m == "MOIRAI":
            rows.append(r"\midrule")
        rows.append(
            f"{METHOD_TEX[m]} & "
            f"{_fmt_ranked(ch_map, m, True, 2)} & "
            f"{_fmt_ranked(fa_map, m, True, 2)} & "
            f"{_fmt_ranked(st_map, m, True, 2)} & "
            f"{_fmt_ranked(ti_map, m, True, 2)} & "
            f"{_fmt_ranked(wo_map, m, True, 2)} & "
            f"{_fmt_ranked(in_map, m, True, 2)} & "
            f"{_fmt_ranked(wd_map, m, False, 0)} \\\\"
        )
    body = "\n".join(rows)
    box_w = r"0.98\textwidth" if single_col else r"\columnwidth"
    return rf"""\begin{{table}}[t]
\centering
\small
\setlength{{\tabcolsep}}{{3.8pt}}
\caption{{\textbf{{Five-category \constory{{}} Instance CED ($\downarrow$) breakdown and mean generated word scope on GPT-5.6-Sol.}} \textbf{{Bold}}: best; \underline{{underline}}: runner-up across the five contradiction categories, total Instance CED, and generated manuscript length.}}
\label{{tab:constory_cats_main}}
\resizebox{{{box_w}}}{{!}}{{%
\begin{{tabular}}{{l ccccc cc}}
\toprule
\textbf{{Method}} & \textbf{{Char.}} $\downarrow$ & \textbf{{Fact.}} $\downarrow$ & \textbf{{Style}} $\downarrow$ & \textbf{{Time.}} $\downarrow$ & \textbf{{World}} $\downarrow$ & \textbf{{Inst. CED}} $\downarrow$ & \textbf{{Words}} $\uparrow$ \\
\midrule
{body}
\bottomrule
\end{{tabular}}%
}}
\end{{table}}
"""


def build_tab6_scaling_icml(data: dict[str, Any]) -> str:
    scale = data["length_scaling"]
    horizons = ("4K (5 Ch.)", "8K (9 Ch.)", "14K (14 Ch.)")
    smethods = ("RollSum", "StoryWriter", "NstAgent", "MOIRAI")
    rows = []
    for h_idx, h in enumerate(horizons):
        htbl = scale[h]
        wd_m = {m: int(htbl[m]["avg_words"]) for m in smethods}
        su_m = {m: float(htbl[m]["subtype_ced"]) for m in smethods}
        in_m = {m: float(htbl[m]["instance_ced"]) for m in smethods}
        ep_m = {m: float(htbl[m]["eplr_pct"]) for m in smethods}
        for i, m in enumerate(smethods):
            r = htbl[m]
            ch_disp = str(int(r["chapters"])) if i == 0 else ""
            p_per_ch = float(r["avg_prompt_kchars"]) / max(1, int(r["chapters"]))
            rows.append(
                f"{ch_disp} & {METHOD_TEX[m]} & "
                f"{_fmt_ranked(wd_m, m, False, 0)} & "
                f"{_fmt_ranked(su_m, m, True, 2)} & "
                f"{_fmt_ranked(in_m, m, True, 2)} & "
                f"{_fmt_ranked(ep_m, m, True, 2)} & "
                f"{_q(p_per_ch, 2):.2f} \\\\"
            )
        if h_idx < len(horizons) - 1:
            rows.append(r"\midrule")
    body = "\n".join(rows)
    return rf"""\begin{{table}}[t]
\centering
\small
\setlength{{\tabcolsep}}{{3.5pt}}
\caption{{\textbf{{Four-method multi-horizon scaling on GPT-5.6-Sol ($5$, $9$, and $14$ chapters).}} Reports mean words, Subtype/Instance CED ($\downarrow$), EPLR ($\downarrow$, \%), and prompt volume per chapter ($10^3$ chars). \textbf{{Bold}}: horizon best; \underline{{underline}}: runner-up.}}
\label{{tab:scaling_main}}
\resizebox{{\columnwidth}}{{!}}{{%
\begin{{tabular}}{{c l ccccc}}
\toprule
\textbf{{Ch.}} & \textbf{{Method}} & \textbf{{Words}} $\uparrow$ & \textbf{{Sub.}} $\downarrow$ & \textbf{{Inst.}} $\downarrow$ & \textbf{{EPLR}} $\downarrow$ & \textbf{{Prm./Ch.}} \\
\midrule
{body}
\bottomrule
\end{{tabular}}%
}}
\end{{table}}
"""


def build_tab4_appendix(data: dict[str, Any], single_col: bool = False) -> str:
    pw = data["debiased_pairwise"]
    scale = data["length_scaling"]

    pw_specs = [
        ("vs_NstAgent_gpt_judge", r"\moirai{} vs.\ \nstagent{}", "GPT-6.1-Sol"),
        ("vs_NstAgent_claude_judge", r"\moirai{} vs.\ \nstagent{}", "Claude-Opus-5"),
        ("vs_StoryWriter_gpt_judge", r"\moirai{} vs.\ \storywriter{}", "GPT-6.1-Sol"),
        ("vs_StoryWriter_claude_judge", r"\moirai{} vs.\ \storywriter{}", "Claude-Opus-5"),
        ("vs_RollSum_gpt_judge", r"\moirai{} vs.\ \rollsum{}", "GPT-6.1-Sol"),
        ("vs_RollSum_claude_judge", r"\moirai{} vs.\ \rollsum{}", "Claude-Opus-5"),
    ]
    win_map = {k: float(pw[k]["moirai_win_pct"]) for k, _, _ in pw_specs}
    loss_map = {k: float(pw[k]["loss_pct"]) for k, _, _ in pw_specs}
    nl_map = {k: float(pw[k]["non_loss_pct"]) for k, _, _ in pw_specs}
    oc_map = {k: float(pw[k]["position_consistency_pct"]) for k, _, _ in pw_specs}

    pw_rows = []
    for key, matchup, judge in pw_specs:
        r = pw[key]
        pw_rows.append(
            f"{matchup} & {judge} & {int(r['total_pairs'])} & "
            f"{_fmt_ranked(win_map, key, False, 2)} & "
            f"{_q(r['tie_pct'], 2):.2f} & "
            f"{_fmt_ranked(loss_map, key, True, 2)} & "
            f"{_fmt_ranked(nl_map, key, False, 2)} & "
            f"{_fmt_ranked(oc_map, key, False, 2)} \\\\"
        )

    scale_rows = []
    for h_lbl, h_dict in scale.items():
        r = h_dict["MOIRAI"]
        ch = int(r["chapters"])
        calls = float(r["avg_calls"])
        p_kchars = float(r["avg_prompt_kchars"])
        calls_per_ch = calls / max(1, ch)
        p_per_ch = p_kchars / max(1, ch)
        scale_rows.append(
            f"{h_lbl} & {ch} & {int(r['avg_words'])} & "
            f"{_q(r['eplr_pct'], 2):.2f} & "
            f"{_q(calls, 2):.2f} & {_q(calls_per_ch, 2):.2f} & "
            f"{_q(p_kchars, 2):.2f} & {_q(p_per_ch, 2):.2f} & "
            f"{_q(r['avg_wall_s'], 2):.2f} \\\\"
        )

    env = "table" if single_col else "table*"
    pw_body = "\n".join(pw_rows)
    sc_body = "\n".join(scale_rows)
    return rf"""\begin{{{env}}}[ht]
\centering
\small
\setlength{{\tabcolsep}}{{4.6pt}}
\caption{{\textbf{{Position-swapped blind pairwise evaluation ledger (top) and multi-horizon $\BigO(L)$ prompt-volume scaling of \moirai{{}} (bottom).}} Order-inconsistent $(A,B)/(B,A)$ verdicts are scored strictly as ties. \textbf{{Bold}}: column best; \underline{{underline}}: runner-up.}}
\label{{tab:appendix_cat_cost}}
\resizebox{{0.98\textwidth}}{{!}}{{%
\begin{{tabular}}{{ll c ccccc}}
\toprule
\textbf{{Matchup}} & \textbf{{Judge Model}} & \textbf{{Pairs}} & \textbf{{Win (\%)}} $\uparrow$ & \textbf{{Tie (\%)}} & \textbf{{Loss (\%)}} $\downarrow$ & \textbf{{Non-Loss (\%)}} $\uparrow$ & \textbf{{Order Consist. (\%)}} $\uparrow$ \\
\midrule
{pw_body}
\bottomrule
\end{{tabular}}%
}}

\vspace{{0.8em}}

\resizebox{{0.98\textwidth}}{{!}}{{%
\begin{{tabular}}{{l cc c ccccc}}
\toprule
\textbf{{Horizon}} & \textbf{{Chapters}} & \textbf{{Avg. Words}} & \textbf{{EPLR (\%)}} $\downarrow$ & \textbf{{API Calls}} & \textbf{{Calls / Ch.}} & \textbf{{Prompt Vol. ($10^3$ chars)}} & \textbf{{Prompt / Ch. ($10^3$ chars)}} & \textbf{{Wall Time (s)}} \\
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

        # Copy physical math_commands, numbers_macros, references.bib (NEVER touch figures/*!)
        shutil.copyfile(SHARED_DIR / "math_commands.tex", vdir / "math_commands.tex")
        shutil.copyfile(SHARED_DIR / "numbers_macros.tex", vdir / "numbers_macros.tex")
        shutil.copyfile(SHARED_DIR / "references.bib", vdir / "references.bib")

        # Remove stale foreign-venue exclusive section files
        allowed_exclusive = set(VENUE_EXCLUSIVE_SECTIONS[venue])
        for stale_name in ALL_EXCLUSIVE_SECTIONS - allowed_exclusive:
            stale_path = vdir / "sections" / stale_name
            if stale_path.is_file():
                stale_path.unlink()

        # Copy common + venue-specific sections with venue-scoped conditional blocks resolved
        target_sections = (*COMMON_SECTIONS, *VENUE_EXCLUSIVE_SECTIONS[venue])
        rendered_corpus = []
        for sec_name in target_sections:
            sec_file = SHARED_DIR / "sections" / sec_name
            txt = _render_venue_blocks(sec_file.read_text(encoding="utf-8"), venue)
            if single_col:
                txt = (
                    txt.replace(r"\begin{figure*}", r"\begin{figure}")
                    .replace(r"\end{figure*}", r"\end{figure}")
                    .replace(r"\begin{table*}", r"\begin{table}")
                    .replace(r"\end{table*}", r"\end{table}")
                    .replace(
                        r"\includegraphics[width=0.76\textwidth]{figures/moirai_method.png}",
                        r"\includegraphics[width=0.90\textwidth]{figures/moirai_method.png}",
                    )
                    .replace(
                        r"\includegraphics[width=0.76\textwidth]{figures/fig1_teaser.pdf}",
                        r"\includegraphics[width=0.90\textwidth]{figures/fig1_teaser.pdf}",
                    )
                    .replace(
                        r"\includegraphics[width=0.76\textwidth]{figures/fig3_scaling_and_categories.pdf}",
                        r"\includegraphics[width=0.90\textwidth]{figures/fig3_scaling_and_categories.pdf}",
                    )
                    .replace(
                        r"\includegraphics[width=0.76\textwidth]{figures/fig4_sensitivity_and_pairwise.pdf}",
                        r"\includegraphics[width=0.90\textwidth]{figures/fig4_sensitivity_and_pairwise.pdf}",
                    )
                    .replace(
                        r"\subsection{Qualitative and Bilingual Showcase Verification}",
                        r"\subsection{Qualitative Surgical Repair and Controlled Bilingual Stress-Test Analysis}",
                    )
                    .replace(
                        r"\section{Conclusion}",
                        r"\section{Conclusion and Future Directions for Long-Horizon Narrative Agents}",
                    )
                )
            (vdir / "sections" / sec_name).write_text(txt, encoding="utf-8")
            rendered_corpus.append(txt)

        joined_corpus = "\n".join(rendered_corpus)

        # Write venue-tailored tables (native font sizes, zero distortion)
        (vdir / "tables" / "tab1_main_constory_wb.tex").write_text(
            build_tab1_main(data, single_col=single_col), encoding="utf-8"
        )
        (vdir / "tables" / "tab2_tom_bilingual.tex").write_text(
            build_tab2_tom(data, single_col=single_col), encoding="utf-8"
        )
        (vdir / "tables" / "tab3_ablation.tex").write_text(
            build_tab3_ablation(data, single_col=single_col), encoding="utf-8"
        )
        (vdir / "tables" / "tab4_appendix_categories_and_cost.tex").write_text(
            build_tab4_appendix(data, single_col=single_col), encoding="utf-8"
        )
        tab5_path = vdir / "tables" / "tab5_constory_categories.tex"
        if "tables/tab5_constory_categories" in joined_corpus:
            tab5_path.write_text(
                build_tab5_constory_cats(data, single_col=single_col), encoding="utf-8"
            )
        elif tab5_path.is_file():
            tab5_path.unlink()

        tab6_path = vdir / "tables" / "tab6_scaling_main.tex"
        if "tables/tab6_scaling_main" in joined_corpus:
            tab6_path.write_text(build_tab6_scaling_icml(data), encoding="utf-8")
        elif tab6_path.is_file():
            tab6_path.unlink()

    print(f"Synchronized macros, tables, and venue-scoped sections into {VENUES} (figures untouched).")


if __name__ == "__main__":
    sync_all_venues()
