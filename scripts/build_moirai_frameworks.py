#!/usr/bin/env python3
r"""Surgical 300-DPI super-resolution & pure-white VERIAS-style polisher for MOIRAI framework figures
(2752 x 1536 px):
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

C_INK = "#111827"
C_OUTER_DASH = "#7A828C"


def scrub_pdf(pdf_path: Path) -> None:
    doc = pymupdf.open(pdf_path)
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


def draw_phase_locked_dashed_rbox(
    ax: plt.Axes,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    r_px: float,
    ec: str,
    lw_pt: float,
    target_period_px: float,
    dash_frac: float = 0.58,
    zorder: int = 5,
) -> None:
    top_len = max(0.0, (x1 - r_px) - (x0 + r_px))
    right_len = max(0.0, (y1 - r_px) - (y0 + r_px))
    arc_len = 0.5 * math.pi * r_px
    perim = 2.0 * (top_len + right_len) + 4.0 * arc_len
    segs = [
        ("arc", (x0 + r_px, y0 + r_px), math.pi, 1.5 * math.pi, arc_len),
        ("line", (x0 + r_px, y0), (x1 - r_px, y0), 0.0, top_len),
        ("arc", (x1 - r_px, y0 + r_px), 1.5 * math.pi, 2.0 * math.pi, arc_len),
        ("line", (x1, y0 + r_px), (x1, y1 - r_px), 0.0, right_len),
        ("arc", (x1 - r_px, y1 - r_px), 0.0, 0.5 * math.pi, arc_len),
        ("line", (x1 - r_px, y1), (x0 + r_px, y1), 0.0, top_len),
        ("arc", (x0 + r_px, y1 - r_px), 0.5 * math.pi, math.pi, arc_len),
        ("line", (x0, y1 - r_px), (x0, y0 + r_px), 0.0, right_len),
    ]

    def point_at_s(s_val: float) -> tuple[float, float]:
        s_mod = s_val % perim
        acc = 0.0
        for kind, p_a, p_b, p_c, slen in segs:
            if slen <= 1e-9:
                continue
            if s_mod <= acc + slen + 1e-7:
                t = max(0.0, min(1.0, (s_mod - acc) / slen))
                if kind == "line":
                    return (p_a[0] + t * (p_b[0] - p_a[0]), p_a[1] + t * (p_b[1] - p_a[1]))
                ang = p_b + t * (p_c - p_b)
                return (p_a[0] + r_px * math.cos(ang), p_a[1] + r_px * math.sin(ang))
            acc += slen
        return (x0, y0 + r_px)

    n_dashes = max(8, int(round(perim / target_period_px)))
    period = perim / n_dashes
    dash_len = period * dash_frac
    s_offset = 0.5 * arc_len - 0.5 * dash_len

    for i in range(n_dashes):
        s0 = s_offset + i * period
        s1 = s0 + dash_len
        n_pts = max(6, int(math.ceil(dash_len / 2.0)) + 1)
        pts = [point_at_s(s0 + (s1 - s0) * (k / (n_pts - 1))) for k in range(n_pts)]
        ax.plot(
            [p[0] for p in pts],
            [p[1] for p in pts],
            color=ec,
            linewidth=lw_pt,
            solid_capstyle="round",
            solid_joinstyle="round",
            zorder=zorder,
        )


def build_17a() -> None:
    W, H = 2752, 1536
    dpi = 300.0

    raw_im = Image.open(BASE_DIR / "moirai_17a_base.png").convert("RGB")
    rw, rh = raw_im.size
    arr = np.array(raw_im)
    mx = arr.max(axis=2).astype(np.int32)
    mn = arr.min(axis=2).astype(np.int32)
    arr[(mn >= 242) & ((mx - mn) <= 6)] = 255

    # 1) Erase straddling 'Proposed Framework: MOiRAi' + old Bottom Outer Dashed Frame (Top frame ends at y=351;
    #    'Surgical Repair' text starts at y=414; Stage solid boxes span x=50..1294, y=451..694; 'State Update' ends at y=731)
    arr[360:412, :] = 255
    arr[395:rh, 0:46] = 255
    arr[395:rh, 1298:rw] = 255
    arr[736:rh, :] = 255

    # 2) Erase Stage 3 Bottom 'c_t ~ \pi_\theta(B_t^*, C_t)' where superscript '*' looked like 'o' (x=855..948, y=644..664)
    arr[644:664, 855:948] = 255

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

    # 1) Crisp uppercase 'Proposed Framework: MOIRAI' cleanly OUTSIDE & ABOVE uniform Bottom Outer Gray Dashed Frame
    ax.text(
        *m_pt(672.0, 377.5),
        "Proposed Framework: MOIRAI",
        fontsize=pt(35.0),
        family="sans-serif",
        fontweight="bold",
        color=C_INK,
        ha="center",
        va="center",
        zorder=9,
    )
    draw_phase_locked_dashed_rbox(
        ax,
        *m_pt(33.5, 403.0),
        *m_pt(1310.5, 743.0),
        r_px=14.0 * S,
        ec=C_OUTER_DASH,
        lw_pt=pt(3.3),
        target_period_px=24.0,
        dash_frac=0.58,
        zorder=5,
    )

    # 2) Crisp Stage 3 Bottom formula c_t \sim \pi_\theta(B_t^*, C_t)
    ax.text(
        *m_pt(901.5, 654.5),
        r"$c_t \sim \pi_\theta(B_t^*, C_t)$",
        fontsize=pt(21.0),
        family="sans-serif",
        color=C_INK,
        ha="center",
        va="center",
        zorder=9,
    )

    out_png = PAPER_FIG_DIRS[0] / "moirai_method.png"
    out_pdf = PAPER_FIG_DIRS[0] / "moirai_method.pdf"
    out_png.parent.mkdir(parents=True, exist_ok=True)

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, facecolor="#FFFFFF", edgecolor="none", pil_kwargs={"pnginfo": None})
    buf.seek(0)
    final_im = Image.open(buf).convert("RGB")
    if final_im.size != (W, H):
        final_im = final_im.resize((W, H), Image.Resampling.LANCZOS)
    Image.fromarray(np.asarray(final_im)).save(out_png, format="PNG", optimize=True)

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
    print(f"[SAVED PURE-WHITE MOIRAI 17a] {out_png} ({W}x{H}) + 3 venue copies")


def build_17b() -> None:
    W, H = 2752, 1536
    dpi = 300.0

    raw_im = Image.open(BASE_DIR / "moirai_17b_base.png").convert("RGB")
    rw, rh = raw_im.size
    arr = np.array(raw_im)

    # 1) Snap subtle off-white container shading (~245..254) to 100% pure #FFFFFF white everywhere!
    mx = arr.max(axis=2).astype(np.int32)
    mn = arr.min(axis=2).astype(np.int32)
    arr[(mn >= 239) & ((mx - mn) <= 7)] = 255

    # 2) Erase 'Mlsbelieved' strictly between 'Suspected' and 'Unknown' (x=238..308, y=537..552)
    arr[537:552, 238:308] = 255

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
    ax.text(*m_pt(239.0, 544.5), "Misbelieved", fontsize=pt(18.0), family="sans-serif", color=C_INK, ha="left", va="center", zorder=9)

    out_png = REPO / "docs" / "moirai-framework.png"
    out_png.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, facecolor="#FFFFFF", edgecolor="none", pil_kwargs={"pnginfo": None})
    buf.seek(0)
    final_im = Image.open(buf).convert("RGB")
    if final_im.size != (W, H):
        final_im = final_im.resize((W, H), Image.Resampling.LANCZOS)
    Image.fromarray(np.asarray(final_im)).save(out_png, format="PNG", optimize=True)
    plt.close(fig)
    print(f"[SAVED PURE-WHITE MOIRAI 17b] {out_png} ({W}x{H})")


def main() -> int:
    plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Helvetica"]
    plt.rcParams["mathtext.fontset"] = "stixsans"
    plt.rcParams["pdf.fonttype"] = 42
    plt.rcParams["ps.fonttype"] = 42
    build_17a()
    build_17b()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
