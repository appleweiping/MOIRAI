#!/usr/bin/env python3
r"""Build 100% native vector 600-DPI UHD `moirai_method.{png,pdf}` (`5376 x 3024`, `17a_MOIRAI`
ACL/ICML/NeurIPS 2027) via headless Chromium + multi-tone Illustrator-grade inline SVG icons.

Guarantees infinite-resolution vector sharpness in `moirai_method.pdf` and native 4x Skia vector
rasterization (`5376 x 3024` @ 600 DPI, pure `#FFFFFF` background) in `moirai_method.png` —
zero upscaled JPEG blur, zero ringing halos, and zero icon/font defects under 400%-1600% zoom.
"""

from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[1]
if str(REPO / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO / "scripts"))

import moirai_vector_icons as ic  # noqa: E402

SHARED_DIR = REPO / "papers" / "shared" / "figures"


def _scrub_pdf_metadata(pdf_path: Path) -> None:
    """Strip all PDF metadata, XMP streams, and engine banners for strict double-blind submission."""
    import pymupdf as fitz

    doc = fitz.open(str(pdf_path))
    doc.set_metadata(
        {
            k: ""
            for k in (
                "format",
                "title",
                "author",
                "subject",
                "keywords",
                "creator",
                "producer",
                "creationDate",
                "modDate",
                "trapped",
            )
        }
    )
    doc.del_xml_metadata()
    tmp_out = pdf_path.with_suffix(".scrubbed.pdf")
    doc.save(str(tmp_out), garbage=4, deflate=True, clean=False)
    doc.close()

    qpdf_bin = shutil.which("qpdf")
    if qpdf_bin:
        subprocess.run([qpdf_bin, "--deterministic-id", str(tmp_out), str(pdf_path)], check=True)
        tmp_out.unlink(missing_ok=True)
    else:
        import pikepdf

        with pikepdf.open(str(tmp_out)) as pdf:
            if "/Info" in pdf.trailer:
                del pdf.trailer["/Info"]
            if "/Metadata" in pdf.Root:
                del pdf.Root["/Metadata"]
            pdf.save(str(pdf_path), deterministic_id=True)
        tmp_out.unlink(missing_ok=True)


def _svg_unmasked_sheets_17a() -> str:
    """Cascading 4-sheet folded-corner vector illustration for Unmasked POV Prompt."""
    def sheet(x: float, y: float, w: float, h: float, fill: str, ear: str, lines_svg: str) -> str:
        f = 13.0
        return f"""
        <g transform="translate({x},{y})">
          <path d="M4,0 H{w - f} L{w},{f} V{h - 4} A4,4 0 0 1 {w - 4},{h} H4 A4,4 0 0 1 0,{h - 4} V4 A4,4 0 0 1 4,0 Z"
                fill="{fill}" stroke="{ic.INK}" stroke-width="1.9" stroke-linejoin="round"/>
          <path d="M{w - f},0 V{f} H{w}" fill="{ear}" stroke="{ic.INK}" stroke-width="1.8" stroke-linejoin="round"/>
          {lines_svg}
        </g>
        """

    back1 = sheet(
        34, 2, 72, 82, "#EEF3F8", "#D5E0EB",
        '<line x1="11" y1="20" x2="48" y2="20" stroke="#9AA8B8" stroke-width="2.4" stroke-linecap="round"/>'
        '<line x1="11" y1="29" x2="55" y2="29" stroke="#E07B64" stroke-width="2.6" stroke-linecap="round"/>'
        '<line x1="11" y1="38" x2="50" y2="38" stroke="#9AA8B8" stroke-width="2.4" stroke-linecap="round"/>',
    )
    back2 = sheet(
        78, 22, 72, 84, "#F3F7FA", "#D5E0EB",
        '<line x1="12" y1="22" x2="56" y2="22" stroke="#9AA8B8" stroke-width="2.4" stroke-linecap="round"/>'
        '<line x1="12" y1="32" x2="58" y2="32" stroke="#9AA8B8" stroke-width="2.4" stroke-linecap="round"/>'
        '<line x1="12" y1="42" x2="56" y2="42" stroke="#E07B64" stroke-width="2.8" stroke-linecap="round"/>'
        '<line x1="12" y1="52" x2="52" y2="52" stroke="#9AA8B8" stroke-width="2.4" stroke-linecap="round"/>',
    )
    pink = sheet(
        2, 14, 78, 92, "#FADAD2", "#F3B6A7",
        '<rect x="4" y="4" width="60" height="82" rx="2" fill="none" stroke="#F4C2B6" stroke-width="1.2"/>'
        '<text x="30" y="42" text-anchor="middle" font-family="Roboto, sans-serif" font-size="13.2" font-weight="600" fill="#18222E">Secret</text>'
        '<text x="26" y="64" text-anchor="middle" font-family="Roboto, sans-serif" font-size="14.5" font-style="italic" font-weight="600" fill="#18222E">K</text>'
        '<text x="34" y="68" text-anchor="middle" font-family="Roboto, sans-serif" font-size="10.5" font-style="italic" font-weight="600" fill="#18222E">t</text>'
        '<text x="38" y="57" text-anchor="middle" font-family="Roboto, sans-serif" font-size="11.5" font-weight="700" fill="#18222E">−</text>',
    )
    front = sheet(
        58, 46, 82, 86, "#F1F5F9", "#D5E0EB",
        '<line x1="11" y1="18" x2="62" y2="18" stroke="#98A6B5" stroke-width="2.6" stroke-linecap="round"/>'
        '<line x1="11" y1="26" x2="66" y2="26" stroke="#D96B52" stroke-width="3.0" stroke-linecap="round"/>'
        '<line x1="11" y1="34" x2="48" y2="34" stroke="#D96B52" stroke-width="2.8" stroke-linecap="round"/>'
        '<text x="41" y="56" text-anchor="middle" font-family="Roboto, sans-serif" font-size="12.8" font-weight="500" fill="#18222E">Duplicate</text>'
        '<text x="41" y="72" text-anchor="middle" font-family="Roboto, sans-serif" font-size="12.8" font-weight="500" fill="#18222E">Spans</text>',
    )
    return f'<svg viewBox="0 0 156 138" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">{back1}{back2}{pink}{front}</svg>'


