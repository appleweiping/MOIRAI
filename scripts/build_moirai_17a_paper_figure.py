#!/usr/bin/env python3
r"""Build publication-ready 300-DPI `moirai_method.{png,pdf}` (`17a_MOIRAI` ACL/ICML/NeurIPS 2027)
from the native AI-generated diagram (`papers/shared/figures/moirai_native_image_base.jpg`),
applying only the 3 zoomed-audit surgical micro-repairs while keeping all clean panels untouched:
1. Stage 2 `K-Branch Rollout`: complete uniform leaf circles (`o` on `B_1`, teal winning circle on `B_K`)
   with clean `B_1` and `B_K` labels so all 4 leaf endpoints match and the `Winning Branch B_t*` path is complete.
2. Top `Surgical Repair (r <= R_max)` dashed feedback arrow: remove the two tiny 2-3 px stray truncated dash
   dots (`x=887..893` and `x=1103..1109, y=407..415`) flanking the label.
3. Crisp italic subscript `t` on Stage 3 `Mask(K_t^-)` and Stage 4 `& State S_t`.
"""

from __future__ import annotations

import shutil
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont


REPO = Path(__file__).resolve().parents[1]
SHARED_DIR = REPO / "papers" / "shared" / "figures"
BASE_IMG = SHARED_DIR / "moirai_native_image_base.jpg"


def _draw_rich_tokens(
    canvas: Image.Image,
    box: tuple[int, int, int, int],
    tokens: list[tuple[str, str, int]],
    bg_rgb: tuple[int, int, int] = (255, 255, 255),
    fg_rgb: tuple[int, int, int] = (22, 28, 38),
    align: str = "center",
) -> None:
    x0, y0, x1, y1 = box
    pw, ph = x1 - x0, y1 - y0
    aa = 4
    hi = Image.new("RGB", (pw * aa, ph * aa), bg_rgb)
    draw = ImageDraw.Draw(hi)
    f_map = {
        "reg": r"C:\Windows\Fonts\arial.ttf",
        "ital": r"C:\Windows\Fonts\ariali.ttf",
        "sub": r"C:\Windows\Fonts\arial.ttf",
        "sub_ital": r"C:\Windows\Fonts\ariali.ttf",
        "sup": r"C:\Windows\Fonts\arial.ttf",
    }
    fonts = [ImageFont.truetype(f_map[st], sz * aa) for _, st, sz in tokens]
    widths = [draw.textlength(txt, font=fn) for (txt, _, _), fn in zip(tokens, fonts)]
    cx = 2 * aa if align == "left" else 0.5 * (pw * aa - sum(widths))
    cy = 0.48 * ph * aa
    base_px = max(sz for _, _, sz in tokens)

    for (txt, st, _), fn, w in zip(tokens, fonts, widths):
        dy = 0.0
        if st in ("sub", "sub_ital"):
            dy = 0.25 * base_px * aa
        elif st == "sup":
            dy = -0.28 * base_px * aa
        draw.text((cx, cy + dy), txt, fill=fg_rgb, font=fn, anchor="lm")
        cx += w

    canvas.paste(hi.resize((pw, ph), Image.Resampling.LANCZOS), (x0, y0))


