# -*- coding: utf-8 -*-
"""
B1 —— 开集的「私人半径」：靠近边界就塌到 0

主张句：在 O=(0,1) 里，x 越靠近右端点，它能用的私人半径 1-x 越小；
        x=1 时半径恰好塌到 0，所以 1 不在 O 里。

产物（同一目录）：
  B1_private_radius.png  静态总图（对象视角 || 参数视角）
  B1_private_radius.gif  联动动图（单画布双面板，共享 render(t)）
"""
import io
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Polygon
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
# 本机 python.exe 受 Controlled Folder Access 限制，写不了 Desktop；
# 出图时用 FIG_OUT 指到别处生成再复制回来（用户手动跑时默认写到脚本同目录）。
OUTDIR = os.environ.get("FIG_OUT", HERE)
os.makedirs(OUTDIR, exist_ok=True)
BASE = os.path.join(OUTDIR, "B1_private_radius")

# ---- 色盲安全调色板（Okabe-Ito） -------------------------------------------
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


# =============================================================================
# 1. 静态总图
# =============================================================================
def make_static():
    fig = plt.figure(figsize=(17.0, 9.6), dpi=100)
    gs = fig.add_gridspec(1, 2, left=0.058, right=0.972, top=0.775, bottom=0.138,
                          wspace=0.17)
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    # ---------------- 标题条 ----------------
    fig.text(0.5, 0.950,
             "开集的「私人半径」：越靠近端点，圈越小；到端点，半径塌成 0",
             ha="center", va="center", fontsize=27, fontweight="bold")
    fig.text(0.5, 0.898,
             "O = (0, 1) 里每个点 x 能用的最大半径是  r(x) = min(x, 1 − x)",
             ha="center", va="center", fontsize=16.5, color=GREY)
    fig.add_artist(Line2D([0.050, 0.972], [0.862, 0.862], color="#E2E2E2", lw=2.2,
                          transform=fig.transFigure))

    # 中缝分隔线
    xm = (axL.get_position().x1 + axR.get_position().x0) / 2.0
    fig.add_artist(Line2D([xm, xm], [0.095, 0.845], color="#E2E2E2", lw=2.0,
                          transform=fig.transFigure))

    # =========================== 左：对象视角 ===========================
    axL.set_xlim(-0.085, 1.085)
    axL.set_ylim(-5.45, 2.30)
    axL.axis("off")

    # 允许活动的范围 (0,1)：浅蓝底 + 两条边界线
    axL.axvspan(0, 1, color=BLUE, alpha=0.055, zorder=0)
    for xv in (0.0, 1.0):
        axL.axvline(xv, color=BLUE, ls="--", lw=1.4, alpha=0.50, zorder=1)

    # 数轴 O = (0,1)
    YT = 1.42
    axL.plot([0, 1], [YT, YT], color=BLUE, lw=7, solid_capstyle="butt", zorder=3)
    axL.plot([0, 1], [YT, YT], "o", ms=14, mfc="white", mec=BLUE, mew=3.0, zorder=4)
    axL.text(0.5, YT + 0.34, "O = (0, 1)   开区间", ha="center", va="bottom",
             fontsize=17.5, color=BLUE, bbox=BOX, zorder=7)
    axL.text(0.045, YT - 0.22, "0 不在 O 内", ha="left", va="top",
             fontsize=14, color=BLUE, zorder=7)
    axL.text(0.955, YT - 0.22, "1 不在 O 内", ha="right", va="top",
             fontsize=14, color=BLUE, zorder=7)

    rows = [
        (0.2,  0.28, "x = 0.2   →   r = x = 0.2"),
        (0.5, -1.02, "x = 0.5   →   r = x = 1−x = 0.5"),
        (0.9, -2.32, "x = 0.9   →   r = 1−x = 0.1"),
        (0.99, -3.62, "x = 0.99   →   r = 1−x = 0.01"),
    ]
    for x, y, lab in rows:
        r = min(x, 1.0 - x)
        axL.plot([x - r, x + r], [y, y], color=VERM, lw=10,
                 solid_capstyle="butt", zorder=4, alpha=0.9)
        for xe in (x - r, x + r):
            axL.plot([xe, xe], [y - 0.15, y + 0.15], color=VERM, lw=3.0, zorder=5)
        axL.plot([x], [y], "o", ms=6.5, mfc="white", mec=VERM, mew=2.4, zorder=6)
        ha = "left" if x <= 0.5 else "right"
        xt = (x - r + 0.014) if x <= 0.5 else (x + r - 0.014)
        axL.text(xt, y + 0.36, lab, ha=ha, va="bottom", fontsize=15.5,
                 bbox=BOX, zorder=7)

    # x = 1：空心点，半径 0
    y1 = -4.80
    axL.plot([1], [y1], "o", ms=15, mfc="white", mec=VERM, mew=2.8, zorder=6)
    axL.plot([1, 1], [y1 + 0.22, y1 + 0.95], color=VERM, ls=":", lw=1.6,
             alpha=0.65, zorder=5)
    axL.text(0.965, y1, "x = 1 时  r = min(1, 0) = 0：圈塌成一个点",
             ha="right", va="center", fontsize=15.5, color=VERM, bbox=BOX, zorder=7)

    axL.set_title("① 对象视角：每个点的「私人小区间」(x−r, x+r)",
                  fontsize=17.5, pad=14, color="#1A1A1A")

    # =========================== 右：参数视角 ===========================
    axR.set_xlim(-0.025, 1.06)
    axR.set_ylim(-0.022, 0.615)

    xs = np.linspace(0.0, 1.0, 1201)
    axR.plot(xs, np.minimum(xs, 1.0 - xs), color=VERM, lw=3.4, zorder=4,
             solid_capstyle="round")

    axR.axvline(0.5, color=BLUE, ls="--", lw=1.5, alpha=0.60, zorder=2)
    axR.axhline(0.5, color=BLUE, ls="--", lw=1.5, alpha=0.60, zorder=2)
    axR.plot([0.5], [0.5], "o", ms=11, color=VERM, zorder=6)
    axR.text(0.525, 0.470, "最大值 r(0.5) = 0.5\n（圈正好铺满整个 O）",
             ha="left", va="top", fontsize=14, bbox=BOX, zorder=8)

    for x in (0.2, 0.9, 0.99):
        r = min(x, 1.0 - x)
        axR.plot([x], [r], "o", ms=8.5, mfc="white", mec=BLUE, mew=2.2, zorder=7)

    axR.text(0.245, 0.150, "x = 0.2\nr = 0.2", ha="left", va="bottom",
             fontsize=13.5, color=BLUE, bbox=BOX, zorder=8)
    axR.annotate("x = 0.9\nr = 0.1", xy=(0.9, 0.1), xytext=(0.80, 0.215),
                 ha="center", va="bottom", fontsize=13.5, color=BLUE, bbox=BOX,
                 zorder=8,
                 arrowprops=dict(arrowstyle="-", lw=1.1, color=BLUE, alpha=0.8))
    axR.annotate("x = 0.99\nr = 0.01", xy=(0.99, 0.01), xytext=(0.70, 0.075),
                 ha="center", va="bottom", fontsize=13.5, color=BLUE, bbox=BOX,
                 zorder=8,
                 arrowprops=dict(arrowstyle="-", lw=1.1, color=BLUE, alpha=0.8))

    axR.plot([0, 1], [0, 0], "o", ms=9, mfc="white", mec=VERM, mew=2.0, zorder=6)
    axR.text(0.012, 0.028, "两端趋于 0", ha="left", va="bottom",
             fontsize=13.5, color=GREY, bbox=BOX, zorder=8)

    axR.set_xlabel("x（点在 O 中的位置）", fontsize=15, labelpad=8)
    axR.set_ylabel("私人半径\nr(x) = min(x, 1 − x)", fontsize=15, labelpad=10)
    axR.tick_params(labelsize=13.5)
    axR.grid(True, color="#EDEDED", lw=1.0, zorder=0)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.set_title("② 参数视角：r 随位置 x 变化", fontsize=17.5, pad=14)

    fig.text(0.5, 0.022,
             "半径 = 到较近端点的距离：x < 0.5 时由左端点 0 决定，x > 0.5 时由右端点 1 决定；"
             "x → 1 时半径 → 0，于是 1 被挡在 O 外面。",
             ha="center", va="center", fontsize=13.5, color=GREY)

    out = BASE + ".png"
    fig.savefig(out, dpi=100, facecolor="white")
    plt.close(fig)
    return out


