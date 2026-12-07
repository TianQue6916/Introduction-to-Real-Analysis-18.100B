# -*- coding: utf-8 -*-
"""
C1 -- 同一条 x_n = n，两种度量下「有界」含义天差地别
主张句：通常度量下装下 {1..N} 要半径 > (N-1)/2（N=59 时 >29）；
        min(1,|x-y|) 下所有点都被压进半径 1 的球 —— 同一个「有界」，
        一处是真约束，一处是恒真命题。
产物：C1_bounded_two_metrics.png（静态总图，两视角并排）
      C1_bounded_two_metrics.gif（联动动图，单画布双面板，共享 render(t)）
运行：python C1_bounded_two_metrics.py
"""
import os
import shutil
import subprocess

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
PNG = os.path.join(HERE, "C1_bounded_two_metrics.png")
GIF = os.path.join(HERE, "C1_bounded_two_metrics.gif")
FRAMES = os.path.join(HERE, "frames_C1")

plt.rcParams.update({
    "font.family": ["Microsoft YaHei"],
    "font.sans-serif": ["Microsoft YaHei"],
    "axes.unicode_minus": False,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "font.size": 14,
    "axes.linewidth": 1.2,
})

# Okabe-Ito（色盲安全）；线型 + 标记形状同时承担区分，黑白可读
BLUE   = "#0072B2"
ORANGE = "#D55E00"
GREEN  = "#009E73"
GREY   = "#555555"
LIGHT  = "#CFCFCF"
DARK   = "#1A1A1A"


def WB(c, pad=0.35):
    return dict(boxstyle="round,pad=%.2f" % pad, fc="white", ec=c, lw=1.1, alpha=0.97)


# ---------------------------------------------------------------- 静态总图
def draw_numberline_static(ax):
    ax.clear()
    ax.axis("off")
    ax.set_xlim(0.0, 9.9)
    ax.set_ylim(-1.95, 1.95)

    ax.annotate("", xy=(9.65, 0), xytext=(0.2, 0),
                arrowprops=dict(arrowstyle="-|>", lw=1.8, color=DARK,
                                shrinkA=0, shrinkB=0))
    for n in range(1, 9):
        ax.plot(n, 0, "o", ms=11, color=BLUE, zorder=6)
        ax.text(n, -0.30, str(n), ha="center", va="top", fontsize=15, color=DARK)

    # 覆盖球 B(4.5, 3.6)
    ax.add_patch(Rectangle((0.9, -0.13), 7.2, 0.26, facecolor=BLUE, alpha=0.14,
                           edgecolor=BLUE, lw=1.2, ls=(0, (4, 2)), zorder=2))
    ax.annotate("中心 4.5", xy=(4.5, 0), xytext=(2.55, 0.62),
                fontsize=14, color=ORANGE, ha="center",
                arrowprops=dict(arrowstyle="-|>", lw=1.3, color=ORANGE),
                bbox=WB(ORANGE))
    ax.annotate("", xy=(8.1, 0.98), xytext=(4.5, 0.98),
                arrowprops=dict(arrowstyle="<->", lw=1.8, color=ORANGE))
    ax.text(6.3, 1.10, "$r=3.6>3.5$", ha="center", va="bottom", fontsize=15,
            color=ORANGE, bbox=WB(ORANGE))

    ax.annotate("", xy=(8, -1.10), xytext=(1, -1.10),
                arrowprops=dict(arrowstyle="<->", lw=1.6, color=GREY))
    ax.text(4.5, -1.30, "跨度 $=8-1=7=2\\times 3.5$", ha="center", va="top",
            fontsize=14, color=GREY, bbox=WB(LIGHT))

    ax.text(0.15, 1.62, "通常度量 $d=|x-y|$：半径必须随 $N$ 长", fontsize=16,
            color=BLUE, weight="bold", va="center")
    ax.text(0.15, -1.72, "$r=3.5$ 时端点 1、8 落在球面上，开球不含 $\\rightarrow$ 必须 $r>3.5$",
            fontsize=13.5, color=GREY, va="center")


