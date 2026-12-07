# -*- coding: utf-8 -*-
"""
B2 —— 收敛序列的 ε-管：管越细，兜住的尾巴越长

主张句：ε=0.5 的横带只能兜住 x_n=1/n 的尾部（从 n=3 起），ε=0.1 要退到 n=11，
        ε 越小 N(ε) 越大，但每个 ε>0 对应的 N 都是有限的。

产物（同一目录）：
  B2_epsilon_tube.png  静态总图（对象视角 || 参数视角）
  B2_epsilon_tube.gif  联动动图（单画布双面板，共享 render(t)）
"""
import io
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("FIG_OUT", HERE)
os.makedirs(OUTDIR, exist_ok=True)
BASE = os.path.join(OUTDIR, "B2_epsilon_tube")

BLUE = "#0072B2"
VERM = "#D55E00"
GREEN = "#009E73"
GREY = "#5A5A5A"
LGREY = "#9AA0A6"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "axes.edgecolor": "#4A4A4A",
    "axes.linewidth": 1.2,
    "axes.labelcolor": "#1A1A1A",
    "xtick.color": "#3A3A3A",
    "ytick.color": "#3A3A3A",
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "text.color": "#1A1A1A",
})

BOX = dict(boxstyle="round,pad=0.30", fc="white", ec="none", alpha=0.94)

NS = np.arange(2, 121)          # 画出来的散点：n = 2 … 120
XS = 1.0 / NS


def N_of(eps):
    """满足 1/n < eps 的最小整数 n（严格不等式）。"""
    return int(np.floor(1.0 / eps)) + 1


