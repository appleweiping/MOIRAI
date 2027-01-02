#!/usr/bin/env python3
"""Multi-tone dark-outlined Illustrator-grade SVG icon library for MOIRAI 17a & 17b frameworks.

Every icon uses uniform #222E3C dark ink strokes, rounded caps/joins, unified compound paths
(zero internal seam lines or cord overlaps), and two-tone NPG fills with subtle inner bevel
highlights so that at 400%-1600% reviewer zoom (both 5376x3024 600-DPI PNG and true vector PDF)
there are zero raster artifacts, zero upscaling blur, and zero geometric asymmetries.
"""

from __future__ import annotations

import math
from pathlib import Path


INK = "#222E3C"
SLATE_LIGHT = "#D5E0EB"
SLATE_MID = "#9BB0C4"
SLATE_DARK = "#6D879F"
TEAL_LIGHT = "#B7DCD9"
TEAL_MID = "#7EB8B4"
TEAL_DARK = "#549692"
CORAL_LIGHT = "#F8CFC6"
CORAL_MID = "#EA846C"
CORAL_DARK = "#D4654D"
AMBER_LIGHT = "#FAE3B4"
AMBER_MID = "#EFC371"
AMBER_DARK = "#DA9F43"
SAND_LIGHT = "#EFE4D4"
SAND_MID = "#D9C3A5"
ICE_BLUE = "#4C8FB6"


def gear_path(
    cx: float,
    cy: float,
    r_outer: float,
    r_root: float,
    n_teeth: int,
    phase_deg: float = 0.0,
) -> str:
    """Generate a mathematically symmetric involute-style flat-topped gear polygon path."""
    pts: list[tuple[float, float]] = []
    step = 2.0 * math.pi / n_teeth
    p0 = math.radians(phase_deg)
    f_root1 = 0.14
    f_top1 = 0.25
    f_top2 = 0.53
    f_root2 = 0.64
    for i in range(n_teeth):
        base = p0 + i * step
        for frac, rad in (
            (0.0, r_root),
            (f_root1, r_root),
            (f_top1, r_outer),
            (f_top2, r_outer),
            (f_root2, r_root),
        ):
            ang = base + frac * step
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    cmds = [f"M {pts[0][0]:.2f},{pts[0][1]:.2f}"]
    cmds.extend(f"L {x:.2f},{y:.2f}" for x, y in pts[1:])
    cmds.append("Z")
    return " ".join(cmds)


def _unified_keyhole_path(cx: float, cy_circle: float, r: float, neck_half_w: float, base_half_w: float, y_bottom: float) -> str:
    """Return a single dead-symmetric closed SVG path for a classic circle-and-trapezoid keyhole."""
    dy = math.sqrt(max(0.01, r * r - neck_half_w * neck_half_w))
    y_neck = cy_circle + dy
    x_nl = cx - neck_half_w
    x_nr = cx + neck_half_w
    x_bl = cx - base_half_w
    x_br = cx + base_half_w
    return (
        f"M {x_nl:.2f},{y_neck:.2f} "
        f"A {r:.2f},{r:.2f} 0 1 1 {x_nr:.2f},{y_neck:.2f} "
        f"L {x_br:.2f},{y_bottom:.2f} "
        f"H {x_bl:.2f} Z"
    )


def svg_dossier_keyhole() -> str:
    """Mini locked-room dossier badge for 17a ConStory-Bench #1993 row 1."""
    kh = _unified_keyhole_path(14.0, 13.0, 1.35, 0.65, 1.2, 16.5)
    return f"""
    <svg viewBox="0 0 28 24" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="M9,6.5 V4.8 A5,3.8 0 0 1 19,4.8 V6.5" fill="none" stroke="{INK}" stroke-width="2.0" stroke-linecap="round"/>
      <rect x="2.5" y="6.5" width="23" height="15" rx="3.2" fill="{SLATE_MID}" stroke="{INK}" stroke-width="1.9"/>
      <path d="M4.5,8.4 H23.5" stroke="#EBF1F6" stroke-width="1.4" stroke-linecap="round"/>
      <circle cx="14" cy="14.2" r="4.6" fill="#EBF1F6" stroke="{INK}" stroke-width="1.6"/>
      <path d="{kh}" fill="{INK}"/>
    </svg>
    """


def svg_dossier_chat() -> str:
    """Mini bilingual speech-card icon for 17b ConStory-Bench & ToM row 1."""
    return f"""
    <svg viewBox="0 0 28 24" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="M3.5,4.2 H24.5 A2.4,2.4 0 0 1 26.9,6.6 V15.0 A2.4,2.4 0 0 1 24.5,17.4 H11.5 L6.5,21.4 V17.4 H3.5 A2.4,2.4 0 0 1 1.1,15.0 V6.6 A2.4,2.4 0 0 1 3.5,4.2 Z"
            fill="{SLATE_LIGHT}" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"/>
      <line x1="6.8" y1="8.3" x2="21.0" y2="8.3" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>
      <line x1="6.8" y1="11.3" x2="18.2" y2="11.3" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>
      <line x1="6.8" y1="14.3" x2="14.2" y2="14.3" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>
    </svg>
    """


def svg_topology_graph() -> str:
    """Mini 3-node spatial topology graph G_L for 17a & 17b dataset cards."""
    return f"""
    <svg viewBox="0 0 28 26" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <line x1="14" y1="5.5" x2="6" y2="19.5" stroke="{INK}" stroke-width="2.0"/>
      <line x1="14" y1="5.5" x2="22" y2="19.5" stroke="{INK}" stroke-width="2.0"/>
      <line x1="6" y1="19.5" x2="22" y2="19.5" stroke="{INK}" stroke-width="2.0"/>
      <circle cx="14" cy="5.5" r="4.0" fill="{TEAL_MID}" stroke="{INK}" stroke-width="1.8"/>
      <circle cx="6" cy="19.5" r="4.0" fill="{SLATE_MID}" stroke="{INK}" stroke-width="1.8"/>
      <circle cx="22" cy="19.5" r="4.0" fill="{SLATE_MID}" stroke="{INK}" stroke-width="1.8"/>
      <circle cx="12.9" cy="4.4" r="1.0" fill="#FFFFFF" opacity="0.78"/>
      <circle cx="4.9" cy="18.4" r="1.0" fill="#FFFFFF" opacity="0.78"/>
      <circle cx="20.9" cy="18.4" r="1.0" fill="#FFFFFF" opacity="0.78"/>
    </svg>
    """


