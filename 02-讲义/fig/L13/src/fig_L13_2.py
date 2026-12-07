# -*- coding: utf-8 -*-
"""
fig_L13_2 —— 球外区域是开集：留边量 s = d(x,y) - r 的临界

主张句（图注）：
    s = d(x,y) - r = 1 时 B_1(2) = (1,3) 整块落在 A_1 = {y : |y| > 1} 内且与闭球相切；
    s 抬到 1.5 得 (0.5, 3.5)，点 z = 0.5 落回闭球 Bbar_1(0) = [-1,1]。

产物（同一目录，由 FIG_OUT 指定）：
    fig_L13_2a.png   静态总图（① 对象视角 || ② 参数视角）
    fig_L13_2b.gif   联动动图（单画布双面板，共享一个 render(t)）

数据（已单独验算）：
    x = 0、r = 1、y = 2  =>  d(x,y) = 2、s* = d - r = 1.0
    s = 1.0：B_1(2) = (1.0, 3.0)，与 [-1,1] 不相交（相切于 x = 1）OK
    s = 1.5：B_1.5(2) = (0.5, 3.5)，与 [-1,1] 相交，z = 0.5 在闭球内 OVER

字体说明：Microsoft YaHei 不含 Unicode 下标（U+2081..）与子集符号 / 对勾，
         故一切数学符号走 mathtext（dejavusans），中文仍走 YaHei。
"""
import io
import os

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("FIG_OUT", HERE)
os.makedirs(OUTDIR, exist_ok=True)
BASE = os.path.join(OUTDIR, "fig_L13_2")

# ---- 色盲安全调色板（Okabe-Ito）---------------------------------------------
BLUE = "#0072B2"
ORANGE = "#E69F00"
GREEN = "#009E73"
VERM = "#D55E00"    # 临界 / 越界（唯一强调色）
SKY = "#56B4E9"     # 球 B_s(y)
GREY = "#5A5A5A"
INK = "#222222"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
    "mathtext.fontset": "dejavusans",
    "axes.unicode_minus": False,
    "axes.edgecolor": "#4A4A4A",
    "axes.linewidth": 1.1,
    "axes.labelcolor": "#1A1A1A",
    "xtick.color": "#3A3A3A",
    "ytick.color": "#3A3A3A",
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "text.color": "#1A1A1A",
})

BOX = dict(boxstyle="round,pad=0.26", fc="white", ec="none", alpha=0.95)

# ---- 数据 -------------------------------------------------------------------
XB = 2.0                 # 球外点 y = 2
RC = 1.0                 # 闭球半径 / A_r 的边界 |z| = 1
SCRIT = XB - RC          # s* = d - r = 1.0

# mathtext 片段（集中在此，避开 f-string 与 shell 转义）
M_BBAR = r"$\bar{B}_1(0)=[-1,\,1]$"
M_B1 = r"$B_1(2)=(1,\,3)$"
M_B15 = r"$B_{1.5}(2)=(0.5,\,3.5)$"
M_SUBSET = r"$\subset A_1$"
M_SDEF = r"$s=d-r=2-1=1$"
M_CRIT = "临界 $s^*=d-r=1$\n左端恰好贴到 1"


def draw_closed_ball(ax, y, lw=11.0, tick=0.15, z=3):
    """闭球 [-1,1]：粗线段 + 两端加粗端帽（表示端点被含住）。"""
    ax.plot([-RC, RC], [y, y], color=INK, lw=lw, solid_capstyle="butt", zorder=z)
    for xe in (-RC, RC):
        ax.plot([xe, xe], [y - tick, y + tick], color=INK, lw=5.0, zorder=z + 1)


def open_ball(ax, a, b, y, color, lw=16, ms=12.5, z=3, alpha=0.90):
    """开球 (a,b)：粗线段 + 两端白色空心点。"""
    ax.plot([a, b], [y, y], color=color, lw=lw, solid_capstyle="butt",
            zorder=z, alpha=alpha)
    ax.plot([a, b], [y, y], "o", ms=ms, mfc="white", mec=color, mew=2.8,
            zorder=z + 1)