# =============================================================================
# 1. 静态总图
# =============================================================================
def make_static():
    fig = plt.figure(figsize=(17.0, 9.6), dpi=100)
    gs = fig.add_gridspec(1, 2, left=0.058, right=0.972, top=0.775, bottom=0.150,
                          wspace=0.17)
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    fig.text(0.5, 0.950,
             "收敛序列的 ε-管：ε 越小，管越细，N(ε) 越大 —— 但每一项最终都进来",
             ha="center", va="center", fontsize=26.5, fontweight="bold")
    fig.text(0.5, 0.898,
             "$x_n = 1/n \\to 0$，   $N(\\varepsilon) = \\lfloor 1/\\varepsilon \\rfloor + 1$"
             "（满足 $1/n < \\varepsilon$ 的最小整数 $n$）",
             ha="center", va="center", fontsize=16.5, color=GREY)
    fig.add_artist(Line2D([0.058, 0.972], [0.862, 0.862], color="#E2E2E2", lw=2.2,
                          transform=fig.transFigure))
    xm = (axL.get_position().x1 + axR.get_position().x0) / 2.0
    fig.add_artist(Line2D([xm, xm], [0.105, 0.845], color="#E2E2E2", lw=2.0,
                          transform=fig.transFigure))

    # =========================== 左：对象视角 ===========================
    axL.set_xscale("log")
    axL.set_xlim(1.85, 140)
    axL.set_ylim(-0.56, 0.60)

    # ε = 0.5 的带
    axL.axhspan(-0.5, 0.5, color=BLUE, alpha=0.085, zorder=1)
    axL.axhline(0.5, color=BLUE, ls="--", lw=1.9, zorder=2)
    axL.axhline(-0.5, color=BLUE, ls="--", lw=1.9, zorder=2)
    # ε = 0.1 的带
    axL.axhspan(-0.1, 0.1, color=VERM, alpha=0.16, zorder=2)
    axL.axhline(0.1, color=VERM, ls="-.", lw=2.1, zorder=3)
    axL.axhline(-0.1, color=VERM, ls="-.", lw=2.1, zorder=3)

    # 散点（离散！不连线）
    axL.scatter(NS, XS, s=27, c="#2B2B2B", zorder=6, linewidths=0)

    # 极限线
    axL.axhline(0.0, color="#2B2B2B", lw=1.1, ls=(0, (6, 3, 1, 3)), zorder=3)
    axL.text(2.1, 0.028, "极限 y = 0", ha="left", va="bottom",
             fontsize=13, color=GREY, bbox=BOX, zorder=8)

    # N(ε) 竖线
    axL.axvline(3, color=BLUE, ls=":", lw=2.8, zorder=4)
    axL.axvline(11, color=VERM, ls="-.", lw=2.8, zorder=4)
    axL.text(3.15, 0.545, "N(0.5) = 3", ha="left", va="bottom",
             fontsize=15, color=BLUE, bbox=BOX, zorder=9)
    axL.text(11.6, 0.545, "N(0.1) = 11", ha="left", va="bottom",
             fontsize=15, color=VERM, bbox=BOX, zorder=9)

    # 带标签
    axL.text(133, 0.515, "ε = 0.5 的管", ha="right", va="bottom",
             fontsize=13.5, color=BLUE, bbox=BOX, zorder=9)
    axL.text(133, 0.115, "ε = 0.1 的管", ha="right", va="bottom",
             fontsize=13.5, color=VERM, bbox=BOX, zorder=9)

    axL.set_xticks([2, 3, 5, 10, 20, 50, 100])
    axL.set_xticklabels(["2", "3", "5", "10", "20", "50", "100"])
    axL.minorticks_off()
    axL.set_yticks([-0.5, -0.25, 0.0, 0.25, 0.5])
    axL.set_xlabel("$n$（对数轴）", fontsize=15, labelpad=8)
    axL.set_ylabel("$x_n = 1/n$", fontsize=15, labelpad=8)
    axL.tick_params(labelsize=13.5)
    axL.grid(True, axis="y", color="#EDEDED", lw=1.0, zorder=0)
    for s in ("top", "right"):
        axL.spines[s].set_visible(False)
    axL.set_title("① 对象视角：每个 n 一个点，横带是 ±ε", fontsize=17.5, pad=14)

    # =========================== 右：参数视角 ===========================
    ep = np.logspace(np.log10(0.0072), np.log10(0.80), 4000)
    nv = np.floor(1.0 / ep) + 1.0
    axR.plot(ep, nv, drawstyle="steps-post", color=BLUE, lw=2.4, zorder=4)
    axR.set_xscale("log")
    axR.set_xlim(0.0072, 0.80)
    axR.set_ylim(0, 122)
    axR.grid(True, color="#EDEDED", lw=1.0, zorder=0)

    pts = [(0.5, N_of(0.5)), (0.1, N_of(0.1)), (0.01, N_of(0.01))]
    for e, n in pts:
        axR.plot([e], [n], "o", ms=11, mfc="white", mec=VERM, mew=2.8, zorder=8)

    axR.text(0.52, 11, "ε = 0.5\nN = 3", ha="left", va="bottom", fontsize=14,
             color=VERM, bbox=BOX, zorder=9)
    axR.text(0.088, 46, "ε = 0.1\nN = 11", ha="right", va="bottom", fontsize=14,
             color=VERM, bbox=BOX, zorder=9)
    axR.text(0.0098, 104, "ε = 0.01\nN = 101", ha="center", va="bottom",
             fontsize=14, color=VERM, bbox=BOX, zorder=9)

    axR.text(0.0090, 42,
             "N ≈ 1/ε：ε 缩小一个数量级，\nN 就增大一个数量级",
             ha="left", va="bottom", fontsize=13.5, color=GREY, bbox=BOX, zorder=9)
    axR.text(0.29, 96,
             "ε → 0 时 N → ∞，\n但对每个 ε > 0，\nN 都是有限的整数",
             ha="left", va="top", fontsize=13.5, color=GREY, bbox=BOX, zorder=9)

    axR.set_xticks([0.01, 0.02, 0.05, 0.1, 0.2, 0.5])
    axR.set_xticklabels(["0.01", "0.02", "0.05", "0.1", "0.2", "0.5"])
    axR.minorticks_off()
    axR.set_xlabel("ε（对数轴）", fontsize=15, labelpad=8)
    axR.set_ylabel("N(ε)", fontsize=15, labelpad=8)
    axR.tick_params(labelsize=13.5)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.set_title("② 参数视角：N(ε) 随 ε 缩小而增大", fontsize=17.5, pad=14)

    fig.text(0.5, 0.022,
             "注：$|x_n - 0| < \\varepsilon$ 是严格不等式 —— 1/2、1/10、1/100 恰好等于 ε，"
             "落在管的边界上不算进入，所以 N(0.1) = 11、N(0.01) = 101。",
             ha="center", va="center", fontsize=13, color=GREY)

    out = BASE + ".png"
    fig.savefig(out, dpi=100, facecolor="white")
    plt.close(fig)
    return out