def svg_dossier_doc() -> str:
    """Mini folded-corner document icon for 17a dataset card row 3."""
    return f"""
    <svg viewBox="0 0 26 28" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="M4,2.5 H16.8 L22.5,8.2 V24.5 A1.8,1.8 0 0 1 20.7,26.3 H4 A1.8,1.8 0 0 1 2.2,24.5 V4.3 A1.8,1.8 0 0 1 4,2.5 Z"
            fill="#F4F7FA" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"/>
      <path d="M16.8,2.5 V8.2 H22.5" fill="{SLATE_LIGHT}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>
      <line x1="6.5" y1="12.5" x2="18.5" y2="12.5" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>
      <line x1="6.5" y1="16.5" x2="18.5" y2="16.5" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>
      <line x1="6.5" y1="20.5" x2="14.5" y2="20.5" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>
    </svg>
    """


def svg_padlock(tone: str = "slate") -> str:
    """Two-tone shaded padlock icon with single unified seam-free keyhole path."""
    if tone == "amber":
        body_main, body_hi, body_sh = AMBER_MID, AMBER_LIGHT, AMBER_DARK
    elif tone == "sand":
        body_main, body_hi, body_sh = SAND_MID, SAND_LIGHT, "#BEA483"
    else:
        body_main, body_hi, body_sh = SLATE_MID, "#DCE6F0", SLATE_DARK
    kh = _unified_keyhole_path(28.0, 42.2, 4.1, 1.9, 3.2, 53.5)
    return f"""
    <svg viewBox="0 0 56 68" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <!-- Shackle -->
      <path d="M15,29 V19 A13,13 0 0 1 41,19 V29 H34.5 V19 A6.5,6.5 0 0 0 21.5,19 V29 Z"
            fill="#DCE4EC" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>
      <path d="M17.8,26 V19 A10.2,10.2 0 0 1 38.2,19" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" opacity="0.85"/>
      <!-- Lock body -->
      <rect x="7" y="28.5" width="42" height="34" rx="5.5" fill="{body_main}" stroke="{INK}" stroke-width="2.5"/>
      <rect x="41" y="30" width="6.5" height="31" rx="2.5" fill="{body_sh}" opacity="0.38"/>
      <path d="M10.5,32 H44" stroke="{body_hi}" stroke-width="2.2" stroke-linecap="round"/>
      <rect x="7" y="28.5" width="42" height="34" rx="5.5" fill="none" stroke="{INK}" stroke-width="2.5"/>
      <!-- Unified seam-free keyhole -->
      <path d="{kh}" fill="#465668" stroke="{INK}" stroke-width="2.0" stroke-linejoin="round"/>
    </svg>
    """


def svg_rag_cylinder_17a() -> str:
    """3D-flat gridded database cylinder with glowing coral secret cell for 17a Flat Global RAG S_t."""
    return f"""
    <svg viewBox="0 0 88 94" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <clipPath id="cylClip17a">
          <path d="M10,20 A34,11 0 0 1 78,20 V74 A34,11 0 0 1 10,74 Z"/>
        </clipPath>
      </defs>
      <path d="M10,20 A34,11 0 0 1 78,20 V74 A34,11 0 0 1 10,74 Z" fill="#CFD9E3"/>
      <g clip-path="url(#cylClip17a)">
        <rect x="10" y="10" width="18" height="80" fill="#E6EDF4"/>
        <rect x="61" y="10" width="18" height="80" fill="#B5C4D3"/>
        <line x1="31" y1="24" x2="31" y2="85" stroke="{INK}" stroke-width="2.1"/>
        <line x1="57" y1="24" x2="57" y2="85" stroke="{INK}" stroke-width="2.1"/>
        <path d="M10,34 A34,10.5 0 0 0 78,34" fill="none" stroke="{INK}" stroke-width="2.2"/>
        <path d="M10,48.5 A34,10.5 0 0 0 78,48.5" fill="none" stroke="{INK}" stroke-width="2.2"/>
        <path d="M10,63 A34,10.5 0 0 0 78,63" fill="none" stroke="{INK}" stroke-width="2.2"/>
      </g>
      <path d="M31,41.6 Q44,44.4 57,41.6 V56.1 Q44,58.9 31,56.1 Z" fill="{CORAL_MID}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
      <path d="M33.2,43.6 Q44,46.0 54.8,43.6" fill="none" stroke="{CORAL_LIGHT}" stroke-width="1.6" stroke-linecap="round"/>
      <path d="M10,20 V74 A34,11 0 0 0 78,74 V20" fill="none" stroke="{INK}" stroke-width="2.5"/>
      <ellipse cx="44" cy="20" rx="34" ry="11" fill="#E6EDF4" stroke="{INK}" stroke-width="2.5"/>
      <ellipse cx="44" cy="20" rx="28.5" ry="7.8" fill="#D7E1EC"/>
    </svg>
    """


def svg_rag_cylinder_17b() -> str:
    """3-tier 3D database cylinder with unpartitioned teal/coral/amber secret blocks for 17b."""
    return f"""
    <svg viewBox="0 0 88 94" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <clipPath id="cylClip17b">
          <path d="M10,20 A34,11 0 0 1 78,20 V74 A34,11 0 0 1 10,74 Z"/>
        </clipPath>
      </defs>
      <path d="M10,20 A34,11 0 0 1 78,20 V74 A34,11 0 0 1 10,74 Z" fill="#D4DEE8"/>
      <g clip-path="url(#cylClip17b)">
        <rect x="10" y="10" width="19" height="80" fill="#EAF0F6"/>
        <rect x="61" y="10" width="18" height="80" fill="#BAC8D6"/>
        <path d="M10,39 A34,10.5 0 0 0 78,39" fill="none" stroke="{INK}" stroke-width="2.3"/>
        <path d="M10,57 A34,10.5 0 0 0 78,57" fill="none" stroke="{INK}" stroke-width="2.3"/>
      </g>
      <path d="M54,29 L69,26.5 V35.5 L54,38 Z" fill="{SLATE_DARK}" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"/>
      <path d="M36,48.5 L50,48.5 V57 L36,57 Z" fill="{CORAL_MID}" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"/>
      <path d="M55,47.5 L69,45 V53.8 L55,56.3 Z" fill="{CORAL_LIGHT}" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"/>
      <path d="M36,66 L50,66 V74.5 L36,74.5 Z" fill="{AMBER_MID}" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"/>
      <path d="M55,65.2 L69,62.7 V71.5 L55,74 Z" fill="{CORAL_MID}" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"/>
      <path d="M10,20 V74 A34,11 0 0 0 78,74 V20" fill="none" stroke="{INK}" stroke-width="2.5"/>
      <ellipse cx="44" cy="20" rx="34" ry="11" fill="#EAF0F6" stroke="{INK}" stroke-width="2.5"/>
      <ellipse cx="44" cy="20" rx="28" ry="7.6" fill="#DCE5EF"/>
    </svg>
    """


