#!/usr/bin/env python3
"""Surgical 300-DPI super-resolution polisher for MOIRAI framework figures (2752 x 1536 px, exact 2x of 1376 x 768):
- 17a: papers/{shared,acl2027,icml2027,neurips2027}/figures/moirai_method.{png,pdf}
- 17b: docs/moirai-framework.png
"""

from __future__ import annotations

import io
import math
from pathlib import Path
import shutil

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import numpy as np
from PIL import Image, ImageFilter
import pikepdf
import pymupdf


REPO = Path(__file__).resolve().parents[1]
BASE_DIR = REPO / "docs" / "base_plates"
PAPER_FIG_DIRS = [
    REPO / "papers" / "shared" / "figures",
    REPO / "papers" / "acl2027" / "figures",
    REPO / "papers" / "icml2027" / "figures",
    REPO / "papers" / "neurips2027" / "figures",
]


def scrub_pdf(pdf_path: Path) -> None:
    doc = pymupdf.open(pdf_path)
    doc.set_metadata({k: "" for k in ("format", "title", "author", "subject", "keywords", "creator", "producer", "creationDate", "modDate", "trapped")})
    doc.del_xml_metadata()
    tmp1 = pdf_path.with_suffix(".tmp1.pdf")
    doc.save(str(tmp1), garbage=4, deflate=True, clean=False)
    doc.close()
    tmp2 = pdf_path.with_suffix(".tmp2.pdf")
    with pikepdf.open(tmp1) as pdf:
        for obj in pdf.objects:
            try:
                if isinstance(obj, pikepdf.Dictionary) and "/PTEX.Fullbanner" in obj:
                    del obj["/PTEX.Fullbanner"]
            except Exception:
                pass
        with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
            meta.clear()
        if "/Metadata" in pdf.Root:
            del pdf.Root["/Metadata"]
        for k in list(pdf.docinfo.keys()):
            del pdf.docinfo[k]
        pdf.save(str(tmp2), deterministic_id=True)
    tmp1.unlink(missing_ok=True)
    tmp2.replace(pdf_path)


def build_17a() -> None:
    W, H = 2752, 1536
    dpi = 300.0

    raw_im = Image.open(BASE_DIR / "moirai_17a_base.png").convert("RGB")
    rw, rh = raw_im.size
    arr = np.array(raw_im)
    mx = arr.max(axis=2).astype(np.int32)
    mn = arr.min(axis=2).astype(np.int32)
    arr[(mn >= 249) & ((mx - mn) <= 4)] = 255

    S = min(W / float(rw), H / float(rh))
    sw, sh = int(round(rw * S)), int(round(rh * S))
    up_im = Image.fromarray(arr).resize((sw, sh), Image.Resampling.LANCZOS)
    up_im = up_im.filter(ImageFilter.UnsharpMask(radius=1.05, percent=88, threshold=3))
    up = np.array(up_im, dtype=np.uint8)
    mx_u = up.max(axis=2).astype(np.int32)
    mn_u = up.min(axis=2).astype(np.int32)
    up[(mn_u >= 250) & ((mx_u - mn_u) <= 4)] = 255

    canvas = np.full((H, W, 3), 255, dtype=np.uint8)
    dx, dy = (W - sw) // 2, (H - sh) // 2
    canvas[dy : dy + sh, dx : dx + sw] = up

    out_png = PAPER_FIG_DIRS[0] / "moirai_method.png"
    out_pdf = PAPER_FIG_DIRS[0] / "moirai_method.pdf"
    out_png.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(canvas).save(out_png, format="PNG", optimize=True)

    fig = plt.figure(figsize=(W / dpi, H / dpi), dpi=dpi, facecolor="#FFFFFF")
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0], frameon=False, facecolor="#FFFFFF")
    ax.set_xlim(0.0, float(W))
    ax.set_ylim(float(H), 0.0)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.imshow(canvas, extent=(0.0, float(W), float(H), 0.0), interpolation="antialiased")
    fig.savefig(
        out_pdf,
        format="pdf",
        dpi=dpi,
        facecolor="#FFFFFF",
        edgecolor="none",
        metadata={"Creator": None, "Producer": None, "Title": None, "Author": None, "CreationDate": None},
    )
    plt.close(fig)
    scrub_pdf(out_pdf)

    for pdir in PAPER_FIG_DIRS[1:]:
        pdir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out_png, pdir / "moirai_method.png")
        shutil.copy2(out_pdf, pdir / "moirai_method.pdf")
    print(f"[SAVED MOIRAI 17a] {out_png} ({W}x{H}) + 3 venue copies")