# =============================================================================
# 2. 联动动图
# =============================================================================
def make_gif(nframes=60, fps=12, eps_max=0.5, eps_min=0.02):
    fig = plt.figure(figsize=(16.0, 9.0), dpi=100)
    gs = fig.add_gridspec(1, 2, left=0.052, right=0.975, top=0.760, bottom=0.110,
                          wspace=0.15)
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    fig.text(0.5, 0.945,
             "把 ε 从 0.5 一路拧到 0.02：管不断变细，N(ε) 一路右移",
             ha="center", va="center", fontsize=25, fontweight="bold")
    fig.add_artist(Line2D([0.052, 0.975], [0.895, 0.895], color="#E2E2E2", lw=2.2,
                          transform=fig.transFigure))
    xm = (axL.get_position().x1 + axR.get_position().x0) / 2.0
    fig.add_artist(Line2D([xm, xm], [0.100, 0.880], color="#E2E2E2", lw=2.0,
                          transform=fig.transFigure))

    # ---------------------- 左面板 ----------------------
    axL.set_xscale("log")
    axL.set_xlim(1.85, 140)
    axL.set_ylim(-0.56, 0.60)
    axL.grid(True, axis="y", color="#EDEDED", lw=1.0, zorder=0)

    axL.axhline(0.0, color="#2B2B2B", lw=1.1, ls=(0, (6, 3, 1, 3)), zorder=3)

    sc_out = axL.scatter(NS, XS, s=27, c="#8C939B", zorder=5, linewidths=0)
    sc_in = axL.scatter([], [], s=38, c=VERM, zorder=7, linewidths=0)

    band_h = [axL.axhspan(-0.5, 0.5, color=VERM, alpha=0.15, zorder=2)]
    line_h = [axL.axhline(0.5, color=VERM, ls="--", lw=2.0, zorder=3),
              axL.axhline(-0.5, color=VERM, ls="--", lw=2.0, zorder=3)]
    vline = axL.axvline(3, color=BLUE, ls="--", lw=2.2, zorder=4)
    txtL = axL.text(2.02, -0.335, "", ha="left", va="top", fontsize=15.5,
                    bbox=BOX, zorder=10)

    axL.set_xticks([2, 3, 5, 10, 20, 50, 100])
    axL.set_xticklabels(["2", "3", "5", "10", "20", "50", "100"])
    axL.minorticks_off()
    axL.set_yticks([-0.5, -0.25, 0.0, 0.25, 0.5])
    axL.set_xlabel("$n$（对数轴）", fontsize=15, labelpad=8)
    axL.set_ylabel("$x_n = 1/n$", fontsize=15, labelpad=8)
    axL.tick_params(labelsize=13.5)
    for s in ("top", "right"):
        axL.spines[s].set_visible(False)
    axL.set_title("① 对象视角：横带收窄，点逐个被兜进去", fontsize=17, pad=12)

    # ---------------------- 右面板 ----------------------
    ep = np.logspace(np.log10(0.0072), np.log10(0.80), 4000)
    nv = np.floor(1.0 / ep) + 1.0
    axR.plot(ep, nv, drawstyle="steps-post", color=BLUE, lw=2.2, alpha=0.55,
             zorder=3)
    axR.set_xscale("log")
    axR.set_xlim(0.0072, 0.80)
    axR.set_ylim(0, 122)
    axR.grid(True, color="#EDEDED", lw=1.0, zorder=0)

    vd, = axR.plot([], [], ls=":", lw=1.6, color=GREY, zorder=5)
    hd, = axR.plot([], [], ls=":", lw=1.6, color=GREY, zorder=5)
    dot, = axR.plot([], [], "o", ms=13, mfc=VERM, mec="white", mew=2.2, zorder=8)

    axR.set_xticks([0.01, 0.02, 0.05, 0.1, 0.2, 0.5])
    axR.set_xticklabels(["0.01", "0.02", "0.05", "0.1", "0.2", "0.5"])
    axR.minorticks_off()
    axR.set_xlabel("ε（对数轴）", fontsize=15, labelpad=8)
    axR.set_ylabel("N(ε)", fontsize=15, labelpad=8)
    axR.tick_params(labelsize=13.5)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.set_title("② 参数视角：点沿 N(ε) 阶梯同步移动", fontsize=17, pad=12)

    def render(t):
        t = max(0.0, min(1.0, float(t)))
        eps = eps_max * (eps_min / eps_max) ** t     # 对数插值：节奏均匀
        n = N_of(eps)

        band_h[0].remove()
        band_h[0] = axL.axhspan(-eps, eps, color=VERM, alpha=0.15, zorder=2)
        line_h[0].set_ydata([eps, eps])
        line_h[1].set_ydata([-eps, -eps])
        vline.set_xdata([n, n])

        inside = NS > 1.0 / eps
        sc_out.set_offsets(np.column_stack([NS[~inside], XS[~inside]]))
        sc_in.set_offsets(np.column_stack([NS[inside], XS[inside]]))

        txtL.set_text(f"ε = {eps:.3f}\nN(ε) = {n}\n"
                      f"n ≥ {n} 的项都满足 1/n < ε")

        dot.set_data([eps], [n])
        vd.set_data([eps, eps], [0, n])
        hd.set_data([0.0072, eps], [n, n])

    frames = []
    for i in range(nframes):
        render(i / (nframes - 1))
        fig.canvas.draw()
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=100, facecolor="white")
        buf.seek(0)
        frames.append(Image.open(buf).convert("RGB"))

    pal = frames[0].quantize(colors=128, method=Image.MEDIANCUT)
    qframes = [f.quantize(palette=pal, dither=Image.NONE) for f in frames]

    out = BASE + ".gif"
    qframes[0].save(out, save_all=True, append_images=qframes[1:],
                    duration=int(1000 / fps), loop=0, optimize=True)
    plt.close(fig)
    return out, len(frames)


if __name__ == "__main__":
    p = make_static()
    print("static:", p, os.path.getsize(p))
    g, n = make_gif()
    print("gif:", g, os.path.getsize(g), "frames:", n)
