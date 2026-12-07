# -*- coding: utf-8 -*-
"""
A2  三角不等式：绕道比直路长，但都短于半径 r
静态总图（对象视角 + 参数视角，左右并排） + 联动动图（单画布双面板，共享 render(t)）

主张句（图注）：
    从 $z$ 经 $y$ 到 $x$ 的折线长 $d(z,y)+d(y,x)$ 严格小于 $r$，
    而直线 $d(z,x)$ 比它更短，所以 $z$ 一定落在球内。

具体数字：x=(0,0), y=(2,0), z=(1.5,1.5), r=6.5
    d(z,y)=sqrt(2.5) = 1.58, d(y,x)=2  => 折线 3.58 < 6.5 = r
    d(z,x)=sqrt(4.5) = 2.12 < 3.58
动图里 z 沿半径 |x-z| = 2.12 的圆转一圈：
    折线的最大值 = d(y,x) + (|xz| + d(y,x)) = 2 + 4.12 = 6.12 < 6.5 = r
    所以整圈都在球内，主张句在每一帧都成立（r=4 时这一条不成立，会自相矛盾）。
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
BLUE  = "#0072B2"    # 大球边界 / r 水平线
VERM  = "#D55E00"    # 绕道
GREEN = "#009E73"    # 直路
INK   = "#1A1A1A"
MUTE  = "#555555"
GUIDE = "#9E9E9E"
BX = dict(boxstyle="round,pad=0.26", fc="white", ec="none", alpha=0.94)

RB = 6.5                              # 大球半径（必须 > 6.1213，见模块 docstring）
XD = np.array([0.0, 0.0])
YD = np.array([2.0, 0.0])
Z0 = np.array([1.5, 1.5])
RHO = float(np.hypot(*Z0))            # 2.1213 = |x-z|
DETOUR_MAX = 2.0 + RHO + 2.0          # 6.1213

CAPTION = ("从 $z$ 经 $y$ 到 $x$ 的折线长 $d(z,y)+d(y,x)$ 严格小于 $r$，"
           "而直线 $d(z,x)$ 比它更短，所以 $z$ 一定落在球内。")


def lens(z):
    """(d(z,y), d(y,x)=2 固定, d(z,x))"""
    return (float(np.hypot(*(z - YD))), 2.0, float(np.hypot(*(z - XD))))


def lims_from_rect(fig, rect, x_left, y_center, y_span):
    _, _, w, h = rect
    W = w * fig.get_figwidth()
    H = h * fig.get_figheight()
    xs = y_span * W / H
    return (x_left, x_left + xs), (y_center - y_span / 2, y_center + y_span / 2)


def detour(th_deg, rho=RHO):
    """z = rho*(cos t, sin t) 时 d(z,y) + d(y,x)。"""
    return 2.0 + np.sqrt(rho * rho + 4.0 - 4.0 * rho * np.cos(np.deg2rad(th_deg)))


# ----------------------------------------------------------------------------- 对象视角
def draw_geo(ax, lims, z, fs=12.5, show_ball_label=True):
    ax.cla()
    ax.set_axis_off()
    ax.set_xlim(*lims[0])
    ax.set_ylim(*lims[1])

    # 大球边界 + z 的轨迹圆
    ax.add_patch(Circle((0, 0), RB, fill=False, ec=BLUE, lw=3.0, zorder=3))
    ax.add_patch(Circle((0, 0), RHO, fill=False, ec=GUIDE, lw=1.3,
                        ls=(0, (3, 4)), zorder=2))
    # 半径：从 x 沿 +x 指向球面，末端画刻度
    ax.plot([0, RB], [0, 0], color="#C8C8C8", lw=1.5, zorder=1)
    ax.plot([RB], [0], marker="|", ms=12, color="#8C8C8C", mew=2.0, zorder=4)
    ax.text(RB * 0.66, -0.30, f"$r={RB:.1f}$（半径）", fontsize=fs - 0.5,
            ha="left", va="top", color=MUTE, bbox=BX, zorder=9)

    if show_ball_label:
        ax.text(-RB * 0.72, RB * 0.78, f"大球 $B_r(x)$，$r={RB:.1f}$",
                fontsize=fs, ha="center", va="center", bbox=BX, zorder=9)
        # 空环不是留白：它正是「余量」
        ax.text(-RB * 0.60, -RB * 0.60,
                f"$z$ 的轨迹圆：半径 $2.12$\n"
                f"最坏情况 $d(z,y)+d(y,x)=6.12$\n"
                f"仍小于 $r={RB:.1f}$，余量 $0.38$",
                fontsize=fs - 1.0, ha="left", va="center", color=MUTE,
                bbox=BX, zorder=9)

    # 两条路：绕道（橙虚线）、直路（绿实线）
    ax.plot([z[0], YD[0]], [z[1], YD[1]], color=VERM, lw=2.8,
            ls=(0, (6, 3)), zorder=6)
    ax.plot([YD[0], XD[0]], [YD[1], XD[1]], color=VERM, lw=2.8,
            ls=(0, (6, 3)), zorder=6)
    ax.plot([z[0], XD[0]], [z[1], XD[1]], color=GREEN, lw=2.8, zorder=7)

    # 三点 + 名字（z 的标签总是甩向远离圆心的一侧，不会钻进圆内压住别的标注）
    _zup = 1.0 if z[1] >= -1e-9 else -1.0
    _zoff = (0.0, 15.0 * _zup)
    _zva = "bottom" if _zup > 0 else "top"
    for p, lab, off, ha, va, c in (
            (XD, "$x$", (-13, -9), "right", "top", INK),
            (YD, "$y$", (10, -12), "left", "top", VERM),
            (z,  "$z$", _zoff, "center", _zva, GREEN)):
        ax.plot([p[0]], [p[1]], "o", ms=12, color=c, zorder=8)
        ax.annotate(lab, (p[0], p[1]), xytext=off, textcoords="offset points",
                    fontsize=fs + 3, ha=ha, va=va, zorder=10,
                    bbox=dict(boxstyle="round,pad=0.14", fc="white",
                              ec="none", alpha=0.85))

    dzy, dyx, dzx = lens(z)

    # 三条长度用「固定锚点 + 细引线」标注：锚点不随 z 动，动图里不抖、永不互压。
    _lead = dict(arrowstyle="-", color="#B0B0B0", lw=0.9, shrinkA=1, shrinkB=2)
    ax.annotate(f"$d(z,x)\\approx {dzx:.2f}$", xy=(z + XD) / 2.0,
                xytext=(-RHO - 1.05, 2.55), textcoords="data",
                fontsize=fs, ha="right", va="center", bbox=BX, zorder=11,
                arrowprops=_lead)
    ax.annotate(f"$d(z,y)\\approx {dzy:.2f}$", xy=(z + YD) / 2.0,
                xytext=(RHO + 0.95, 2.55), textcoords="data",
                fontsize=fs, ha="left", va="center", bbox=BX, zorder=11,
                arrowprops=_lead)
    ax.annotate(f"$d(y,x)={dyx:.2f}$", xy=(YD + XD) / 2.0,
                xytext=(1.35, -2.15), textcoords="data",
                fontsize=fs, ha="left", va="center", bbox=BX, zorder=11,
                arrowprops=_lead)


# ----------------------------------------------------------------------------- 标尺（对象视角下半）
def draw_ruler(ax, xlim, z, fs=12.5):
    dzy, dyx, dzx = lens(z)
    tot = dzy + dyx
    ax.cla()
    ax.set_axis_off()
    ax.set_xlim(*xlim)
    ax.set_ylim(0.0, 3.35)

    # 参考线画在 r 处：三条标尺的右端在这条竖直线上读出
    ax.plot([RB, RB], [0.10, 2.72], ls=(0, (6, 5)), color=GUIDE, lw=1.7, zorder=2)
    rows = [
        (2.30, RB, BLUE, "$r$", f"$={RB:.2f}$"),
        (1.42, tot, VERM, "$d(z,y)+d(y,x)$", f"$\\approx {tot:.2f}$"),
        (0.54, dzx, GREEN, "$d(z,x)$", f"$\\approx {dzx:.2f}$"),
    ]
    for y, x1, c, lab, val in rows:
        ax.add_patch(Rectangle((0.0, y - 0.19), x1, 0.38, facecolor=c,
                               edgecolor="none", alpha=0.85, zorder=3))
        ax.text(-0.10, y, lab, fontsize=fs, ha="right", va="center", zorder=6)
        ax.text(x1 + 0.10, y, val, fontsize=fs, ha="left", va="center",
                bbox=BX, zorder=6)

    _cx = (xlim[0] + xlim[1]) / 2.0
    ax.text(_cx, 3.06,
            rf"$d(z,x)={dzx:.2f}\leq d(z,y)+d(y,x)\approx {tot:.2f}<r={RB:.1f}$",
            fontsize=fs + 0.2, ha="center", va="center", bbox=BX, zorder=9)


# ----------------------------------------------------------------------------- 参数视角
def draw_param(ax, th_deg, fs=12.5, live=False):
    ax.cla()
    if live:
        ax.set_xlim(-6, 366)
        ax.set_xticks([0, 90, 180, 270, 360])
    else:
        ax.set_xlim(-190, 190)
        ax.set_xticks([-180, -90, 0, 90, 180])
    ax.set_ylim(1.55, 7.05)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color("#8A8A8A")
    ax.tick_params(labelsize=fs - 0.5, colors="#444444")
    ax.grid(True, ls=(0, (2, 4)), color="#E2E2E2", lw=1.0, zorder=0)
    ax.set_axisbelow(True)

    # 动图横轴画到 394°，因为 z 要扫到 380°（θ=0 的取等点落在途中）
    th = np.linspace(0, 394 if live else 360, 985) if live else np.linspace(-180, 180, 901)
    hi = detour(th)
    seen = (th <= th_deg) if live else np.ones(th.shape, bool)

    # 直路基准（水平）＋ r 水平线
    ax.axhline(RHO, color=GREEN, lw=3.0, zorder=4)
    ax.axhline(RB, color=BLUE, lw=2.0, ls=(0, (7, 3, 2, 3)), zorder=3)
    ax.text(8 if live else -176, RB + 0.13, f"$r={RB:.1f}$（两条都在它下方）",
            fontsize=fs - 1.5, color=BLUE, ha="left", va="bottom", bbox=BX, zorder=9)

    # 绕道曲线：底图淡、扫过部分实
    ax.plot(th, hi, color=VERM, lw=1.4, alpha=0.30, ls=(0, (4, 3)), zorder=2)
    if seen.sum() > 1:
        ax.plot(th[seen], hi[seen], color=VERM, lw=3.0, ls=(0, (6, 3)), zorder=5)
        ax.fill_between(th[seen], RHO, hi[seen], color=VERM, alpha=0.13, zorder=1)

    cur = float(detour(th_deg))
    ax.plot([th_deg], [RHO], "o", ms=9, color=GREEN, mec="white", mew=1.5, zorder=7)
    ax.plot([th_deg], [cur], "o", ms=9, color=VERM, mec="white", mew=1.5, zorder=7)
    if live:
        ax.plot([th_deg, th_deg], [RHO, cur], color="#777777", lw=1.1,
                ls=(0, (2, 3)), zorder=6)
        ax.text(10, 6.72, f"当前 折线 $-$ 直路 $={cur - RHO:.2f}$  （$\\geq 0$）",
                fontsize=fs - 1.0, color=MUTE, ha="left", va="center",
                bbox=BX, zorder=9)
        ax.set_xlabel("横轴：$z$ 绕 $x$ 转的角度 $\\theta$（度）", fontsize=fs,
                      color="#222")
        ax.set_ylabel("纵轴：长度", fontsize=fs, color="#222")
        ax.set_title("参数视角：直路不变，绕道只在 $\\theta=0$ 触到它、始终低于 $r$",
                     fontsize=13.5, pad=10, color="#111111")
        return

    # 静态图：标注图中的 z（θ=45°）
    ax.plot([45, 45], [RHO, float(detour(45))], color="#777777", lw=1.1,
            ls=(0, (2, 3)), zorder=6)
    ax.plot([45], [float(detour(45))], "o", ms=9, color=VERM,
            mec="white", mew=1.5, zorder=7)
    ax.annotate("$\\theta=45^\\circ$：图中 $z$ 的位置\n"
                "直路 $2.12$，绕道 $3.58$",
                (45, float(detour(45))), xytext=(16, 16), textcoords="offset points",
                fontsize=fs - 0.5, ha="left", va="bottom", bbox=BX, zorder=9)

    # 取等点 θ=0
    ax.plot([0], [RHO], "o", ms=11, mfc="none", mec=INK, mew=2.0, zorder=8)
    ax.annotate("$\\theta=0$：折线被拉直，取等",
                (0, RHO), xytext=(46, -26), textcoords="offset points",
                fontsize=fs - 0.5, ha="left", va="top", bbox=BX, zorder=9,
                arrowprops=dict(arrowstyle="-", color=INK, lw=1.0,
                                shrinkA=2, shrinkB=4))

    # 永远上方的差
    th_a = -120.0
    ax.annotate("", xy=(th_a, float(detour(th_a))), xytext=(th_a, RHO),
                arrowprops=dict(arrowstyle="<|-|>", color=MUTE, lw=1.4,
                                shrinkA=0, shrinkB=0), zorder=8)
    ax.text(th_a - 9, (RHO + float(detour(th_a))) / 2.0,
            "差 $\\geq 0$\n（$y$ 不在 $z$–$x$\n线段上就 $>0$）",
            fontsize=fs - 1.0, ha="right", va="center", bbox=BX, zorder=9)

    ax.set_xlabel("横轴：$z$ 绕 $x$ 转的角度 $\\theta$（度）", fontsize=fs, color="#222")
    ax.set_ylabel("纵轴：长度", fontsize=fs, color="#222")
    ax.text(-176, RHO - 0.14, "直路固定 $=2.12$", fontsize=fs - 1.5, color=GREEN,
            ha="left", va="top", bbox=BX, zorder=9)


# ----------------------------------------------------------------------------- 静态总图
def make_static():
    fig = plt.figure(figsize=(17.0, 11.0), dpi=100)

    fig.add_artist(Rectangle((0, 0.885), 1, 0.115, transform=fig.transFigure,
                             facecolor="#F2F5F9", edgecolor="none", zorder=0))
    fig.add_artist(Line2D([0, 1], [0.885, 0.885], transform=fig.transFigure,
                          color="#D5DAE0", lw=1.6, zorder=1))
    fig.text(0.055, 0.980, "A2   三角不等式：绕道比直路长，但都短于半径",
             fontsize=23, weight="bold", va="top", color="#111111")
    fig.text(0.055, 0.938, CAPTION, fontsize=14.5, va="top", color="#1A1A1A")
    fig.text(0.055, 0.902,
             f"取 $r={RB:.1f}$、$x=(0,0)$、$y=(2,\\,0)$、$z=(1.5,\\,1.5)$："
             "$d(z,y)\\approx1.58$、$d(y,x)=2$ $\\Rightarrow$ 折线 $\\approx3.58<r$；"
             "直路 $d(z,x)\\approx2.12$ 更短。",
             fontsize=12.5, va="top", color=MUTE)

    rect_geo = (0.045, 0.170, 0.425, 0.668)
    rect_rul = (0.045, 0.062, 0.425, 0.098)
    rect_par = (0.545, 0.170, 0.425, 0.668)

    lims = lims_from_rect(fig, rect_geo, x_left=-7.15, y_center=0.0, y_span=14.3)

    ax_geo = fig.add_axes(rect_geo)
    draw_geo(ax_geo, lims, Z0, fs=12.5)
    ax_rul = fig.add_axes(rect_rul)
    draw_ruler(ax_rul, (-2.55, 7.05), Z0, fs=12.0)

    ax_par = fig.add_axes(rect_par)
    draw_param(ax_par, 45.0, fs=12.0)

    fig.text(0.045, 0.864,
             "对象视角：直路 $z\\to x$ 与绕道 $z\\to y\\to x$ 的三段长度",
             fontsize=14, va="top", color="#333333")
    fig.text(0.545, 0.864,
             "参数视角：$z$ 绕 $x$ 转一圈，绕道曲线始终夹在直路与 $r$ 之间",
             fontsize=14, va="top", color="#333333")
    fig.add_artist(Line2D([0.512, 0.512], [0.055, 0.880], transform=fig.transFigure,
                          color="#E0E4EA", lw=2.0, zorder=1))

    path = os.path.join(OUT, "A2_triangle.png")
    fig.savefig(path, dpi=100)
    plt.close(fig)
    return path


# ----------------------------------------------------------------------------- 联动动图
def make_gif(nframes=72, fps=12):
    fig = plt.figure(figsize=(16.0, 9.0), dpi=100)
    fig.text(0.040, 0.962, "A2   三角不等式：绕道比直路长，但都短于半径",
             fontsize=20, weight="bold", va="top", color="#111111")
    fig.text(0.040, 0.912, CAPTION, fontsize=12.0, va="top", color="#1A1A1A")
    fig.text(0.040, 0.882,
             "$z$ 沿半径 $2.12$ 的圆绕 $x$ 转一整圈（$\\theta:0^\\circ\\to360^\\circ$）："
             "绕道最大 $6.12$，仍小于 $r=6.5$；$\\theta=0$ 那一帧取等",
             fontsize=11.5, va="top", color=MUTE)

    rect_geo = (0.035, 0.150, 0.405, 0.685)
    rect_rul = (0.035, 0.045, 0.405, 0.098)
    rect_par = (0.520, 0.135, 0.455, 0.690)

    lims = lims_from_rect(fig, rect_geo, x_left=-7.15, y_center=0.0, y_span=14.3)

    ax_geo = fig.add_axes(rect_geo)
    ax_rul = fig.add_axes(rect_rul)
    ax_par = fig.add_axes(rect_par)

    def render(t):
        th = 360.0 * float(t)
        z = RHO * np.array([np.cos(np.deg2rad(th)), np.sin(np.deg2rad(th))])
        draw_geo(ax_geo, lims, z, fs=11.5, show_ball_label=False)
        draw_ruler(ax_rul, (-2.55, 7.05), z, fs=11.0)
        draw_param(ax_par, th, fs=11.0, live=True)
        return []

    render(0.0)
    anim = FuncAnimation(fig, render, frames=np.linspace(0, 1, nframes),
                         interval=1000.0 / fps, blit=False)
    path = os.path.join(OUT, "A2_triangle.gif")
    anim.save(path, writer=PillowWriter(fps=fps))
    plt.close(fig)
    return path


if __name__ == "__main__":
    p1 = make_static()
    print("static:", p1, os.path.getsize(p1))
    p2 = make_gif()
    print("gif:", p2, os.path.getsize(p2))
    print("detour max =", DETOUR_MAX, "< r =", RB)