def svg_quill_gear_llm(with_scroll: bool = True) -> str:
    """Quill feather + precision 8-tooth gear (+ clean parchment scroll or cleanly separated background gear)."""
    g_outer = gear_path(56.0, 56.0, 17.5, 13.0, 8, phase_deg=11.0)
    g_big_bg = gear_path(27.0, 34.0, 21.0, 15.8, 10, phase_deg=9.0)
    scroll_part = (
        f"""
        <!-- Clean parchment sheet with closed rolled bottom lip -->
        <rect x="7" y="13" width="41" height="51" rx="5" fill="#F4F8FB" stroke="{INK}" stroke-width="2.3"/>
        <path d="M11,17 H44" stroke="#FFFFFF" stroke-width="2.0" stroke-linecap="round"/>
        <rect x="7" y="60" width="36" height="8" rx="4" fill="{SLATE_LIGHT}" stroke="{INK}" stroke-width="2.2"/>
        """
        if with_scroll
        else f"""
        <!-- Cleanly separated background gear so quill tip at (13, 62) is 100% unobstructed -->
        <path d="{g_big_bg}" fill="#E4ECF3" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
        <circle cx="27" cy="34" r="9.2" fill="#FFFFFF" stroke="{INK}" stroke-width="2.0"/>
        """
    )
    quill_shift = "translate(2, -4.5)" if with_scroll else "translate(0, 0)"
    ink_trace = (
        f'<line x1="15.5" y1="57" x2="28" y2="57" stroke="{TEAL_DARK}" stroke-width="2.0" stroke-linecap="round"/>'
        if with_scroll
        else ""
    )
    return f"""
    <svg viewBox="0 0 80 80" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      {scroll_part}
      {ink_trace}
      <g transform="{quill_shift}">
        <!-- Diagonal two-tone feather quill -->
        <path d="M18,56 C21,38 35,19 59,10 C57,24 50,34 43,38 L47,39 C40,45 31,49 23,49 Z"
              fill="{SLATE_DARK}" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
        <path d="M22,50 C26,35 37,21 56,12.5 C47,20 34,33 25,47 Z" fill="{SLATE_MID}"/>
        <!-- Quill shaft & crisp nib tip -->
        <path d="M13.5,61.5 L22,49 C30,36 42,23 57,12" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linecap="round"/>
        <path d="M13.5,61.5 L18.8,51.5 L22.8,55.2 Z" fill="#EBF1F6" stroke="{INK}" stroke-width="1.9" stroke-linejoin="round"/>
      </g>
      <!-- Precision foreground 8-tooth gear -->
      <path d="{g_outer}" fill="{SLATE_MID}" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
      <circle cx="56" cy="56" r="7.2" fill="#FFFFFF" stroke="{INK}" stroke-width="2.2"/>
    </svg>
    """


def svg_sliders_funnel() -> str:
    """Three horizontal tuning sliders + warm two-tone cone funnel for Single-Pass LLM card."""
    return f"""
    <svg viewBox="0 0 112 62" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <line x1="6" y1="13" x2="54" y2="13" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>
      <circle cx="40" cy="13" r="5.2" fill="#CFD8E2" stroke="{INK}" stroke-width="2.2"/>
      <line x1="6" y1="29" x2="54" y2="29" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>
      <circle cx="21" cy="29" r="5.2" fill="{CORAL_MID}" stroke="{INK}" stroke-width="2.2"/>
      <line x1="6" y1="45" x2="54" y2="45" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>
      <circle cx="35" cy="45" r="5.2" fill="{SLATE_MID}" stroke="{INK}" stroke-width="2.2"/>

      <path d="M66,13 L84,36 V54 L92,49 V36 L108,13 Z" fill="{SAND_MID}" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
      <path d="M69,14 L85.5,35.5 V51.5 L88,50 V35.5 L77,14 Z" fill="{SAND_LIGHT}" opacity="0.7"/>
      <path d="M66,13 L84,36 V54 L92,49 V36 L108,13 Z" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
      <ellipse cx="87" cy="13" rx="21" ry="4.8" fill="{SAND_LIGHT}" stroke="{INK}" stroke-width="2.3"/>
    </svg>
    """


def svg_trend_badge_down() -> str:
    """Coral circular badge with crisp downward zigzag trend arrow."""
    return f"""
    <svg viewBox="0 0 44 44" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <circle cx="22" cy="22" r="19.5" fill="{CORAL_MID}" stroke="{INK}" stroke-width="2.4"/>
      <path d="M9,15 A16,16 0 0 1 31,9" fill="none" stroke="{CORAL_LIGHT}" stroke-width="2.2" stroke-linecap="round"/>
      <path d="M11,15 L18.5,22.5 L23,18 L32,27" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M25.5,27.5 H32.5 V20.5" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
    """


