#!/usr/bin/env python3
r"""Build 100% native vector 600-DPI UHD `docs/moirai-framework.png` (`5376 x 3024`, `17b_MOIRAI`
GitHub README & Anonymous Artifact) via headless Chromium + multi-tone Illustrator-grade SVG icons.

Guarantees native 4x Skia vector rasterization (`5376 x 3024` @ 600 DPI, pure `#FFFFFF` background)
with zero upscaled JPEG blur, zero ringing halos, and zero icon/font defects under 400%-800% zoom.
"""

from __future__ import annotations

from pathlib import Path
import sys

import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[1]
if str(REPO / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO / "scripts"))

import moirai_vector_icons as ic  # noqa: E402

DOCS_DIR = REPO / "docs"


def _svg_act_outline_17b() -> str:
    """Folded-corner Act 1 -> Act 2 -> Act 3 sheet locked by amber padlock."""
    return f"""
    <svg viewBox="0 0 92 96" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="M10,4 H62 L76,18 V82 A5,5 0 0 1 71,87 H10 A5,5 0 0 1 5,82 V9 A5,5 0 0 1 10,4 Z"
            fill="#F1F6FA" stroke="{ic.INK}" stroke-width="2.2" stroke-linejoin="round"/>
      <path d="M62,4 V18 H76" fill="#D5E0EB" stroke="{ic.INK}" stroke-width="2.0" stroke-linejoin="round"/>
      <text x="39" y="25" text-anchor="middle" font-family="Roboto, sans-serif" font-size="13.5" font-weight="500" fill="#111827">Act 1</text>
      <path d="M39,29 V38 M35.5,34.5 L39,38.5 L42.5,34.5" fill="none" stroke="{ic.INK}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
      <text x="39" y="52" text-anchor="middle" font-family="Roboto, sans-serif" font-size="13.5" font-weight="500" fill="#111827">Act 2</text>
      <path d="M39,56 V65 M35.5,61.5 L39,65.5 L42.5,61.5" fill="none" stroke="{ic.INK}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
      <text x="39" y="79" text-anchor="middle" font-family="Roboto, sans-serif" font-size="13.5" font-weight="500" fill="#111827">Act 3</text>
      <!-- Amber padlock bottom-right -->
      <g transform="translate(56, 56) scale(0.56)">
        {ic.svg_padlock("amber").replace('<svg viewBox="0 0 56 68" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">', '').replace('</svg>', '')}
      </g>
    </svg>
    """


def _svg_contaminated_window_17b() -> str:
    """Stacked 3-layer context cards for Contaminated Window (Top-k BM25 + Leaked Secret K^-)."""
    return f"""
    <svg viewBox="0 0 184 140" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <!-- Back sheet 1 -->
      <rect x="22" y="4" width="154" height="110" rx="8" fill="#E3EAF1" stroke="#687584" stroke-width="1.9"/>
      <!-- Back sheet 2 -->
      <rect x="13" y="13" width="154" height="110" rx="8" fill="#EBF0F5" stroke="#687584" stroke-width="1.9"/>
      <!-- Front card -->
      <rect x="4" y="22" width="156" height="112" rx="8" fill="#F4F7FA" stroke="#5B6673" stroke-width="2.1"/>
      <text x="82" y="48" text-anchor="middle" font-family="Roboto, sans-serif" font-size="13.8" font-weight="500" fill="#111827">Top-k BM25</text>
      <!-- Coral leaked secret pill -->
      <rect x="15" y="59" width="134" height="29" rx="5.5" fill="#F3A695" stroke="#7A443A" stroke-width="1.8"/>
      <text x="82" y="78" text-anchor="middle" font-family="Roboto, sans-serif" font-size="13.6" font-weight="600" fill="#18222E">
        Leaked Secret <tspan font-style="italic">K</tspan><tspan dy="-5" font-size="10.5" font-weight="700">−</tspan>
      </text>
      <text x="82" y="114" text-anchor="middle" font-family="Roboto, sans-serif" font-size="13.4" font-weight="500" fill="#111827">+ Repeated Spans</text>
    </svg>
    """


def _svg_logistic_stopwatch_17b() -> str:
    return f"""
    <svg viewBox="0 0 112 60" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="M10,8 V51 H102" fill="none" stroke="{ic.INK}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="10,3 6,10 14,10" fill="{ic.INK}"/>
      <polygon points="107,51 100,47 100,55" fill="{ic.INK}"/>
      <line x1="56" y1="11" x2="56" y2="51" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="3.5 2.5"/>
      <path d="M12,49 C36,49 46,43 56,28 C64,15 74,14 96,14" fill="none" stroke="{ic.INK}" stroke-width="2.5" stroke-linecap="round"/>
    </svg>
    """


