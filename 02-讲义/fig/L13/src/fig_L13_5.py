# -*- coding: utf-8 -*-
r"""
fig_L13_5.py — 组 5：三角不等式收编 —— r = 1 + M 而不是 r = M

对应讲义 `实分析 18.100B/02-讲义/L13.md` 中
`note-compact-closed-bounded-template` 的半场二（紧集有界）。

产物：
  fig_L13_5a.png  静态总图（两视角左右并排 + 标题条 + 中缝分隔线）
  fig_L13_5b.gif  联动动图（单画布双面板，共享一个 render(M)）

数字（已验，直接取自讲义）：
  y1 = 0, y2 = 1.5, y3 = -1.5，三只 B_1(y_i)
  M = max_i d(y1, yi) = 1.5
  正确 r = 1 + M = 2.5，B_2.5(0) = (-2.5, 2.5) 吞住 B_1(1.5) = (0.5, 2.5)
  错误 r = M = 1.5：z = 2.4 in B_1(1.5)（|2.4-1.5| = 0.9 < 1）但 |2.4| = 2.4 > 1.5，出界

对任意 M 成立的见证点：z = M + 0.9。
  |z - y2| = 0.9 < 1   =>  z 在覆盖球的并里；
  |z| = M + 0.9 > M    =>  z 不在错误的 B_M(0) 里，短 0.9。
  M = 1.5 时恰好 z = 2.4，就是讲义上那个数。故 GIF 与静态总图共用同一套函数。

落盘约束：本机 Python 直接写 D 盘抛 PermissionError，故只写
C:\Users\27063\fig5\out\，再由 shell cp 搬到 D 盘。
"""

import subprocess
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

plt.rcParams["font.family"] = ["sans-serif"]
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["mathtext.fontset"] = "dejavusans"

# Okabe-Ito（色盲友好；不用红绿对立）
BLUE = "#0072B2"
ORANGE = "#E69F00"
GREEN = "#009E73"
PINK = "#CC79A7"
SKY = "#56B4E9"
VERM = "#D55E00"      # 只给「漏掉的那一点」用，且另有形状与文字区分
INK = "#1A1A1A"
MID = "#555555"
SOFT = "#8C8C8C"

OUT = Path(__file__).resolve().parent / "out"
FRAMES = Path(__file__).resolve().parent / "frames"

MCASE = 1.5           # 静态总图取的那个 M
GAP = 0.9             # 见证点高出 r=M 线的量（M=1.5 时 z = 2.4）


def fmt(v, nd=2):
    """去尾零：1.50 -> 1.5，2.00 -> 2。图上数值与讲义正文写法保持一致。"""
    t = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


LINE1 = ("三只半径 $1$ 的球，球心离 $y_1$ 最远 $1.5$（$d(y_2,y_3)=3$ 是三只球心的直径，不是 $M$），大球半径必须取 $r=1+1.5=2.5$；")
LINE2 = ("若照抄 $\\max$ 取 $r=1.5$，则 $z=2.4\\in B_1(1.5)$ 却 $|z|=2.4>1.5$ 出界。")


