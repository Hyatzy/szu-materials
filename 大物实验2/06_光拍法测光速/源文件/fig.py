# 生成图1（光拍的形成）与图2（光拍波对应的光强）
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "STIXGeneral",
    "mathtext.fontset": "stix",
    "font.size": 9,
    "axes.linewidth": 0.6,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02,
})

t = np.linspace(0, 2.5, 8000)
w1, w2 = 2 * np.pi * 25, 2 * np.pi * 26
E1, E2 = np.cos(w1 * t), np.cos(w2 * t)

fig, ax = plt.subplots(figsize=(4.6, 2.35))
ax.plot(t, E1, color="0.25", lw=0.5)
ax.plot(t, E2, color="#1f4e9c", lw=0.5)
ax.plot(t, E1 + E2, color="#c00000", lw=0.9)
ax.axhline(0, color="0.55", lw=0.4)
ax.set_xlim(0, 2.5)
ax.set_ylim(-2.45, 2.45)
ax.set_xlabel(r"$t$")
ax.set_ylabel(r"$E$")
ax.set_xticks([0, 0.5, 1.0, 1.5, 2.0, 2.5])
ax.set_yticks([-2, 0, 2])
ax.legend([r"$E_1$", r"$E_2$", r"$E_{\mathrm{s}}=E_1+E_2$"],
          loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3,
          frameon=False, fontsize=8, handlelength=1.6, columnspacing=2.2,
          handletextpad=0.4, borderaxespad=0.1)
fig.savefig("figures/fig01.pdf")
plt.close(fig)

fig, ax = plt.subplots(figsize=(4.6, 2.0))
ax.plot(t, 1 + np.cos(2 * np.pi * t), color="#1f4e9c", lw=0.6)
ax.axhline(0, color="0.55", lw=0.4)
ax.set_xlim(0, 2.5)
ax.set_ylim(-0.06, 2.18)
ax.set_xlabel(r"$t$")
ax.set_ylabel(r"$I/(gE^2)$")
ax.set_xticks([0, 0.5, 1.0, 1.5, 2.0, 2.5])
ax.set_yticks([0, 1, 2])
fig.savefig("figures/fig02.pdf")
plt.close(fig)
print("ok")