def _svg_sandbox_tree_17b() -> str:
    return f"""
    <svg viewBox="0 0 132 88" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <marker id="sbArr" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5.0" markerHeight="5.0" orient="auto">
          <path d="M1,1.5 L8.5,5 L1,8.5 Z" fill="{ic.INK}"/>
        </marker>
      </defs>
      <!-- Tree links -->
      <path d="M24,44 C32,44 33,26 41,26" fill="none" stroke="{ic.INK}" stroke-width="1.9"/>
      <path d="M24,44 C32,44 33,62 41,62" fill="none" stroke="{ic.INK}" stroke-width="1.9"/>
      <path d="M61,26 C68,26 69,14 76,14" fill="none" stroke="{ic.INK}" stroke-width="1.9"/>
      <path d="M61,26 C68,26 69,44 76,44" fill="none" stroke="{ic.INK}" stroke-width="1.9"/>
      <path d="M61,62 C68,62 69,46 76,46" fill="none" stroke="{ic.INK}" stroke-width="1.9"/>
      <path d="M61,62 C68,62 69,74 76,74" fill="none" stroke="{ic.INK}" stroke-width="2.1"/>

      <!-- Arrows to branch pills -->
      <line x1="97" y1="14" x2="126" y2="14" stroke="{ic.INK}" stroke-width="1.9" marker-end="url(#sbArr)"/>
      <line x1="97" y1="44" x2="126" y2="44" stroke="{ic.INK}" stroke-width="1.9" marker-end="url(#sbArr)"/>
      <line x1="97" y1="74" x2="126" y2="74" stroke="{ic.INK}" stroke-width="2.1" marker-end="url(#sbArr)"/>

      <!-- Rounded state boxes -->
      <rect x="4" y="38" width="20" height="12" rx="3" fill="#DCE5EE" stroke="{ic.INK}" stroke-width="1.9"/>
      <rect x="41" y="20" width="20" height="12" rx="3" fill="#DCE5EE" stroke="{ic.INK}" stroke-width="1.9"/>
      <rect x="41" y="56" width="20" height="12" rx="3" fill="{ic.TEAL_LIGHT}" stroke="{ic.INK}" stroke-width="1.9"/>
      <rect x="76" y="8" width="21" height="12" rx="3" fill="#DCE5EE" stroke="{ic.INK}" stroke-width="1.9"/>
      <rect x="76" y="38" width="21" height="12" rx="3" fill="#DCE5EE" stroke="{ic.INK}" stroke-width="1.9"/>
      <rect x="76" y="68" width="21" height="12" rx="3" fill="{ic.TEAL_MID}" stroke="{ic.INK}" stroke-width="2.0"/>

      <text x="112" y="66" text-anchor="middle" font-family="Roboto, sans-serif" font-size="11.5" font-weight="600" fill="#0F172A">
        <tspan font-style="italic">S</tspan>(<tspan font-style="italic">B</tspan><tspan font-style="italic" font-size="9" dy="2.5">k</tspan>)
      </text>
    </svg>
    """


def _svg_burstiness_bars_17b() -> str:
    heights = [20, 27, 17, 25, 19, 13, 21, 31, 18]
    bars = []
    for idx, h in enumerate(heights):
        x = 12 + idx * 9.2
        y = 40 - h
        fill = ic.TEAL_MID if idx % 2 == 0 else ic.SLATE_MID
        bars.append(f'<rect x="{x:.1f}" y="{y}" width="6.6" height="{h}" fill="{fill}" stroke="{ic.INK}" stroke-width="1.6"/>')
    return f"""
    <svg viewBox="0 0 102 46" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="M8,6 V40 H96" fill="none" stroke="{ic.INK}" stroke-width="2.0" stroke-linecap="round"/>
      {''.join(bars)}
    </svg>
    """


def build_html_17b() -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1344px;
    height: 756px;
    background: #FFFFFF;
    font-family: 'Roboto', 'Liberation Sans', sans-serif;
    color: #111827;
    overflow: hidden;
    -webkit-font-smoothing: antialiased;
  }}
  .canvas {{
    position: relative;
    width: 1344px;
    height: 756px;
    background: #FFFFFF;
  }}
  .sec-title {{
    position: absolute;
    left: 0;
    width: 1344px;
    text-align: center;
    font-family: 'Roboto Condensed', 'Roboto', sans-serif;
    font-weight: 700;
    font-size: 25px;
    letter-spacing: -0.2px;
    color: #0F172A;
  }}
  .step-hdr {{
    position: absolute;
    top: 56px;
    font-family: 'Roboto Condensed', 'Roboto', sans-serif;
    font-weight: 700;
    font-size: 18px;
    color: #111827;
    text-align: center;
  }}
  .solid-card {{
    position: absolute;
    background: #FFFFFF;
    border: 2.5px solid #1E2631;
    border-radius: 14px;
  }}
  .stage-col {{
    position: absolute;
    top: 410px;
    height: 294px;
    background: #FFFFFF;
    border: 2.8px solid #848E99;
    border-radius: 16px;
  }}
  .col-title {{
    margin-top: 9px;
    text-align: center;
    font-family: 'Roboto Condensed', 'Roboto', sans-serif;
    font-weight: 700;
    font-size: 17.6px;
    color: #0F172A;
  }}
  .col-sub {{
    margin-top: 1px;
    text-align: center;
    font-size: 13.5px;
    font-weight: 400;
    color: #1E293B;
  }}
  .sub-hdr {{
    text-align: center;
    font-family: 'Roboto Condensed', 'Roboto', sans-serif;
    font-weight: 700;
    font-size: 15px;
    color: #0F172A;
  }}
  i {{ font-style: italic; }}
  sub {{ font-size: 0.72em; vertical-align: -0.22em; line-height: 0; }}
  sup {{ font-size: 0.72em; vertical-align: 0.34em; line-height: 0; }}