def draw_circle_static(ax):
    ax.clear()
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.95, 1.95)
    ax.set_ylim(-1.90, 1.90)

    ax.add_patch(Circle((0, 0), 1.0, facecolor="none", edgecolor=ORANGE, lw=2.6, zorder=3))
    ang = np.deg2rad(0 + 360.0 / 7 * np.arange(7))
    for k, a in enumerate(ang):
        x, y = np.cos(a), np.sin(a)
        ax.plot(x, y, "o", ms=10, color=ORANGE, zorder=6)
        ax.text(1.30 * x, 1.30 * y, str(k + 2), ha="center", va="center",
                fontsize=13, color=DARK)
    ax.plot(0, 0, "o", ms=11, color=DARK, zorder=6)
    ax.text(0.0, -0.15, "$x_1=1$", ha="center", va="top", fontsize=14,
            color=DARK, bbox=WB(LIGHT))
    ax.annotate("", xy=(np.cos(ang[0]), np.sin(ang[0])), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", lw=1.9, color=BLUE))
    ax.text(0.10, 0.26, "$d(x_1,x_k)=1$", fontsize=12.5, color=BLUE, bbox=WB(BLUE))

    ax.text(-1.90, 1.70, "$\\mathrm{min}(1,|x-y|)$：全部 8 点都在 $\\partial B(x_1,1)$ 上",
            fontsize=13.5, color=ORANGE, weight="bold", va="center")
    ax.text(-1.90, -1.72, "取 $r=1+\\varepsilon$ 一个球装下全部 8 点；$N$ 再大，半径仍是 1",
            fontsize=13, color=GREY, va="center")


def draw_parameter_static(ax):
    ax.clear()
    N = np.arange(1, 63)
    ax.plot(N, (N - 1) / 2, color=BLUE, lw=2.9, ls="-",
            label="通常度量：$r^*=(N-1)/2$")
    ax.plot(N, np.ones_like(N), color=ORANGE, lw=2.9, ls=(0, (6, 3)),
            label="min$(1,|x-y|)$：$r^*=1$")

    ax.set_xlim(0, 62)
    ax.set_ylim(0, 34)
    ax.set_xlabel("点数 $N$", fontsize=15)
    ax.set_ylabel("装下 $\\{1,\\dots,N\\}$ 所需半径 $r^*$（下确界）", fontsize=15)
    ax.grid(True, ls=":", lw=0.8, color="#CCCCCC")
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=13)

    ax.plot(8, 3.5, "o", ms=9, color=BLUE, zorder=8)
    ax.annotate("$N=8$：$r^*=3.5$", xy=(8, 3.5), xytext=(11.5, 8.6),
                fontsize=14, color=BLUE,
                arrowprops=dict(arrowstyle="-|>", lw=1.3, color=BLUE),
                bbox=WB(BLUE))
    ax.plot(59, 29, "s", ms=8.5, color=BLUE, zorder=8)
    ax.annotate("$N=59$：$r^*=29$", xy=(59, 29), xytext=(40.5, 26.0),
                fontsize=14, color=BLUE,
                arrowprops=dict(arrowstyle="-|>", lw=1.3, color=BLUE),
                bbox=WB(BLUE))

    ax.annotate("", xy=(45, 22.0), xytext=(45, 1.0),
                arrowprops=dict(arrowstyle="<->", lw=1.6, color=GREY))
    ax.text(45.9, 11.5, "差距 $=(N-1)/2-1$", fontsize=13.5, color=GREY,
            rotation=90, va="center", ha="left", bbox=WB(LIGHT))

    ax.text(30, 1.9, "恒为 1：换任何 $N$ 都不变 $\\rightarrow$ 恒真命题", fontsize=13.5,
            color=ORANGE, ha="center", va="bottom", bbox=WB(ORANGE))
    ax.legend(loc="upper left", fontsize=14, frameon=True, framealpha=0.95)
    ax.text(0.985, 0.13, "$N=1000$：$r^*=499.5$（画幅之外）", transform=ax.transAxes,
            fontsize=13.5, color=GREY, ha="right", va="bottom", bbox=WB(LIGHT))


