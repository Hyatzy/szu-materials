# 实验6 数据图：figures/data.pdf（左：三次调整的垂轴放大率；右：三次视觉放大率读数）。运行：python3 fig.py
# 数据与 calc.py 一致；换成本人数据时两处一起改。
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

WORD = "/Applications/Microsoft Word.app/Contents/Resources/DFonts/"
song = fm.FontProperties(fname=WORD + "Simsun.ttc", size=9)
for f in ("times.ttf", "timesi.ttf", "timesbd.ttf"):
    fm.fontManager.addfont(WORD + f)
plt.rcParams.update({"font.family": "Times New Roman", "mathtext.fontset": "stix", "font.size": 9,
                     "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6})

beta = [9.919, 9.969, 10.002]        # 三次调整后的垂轴放大率
gam = [100.76, 99.61, 99.61]        # 三次目镜读数对应的视觉放大率
g_th = 100.02                        # 理论视觉放大率 = 10 × 最终 β

fig, (a1, a2) = plt.subplots(1, 2, figsize=(5.6, 2.2))
x = [1, 2, 3]
# 左：β 逼近 10，灰带为 ±1%
a1.axhspan(9.9, 10.1, color="0.88", lw=0)
a1.axhline(10, color="0.35", lw=0.8, ls="--")
a1.plot(x, beta, "o-", color="tab:blue", ms=4.5, lw=0.8)
a1.set_xlim(0.6, 3.4); a1.set_ylim(9.84, 10.16)
a1.set_xticks(x); a1.set_xticklabels(["第一次", "第二次", "第三次"], fontproperties=song)
a1.set_ylabel("垂轴放大率", fontproperties=song)
def label(ax, x, y, parts, color, va, ha="left"):
    # 汉字用宋体、数字用 Times New Roman，按文字宽度依次接排
    fig.canvas.draw()
    r = fig.canvas.get_renderer(); off = 0.0
    items = []
    for txt, cjk in parts:
        t = ax.annotate(txt, (x, y), xytext=(off, 0), textcoords="offset points", color=color, va=va, ha="left",
                        fontproperties=song if cjk else None)
        off += t.get_window_extent(r).width * 72 / fig.dpi + 1.5
        items.append(t)
    if ha == "right":
        for t in items: t.set_position((t.xyann[0] - off, 0))
label(a1, 0.68, 10.105, [("标称值", 1), ("10", 0), ("及", 1), ("±1%", 0), ("范围", 1)], "0.25", "bottom")
for xi, b in zip(x, beta):
    a1.annotate(f"{b:.3f}", (xi, b), xytext=(0, -11), textcoords="offset points", ha="center", va="top", fontsize=8)
# 右：Γ 三次读数
a2.axhline(g_th, color="0.35", lw=0.8, ls="--")
a2.axhline(sum(gam) / 3, color="tab:red", lw=0.8)
a2.plot(x, gam, "o", color="tab:blue", ms=4.5)
a2.set_xlim(0.6, 3.4); a2.set_ylim(99.0, 101.5)
a2.set_xticks(x); a2.set_xticklabels(["第一次", "第二次", "第三次"], fontproperties=song)
a2.set_ylabel("视觉放大率", fontproperties=song)
label(a2, 3.35, g_th + 0.08, [("理论值", 1), ("100.02", 0)], "0.25", "bottom", ha="right")
label(a2, 0.68, sum(gam) / 3 - 0.08, [("平均值", 1), ("99.99", 0)], "tab:red", "top")
fig.tight_layout(pad=0.3, w_pad=1.5)
fig.savefig("figures/data.pdf", metadata={"CreationDate": None})
print("figures/data.pdf")