def _svg_logistic_curve() -> str:
    return f"""
    <svg viewBox="0 0 104 60" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <!-- Axes -->
      <path d="M12,8 V51 H96" fill="none" stroke="{ic.INK}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="12,3 8,10 16,10" fill="{ic.INK}"/>
      <polygon points="101,51 94,47 94,55" fill="{ic.INK}"/>
      <!-- Dashed inflection guide -->
      <line x1="12" y1="15" x2="62" y2="15" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="3.5 2.5"/>
      <line x1="62" y1="15" x2="62" y2="51" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="3.5 2.5"/>
      <!-- Smooth logistic S-curve -->
      <path d="M14,49 C38,49 48,44 58,28 C66,15 76,14 91,14" fill="none" stroke="{ic.INK}" stroke-width="2.5" stroke-linecap="round"/>
    </svg>
    """


def _svg_rollout_tree_17a() -> str:
    return f"""
    <svg viewBox="0 0 154 88" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <marker id="tArr" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5.2" markerHeight="5.2" orient="auto">
          <path d="M1,1.5 L8.5,5 L1,8.5 Z" fill="{ic.INK}"/>
        </marker>
      </defs>
      <!-- Root to Mid -->
      <line x1="21" y1="44" x2="51" y2="27" stroke="{ic.INK}" stroke-width="2.0" marker-end="url(#tArr)"/>
      <line x1="21" y1="44" x2="51" y2="61" stroke="{ic.INK}" stroke-width="2.0" marker-end="url(#tArr)"/>
      <!-- Mid to Leaves -->
      <line x1="65" y1="24" x2="96" y2="14" stroke="{ic.INK}" stroke-width="2.0" marker-end="url(#tArr)"/>
      <line x1="65" y1="26" x2="96" y2="41" stroke="{ic.INK}" stroke-width="2.0" marker-end="url(#tArr)"/>
      <line x1="65" y1="60" x2="96" y2="46" stroke="{ic.INK}" stroke-width="2.0" marker-end="url(#tArr)"/>
      <line x1="65" y1="63" x2="96" y2="74" stroke="{ic.INK}" stroke-width="2.2" marker-end="url(#tArr)"/>
      <!-- Leaves to Table Rows -->
      <line x1="114" y1="14" x2="146" y2="14" stroke="{ic.INK}" stroke-width="2.0" marker-end="url(#tArr)"/>
      <line x1="114" y1="44" x2="146" y2="44" stroke="{ic.INK}" stroke-width="2.0" marker-end="url(#tArr)"/>
      <line x1="114" y1="74" x2="146" y2="74" stroke="{ic.INK}" stroke-width="2.2" marker-end="url(#tArr)"/>

      <!-- Nodes -->
      <circle cx="14" cy="44" r="7.2" fill="#DCE5EE" stroke="{ic.INK}" stroke-width="2.1"/>
      <circle cx="59" cy="24" r="7.2" fill="#DCE5EE" stroke="{ic.INK}" stroke-width="2.1"/>
      <circle cx="59" cy="62" r="7.2" fill="{ic.TEAL_LIGHT}" stroke="{ic.INK}" stroke-width="2.1"/>
      <circle cx="105" cy="14" r="7.2" fill="#DCE5EE" stroke="{ic.INK}" stroke-width="2.1"/>
      <circle cx="105" cy="44" r="7.2" fill="#DCE5EE" stroke="{ic.INK}" stroke-width="2.1"/>
      <circle cx="105" cy="74" r="7.2" fill="{ic.TEAL_MID}" stroke="{ic.INK}" stroke-width="2.2"/>
    </svg>
    """


def _svg_submodular_curve() -> str:
    return f"""
    <svg viewBox="0 0 88 58" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="M10,8 V49 H79" fill="none" stroke="{ic.INK}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="10,3 6,10 14,10" fill="{ic.INK}"/>
      <polygon points="84,49 77,45 77,53" fill="{ic.INK}"/>
      <path d="M10,48 C15,24 38,14 74,12" fill="none" stroke="{ic.INK}" stroke-width="2.5" stroke-linecap="round"/>
      <text x="53" y="38" text-anchor="middle" font-family="Roboto, sans-serif" font-size="13.5" font-weight="500" fill="#111827">
        <tspan font-style="italic">F</tspan><tspan font-style="italic" font-size="10" dy="3">t</tspan><tspan dy="-3">(S)</tspan>
      </text>
    </svg>
    """


