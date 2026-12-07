# -*- coding: utf-8 -*-
"""
C2 -- 离散度量的球只有两档：r 跨过 1 就跳变
主张句：r 从 0.9 到 1.1 只跨了 0.2，球却从单点 {x} 跳成整个空间 X ——
        中间没有任何一档，所以「有界」在这里变成恒真。
产物：C2_discrete_balls.png（静态总图，两视角并排）
      C2_discrete_balls.gif（联动动图，单画布双面板，共享 render(t)）
运行：python C2_discrete_balls.py
"""
import os
import shutil
import subprocess

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
PNG = os.path.join(HERE, "C2_discrete_balls.png")
GIF = os.path.join(HERE, "C2_discrete_balls.gif")
FRAMES = os.path.join(HERE, "frames_C2")

plt.rcParams.update({
    "font.family": ["Microsoft YaHei"],
    "font.sans-serif": ["Microsoft YaHei"],
    "axes.unicode_minus": False,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "font.size": 14,
    "axes.linewidth": 1.2,
})

BLUE   = "#0072B2"
ORANGE = "#D55E00"
GREEN  = "#009E73"
GREY   = "#555555"
LIGHT  = "#CFCFCF"
DARK   = "#1A1A1A"

XS = [0.0, 0.5, 1.0]


def WB(c, pad=0.35):
    return dict(boxstyle="round,pad=%.2f" % pad, fc="white", ec=c, lw=1.1, alpha=0.97)


# ---------------------------------------------------------------- 静态总图
def draw_snapshot(ax, r, n_in, w):
    ax.clear()
    ax.axis("off")
    ax.set_xlim(-0.34, 1.45)
    ax.set_ylim(-0.78, 0.78)

    for i in range(2):
        ax.annotate("", xy=(XS[i + 1] - 0.05, 0.30), xytext=(XS[i] + 0.05, 0.30),
                    arrowprops=dict(arrowstyle="<->", lw=1.2, color=GREY))
        ax.text((XS[i] + XS[i + 1]) / 2, 0.39, "$d=1$", ha="center", va="bottom",
                fontsize=12, color=GREY)

    col = ORANGE if n_in == 1 else GREEN
    ls = (0, (4, 2)) if n_in == 1 else "-"
    ax.add_patch(Ellipse((0.5, 0), w, 0.50, fill=False, ls=ls, lw=2.4, edgecolor=col,
                         zorder=4))
    for i, x in enumerate(XS):
        ax.plot(x, 0, "o", ms=13 if i == 1 else 11, color=DARK, zorder=6)
        ax.text(x, -0.32, "$%g$" % x, ha="center", va="top", fontsize=14, color=DARK)

    ax.text(-0.30, 0.66, "$r=%.2f$" % r, fontsize=15.5, color=col, weight="bold",
            va="center")
    ax.text(0.30, 0.72, "球内 %d 个点" % n_in, fontsize=15, color=col, weight="bold",
            ha="right", va="center")
    if n_in == 1:
        ax.text(0.5, -0.66, "球 $= \\{x\\}$：只有中心，两个邻居都在球外",
                fontsize=13, color=col, ha="center", va="center")
    else:
        ax.text(0.5, -0.66, "球 $= X$：三个点全被吞进来", fontsize=13, color=col,
                ha="center", va="center")


def draw_step_static(ax):
    ax.clear()
    ax.step([0, 1, 1.5], [1, 3, 3], where="post", color=ORANGE, lw=3.0, zorder=4)
    ax.axvline(1.0, color=GREY, lw=1.3, ls=(0, (3, 3)), zorder=1)
    ax.axhline(1, color=LIGHT, lw=1.0, zorder=0)
    ax.axhline(3, color=LIGHT, lw=1.0, zorder=0)

    ax.plot(1, 1, "o", ms=10, color=ORANGE, zorder=7)
    ax.plot(1, 3, "o", ms=10, mfc="white", mec=ORANGE, mew=2.2, zorder=7)

    ax.set_xlim(0, 1.55)
    ax.set_ylim(0, 3.75)
    ax.set_yticks([0, 1, 2, 3])
    ax.set_xlabel("半径 $r$", fontsize=15)
    ax.set_ylabel("球内点数 $|B(x,r)|$", fontsize=15)
    ax.grid(True, axis="y", ls=":", lw=0.8, color="#CCCCCC")
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=13)

    ax.annotate("$r=0.5$：1 个点", xy=(0.5, 1), xytext=(0.10, 1.72),
                fontsize=14, color=ORANGE,
                arrowprops=dict(arrowstyle="-|>", lw=1.3, color=ORANGE), bbox=WB(ORANGE))
    ax.annotate("$r=1.0$：仍是 1 个点\n开球不含距离恰为 1 的点", xy=(1.0, 1.0),
                xytext=(0.055, 0.28), fontsize=13.5, color=GREY,
                arrowprops=dict(arrowstyle="-|>", lw=1.3, color=GREY), bbox=WB(GREY))
    ax.annotate("$r=1.01$：3 个点", xy=(1.01, 3), xytext=(1.05, 2.42),
                fontsize=14, color=GREEN,
                arrowprops=dict(arrowstyle="-|>", lw=1.3, color=GREEN), bbox=WB(GREEN))

    ax.text(1.03, 3.42, "一跳到底：中间没有任何一档", fontsize=14, color=GREEN,
            ha="left", va="center", bbox=WB(GREEN))