def make_static():
    fig = plt.figure(figsize=(12.0, 7.0), dpi=150)
    gs = fig.add_gridspec(1, 2, left=0.048, right=0.972, top=0.770,
                          bottom=0.115, wspace=0.155, width_ratios=[1.22, 1.0])
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    # ------------------------------ 标题条 ------------------------------
    fig.text(0.5, 0.963,
             "球外是开集：留边 $s=d-r$ 顶到 1.5，球就伸回闭球里",
             ha="center", va="center", fontsize=18.5, fontweight="bold")
    fig.text(0.5, 0.918,
             r"$s=d(x,y)-r=1$ 时 $B_1(2)=(1,3)$ 整块落在 "
             r"$A_1=\{y:|y|>1\}$ 内且与闭球相切；$s$ 抬到 1.5 得 $(0.5,\,3.5)$，"
             r"点 $z=0.5$ 落回闭球 $\bar{B}_1(0)=[-1,1]$。",
             ha="center", va="center", fontsize=10.8, color="#3A3A3A")
    fig.add_artist(Line2D([0.034, 0.976], [0.886, 0.886], color="#E2E2E2",
                          lw=1.8, transform=fig.transFigure, zorder=10))
    xm = (axL.get_position().x1 + axR.get_position().x0) / 2.0
    fig.add_artist(Line2D([xm, xm], [0.088, 0.870], color="#E2E2E2", lw=1.6,
                          transform=fig.transFigure, zorder=10))

    # ========================= ① 对象视角 =========================
    axL.set_xlim(-1.72, 3.96)
    axL.set_ylim(-3.45, 3.95)
    axL.axis("off")
    axL.set_title("① 对象视角：闭球、球外点 $y=2$、以及以它为心留边 $s$ 的球",
                  fontsize=12.6, pad=9, color="#1A1A1A")

    # ---- 最上层：闭球 �� 球外点 ----
    yC = 2.66
    draw_closed_ball(axL, yC)
    axL.text(-1.10, yC + 0.34, M_BBAR + "  闭球（端点被含住）", ha="left",
             va="bottom", fontsize=10.4, color=INK, fontweight="bold",
             bbox=BOX, zorder=7)
    axL.plot([XB], [yC], "o", ms=11, mfc=GREY, mec="white", mew=2.0, zorder=6)
    axL.text(XB + 0.18, yC, "$y=2$\n$d(0,2)=2>1$\n球外点", ha="left",
             va="center", fontsize=9.6, color=GREY, bbox=BOX, zorder=7)
    axL.plot([XB, XB], [yC - 0.26, -0.30], color=GREY, ls=(0, (4, 3)), lw=1.1,
             alpha=0.60, zorder=1)

    # ---- 中层：留边量标尺 s = d - r ----
    yS = 1.68
    axL.annotate("", xy=(RC, yS), xytext=(XB, yS),
                 arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=2.0,
                                 shrinkA=0.5, shrinkB=0.5), zorder=4)
    for xv in (RC, XB):
        axL.plot([xv, xv], [yS - 0.13, yS + 0.13], color=ORANGE, lw=1.4,
                 zorder=5)
    axL.text(1.5, yS + 0.18, M_SDEF, ha="center", va="bottom", fontsize=10.4,
             color=ORANGE, fontweight="bold", bbox=BOX, zorder=7)

    # ---- 层 -0.60：B_1(2) = (1,3)，与闭球相切 ----
    y1 = -0.60
    open_ball(axL, 1.0, 3.0, y1, SKY)
    axL.plot([1.0, 1.0], [y1 + 0.34, yC - 0.22], color=VERM, ls="--", lw=1.5,
             alpha=0.85, zorder=2)
    axL.text(2.0, y1 + 0.38, M_B1 + "  " + M_SUBSET + "：整块在球外",
             ha="center", va="bottom", fontsize=10.2, color=SKY, bbox=BOX,
             zorder=6)
    axL.text(1.10, y1 - 0.34, "切点 $x=1$：左端 1.0 = 闭球右端 1，相切不重叠",
             ha="left", va="top", fontsize=9.6, color=VERM, bbox=BOX, zorder=6)

    # ---- 层 -2.05：B_1.5(2) = (0.5, 3.5)，左端伸回闭球 ----
    y2 = -2.05
    axL.plot([0.5, 3.5], [y2, y2], color=SKY, lw=9, ls=(0, (5, 3)),
             solid_capstyle="butt", zorder=3, alpha=0.55)
    axL.plot([0.5, 1.0], [y2, y2], color=VERM, lw=16, solid_capstyle="butt",
             zorder=4, alpha=0.95)   # 只有这一段进了闭球
    axL.plot([0.5, 3.5], [y2, y2], "o", ms=11.5, mfc="white", mec=SKY,
             mew=2.6, zorder=5)
    axL.plot([0.5, 0.5], [y2 + 0.30, yC - 0.22], color=VERM, ls=":", lw=1.3,
             alpha=0.80, zorder=2)
    axL.text(2.0, y2 - 0.34,
             "$s'=1.5$：" + M_B15 + "，左端 $0.5<1$ 缩回闭球",
             ha="center", va="top", fontsize=10.0, color=VERM, bbox=BOX,
             zorder=6)
    axL.plot([0.5], [yC], "o", ms=10, mfc="white", mec=VERM, mew=2.5, zorder=8)
    axL.text(0.58, 1.34, "$z=0.5$ 落回闭球内", ha="left", va="top",
             fontsize=9.4, color=VERM, bbox=BOX, zorder=8)

    # ========================= ② 参数视角 =========================
    axR.set_xlim(0.0, 2.00)
    axR.set_ylim(-0.30, 2.10)

    ss = np.linspace(0.0, 2.00, 601)
    axR.add_patch(Rectangle((SCRIT, -0.30), 2.00 - SCRIT, 2.40, fc=VERM,
                            alpha=0.10, ec="none", zorder=0))
    axR.axvline(SCRIT, color=VERM, ls="--", lw=1.4, alpha=0.85, zorder=2)
    axR.axhline(RC, color=VERM, lw=1.8, alpha=0.9, zorder=3)
    axR.plot(ss, XB - ss, color=BLUE, lw=2.6, zorder=4, solid_capstyle="round")
    axR.plot([SCRIT], [RC], "o", ms=9.5, mfc="white", mec=VERM, mew=2.6,
             zorder=6)

    axR.text(0.032, 1.060, "$y=1$：闭球右端（$A_1$ 的边界）", ha="left",
             va="bottom", fontsize=9.4, color=VERM, bbox=BOX, zorder=7)
    axR.text(0.040, 1.900, "球左端 $=2-s$", ha="left", va="center",
             fontsize=10.0, color=BLUE, bbox=BOX, zorder=7)
    axR.annotate(M_CRIT, xy=(SCRIT, RC),
                 xytext=(0.100, 0.720), ha="left", va="top", fontsize=9.5,
                 color=VERM, bbox=BOX, zorder=8,
                 arrowprops=dict(arrowstyle="->", color=VERM, lw=1.3,
                                 connectionstyle="arc3,rad=-0.26"))
    axR.text(1.58, 1.850, "越界区", ha="center", va="center", fontsize=10.0,
             color=VERM, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=VERM, lw=1.2,
                       alpha=0.95), zorder=8)
    axR.text(1.58, 1.700, "左端 $<1$", ha="center", va="center", fontsize=9.6,
             color=VERM, zorder=8)

    for sv, col, lab, dy in ((0.4, BLUE, "$s=0.4\\to 1.6$", 0.065),
                             (1.5, VERM, "$s=1.5\\to 0.5$", -0.090)):
        axR.plot([sv], [XB - sv], "o", ms=7.0, color=col, mec="white", mew=1.4,
                 zorder=7)
        axR.text(sv + 0.042, XB - sv + dy, lab, ha="left", va="bottom",
                 fontsize=9.2, color=col, bbox=BOX, zorder=8)

    axR.set_xlabel("留边量 $s=d(y,x)-r$", fontsize=11.4, labelpad=6)
    axR.set_ylabel("球的左端  $2-s$", fontsize=11.4, labelpad=7)
    axR.tick_params(labelsize=9.8)
    axR.grid(True, color="#EFEFEF", lw=0.9, zorder=0)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.set_title("② 参数视角：左端 $2-s$ 何时跌破 1", fontsize=12.8, pad=9)

    fig.text(0.5, 0.032,
             r"留边量不是可以随便加大的裕度：它正好是 $d(y,x)-r$；一旦超过，"
             r"就必有 $z$ 满足 $d(z,x)\leq r$，球穿回闭球。",
             ha="center", va="center", fontsize=9.6, color=GREY)

    out = BASE + "a.png"
    fig.savefig(out, dpi=150, facecolor="white")
    plt.close(fig)
    return out