</style>
</head>
<body>
<div class="canvas">

  <!-- ==================== GLOBAL SVG OVERLAY ==================== -->
  <svg style="position:absolute;left:0;top:0;width:1344px;height:756px;pointer-events:none;z-index:20;"
       viewBox="0 0 1344 756" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <marker id="arrSolid" viewBox="0 0 12 12" refX="9.5" refY="6" markerWidth="6.2" markerHeight="6.2" orient="auto">
        <path d="M1,1.5 L10.5,6 L1,10.5 Z" fill="#2A3441"/>
      </marker>
      <marker id="arrDash" viewBox="0 0 12 12" refX="9.5" refY="6" markerWidth="5.8" markerHeight="5.8" orient="auto">
        <path d="M1,1.5 L10.5,6 L1,10.5 Z" fill="#334155"/>
      </marker>
    </defs>

    <!-- Outer Gray Dashed Rounded Containers -->
    <rect x="16" y="45" width="1312" height="304" rx="18" fill="none" stroke="#858E99" stroke-width="2.4" stroke-dasharray="10.5 6.8"/>
    <rect x="16" y="396" width="1312" height="346" rx="18" fill="none" stroke="#858E99" stroke-width="2.4" stroke-dasharray="10.5 6.8"/>

    <!-- Top Pipeline Horizontal Solid Arrows -->
    <line x1="252" y1="159" x2="310" y2="159" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>
    <line x1="566" y1="159" x2="614" y2="159" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>
    <line x1="800" y1="159" x2="852" y2="159" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>
    <line x1="1044" y1="159" x2="1088" y2="159" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>

    <!-- 3 Top Diagnostic Callout Dark-Dashed Borders & Diagonal Arrows -->
    <rect x="86" y="255" width="356" height="80" rx="12" fill="none" stroke="#2E3846" stroke-width="2.1" stroke-dasharray="8.5 5.2"/>
    <line x1="250" y1="255" x2="306" y2="217" stroke="#2E3846" stroke-width="2.1" stroke-dasharray="6.5 4.2" marker-end="url(#arrDash)"/>

    <rect x="492" y="255" width="358" height="80" rx="12" fill="none" stroke="#2E3846" stroke-width="2.1" stroke-dasharray="8.5 5.2"/>
    <line x1="668" y1="255" x2="686" y2="232" stroke="#2E3846" stroke-width="2.1" stroke-dasharray="6.5 4.2" marker-end="url(#arrDash)"/>

    <rect x="898" y="255" width="376" height="80" rx="12" fill="none" stroke="#2E3846" stroke-width="2.1" stroke-dasharray="8.5 5.2"/>
    <line x1="1062" y1="255" x2="1020" y2="221" stroke="#2E3846" stroke-width="2.1" stroke-dasharray="6.5 4.2" marker-end="url(#arrDash)"/>

    <!-- Bottom Stage Upper Dashed Sub-box Borders -->
    <rect x="46" y="466" width="270" height="122" rx="11" fill="none" stroke="#5B6572" stroke-width="1.85" stroke-dasharray="6.5 4.3"/>
    <rect x="370" y="466" width="268" height="122" rx="11" fill="none" stroke="#5B6572" stroke-width="1.85" stroke-dasharray="6.5 4.3"/>
    <rect x="692" y="466" width="272" height="122" rx="11" fill="none" stroke="#5B6572" stroke-width="1.85" stroke-dasharray="6.5 4.3"/>
    <rect x="1028" y="466" width="270" height="122" rx="11" fill="none" stroke="#5B6572" stroke-width="1.85" stroke-dasharray="6.5 4.3"/>

    <!-- Stage-to-Stage Forward Horizontal Arrows -->
    <line x1="328" y1="534" x2="355" y2="534" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>
    <line x1="650" y1="534" x2="677" y2="534" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>
    <line x1="976" y1="528" x2="1011" y2="528" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>

    <!-- Internal Vertical Downward Solid Arrows (including C4 verified commit path!) -->
    <line x1="181" y1="588" x2="181" y2="609" stroke="#2A3441" stroke-width="2.2" marker-end="url(#arrSolid)"/>
    <line x1="504" y1="588" x2="504" y2="609" stroke="#2A3441" stroke-width="2.2" marker-end="url(#arrSolid)"/>
    <line x1="828" y1="588" x2="828" y2="609" stroke="#2A3441" stroke-width="2.2" marker-end="url(#arrSolid)"/>
    <line x1="1228" y1="588" x2="1228" y2="609" stroke="#2A3441" stroke-width="2.2" marker-end="url(#arrSolid)"/>

    <!-- Surgical Repair Dashed Feedback Loop (routing cleanly beneath Hybrid Continuity Gate into Clotho) -->
    <path d="M1228,596 H995 V656 H967" fill="none" stroke="#334155" stroke-width="1.95" stroke-dasharray="5.5 3.8" marker-end="url(#arrDash)"/>

    <!-- Bottom Closed-Loop Saga Commit Feedback Arrow -->
    <path d="M1163,704 V724 H181 V707" fill="none" stroke="#2A3441" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrSolid)"/>
  </svg>

  <!-- ==================== SECTION TITLES ==================== -->
  <div class="sec-title" style="top: 9px;">Diagnosed Bottleneck: Silent Canon Drift, Omniscient Leakage &amp; Chekhov Decay</div>
  <div class="sec-title" style="top: 359px;">Proposed Framework: MOIRAI Multi-Agent Narrative Runtime</div>

  <!-- ==================== TOP HALF ==================== -->
  <!-- Step 1: Story Bible & Benchmarks Real Bilingual Dataset Card -->
  <div class="step-hdr" style="left: 36px; width: 220px;">Story Bible &amp; Benchmarks</div>
  <div style="position:absolute; left:42px; top:92px; width:210px; height:134px; border:2.1px solid #687380; border-radius:11px; background:#F6F8FB; overflow:hidden;">
    <div style="height:32px; background:#E2E9F1; border-bottom:1.9px solid #687380; display:flex; align-items:center; justify-content:center; font-weight:700; font-size:14.6px; color:#0F172A;">
      ConStory-Bench &amp; ToM
    </div>
    <div style="padding: 9px 10px; display:flex; flex-direction:column; gap:8px; font-size:13.3px; color:#111827;">
      <div style="display:flex; align-items:center; gap:8px;">
        <div style="width:24px; height:20px; flex-shrink:0;">{ic.svg_dossier_chat()}</div>
        <div>EN / ZH Limited POV</div>
      </div>
      <div style="display:flex; align-items:flex-start; gap:8px;">
        <div style="width:24px; height:22px; flex-shrink:0; margin-top:4px;">{ic.svg_topology_graph()}</div>
        <div style="line-height:1.38;">Cast <i>A</i>, Locations <i>G<sub>L</sub></i><br>Secrets Φ<sub>0</sub>, Hooks <i>F</i><sub>0</sub></div>
      </div>
    </div>
  </div>

  <!-- Step 2: Frozen Plan + Global RAG -->
  <div class="step-hdr" style="left: 312px; width: 254px;">Frozen Plan + Global RAG</div>
  <div class="solid-card" style="left: 313px; top: 88px; width: 253px; height: 142px;">
    <div style="position:absolute; left:14px; top:10px; width:88px; height:94px;">{_svg_act_outline_17b()}</div>
    <div style="position:absolute; left:10px; bottom:9px; width:100px; text-align:center; font-size:13.2px; font-weight:500;">Frozen Outline</div>
    <div style="position:absolute; left:112px; top:51px; font-size:24px; font-weight:700; color:#2C3744;">+</div>
    <div style="position:absolute; right:24px; top:12px; width:84px; height:88px;">{ic.svg_rag_cylinder_17b()}</div>
    <div style="position:absolute; right:8px; bottom:9px; width:124px; text-align:center; font-size:13px; font-weight:500;">Unpartitioned RAG</div>
  </div>

  <!-- Step 3: Contaminated Window -->
  <div class="step-hdr" style="left: 612px; width: 192px;">Contaminated Window</div>
  <div style="position:absolute; left: 616px; top: 90px; width: 184px; height: 140px;">
    {_svg_contaminated_window_17b()}
  </div>

  <!-- Step 4: Single-Pass Novel LLM -->
  <div class="step-hdr" style="left: 848px; width: 202px;">Single-Pass Novel LLM</div>
  <div class="solid-card" style="left: 855px; top: 94px; width: 189px; height: 130px;">
    <div style="position:absolute; left:10px; top:14px; width:76px; height:76px;">{ic.svg_quill_gear_llm(False)}</div>
    <div style="position:absolute; right:10px; top:18px; width:96px; height:54px;">{ic.svg_sliders_funnel()}</div>
    <div style="position:absolute; left:0; bottom:10px; width:100%; text-align:center; font-size:13.4px; font-weight:500;">No Continuity Gate</div>
  </div>

  <!-- Step 5: Drifting Long-Form Novel -->
  <div class="step-hdr" style="left: 1086px; width: 224px;">Drifting Long-Form Novel</div>
  <div class="solid-card" style="left: 1091px; top: 92px; width: 214px; height: 136px; overflow:hidden; border-radius:11px;">
    <div style="height:33px; background:#E2E9F1; border-bottom:2.1px solid #1E2631; display:flex; align-items:center; justify-content:space-between; padding:0 12px;">
      <span style="font-weight:700; font-size:14.6px; color:#0F172A;">Failure Breakdown</span>
      <svg width="26" height="16" viewBox="0 0 26 16">
        <path d="M2,3 L9.5,10 L14,6 L23,13.5" fill="none" stroke="#1E2631" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M18,14 H23.5 V8.5" fill="none" stroke="#1E2631" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
    </div>
    <div style="display:flex; flex-direction:column;">
      <div style="height:33px; border-bottom:1.5px solid #CBD5E1; display:flex; align-items:center; padding:0 14px; gap:14px; font-size:13.6px;">
        <span style="font-weight:700; width:12px;">1</span><span>POV Secret Leaks</span>
      </div>
      <div style="height:33px; border-bottom:1.5px solid #CBD5E1; display:flex; align-items:center; padding:0 14px; gap:14px; font-size:13.6px;">
        <span style="font-weight:700; width:12px;">2</span><span>Silent Canon Drift</span>
      </div>
      <div style="height:32px; display:flex; align-items:center; padding:0 14px; gap:14px; font-size:13.6px;">
        <span style="font-weight:700; width:12px;">3</span><span>Chekhov Decay</span>
      </div>
    </div>
  </div>

  <!-- Top Row 2: 3 Diagnostic Callout Boxes -->
  <div style="position:absolute; left:86px; top:255px; width:356px; height:80px; display:flex; align-items:center; padding:0 14px; gap:12px;">
    <div style="width:68px; height:58px; flex-shrink:0;">{ic.svg_scissors_overwrite()}</div>
    <div>
      <div style="font-family:'Roboto Condensed',sans-serif; font-weight:700; font-size:16.5px; color:#0F172A;">Silent Canon &amp; Plan Drift</div>
      <div style="font-size:13.3px; line-height:1.28; color:#1E293B; margin-top:2px;">Mutable summaries overwrite<br>causal history &amp; freeze plot arcs</div>
    </div>
  </div>

  <div style="position:absolute; left:492px; top:255px; width:358px; height:80px; display:flex; align-items:center; padding:0 14px; gap:12px;">
    <div style="width:66px; height:58px; flex-shrink:0;">{ic.svg_keyhole_eye_leak(False)}</div>
    <div>
      <div style="font-family:'Roboto Condensed',sans-serif; font-weight:700; font-size:16.5px; color:#0F172A;">Omniscient <i>K</i><sup>−</sup> Contamination</div>
      <div style="font-size:13.3px; line-height:1.28; color:#1E293B; margin-top:2px;">Flat RAG injects unrevealed secrets<br>into limited-POV prompts</div>
    </div>
  </div>

  <div style="position:absolute; left:898px; top:255px; width:376px; height:80px; display:flex; align-items:center; padding:0 14px; gap:12px;">
    <div style="width:68px; height:58px; flex-shrink:0;">{ic.svg_decay_bars()}</div>
    <div>
      <div style="font-family:'Roboto Condensed',sans-serif; font-weight:700; font-size:16.5px; color:#0F172A;">Hook Decay &amp; Stock Clichés</div>
      <div style="font-size:13.3px; line-height:1.28; color:#1E293B; margin-top:2px;">Top-k repeats lookback spans &amp;<br>abandons planted foreshadowing</div>
    </div>
  </div>

  <!-- ==================== BOTTOM HALF: 4 STAGE COLUMNS ==================== -->

  <!-- C1: Mnemosyne Ledger (AESA) -->
  <div class="stage-col" style="left: 34px; width: 294px;">
    <div class="col-title">C1: Mnemosyne Ledger (AESA)</div>
    <div class="col-sub">Event Sourcing &amp; Belief Matrix</div>

    <div style="position:absolute; left:12px; top:56px; width:270px; height:122px; padding:6px 10px;">
      <div class="sub-hdr">WorldEvent Replay &amp; Matrix</div>
      <!-- Left: Append-only stream + Merkle -->
      <div style="position:absolute; left:10px; top:30px; width:126px;">
        <div style="font-size:12.4px; color:#1E293B;">Append-only stream</div>
        <div style="font-size:14.2px; font-weight:500; margin-top:2px;"><i>E</i><sub><i>c</i>−1</sub> → Ψ(<i>E<sub>c</sub></i>)</div>
        <div style="display:flex; align-items:center; gap:7px; margin-top:7px;">
          <div style="width:23px; height:28px; flex-shrink:0;">{ic.svg_padlock("slate")}</div>
          <div style="font-size:12px; line-height:1.18; color:#1E293B;">SHA-256<br>Merkle chain</div>
        </div>
      </div>

      <!-- Mini arrow -->
      <svg style="position:absolute; left:138px; top:66px; width:26px; height:14px;" viewBox="0 0 26 14">
        <line x1="1" y1="7" x2="18" y2="7" stroke="#2A3441" stroke-width="2.0"/>
        <polygon points="25,7 17,3 17,11" fill="#2A3441"/>
      </svg>

      <!-- Right: 2x2 Belief Matrix -->
      <div style="position:absolute; right:10px; top:27px; width:92px; text-align:center;">
        <div style="font-size:12.8px; font-weight:500; margin-bottom:2px;"><i>K<sub>t</sub></i>(<i>a, f</i>)</div>
        <div style="display:grid; grid-template-columns:1fr 1fr; width:76px; height:48px; margin:0 auto; border:1.9px solid #222E3C; font-size:12px; font-weight:600;">
          <div style="background:#9CC7C4; border-right:1.6px solid #222E3C; border-bottom:1.6px solid #222E3C; display:flex; align-items:center; justify-content:center;">Wit</div>
          <div style="background:#F5CE8B; border-bottom:1.6px solid #222E3C; display:flex; align-items:center; justify-content:center;">Susp</div>
          <div style="background:#EE9B86; border-right:1.6px solid #222E3C; display:flex; align-items:center; justify-content:center;">Mis</div>
          <div style="background:#FFFFFF; display:flex; align-items:center; justify-content:center;">Unk</div>
        </div>
        <div style="font-size:12px; font-weight:500; margin-top:3px;">(<i>K</i><sup>+</sup>, <i>M<sub>t</sub></i>, <i>K</i><sup>−</sup>)</div>
      </div>
    </div>

    <div class="solid-card" style="left:12px; top:201px; width:270px; height:81px; border-radius:11px; padding:5px 10px;">
      <div class="sub-hdr">Chekhov Debt Engine <i>F<sub>t</sub></i></div>
      <div style="display:flex; align-items:center; justify-content:space-between; margin-top:1px;">
        <div style="font-size:13px; font-weight:500;"><i>U</i>(<i>h, c</i>)</div>
        <div style="position:relative; width:104px; height:52px;">
          {_svg_logistic_stopwatch_17b()}
          <div style="position:absolute; right:16px; bottom:10px; width:26px; height:26px;">{ic.svg_clock_deadline(True)}</div>
        </div>
        <div style="font-size:12px; line-height:1.25; text-align:center;">
          Payoff window<br>[<i>c</i><sub>min</sub>, <i>c</i><sub>max</sub>]
        </div>
      </div>
    </div>
  </div>

  <!-- C2: Lachesis Planner (OCRP) -->
  <div class="stage-col" style="left: 358px; width: 292px;">
    <div class="col-title">C2: Lachesis Planner (OCRP)</div>
    <div class="col-sub">Counterfactual Sandbox &amp; ESCC</div>

    <div style="position:absolute; left:12px; top:56px; width:268px; height:122px; padding:6px 9px;">
      <div class="sub-hdr">K-Branch Sandbox (<i>K</i> = 3)</div>
      <div style="display:flex; align-items:center; justify-content:space-between; margin-top:5px;">
        <div style="width:128px; height:82px;">{_svg_sandbox_tree_17b()}</div>
        <div style="width:118px; display:flex; flex-direction:column; gap:6px; font-size:12.4px; font-weight:500;">
          <div style="height:23px; border:1.8px solid #222E3C; border-radius:4px; background:#E4ECF3; display:flex; align-items:center; justify-content:space-between; padding:0 7px;">
            <span>Escalation</span><span><i>B</i><sub>1</sub></span>
          </div>
          <div style="height:23px; border:1.8px solid #222E3C; border-radius:4px; background:#F6C6BA; display:flex; align-items:center; justify-content:space-between; padding:0 7px;">
            <span>Misdirection</span><span><i>B</i><sub>2</sub></span>
          </div>
          <div style="height:23px; border:1.8px solid #222E3C; border-radius:4px; background:#98C4C1; display:flex; align-items:center; justify-content:space-between; padding:0 7px; font-weight:600;">
            <span>Winning</span><span><i>B</i><sup>*</sup></span>
          </div>
        </div>
      </div>
    </div>

    <div class="solid-card" style="left:12px; top:201px; width:268px; height:81px; border-radius:11px; padding:5px 10px;">
      <div class="sub-hdr">POV-Safe Submodular ESCC</div>
      <div style="display:flex; align-items:center; justify-content:space-between; margin-top:3px;">
        <div style="display:flex; flex-direction:column; align-items:center; width:64px;">
          <div style="width:38px; height:36px;">{ic.svg_escc_filter_funnel(False)}</div>
          <div style="font-size:12px; font-weight:500;">Mask <i>K</i><sup>−</sup></div>
        </div>
        <div style="font-size:19px; font-weight:700; color:#2C3744;">+</div>
        <div style="flex:1; margin-left:8px; display:flex; flex-direction:column; align-items:center;">
          <div style="font-size:12.6px; font-weight:600; margin-bottom:3px;">|<i>C<sub>t</sub></i>| ≤ <i>B</i><sub>max</sub></div>
          <div style="width:146px; height:14px; border:1.8px solid #222E3C; border-radius:7px; overflow:hidden; display:flex; background:#F1F5F9;">
            <div style="width:42%; background:#87BCB8; border-right:1.5px solid #222E3C;"></div>
            <div style="width:26%; background:#F2C48D; border-right:1.5px solid #222E3C;"></div>
            <div style="width:12%; background:#F5D99C; border-right:1.5px solid #222E3C;"></div>
            <div style="width:10%; background:#DCE5EE; border-right:1.5px solid #222E3C;"></div>
          </div>
          <div style="font-size:12px; font-weight:500; margin-top:3px; color:#1E293B;">Rel + Cov − Jaccard</div>
        </div>
      </div>
    </div>
  </div>

  <!-- C3: Clotho Weaver -->
  <div class="stage-col" style="left: 680px; width: 296px;">
    <div class="col-title">C3: Clotho Weaver</div>
    <div class="col-sub">Irony-Aware Bilingual Synthesis</div>

    <div style="position:absolute; left:12px; top:56px; width:272px; height:122px; padding:6px 9px;">
      <div class="sub-hdr">Third-Limited Choreography</div>
      <div style="display:flex; align-items:center; justify-content:space-between; margin-top:5px;">
        <!-- Snowflake + Pen -->
        <div style="display:flex; flex-direction:column; align-items:center; width:96px;">
          <div style="width:76px; height:46px;">{ic.svg_frozen_llm_pen(True)}</div>
          <div style="font-size:12.2px; font-weight:500; margin-top:2px;">Frozen LLM π<sub>θ</sub></div>
        </div>

        <!-- Fan-out Bezier arrows -->
        <svg width="46" height="74" viewBox="0 0 46 74">
          <defs>
            <marker id="chArr" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
              <path d="M1,1.5 L8.5,5 L1,8.5 Z" fill="#2A3441"/>
            </marker>
          </defs>
          <path d="M2,37 C18,37 20,13 38,13" fill="none" stroke="#2A3441" stroke-width="1.9" marker-end="url(#chArr)"/>
          <line x1="2" y1="37" x2="39" y2="37" stroke="#2A3441" stroke-width="1.9" marker-end="url(#chArr)"/>
          <path d="M2,37 C18,37 20,62 38,62" fill="none" stroke="#2A3441" stroke-width="1.9" marker-end="url(#chArr)"/>
        </svg>

        <!-- 4 Choreography Pills -->
        <div style="width:118px; display:flex; flex-direction:column; gap:5px; font-size:12px; font-weight:500;">
          <div style="display:flex; gap:4px;">
            <div style="flex:1; height:22px; border:1.7px solid #222E3C; border-radius:4px; background:#9BC7C4; display:flex; align-items:center; justify-content:center;">Action</div>
            <div style="flex:1.15; height:22px; border:1.7px solid #222E3C; border-radius:4px; background:#F6CF8C; display:flex; align-items:center; justify-content:center;">Sensory</div>
          </div>
          <div style="width:74px; height:22px; margin-left:16px; border:1.7px solid #222E3C; border-radius:4px; background:#F6CF8C; display:flex; align-items:center; justify-content:center;">Subtext</div>
          <div style="width:104px; height:22px; margin-left:10px; border:1.7px solid #222E3C; border-radius:4px; background:#F29D8B; display:flex; align-items:center; justify-content:center;"><span>Misbelief μ<sub><i>t</i></sub></span></div>
        </div>
      </div>
    </div>

    <div class="solid-card" style="left:12px; top:201px; width:272px; height:81px; border-radius:11px; padding:5px 9px;">
      <div class="sub-hdr">Cadence &amp; Anti-Cliché Gate</div>
      <div style="display:flex; align-items:center; justify-content:space-between; margin-top:2px;">
        <div style="display:flex; flex-direction:column; align-items:center; width:96px;">
          <div style="width:92px; height:36px;">{_svg_burstiness_bars_17b()}</div>
          <div style="font-size:11.6px; font-weight:500;">CV = σ<sub><i>L</i></sub> / μ<sub><i>L</i></sub></div>
        </div>
        <div style="font-size:18px; font-weight:700; color:#2C3744;">+</div>
        <div style="width:74px; height:40px; border:1.8px solid #5B6673; border-radius:6px; background:#E6ECF2; display:flex; align-items:center; justify-content:center; text-align:center; font-size:11.8px; line-height:1.2; font-weight:500;">
          EN / ZH<br>De-Cliché
        </div>
        <svg width="22" height="14" viewBox="0 0 22 14">
          <line x1="1" y1="7" x2="14" y2="7" stroke="#2A3441" stroke-width="2.0"/>
          <polygon points="21,7 13,3 13,11" fill="#2A3441"/>
        </svg>
        <div style="font-size:12.2px; line-height:1.2; text-align:center; font-weight:500;">
          Chapter<br>Draft <i>c<sub>t</sub></i>
        </div>
      </div>
    </div>
  </div>

  <!-- Horizontal Surgical Repair Label cleanly placed between Hybrid Continuity Gate & Atomic Commit -->
  <div style="position:absolute; left:1046px; top:587px; width:164px; height:18px; background:#FFFFFF; z-index:25;
              display:flex; align-items:center; justify-content:center; font-size:12.1px; font-weight:500; color:#0F172A;">
    <span>Surgical Repair (<i>r</i> ≤ <i>R</i><sub>max</sub>)</span>
  </div>

  <!-- C4: Atropos Gate & Stack (DIVG) -->
  <div class="stage-col" style="left: 1014px; width: 296px;">
    <div class="col-title">C4: Atropos Gate &amp; Stack (DIVG)</div>
    <div class="col-sub">Surgical Audit &amp; Open Surfaces</div>

    <div style="position:absolute; left:14px; top:56px; width:270px; height:122px; padding:6px 8px;">
      <div class="sub-hdr">Hybrid Continuity Gate</div>
      <div style="display:flex; align-items:center; justify-content:space-around; margin-top:5px;">
        <div style="display:flex; flex-direction:column; align-items:center; width:116px;">
          <div style="width:66px; height:56px;">{ic.svg_dfa_gear_magnifier()}</div>
          <div style="font-size:12.2px; font-weight:500; margin-top:2px;"><i>K</i><sup>−</sup> &amp; Liveness DFA</div>
        </div>
        <div style="font-size:20px; font-weight:700; color:#2C3744; margin-bottom:14px;">+</div>
        <div style="display:flex; flex-direction:column; align-items:center; width:116px;">
          <div style="width:68px; height:54px;">{ic.svg_prosecutor_scale(False)}</div>
          <div style="font-size:12.2px; font-weight:500; margin-top:4px;">Editorial Prosecutor</div>
        </div>
      </div>
    </div>

    <div class="solid-card" style="left:14px; top:201px; width:270px; height:81px; border-radius:11px; padding:4px 8px;">
      <div class="sub-hdr">Atomic Commit &amp; Studio Stack</div>
      <div style="display:grid; grid-template-columns:repeat(3, 1fr); gap:4px; margin-top:2px;">
        <div style="display:flex; flex-direction:column; align-items:center;">
          <div style="width:41px; height:32px;">{ic.svg_web_studio()}</div>
          <div style="font-size:11.6px; font-weight:500; margin-top:2px;">Web Studio</div>
        </div>
        <div style="display:flex; flex-direction:column; align-items:center;">
          <div style="width:41px; height:32px;">{ic.svg_unified_cli()}</div>
          <div style="font-size:11.6px; font-weight:500; margin-top:2px;">Unified CLI</div>
        </div>
        <div style="display:flex; flex-direction:column; align-items:center;">
          <div style="width:39px; height:32px;">{ic.svg_stdio_mcp()}</div>
          <div style="font-size:11.6px; font-weight:500; margin-top:2px;">Stdio MCP</div>
        </div>
      </div>
    </div>
  </div>

  <!-- Bottom Closed-Loop Saga Commit Label -->
  <div style="position:absolute; left:181px; top:711px; width:982px; height:24px; z-index:25;
              display:flex; align-items:center; justify-content:center; font-size:13.6px; font-weight:500; color:#0F172A;">
    <span style="background:#FFFFFF; padding:0 12px;"><b>Atomic Saga Commit</b> <i>S<sub>c</sub></i> = (WorldEvents Δ<i>E<sub>c</sub></i>, Belief Matrix Δ<i>K<sub>c</sub></i>, Hooks Δ<i>F<sub>c</sub></i>, Merkle Digest <i>H<sub>c</sub></i>)</span>
  </div>

</div>
</body>
</html>
"""


def main() -> int:
    from playwright.sync_api import sync_playwright

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    out_png = DOCS_DIR / "moirai-framework.png"

    html_str = build_html_17b()
    tmp_html = Path("/tmp/moirai_17b_vector.html")
    tmp_raw_png = Path("/tmp/moirai_17b_raw.png")
    tmp_html.write_text(html_str, encoding="utf-8")

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1344, "height": 756}, device_scale_factor=4)
        page.goto(f"file://{tmp_html}")
        page.screenshot(path=str(tmp_raw_png), full_page=False)
        browser.close()

    im = Image.open(tmp_raw_png).convert("RGB")
    assert im.size == (5376, 3024), f"Expected (5376, 3024), got {im.size}"
    arr = np.asarray(im)
    assert tuple(arr[10, 10]) == (255, 255, 255), f"Corner pixel not pure white: {arr[10, 10]}"
    im.save(out_png, format="PNG", optimize=True, dpi=(600, 600))

    tmp_html.unlink(missing_ok=True)
    tmp_raw_png.unlink(missing_ok=True)

    print(f"Saved 100% vector 600-DPI UHD MOIRAI 17b GitHub framework: {out_png} ({im.size})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