def build_static():
    fig = plt.figure(figsize=(20, 9.0), dpi=115)
    gs = fig.add_gridspec(1, 2, left=0.048, right=0.976, top=0.845, bottom=0.115,
                          wspace=0.145)
    left = gs[0].subgridspec(3, 1, hspace=0.30, height_ratios=[1, 1, 1])
    axes = [fig.add_subplot(left[i]) for i in range(3)]
    ax_par = fig.add_subplot(gs[1])

    fig.text(0.048, 0.958,
             "离散度量：$r$ 从 0.9 到 1.1 只跨 0.2，球却从 $\\{x\\}$ 跳成整个 $X$",
             fontsize=24, weight="bold", color=DARK, va="center")
    fig.text(0.048, 0.895, "对象视角：$X=\\{0,\\ 0.5,\\ 1\\}$，任意两点 $d=1$", fontsize=16,
             color=GREY, va="center")
    fig.text(0.548, 0.895, "参数视角：球内点数随 $r$ 的台阶函数", fontsize=16, color=GREY,
             va="center")
    fig.add_artist(Line2D([0.512, 0.512], [0.115, 0.875], color="#C4C4C4", lw=1.6,
                          transform=fig.transFigure))

    draw_snapshot(axes[0], 0.50, 1, 0.26)
    draw_snapshot(axes[1], 1.00, 1, 0.26)
    draw_snapshot(axes[2], 1.01, 3, 1.34)
    draw_step_static(ax_par)

    fig.text(0.048, 0.032,
             "图注（主张句）：$r$ 跨过 1 时球内点数从 1 直接跳到 3，台阶上没有中间台阶 —— "
             "所以离散度量下任何集合都被一个 $r=1+\\varepsilon$ 的球装下，「有界」是恒真命题。",
             fontsize=14, color="#333333", va="center")

    fig.savefig(PNG)
    plt.close(fig)
    print("[static]", PNG)


# ---------------------------------------------------------------- 联动动图
def anim_points(ax, r):
    ax.clear()
    ax.axis("off")
    ax.set_xlim(-0.34, 1.34)
    ax.set_ylim(-0.95, 0.92)
    inside = r > 1.0

    for i in range(2):
        ax.annotate("", xy=(XS[i + 1] - 0.05, 0.32), xytext=(XS[i] + 0.05, 0.32),
                    arrowprops=dict(arrowstyle="<->", lw=1.2, color=GREY))
        ax.text((XS[i] + XS[i + 1]) / 2, 0.41, "$d=1$", ha="center", va="bottom",
                fontsize=12, color=GREY)

    if not inside:
        col, ls, w = ORANGE, (0, (4, 2)), 0.26
    else:
        col, ls, w = GREEN, "-", 1.34
    ax.add_patch(Ellipse((0.5, 0), w, 0.50, fill=False, ls=ls, lw=2.5, edgecolor=col,
                         zorder=4))
    for i, x in enumerate(XS):
        ax.plot(x, 0, "o", ms=13 if i == 1 else 11, color=DARK, zorder=6)
        ax.text(x, -0.30, "$%g$" % x, ha="center", va="top", fontsize=13.5, color=DARK)

    ax.text(0.98, 0.80, "球内点数 $|B|=%d$" % (3 if inside else 1), fontsize=17,
            color=col, weight="bold", ha="right", va="center")
    if inside:
        ax.text(0.5, -0.78, "跨过 $r=1$：球 $=X$，三个点全进", fontsize=14.5, color=col,
                ha="center", va="center", bbox=WB(col))
    else:
        ax.text(0.5, -0.78, "球 $=\\{x\\}$：只有中心，$r$ 再大也一样", fontsize=14.5,
                color=col, ha="center", va="center", bbox=WB(col))