# =============================================================================
# 2. 联动动图（单画布双面板，共享 render(t)）
# =============================================================================
def make_gif(nframes=60, fps=12):
    fig = plt.figure(figsize=(16.0, 9.0), dpi=100)
    gs = fig.add_gridspec(1, 2, left=0.040, right=0.975, top=0.760, bottom=0.085,
                          wspace=0.13)
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    fig.text(0.5, 0.945,
             "私人半径随位置变化：x 扫过 O，圈跟着缩放，到端点塌成一点",
             ha="center", va="center", fontsize=25, fontweight="bold")
    fig.add_artist(Line2D([0.040, 0.975], [0.895, 0.895], color="#E2E2E2", lw=2.2,
                          transform=fig.transFigure))
    xm = (axL.get_position().x1 + axR.get_position().x0) / 2.0
    fig.add_artist(Line2D([xm, xm], [0.075, 0.880], color="#E2E2E2", lw=2.0,
                          transform=fig.transFigure))

    # ---------------------- 左面板：数轴 + 半圆盘 ----------------------
    axL.set_xlim(-0.05, 1.05)
    axL.set_ylim(-0.16, 0.80)
    axL.set_aspect("equal", adjustable="datalim")
    axL.axis("off")
    axL.axvspan(0, 1, color=BLUE, alpha=0.050, zorder=0)

    YT = 0.0
    th = np.linspace(0.0, np.pi, 240)

    # 三条静态参照穹顶
    for xg in (0.2, 0.5, 0.9):
        rg = min(xg, 1.0 - xg)
        axL.plot(xg + rg * np.cos(th), rg * np.sin(th),
                 color=LGREY, ls=(0, (5, 3)), lw=1.5, alpha=0.85, zorder=2)
        axL.text(xg, rg + 0.022, f"r={rg:g}", ha="center", va="bottom",
                 fontsize=12.5, color="#7A7A7A", zorder=9)

    axL.plot([0, 1], [YT, YT], color=BLUE, lw=7, solid_capstyle="butt", zorder=3)
    axL.plot([0, 1], [YT, YT], "o", ms=13, mfc="white", mec=BLUE, mew=3.0, zorder=4)
    axL.text(-0.012, -0.045, "0", ha="center", va="top", fontsize=14, color=BLUE)
    axL.text(1.012, -0.045, "1", ha="center", va="top", fontsize=14, color=BLUE)
    axL.text(0.5, 0.735, "O = (0, 1)", ha="center", va="center",
             fontsize=15.5, color=BLUE, bbox=BOX, zorder=9)

    # 动态穹顶
    dome = Polygon(np.column_stack([0.5 + 0.5 * np.cos(th), 0.5 * np.sin(th)]),
                   closed=True, fc=VERM, alpha=0.30, ec=VERM, lw=3.2, zorder=6)
    axL.add_patch(dome)
    ends, = axL.plot([], [], "o", ms=9, mfc="white", mec=VERM, mew=2.4, zorder=7)
    ctr, = axL.plot([], [], "o", ms=7, mfc=VERM, mec="white", mew=1.6, zorder=8)
    txtL = axL.text(0.02, 0.655, "", ha="left", va="center", fontsize=16,
                    bbox=BOX, zorder=10)

    axL.set_title("① 对象视角：以 x 为心、半径 r 的半圆盘", fontsize=17, pad=12)

    # ---------------------- 右面板：r(x) 曲线 ----------------------
    axR.set_xlim(-0.025, 1.05)
    axR.set_ylim(-0.022, 0.60)
    xs = np.linspace(0.0, 1.0, 1201)
    axR.plot(xs, np.minimum(xs, 1.0 - xs), color=LGREY, lw=2.0, ls="--",
             alpha=0.95, zorder=3)
    axR.axvline(0.5, color=BLUE, ls="--", lw=1.3, alpha=0.45, zorder=2)
    axR.axhline(0.5, color=BLUE, ls="--", lw=1.3, alpha=0.45, zorder=2)
    axR.grid(True, color="#EDEDED", lw=1.0, zorder=0)

    vline, = axR.plot([], [], ls=":", lw=1.6, color=GREY, zorder=5)
    hline, = axR.plot([], [], ls=":", lw=1.6, color=GREY, zorder=5)
    dot, = axR.plot([], [], "o", ms=13, mfc=VERM, mec="white", mew=2.2, zorder=8)
    trail, = axR.plot([], [], color=VERM, lw=2.8, solid_capstyle="round", zorder=6)

    axR.set_xlabel("位置 x", fontsize=15, labelpad=8)
    axR.set_ylabel("r(x) = min(x, 1 − x)", fontsize=15, labelpad=8)
    axR.tick_params(labelsize=13.5)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.set_title("② 参数视角：点在 (x, r(x)) 上同步移动", fontsize=17, pad=12)

    state = {"x": 0.02, "r": 0.02}

    def render(t):
        t = max(0.0, min(1.0, float(t)))
        x = 0.02 + 0.96 * t
        r = min(x, 1.0 - x)
        state["x"], state["r"] = x, r

        dome.set_xy(np.column_stack([x + r * np.cos(th), r * np.sin(th)]))
        ends.set_data([x - r, x + r], [YT, YT])
        ctr.set_data([x], [YT])
        txtL.set_text(f"x = {x:.2f}\nr = min(x, 1−x) = {r:.3f}")

        dot.set_data([x], [r])
        vline.set_data([x, x], [0.0, r])
        hline.set_data([0.0, x], [r, r])
        n_prev = max(2, int(round(t * 160)))
        xt = np.linspace(0.02, x, n_prev)
        trail.set_data(xt, np.minimum(xt, 1.0 - xt))

    # ---------------------- 逐帧渲染 ----------------------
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
