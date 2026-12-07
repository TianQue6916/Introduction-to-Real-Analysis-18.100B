#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""fig_L13 组 3 —— A_N = (1/N, 1) 的缝隙 (0, 1/N]：静态总图 + 联动动图。

数学
----
A_N = (1/N, 1) ⊂ [0,1]，缝隙 [0,1] \\ A_N = (0, 1/N]，宽度 1/N。
1/N 随 N 单调下降但任何有限 N 都不为 0；inf_N 1/N = 0 不可达。
x = 1/(2N) 永远落在缝隙里（x < 1/N），即永远在外面 —— 这是「缝隙非空」的见证点。

校正（见报告「存疑」节）
--------------------
A_1 = (1/1, 1) = (1,1) = ∅，不是 (0,1)。若按 (0,1) 画，N=1 时 x=1/2 就在里面，
与「x=1/(2N) 在 A_N 外」矛盾。本图按 A_1 = ∅ 画。

用法
----
    python fig_L13_3.py            # 静态 + GIF
    python fig_L13_3.py static     # 只静态
    python fig_L13_3.py gif        # 只 GIF
"""
import glob
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # 源码同目录的 common.py
sys.path.insert(1, r"C:\Users\27063\fig_L13")  # 开发机兜底
import common as C                      # 已设 Agg backend / YaHei / Okabe-Ito 色板

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.path import Path
import matplotlib.patches as mpatches

OUT = r"C:\Users\27063\fig_L13\out"
os.makedirs(OUT, exist_ok=True)

PNG_PATH = os.path.join(OUT, "fig_L13_3a.png")
GIF_PATH = os.path.join(OUT, "fig_L13_3b.gif")

BLUE, ORANGE, GREEN, PURPLE, GREY, INK = (C.BLUE, C.ORANGE, C.GREEN,
                                          C.PURPLE, C.GREY, C.INK)
# 橙色在浅底上写字偏淡，文字用深棕（点位仍严格用 #E69F00）
DARK_ORANGE = "#8A5F00"

TITLE_L1 = "N=5 时 A_5=(0.2,1) 漏掉 x=0.1；N=100 时 A_100=(0.01,1) 漏掉 x=0.005"
TITLE_L2 = "—— 缝隙 (0,1/N] 的宽度随 N 单调缩小但永远不为 0"


# --------------------------------------------------------------------------
# 几何：开区间括号（两端落点在子轴上，向两端收圆角，端点空心 = 取不到）
# --------------------------------------------------------------------------
def open_bracket(ax, x0, x1, y, h=0.30, color=BLUE, lw=3.4, ls="-",
                 alpha=1.0, zorder=5, r=None, cap_pts=True, cap_ms=7.5):
    w = x1 - x0
    if w <= 1e-9:                       # 退化区间，交给调用方单独处理
        return
    if r is None:
        r = min(0.030, 0.30 * w)
    verts = [(x0, y),
             (x0, y + 0.45 * h), (x0 + 0.25 * r, y + h), (x0 + r, y + h),
             (x1 - r, y + h),
             (x1 - 0.25 * r, y + h), (x1, y + 0.45 * h), (x1, y)]
    codes = [Path.MOVETO,
             Path.CURVE4, Path.CURVE4, Path.CURVE4,
             Path.LINETO,
             Path.CURVE4, Path.CURVE4, Path.CURVE4]
    ax.add_patch(mpatches.PathPatch(
        Path(verts, codes), fill=False, edgecolor=color, linewidth=lw,
        linestyle=ls, alpha=alpha, zorder=zorder,
        capstyle="round", joinstyle="round"))
    if cap_pts:                          # 端点取不到 -> 空心圆
        ax.plot([x0, x1], [y, y], linestyle="none", marker="o", ms=cap_ms,
                mfc="white", mec=color, mew=2.0, alpha=alpha, zorder=zorder + 1)


def draw_number_axis(ax, x_end=1.10, ticks=(0.0, 0.2, 0.5, 1.0),
                     tick_fs=13, lab_y=-0.20, lw=2.6, x_start=0.0):
    ax.annotate("", xy=(x_end, 0), xytext=(x_start, 0),
                arrowprops=dict(arrowstyle="-|>", lw=lw, color=INK,
                                mutation_scale=24, shrinkA=0, shrinkB=0),
                zorder=3)
    for xv in ticks:
        ax.plot([xv, xv], [-0.055, 0.055], color=INK, lw=2.2, zorder=4)
        ax.text(xv, lab_y, f"{xv:g}", ha="center", va="top",
                fontsize=tick_fs, color=INK)


# --------------------------------------------------------------------------
# 静态总图
# --------------------------------------------------------------------------
def draw_left_static(ax):
    ax.set_xlim(-0.26, 1.60)
    ax.set_ylim(-1.40, 4.95)
    ax.axis("off")

    draw_number_axis(ax, x_end=1.10, tick_fs=13, lab_y=-0.20)

    H = 0.30
    rows = [(1, 4.05, "1/2=0.5"),
            (2, 3.00, "0.25"),
            (3, 1.95, "1/6\u22480.167"),
            (5, 0.90, "0.1")]

    # ---- x=0 的缺口警戒线（先画，压在最底层）----
    ax.plot([0, 0], [-0.42, 4.42], color=PURPLE, lw=3.0,
            linestyle=(0, (6, 3)), zorder=2, alpha=0.95)
    ax.text(0.018, 4.62, "0 永远在外面", ha="left", va="bottom",
            fontsize=13.5, color=PURPLE, weight="bold", zorder=9)

    for N, y, lab in rows:
        ax.text(-0.055, y + H / 2, f"N={N}", ha="right", va="center",
                fontsize=13.5, color=INK, weight="bold")
        if N == 1:
            # A_1 = (1,1) = ∅：只在 x=1 处留一个退化记号，不画横贯括号
            ax.text(0.045, y + H / 2 + 0.02, r"$A_1=(1,1)=\varnothing$",
                    ha="left", va="center", fontsize=14.5, color=BLUE,
                    zorder=9)
            ax.text(1.0, y + H / 2, r"$\varnothing$", ha="center",
                    va="center", fontsize=20, color=PURPLE, zorder=9)
            ax.text(1.10, y + H / 2 + 0.15, "\u7a7a\u96c6\uff1a\u6574\u6bb5",
                    ha="left", va="center", fontsize=10.0, color=BLUE, zorder=9)
            ax.text(1.10, y + H / 2 - 0.15, "(0,1] \u90fd\u6f0f\u5728\u5916",
                    ha="left", va="center", fontsize=10.0, color=BLUE, zorder=9)
        else:
            x0 = 1.0 / N
            open_bracket(ax, x0, 1.0, y, h=H, color=BLUE, lw=3.6)

        # ---- 漏点：x = 1/(2N) < 1/N，落在括号左端外 ----
        xd = 1.0 / (2 * N)
        ax.plot([xd, xd], [y - 0.21, y - 0.03], color=ORANGE, lw=1.5,
                linestyle=(0, (2, 2)), zorder=6)
        ax.plot([xd], [y - 0.25], linestyle="none", marker="o", ms=8.5,
                color=ORANGE, zorder=8)
        ax.text(xd, y - 0.43, lab, ha="center", va="top",
                fontsize=11.5, color=DARK_ORANGE, zorder=9)

    # ---- 图例 ----
    handles = [
        Line2D([], [], color=BLUE, lw=3.6,
               label=r"$A_N=(1/N,\,1)$：同一族开区间"),
        Line2D([], [], color=ORANGE, lw=0, marker="o", ms=8.5,
               label=r"漏点 $x=1/(2N)\in(0,\,1/N]$，永远在外面"),
        Line2D([], [], color=PURPLE, lw=3.0, linestyle=(0, (6, 3)),
               label=r"缺口边界 $x=0$：任何 $N$ 都取不到"),
    ]
    ax.legend(handles=handles, loc="lower left", bbox_to_anchor=(-0.012, 0.005),
              frameon=False, fontsize=11.2, handlelength=2.6,
              labelspacing=0.62, borderpad=0.15, handletextpad=0.7)


def draw_right_static(ax):
    ax.set_xscale("log")
    ax.set_xlim(1, 1250)
    ax.set_ylim(-0.040, 1.075)

    ax.grid(True, which="major", axis="both", linestyle=":", color="#dedede",
            lw=1.0, zorder=0)
    ax.set_xticks([1, 2, 3, 5, 10, 30, 100, 1000])
    ax.set_xticklabels(["1", "2", "3", "5", "10", "30", "100", "1000"])
    ax.tick_params(axis="x", which="minor", length=3, color="#cccccc")
    ax.tick_params(axis="both", labelsize=10.5)
    ax.set_xlabel("N\uff08\u5bf9\u6570\u523b\u5ea6\uff09", fontsize=13, labelpad=6)
    ax.set_ylabel("缝隙宽度  1/N", fontsize=13, labelpad=6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

    Ns = np.logspace(0, 3, 900)
    ax.plot(Ns, 1.0 / Ns, color=BLUE, lw=2.9, zorder=4, solid_capstyle="round")

    ax.axhline(0, color=GREY, lw=1.8, linestyle=(0, (7, 4)), zorder=3)
    ax.text(1.06, 0.022, r"$y=0$", fontsize=12.5, color="#555555",
            ha="left", va="bottom", zorder=6)

    pts = [(1, "1", (13, -2), "left"),
           (2, "0.5", (13, 4), "left"),
           (3, "0.333", (13, -2), "left"),
           (5, "0.2", (0, -26), "center"),
           (100, "0.01", (0, 17), "center"),
           (1000, "0.001", (2, 16), "center")]
    for n, lab, off, ha in pts:
        yv = 1.0 / n
        ax.plot([n], [yv], linestyle="none", marker="o", ms=9.5, mfc="white",
                mec=BLUE, mew=2.2, zorder=7)
        ax.annotate(f"({n}, {lab})", xy=(n, yv), xytext=off,
                    textcoords="offset points", ha=ha, va="center",
                    fontsize=10.8, color=INK, zorder=8,
                    bbox=dict(boxstyle="round,pad=0.18", fc="white",
                              ec="none", alpha=0.85))

    ax.text(0.972, 0.965,
            r"$\inf_N\,(1/N)=0$，但任何 $N$ 都取不到" + "\n"
            + r"—— 曲线与 $y=0$ 无交点",
            transform=ax.transAxes, ha="right", va="top", fontsize=12.2,
            color=INK, linespacing=1.55, zorder=9,
            bbox=dict(boxstyle="round,pad=0.45", fc="white", ec="#dddddd",
                      lw=1.0, alpha=0.96))


def build_static():
    fig = plt.figure(figsize=(15.4, 8.0), dpi=150)
    gs = fig.add_gridspec(1, 2, left=0.055, right=0.975, bottom=0.075,
                          top=0.800, wspace=0.185)
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    fig.text(0.5, 0.985, TITLE_L1, ha="center", va="top",
             fontsize=17.0, color=INK, weight="bold")
    fig.text(0.5, 0.936, TITLE_L2, ha="center", va="top",
             fontsize=17.0, color=INK, weight="bold")
    fig.add_artist(Line2D([0.035, 0.965], [0.874, 0.874], color="#d8d8d8",
                          lw=1.4, transform=fig.transFigure))
    C.seam(fig, x=0.508, y0=0.075, y1=0.800)

    draw_left_static(axL)
    draw_right_static(axR)

    axL.set_title("视角 A：四条 $A_N$，缝开在 0 这一侧", loc="left",
                  fontsize=14.5, color=BLUE, weight="bold", pad=10)
    axR.set_title("视角 B：宽度 $1/N$ 单调下降，下确界 0 不可达", loc="left",
                  fontsize=14.5, color=GREEN, weight="bold", pad=10)

    C.save_static(fig, PNG_PATH, dpi=150, max_kb=300)
    plt.close(fig)


# --------------------------------------------------------------------------
# 联动动图
# --------------------------------------------------------------------------
GIF_TITLE = ("缝隙 (0,1/N] 随 N 收窄到无可再窄，x=0 却永远在外面"
             " —— N 从 1 走到 20")
NS_LINE = np.logspace(0, 3, 500)


def draw_left_gif(ax, N):
    ax.set_xlim(-0.19, 1.10)
    ax.set_ylim(-0.62, 0.92)
    ax.axis("off")

    draw_number_axis(ax, x_end=1.085, tick_fs=10.5, lab_y=-0.115, lw=2.2)

    x0 = 1.0 / N

    # 缝隙条：0 -> 1/N
    ax.plot([0, x0], [0.115, 0.115], color=ORANGE, lw=7.0,
            solid_capstyle="butt", alpha=0.85, zorder=5)
    ax.plot([0, 0], [0.075, 0.155], color=ORANGE, lw=2.2, zorder=6)
    ax.plot([x0, x0], [0.075, 0.155], color=ORANGE, lw=2.2, zorder=6)
    ax.text(max(x0 / 2, 0.10), 0.170, r"缝隙 $(0,\ 1/N]$", ha="center",
            va="bottom", fontsize=10.2, color=DARK_ORANGE, zorder=9)

    # 当前 A_N
    if x0 < 0.995:
        open_bracket(ax, x0, 1.0, 0.44, h=0.28, color=BLUE, lw=3.4)
    else:
        ax.text(1.0, 0.58, r"$A_1=(1,1)=\varnothing$", ha="right",
                va="center", fontsize=12.5, color=BLUE, zorder=9)

    # x=0 缺口
    ax.plot([0, 0], [-0.34, 0.80], color=PURPLE, lw=2.6,
            linestyle=(0, (5, 3)), zorder=2, alpha=0.9)

    # 漏点 x = 1/(2N)，落在数轴上（缝隙里）
    xd = 1.0 / (2 * N)
    ax.plot([xd], [0.0], linestyle="none", marker="o", ms=9.5,
            color=ORANGE, zorder=8)
    ax.text(xd, -0.245, r"$x=1/(2N)$", ha="center", va="top",
            fontsize=9.6, color=DARK_ORANGE, zorder=9)

    # 状态行
    ax.text(-0.17, -0.52, f"N = {int(N)}", ha="left", va="center",
            fontsize=13.5, color=INK, weight="bold")
    ax.text(1.08, -0.52, f"1/N = {1.0/N:.4f}", ha="right", va="center",
            fontsize=12.5, color=DARK_ORANGE)


def draw_right_gif(ax, N):
    ax.set_xscale("log")
    ax.set_xlim(1, 1250)
    ax.set_ylim(-0.045, 1.075)
    ax.grid(True, which="major", axis="both", linestyle=":", color="#e2e2e2",
            lw=0.9, zorder=0)
    ax.set_xticks([1, 2, 3, 5, 10, 30, 100, 1000])
    ax.set_xticklabels(["1", "2", "3", "5", "10", "30", "100", "1000"])
    ax.tick_params(axis="x", which="minor", length=3, color="#cccccc")
    ax.tick_params(axis="both", labelsize=10.0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel("N\uff08\u5bf9\u6570\u523b\u5ea6\uff09", fontsize=11.5, labelpad=4)
    ax.set_ylabel("缝隙宽度  1/N", fontsize=11.5, labelpad=4)

    ax.plot(NS_LINE, 1.0 / NS_LINE, color=BLUE, lw=2.4, zorder=4)
    ax.axhline(0, color=GREY, lw=1.7, linestyle=(0, (6, 4)), zorder=3)
    ax.text(1.06, 0.024, r"$y=0$", fontsize=11.0, color="#555555",
            ha="left", va="bottom", zorder=6)

    yv = 1.0 / N
    # 宽度竖线：从曲线上的点到 y=0
    ax.plot([N, N], [0, yv], color=ORANGE, lw=2.2, linestyle=(0, (3, 2)),
            alpha=0.95, zorder=5)
    ax.plot([N], [yv], linestyle="none", marker="o", ms=11.5, color=ORANGE,
            mec="white", mew=2.2, zorder=8)
    ax.plot([N], [0], linestyle="none", marker="o", ms=3.2, color=ORANGE,
            zorder=8)

    ax.annotate(f"N={int(N)}\n1/N={yv:.3f}", xy=(N, yv), xytext=(13, 5),
                textcoords="offset points", ha="left", va="bottom",
                fontsize=9.8, color=INK, zorder=9,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none",
                          alpha=0.88))

    ax.text(0.972, 0.955, r"$\inf_N\,(1/N)=0$，永不接触 $y=0$",
            transform=ax.transAxes, ha="right", va="top", fontsize=10.8,
            color=INK, zorder=9,
            bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="#dddddd",
                      lw=0.9, alpha=0.95))


def save_gif_shared_palette(fdir, outpath, fps=12, width=1240, colors=64,
                            max_kb=1950):
    """帧间共享调色板 + disposal=1：比每帧独立 quantize 小 5 倍。

    common.make_gif 用「每帧 MEDIANCUT + disposal=2」，100 帧 1240 宽会到
    2.6 MB；共享调色板让帧间差分真正生效，同样画质落到 ~0.45 MB。
    """
    from PIL import Image
    files = sorted(glob.glob(os.path.join(fdir, "f*.png")))
    assert len(files) > 60, f"帧数 {len(files)} 不足 61"

    kb = None
    for col, wdt in ((colors, width), (48, width), (96, int(width * 0.90)),
                     (64, int(width * 0.82))):
        imgs = []
        for f in files:
            im = Image.open(f).convert("RGB")
            if im.width != wdt:
                im = im.resize((wdt, round(im.height * wdt / im.width)),
                               Image.LANCZOS)
            imgs.append(im)
        base = imgs[0].quantize(colors=col, method=Image.MEDIANCUT,
                                dither=Image.NONE)
        pal = [base] + [im.quantize(palette=base, dither=Image.NONE)
                        for im in imgs[1:]]
        pal[0].save(outpath, save_all=True, append_images=pal[1:],
                    duration=int(1000 / fps), loop=0, optimize=True,
                    disposal=1, interlace=False)
        kb = os.path.getsize(outpath) / 1024.0
        if kb <= max_kb:
            break
    print(f"[GIF] {outpath}  {len(files)} frames  {pal[0].width}x{pal[0].height}px  "
          f"{kb:.1f} KB (colors={col}, {fps} fps, shared palette)")
    assert kb <= max_kb, f"GIF {kb:.0f} KB 超上限 {max_kb} KB"
    return outpath


def build_gif(n_frames=100, fps=12):
    fig = plt.figure(figsize=(13.4, 6.6), dpi=110)
    gs = fig.add_gridspec(1, 2, left=0.048, right=0.972, bottom=0.135,
                          top=0.790, wspace=0.17)
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    fig.text(0.5, 0.960, GIF_TITLE, ha="center", va="top",
             fontsize=15.5, color=INK, weight="bold")
    fig.add_artist(Line2D([0.03, 0.97], [0.872, 0.872], color="#d8d8d8",
                          lw=1.3, transform=fig.transFigure))
    C.seam(fig, x=0.505, y0=0.135, y1=0.790)

    # 进度条：每帧唯一化（否则 Pillow optimize 把重复帧合并成 21 帧）
    prog_bg = Line2D([0.048, 0.972], [0.048, 0.048], color="#e2e2e2", lw=4.5,
                     solid_capstyle="round", transform=fig.transFigure, zorder=1)
    prog_fg = Line2D([0.048, 0.048], [0.048, 0.048], color=BLUE, lw=4.5,
                     solid_capstyle="round", transform=fig.transFigure, zorder=2)
    fig.add_artist(prog_bg)
    fig.add_artist(prog_fg)

    fdir = C.frame_dir("3b")
    n_int = 20                       # N = 1..20，整数步进
    for i in range(n_frames):
        N = 1 + int(i * n_int / n_frames)   # 每个整数重复若干帧凑到 n_frames
        axL.clear()
        axR.clear()
        draw_left_gif(axL, N)
        draw_right_gif(axR, N)          # 内部每帧重设 log 轴，clear 不掉
        axL.set_title("视角 A：$A_N=(1/N,1)$ 与缝隙 $(0,1/N]$", loc="left",
                      fontsize=12.5, color=BLUE, weight="bold", pad=8)
        axR.set_title("视角 B：宽度 $1/N$ 沿双曲线下滑，不触底", loc="left",
                      fontsize=12.5, color=GREEN, weight="bold", pad=8)
        prog_fg.set_xdata([0.048, 0.048 + 0.924 * i / (n_frames - 1)])
        C.capture(fig, fdir, i)
    plt.close(fig)

    save_gif_shared_palette(fdir, GIF_PATH, fps=fps, width=1240)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("all", "static"):
        build_static()
    if mode in ("all", "gif"):
        build_gif()
