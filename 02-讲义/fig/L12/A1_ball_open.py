# -*- coding: utf-8 -*-
"""
A1  球是开集：内球贴住大球边界、不越出
静态总图（对象视角 + 参数视角，左右并排） + 联动动图（单画布双面板，共享 render(t)）

主张句（图注）：
    内球 $B_s(y)$ 的右缘 $s+d(x,y)$ 恰好等于 $r$，所以整颗小球贴住大球边界、不越出。
具体数字：r = 1, x = (0,0), y = (0.6,0) => d = 0.6, s = 0.4, 0.6 + 0.4 = 1
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from matplotlib.lines import Line2D
from matplotlib.animation import FuncAnimation, PillowWriter

plt.rcParams.update({
    "font.family": ["Microsoft YaHei"],
    "axes.unicode_minus": False,
    "mathtext.fontset": "dejavusans",
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
})

def _writable(d):
    try:
        p = os.path.join(d, ".write_probe")
        open(p, "w").close()
        os.remove(p)
        return True
    except OSError:
        return False


OUT = os.environ.get("FIG_OUT") or os.path.dirname(os.path.abspath(__file__))
if not _writable(OUT):
    import tempfile
    OUT = os.path.join(tempfile.gettempdir(), "figL12")
    os.makedirs(OUT, exist_ok=True)
    print("[warn] 脚本目录不可写（Low IL / no-write-up），产物落到：", OUT)

# ---- Okabe-Ito（色盲安全；黑白打印靠线型 + 数值标签区分）----
BLUE   = "#0072B2"   # r
VERM   = "#D55E00"   # s / 内球
SKY    = "#56B4E9"   # d
INK    = "#1A1A1A"
MUTE   = "#555555"
GUIDE  = "#9E9E9E"
BX = dict(boxstyle="round,pad=0.28", fc="white", ec="none", alpha=0.93)

R   = 1.0
D0  = 0.6
S0  = R - D0

CAPTION = ("内球 $B_s(y)$ 的右缘 $s+d(x,y)$ 恰好等于 $r$，"
           "所以整颗小球贴住大球边界、不越出。")


# ----------------------------------------------------------------------------- 版面
def lims_from_rect(fig, rect, x_left, y_center, y_span):
    """按 axes 的实际英寸宽高比算 xlim，使 1 单位横向 = 1 单位纵向（真圆）。"""
    _, _, w, h = rect
    W = w * fig.get_figwidth()
    H = h * fig.get_figheight()
    xs = y_span * W / H
    return (x_left, x_left + xs), (y_center - y_span / 2, y_center + y_span / 2)


# ----------------------------------------------------------------------------- 对象视角
def draw_geo(ax, lims, d, fs=12.5):
    s = R - d
    ax.cla()
    ax.set_axis_off()
    ax.set_xlim(*lims[0])
    ax.set_ylim(*lims[1])

    # 大球边界
    ax.add_patch(Circle((0, 0), R, fill=False, ec=BLUE, lw=3.2, zorder=4))
    # r = 1 处的参考线（= 公共切线）
    ax.plot([R, R], [-1.36, 1.36], ls=(0, (6, 5)), color=GUIDE, lw=1.7, zorder=2)
    # 从圆心出发的射线
    ax.annotate("", xy=(1.13, 0), xytext=(0.0, 0.0),
                arrowprops=dict(arrowstyle="-|>", color="#8C8C8C", lw=1.3,
                                shrinkA=0, shrinkB=0), zorder=1)
    # 一条半径（标注 r）
    ax.plot([0, -0.7071], [0, 0.7071], color="#333333", lw=1.9, zorder=3)
    ax.text(-0.90, 0.93, "半径 $r=1$", fontsize=fs, ha="center", va="center",
            bbox=BX, zorder=9)

    # 内球（圆心 y、半径 s）；s=0 时不画圆
    if s > 1e-3:
        ax.add_patch(Circle((d, 0), s, facecolor=(0.835, 0.369, 0.0, 0.13),
                            edgecolor=VERM, lw=3.2, ls=(0, (5, 3.2)), zorder=5))
    else:
        ax.plot([d], [0], "o", ms=9, color=VERM, zorder=5)

    # 三点
    ax.plot([0], [0], "o", ms=12, color=INK, zorder=8)
    ax.text(-0.10, -0.08, "$x$", fontsize=fs + 3, ha="right", va="top", zorder=9)
    ax.plot([d], [0], "o", ms=12, color=VERM, zorder=8)
    ax.text(d, 0.09, "$y$", fontsize=fs + 3, ha="center", va="bottom", zorder=9)
    ax.plot([R], [0], marker="o", ms=15, mfc="none", mec=INK, mew=2.2, zorder=10)

    # 右侧两条贴标注
    ax.text(1.05, 1.24, "参考线：$r=1$ 处", fontsize=fs - 0.5,
            ha="left", va="center", bbox=BX, zorder=9)
    ax.text(1.10, 0.52, "相切点\n内球右缘 $=1$", fontsize=fs - 0.5,
            ha="left", va="bottom", bbox=BX, zorder=9)
    ax.annotate("", xy=(1.015, 0.035), xytext=(1.13, 0.47),
                arrowprops=dict(arrowstyle="-", color=INK, lw=1.1,
                                shrinkA=0, shrinkB=0), zorder=9)


def draw_ruler(ax, xlim, d, fs=12.5):
    s = R - d
    ax.cla()
    ax.set_axis_off()
    ax.set_xlim(*xlim)
    ax.set_ylim(0.0, 3.42)

    ax.plot([R, R], [0.06, 2.95], ls=(0, (6, 5)), color=GUIDE, lw=1.7, zorder=2)

    rows = [
        (2.42, 0.0, R, BLUE, f"$r=1.00$"),
        (1.52, 0.0, d, SKY,  f"$d(x,y)={d:.2f}$"),
        (0.62, d,   R, VERM, f"$s={s:.2f}$"),
    ]
    for y, x0, x1, c, lab in rows:
        L = x1 - x0
        if L > 0.012:
            ax.add_patch(Rectangle((x0, y - 0.20), L, 0.40, facecolor=c,
                                   edgecolor="none", zorder=3))
        else:
            ax.plot([x0], [y], marker="|", ms=15, color=c, mew=3.5, zorder=3)
        ax.text(-0.09, y, lab, fontsize=fs, ha="right", va="center", zorder=6)

    # 首尾相接的算式
    ax.text(0.52, 3.18, f"$d(x,y)+s={d:.2f}+{s:.2f}={d + s:.2f}=r$",
            fontsize=fs + 1.0, ha="center", va="center", bbox=BX, zorder=9)


# ----------------------------------------------------------------------------- 参数视角
def draw_param(ax, d, fs=12.5):
    s = R - d
    ax.cla()
    ax.set_xlim(-0.06, 1.40)
    ax.set_ylim(-0.36, 1.28)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color("#8A8A8A")
    ax.set_xticks([0.0, 0.5, 1.0])
    ax.set_yticks([0.0, 0.5, 1.0])
    ax.tick_params(labelsize=fs - 0.5, colors="#444444")
    ax.grid(True, ls=(0, (2, 4)), color="#DFDFDF", lw=1.0, zorder=0)
    ax.set_axisbelow(True)

    dd = np.linspace(0.0, 1.0, 400)
    ax.plot(dd, R - dd, color=BLUE, lw=3.0, solid_capstyle="round", zorder=3)

    ax.plot([0], [R], "o", ms=11, color=BLUE, mec="white", mew=1.6, zorder=5)
    ax.plot([R], [0], "o", ms=11, color=BLUE, mec="white", mew=1.6, zorder=5)

    # 当前点 + 投影虚线
    ax.plot([d, d], [0, s], ls=(0, (4, 3)), color=VERM, lw=1.4, zorder=2)
    ax.plot([0, d], [s, s], ls=(0, (4, 3)), color=VERM, lw=1.4, zorder=2)
    ax.plot([d], [s], "o", ms=13, color=VERM, mec="white", mew=1.8, zorder=6)

    ax.set_xlabel("横轴：$d(x,y)$ —— $y$ 到圆心 $x$ 的距离（$0\\leq d<r$）",
                  fontsize=fs, color="#222")
    ax.set_ylabel("纵轴：$s=r-d(x,y)$ —— 内球半径", fontsize=fs, color="#222")

    ax.text(0.03, 1.17, "端点 $d=0$：同心，$s=r=1$", fontsize=fs - 0.5,
            ha="left", va="center", bbox=BX, zorder=9)
    ax.text(1.02, 0.06, "端点 $d\\to r$：\n$s\\to 0$，\n内球退化成一点",
            fontsize=fs - 0.5, ha="left", va="bottom", zorder=9)
    _lx, _ly, _ha = (d - 0.055, s + 0.10, "right") if d >= 0.35 else (d + 0.06, s - 0.22, "left")
    ax.text(_lx, _ly, f"$(d,s)=({d:.2f},{s:.2f})$",
            fontsize=fs - 0.5, ha=_ha, va="bottom", bbox=BX, zorder=9)
    ax.text(0.52, 0.62, "斜率 $=-1$", fontsize=fs - 0.5, color=MUTE,
            ha="left", va="bottom", rotation=-46, zorder=9,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))


# ----------------------------------------------------------------------------- 静态总图
def make_static():
    fig = plt.figure(figsize=(17.0, 11.0), dpi=100)

    # 标题条
    fig.add_artist(Rectangle((0, 0.885), 1, 0.115, transform=fig.transFigure,
                             facecolor="#F2F5F9", edgecolor="none", zorder=0))
    fig.add_artist(Line2D([0, 1], [0.885, 0.885], transform=fig.transFigure,
                          color="#D5DAE0", lw=1.6, zorder=1))
    fig.text(0.055, 0.980, "A1   球是开集：内球贴住大球边界、不越出",
             fontsize=23, weight="bold", va="top", color="#111111")
    fig.text(0.055, 0.938, CAPTION, fontsize=14.5, va="top", color="#1A1A1A")
    fig.text(0.055, 0.902,
             "取 $r=1$、$x=(0,0)$、$y=(0.6,\\,0)$ $\\Rightarrow$ "
             "$d(x,y)=0.6$、$s=r-d=0.4$：$0.6+0.4=1$。",
             fontsize=12.5, va="top", color=MUTE)

    rect_geo = (0.055, 0.252, 0.405, 0.586)
    rect_rul = (0.055, 0.072, 0.405, 0.150)
    rect_par = (0.553, 0.180, 0.415, 0.658)

    lims = lims_from_rect(fig, rect_geo, x_left=-1.15, y_center=0.0, y_span=2.72)

    ax_geo = fig.add_axes(rect_geo)
    draw_geo(ax_geo, lims, D0, fs=12.5)

    ax_rul = fig.add_axes(rect_rul)
    draw_ruler(ax_rul, lims[0], D0, fs=12.5)

    ax_par = fig.add_axes(rect_par)
    draw_param(ax_par, D0, fs=12.5)
    ax_par.set_title("参数视角：$d$ 每增大一点，$s$ 就减少同样多", fontsize=14.5,
                     pad=12, color="#111111")

    # 视角小标题 + 中缝分隔线
    fig.text(0.055, 0.860, "对象视角：$d$、$s$、$r$ 首尾相接在同一条射线上",
             fontsize=14, va="top", color="#333333")
    fig.text(0.553, 0.860, "", fontsize=14, va="top")
    fig.add_artist(Line2D([0.5065, 0.5065], [0.055, 0.878], transform=fig.transFigure,
                          color="#E0E4EA", lw=2.0, zorder=1))

    path = os.path.join(OUT, "A1_ball_open.png")
    fig.savefig(path, dpi=100)
    plt.close(fig)
    return path


# ----------------------------------------------------------------------------- 联动动图
def make_gif(nframes=64, fps=12):
    fig = plt.figure(figsize=(16.0, 9.0), dpi=100)
    fig.text(0.040, 0.965, "A1   球是开集：内球贴住大球边界、不越出",
             fontsize=20, weight="bold", va="top", color="#111111")
    fig.text(0.040, 0.916, CAPTION + "  （$d$ 从 $0$ 扫到 $0.95$）",
             fontsize=12.5, va="top", color="#1A1A1A")

    rect_geo = (0.040, 0.245, 0.415, 0.615)
    rect_rul = (0.040, 0.060, 0.415, 0.155)
    rect_par = (0.540, 0.130, 0.430, 0.720)

    lims = lims_from_rect(fig, rect_geo, x_left=-1.22, y_center=0.0, y_span=2.70)

    ax_geo = fig.add_axes(rect_geo)
    ax_rul = fig.add_axes(rect_rul)
    ax_par = fig.add_axes(rect_par)
    ax_par.set_title("参数视角：点沿直线 $s=1-d$ 走，$d+s$ 恒为 $1$",
                     fontsize=14, pad=10, color="#111111")

    def render(t):
        d = 0.95 * float(t)
        draw_geo(ax_geo, lims, d, fs=12.0)
        draw_ruler(ax_rul, lims[0], d, fs=11.5)
        draw_param(ax_par, d, fs=11.5)
        return []

    render(0.0)
    anim = FuncAnimation(fig, render, frames=np.linspace(0, 1, nframes),
                         interval=1000.0 / fps, blit=False)
    path = os.path.join(OUT, "A1_ball_open.gif")
    anim.save(path, writer=PillowWriter(fps=fps))
    plt.close(fig)
    return path


if __name__ == "__main__":
    p1 = make_static()
    print("static:", p1, os.path.getsize(p1))
    p2 = make_gif()
    print("gif:", p2, os.path.getsize(p2))