def svg_scissors_branches() -> str:
    """Two-tone coral-handle & steel-blade scissors cutting 3 branching storyline arrows (17a Callout 1)."""
    return f"""
    <svg viewBox="0 0 92 74" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <!-- 3 Symmetric branching arrows on right -->
      <path d="M44,21 V13 A5,5 0 0 1 49,8 H69" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>
      <path d="M64,3.5 L71,8 L64,12.5" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>

      <line x1="45" y1="37" x2="70" y2="37" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>
      <path d="M64,32.5 L71,37 L64,41.5" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>

      <path d="M44,53 V61 A5,5 0 0 0 49,66 H69" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>
      <path d="M64,61.5 L71,66 L64,70.5" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>

      <!-- Symmetric crossed steel blades -->
      <path d="M20,25 L55,51 C52,55 46,55 41,51 L17,32 Z" fill="#DCE5EE" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
      <path d="M17,42 L41,23 C46,19 52,19 55,23 L20,49 Z" fill="#F0F5FA" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
      <circle cx="30" cy="37" r="2.4" fill="#FFFFFF" stroke="{INK}" stroke-width="1.9"/>

      <!-- Coral ring handles -->
      <circle cx="14.5" cy="21" r="9.6" fill="{CORAL_MID}" stroke="{INK}" stroke-width="2.3"/>
      <circle cx="14.5" cy="21" r="4.8" fill="#FFFFFF" stroke="{INK}" stroke-width="2.1"/>

      <circle cx="14.5" cy="53" r="9.6" fill="{CORAL_MID}" stroke="{INK}" stroke-width="2.3"/>
      <circle cx="14.5" cy="53" r="4.8" fill="#FFFFFF" stroke="{INK}" stroke-width="2.1"/>
    </svg>
    """


def svg_scissors_overwrite() -> str:
    """Dead-symmetric teal-handled scissors + intact summary card & clean orthogonal arrows (17b Callout 1)."""
    return f"""
    <svg viewBox="0 0 92 78" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <!-- Clean intact summary card top-right (zero broken corners!) -->
      <rect x="48" y="6" width="36" height="29" rx="4.5" fill="#EDF3F8" stroke="{INK}" stroke-width="2.3"/>
      <line x1="54" y1="14" x2="77" y2="14" stroke="{INK}" stroke-width="2.1" stroke-linecap="round"/>
      <line x1="54" y1="20.5" x2="77" y2="20.5" stroke="{INK}" stroke-width="2.1" stroke-linecap="round"/>
      <line x1="54" y1="27" x2="67" y2="27" stroke="{CORAL_DARK}" stroke-width="2.2" stroke-linecap="round"/>

      <!-- Clean upper orthogonal arrow into summary card -->
      <path d="M31,27 V19.5 A4.5,4.5 0 0 1 35.5,15 H42.5" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>
      <path d="M39,11.2 L44.5,15 L39,18.8" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>

      <!-- Clean lower orthogonal arrow into severed state chip -->
      <path d="M44,56 V63 A3.5,3.5 0 0 0 47.5,66.5 H57.5" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>
      <path d="M54,62.8 L59.5,66.5 L54,70.2" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
      <rect x="63" y="59.5" width="20" height="14" rx="3.5" fill="{SLATE_LIGHT}" stroke="{INK}" stroke-width="2.2"/>

      <!-- Dead-symmetric scissors centered vertically around y=46 (handles both at cx=13.5!) -->
      <path d="M18,36.5 L49,54 C46.5,57.5 41.5,57.5 37.5,54.5 L15.5,42 Z" fill="#DCE5EE" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
      <path d="M15.5,50 L37.5,37.5 C41.5,34.5 46.5,34.5 49,38 L18,55.5 Z" fill="#F2F6FA" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
      <circle cx="27" cy="46" r="2.2" fill="#FFFFFF" stroke="{INK}" stroke-width="1.8"/>

      <circle cx="13.5" cy="35.5" r="8.4" fill="{TEAL_MID}" stroke="{INK}" stroke-width="2.2"/>
      <circle cx="13.5" cy="35.5" r="4.1" fill="#FFFFFF" stroke="{INK}" stroke-width="2.0"/>

      <circle cx="13.5" cy="56.5" r="8.4" fill="{TEAL_MID}" stroke="{INK}" stroke-width="2.2"/>
      <circle cx="13.5" cy="56.5" r="4.1" fill="#FFFFFF" stroke="{INK}" stroke-width="2.0"/>
    </svg>
    """


def svg_keyhole_eye_leak(with_eye: bool = True) -> str:
    """Dead-vertical concentric keyhole + split POV barrier aperture + symmetric coral leak beam."""
    outer_kh = _unified_keyhole_path(25.0, 27.5, 11.8, 5.6, 10.2, 59.0)
    if with_eye:
        return f"""
        <svg viewBox="0 0 88 74" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
          <!-- Dead-symmetric outer slate keyhole silhouette -->
          <path d="{outer_kh}" fill="{SLATE_DARK}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>
          <path d="M17,25.5 A8.5,8.5 0 0 1 30,19.5" fill="none" stroke="{SLATE_LIGHT}" stroke-width="1.8" stroke-linecap="round"/>

          <!-- Isometric split barrier wall (upper & lower panels around aperture y=27..47) -->
          <polygon points="49,10 57,6 57,26 49,26" fill="#DCE4EC" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
          <polygon points="49,48 57,48 57,68 49,64" fill="#DCE4EC" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>

          <!-- Symmetric coral leak cone (drawn BEHIND the eye so eyelids bound it cleanly!) -->
          <polygon points="65,28 29,37 65,46" fill="{CORAL_MID}" opacity="0.84"/>
          <line x1="59" y1="29.5" x2="29" y2="37" stroke="{CORAL_DARK}" stroke-width="1.6" stroke-linecap="round"/>
          <line x1="59" y1="44.5" x2="29" y2="37" stroke="{CORAL_DARK}" stroke-width="1.6" stroke-linecap="round"/>

          <!-- Crisp anatomical vector eye on right -->
          <path d="M51,37 C57,26 75,26 82,37 C75,48 57,48 51,37 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>
          <circle cx="66.5" cy="37" r="7.2" fill="{SLATE_DARK}" stroke="{INK}" stroke-width="2.1"/>
          <circle cx="66.5" cy="37" r="3.6" fill="{INK}"/>
          <circle cx="64.2" cy="34.8" r="1.6" fill="#FFFFFF"/>
        </svg>
        """
    inner_kh = _unified_keyhole_path(25.0, 27.5, 4.4, 2.0, 2.9, 44.5)
    return f"""
    <svg viewBox="0 0 86 74" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <!-- Dead-symmetric concentric outer slate & inner coral keyhole (single seam-free path!) -->
      <path d="{outer_kh}" fill="{SLATE_DARK}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>
      <path d="M17,25.5 A8.5,8.5 0 0 1 30,19.5" fill="none" stroke="{SLATE_LIGHT}" stroke-width="1.8" stroke-linecap="round"/>
      <path d="{inner_kh}" fill="{CORAL_MID}" stroke="{INK}" stroke-width="2.0" stroke-linejoin="round"/>

      <!-- Split barrier wall with clean aperture gap y=26..48 -->
      <polygon points="54,10 62,6 62,25.5 54,25.5" fill="#E3EAF1" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
      <polygon points="54,48.5 62,48.5 62,68 54,64" fill="#E3EAF1" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>

      <!-- Dead-symmetric coral leak cone passing cleanly through barrier aperture into keyhole center -->
      <polygon points="78,25.5 26.5,37 78,48.5" fill="{CORAL_MID}" opacity="0.78"/>
      <line x1="77.5" y1="25.6" x2="26.5" y2="37" stroke="{CORAL_DARK}" stroke-width="1.6" stroke-linecap="round"/>
      <line x1="77.5" y1="48.4" x2="26.5" y2="37" stroke="{CORAL_DARK}" stroke-width="1.6" stroke-linecap="round"/>
    </svg>
    """