# ============================================================
# 左面板：视角 A —— 数轴上的三只 B_1(y_i) 被一只 B_{1+M}(0) 收编
# ============================================================
def draw_left(ax, M):
    ax.set_xlim(-4.45, 4.45)
    ax.set_ylim(-1.60, 2.76)
    ax.axis("off")

    # 数轴
    ax.annotate("", xy=(4.40, 0.0), xytext=(-4.40, 0.0),
                arrowprops=dict(arrowstyle="-|>", lw=1.4, color=MID,
                                mutation_scale=13, shrinkA=0, shrinkB=0),
                zorder=2)

    # 三条 lane：y2 在上、y1 居中、y3 在下（分开画，避免区间条互压）
    lanes = [(M, 1.22, BLUE, "2"),
             (0.0, 0.80, GREEN, "1"),
             (-M, 0.38, ORANGE, "3")]

    for yc, ly, col, sub in lanes:
        ax.plot([yc, yc], [0.05, ly - 0.055], color=col, lw=0.9,
                ls=(0, (3.2, 2.4)), alpha=0.55, zorder=1)
        ax.plot([yc - 1, yc + 1], [ly, ly], color=col, lw=7.5,
                solid_capstyle="butt", zorder=3)
        for xe in (yc - 1, yc + 1):
            ax.plot([xe, xe], [ly - 0.05, ly + 0.05], color=col, lw=1.6,
                    zorder=4)
        ax.plot([yc], [ly], "o", ms=5.5, color=col, mec="white", mew=0.9,
                zorder=5)
        ax.text(yc, ly + 0.115, f"$B_1(y_{{{sub}}})$", ha="center",
                va="bottom", fontsize=10.5, color=col)

    # 数轴刻度分两行，永远不错行：第一行 ±1 / 0（球半径的意义），第二行 ±M
    for xv, txt in [(-1.0, "-1"), (0.0, "0"), (1.0, "1")]:
        ax.plot([xv, xv], [-0.04, 0.04], color=MID, lw=1.1, zorder=3)
        ax.text(xv, -0.085, f"${txt}$", ha="center", va="top", fontsize=9.5,
                color=MID)

    # 大球 B_{1+M}(0)
    R = 1.0 + M
    ax.plot([-R, R], [1.93, 1.93], color=PINK, lw=3.6, solid_capstyle="butt",
            zorder=3)
    for xe in (-R, R):
        ax.plot([xe, xe], [1.84, 2.03], color=PINK, lw=2.0, zorder=4)
    ax.text(0.0, 2.07,
            f"$B_{{1+M}}(0)=({fmt(-R)},\\,{fmt(R)})$　一口吞下全部三只",
            ha="center", va="bottom", fontsize=11.5, color=PINK)

    # 参考竖线：B_1(y_2) 右缘 = 大球右端（三角不等式取等号处）
    ax.plot([R, R], [-0.03, 1.84], color=PINK, lw=1.0,
            ls=(0, (1.4, 2.2)), alpha=0.75, zorder=1)
    ax.text(R - 0.10, 1.72,
            f"${fmt(M)}+1={fmt(R)}$：$B_1(y_2)$ 的右缘（取等号）",
            ha="right", va="center", fontsize=9.6, color=PINK)
    ax.plot([R], [0.0], "v", ms=5.5, color=PINK, zorder=4)
    ax.text(R + 0.08, -0.10, f"${fmt(R)}$", ha="left", va="top",
            fontsize=9.5, color=PINK, fontweight="bold")

    # 标尺 M（上）与 r = 1 + M（下；+1 那截用粉色 = 大球同色）
    yM, yR = -0.62, -1.06
    ax.plot([0, M], [yM, yM], color=INK, lw=3.4, solid_capstyle="butt",
            zorder=3)
    for xe in (0, M):
        ax.plot([xe, xe], [yM - 0.06, yM + 0.06], color=INK, lw=1.3, zorder=4)
    ax.text(M / 2.0, yM + 0.10, f"$M=\\max_i d(y_1,y_i)={fmt(M)}$",
            ha="center", va="bottom", fontsize=10.5, color=INK)

    ax.plot([0, M], [yR, yR], color=SOFT, lw=4.8, solid_capstyle="butt",
            zorder=3)
    ax.plot([M, R], [yR, yR], color=PINK, lw=4.8, solid_capstyle="butt",
            zorder=3)
    for xe in (0, R):
        ax.plot([xe, xe], [yR - 0.06, yR + 0.06], color=INK, lw=1.3, zorder=4)
    ax.plot([M, M], [yR - 0.085, yR + 0.085], color=INK, lw=1.0,
            ls=(0, (2.5, 2.0)), zorder=4)
    ax.text((M + R) / 2.0, yR + 0.11, "$+1$", ha="center", va="bottom",
            fontsize=12.5, color=PINK, fontweight="bold")
    ax.text(R / 2.0, yR - 0.14, f"$r=1+M={fmt(R)}$", ha="center", va="top",
            fontsize=11.2, color=INK)

    ax.text(-4.36, -1.52,
            "两根标尺右端相差的那 $1$，就是覆盖球自己的半径",
            ha="left", va="center", fontsize=9.8, color=SOFT)



