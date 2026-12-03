# 霍尔效应：由本人实测数据画图 6–8（风格与典范的 Excel 图一致），数据与计算见 calc.py
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.interpolate import PchipInterpolator
from calc import IS, VH1, k1, b1, IM, VH2, k2, b2, X, B3

BLUE = "#4472C4"
plt.rcParams.update({
    "font.family": ["Arial", "Helvetica", "DejaVu Sans"], "font.size": 15,
    "axes.edgecolor": "#BFBFBF", "axes.linewidth": 1.0, "text.color": "#404040",
    "xtick.color": "#595959", "ytick.color": "#595959",
    "axes.labelcolor": "#595959", "xtick.major.size": 0, "ytick.major.size": 0,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.05, "savefig.dpi": 300,
})

def frame(ax):
    ax.tick_params(pad=7)
    ax.grid(True, color="#D9D9D9", lw=1.0); ax.set_axisbelow(True)
    for s in ("top", "right"): ax.spines[s].set_color("#D9D9D9")

def line_fig(x, y, k, b, xlim, xt, ylim, yt, xl, yl, eq, eqxy, name, fmt):
    fig, ax = plt.subplots(figsize=(6.6, 3.65))
    xs = np.array(xlim)
    ax.plot(x, k * x + b, color=BLUE, lw=2.2)
    ax.plot(x, y, "o", ms=9, color=BLUE)
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_xticks(xt); ax.set_yticks(yt)
    ax.xaxis.set_major_formatter(fmt[0]); ax.yaxis.set_major_formatter(fmt[1])
    ax.set_xlabel(xl); ax.set_ylabel(yl)
    ax.text(*eqxy, eq, fontsize=15)
    frame(ax); fig.savefig(f"figures/{name}"); plt.close(fig)

F2 = matplotlib.ticker.FormatStrFormatter("%.2f")
F1 = matplotlib.ticker.FormatStrFormatter("%.1f")
line_fig(IS, VH1, k1, b1, (0, 4), np.arange(0, 4.01, 0.5), (0, 8), np.arange(0, 8.01, 1),
         r"$I_\mathrm{S}$/mA", r"$V_\mathrm{H}$/mV",
         f"y = {k1:.4f}x + {b1:.4f}\n$R^2$ = {np.corrcoef(IS, VH1)[0,1]**2:.5f}",
         (0.25, 6.0), "fig06.png", (F2, F1))
line_fig(IM, VH2, k2, b2, (0, 0.6), np.arange(0, 0.601, 0.1), (0, 7), np.arange(0, 7.01, 1),
         r"$I_\mathrm{M}$/A", r"$V_\mathrm{H}$/mV",
         f"y = {k2:.4f}x + {b2:.4f}\n$R^2$ = {np.corrcoef(IM, VH2)[0,1]**2:.5f}",
         (0.03, 5.0), "fig07.png", (matplotlib.ticker.FormatStrFormatter("%.1f"), F1))

# 图 8：螺线管轴线上的磁场分布，PCHIP 平滑连线（不过冲）
o = np.argsort(X); xs = np.linspace(0, 220, 400)
fig, ax = plt.subplots(figsize=(6.6, 3.65))
ax.plot(xs, PchipInterpolator(X[o], B3[o] * 1e3)(xs), color=BLUE, lw=2.2)
ax.plot(X, B3 * 1e3, "o", ms=9, color=BLUE)
ax.set_xlim(-10, 240); ax.set_xticks(np.arange(0, 241, 20))
ax.set_ylim(0, 4.0); ax.set_yticks(np.arange(0, 4.01, 0.5))
ax.yaxis.set_major_formatter(F1)
ax.set_xlabel(r"$x$/mm"); ax.set_ylabel(r"$B$/mT")
frame(ax); fig.savefig("figures/fig08.png"); plt.close(fig)
print("figs ok")