def build_static():
    fig = plt.figure(figsize=(20, 9.0), dpi=115)
    gs = fig.add_gridspec(1, 2, left=0.048, right=0.976, top=0.845, bottom=0.115,
                          wspace=0.145)
    left = gs[0].subgridspec(2, 1, hspace=0.34, height_ratios=[1.0, 1.16])
    ax_num = fig.add_subplot(left[0])
    ax_cir = fig.add_subplot(left[1])
    ax_par = fig.add_subplot(gs[1])

    fig.text(0.048, 0.958,
             "同一条 $x_n=n$，两种度量：一边是 $r>(N-1)/2$ 的真约束，一边是 $r=1$ 的恒真命题",
             fontsize=24, weight="bold", color=DARK, va="center")
    fig.text(0.048, 0.895, "对象视角：同一组点 $1,2,\\dots,8$", fontsize=16, color=GREY, va="center")
    fig.text(0.548, 0.895, "参数视角：装下前 $N$ 个点所需的半径 $r^*$", fontsize=16, color=GREY, va="center")
    fig.add_artist(Line2D([0.512, 0.512], [0.115, 0.875], color="#C4C4C4", lw=1.6,
                          transform=fig.transFigure))

    draw_numberline_static(ax_num)
    draw_circle_static(ax_cir)
    draw_parameter_static(ax_par)

    fig.text(0.048, 0.032,
             "图注（主张句）：同一个「有界」，在 $d=|x-y|$ 下是要随 $N$ 线性增长的真约束"
             "（$N=59$ 需 $r>29$），在 $\\mathrm{min}(1,|x-y|)$ 下是 $r=1$ 的恒真命题"
             "—— 两个空间之间只有「有界」这个词相同。",
             fontsize=14, color="#333333", va="center")

    fig.savefig(PNG)
    plt.close(fig)
    print("[static]", PNG)


# ---------------------------------------------------------------- 联动动图
def anim_numberline(ax, N):
    ax.clear()
    ax.axis("off")
    ax.set_xlim(0, 63.5)
    ax.set_ylim(-1.55, 1.75)
    ax.annotate("", xy=(62.6, 0), xytext=(0.4, 0),
                arrowprops=dict(arrowstyle="-|>", lw=1.5, color=DARK,
                                shrinkA=0, shrinkB=0))
    ms = 7.0 if N <= 26 else 4.8
    ax.plot(np.arange(1, N + 1), np.zeros(N), "o", ms=ms, color=BLUE, zorder=6)
    ax.add_patch(Rectangle((0.85, -0.13), (N - 1) + 0.30, 0.26, facecolor=BLUE,
                           alpha=0.15, edgecolor=BLUE, lw=1.1, ls=(0, (4, 2)), zorder=2))
    c = (1 + N) / 2.0
    r = (N - 1) / 2.0
    ax.plot(c, 0, marker="v", ms=9, color=ORANGE, zorder=8)
    ax.annotate("", xy=(N + 0.1, 0.85), xytext=(c, 0.85),
                arrowprops=dict(arrowstyle="<->", lw=1.6, color=ORANGE))
    ax.text(N + 1.0, 0.85, "$r^*=%.1f$" % r, fontsize=14, color=ORANGE,
            va="center", bbox=WB(ORANGE))
    ax.text(0.6, 1.45, "$N=%d$" % N, fontsize=19, weight="bold", color=DARK, va="center")
    ax.text(63.0, -1.30, "跨度 $=N-1=%d$" % (N - 1), fontsize=13, color=GREY,
            ha="right", va="center")
    ax.text(0.6, -1.30, "通常度量 $d=|x-y|$", fontsize=15, color=BLUE,
            weight="bold", va="center")


def anim_circle(ax, N):
    ax.clear()
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.62, 1.40)
    ax.add_patch(Circle((0, 0), 1.0, facecolor="none", edgecolor=ORANGE, lw=2.4, zorder=3))
    if N > 1:
        ang = np.deg2rad(90 + 360.0 / (N - 1) * np.arange(N - 1))
        ms = 8.0 if N <= 20 else 4.2
        ax.plot(np.cos(ang), np.sin(ang), "o", ms=ms, color=ORANGE, zorder=6)
    ax.plot(0, 0, "o", ms=9, color=DARK, zorder=7)
    ax.text(0.0, -0.17, "$x_1$", ha="center", va="top", fontsize=13, color=DARK)
    ax.text(-1.48, 1.20, "$\\mathrm{min}(1,|x-y|)$：半径恒为 1", fontsize=14.5,
            color=ORANGE, weight="bold", va="center")
    ax.text(-1.48, -1.52, "$\\partial B(x_1,1)$ 上已站了 $N-1=%d$ 个点，球不必长大" % (N - 1),
            fontsize=12.5, color=GREY, va="center")