def anim_gauge(ax, r):
    ax.clear()
    ax.axis("off")
    ax.set_xlim(0, 1.5)
    ax.set_ylim(-0.75, 0.75)
    ax.plot([0, 1.5], [0, 0], lw=6, color=LIGHT, solid_capstyle="butt", zorder=2)
    for x in (0.0, 0.5, 1.0, 1.5):
        ax.plot([x, x], [-0.10, 0.10], lw=1.2, color=GREY, zorder=3)
        ax.text(x, -0.20, "%.1f" % x, ha="center", va="top", fontsize=12, color=GREY)
    ax.plot([1, 1], [-0.34, 0.42], lw=1.8, ls=(0, (3, 2)), color=ORANGE, zorder=4)
    ax.text(0.985, 0.66, "临界 $r=1$", fontsize=12.5, color=ORANGE, ha="right", va="bottom")
    ax.plot(r, 0, marker="^", ms=14, color=BLUE, zorder=6)
    ax.text(min(r, 1.40), 0.34, "$r=%.2f$" % r, ha="center", va="bottom", fontsize=13.5,
            color=BLUE, bbox=WB(BLUE))


def anim_step(ax, r):
    ax.clear()
    inside = r > 1.0
    ax.step([0, 1, 1.5], [1, 3, 3], where="post", color="#BEBEBE", lw=2.4, zorder=2)
    # 已经扫过的部分加粗
    rr = np.linspace(0, r, 400)
    yy = np.where(rr <= 1.0, 1, 3)
    ax.plot(rr, yy, color=ORANGE, lw=3.4, zorder=4)
    ax.axvline(r, color=BLUE, lw=1.2, ls=(0, (2, 2)), zorder=3)
    ax.plot(r, 3 if inside else 1, "o", ms=13, color=BLUE, zorder=7)

    ax.set_xlim(0, 1.55)
    ax.set_ylim(0, 3.75)
    ax.set_yticks([0, 1, 2, 3])
    ax.set_xlabel("半径 $r$", fontsize=14)
    ax.set_ylabel("球内点数 $|B(x,r)|$", fontsize=14)
    ax.grid(True, axis="y", ls=":", lw=0.8, color="#CCCCCC")
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=12)
    ax.plot(1, 1, "o", ms=9, color=ORANGE, zorder=6)
    ax.plot(1, 3, "o", ms=9, mfc="white", mec=ORANGE, mew=2.0, zorder=6)
    ax.text(1.03, 0.30, "台阶在 $r=1$ 处跳", fontsize=12.5, color=GREY, va="center")
    ax.set_title("参数视角：$|B(x,r)|$ 的台阶函数", fontsize=15, color=DARK, pad=8)


def build_gif():
    fig = plt.figure(figsize=(16, 9), dpi=100)
    gs = fig.add_gridspec(2, 2, left=0.06, right=0.965, top=0.885, bottom=0.085,
                          width_ratios=[1.02, 1.0], height_ratios=[2.6, 1.0],
                          wspace=0.22, hspace=0.42)
    ax_pts = fig.add_subplot(gs[0, 0])
    ax_g = fig.add_subplot(gs[1, 0])
    ax_par = fig.add_subplot(gs[:, 1])

    fig.text(0.5, 0.955, "$r$ 从 0.1 连续涨到 1.5：球一直只有中心，跨过 1 的瞬间吞下全部",
             ha="center", va="center", fontsize=19, weight="bold", color=DARK)
    fig.add_artist(Line2D([0.505, 0.505], [0.085, 0.90], color="#C8C8C8", lw=1.4,
                          transform=fig.transFigure))

    def render_r(r):
        anim_points(ax_pts, r)
        anim_gauge(ax_g, r)
        anim_step(ax_par, r)
        return r

    def render(t):
        return render_r(0.1 + 1.4 * min(max(t, 0.0), 1.0))

    if os.path.isdir(FRAMES):
        shutil.rmtree(FRAMES)
    os.makedirs(FRAMES)

    rs = ([0.10] * 4 + list(np.linspace(0.10, 0.94, 24))
          + [0.97, 0.99, 1.00, 1.00, 1.00, 1.02, 1.04]
          + list(np.linspace(1.08, 1.50, 22)) + [1.50] * 6)
    for i, r in enumerate(rs):
        render_r(r)
        fig.savefig(os.path.join(FRAMES, "f%03d.png" % i), dpi=100)
    plt.close(fig)
    print("[frames]", len(rs))

    ff = shutil.which("ffmpeg") or "ffmpeg"
    subprocess.run([ff, "-y", "-framerate", "12", "-i", os.path.join(FRAMES, "f%03d.png"),
                    "-vf", "split[a][b];[a]palettegen=max_colors=192:stats_mode=diff[p];"
                           "[b][p]paletteuse=dither=bayer:bayer_scale=3",
                    "-loop", "0", GIF], check=True)
    print("[gif]", GIF)


if __name__ == "__main__":
    build_static()
    build_gif()