# ============================================================
# 右面板：视角 B —— 所需半径 r 与 M 的关系，两条直线
# ============================================================
def draw_right(ax, M, show_ref=False):
    ax.set_xlim(0.0, 3.20)
    ax.set_ylim(0.0, 3.78)
    ax.grid(True, ls=":", color="#E9E9E9", lw=1.0, zorder=0)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(MID)
    ax.tick_params(colors=MID, labelsize=9.5)
    ax.set_xlabel("$M=\\max_i d(y_1,y_i)$（离 $y_1$ 最远的球心距）",
                  fontsize=11, color=INK, labelpad=5)
    ax.set_ylabel("覆盖 $A$ 所需的球半径 $r$", fontsize=11, color=INK,
                  labelpad=5)
    ax.set_xticks([0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
    ax.set_yticks([0, 1, 2, 3])

    Ms = np.array([0.0, 3.4])
    ax.plot(Ms, Ms, color=ORANGE, lw=2.6, ls=(0, (5.5, 3.2)), zorder=3)
    ax.plot(Ms, Ms + 1.0, color=BLUE, lw=2.8, zorder=3)

    # 贴线标签：白底，放在两条线各自的空白带
    ax.text(0.10, 2.66, "$r=M+1$", ha="left", va="center",
            fontsize=11.5, color=BLUE)
    ax.text(0.10, 2.34, "（正确）", ha="left", va="center",
            fontsize=10.5, color=BLUE)
    ax.text(1.95, 0.70, "$r=M$（错误）", ha="left", va="center",
            fontsize=11.5, color=ORANGE,
            bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none"))

    # 当前 M 的竖虚线
    ax.plot([M, M], [0.0, 3.52], color=SOFT, lw=1.2, ls=(0, (4, 3)),
            zorder=2)
    ax.text(M + 0.05, 0.10, f"$M={fmt(M)}$", ha="left", va="bottom",
            fontsize=10.5, color=MID)

    # 纵差 = 1 的括号（同一条竖线上读出两条公式的差）
    xb = M - 0.115
    ax.annotate("", xy=(xb, M + 1.0), xytext=(xb, M),
                arrowprops=dict(arrowstyle="<|-|>", lw=1.5, color=INK,
                                shrinkA=0, shrinkB=0, mutation_scale=11),
                zorder=5)


    # 两条线上的取值
    ax.plot([M], [M + 1.0], "o", ms=9.0, mfc="none", mec=BLUE, mew=2.3,
            zorder=6)
    ax.plot([M], [M], "s", ms=7.2, mfc=ORANGE, mec="white", mew=0.9,
            zorder=6)

    # 见证点 z = M + 0.9：在覆盖球的并里，却在错误的 B_M(0) 外
    z = M + GAP
    ax.plot([M, M], [M, z], color=VERM, lw=1.2, ls=(0, (2.2, 2.0)),
            alpha=0.9, zorder=5)
    ax.plot([M], [z], "o", ms=8.0, color=VERM, mec="white", mew=1.0,
            zorder=7)
    ax.text(M + 0.095, z + 0.06, f"$z={fmt(z)}$", ha="left", va="center",
            fontsize=11.5, color=VERM)
    ax.text(M + 0.095, z - 0.32, f"高出 ${fmt(GAP, 1)}$", ha="left",
            va="center", fontsize=10.0, color=VERM)

    if show_ref:
        ax.plot([MCASE, MCASE], [0.0, 3.52], color=SOFT, lw=0.9,
                ls=(0, (2, 3)), alpha=0.65, zorder=1)


# ============================================================
# 总装配
# ============================================================
def build(M, *, title=True, figsize=(13.6, 7.4), dpi=150, show_ref=False):
    fig = plt.figure(figsize=figsize, dpi=dpi)
    fig.patch.set_facecolor("white")

    axL = fig.add_axes([0.030, 0.050, 0.442, 0.726])
    axR = fig.add_axes([0.587, 0.105, 0.383, 0.660])

    draw_left(axL, M)
    draw_right(axR, M, show_ref=show_ref)

    axL.set_title("视角 A　数轴：三只 $B_1(y_i)$ 被一只 $B_{1+M}(0)$ 全部吞下",
                  fontsize=12.5, color=INK, pad=8)
    axR.set_title("视角 B　同一 $M$ 下，$r=M+1$ 与 $r=M$ 的纵差恒为 $1$",
                  fontsize=12.5, color=INK, pad=8)

    if title:
        fig.add_artist(Rectangle((0.0, 0.866), 1.0, 0.134,
                                 transform=fig.transFigure,
                                 facecolor="#F3F5F7", edgecolor="none",
                                 zorder=-1))
        fig.text(0.5, 0.959, LINE1, ha="center", va="center", fontsize=17.5,
                 color=INK)
        fig.text(0.5, 0.905, LINE2, ha="center", va="center", fontsize=17.5,
                 color=INK)
        # 中缝分隔线
        fig.add_artist(Line2D([0.512, 0.512], [0.050, 0.845],
                              transform=fig.transFigure, color="#D5D5D5",
                              lw=1.4, zorder=0))

    return fig


def render_static(path_png: Path):
    fig = build(MCASE)
    fig.savefig(path_png, dpi=150, facecolor="white")
    plt.close(fig)
    return path_png


def render_frames(n_frames=100, m_lo=0.2, m_hi=2.5):
    FRAMES.mkdir(parents=True, exist_ok=True)
    for old in FRAMES.glob("f*.png"):
        old.unlink()
    for i in range(n_frames):
        u = i / (n_frames - 1)
        M = m_lo + (m_hi - m_lo) * u
        fig = build(M, figsize=(10.6, 5.83), dpi=150, show_ref=True)
        fig.savefig(FRAMES / f"f{i:03d}.png", dpi=150, facecolor="white")
        plt.close(fig)
    return n_frames


def build_gif(path_gif: Path, fps=25):
    ff = "/d/Octave-11.3.0/mingw64/bin/ffmpeg.exe"
    if not Path(ff).exists():
        ff = r"D:\Octave-11.3.0\mingw64\bin\ffmpeg.exe"
    vf = ("scale=940:-1:flags=lanczos,split[a][b];"
          "[a]palettegen=max_colors=64:stats_mode=diff[p];"
          "[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle")
    cmd = [ff, "-y", "-framerate", str(fps), "-i", str(FRAMES / "f%03d.png"),
           "-vf", vf, "-loop", "0", str(path_gif)]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL,
                   stderr=subprocess.STDOUT)
    return path_gif


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    png = render_static(OUT / "fig_L13_5a.png")
    print("PNG   ", png, png.stat().st_size, "bytes")
    n = render_frames()
    print("frames", n)
    gif = build_gif(OUT / "fig_L13_5b.gif")
    print("GIF   ", gif, gif.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