def build_html_17a() -> str:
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
    font-size: 25.5px;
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
    font-size: 18px;
    color: #0F172A;
  }}
  .col-sub {{
    margin-top: 1px;
    text-align: center;
    font-size: 13.6px;
    font-weight: 400;
    color: #1E293B;
  }}
  .sub-hdr {{
    text-align: center;
    font-family: 'Roboto Condensed', 'Roboto', sans-serif;
    font-weight: 700;
    font-size: 15.2px;
    color: #0F172A;
  }}
  i {{ font-style: italic; }}
  sub {{ font-size: 0.72em; vertical-align: -0.22em; line-height: 0; }}
  sup {{ font-size: 0.72em; vertical-align: 0.34em; line-height: 0; }}
  .ms {{
    display: inline-block;
    position: relative;
    vertical-align: baseline;
    margin-right: 0.24em;
  }}
  .ms .su {{
    position: absolute;
    left: 0.18em;
    top: -0.52em;
    font-size: 0.72em;
    font-style: normal;
    font-weight: 700;
  }}
  .ms .sb {{
    font-size: 0.72em;
    vertical-align: -0.24em;
  }}
</style>
</head>
<body>
<div class="canvas">

  <!-- ==================== GLOBAL SVG OVERLAY: OUTER FRAMES & ALL ARROWS ==================== -->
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

    <!-- Top & Bottom Outer Gray Dashed Rounded Containers (100% uniform SVG dash cadence) -->
    <rect x="16" y="45" width="1312" height="304" rx="18" fill="none" stroke="#858E99" stroke-width="2.4" stroke-dasharray="10.5 6.8"/>
    <rect x="16" y="396" width="1312" height="346" rx="18" fill="none" stroke="#858E99" stroke-width="2.4" stroke-dasharray="10.5 6.8"/>

    <!-- Top Pipeline Horizontal Solid Arrows -->
    <line x1="248" y1="159" x2="306" y2="159" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>
    <line x1="600" y1="159" x2="642" y2="159" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>
    <line x1="802" y1="159" x2="852" y2="159" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>
    <line x1="1072" y1="159" x2="1114" y2="159" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>

    <!-- 3 Top Diagnostic Callout Dashed Borders & Diagonal Dashed Arrows -->
    <rect x="86" y="255" width="360" height="80" rx="12" fill="none" stroke="#525D6B" stroke-width="1.9" stroke-dasharray="7.5 4.8"/>
    <line x1="266" y1="255" x2="305" y2="221" stroke="#334155" stroke-width="2.0" stroke-dasharray="6 4" marker-end="url(#arrDash)"/>

    <rect x="490" y="255" width="364" height="80" rx="12" fill="none" stroke="#525D6B" stroke-width="1.9" stroke-dasharray="7.5 4.8"/>
    <line x1="636" y1="255" x2="597" y2="221" stroke="#334155" stroke-width="2.0" stroke-dasharray="6 4" marker-end="url(#arrDash)"/>

    <rect x="898" y="255" width="376" height="80" rx="12" fill="none" stroke="#525D6B" stroke-width="1.9" stroke-dasharray="7.5 4.8"/>
    <line x1="1048" y1="255" x2="1010" y2="221" stroke="#334155" stroke-width="2.0" stroke-dasharray="6 4" marker-end="url(#arrDash)"/>

    <!-- Bottom Stage Upper Dashed Sub-box Borders -->
    <rect x="46" y="466" width="270" height="124" rx="11" fill="none" stroke="#5B6572" stroke-width="1.85" stroke-dasharray="6.5 4.3"/>
    <rect x="370" y="466" width="268" height="124" rx="11" fill="none" stroke="#5B6572" stroke-width="1.85" stroke-dasharray="6.5 4.3"/>
    <rect x="692" y="466" width="272" height="124" rx="11" fill="none" stroke="#5B6572" stroke-width="1.85" stroke-dasharray="6.5 4.3"/>
    <rect x="1028" y="466" width="270" height="124" rx="11" fill="none" stroke="#5B6572" stroke-width="1.85" stroke-dasharray="6.5 4.3"/>

    <!-- Stage-to-Stage Forward Horizontal Arrows (C1->C2, C2->C3, C3->C4) -->
    <line x1="328" y1="534" x2="355" y2="534" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>
    <line x1="650" y1="534" x2="677" y2="534" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>
    <line x1="976" y1="506" x2="1011" y2="506" stroke="#2A3441" stroke-width="2.4" marker-end="url(#arrSolid)"/>

    <!-- Internal Vertical Downward Arrows (Upper Sub-box -> Lower Solid Card) -->
    <line x1="181" y1="590" x2="181" y2="604" stroke="#2A3441" stroke-width="2.2" marker-end="url(#arrSolid)"/>
    <line x1="504" y1="590" x2="504" y2="604" stroke="#2A3441" stroke-width="2.2" marker-end="url(#arrSolid)"/>
    <line x1="828" y1="590" x2="828" y2="604" stroke="#2A3441" stroke-width="2.2" marker-end="url(#arrSolid)"/>
    <line x1="1163" y1="590" x2="1163" y2="604" stroke="#2A3441" stroke-width="2.2" marker-end="url(#arrSolid)"/>

    <!-- Surgical Repair Dashed Feedback Loop (C4 Dual-Channel Auditor -> C3 Clotho POV Weaver) -->
    <path d="M1028,528 H995 V650 H967" fill="none" stroke="#334155" stroke-width="1.95" stroke-dasharray="5.5 3.8" marker-end="url(#arrDash)"/>

    <!-- Bottom Closed-Loop State Update Feedback Arrow (C4 -> C1) -->
    <path d="M1163,704 V724 H181 V707" fill="none" stroke="#2A3441" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrSolid)"/>
  </svg>

  <!-- ==================== SECTION TITLES ==================== -->
  <div class="sec-title" style="top: 9px;">Diagnosed Problem: Omniscient State Leakage &amp; Outline Rigidity</div>
  <div class="sec-title" style="top: 359px;">Proposed Framework: MOIRAI</div>

  <!-- ==================== TOP HALF: 5-STEP PIPELINE ==================== -->
  <!-- Step 1: Real ConStory-Bench #1993 Dataset Input Dossier Card -->
  <div class="step-hdr" style="left: 42px; width: 206px;">ConStory-Bench Input</div>
  <div style="position:absolute; left:42px; top:88px; width:206px; height:142px;">
    <svg viewBox="0 0 206 142" width="206" height="142" style="position:absolute;left:0;top:0;">
      <path d="M8,1.5 H186 L204.5,20 V134 A6.5,6.5 0 0 1 198,140.5 H8 A6.5,6.5 0 0 1 1.5,134 V8 A6.5,6.5 0 0 1 8,1.5 Z"
            fill="#F3F6FA" stroke="#5B6673" stroke-width="2.1" stroke-linejoin="round"/>
      <path d="M8,1.5 H186 L204.5,20 V32 H1.5 V8 A6.5,6.5 0 0 1 8,1.5 Z"
            fill="#E1E8F0" stroke="#5B6673" stroke-width="2.0" stroke-linejoin="round"/>
      <path d="M186,1.5 V20 H204.5" fill="#CBD6E2" stroke="#5B6673" stroke-width="2.0" stroke-linejoin="round"/>
    </svg>
    <div style="position:relative; z-index:2; height:32px; display:flex; align-items:center; padding-left:11px; font-weight:700; font-size:14.2px; color:#0F172A;">
      ConStory-Bench #1993
    </div>
    <div style="position:relative; z-index:2; padding: 7px 9px 0 10px; display:flex; flex-direction:column; gap:7px; font-size:13.2px; color:#111827;">
      <div style="display:flex; align-items:center; gap:8px;">
        <div style="width:23px; height:19px; flex-shrink:0;">{ic.svg_dossier_keyhole()}</div>
        <div>Locked-Room POV (<i>a<sub>t</sub></i>)</div>
      </div>
      <div style="display:flex; align-items:center; gap:8px;">
        <div style="width:23px; height:21px; flex-shrink:0;">{ic.svg_topology_graph()}</div>
        <div>Cast <i>A</i>, Topology <i>G<sub>L</sub></i></div>
      </div>
      <div style="display:flex; align-items:flex-start; gap:8px;">
        <div style="width:21px; height:23px; flex-shrink:0; margin-top:2px;">{ic.svg_dossier_doc()}</div>
        <div style="line-height:1.22;">Secrets Φ<sub>0</sub>, Hooks <i>F</i><sub>0</sub><br><span style="font-size:12.4px; color:#1E293B;">(10K–20K w)</span></div>
      </div>
    </div>
  </div>

  <!-- Step 2: Frozen Plan + Global State -->
  <div class="step-hdr" style="left: 310px; width: 290px;">Frozen Plan + Global State</div>
  <div class="solid-card" style="left: 310px; top: 88px; width: 290px; height: 142px;">
    <!-- Left: Padlock + Ch.1/2/3 -->
    <div style="position:absolute; left:14px; top:30px; width:44px; height:54px;">{ic.svg_padlock("slate")}</div>
    <div style="position:absolute; left:64px; top:13px; width:56px; display:flex; flex-direction:column; align-items:center;">
      <div style="width:54px; height:23px; border:1.9px solid #222E3C; border-radius:4px; background:#DCE6F0; display:flex; align-items:center; justify-content:center; font-size:13px; font-weight:500;">Ch.1</div>
      <div style="width:2px; height:9px; background:#222E3C;"></div>
      <div style="width:54px; height:23px; border:1.9px solid #222E3C; border-radius:4px; background:#DCE6F0; display:flex; align-items:center; justify-content:center; font-size:13px; font-weight:500;">Ch.2</div>
      <div style="width:2px; height:9px; background:#222E3C;"></div>
      <div style="width:54px; height:23px; border:1.9px solid #222E3C; border-radius:4px; background:#DCE6F0; display:flex; align-items:center; justify-content:center; font-size:13px; font-weight:500;">Ch.3</div>
    </div>
    <div style="position:absolute; left:12px; bottom:9px; width:118px; text-align:center; font-size:13.2px; font-weight:500;">Frozen Outline</div>

    <!-- Center Plus -->
    <div style="position:absolute; left:131px; top:51px; font-size:24px; font-weight:700; color:#2C3744;">+</div>

    <!-- Right: Flat Global RAG S_t -->
    <div style="position:absolute; right:26px; top:11px; width:84px; height:89px;">{ic.svg_rag_cylinder_17a()}</div>
    <div style="position:absolute; right:8px; bottom:9px; width:136px; text-align:center; font-size:13.2px; font-weight:500;">
      Flat Global RAG <i>S<sub>t</sub></i>
    </div>
  </div>

  <!-- Step 3: Unmasked POV Prompt -->
  <div class="step-hdr" style="left: 632px; width: 184px;">Unmasked POV Prompt</div>
  <div style="position:absolute; left: 645px; top: 92px; width: 156px; height: 138px;">
    {_svg_unmasked_sheets_17a()}
  </div>

  <!-- Step 4: Single-Pass Chapter LLM -->
  <div class="step-hdr" style="left: 850px; width: 226px;">Single-Pass Chapter LLM</div>
  <div class="solid-card" style="left: 855px; top: 88px; width: 217px; height: 142px;">
    <div style="position:absolute; left:12px; top:25px; width:82px; height:82px;">{ic.svg_quill_gear_llm(True)}</div>
    <div style="position:absolute; right:10px; top:20px; width:108px; height:60px;">{ic.svg_sliders_funnel()}</div>
    <div style="position:absolute; right:12px; bottom:13px; width:104px; text-align:center; font-size:13.3px; line-height:1.22; font-weight:500;">
      Unverified<br>Decoding
    </div>
  </div>

  <!-- Step 5: Corrupted Long-Form Story -->
  <div class="step-hdr" style="left: 1106px; width: 214px;">Corrupted Long-Form Story</div>
  <div class="solid-card" style="left: 1117px; top: 88px; width: 188px; height: 142px;">
    <div style="position:absolute; left:14px; top:24px; display:flex; flex-direction:column; gap:10px;">
      <!-- Row 1 -->
      <div style="display:flex; width:146px; height:25px; border:1.9px solid #222E3C; border-radius:4px; overflow:hidden;">
        <div style="width:23px; background:#EBF1F6; border-right:1.9px solid #222E3C; display:flex; align-items:center; justify-content:center; font-weight:700; font-size:13.5px;">1</div>
        <div style="flex:1; background:#FAD8D0; display:flex; align-items:center; padding-left:8px; font-size:13px; font-weight:500;">POV Leaks</div>
      </div>
      <!-- Row 2 -->
      <div style="display:flex; width:156px; height:25px; border:1.9px solid #222E3C; border-radius:4px; overflow:hidden;">
        <div style="width:23px; background:#F8FAFC; border-right:1.9px solid #222E3C; display:flex; align-items:center; justify-content:center; font-weight:700; font-size:13.5px;">2</div>
        <div style="flex:1; background:#E2EAF2; display:flex; align-items:center; padding-left:8px; font-size:13px; font-weight:500;">Canon Drift</div>
      </div>
      <!-- Row 3 -->
      <div style="display:flex; width:140px; height:25px; border:1.9px solid #222E3C; border-radius:4px; overflow:hidden;">
        <div style="width:23px; background:#F8FAFC; border-right:1.9px solid #222E3C; display:flex; align-items:center; justify-content:center; font-weight:700; font-size:13.5px;">3</div>
        <div style="flex:1; background:#FAD8D0; display:flex; align-items:center; padding-left:8px; font-size:13px; font-weight:500;">Dropped Hooks</div>
      </div>
    </div>
    <!-- Coral downward-trend badge -->
    <div style="position:absolute; right:10px; top:12px; width:40px; height:40px; z-index:4;">
      {ic.svg_trend_badge_down()}
    </div>
  </div>

  <!-- Top Row 2: 3 Diagnostic Callout Boxes -->
  <div style="position:absolute; left:86px; top:255px; width:360px; height:80px; display:flex; align-items:center; padding:0 14px; gap:12px;">
    <div style="width:70px; height:58px; flex-shrink:0;">{ic.svg_scissors_branches()}</div>
    <div>
      <div style="font-family:'Roboto Condensed',sans-serif; font-weight:700; font-size:16.5px; color:#0F172A;">Frozen-Outline Rigidity</div>
      <div style="font-size:13.4px; line-height:1.28; color:#1E293B; margin-top:2px;">Static plans cannot re-route<br>emergent scene consequences</div>
    </div>
  </div>

  <div style="position:absolute; left:490px; top:255px; width:364px; height:80px; display:flex; align-items:center; padding:0 14px; gap:12px;">
    <div style="width:70px; height:58px; flex-shrink:0;">{ic.svg_keyhole_eye_leak(True)}</div>
    <div>
      <div style="font-family:'Roboto Condensed',sans-serif; font-weight:700; font-size:16.5px; color:#0F172A;">Omniscient Secret Leakage</div>
      <div style="font-size:13.4px; line-height:1.28; color:#1E293B; margin-top:2px;">Flat global state &amp; RAG expose<br><i>K</i><span class="ms"><i class="sb">t</i><span class="su">−</span></span> secrets to POV narrator</div>
    </div>
  </div>

  <div style="position:absolute; left:898px; top:255px; width:376px; height:80px; display:flex; align-items:center; padding:0 14px; gap:12px;">
    <div style="width:68px; height:58px; flex-shrink:0;">{ic.svg_decay_bars()}</div>
    <div>
      <div style="font-family:'Roboto Condensed',sans-serif; font-weight:700; font-size:16.5px; color:#0F172A;">Redundancy &amp; Hook Decay</div>
      <div style="font-size:13.4px; line-height:1.28; color:#1E293B; margin-top:2px;">Top-k BM25 repeats context &amp;<br>abandons Chekhov obligations</div>
    </div>
  </div>

  <!-- ==================== BOTTOM HALF: 4 STAGE COLUMNS ==================== -->

  <!-- ==================== C1: AESA State Automaton ==================== -->
  <div class="stage-col" style="left: 34px; width: 294px;">
    <div class="col-title">C1: AESA State Automaton</div>
    <div class="col-sub">Asymmetric Belief &amp; Event Replay</div>

    <!-- Upper sub-box -->
    <div style="position:absolute; left:12px; top:56px; width:264px; height:124px; padding:6px 8px;">
      <div class="sub-hdr">Event Replay &amp; Tensor</div>
      <!-- Left: Append-only replay + Merkle H -->
      <div style="position:absolute; left:7px; top:33px; width:96px; text-align:center; font-size:12.4px; line-height:1.35;">
        <div>Append-only</div>
        <div style="font-size:13px; font-weight:500;"><i>E</i><sub><i>t</i>−1</sub> → Ψ(<i>E</i><sub><i>t</i>−1</sub>)</div>
        <div style="display:flex; align-items:center; justify-content:center; gap:5px; margin-top:4px;">
          <div style="width:20px; height:24px;">{ic.svg_padlock("sand")}</div>
          <span style="font-size:13.5px; font-weight:500;"><i>H</i><sub><i>t</i>−1</sub></span>
        </div>
      </div>

      <div style="position:absolute; left:103px; top:64px; font-size:18px; font-weight:700; color:#2C3744;">+</div>

      <!-- Center: 2x2 4-state belief matrix -->
      <div style="position:absolute; left:119px; top:30px; width:74px; text-align:center;">
        <div style="font-size:12.8px; font-weight:500; margin-bottom:3px;"><i>K</i><sub><i>t</i>−1</sub>(<i>a, f</i>)</div>
        <div style="display:grid; grid-template-columns:1fr 1fr; width:66px; height:52px; margin:0 auto; border:1.9px solid #222E3C; font-size:11.6px; font-weight:600;">
          <div style="background:#9CC7C4; border-right:1.6px solid #222E3C; border-bottom:1.6px solid #222E3C; display:flex; align-items:center; justify-content:center;">Wit</div>
          <div style="background:#F5CE8B; border-bottom:1.6px solid #222E3C; display:flex; align-items:center; justify-content:center;">Susp</div>
          <div style="background:#EE9B86; border-right:1.6px solid #222E3C; display:flex; align-items:center; justify-content:center;">Mis</div>
          <div style="background:#FFFFFF; display:flex; align-items:center; justify-content:center;">Unk</div>
        </div>
      </div>

      <!-- Mini arrow to Pi_pov -->
      <svg style="position:absolute; left:190px; top:70px; width:22px; height:14px;" viewBox="0 0 22 14">
        <line x1="1" y1="7" x2="15" y2="7" stroke="#2A3441" stroke-width="1.9"/>
        <polygon points="21,7 13.5,3 13.5,11" fill="#2A3441"/>
      </svg>

      <!-- Right: Pi_pov tuple -->
      <div style="position:absolute; right:4px; top:31px; width:54px; text-align:center; font-size:12.8px; line-height:1.34; font-weight:500;">
        <div>Π<sub>pov</sub> =</div>
        <div>(<i>K</i><span class="ms"><i class="sb">t</i><span class="su">+</span></span>,</div>
        <div><i>M<sub>t</sub></i>,</div>
        <div><i>K</i><span class="ms"><i class="sb">t</i><span class="su">−</span></span>)</div>
      </div>
    </div>

    <!-- Lower solid card -->
    <div class="solid-card" style="left:12px; top:196px; width:268px; height:86px; border-radius:11px; padding:5px 10px;">
      <div class="sub-hdr">Obligation Queue <i>F</i><sub><i>t</i>−1</sub></div>
      <div style="display:flex; align-items:center; justify-content:space-between; margin-top:3px;">
        <div style="font-size:13.2px; font-weight:500;"><i>U</i>(<i>h, t</i>)</div>
        <div style="width:94px; height:52px;">{_svg_logistic_curve()}</div>
        <div style="display:flex; align-items:center; gap:6px;">
          <div style="width:28px; height:28px;">{ic.svg_clock_deadline(False)}</div>
          <div style="font-size:12.2px; line-height:1.25; text-align:center;">Deadline<br>[<i>t</i><sub>min</sub>, <i>t</i><sub>max</sub>]</div>
        </div>
      </div>
    </div>
  </div>

  <!-- ==================== C2: OCRP Rollout Planner ==================== -->
  <div class="stage-col" style="left: 358px; width: 292px;">
    <div class="col-title">C2: OCRP Rollout Planner</div>
    <div class="col-sub">Counterfactual Plot Search</div>

    <!-- Upper sub-box -->
    <div style="position:absolute; left:12px; top:56px; width:268px; height:124px; padding:6px 10px;">
      <div class="sub-hdr">K-Branch Rollout (<i>K</i> = 3)</div>
      <div style="display:flex; align-items:center; justify-content:space-between; margin-top:6px;">
        <div style="width:142px; height:82px;">{_svg_rollout_tree_17a()}</div>
        <div style="width:104px; border:2.0px solid #222E3C; border-radius:3px; overflow:hidden; font-size:12.6px; font-weight:500;">
          <div style="height:26px; background:#E5ECF3; border-bottom:1.7px solid #222E3C; display:flex; align-items:center; justify-content:center;">
            <span>Branch <i>B</i><sub>1</sub></span>
          </div>
          <div style="height:26px; background:#F5F8FB; border-bottom:1.7px solid #222E3C; display:flex; align-items:center; justify-content:center;">
            <span>Branch <i>B</i><sub>2</sub></span>
          </div>
          <div style="height:27px; background:#98C4C1; display:flex; align-items:center; justify-content:center; font-weight:600;">
            <span>Winning <i>B</i><span class="ms"><i class="sb">t</i><span class="su">*</span></span></span>
          </div>
        </div>
      </div>
    </div>

    <!-- Lower solid card -->
    <div class="solid-card" style="left:12px; top:196px; width:268px; height:86px; border-radius:11px; padding:5px 10px;">
      <div class="sub-hdr">Composite Scorer <i>S</i>(<i>B<sub>k</sub></i>)</div>
      <!-- 4 Score Component Meters -->
      <div style="display:grid; grid-template-columns:repeat(4, 1fr); gap:6px; margin-top:7px; padding:0 2px;">
        <div style="height:12px; border:1.7px solid #222E3C; border-radius:4px; background:#EEF2F6; overflow:hidden;">
          <div style="width:76%; height:100%; background:#7FB8B4;"></div>
        </div>
        <div style="height:12px; border:1.7px solid #222E3C; border-radius:4px; background:#EEF2F6; overflow:hidden;">
          <div style="width:78%; height:100%; background:#F2C879;"></div>
        </div>
        <div style="height:12px; border:1.7px solid #222E3C; border-radius:4px; background:#EEF2F6; overflow:hidden; display:flex;">
          <div style="width:52%; height:100%; background:#7FB8B4;"></div>
          <div style="width:26%; height:100%; background:#EA846C;"></div>
        </div>
        <div style="height:12px; border:1.7px solid #222E3C; border-radius:4px; background:#D8E0E8; overflow:hidden;">
          <div style="width:45%; height:100%; background:#EA846C;"></div>
        </div>
      </div>
      <div style="text-align:center; font-size:12.4px; margin-top:3px; color:#1E293B; font-weight:500;">
        Pace &nbsp;+&nbsp; Oblig &nbsp;+&nbsp; Irony &nbsp;−&nbsp; <i>V</i><sub>pre</sub>
      </div>
      <div style="text-align:center; font-size:13.4px; font-weight:600; margin-top:2px; color:#0F172A;">
        <i>B</i><span class="ms"><i class="sb">t</i><span class="su">*</span></span> = argmax <i>S</i>(<i>B<sub>k</sub></i>)
      </div>
    </div>
  </div>

  <!-- ==================== C3: ESCC & Clotho Weaver ==================== -->
  <div class="stage-col" style="left: 680px; width: 296px;">
    <div class="col-title">C3: ESCC &amp; Clotho Weaver</div>
    <div class="col-sub">POV-Safe Context &amp; Synthesis</div>

    <!-- Upper sub-box -->
    <div style="position:absolute; left:12px; top:56px; width:272px; height:124px; padding:6px 8px;">
      <div class="sub-hdr">Submodular Compiler (ESCC)</div>
      <div style="display:flex; align-items:center; justify-content:space-between; margin-top:5px; padding:0 2px;">
        <!-- Funnel -->
        <div style="display:flex; flex-direction:column; align-items:center; width:74px;">
          <div style="width:58px; height:54px;">{ic.svg_escc_filter_funnel(True)}</div>
          <div style="font-size:12.5px; font-weight:500; margin-top:2px;">Mask <i>K</i><span class="ms"><i class="sb">t</i><span class="su">−</span></span></div>
        </div>

        <div style="font-size:19px; font-weight:700; color:#2C3744; margin-bottom:14px;">+</div>

        <!-- Concave curve -->
        <div style="display:flex; flex-direction:column; align-items:center; width:88px;">
          <div style="width:82px; height:52px;">{_svg_submodular_curve()}</div>
          <div style="font-size:12.4px; font-weight:500; margin-top:3px;">|<i>C<sub>t</sub></i>| ≤ <i>B</i><sub>max</sub></div>
        </div>

        <!-- Mini arrow -->
        <svg width="22" height="16" viewBox="0 0 22 16" style="margin-bottom:14px;">
          <line x1="1" y1="8" x2="14" y2="8" stroke="#2A3441" stroke-width="2.0"/>
          <polygon points="21,8 13,3.5 13,12.5" fill="#2A3441"/>
        </svg>

        <!-- Safe Slate -->
        <div style="font-size:12.8px; line-height:1.25; text-align:center; font-weight:500; margin-bottom:10px;">
          Safe<br>Slate <i>C<sub>t</sub></i>
        </div>
      </div>
    </div>

    <!-- Lower solid card -->
    <div class="solid-card" style="left:12px; top:196px; width:272px; height:86px; border-radius:11px; padding:4px 9px;">
      <div class="sub-hdr">Clotho POV Weaver</div>
      <div style="display:flex; align-items:center; justify-content:space-between; margin-top:1px;">
        <!-- Snowflake + Pen -->
        <div style="display:flex; flex-direction:column; align-items:center; width:94px;">
          <div style="width:54px; height:29px;">{ic.svg_frozen_llm_pen(False)}</div>
          <div style="font-size:11.6px; font-weight:500; line-height:1.12; text-align:center; margin-top:1px;">
            Frozen LLM π<sub>θ</sub><br><span style="font-size:10.6px; color:#334155;">(No Training)</span>
          </div>
        </div>

        <!-- Tuple + Arrow -->
        <div style="display:flex; flex-direction:column; align-items:center; width:98px;">
          <div style="font-size:12.5px; font-weight:500; margin-bottom:3px;">
            (Π<sub>pov</sub>, <i>C<sub>t</sub></i>, <i>B</i><span class="ms"><i class="sb">t</i><span class="su">*</span></span>)
          </div>
          <svg width="92" height="14" viewBox="0 0 92 14">
            <line x1="2" y1="7" x2="82" y2="7" stroke="#2A3441" stroke-width="2.1"/>
            <polygon points="90,7 80,2.5 80,11.5" fill="#2A3441"/>
          </svg>
        </div>

        <!-- Chapter Draft c_t -->
        <div style="font-size:13px; font-weight:500; line-height:1.22; text-align:center; width:58px;">
          Chapter<br>Draft <i>c<sub>t</sub></i>
        </div>
      </div>
    </div>
  </div>

  <!-- Vertical Surgical Repair Label cleanly centered on dashed line in 38px C3-C4 corridor -->
  <div style="position:absolute; left:947px; top:574px; width:96px; height:28px; background:#FFFFFF; z-index:25;
              transform:rotate(-90deg); display:flex; flex-direction:column; align-items:center; justify-content:center;
              font-size:11.4px; line-height:1.15; font-weight:500; color:#0F172A;">
    <span>Surgical Repair</span>
    <span>(<i>r</i> ≤ <i>R</i><sub>max</sub>)</span>
  </div>

  <!-- ==================== C4: DIVG Verification Gate ==================== -->
  <div class="stage-col" style="left: 1014px; width: 296px;">
    <div class="col-title">C4: DIVG Verification Gate</div>
    <div class="col-sub">Surgical Audit &amp; State Seal</div>

    <!-- Upper sub-box -->
    <div style="position:absolute; left:14px; top:56px; width:270px; height:124px; padding:6px 10px;">
      <div class="sub-hdr">Dual-Channel Auditor</div>
      <div style="display:flex; align-items:center; justify-content:space-around; margin-top:5px;">
        <div style="display:flex; flex-direction:column; align-items:center; width:108px;">
          <div style="width:64px; height:52px;">{ic.svg_dfa_dual_gears()}</div>
          <div style="font-size:12.2px; line-height:1.2; text-align:center; font-weight:500; margin-top:2px;">
            <i>K</i><span class="ms"><i class="sb">t</i><span class="su">−</span></span> &amp; Topology<br>DFA
          </div>
        </div>

        <div style="font-size:20px; font-weight:700; color:#2C3744; margin-bottom:16px;">+</div>

        <div style="display:flex; flex-direction:column; align-items:center; width:108px;">
          <div style="width:68px; height:52px;">{ic.svg_prosecutor_scale(True)}</div>
          <div style="font-size:12.2px; line-height:1.2; text-align:center; font-weight:500; margin-top:2px;">
            Cross-Model<br>Prosecutor
          </div>
        </div>
      </div>
    </div>

    <!-- Lower solid card -->
    <div class="solid-card" style="left:14px; top:196px; width:270px; height:86px; border-radius:11px; padding:5px 10px;">
      <div class="sub-hdr">Atomic State Commit</div>
      <div style="display:flex; align-items:center; justify-content:space-between; margin-top:2px;">
        <div style="width:74px; height:56px;">{ic.svg_sealed_ledger_chain()}</div>
        <div style="font-size:12.8px; line-height:1.24; text-align:center; font-weight:500;">
          Sealed<br>Digest <i>H<sub>t</sub></i>
        </div>
        <svg width="24" height="16" viewBox="0 0 24 16">
          <line x1="1" y1="8" x2="16" y2="8" stroke="#2A3441" stroke-width="2.1"/>
          <polygon points="23,8 15,3.5 15,12.5" fill="#2A3441"/>
        </svg>
        <div style="font-size:12.8px; line-height:1.24; text-align:center; font-weight:500;">
          Verified <i>c<sub>t</sub></i><br>&amp; State <i>S<sub>t</sub></i>
        </div>
      </div>
    </div>
  </div>

  <!-- Bottom Closed-Loop State Update Label -->
  <div style="position:absolute; left:181px; top:711px; width:982px; height:24px; z-index:25;
              display:flex; align-items:center; justify-content:center; font-size:14.4px; font-weight:500; color:#0F172A;">
    <span style="background:#FFFFFF; padding:0 12px;">State Update <i>S<sub>t</sub></i> = (<i>E<sub>t</sub></i>, <i>K<sub>t</sub></i>, <i>F<sub>t</sub></i>, <i>H<sub>t</sub></i>)</span>
  </div>