# =============================================================================
# 联动动图
# =============================================================================
def make_gif(nframes=120, fps=25):
    fig = plt.figure(figsize=(10.6667, 6.0), dpi=150)   # 1600 x 900
    gs = fig.add_gridspec(1, 2, left=0.042, right=0.972, top=0.788,
                          bottom=0.078, wspace=0.150, width_ratios=[1.22, 1.0])
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    fig.text(0.5, 0.953,
             "$s$ 从 0.4 抬到 1.8：越过 1.0 那一刻，球伸回闭球里",
             ha="center", va="center", fontsize=17.5, fontweight="bold")
    fig.add_artist(Line2D([0.034, 0.976], [0.903, 0.903], color="#E2E2E2",
                          lw=1.8, transform=fig.transFigure, zorder=10))
    xm = (axL.get_position().x1 + axR.get_position().x0) / 2.0
    fig.add_artist(Line2D([xm, xm], [0.070, 0.889], color="#E2E2E2", lw=1.6,
                          transform=fig.transFigure, zorder=10))

    # ---------------- 左面板（静态骨架）----------------
    axL.set_xlim(-1.72, 3.96)
    axL.set_ylim(-3.55, 3.95)
    axL.axis("off")
    axL.set_title("① 闭球、$y=2$、以及随 $s$ 变宽的球", fontsize=12.6, pad=8)

    yC = 2.70
    draw_closed_ball(axL, yC)
    axL.text(-1.10, yC + 0.34, M_BBAR + "  闭球", ha="left", va="bottom",
             fontsize=10.4, color=INK, fontweight="bold", bbox=BOX, zorder=7)
    axL.plot([XB], [yC], "o", ms=11, mfc=GREY, mec="white", mew=2.0, zorder=6)
    axL.text(XB + 0.18, yC, "$y=2$\n球外点", ha="left", va="center",
             fontsize=9.8, color=GREY, bbox=BOX, zorder=7)
    axL.plot([XB, XB], [yC - 0.26, -1.72], color=GREY, ls=(0, (4, 3)), lw=1.1,
             alpha=0.60, zorder=1)
    axL.plot([RC, RC], [-1.78, yC - 0.22], color=VERM, ls="--", lw=1.5,
             alpha=0.85, zorder=2)
    axL.text(RC + 0.06, -1.86, "$x=1$：闭球右端", ha="left", va="top",
             fontsize=9.4, color=VERM, zorder=6)

    yB = -1.05
    bar, = axL.plot([], [], lw=16, color=SKY, solid_capstyle="butt", zorder=3,
                    alpha=0.90)
    spill, = axL.plot([], [], lw=16, color=VERM, solid_capstyle="butt",
                      zorder=4, alpha=0.95)   # 只盖住伸进闭球的那一截
    caps, = axL.plot([], [], "o", ms=12.5, mfc="white", mew=2.8, zorder=5)
    txtB = axL.text(XB, yB + 0.34, "", ha="center", va="bottom", fontsize=10.0,
                    bbox=BOX, zorder=6)
    txtV = axL.text(XB, yB - 1.28, "", ha="center", va="top", fontsize=10.6,
                    fontweight="bold", bbox=BOX, zorder=8)
    txtZ = axL.text(RC - 0.06, yC - 0.44, "", ha="right", va="top",
                    fontsize=9.6, color=VERM, bbox=BOX, zorder=8)

    # ---------------- 右面板（静态骨架）----------------
    axR.set_xlim(0.0, 2.00)
    axR.set_ylim(-0.30, 2.10)
    ss = np.linspace(0.0, 2.00, 601)
    axR.add_patch(Rectangle((SCRIT, -0.30), 2.00 - SCRIT, 2.40, fc=VERM,
                            alpha=0.10, ec="none", zorder=0))
    axR.axvline(SCRIT, color=VERM, ls="--", lw=1.4, alpha=0.85, zorder=2)
    axR.axhline(RC, color=VERM, lw=1.8, alpha=0.9, zorder=3)
    axR.plot(ss, XB - ss, color=BLUE, lw=2.6, zorder=4)
    axR.text(0.032, 1.060, "$y=1$：闭球右端（$A_1$ 的边界）", ha="left",
             va="bottom", fontsize=9.4, color=VERM, bbox=BOX, zorder=7)
    axR.text(0.040, 1.900, "左端 $=2-s$", ha="left", va="center",
             fontsize=10.0, color=BLUE, bbox=BOX, zorder=7)
    axR.text(1.04, -0.245, "$s^*=1$", ha="left", va="bottom", fontsize=9.6,
             color=VERM, fontweight="bold", zorder=7)

    dot, = axR.plot([], [], "o", ms=11, mec="white", mew=2.0, zorder=8)
    vln, = axR.plot([], [], ls=":", lw=1.4, color=GREY, zorder=5)
    hln, = axR.plot([], [], ls=":", lw=1.4, color=GREY, zorder=5)
    trail_ok, = axR.plot([], [], lw=3.4, color=BLUE, solid_capstyle="round",
                         zorder=6)
    trail_bad, = axR.plot([], [], lw=3.4, color=VERM, solid_capstyle="round",
                          zorder=6)
    txtR = axR.text(0.740, 1.985, "", ha="left", va="center", fontsize=10,
                    bbox=BOX, zorder=9)

    axR.set_xlabel("留边量 $s=d(y,x)-r$", fontsize=11.2, labelpad=6)
    axR.set_ylabel("球的左端  $2-s$", fontsize=11.2, labelpad=6)
    axR.tick_params(labelsize=9.6)
    axR.grid(True, color="#EFEFEF", lw=0.9, zorder=0)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.set_title("② 左端 $2-s$ 随 $s$ 下降，跌破 $y=1$", fontsize=12.6, pad=8)

    def render(t):
        t = max(0.0, min(1.0, float(t)))
        s = 0.4 + 1.4 * t
        left, right = XB - s, XB + s
        over = left < RC            # 左端缩进闭球（不再是球外）
        col = VERM if over else SKY

        bar.set_data([left, right], [yB, yB])
        if over:
            spill.set_data([left, RC], [yB, yB])
        else:
            spill.set_data([], [])
        caps.set_data([left, right], [yB, yB])
        caps.set_markeredgecolor(col)
        txtB.set_color(col)
        txtB.set_text("$B_{%.2f}(2)=(%.2f,\\ %.2f)$" % (s, left, right))

        if over:
            txtV.set_text("伸回闭球：左端 $%.3f<1$" % left)
            txtV.set_color(VERM)
            txtZ.set_text("$z=%.2f$ 已在闭球内" % left)
        elif abs(left - RC) < 1e-9:
            txtV.set_text("临界：左端 $=1.000$，与闭球相切")
            txtV.set_color(VERM)
            txtZ.set_text("")
        else:
            txtV.set_text("左端 $%.3f>1$，整块在球外" % left)
            txtV.set_color(SKY)
            txtZ.set_text("")

        yv = XB - s
        dot.set_data([s], [yv])
        dot.set_markerfacecolor(VERM if over else BLUE)
        vln.set_data([s, s], [RC, yv])
        hln.set_data([0.0, s], [yv, yv])
        st = np.linspace(0.4, s, max(2, int(round(t * 200))))
        safe = st <= SCRIT
        if safe.any():
            trail_ok.set_data(st[safe], XB - st[safe])
        else:
            trail_ok.set_data([], [])
        if (~safe).any():
            xs_bad = np.concatenate(([SCRIT], st[~safe]))
            trail_bad.set_data(xs_bad, XB - xs_bad)
        else:
            trail_bad.set_data([], [])
        txtR.set_color(VERM if over else BLUE)
        txtR.set_text("$s=%.3f$   左端 $=%.3f$" % (s, yv))

    frames = []
    for i in range(nframes):
        render(i / (nframes - 1))
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=150, facecolor="white")
        buf.seek(0)
        frames.append(Image.open(buf).convert("RGB"))

    pal = frames[0].quantize(colors=64, method=Image.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.NONE) for f in frames]
    out = BASE + "b.gif"
    q[0].save(out, save_all=True, append_images=q[1:],
              duration=int(round(1000.0 / fps)), loop=0, optimize=True)
    plt.close(fig)
    return out, len(frames)


if __name__ == "__main__":
    p = make_static()
    print("static:", p, os.path.getsize(p))
    g, n = make_gif()
    print("gif:", g, os.path.getsize(g), "frames:", n)