def build_17b() -> None:
    W, H = 2752, 1536
    dpi = 300.0

    plt.rcParams["mathtext.fontset"] = "stixsans"
    plt.rcParams["pdf.fonttype"] = 42
    plt.rcParams["ps.fonttype"] = 42

    raw_im = Image.open(BASE_DIR / "moirai_17b_base.png").convert("RGB")
    rw, rh = raw_im.size
    arr = np.array(raw_im)
    mx = arr.max(axis=2).astype(np.int32)
    mn = arr.min(axis=2).astype(np.int32)
    arr[(mn >= 249) & ((mx - mn) <= 4)] = 255

    # 1) Erase misplaced vertical dashed arrow above Callout 2 using immediate local neighbor background (raw x=663..681, y=226..262)
    for row_y in range(226, 262):
        arr[row_y, 663:681] = arr[row_y, 684]

    # 2) Erase bottom feedback label with typo 'S_,t ... H_tt)' (raw x=396..948, y=713..733)
    bot_bg = np.median(arr[705:712, 620:700].reshape(-1, 3), axis=0).round().astype(np.uint8)
    arr[713:733, 396:948] = bot_bg

    S = min(W / float(rw), H / float(rh))
    sw, sh = int(round(rw * S)), int(round(rh * S))
    up_im = Image.fromarray(arr).resize((sw, sh), Image.Resampling.LANCZOS)
    up_im = up_im.filter(ImageFilter.UnsharpMask(radius=1.05, percent=88, threshold=3))
    up = np.array(up_im, dtype=np.uint8)
    mx_u = up.max(axis=2).astype(np.int32)
    mn_u = up.min(axis=2).astype(np.int32)
    up[(mn_u >= 250) & ((mx_u - mn_u) <= 4)] = 255

    canvas = np.full((H, W, 3), 255, dtype=np.uint8)
    dx, dy = (W - sw) // 2, (H - sh) // 2
    canvas[dy : dy + sh, dx : dx + sw] = up

    def m_pt(xr: float, yr: float) -> tuple[float, float]:
        return (dx + xr * S, dy + yr * S)

    def pt(px: float) -> float:
        return px * 72.0 / dpi

    fig = plt.figure(figsize=(W / dpi, H / dpi), dpi=dpi, facecolor="#FFFFFF")
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0], frameon=False, facecolor="#FFFFFF")
    ax.set_xlim(0.0, float(W))
    ax.set_ylim(float(H), 0.0)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.imshow(canvas, extent=(0.0, float(W), float(H), 0.0), interpolation="antialiased", zorder=1)

    # 1) Draw clean diagonal dashed arrow from Callout 2 ('Frozen-Outline Rigidity') to 'Frozen Linear Outline'
    #    matching Callout 1's exact dash length/cadence, with clean bridge-jump gap and 3px clearance at tip
    p0 = m_pt(530.0, 260.0)
    p1 = m_pt(470.0, 229.5)
    ux, uy = p1[0] - p0[0], p1[1] - p0[1]
    dist = math.hypot(ux, uy)
    ux, uy = ux / dist, uy / dist
    px, py = -uy, ux
    hl, hw = 18.0, 17.5
    for s_f, e_f in [(0.04, 0.17), (0.24, 0.37), (0.58, 0.71), (0.77, 0.85)]:
        ax.plot(
            [p0[0] + ux * dist * s_f, p0[0] + ux * dist * e_f],
            [p0[1] + uy * dist * s_f, p0[1] + uy * dist * e_f],
            color="#1E293B",
            linewidth=pt(4.2),
            solid_capstyle="round",
            zorder=7,
        )
    hb = (p1[0] - ux * hl, p1[1] - uy * hl)
    ax.add_patch(
        Polygon(
            [p1, (hb[0] + px * 0.5 * hw, hb[1] + py * 0.5 * hw), (hb[0] - px * 0.5 * hw, hb[1] - py * 0.5 * hw)],
            closed=True,
            facecolor="#1E293B",
            edgecolor="none",
            zorder=8,
        )
    )

    # 2) Crisp typo-free bottom feedback label
    bx, by = m_pt(672.0, 722.0)
    ax.text(
        bx,
        by,
        r"Atomic State Transition $S_{t-1} \rightarrow S_t$ (WorldEvents, Epistemic Tensor & Merkle Digest $H_t$)",
        fontsize=pt(24.5),
        fontfamily="Arial",
        color="#1E293B",
        ha="center",
        va="center",
        zorder=9,
    )

    out_png = REPO / "docs" / "moirai-framework.png"
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, facecolor="#FFFFFF", edgecolor="none", pil_kwargs={"pnginfo": None})
    buf.seek(0)
    final_im = Image.open(buf).convert("RGB")
    if final_im.size != (W, H):
        final_im = final_im.resize((W, H), Image.Resampling.LANCZOS)
    Image.fromarray(np.asarray(final_im)).save(out_png, format="PNG", optimize=True)
    plt.close(fig)
    print(f"[SAVED MOIRAI 17b] {out_png} ({W}x{H})")


def main() -> int:
    build_17a()
    build_17b()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
