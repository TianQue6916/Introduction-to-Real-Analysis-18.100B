# -*- coding: utf-8 -*-
"""组 4：帐篷序列 f_n 两两距离恒为 1 —— 无收敛趋势、无 Cauchy 子序列。

产出
  fig_L13_4a.png   静态双面板（视角 A 对象 / 视角 B 参数）
  fig_L13_4b.gif   联动动图（左帐篷逐只出现 <=> 右标记点逐只落下）

数学（照 L13 定义）：
  f_n(x) = 1                 , 0 <= x <= 1/(n+1)
         = 1 + n - n(n+1)x   , 1/(n+1) <= x <= 1/n
         = 0                 , otherwise
关键事实：m<n 时取 x = 1/(m+1)（它 >= 1/n），有 f_m(x)=1 而 f_n(x)=0，
故 sup_x |f_m - f_n| = 1 精确成立（两者值域都在 [0,1]）；同理 d(f_n,0) = 1。

用法：python fig_L13_4.py
（本机 Python 直写 D 盘抛 PermissionError，故先落 C 盘 out4/，再由外层 cp。）
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # 源码同目录的 common.py
sys.path.insert(1, r"C:\Users\27063\fig_L13")  # 开发机兜底

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch

import common
from common import BLUE, ORANGE, GREEN, PURPLE, SKY, INK, GREY

OUT = r"C:\Users\27063\fig_L13\out4"
os.makedirs(OUT, exist_ok=True)

DEEP = "#0072B2"      # n 小 -> 深蓝
LITE = "#56B4E9"      # n 大 -> 浅蓝
NS = 6                # 静态图叠画的帐篷数
NG = 12               # 动图到 n=12

# 两面板共用同一 ylim：y=1 左右严格等高，是"同一个 1"的视觉呼应
YLO, YHI = -0.02, 1.16
XT = [0.0, 0.25, 1.0 / 3.0, 0.5, 0.75, 1.0]
XL = ["$0$", "$1/4$", "$1/3$", "$1/2$", "$3/4$", "$1$"]

TITLE_1 = ("f_2 在 [0,1/3] 上取 1、f_3 在 [0,1/4] 上取 1；"
           "在 x=1/3 处 f_2(1/3)=1 而 f_3(1/3)=0，故 sup_x|f_2-f_3|=1；")
TITLE_2 = "20 只帐篷两两距离恒为 1，半径 1/2 的球至多装一只"

T_L = "视角 A：峰位 1/n → 0，但每个 x 上两只帐篷必有一只为 0"
# 平台上六只全取 1 这条信息放进面板标题的第二行，不另画箭头
T_L2 = "（斜坡依次右端 1, 1/2, 1/3, … 向 0 挤压；在 [0, 1/7] 上六只全取 1，彼此重合）"
T_R = "视角 B：距离恒为 1，与 n 无关 —— 零收敛趋势"

GIF_TITLE = "f_n 逐个出现、斜坡一路左移，但两两距离始终 = 1 —— 序列连 Cauchy 都不是"


# ------------------------------------------------------------------ 数学
def tent(x, n):
    """f_n(x)，向量化。"""
    x = np.asarray(x, dtype=float)
    y = np.zeros_like(x)
    a = 1.0 / (n + 1.0)
    b = 1.0 / n
    y[x <= a] = 1.0
    m = (x > a) & (x <= b)
    y[m] = 1.0 + n - n * (n + 1.0) * x[m]
    return y


def _rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], dtype=float)


def color_of(n, nmax):
    t = 0.0 if nmax <= 1 else (n - 1) / (nmax - 1.0)
    c = np.round(_rgb(DEEP) + (_rgb(LITE) - _rgb(DEEP)) * t)
    return "#%02X%02X%02X" % tuple(int(v) for v in c)


def self_check(verbose=True):
    """数值复核：全部重算，不采信 prompt 里的数。"""
    L = []
    v2 = float(tent(1.0 / 3.0, 2))
    v3 = float(tent(1.0 / 3.0, 3))
    L.append("f(1/3, 2) = %.17g" % v2)
    L.append("f(1/3, 3) = %.17g" % v3)
    assert abs(v2 - 1.0) < 1e-12, v2
    assert abs(v3 - 0.0) < 1e-12, v3

    g = np.linspace(0.0, 1.0, 400001)
    g = np.unique(np.concatenate([g, np.array([1.0 / k for k in range(1, 41)])]))

    pairs = [(1, 2), (2, 3), (1, 3), (1, 20), (3, 7), (5, 6), (12, 13),
             (10, 20), (2, 9), (4, 11), (6, 18), (2, 40), (19, 20), (1, 6)]
    worst = 0.0
    for m, n in pairs:
        d = float(np.max(np.abs(tent(g, m) - tent(g, n))))
        worst = max(worst, abs(d - 1.0))
        L.append("  sup|f_%-2d - f_%-2d| = %.15f" % (m, n, d))
        assert abs(d - 1.0) < 1e-9, (m, n, d)

    d0 = max(float(np.max(np.abs(tent(g, n)))) for n in range(1, 21))
    L.append("  max_{n=1..20} sup|f_n - 0| = %.15f" % d0)
    assert abs(d0 - 1.0) < 1e-12, d0
    L.append("  网格点数 %d；全部配对 |sup-1| 最大偏差 = %.2e" % (len(g), worst))
    txt = "\n".join(L)
    if verbose:
        print(txt)
    with open(os.path.join(OUT, "asserts.txt"), "w", encoding="utf-8") as f:
        f.write(txt + "\n")
    return txt


# -------------------------------------------------------------- 左面板
def left_frame(ax, fs=14):
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(YLO, YHI)
    ax.set_xticks(XT)
    ax.set_xticklabels(XL, fontsize=fs - 3)
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_yticklabels(["0", "0.5", "1"], fontsize=fs - 3)
    ax.set_xlabel("$x$", fontsize=fs, labelpad=5)
    ax.set_ylabel("$f_n(x)$", fontsize=fs)
    ax.grid(alpha=0.20, lw=0.8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


Y_CAP = 1.062        # 顶部标注条带中心（轴内，平台线 y=1 之上）


def left_caps(ax, fs=13.5):
    """顶部条带：1/n 虚线（只标 1 与 1/2；1/3 由 x 轴刻度标出）。"""
    for n in (1, 2, 3):
        x = 1.0 / n
        ax.plot([x, x], [0.0, Y_CAP - 0.035], color=GREY, lw=1.0,
                ls=(0, (2, 3)), alpha=0.55, zorder=1)
    ax.text(0.988, Y_CAP, "$1/n = 1$", ha="right", va="center",
            fontsize=fs - 1, color="#666666", zorder=10,
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none",
                      alpha=0.92))
    ax.text(0.516, Y_CAP, "$1/2$", ha="left", va="center", fontsize=fs - 1,
            color="#666666", zorder=10,
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none",
                      alpha=0.92))


def gap_arrow(ax, fs_top=14):
    """x=1/3 的落差双箭头：顶端标签 f_2(1/3)=1、底端标签 f_3(1/3)=0、
    中段「差 = 1」直接骑在箭头上（盒子打断线，居中无歧义）。"""
    xa = 1.0 / 3.0
    arr = FancyArrowPatch((xa, 0.0), (xa, 1.0), arrowstyle="<|-|>",
                          mutation_scale=27, lw=3.8, color=PURPLE,
                          zorder=12, shrinkA=0, shrinkB=0)
    ax.add_patch(arr)
    ax.text(xa, Y_CAP, "$f_2(1/3)=1$", ha="center", va="center",
            fontsize=fs_top, color=PURPLE, weight="bold", zorder=14,
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none",
                      alpha=0.94))
    ax.text(xa, 0.118, "$f_3(1/3)=0$", ha="center", va="center",
            fontsize=fs_top, color=PURPLE, weight="bold", zorder=14,
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none",
                      alpha=0.94))
    ax.text(xa, 0.50, "差 $=1$", ha="center", va="center",
            fontsize=fs_top + 0.5, color=PURPLE, weight="bold", zorder=15,
            bbox=dict(boxstyle="round,pad=0.26", fc="white", ec=PURPLE,
                      lw=1.2, alpha=0.98))
    return arr


def draw_curves(ax, ns_shown, nmax, f1_xy=(0.845, 0.560), fs=13.5):
    """按 n 从大到小画（深色压上层）；f_2..f_6 标签贴各自斜坡、纵向错开。

    f_1 标签摆在它自己那条长斜坡中点外侧：全图只有 f_1 的斜坡跨过 1/2，
    指认无歧义，也不占用顶部标注带。"""
    xs = np.linspace(0.0, 1.0, 6001)
    lines, labels = {}, {}
    for n in range(nmax, 0, -1):
        if n not in ns_shown:
            continue
        c = color_of(n, nmax)
        ln, = ax.plot(xs, tent(xs, n), color=c, lw=2.4,
                      solid_capstyle="round", zorder=4)
        lines[n] = ln
        if n == 1:
            xy = f1_xy
            labels[n] = ax.text(xy[0], xy[1], "$f_1$", ha="center",
                                va="center", fontsize=fs, color=c,
                                weight="bold", zorder=9,
                                bbox=dict(boxstyle="round,pad=0.15",
                                          fc="white", ec="none", alpha=0.92))
        else:
            yl = 0.800 - 0.104 * (n - 2)
            xl = (1.0 + n - yl) / (n * (n + 1.0))
            labels[n] = ax.text(xl, yl, "$f_{%d}$" % n, ha="center",
                                va="center", fontsize=fs, color=c,
                                weight="bold", zorder=9,
                                bbox=dict(boxstyle="round,pad=0.15",
                                          fc="white", ec="none", alpha=0.92))
    return lines, labels


# -------------------------------------------------------------- 右面板
def right_frame(ax, fs=14):
    ax.set_xlim(0.4, 20.6)
    ax.set_ylim(YLO, YHI)
    ax.set_xticks([1, 5, 10, 15, 20])
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_yticklabels(["0", "0.5", "1"], fontsize=fs - 3)
    ax.set_xlabel("$n$（帐篷下标）", fontsize=fs, labelpad=5)
    ax.set_ylabel("$d$（距离）", fontsize=fs)
    ax.grid(alpha=0.20, lw=0.8, axis="y")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def right_legend(ax, fs=12.5):
    """两条重合的事实：legend 摆出来，放在 0 与 ε 之间的空白里。"""
    h1 = Line2D([], [], color=BLUE, lw=2.4, marker="o", ms=6.5, mfc=BLUE,
                mec=BLUE, label="$d(f_n,\\,f_{n+1}) = 1$　相邻两项的距离")
    h2 = Line2D([], [], color="none", lw=0, marker="D", ms=12, mfc="none",
                mec=ORANGE, mew=2.0, label="$d(f_n,\\,0) = 1$　到零元的距离")
    leg = ax.legend(handles=[h1, h2], loc="lower left",
                    bbox_to_anchor=(0.008, 0.005), borderaxespad=0.0,
                    title="两条线完全重合（都落在 $y = 1$ 上）",
                    fontsize=fs, title_fontsize=fs, frameon=True,
                    framealpha=0.97, edgecolor="#c8c8c8", handlelength=2.6,
                    labelspacing=0.5)
    leg.get_frame().set_linewidth(0.9)
    leg._legend_box.align = "left"
    return leg


def right_eps(ax, annot=True, fs=13.5):
    """ε = 0.5 基准线 + 「没有任何 n 落进 ε」的判词 + 缝的定量标注。"""
    ax.axhline(0.5, color=GREY, lw=1.8, ls=(0, (6, 4)), zorder=2)
    ax.text(20.35, 0.535, "ε = 0.5", ha="right", va="bottom", fontsize=fs,
            color="#5a5a5a", weight="bold", zorder=6,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none",
                      alpha=0.9))
    if not annot:
        return
    ax.annotate("没有任何 n 能使 d 落进 ε —— 没有收敛趋势",
                xy=(6.4, 0.507), xytext=(0.9, 0.64), fontsize=fs,
                color="#222222", weight="bold", zorder=6,
                arrowprops=dict(arrowstyle="-|>", color="#8a8a8a", lw=1.4,
                                shrinkA=3, shrinkB=3,
                                connectionstyle="arc3,rad=0.12"))
    # 缝 = 1 - ε，把等式写出来
    arr = FancyArrowPatch((17.6, 0.5), (17.6, 1.0), arrowstyle="<|-|>",
                          mutation_scale=17, lw=2.0, color="#9a9a9a",
                          zorder=6)
    ax.add_patch(arr)
    ax.text(17.35, 0.75, "每点到 ε 的距离恒为 $1-\\varepsilon = 0.5$",
            ha="right", va="center", fontsize=fs - 1.5, color="#5f5f5f")


# --------------------------------------------------------------- 静态总图
def build_static():
    fig, axL, axR = common.new_dual("", figsize=(15.4, 7.6), dpi=150,
                                    topspace=0.225, wspace=0.155,
                                    left_title=T_L, right_title=T_R)
    fig.text(0.5, 0.985, TITLE_1, ha="center", va="top", fontsize=17.0,
             color=INK, weight="bold")
    fig.text(0.5, 0.941, TITLE_2, ha="center", va="top", fontsize=17.0,
             color=INK, weight="bold")
    common.seam(fig, x=0.507, y0=0.055, y1=0.772)

    # ---- 左：对象
    ax = axL
    left_frame(ax)
    left_caps(ax)
    draw_curves(ax, tuple(range(1, NS + 1)), NS)
    gap_arrow(ax)
    ax.set_title(T_L + "\n" + T_L2, fontsize=13.5, color=BLUE, pad=12,
                 loc="left", weight="bold")

    # ---- 右：参数
    ax = axR
    right_frame(ax)
    ns = np.arange(1, 21, dtype=float)
    ax.plot([0.4, 20.6], [1.0, 1.0], color=BLUE, lw=2.4, zorder=3)
    ax.plot(ns, np.ones(20), ls="none", marker="o", ms=6.5, mfc=BLUE,
            mec=BLUE, zorder=4)
    ax.plot(ns, np.ones(20), ls="none", marker="D", ms=13, mfc="none",
            mec=ORANGE, mew=2.1, zorder=5)
    right_eps(ax, annot=True)
    right_legend(ax)
    ax.set_title(T_R, fontsize=14.5, color=GREEN, pad=12, loc="left",
                 weight="bold")

    p = os.path.join(OUT, "fig_L13_4a.png")
    common.save_static(fig, p, dpi=150, max_kb=295)
    plt.close(fig)
    return p


# ------------------------------------------------------------------ 动图
FPS = 12
HOLD = 9          # 每个 n 停留帧数（12*9 = 108 帧 > 60）
# 末尾不留定帧：任何定帧都会产生"像素完全相同"的相邻帧对（末帧 alpha 已经是
# 1.0，再加一帧就是原样复制），ffmpeg / Pillow 会把它合并成一次长停留 ——
# 帧数指标虽然过了，动图却成了定格幻灯片。12*9 = 108 帧，每帧 83 ms，共 9 s。
TAIL = 0
TOTAL = HOLD * NG + TAIL


def k_of(step):
    """第 step 帧已经出现了几只帐篷。"""
    return int(min(step // HOLD + 1, NG))


def alpha_of(step):
    """最新那一只帐篷的 alpha：在它停留的 HOLD 帧里从 1/HOLD 升到 1。

    没有这一步的话，每个 n 状态的 HOLD 帧像素完全相同，ffmpeg / Pillow
    都会把它们合并成 12 帧定格幻灯片 —— 帧数指标过了，但动图不流畅。
    """
    if step >= HOLD * NG:
        return 1.0
    return (step % HOLD + 1.0) / HOLD


def build_gif():
    fig, axL, axR = common.new_dual("", figsize=(13.6, 6.9), dpi=110,
                                    topspace=0.215, wspace=0.165,
                                    left_title=T_L, right_title=T_R)
    fig.text(0.5, 0.985, GIF_TITLE, ha="center", va="top", fontsize=15.5,
             color=INK, weight="bold")
    common.seam(fig, x=0.507, y0=0.075, y1=0.782)

    # ---------- 左：一次建好 12 条线，靠 visible 开关（不 clear，轴不漂）
    ax = axL
    left_frame(ax, fs=13)
    left_caps(ax, fs=12.5)

    xs = np.linspace(0.0, 1.0, 6001)
    curves, tags = {}, {}
    for n in range(NG, 0, -1):
        c = color_of(n, NG)
        ln, = ax.plot(xs, tent(xs, n), color=c, lw=2.2,
                      solid_capstyle="round", zorder=4, visible=False)
        curves[n] = ln
        if n == 1:
            tags[n] = ax.text(0.845, 0.560, "$f_1$", ha="center",
                              va="center", fontsize=12.5, color=c,
                              weight="bold", zorder=9, visible=False,
                              bbox=dict(boxstyle="round,pad=0.14", fc="white",
                                        ec="none", alpha=0.92))
        elif n <= NS:              # n>6 的峰位太挤，不贴标签
            yl = 0.800 - 0.104 * (n - 2)
            xl = (1.0 + n - yl) / (n * (n + 1.0))
            tags[n] = ax.text(xl, yl, "$f_{%d}$" % n, ha="center",
                              va="center", fontsize=12.5, color=c,
                              weight="bold", zorder=9, visible=False,
                              bbox=dict(boxstyle="round,pad=0.14",
                                        fc="white", ec="none", alpha=0.92))
        else:
            tags[n] = None

    # 计数挂在面板标题第二行（轴外，不会压任何图元）
    cnt = ax.set_title("%s\n（已出现 1 只）" % T_L, fontsize=12.5,
                       color=BLUE, pad=10, loc="left", weight="bold")

    xa = 1.0 / 3.0
    arrow = FancyArrowPatch((xa, 0.0), (xa, 1.0), arrowstyle="<|-|>",
                            mutation_scale=25, lw=3.5, color=PURPLE,
                            zorder=12, shrinkA=0, shrinkB=0, visible=False)
    ax.add_patch(arrow)
    t_top = ax.text(xa, Y_CAP, "$f_2(1/3)=1$", ha="center",
                    va="center", fontsize=13, color=PURPLE, weight="bold",
                    zorder=14, visible=False,
                    bbox=dict(boxstyle="round,pad=0.16", fc="white",
                              ec="none", alpha=0.94))
    t_bot = ax.text(xa, 0.118, "$f_3(1/3)=0$", ha="center", va="center",
                    fontsize=13, color=PURPLE, weight="bold", zorder=14,
                    visible=False,
                    bbox=dict(boxstyle="round,pad=0.16", fc="white",
                              ec="none", alpha=0.94))
    t_mid = ax.text(xa, 0.50, "差 $=1$", ha="center", va="center",
                    fontsize=13.5, color=PURPLE, weight="bold", zorder=15,
                    visible=False,
                    bbox=dict(boxstyle="round,pad=0.24", fc="white",
                              ec=PURPLE, lw=1.1, alpha=0.98))

    # ---------- 右：同样预建 artist
    ax = axR
    right_frame(ax, fs=13)
    right_eps(ax, annot=False, fs=12.5)
    ax.set_title(T_R, fontsize=12.5, color=GREEN, pad=10, loc="left",
                 weight="bold")
    line, = ax.plot([0.4, 0.4], [1.0, 1.0], color=BLUE, lw=2.4, zorder=3)
    dots, = ax.plot([], [], ls="none", marker="o", ms=6.5, mfc=BLUE,
                    mec=BLUE, zorder=4)
    dias, = ax.plot([], [], ls="none", marker="D", ms=12.5, mfc="none",
                    mec=ORANGE, mew=2.0, zorder=5)
    hdr = ax.text(0.9, 1.09, "", ha="left", va="center", fontsize=12.5,
                  color=INK, weight="bold", zorder=7)
    note = ax.text(0.9, 0.66, "始终贴着 $y = 1$，没有收敛趋势", ha="left",
                   va="center", fontsize=12, color="#333333", weight="bold",
                   zorder=7)

    def render(k, a_new=1.0):
        for n in range(1, NG + 1):
            vis = n <= k
            curves[n].set_visible(vis)
            curves[n].set_alpha(a_new if n == k else 1.0)
            if tags[n] is not None:
                tags[n].set_visible(vis)
                tags[n].set_alpha(a_new if n == k else 1.0)
        show = k >= 3                       # f_2、f_3 都在了才有那个落差
        arrow.set_visible(show)
        t_top.set_visible(show)
        t_bot.set_visible(show)
        t_mid.set_visible(show)
        cnt.set_text("%s\n（已出现 %d 只）" % (T_L, k))
        m = np.arange(1, k + 1, dtype=float)
        line.set_data([0.4, k + 0.06], [1.0, 1.0])
        dots.set_data(m, np.ones(k))
        dias.set_data(m, np.ones(k))
        hdr.set_text("已落 %d 个点，全部在 $y = 1$ 上：不下降" % k)

    fdir = common.frame_dir("g4")
    for step in range(TOTAL):
        render(k_of(step), alpha_of(step))
        common.capture(fig, fdir, step)
    plt.close(fig)

    p = os.path.join(OUT, "fig_L13_4b.gif")
    gif_encode(fdir, p, fps=FPS, width=1240, max_kb=1900)
    return p


# --------------------------------------------------------------- GIF 编码
# 优先 ffmpeg：全局调色板 + diff_mode=rectangle 的区域帧差，
# 122 帧 1240 宽实测约 140 KB；common.make_gif 的 Pillow 路径同参数要约 3 MB
# （每帧独立调色板、没有跨帧差分压缩）。ffmpeg 缺失才退回 Pillow。
FFMPEG_CANDIDATES = (
    "D:/Octave-11.3.0/mingw64/bin/ffmpeg.exe",
)


def _find_ffmpeg():
    for c in (getattr(common, "FFMPEG", None),) + FFMPEG_CANDIDATES:
        if not c:
            continue
        w = c
        if w.startswith("/d/"):
            w = "D:/" + w[3:]
        elif w.startswith("/c/"):
            w = "C:/" + w[3:]
        if os.path.exists(w):
            return w
    import shutil as _sh
    return _sh.which("ffmpeg")


def gif_encode(fdir, outpath, fps=12, width=1240, max_kb=1900):
    """PNG 帧 -> GIF，带体积 / 帧数 / 宽度三重验收，不合格自动回退 Pillow。"""
    import glob as _glob
    import subprocess as _sp
    from PIL import Image as _Im

    files = sorted(_glob.glob(os.path.join(fdir, "f*.png")))
    assert len(files) > 60, "帧数 %d 不足 61" % len(files)

    ff = _find_ffmpeg()
    if ff:
        vf = ("scale=%d:-1:flags=lanczos,split[a][b];"
              "[a]palettegen=max_colors=200:stats_mode=diff[p];"
              "[b][p]paletteuse=dither=sierra2_4a:diff_mode=rectangle" % width)
        _sp.run([ff, "-y", "-loglevel", "error",
                 "-framerate", str(fps),
                 "-i", os.path.join(fdir, "f%03d.png"),
                 "-vf", vf, "-loop", "0", outpath], check=True)
        kb = os.path.getsize(outpath) / 1024.0
        im = _Im.open(outpath)
        nf, (w, h) = getattr(im, "n_frames", 1), im.size
        if kb <= max_kb and nf > 60 and w >= 1000:
            print("[GIF] %s  %d frames  %dx%d px  %.1f KB  (ffmpeg, %d fps)"
                  % (outpath, nf, w, h, kb, fps))
            return outpath
        print("[GIF] ffmpeg 不合格（%.0f KB / %d 帧 / %d px），回退 Pillow"
              % (kb, nf, w))

    common.make_gif(fdir, outpath, fps=fps, width=width, max_kb=max_kb)
    return outpath


if __name__ == "__main__":
    self_check()
    print("---")
    build_static()
    build_gif()
    print("done")