</div>
</body>
</html>
"""


def main() -> int:
    from playwright.sync_api import sync_playwright

    SHARED_DIR.mkdir(parents=True, exist_ok=True)
    out_png = SHARED_DIR / "moirai_method.png"
    out_pdf = SHARED_DIR / "moirai_method.pdf"

    html_str = build_html_17a()
    tmp_html = Path("/tmp/moirai_17a_vector.html")
    tmp_raw_png = Path("/tmp/moirai_17a_raw.png")
    tmp_html.write_text(html_str, encoding="utf-8")

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1344, "height": 756}, device_scale_factor=4)
        page.goto(f"file://{tmp_html}")
        page.screenshot(path=str(tmp_raw_png), full_page=False)
        page.pdf(
            path=str(out_pdf),
            width="1344px",
            height="756px",
            print_background=True,
            margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
        )
        browser.close()

    im = Image.open(tmp_raw_png).convert("RGB")
    assert im.size == (5376, 3024), f"Expected (5376, 3024), got {im.size}"
    arr = np.asarray(im)
    assert tuple(arr[10, 10]) == (255, 255, 255), f"Corner pixel not pure white: {arr[10, 10]}"
    im.save(out_png, format="PNG", optimize=True, dpi=(600, 600))
    _scrub_pdf_metadata(out_pdf)

    tmp_html.unlink(missing_ok=True)
    tmp_raw_png.unlink(missing_ok=True)

    for venue in ("acl2027", "icml2027", "neurips2027"):
        vf = REPO / "papers" / venue / "figures"
        if vf.exists():
            shutil.copy2(out_png, vf / "moirai_method.png")
            shutil.copy2(out_pdf, vf / "moirai_method.pdf")

    print(f"Saved 100% vector 600-DPI UHD MOIRAI 17a framework: {out_png} ({im.size}) & vector {out_pdf}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