def anim_parameter(ax, N):
    ax.clear()
    NN = np.arange(1, 63)
    ax.plot(NN, (NN - 1) / 2, color=BLUE, lw=2.6)
    ax.plot(NN, np.ones_like(NN), color=ORANGE, lw=2.6, ls=(0, (6, 3)))
    ax.set_xlim(0, 62)
    ax.set_ylim(0, 34)
    ax.set_xlabel("点数 $N$", fontsize=14)
    ax.set_ylabel("所需半径 $r^*$", fontsize=13.5, labelpad=8)
    ax.grid(True, ls=":", lw=0.8, color="#CCCCCC")
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=12)

    ax.axvline(N, color=GREY, lw=1.2, ls=(0, (3, 3)))
    r1 = (N - 1) / 2.0
    ax.plot(N, r1, "o", ms=9, color=BLUE, zorder=8)
    ax.plot(N, 1, "s", ms=9, color=ORANGE, zorder=8)
    if r1 > 3.2:
        ax.annotate("", xy=(N, r1 - 0.5), xytext=(N, 1.5),
                    arrowprops=dict(arrowstyle="<->", lw=1.3, color=GREY))
        ax.text(N - 1.3, (r1 + 1) / 2.0, "差 %.1f" % (r1 - 1), fontsize=11.5, color=GREY,
                rotation=90, ha="right", va="center", bbox=WB(LIGHT))
    ax.text(0.03, 0.97, "通常度量 $r^*=%.1f$" % r1, transform=ax.transAxes, fontsize=12.5,
            color=BLUE, va="top", ha="left", bbox=WB(BLUE))
    ax.text(0.03, 0.855, "$\\mathrm{min}$ 度量 $r^*=1.0$", transform=ax.transAxes, fontsize=12.5,
            color=ORANGE, va="top", ha="left", bbox=WB(ORANGE))
    ax.set_title("参数视角：两条曲线越分越开", fontsize=15, color=DARK, pad=8)


def build_gif():
    fig = plt.figure(figsize=(16, 9), dpi=100)
    gs = fig.add_gridspec(2, 2, left=0.055, right=0.975, top=0.885, bottom=0.085,
                          width_ratios=[1.0, 1.0], height_ratios=[1.0, 1.12],
                          wspace=0.30, hspace=0.40)
    ax_num = fig.add_subplot(gs[0, 0])
    ax_cir = fig.add_subplot(gs[1, 0])
    ax_par = fig.add_subplot(gs[:, 1])

    fig.text(0.5, 0.955, "同一条 $x_n=n$：点数 $N$ 从 2 涨到 60，一边的半径疯长，一边钉死在 1",
             ha="center", va="center", fontsize=19, weight="bold", color=DARK)
    fig.add_artist(Line2D([0.515, 0.515], [0.085, 0.90], color="#C8C8C8", lw=1.4,
                          transform=fig.transFigure))

    def render(t):
        t = min(max(t, 0.0), 1.0)
        N = int(round(2 + t * 58))
        anim_numberline(ax_num, N)
        anim_circle(ax_cir, N)
        anim_parameter(ax_par, N)
        return N

    if os.path.isdir(FRAMES):
        shutil.rmtree(FRAMES)
    os.makedirs(FRAMES)

    ts = [0.0] * 4 + list(np.linspace(0.0, 1.0, 56)) + [1.0] * 5
    for i, t in enumerate(ts):
        render(t)
        fig.savefig(os.path.join(FRAMES, "f%03d.png" % i), dpi=100)
    plt.close(fig)
    print("[frames]", len(ts))

    ff = shutil.which("ffmpeg") or "ffmpeg"
    subprocess.run([ff, "-y", "-framerate", "12", "-i", os.path.join(FRAMES, "f%03d.png"),
                    "-vf", "split[a][b];[a]palettegen=max_colors=192:stats_mode=diff[p];"
                           "[b][p]paletteuse=dither=bayer:bayer_scale=3",
                    "-loop", "0", GIF], check=True)
    print("[gif]", GIF)


if __name__ == "__main__":
    build_static()
    build_gif()