def svg_decay_bars() -> str:
    """4 multi-tone shaded vertical bars + curved coral decay arrow for Callout 3."""
    return f"""
    <svg viewBox="0 0 84 74" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="M13,9 V61 H74" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="13,4 8.5,12 17.5,12" fill="{INK}"/>
      <polygon points="79,61 71,56.5 71,65.5" fill="{INK}"/>

      <rect x="20" y="21" width="10" height="40" fill="{TEAL_MID}" stroke="{INK}" stroke-width="2.1"/>
      <line x1="22" y1="23" x2="22" y2="59" stroke="{TEAL_LIGHT}" stroke-width="1.6"/>

      <rect x="34" y="32" width="10" height="29" fill="{AMBER_MID}" stroke="{INK}" stroke-width="2.1"/>
      <line x1="36" y1="34" x2="36" y2="59" stroke="{AMBER_LIGHT}" stroke-width="1.6"/>

      <rect x="48" y="40" width="10" height="21" fill="#E6AD7B" stroke="{INK}" stroke-width="2.1"/>
      <line x1="50" y1="42" x2="50" y2="59" stroke="#F6D5B6" stroke-width="1.6"/>

      <rect x="62" y="47" width="10" height="14" fill="{CORAL_MID}" stroke="{INK}" stroke-width="2.1"/>
      <line x1="64" y1="49" x2="64" y2="59" stroke="{CORAL_LIGHT}" stroke-width="1.6"/>

      <path d="M28,9 Q47,28 67,34.5" fill="none" stroke="{CORAL_DARK}" stroke-width="2.8" stroke-linecap="round"/>
      <path d="M61.5,28.8 L68.5,35 L60.5,38.5" fill="none" stroke="{CORAL_DARK}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
    """


def svg_clock_deadline(stopwatch: bool = False) -> str:
    """Crisp deadline clock (17a) or stopwatch (17b) with coral urgency sector."""
    crown = (
        f'<rect x="19" y="2.5" width="6" height="4" rx="1.2" fill="{SLATE_LIGHT}" stroke="{INK}" stroke-width="1.8"/>'
        f'<line x1="33.5" y1="8.5" x2="36.5" y2="5.5" stroke="{INK}" stroke-width="2.0" stroke-linecap="round"/>'
        if stopwatch
        else ""
    )
    cy = 24.5 if stopwatch else 22.0
    r = 16.5 if stopwatch else 18.0
    return f"""
    <svg viewBox="0 0 44 44" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      {crown}
      <circle cx="22" cy="{cy}" r="{r}" fill="#E6EEF5" stroke="{INK}" stroke-width="2.3"/>
      <circle cx="22" cy="{cy}" r="{r - 2.6}" fill="#F8FAFC"/>
      <path d="M22,{cy} V{cy - r + 3.2} A{r - 3.2},{r - 3.2} 0 0 1 {22 + (r - 3.2) * 0.866:.2f},{cy + (r - 3.2) * 0.5:.2f} Z"
            fill="{CORAL_MID}" opacity="0.65"/>
      <path d="M22,{cy - r + 5.5} V{cy} L{22 + 7.5:.1f},{cy + 4.8:.1f}" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="22" cy="{cy}" r="1.8" fill="{INK}"/>
    </svg>
    """


def svg_escc_filter_funnel(with_prohibit: bool = True) -> str:
    """Coral secret-stripping filter funnel with tumbling blocks (+ prohibition badge in 17a)."""
    badge = (
        f"""
        <circle cx="56" cy="50" r="9.2" fill="#FFFFFF" stroke="{CORAL_DARK}" stroke-width="2.5"/>
        <line x1="49.8" y1="56.2" x2="62.2" y2="43.8" stroke="{CORAL_DARK}" stroke-width="2.5"/>
        """
        if with_prohibit
        else ""
    )
    return f"""
    <svg viewBox="0 0 72 68" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <rect x="15" y="7" width="8.5" height="8.5" rx="1.4" transform="rotate(-16 19 11)" fill="{SAND_LIGHT}" stroke="{INK}" stroke-width="1.9"/>
      <rect x="31" y="12" width="8.0" height="8.0" rx="1.4" transform="rotate(28 35 16)" fill="{CORAL_LIGHT}" stroke="{INK}" stroke-width="1.9"/>
      <rect x="46" y="6" width="8.5" height="8.5" rx="1.4" transform="rotate(18 50 10)" fill="{SLATE_LIGHT}" stroke="{INK}" stroke-width="1.9"/>

      <path d="M12,26 L30,47 V62 L39,57 V47 L57,26 Z" fill="{CORAL_MID}" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
      <path d="M16,27 L31.5,46 V59 L34,57.5 V46 L24,27 Z" fill="{CORAL_LIGHT}" opacity="0.65"/>
      <path d="M12,26 L30,47 V62 L39,57 V47 L57,26 Z" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
      <rect x="10" y="21.5" width="49" height="5.5" rx="2.7" fill="#EBF1F6" stroke="{INK}" stroke-width="2.2"/>
      {badge}
    </svg>
    """


