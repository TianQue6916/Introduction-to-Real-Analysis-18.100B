# -*- coding: utf-8 -*-
"""fig_L13 共用出图 helper：双面板静态总图 + 逐帧 GIF。

只做基础设施（字体 / 调色板 / 标题条 / 中缝 / 存盘 / GIF 合成），不含任何数学内容。
"""
import os
import glob
import shutil
import subprocess

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib import font_manager

# ---------------- 字体 ----------------
_FONT = "Microsoft YaHei"
_names = {f.name for f in font_manager.fontManager.ttflist}
assert _FONT in _names, f"missing font {_FONT}"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": [_FONT, "DejaVu Sans"],
    "axes.unicode_minus": False,          # 负号用 ASCII hyphen，避免方框
    "mathtext.fontset": "dejavusans",      # 数学符号走 DejaVu，中文走 YaHei
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "axes.edgecolor": "#333333",
    "axes.labelcolor": "#1a1a1a",
    "xtick.color": "#333333",
    "ytick.color": "#333333",
    "axes.titlesize": 15,
    "axes.labelsize": 13,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11,
    "legend.fontsize": 11,
    "lines.linewidth": 2.0,
    "figure.dpi": 150,
})

# ---------------- Okabe-Ito（色盲友好，不用红绿对立） ----------------
BLUE = "#0072B2"
ORANGE = "#E69F00"
GREEN = "#009E73"
PURPLE = "#CC79A7"
SKY = "#56B4E9"
OKABE = [BLUE, ORANGE, GREEN, PURPLE, SKY]
INK = "#1a1a1a"
GREY = "#8a8a8a"

FFMPEG = "/d/Octave-11.3.0/mingw64/bin/ffmpeg.exe"


def new_dual(title, figsize=(15.4, 7.6), dpi=150, topspace=0.155,
             left_title=None, right_title=None, wspace=0.20):
    """双面板总图。返回 (fig, axL, axR)。标题条 + 中缝分隔线已画好。"""
    fig = plt.figure(figsize=figsize, dpi=dpi)
    gs = fig.add_gridspec(1, 2, left=0.055, right=0.978, bottom=0.085,
                          top=1.0 - topspace, wspace=wspace)
    axL = fig.add_subplot(gs[0, 0])
    axR = fig.add_subplot(gs[0, 1])

    # 标题条（主张句）
    fig.text(0.5, 0.975, title, ha="center", va="top",
             fontsize=18.5, color=INK, weight="bold")
    # 标题条下的分隔细线
    fig.add_artist(Line2D([0.035, 0.965], [0.905, 0.905],
                          color="#d8d8d8", lw=1.4,
                          transform=fig.transFigure))
    if left_title:
        axL.set_title(left_title, fontsize=14, color=BLUE, pad=12,
                      loc="left", weight="bold")
    if right_title:
        axR.set_title(right_title, fontsize=14, color=GREEN, pad=12,
                      loc="left", weight="bold")
    return fig, axL, axR


def seam(fig, x=0.508, y0=0.06, y1=0.885):
    """中缝分隔线（figure 坐标）。"""
    fig.add_artist(Line2D([x, x], [y0, y1], color="#dcdcdc", lw=1.6,
                          transform=fig.transFigure))


def save_static(fig, outpath, dpi=150, max_kb=300):
    """存 PNG 并回报 尺寸 / 字节；超限则降 dpi 重存。"""
    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    for d in (dpi, 140, 130, 120):
        fig.savefig(outpath, dpi=d, facecolor="white")
        kb = os.path.getsize(outpath) / 1024.0
        if kb <= max_kb:
            break
    from PIL import Image
    w, h = Image.open(outpath).size
    print(f"[PNG] {outpath}  {w}x{h}px  {os.path.getsize(outpath)/1024:.1f} KB  dpi={d}")
    return outpath


def frame_dir(name):
    d = os.path.join(os.path.expanduser("~"), "fig_L13", "_frames_" + name)
    if os.path.isdir(d):
        shutil.rmtree(d)
    os.makedirs(d)
    return d


def capture(fig, fdir, i):
    fig.savefig(os.path.join(fdir, f"f{i:03d}.png"), dpi=110, facecolor="white")


def _gif_try(files, outpath, fps, width, colors, fast):
    from PIL import Image
    imgs = []
    for f in files:
        im = Image.open(f).convert("RGB")
        if im.width != width:
            im = im.resize((width, round(im.height * width / im.width)),
                           Image.LANCZOS)
        imgs.append(im)
    pal = []
    for i, im in enumerate(imgs):
        if colors:
            q = im.quantize(colors=colors, method=Image.MEDIANCUT,
                            dither=Image.NONE).convert("P")
        else:                                   # 帧内贪心自适应（质量最高）
            q = im.convert("P", palette=Image.ADAPTIVE, colors=256)
        pal.append(q)
    kw = dict(save_all=True, append_images=pal[1:],
              duration=int(1000 / fps), loop=0, optimize=True, disposal=2)
    if fast:
        kw["interlace"] = False
    pal[0].save(outpath, **kw)
    return os.path.getsize(outpath) / 1024.0, pal[0].width, pal[0].height


def make_gif(fdir, outpath, fps=12, width=1240, max_kb=1900, title=None):
    """PNG 帧 -> GIF。超体积上限时自动降 width / 降色数重试。

    质量档位顺序：(1240,256 自适应) -> (1240,128) -> (1100,96) -> (960,64)
    """
    from PIL import Image
    files = sorted(glob.glob(os.path.join(fdir, "f*.png")))
    assert len(files) > 60, f"帧数 {len(files)} 不足 61"
    ladder = [(width, None), (width, 128), (int(width * 0.89), 96),
              (int(width * 0.78), 64), (int(width * 0.66), 48)]
    kb = w = h = None
    for wdt, col in ladder:
        kb, w, h = _gif_try(files, outpath, fps, wdt, col, fast=True)
        if kb <= max_kb:
            break
    print(f"[GIF] {outpath}  {len(files)} frames  {w}x{h}px  {kb:.1f} KB "
          f"(cap {max_kb} KB, colors={col}, {fps} fps)")
    assert kb <= max_kb, f"GIF {kb:.0f} KB 超上限 {max_kb} KB"
    return outpath
