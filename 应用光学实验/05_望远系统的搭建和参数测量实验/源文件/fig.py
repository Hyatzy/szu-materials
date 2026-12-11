# 实验5 数据图：图 gamma.pdf（三组视觉放大率与理论值）。运行：python3 fig.py
# 数据与 calc.py 的 DATA 一致；换成本人数据时两处一起改。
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

gam = [-4.06, -3.90, -3.96]          # 本人软件给出的三组放大率
mean, theory = sum(gam) / 3, -4.0

fig, ax = plt.subplots(figsize=(3.9, 2.2))
x = [1, 2, 3]
ax.axhline(theory, color="0.35", lw=0.8, ls="--")
ax.axhline(mean, color="tab:red", lw=0.8)
ax.plot(x, gam, "o", color="tab:blue", ms=5)
ax.set_xlim(0.5, 4.3)
ax.set_ylim(-4.12, -3.86)
ax.set_xticks(x)
ax.set_xticklabels(["第一组", "第二组", "第三组"], fontproperties=song)
for xi, yv in zip(x, (4, 4, 2)):   # 第二行：两缝实际间距（数字用 Times 风格的 STIX）
    ax.text(xi, -0.2, rf"$y={yv}\,\mathrm{{mm}}$", transform=ax.get_xaxis_transform(), ha="center", va="top")
ax.set_ylabel("视觉放大率", fontproperties=song)
# 右侧空白处标注两条水平线：汉字用宋体，数值紧跟其后用 STIX
for yv, dy, va, name, num, c in ((theory, -0.004, "top", "理论值", r"$\Gamma=-4$", "0.25"), (mean, 0.004, "bottom", "平均值", r"$-3.973$", "tab:red")):
    ax.text(3.35, yv + dy, name, fontproperties=song, color=c, ha="left", va=va)
    ax.annotate(num, (3.35, yv + dy), xytext=(29, 0), textcoords="offset points", color=c, ha="left", va=va)
fig.tight_layout(pad=0.3)
fig.savefig("figures/gamma.pdf", metadata={"CreationDate": None})
print("figures/gamma.pdf")