def svg_frozen_llm_pen(with_plus: bool = False) -> str:
    """6-fold dendritic crystal snowflake + two-tone steel fountain-pen nib for Clotho POV Weaver."""
    arms: list[str] = []
    cx, cy = 20.0, 28.0
    for k in range(6):
        ang = math.radians(k * 60.0 - 90.0)
        dx, dy = math.cos(ang), math.sin(ang)
        x_end, y_end = cx + 16.5 * dx, cy + 16.5 * dy
        arms.append(f'<line x1="{cx}" y1="{cy}" x2="{x_end:.2f}" y2="{y_end:.2f}" stroke="{ICE_BLUE}" stroke-width="2.3" stroke-linecap="round"/>')
        for dist, twig_len in ((9.5, 4.8), (13.5, 3.6)):
            bx, by = cx + dist * dx, cy + dist * dy
            for side in (-1.0, 1.0):
                tang = ang + side * math.radians(48.0)
                tx, ty = bx + twig_len * math.cos(tang), by + twig_len * math.sin(tang)
                arms.append(f'<line x1="{bx:.2f}" y1="{by:.2f}" x2="{tx:.2f}" y2="{ty:.2f}" stroke="{ICE_BLUE}" stroke-width="1.9" stroke-linecap="round"/>')
    arms_svg = "\n".join(arms)
    plus_svg = f'<text x="43" y="33" text-anchor="middle" font-family="Roboto, sans-serif" font-size="16" font-weight="700" fill="{INK}">+</text>' if with_plus else ""
    pen_x = 66 if with_plus else 62
    return f"""
    <svg viewBox="0 0 90 54" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      {arms_svg}
      <circle cx="{cx}" cy="{cy}" r="2.6" fill="#FFFFFF" stroke="{ICE_BLUE}" stroke-width="1.9"/>
      {plus_svg}
      <g transform="translate({pen_x}, 27) rotate(40)">
        <rect x="-6.5" y="-21" width="13" height="11" rx="2" fill="{SLATE_DARK}" stroke="{INK}" stroke-width="2.2"/>
        <rect x="-7.5" y="-11" width="15" height="3.8" rx="1.2" fill="{SLATE_LIGHT}" stroke="{INK}" stroke-width="2.0"/>
        <path d="M-6.5,-7.2 L-8.5,4 L0,21 L8.5,4 L6.5,-7.2 Z" fill="#E4ECF4" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
        <path d="M0,-7.2 L8.5,4 L0,21 Z" fill="{SLATE_MID}" opacity="0.55"/>
        <path d="M-6.5,-7.2 L-8.5,4 L0,21 L8.5,4 L6.5,-7.2 Z" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
        <line x1="0" y1="5" x2="0" y2="20.2" stroke="{INK}" stroke-width="1.9"/>
        <circle cx="0" cy="3.5" r="2.3" fill="{INK}"/>
      </g>
    </svg>
    """


def svg_dfa_dual_gears() -> str:
    """Precision 8-tooth teal gear + 7-tooth slate gear with DFA transition arrows (17a C4)."""
    g1 = gear_path(29.0, 29.0, 21.0, 15.5, 8, phase_deg=0.0)
    g2 = gear_path(59.0, 50.0, 13.5, 9.8, 7, phase_deg=15.0)
    return f"""
    <svg viewBox="0 0 84 70" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="{g1}" fill="{TEAL_MID}" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
      <circle cx="29" cy="29" r="9.0" fill="#FFFFFF" stroke="{INK}" stroke-width="2.2"/>
      <path d="{g2}" fill="{SLATE_MID}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
      <circle cx="59" cy="50" r="5.2" fill="#FFFFFF" stroke="{INK}" stroke-width="2.0"/>
      <path d="M49,15 H60 A3.5,3.5 0 0 1 63.5,18.5 V31" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linecap="round"/>
      <path d="M59,26.5 L63.5,32.5 L68,26.5" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M29,54 V58.5 A3,3 0 0 0 32,61.5 H41" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linecap="round"/>
      <path d="M37,57.5 L42.5,61.5 L37,65.5" fill="none" stroke="{INK}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
    """


def svg_dfa_gear_magnifier() -> str:
    """Precision 8-tooth teal gear + clean coaxial glass-highlight magnifier (17b C4)."""
    g1 = gear_path(36.0, 33.0, 24.5, 18.5, 8, phase_deg=22.5)
    return f"""
    <svg viewBox="0 0 80 72" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="{g1}" fill="{TEAL_MID}" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
      <circle cx="36" cy="33" r="14.2" fill="#F4FAFB" stroke="{INK}" stroke-width="2.2"/>
      <line x1="28.5" y1="29.5" x2="41.5" y2="29.5" stroke="{TEAL_DARK}" stroke-width="2.0" stroke-linecap="round"/>
      <line x1="28.5" y1="34.0" x2="43.5" y2="34.0" stroke="{CORAL_MID}" stroke-width="2.0" stroke-linecap="round"/>
      <line x1="28.5" y1="38.5" x2="37.5" y2="38.5" stroke="{SLATE_DARK}" stroke-width="2.0" stroke-linecap="round"/>
      <circle cx="36" cy="33" r="11.2" fill="#E1F0F7" fill-opacity="0.38" stroke="{INK}" stroke-width="2.3"/>
      <path d="M30,27 A8,8 0 0 1 39,25.5" fill="none" stroke="#FFFFFF" stroke-width="2.0" stroke-linecap="round"/>
      <g transform="translate(36, 33) rotate(42)">
        <line x1="11.2" y1="0" x2="17.0" y2="0" stroke="{INK}" stroke-width="3.0" stroke-linecap="round"/>
        <rect x="16.5" y="-3.6" width="18.5" height="7.2" rx="3.2" fill="{SLATE_DARK}" stroke="{INK}" stroke-width="2.2"/>
      </g>
    </svg>
    """


