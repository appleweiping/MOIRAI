#!/usr/bin/env python3
r"""Build publication-ready 300-DPI `docs/moirai-framework.png` (`17b_MOIRAI` GitHub README)
from the native AI-generated diagram (`docs/moirai_github_native_image_base.jpg`),
applying only the 3 zoomed-audit surgical micro-repairs while keeping Stages 2, 3, and all clean regions untouched:
1. Redraw Stage 4 `Dual-Channel Gate (DIVG)` and Stage 1 `WorldEvent Chain & Tensor` inner dashed borders
   with closed-loop uniform arc-length dashes (removing the isolated 1px top-right corner dot at `(1291, 457)`
   and widening the 1px corner gaps in Stage 1).
2. Sharpen the horizontal crossbar on subscript `t` in Stage 1 `Epistemic Tensor K_t(a, f)`.
3. Replace the two cramped cross-tick micro-arrows between `Act 1 -> Act 2 -> Act 3` in `Frozen Linear Outline`
   with crisp 4x anti-aliased mini downward arrows.
"""

from __future__ import annotations

import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont


REPO = Path(__file__).resolve().parents[1]
DOCS_DIR = REPO / "docs"
BASE_IMG = DOCS_DIR / "moirai_github_native_image_base.jpg"


def _replace_dashed_border_ring(
    canvas: Image.Image,
    box: tuple[int, int, int, int],
    ring_half_w: int = 4,
    radius: float = 10.5,
    color: tuple[int, int, int] = (46, 56, 70),
    stroke_w: float = 1.75,
    dash_len: float = 7.2,
    gap_len: float = 4.8,
) -> None:
    """Erase ONLY a narrow `±ring_half_w` px band along the rounded-rect perimeter (preserving 100%
    of interior & exterior artwork) and draw a closed-loop uniform-cadence dashed border.
    """
    x0, y0, x1, y1 = box
    aa = 4
    pad = ring_half_w + 3
    pw, ph = (x1 - x0) + 2 * pad, (y1 - y0) + 2 * pad
    rx0, ry0 = pad * aa, pad * aa
    rx1, ry1 = (pw - pad) * aa, (ph - pad) * aa
    rr = radius * aa

    # 1. Erase narrow ring mask around the old dashed border
    erase_hi = Image.new("L", (pw * aa, ph * aa), 0)
    edraw = ImageDraw.Draw(erase_hi)
    edraw.rounded_rectangle([rx0, ry0, rx1, ry1], radius=rr, outline=255, width=int(2 * ring_half_w * aa))
    erase_mask = erase_hi.resize((pw, ph), Image.Resampling.LANCZOS)
    sub = canvas.crop((x0 - pad, y0 - pad, x1 + pad, y1 + pad))
    sub = Image.composite(Image.new("RGB", (pw, ph), (255, 255, 255)), sub, erase_mask)

    # 2. Sample closed perimeter densely for uniform dash cadence
    pts: list[tuple[float, float]] = []
    for t in np.linspace(rx0 + rr, rx1 - rr, 200, endpoint=False):
        pts.append((float(t), float(ry0)))
    for a in np.linspace(-math.pi / 2, 0.0, 60, endpoint=False):
        pts.append((rx1 - rr + rr * math.cos(a), ry0 + rr + rr * math.sin(a)))
    for t in np.linspace(ry0 + rr, ry1 - rr, 200, endpoint=False):
        pts.append((float(rx1), float(t)))
    for a in np.linspace(0.0, math.pi / 2, 60, endpoint=False):
        pts.append((rx1 - rr + rr * math.cos(a), ry1 - rr + rr * math.sin(a)))
    for t in np.linspace(rx1 - rr, rx0 + rr, 200, endpoint=False):
        pts.append((float(t), float(ry1)))
    for a in np.linspace(math.pi / 2, math.pi, 60, endpoint=False):
        pts.append((rx0 + rr + rr * math.cos(a), ry1 - rr + rr * math.sin(a)))
    for t in np.linspace(ry1 - rr, ry0 + rr, 200, endpoint=False):
        pts.append((float(rx0), float(t)))
    for a in np.linspace(math.pi, 1.5 * math.pi, 60, endpoint=False):
        pts.append((rx0 + rr + rr * math.cos(a), ry0 + rr + rr * math.sin(a)))

    n = len(pts)
    seglen = [math.hypot(pts[(i + 1) % n][0] - pts[i][0], pts[(i + 1) % n][1] - pts[i][1]) for i in range(n)]
    perim = sum(seglen)
    n_dashes = max(8, round(perim / ((dash_len + gap_len) * aa)))
    period = perim / n_dashes
    d_on = period * (dash_len / (dash_len + gap_len))

    mask_hi = Image.new("L", (pw * aa, ph * aa), 0)
    mdraw = ImageDraw.Draw(mask_hi)
    s_acc = 0.0
    sw = max(1, int(round(stroke_w * aa)))
    for i in range(n):
        if (s_acc % period) < d_on:
            mdraw.line([pts[i], pts[(i + 1) % n]], fill=255, width=sw)
        s_acc += seglen[i]

    sub = Image.composite(Image.new("RGB", (pw, ph), color), sub, mask_hi.resize((pw, ph), Image.Resampling.LANCZOS))
    canvas.paste(sub, (x0 - pad, y0 - pad))


