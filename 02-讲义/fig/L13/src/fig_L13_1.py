# -*- coding: utf-8 -*-
"""
fig_L13_1 —— 有限交取 min 的临界：为什么是「最小那只」说了算

主张句（图注）：
    半径 r 从 0.30 抬到 0.31，球 B_r(0.3) 的左端从 0.00 移到 −0.01，
    越出 O2 = (0,2) 的左边界 0。

产物（同一目录，由 FIG_OUT 指定）：
    fig_L13_1a.png   静态总图（① 对象视角 || ② 参数视角）
    fig_L13_1b.gif   联动动图（单画布双面板，共享一个 render(t)）

数据（已单独验算）：
    O1 = (−1, 1)、O2 = (0, 2)、O3 = (−0.4, 0.6)、p = 0.3
    r1 = 0.7（受 O1 右界 1 限）、r2 = 0.3（受 O2 左界 0 限）、r3 = 0.3（受 O3 右界 0.6 限）
    min = 0.3 → B_0.3(0.3) = (0.0, 0.6) ⊂ O2 ✓
    r = 0.31    → B_0.31(0.3) = (−0.01, 0.61) 越界 ✗
    算术平均 (0.7+0.3+0.3)/3 = 0.4333 > 0.3

字体说明：Microsoft YaHei 不含 Unicode 下标（U+2081..）与 ⊂ / ✓，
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
BASE = os.path.join(OUTDIR, "fig_L13_1")

# ---- 色盲安全调色板（Okabe-Ito）---------------------------------------------
BLUE = "#0072B2"    # O1
ORANGE = "#E69F00"  # O2 —— 说了算的那一只
GREEN = "#009E73"   # O3
VERM = "#D55E00"    # 临界 / 越界（唯一强调色）
SKY = "#56B4E9"     # 球
GREY = "#5A5A5A"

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
O1 = (-1.0, 1.0)
O2 = (0.0, 2.0)
O3 = (-0.4, 0.6)
P = 0.3
R1, R2, R3 = 0.7, 0.3, 0.3
RMIN = min(R1, R2, R3)          # 0.3 = 临界 r*
CRIT = RMIN
AVE = (R1 + R2 + R3) / 3.0      # 0.43333…


def open_interval(ax, a, b, y, color, lw=9.0, ms=11.0):
    """开口括号式开区间：粗线段 + 两端白色空心点。"""
    ax.plot([a, b], [y, y], color=color, lw=lw, solid_capstyle="butt", zorder=3)
    ax.plot([a, b], [y, y], "o", ms=ms, mfc="white", mec=color, mew=2.4,
            zorder=4)


def make_static():
    fig = plt.figure(figsize=(12.0, 7.0), dpi=150)
    gs = fig.add_gridspec(1, 2, left=0.048, right=0.972, top=0.770,
                          bottom=0.115, wspace=0.155, width_ratios=[1.24, 1.0])
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    # ------------------------------ 标题条 ------------------------------
    fig.text(0.5, 0.963,
             "有限交取 min：r 抬过 0.30，球就顶出 $O_2$ 的左界",
             ha="center", va="center", fontsize=18.5, fontweight="bold")
    fig.text(0.5, 0.918,
             "半径 $r$ 从 0.30 抬到 0.31，球 $B_r(0.3)$ 的左端从 0.00 移到 $-0.01$，"
             "越出 $O_2=(0,2)$ 的左边界 0。",
             ha="center", va="center", fontsize=10.8, color="#3A3A3A")
    fig.add_artist(Line2D([0.034, 0.976], [0.886, 0.886], color="#E2E2E2",
                          lw=1.8, transform=fig.transFigure))
    xm = (axL.get_position().x1 + axR.get_position().x0) / 2.0
    fig.add_artist(Line2D([xm, xm], [0.088, 0.870], color="#E2E2E2", lw=1.6,
                          transform=fig.transFigure))

    # ========================= ① 对象视角 =========================
    axL.set_xlim(-1.46, 2.34)
    axL.set_ylim(-2.80, 4.50)
    axL.axis("off")
    axL.set_title("① 对象视角：三个开区间各给一只球，取最短的那只",
                  fontsize=12.8, pad=9, color="#1A1A1A")

    yO1, yO2, yO3 = 3.60, 2.70, 1.80
    open_interval(axL, *O1, yO1, BLUE, lw=8.5, ms=10.5)
    open_interval(axL, *O2, yO2, ORANGE, lw=8.5, ms=10.5)
    open_interval(axL, *O3, yO3, GREEN, lw=8.5, ms=10.5)

    axL.text(O1[0] - 0.08, yO1, "$O_1$", ha="right", va="center", fontsize=13,
             color=BLUE, fontweight="bold")
    axL.text(O2[1] + 0.08, yO2, "$O_2$", ha="left", va="center", fontsize=13,
             color=ORANGE, fontweight="bold")
    axL.text(O3[0] - 0.08, yO3, "$O_3$", ha="right", va="center", fontsize=13,
             color=GREEN, fontweight="bold")
    axL.text(O1[0] + 0.02, yO1 + 0.28, "$(-1,\\,1)$", ha="left", va="bottom",
             fontsize=10, color=BLUE)
    axL.text(O2[0] + 0.06, yO2 + 0.28, "$(0,\\,2)$", ha="left", va="bottom",
             fontsize=10, color=ORANGE)
    axL.text(O3[0] + 0.02, yO3 + 0.28, "$(-0.4,\\,0.6)$", ha="left", va="bottom",
             fontsize=10, color=GREEN)

    # p 的竖直参考线
    axL.plot([P, P], [-2.36, 4.22], color=GREY, ls=(0, (4, 3)), lw=1.1,
             alpha=0.55, zorder=1)
    axL.plot([P], [4.10], "o", ms=7.5, mfc=GREY, mec="white", mew=1.5, zorder=6)
    axL.text(P + 0.06, 4.10, "$p=0.3$", ha="left", va="center", fontsize=10.6,
             color=GREY, bbox=BOX, zorder=7)

    axL.text(-1.42, 1.46, "$r_i$ = 从 $p$ 到 $O_i$ 最近边界的距离",
             ha="left", va="center", fontsize=9.8, color=GREY, zorder=6)

    # ---- 三条半径标尺：从 p 量到「球刚好贴住的那条边」----
    rows = [
        (1.04, O1[1], R1, BLUE, "$r_1=0.7$", yO1),
        (0.30, O2[0], R2, ORANGE, "$r_2=0.3$", yO2),
        (-0.44, O3[1], R3, GREEN, "$r_3=0.3$", yO3),
    ]
    for y, xe, r, col, lab, yO in rows:
        # 端点竖直虚线：把标尺端点接到它决定的那条区间行
        axL.plot([xe, xe], [y + 0.10, yO - 0.13], color=col, ls=":", lw=1.1,
                 alpha=0.55, zorder=2)
        axL.annotate("", xy=(xe, y), xytext=(P, y),
                     arrowprops=dict(arrowstyle="<->", color=col, lw=2.0,
                                     shrinkA=0.5, shrinkB=0.5), zorder=4)
        for xv in (P, xe):
            axL.plot([xv, xv], [y - 0.12, y + 0.12], color=col, lw=1.4, zorder=5)
        axL.text((P + xe) / 2.0, y + 0.16, lab, ha="center", va="bottom",
                 fontsize=10.4, color=col, bbox=BOX, zorder=7,
                 fontweight="bold")

    # 高亮「说了算的是 O₂」
    axL.annotate("说了算的是 $O_2$：它给的最小",
                 xy=(0.06, 0.22), xytext=(-1.42, -0.80),
                 ha="left", va="center", fontsize=10.4, color=ORANGE,
                 fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.30", fc="#FFF6E0", ec=ORANGE,
                           lw=1.3),
                 arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.6,
                                 connectionstyle="arc3,rad=-0.20"), zorder=8)

    # ---- 球（取最小半径 0.3 的那只）----
    yB = -1.68
    axL.plot([0.0, 0.0], [yB - 0.46, yO2 - 0.12], color=VERM, ls="--", lw=1.5,
             alpha=0.85, zorder=2)
    axL.plot([0.0, 0.6], [yB, yB], color=SKY, lw=16, solid_capstyle="butt",
             zorder=3, alpha=0.85)
    axL.plot([0.0, 0.6], [yB, yB], "o", ms=12.5, mfc="white", mec=SKY,
             mew=2.8, zorder=4)
    axL.text(0.30, yB + 0.30, "$B_{0.3}(0.3)=(0.0,\\,0.6)$  整块落在 $O_2$ 内",
             ha="center", va="bottom", fontsize=10.2, color=SKY, bbox=BOX,
             zorder=6)
    axL.text(0.02, yB - 0.60, "左端 0.00 = $O_2$ 的左界 0：正好贴住",
             ha="left", va="top", fontsize=9.6, color=VERM, bbox=BOX, zorder=6)
    axL.text(0.02, yB - 1.06, "$r$ 再大 0.01：左端 $-0.01<0$，掉出 $O_2$",
             ha="left", va="top", fontsize=9.8, color=VERM, bbox=BOX, zorder=6)

    # ========================= ② 参数视角 =========================
    axR.set_xlim(0.0, 0.50)
    axR.set_ylim(-0.245, 0.415)

    rr = np.linspace(0.0, 0.50, 601)
    axR.add_patch(Rectangle((CRIT, -0.245), 0.50 - CRIT, 0.66, fc=VERM,
                            alpha=0.10, ec="none", zorder=0))
    axR.axvline(CRIT, color=VERM, ls="--", lw=1.4, alpha=0.85, zorder=2)
    axR.axhline(0.0, color=VERM, lw=1.8, alpha=0.9, zorder=3)
    axR.plot(rr, P - rr, color=BLUE, lw=2.6, zorder=4, solid_capstyle="round")
    axR.plot([CRIT], [0.0], "o", ms=9.5, mfc="white", mec=VERM, mew=2.6,
             zorder=6)

    axR.text(0.010, 0.030, "$y=0$：$O_2$ 的左界", ha="left", va="bottom",
             fontsize=9.6, color=VERM, bbox=BOX, zorder=7)
    axR.text(0.028, 0.340, "球左端 $=p-r=0.3-r$", ha="left", va="center",
             fontsize=10, color=BLUE, bbox=BOX, zorder=7)
    axR.annotate("临界 $r^*=0.3$\n左端恰好到 0", xy=(CRIT, 0.0),
                 xytext=(0.105, -0.140), ha="left", va="top", fontsize=9.6,
                 color=VERM, bbox=BOX, zorder=8,
                 arrowprops=dict(arrowstyle="->", color=VERM, lw=1.3,
                                 connectionstyle="arc3,rad=0.22"))
    axR.text(0.402, 0.278, "越界区", ha="center", va="center",
             fontsize=10.0, color=VERM, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=VERM,
                       lw=1.2, alpha=0.95), zorder=8)
    axR.text(0.402, 0.205, "左端 $<0$", ha="center", va="center",
             fontsize=9.6, color=VERM, zorder=8)

    for rv, col, lab, dy in ((0.31, VERM, "$r=0.31\\to-0.01$", 0.026),
                             (0.15, BLUE, "$r=0.15\\to 0.15$", 0.026)):
        axR.plot([rv], [P - rv], "o", ms=7.0, color=col, mec="white", mew=1.4,
                 zorder=7)
        axR.text(rv + 0.010, P - rv + dy, lab, ha="left", va="bottom",
                 fontsize=9.2, color=col, zorder=8)

    axR.set_xlabel("球半径 $r$", fontsize=11.4, labelpad=6)
    axR.set_ylabel("球的左端  $p-r$", fontsize=11.4, labelpad=7)
    axR.tick_params(labelsize=9.8)
    axR.grid(True, color="#EFEFEF", lw=0.9, zorder=0)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.set_title("② 参数视角：左端 $p-r$ 何时压破 0", fontsize=12.8, pad=9)

    fig.text(0.5, 0.032,
             "取 min 而不是平均值：平均 $(0.7+0.3+0.3)/3=0.433>0.3$，"
             "照平均值取的球早就越界；min 只是保证三条约同时成立的下限——每只 $r_i$ 都是某个合法半径，不一定是最大的那个。",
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
                          bottom=0.078, wspace=0.150, width_ratios=[1.24, 1.0])
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    fig.text(0.5, 0.953, "$r$ 从 0.15 抬到 0.45：越过 0.30 那一刻，球顶出 $O_2$",
             ha="center", va="center", fontsize=17.5, fontweight="bold")
    fig.add_artist(Line2D([0.034, 0.976], [0.903, 0.903], color="#E2E2E2",
                          lw=1.8, transform=fig.transFigure))
    xm = (axL.get_position().x1 + axR.get_position().x0) / 2.0
    fig.add_artist(Line2D([xm, xm], [0.070, 0.889], color="#E2E2E2", lw=1.6,
                          transform=fig.transFigure))

    # ---------------- 左面板（静态骨架）----------------
    axL.set_xlim(-1.46, 2.34)
    axL.set_ylim(-2.42, 4.10)
    axL.axis("off")
    axL.set_title("① 三个开区间 + 随 $r$ 变宽的球", fontsize=12.6, pad=8)

    yO1, yO2, yO3 = 3.52, 2.68, 1.84
    open_interval(axL, *O1, yO1, BLUE, lw=8.0, ms=10.0)
    open_interval(axL, *O2, yO2, ORANGE, lw=8.0, ms=10.0)
    open_interval(axL, *O3, yO3, GREEN, lw=8.0, ms=10.0)
    axL.text(O1[0] - 0.08, yO1, "$O_1$", ha="right", va="center", fontsize=12.5,
             color=BLUE, fontweight="bold")
    axL.text(O2[1] + 0.08, yO2, "$O_2$", ha="left", va="center", fontsize=12.5,
             color=ORANGE, fontweight="bold")
    axL.text(O3[0] - 0.08, yO3, "$O_3$", ha="right", va="center", fontsize=12.5,
             color=GREEN, fontweight="bold")

    axL.plot([P, P], [-2.10, 4.02], color=GREY, ls=(0, (4, 3)), lw=1.1,
             alpha=0.55, zorder=1)
    axL.plot([P], [3.92], "o", ms=7, mfc=GREY, mec="white", mew=1.4, zorder=6)
    axL.text(P + 0.06, 3.92, "$p=0.3$", ha="left", va="center", fontsize=10,
             color=GREY, bbox=BOX, zorder=7)

    for y, xe, col, lab in ((1.10, O1[1], BLUE, "$r_1=0.7$"),
                            (0.42, O2[0], ORANGE, "$r_2=0.3$"),
                            (-0.26, O3[1], GREEN, "$r_3=0.3$")):
        axL.annotate("", xy=(xe, y), xytext=(P, y),
                     arrowprops=dict(arrowstyle="<->", color=col, lw=1.9,
                                     shrinkA=0.5, shrinkB=0.5), zorder=4)
        axL.text((P + xe) / 2.0, y + 0.14, lab, ha="center", va="bottom",
                 fontsize=10, color=col, bbox=BOX, zorder=7,
                 fontweight="bold")

    # 动态：球
    yB = -1.42
    axL.plot([0.0, 0.0], [yB - 0.48, yO2 - 0.12], color=VERM, ls="--", lw=1.5,
             alpha=0.85, zorder=2)
    axL.text(0.04, yB - 0.40, "$O_2$ 左界 0", ha="left", va="top", fontsize=9.2,
             color=VERM, zorder=6)
    bar, = axL.plot([], [], lw=16, color=SKY, solid_capstyle="butt", zorder=3,
                    alpha=0.85)
    spill, = axL.plot([], [], lw=16, color=VERM, solid_capstyle="butt",
                      zorder=3, alpha=0.95)   # 只盖住越出 O2 的那一截
    caps, = axL.plot([], [], "o", ms=12.5, mfc="white", mew=2.8, zorder=4)
    txtB = axL.text(0.30, yB + 0.30, "", ha="center", va="bottom", fontsize=10,
                    bbox=BOX, zorder=6)
    txtV = axL.text(0.30, yB - 0.88, "", ha="center", va="top", fontsize=10.6,
                    fontweight="bold", bbox=BOX, zorder=8)

    # ---------------- 右面板（静态骨架）----------------
    axR.set_xlim(0.0, 0.50)
    axR.set_ylim(-0.245, 0.415)
    rr = np.linspace(0.0, 0.50, 601)
    axR.add_patch(Rectangle((CRIT, -0.245), 0.50 - CRIT, 0.66, fc=VERM,
                            alpha=0.10, ec="none", zorder=0))
    axR.axvline(CRIT, color=VERM, ls="--", lw=1.4, alpha=0.85, zorder=2)
    axR.axhline(0.0, color=VERM, lw=1.8, alpha=0.9, zorder=3)
    axR.plot(rr, P - rr, color=BLUE, lw=2.6, zorder=4)
    axR.text(0.010, 0.030, "$y=0$：$O_2$ 的左界", ha="left", va="bottom",
             fontsize=9.4, color=VERM, bbox=BOX, zorder=7)
    axR.text(0.028, 0.340, "左端 $=0.3-r$", ha="left", va="center",
             fontsize=9.8, color=BLUE, bbox=BOX, zorder=7)
    axR.text(0.302, -0.215, "$r^*=0.3$", ha="left", va="bottom", fontsize=9.6,
             color=VERM, fontweight="bold", zorder=7)

    dot, = axR.plot([], [], "o", ms=11, mec="white", mew=2.0, zorder=8)
    vln, = axR.plot([], [], ls=":", lw=1.4, color=GREY, zorder=5)
    hln, = axR.plot([], [], ls=":", lw=1.4, color=GREY, zorder=5)
    trail_ok, = axR.plot([], [], lw=3.4, color=BLUE, solid_capstyle="round",
                         zorder=6)
    trail_bad, = axR.plot([], [], lw=3.4, color=VERM, solid_capstyle="round",
                          zorder=6)
    txtR = axR.text(0.012, 0.388, "", ha="left", va="center", fontsize=10,
                    bbox=BOX, zorder=9)

    axR.set_xlabel("球半径 $r$", fontsize=11.2, labelpad=6)
    axR.set_ylabel("球的左端  $p-r$", fontsize=11.2, labelpad=6)
    axR.tick_params(labelsize=9.6)
    axR.grid(True, color="#EFEFEF", lw=0.9, zorder=0)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.set_title("② 左端 $p-r$ 随 $r$ 下降，穿越 $y=0$", fontsize=12.6, pad=8)

    def render(t):
        t = max(0.0, min(1.0, float(t)))
        r = 0.15 + 0.30 * t
        left, right = P - r, P + r
        over = left < 0.0
        bar.set_data([left, right], [yB, yB])
        if over:
            spill.set_data([left, 0.0], [yB, yB])
        else:
            spill.set_data([], [])
        caps.set_data([left, right], [yB, yB])
        caps.set_markeredgecolor(VERM if over else SKY)
        col = VERM if over else SKY
        txtB.set_color(col)
        txtB.set_text("$B_{%.2f}(0.3)=(%.2f,\\ %.2f)$" % (r, left, right))

        if over:
            txtV.set_text("越出 $O_2$ 左界：左端 $%.3f<0$" % left)
            txtV.set_color(VERM)
        elif abs(left) < 1e-9:
            txtV.set_text("临界：左端 $=0.000$，正好贴住")
            txtV.set_color(VERM)
        else:
            txtV.set_text("左端 $%.3f>0$，仍在 $O_2$ 内" % left)
            txtV.set_color(SKY)

        yv = P - r
        dot.set_data([r], [yv])
        dot.set_markerfacecolor(VERM if over else BLUE)
        vln.set_data([r, r], [0.0, yv])
        hln.set_data([0.0, r], [yv, yv])
        # 走过的轨迹分两段上色：r<=r* 蓝、r>r* 红，颜色只标记越界部分
        rt = np.linspace(0.15, r, max(2, int(round(t * 200))))
        safe = rt <= CRIT
        if safe.any():
            trail_ok.set_data(rt[safe], P - rt[safe])
        else:
            trail_ok.set_data([], [])
        if (~safe).any():
            xs_bad = np.concatenate(([CRIT], rt[~safe]))
            trail_bad.set_data(xs_bad, P - xs_bad)
        else:
            trail_bad.set_data([], [])
        txtR.set_color(VERM if over else BLUE)
        txtR.set_text("$r=%.3f$   左端 $=%+.3f$" % (r, yv))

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