def svg_prosecutor_scale(with_magnifier: bool = True) -> str:
    """Symmetrical twin-pan balance scale (+ coaxial translucent-glass audit magnifier in 17a C4)."""
    mag = (
        f"""
        <g transform="translate(61.5, 43.5) rotate(40)">
          <line x1="11.2" y1="0" x2="16.2" y2="0" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>
          <rect x="15.6" y="-3.2" width="14.8" height="6.4" rx="3.0" fill="{SLATE_DARK}" stroke="{INK}" stroke-width="2.1"/>
        </g>
        <circle cx="61.5" cy="43.5" r="8.6" fill="#E1F0F8" fill-opacity="0.38"/>
        <path d="M61.5,31.7 A11.8,11.8 0 1 0 61.5,55.3 A11.8,11.8 0 1 0 61.5,31.7 Z
                 M61.5,35.1 A8.4,8.4 0 1 1 61.5,51.9 A8.4,8.4 0 1 1 61.5,35.1 Z"
              fill="#DCEAF4" fill-rule="evenodd" stroke="{INK}" stroke-width="2.1"/>
        <path d="M57.5,38.8 A6,6 0 0 1 64.5,37.8" fill="none" stroke="#FFFFFF" stroke-width="1.9" stroke-linecap="round"/>
        """
        if with_magnifier
        else ""
    )
    cx = 37.0 if with_magnifier else 44.0
    arm = 21.0
    lx, rx = cx - arm, cx + arm
    return f"""
    <svg viewBox="0 0 88 70" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="M{cx - 17},62 H{cx + 17} L{cx + 13.5},56.5 H{cx - 13.5} Z" fill="{SLATE_MID}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
      <rect x="{cx - 2.6}" y="14" width="5.2" height="42.5" fill="{SLATE_LIGHT}" stroke="{INK}" stroke-width="2.2"/>
      <rect x="{lx - 2}" y="16" width="{2 * arm + 4}" height="4.2" rx="2" fill="{SLATE_MID}" stroke="{INK}" stroke-width="2.2"/>
      <path d="M{cx},7 L{cx + 4.5},15 H{cx - 4.5} Z" fill="{AMBER_MID}" stroke="{INK}" stroke-width="2.1" stroke-linejoin="round"/>
      <circle cx="{cx}" cy="18.1" r="3.8" fill="#FFFFFF" stroke="{INK}" stroke-width="2.1"/>

      <line x1="{lx}" y1="20.2" x2="{lx - 8}" y2="41" stroke="{INK}" stroke-width="1.9"/>
      <line x1="{lx}" y1="20.2" x2="{lx + 8}" y2="41" stroke="{INK}" stroke-width="1.9"/>
      <path d="M{lx - 9.5},41 H{lx + 9.5} A9.5,8.5 0 0 1 {lx - 9.5},41 Z" fill="{AMBER_MID}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>

      <line x1="{rx}" y1="20.2" x2="{rx - 8}" y2="41" stroke="{INK}" stroke-width="1.9"/>
      <line x1="{rx}" y1="20.2" x2="{rx + 8}" y2="41" stroke="{INK}" stroke-width="1.9"/>
      <path d="M{rx - 9.5},41 H{rx + 9.5} A9.5,8.5 0 0 1 {rx - 9.5},41 Z" fill="{AMBER_MID}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>

      {mag}
    </svg>
    """


def svg_sealed_ledger_chain() -> str:
    """Hardcover ledger book with wax seal & coral ribbon + solid 3-part Merkle chain (17a C4)."""
    return f"""
    <svg viewBox="0 0 96 74" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <path d="M8,13 A5.5,5.5 0 0 1 13.5,7.5 H48 A2.5,2.5 0 0 1 50.5,10 V56 H13.5 A5.5,5.5 0 0 0 8,61.5 Z"
            fill="{SLATE_LIGHT}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>
      <path d="M8,13 A5.5,5.5 0 0 1 13.5,7.5 H16.5 V56 H13.5 A5.5,5.5 0 0 0 8,61.5 Z"
            fill="{SLATE_DARK}" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
      <rect x="22" y="16" width="21" height="11" rx="1.8" fill="#F8FAFC" stroke="{INK}" stroke-width="2.0"/>
      <path d="M8,59.5 A4.5,4.5 0 0 1 12.5,55 H50.5 V64 H12.5 A4.5,4.5 0 0 1 8,59.5 Z"
            fill="#FFFFFF" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>
      <line x1="14" y1="59.5" x2="47.5" y2="59.5" stroke="{SLATE_MID}" stroke-width="1.8" stroke-linecap="round"/>

      <path d="M33,53 V70 L37.5,65.5 L42,70 V53 Z" fill="{CORAL_MID}" stroke="{INK}" stroke-width="2.1" stroke-linejoin="round"/>
      <circle cx="37.5" cy="50.5" r="7.8" fill="{AMBER_MID}" stroke="{INK}" stroke-width="2.3"/>
      <circle cx="37.5" cy="50.5" r="4.8" fill="{AMBER_LIGHT}"/>

      <!-- Clean 2-link SHA-256 Merkle chain with rounded capsule bridge -->
      <rect x="45" y="32.5" width="19" height="10.6" rx="5.3" fill="#E6EEF5" stroke="{INK}" stroke-width="2.3"/>
      <rect x="48.5" y="35.3" width="12" height="5.0" rx="2.5" fill="#FFFFFF" stroke="{INK}" stroke-width="1.4"/>
      <rect x="68" y="32.5" width="19" height="10.6" rx="5.3" fill="#E6EEF5" stroke="{INK}" stroke-width="2.3"/>
      <rect x="71.5" y="35.3" width="12" height="5.0" rx="2.5" fill="#FFFFFF" stroke="{INK}" stroke-width="1.4"/>
      <rect x="57.5" y="35.8" width="17" height="4.0" rx="2.0" fill="{SLATE_MID}" stroke="{INK}" stroke-width="1.8"/>
    </svg>
    """


def svg_web_studio() -> str:
    """Editorial Web Studio browser icon for 17b C4."""
    return f"""
    <svg viewBox="0 0 58 46" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <rect x="3" y="4" width="52" height="38" rx="4.5" fill="#F8FAFC" stroke="{INK}" stroke-width="2.3"/>
      <path d="M3,8.5 A4.5,4.5 0 0 1 7.5,4 H50.5 A4.5,4.5 0 0 1 55,8.5 V13.5 H3 Z" fill="{SLATE_DARK}" stroke="{INK}" stroke-width="2.2"/>
      <circle cx="9.5" cy="8.8" r="1.5" fill="#FFFFFF"/>
      <circle cx="14.5" cy="8.8" r="1.5" fill="#FFFFFF"/>
      <circle cx="19.5" cy="8.8" r="1.5" fill="#FFFFFF"/>
      <rect x="8.5" y="18.5" width="14" height="18" rx="2" fill="{SLATE_MID}" stroke="{INK}" stroke-width="1.9"/>
      <line x1="27.5" y1="20" x2="48.5" y2="20" stroke="{INK}" stroke-width="2.1" stroke-linecap="round"/>
      <line x1="27.5" y1="25.5" x2="48.5" y2="25.5" stroke="{INK}" stroke-width="2.1" stroke-linecap="round"/>
      <line x1="27.5" y1="31" x2="48.5" y2="31" stroke="{INK}" stroke-width="2.1" stroke-linecap="round"/>
      <line x1="27.5" y1="36.5" x2="40" y2="36.5" stroke="{CORAL_MID}" stroke-width="2.1" stroke-linecap="round"/>
    </svg>
    """