def main() -> int:
    if not BASE_IMG.exists():
        raise FileNotFoundError(f"Missing native base image: {BASE_IMG}")

    raw_im = Image.open(BASE_IMG).convert("RGB")
    raw = np.asarray(raw_im)
    arr = raw.copy()
    mx = arr.max(axis=2).astype(np.int32)
    mn = arr.min(axis=2).astype(np.int32)
    arr[(mn >= 249) & ((mx - mn) <= 4)] = 255

    # Measure exact Stage 1 inner dashed left edge (`y=500, x=35..80`) automatically
    s1_left_cols = np.where(raw[500, 35:85].mean(axis=1) < 160)[0] + 35
    s1_x0 = int(np.median(s1_left_cols)) if len(s1_left_cols) else 50

    canvas = Image.fromarray(arr)

    # 1. Replace ONLY the dashed perimeter rings of Stage 1 `(s1_x0, 454, 318, 591)` and Stage 4 `(1025, 454, 1295, 591)`
    _replace_dashed_border_ring(canvas, (s1_x0, 454, 318, 591), ring_half_w=4, radius=10.5)
    _replace_dashed_border_ring(canvas, (1025, 454, 1295, 591), ring_half_w=4, radius=10.5)

    # 2. Sharpen `K_t(a, f)` in Stage 1 (`Epistemic Tensor K_t(a, f)` at `x=248..296, y=521..541`)
    aa = 4
    kx0, ky0, kx1, ky1 = 248, 521, 296, 541
    kpw, kph = kx1 - kx0, ky1 - ky0
    k_hi = Image.new("RGB", (kpw * aa, kph * aa), (255, 255, 255))
    kd = ImageDraw.Draw(k_hi)
    f_b = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", int(12.2 * aa))
    f_s = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", int(8.6 * aa))
    parts = [("K", f_b, 0.0), ("t", f_s, 3.0 * aa), ("(a, f)", f_b, 0.0)]
    cx = 1.0 * aa
    cy = 0.46 * kph * aa
    for txt, fn, dy in parts:
        kd.text((cx, cy + dy), txt, fill=(22, 28, 38), font=fn, anchor="lm")
        cx += kd.textlength(txt, font=fn)
    canvas.paste(k_hi.resize((kpw, kph), Image.Resampling.LANCZOS), (kx0, ky0))

    # 3. Clean micro-arrows between `Act 1 -> Act 2 -> Act 3` (`x=407..419, y=145..153` and `y=176..184`)
    for ay0, ay1 in ((145, 153), (176, 184)):
        ax0, ax1 = 407, 419
        apw, aph = ax1 - ax0, ay1 - ay0
        a_hi = Image.new("RGB", (apw * aa, aph * aa), (255, 255, 255))
        ad = ImageDraw.Draw(a_hi)
        acx = 0.5 * apw * aa
        ad.line([(acx, 1.0 * aa), (acx, (aph - 3.6) * aa)], fill=(48, 58, 72), width=int(1.6 * aa))
        ad.polygon(
            [(acx, (aph - 0.8) * aa), (acx - 2.6 * aa, (aph - 4.4) * aa), (acx + 2.6 * aa, (aph - 4.4) * aa)],
            fill=(48, 58, 72),
        )
        canvas.paste(a_hi.resize((apw, aph), Image.Resampling.LANCZOS), (ax0, ay0))

    # Clean 2x publication upscale (2688 x 1512 @ 300 DPI)
    out_w, out_h = canvas.width * 2, canvas.height * 2
    hi_im = canvas.resize((out_w, out_h), Image.Resampling.LANCZOS)
    hi_im = hi_im.filter(ImageFilter.UnsharpMask(radius=0.9, percent=75, threshold=3))

    hi_arr = np.asarray(hi_im).copy()
    mx = hi_arr.max(axis=2).astype(np.int32)
    mn = hi_arr.min(axis=2).astype(np.int32)
    hi_arr[(mn >= 250) & ((mx - mn) <= 4)] = 255
    final_im = Image.fromarray(hi_arr)

    dpi = 300
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    out_png = DOCS_DIR / "moirai-framework.png"
    final_im.save(out_png, format="PNG", optimize=True, dpi=(dpi, dpi))
    print(f"Saved & synced polished native MOIRAI 17b GitHub framework: {out_png} ({final_im.size} @ {dpi} DPI)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