def main() -> int:
    if not BASE_IMG.exists():
        raise FileNotFoundError(f"Missing native base image: {BASE_IMG}")

    raw_im = Image.open(BASE_IMG).convert("RGB")
    raw = np.asarray(raw_im)
    arr = raw.copy()
    mx = arr.max(axis=2).astype(np.int32)
    mn = arr.min(axis=2).astype(np.int32)
    arr[(mn >= 249) & ((mx - mn) <= 4)] = 255

    # 2. Erase the two 2-3px stray truncated dash dots flanking `Surgical Repair (r <= R_max)`:
    #    Left stray dot at `x=887..893, y=407..415` (`'S'` starts at `x=898`)
    arr[407:415, 887:894] = 255
    #    Right stray dot at `x=1103..1109, y=407..415` (`')'` ends at `x=1098`, full dash starts at `x=1112`)
    arr[407:415, 1103:1110] = 255

    # 1. Stage 2 `K-Branch Rollout` tree leaf circles & winning path highlight:
    #    In `s2_tree_grid.png`:
    #    - Existing left slate leaf circle: `x=398..414, y=568..584` (center `(406, 576)`, `r=7`)
    #    - Bare `B_1` text under 2nd leaf arrow tip `(438, 569)`: `x=435..452, y=569..588`
    #    - Existing 3rd slate leaf circle: `x=487..503, y=568..584` (center `(495, 576)`, `r=7`)
    #    - Bare `B_K` text under 4th (winning) leaf arrow tip `(526, 569)`: `x=522..541, y=569..588`
    #    Clear ONLY the bare `B_1` (`x=434..453, y=569..588`) and bare `B_K` (`x=521..542, y=569..588`), keeping arrow tips `y<=568` intact!
    arr[569:591, 434:453] = 255
    arr[569:591, 521:542] = 255

    canvas = Image.fromarray(arr)

    #    Draw crisp 4x-supersampled slate leaf circle at `(441, 576)` (`r=6.8`) + `B_1` label right of first/second leaves,
    #    and crisp teal winning leaf circle `(115, 158, 160)` at `(529, 576)` (`r=6.8`) + `B_K` label beside it!
    aa = 4
    tx0, ty0, tx1, ty1 = 380, 566, 558, 591
    tpw, tph = tx1 - tx0, ty1 - ty0
    t_sub = canvas.crop((tx0, ty0, tx1, ty1)).resize((tpw * aa, tph * aa), Image.Resampling.LANCZOS)
    tdraw = ImageDraw.Draw(t_sub)
    # Leaf 2 circle (slate fill `(226, 233, 241)`, dark outline `(36, 46, 58)`) centered at `(441, 576)`
    r_hi = 6.7 * aa
    c2x, c2y = (441.0 - tx0) * aa, (576.0 - ty0) * aa
    tdraw.ellipse([c2x - r_hi, c2y - r_hi, c2x + r_hi, c2y + r_hi], fill=(226, 233, 241), outline=(36, 46, 58), width=int(1.45 * aa))
    # Leaf 4 winning circle (teal fill `(116, 156, 158)` matching parent winning node!) centered at `(529, 576)`
    c4x, c4y = (529.0 - tx0) * aa, (576.0 - ty0) * aa
    tdraw.ellipse([c4x - r_hi, c4y - r_hi, c4x + r_hi, c4y + r_hi], fill=(116, 156, 158), outline=(36, 46, 58), width=int(1.45 * aa))
    # Place crisp `B_1` (`x=382..397` left of Leaf 1, or `x=451..466` right of Leaf 2: `x=451..466` has huge white space before Leaf 3 at `487`!)
    # and crisp `B_K` at `x=539..556` right of Leaf 4 (before `"Winning Branch"` which is above `y=568` at `x>=546`!)
    f_bi = ImageFont.truetype(r"C:\Windows\Fonts\ariali.ttf", 11 * aa)
    f_bs = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 8 * aa)
    f_bsi = ImageFont.truetype(r"C:\Windows\Fonts\ariali.ttf", 8 * aa)
    # `B_1` right of Leaf 2 (`x=450.5, y=576.5`)
    tdraw.text(((450.5 - tx0) * aa, (576.0 - ty0) * aa), "B", fill=(22, 28, 38), font=f_bi, anchor="lm")
    tdraw.text(((458.2 - tx0) * aa, (579.0 - ty0) * aa), "1", fill=(22, 28, 38), font=f_bs, anchor="lm")
    # `B_K` right of Leaf 4 (`x=538.5, y=576.5`)
    tdraw.text(((538.5 - tx0) * aa, (576.0 - ty0) * aa), "B", fill=(22, 28, 38), font=f_bi, anchor="lm")
    tdraw.text(((546.2 - tx0) * aa, (579.0 - ty0) * aa), "K", fill=(22, 28, 38), font=f_bsi, anchor="lm")
    canvas.paste(t_sub.resize((tpw, tph), Image.Resampling.LANCZOS), (tx0, ty0))

    # 3a. Stage 3 `Mask(K_t^-)` (`x=741..810, y=570..592`, strictly above bottom dashed border y>=594!)
    _draw_rich_tokens(
        canvas,
        (741, 570, 810, 592),
        [("Mask(", "reg", 13), ("K", "ital", 13), ("t", "sub_ital", 9), ("\u2212", "sup", 9), (")", "reg", 13)],
    )

    # 3b. Stage 4 `& State S_t` (`x=1209..1289, y=671..691`, strictly right of green checkmark x<=1206 and below `Verified c_t` y<=670!)
    _draw_rich_tokens(
        canvas,
        (1209, 671, 1289, 691),
        [("& State ", "reg", 13), ("S", "ital", 13), ("t", "sub_ital", 9)],
        align="left",
    )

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
    SHARED_DIR.mkdir(parents=True, exist_ok=True)
    out_png = SHARED_DIR / "moirai_method.png"
    out_pdf = SHARED_DIR / "moirai_method.pdf"
    final_im.save(out_png, format="PNG", optimize=True, dpi=(dpi, dpi))
    final_im.save(out_pdf, format="PDF", resolution=float(dpi))

    for venue in ("acl2027", "icml2027", "neurips2027"):
        vf = REPO / "papers" / venue / "figures"
        if vf.exists():
            shutil.copy2(out_png, vf / "moirai_method.png")
            shutil.copy2(out_pdf, vf / "moirai_method.pdf")

    print(f"Saved & synced polished native MOIRAI 17a framework: {out_png} ({final_im.size} @ {dpi} DPI)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