def svg_unified_cli() -> str:
    """Unified CLI terminal window icon for 17b C4."""
    return f"""
    <svg viewBox="0 0 58 46" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <rect x="3" y="4" width="52" height="38" rx="4.5" fill="{SLATE_DARK}" stroke="{INK}" stroke-width="2.3"/>
      <path d="M3,8.5 A4.5,4.5 0 0 1 7.5,4 H50.5 A4.5,4.5 0 0 1 55,8.5 V13 H3 Z" fill="{TEAL_LIGHT}" stroke="{INK}" stroke-width="2.2"/>
      <circle cx="9.5" cy="8.6" r="1.5" fill="{INK}"/>
      <circle cx="14.5" cy="8.6" r="1.5" fill="{INK}"/>
      <circle cx="19.5" cy="8.6" r="1.5" fill="{INK}"/>
      <path d="M12,21 L20,27 L12,33" fill="none" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="24" y1="33.5" x2="36" y2="33.5" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round"/>
    </svg>
    """


def svg_stdio_mcp() -> str:
    """Zero-Dep Stdio MCP plug-and-socket connector icon with flush cord endpoints (zero internal bump)."""
    return f"""
    <svg viewBox="0 0 54 46" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <g transform="translate(27,23) rotate(-45)">
        <!-- Cords drawn BEFORE bodies so endpoints meet body caps 100% cleanly -->
        <line x1="-26" y1="0" x2="-15" y2="0" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>
        <line x1="14" y1="0" x2="26" y2="0" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>
        <!-- Twin prongs -->
        <line x1="-5" y1="-3.5" x2="3" y2="-3.5" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>
        <line x1="-5" y1="3.5" x2="3" y2="3.5" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>
        <!-- Left plug body -->
        <path d="M-13.5,-8.5 H-7 A2,2 0 0 1 -5,-6.5 V6.5 A2,2 0 0 1 -7,8.5 H-13.5 A8.5,8.5 0 0 1 -13.5,-8.5 Z"
              fill="{SLATE_MID}" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
        <!-- Right socket body -->
        <path d="M6,-8.5 H12.5 A8.5,8.5 0 0 1 12.5,8.5 H6 A2,2 0 0 1 4,6.5 V-6.5 A2,2 0 0 1 6,-8.5 Z"
              fill="{TEAL_MID}" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>
      </g>
    </svg>
    """


ALL_ICONS = [
    ("01_dossier_keyhole", svg_dossier_keyhole()),
    ("02_dossier_chat", svg_dossier_chat()),
    ("03_topology_graph", svg_topology_graph()),
    ("04_dossier_doc", svg_dossier_doc()),
    ("05_padlock_slate", svg_padlock("slate")),
    ("06_padlock_amber", svg_padlock("amber")),
    ("07_rag_cyl_17a", svg_rag_cylinder_17a()),
    ("08_rag_cyl_17b", svg_rag_cylinder_17b()),
    ("09_quill_gear_17a", svg_quill_gear_llm(True)),
    ("10_quill_gear_17b", svg_quill_gear_llm(False)),
    ("11_sliders_funnel", svg_sliders_funnel()),
    ("12_trend_down", svg_trend_badge_down()),
    ("13_scissors_17a", svg_scissors_branches()),
    ("14_scissors_17b", svg_scissors_overwrite()),
    ("15_keyhole_eye_17a", svg_keyhole_eye_leak(True)),
    ("16_keyhole_leak_17b", svg_keyhole_eye_leak(False)),
    ("17_decay_bars", svg_decay_bars()),
    ("18_clock_17a", svg_clock_deadline(False)),
    ("19_stopwatch_17b", svg_clock_deadline(True)),
    ("20_funnel_escc", svg_escc_filter_funnel(True)),
    ("21_frozen_pen", svg_frozen_llm_pen(False)),
    ("22_dfa_gears_17a", svg_dfa_dual_gears()),
    ("23_dfa_mag_17b", svg_dfa_gear_magnifier()),
    ("24_scale_mag_17a", svg_prosecutor_scale(True)),
    ("25_scale_17b", svg_prosecutor_scale(False)),
    ("26_sealed_ledger", svg_sealed_ledger_chain()),
    ("27_web_studio", svg_web_studio()),
    ("28_unified_cli", svg_unified_cli()),
    ("29_stdio_mcp", svg_stdio_mcp()),
]


def render_proof_sheet(out_png: Path) -> None:
    from playwright.sync_api import sync_playwright

    cards = "\n".join(
        f"""
        <div class="cell">
          <div class="box">{svg}</div>
          <div class="lbl">{name}</div>
        </div>
        """
        for name, svg in ALL_ICONS
    )
    html = f"""<!doctype html>
    <html><head><meta charset="utf-8"><style>
      body {{ margin: 0; padding: 24px; background: #FFFFFF; font-family: Roboto, sans-serif; }}
      .grid {{ display: grid; grid-template-columns: repeat(6, 1fr); gap: 18px; width: 1180px; }}
      .cell {{ border: 1.5px solid #CBD5E1; border-radius: 10px; padding: 12px; display: flex; flex-direction: column; align-items: center; background: #FFFFFF; }}
      .box {{ width: 110px; height: 96px; display: flex; align-items: center; justify-content: center; }}
      .lbl {{ margin-top: 8px; font-size: 12px; font-weight: 600; color: #1E293B; }}
    </style></head>
    <body><div class="grid">{cards}</div></body></html>
    """
    html_path = out_png.with_suffix(".html")
    html_path.write_text(html, encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1240, "height": 760}, device_scale_factor=2.5)
        page.goto(f"file://{html_path}")
        page.screenshot(path=str(out_png), full_page=True)
        browser.close()
    html_path.unlink(missing_ok=True)


if __name__ == "__main__":
    import sys

    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/icon_proof.png")
    render_proof_sheet(out)
    print(f"Rendered 29-icon proof sheet -> {out}")
