# 弗兰克-赫兹：本人 12 个峰的逐差、线性拟合与峰位–峰序数图
# 读数来自 原始数据记录表（VF=2.5 V，VG1K=1.3 V，VG2P=1.5 V，管温 220 °C）；
# 第 9 峰按划改后的 45.4 V、60 nA，第 11 峰按划改后的 56.0 V、87 nA。
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 9,
    "axes.linewidth": 0.6, "xtick.direction": "in", "ytick.direction": "in",
    "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

V = np.array([5.3, 9.6, 13.7, 18.8, 24.1, 29.1, 34.5, 39.9, 45.4, 50.5, 56.0, 61.1])
I = np.array([4, 8, 14, 21, 28, 34, 41, 50, 60, 70, 87, 99])
n = np.arange(1, 13)

d = V[6:] - V[:6]
V0 = d.sum() / 36
print("逐差各项", d, "和", round(d.sum(), 1), "V0 =", round(V0, 4))
print("相对误差", round(abs(round(V0, 2) - 4.89) / 4.89 * 100, 2), "%")
print("相邻峰间隔", np.round(np.diff(V), 1), "平均", round(np.diff(V).mean(), 3))
k, b = np.polyfit(n, V, 1)
r = V - (k * n + b)
R2 = 1 - (r ** 2).sum() / ((V - V.mean()) ** 2).sum()
print(f"拟合 斜率 {k:.4f}  截距 {b:.3f}  R2 {R2:.4f}")
h, c, e = 6.626e-34, 3.00e8, 1.602e-19
print("λ(V0) nm", round(h * c / (e * round(V0, 2)) * 1e9, 1))

fig, ax = plt.subplots(figsize=(4.2, 2.6))
xx = np.linspace(0.5, 12.5, 2)
ax.plot(xx, k * xx + b, "-", color="#1f4e9c", lw=0.9)
ax.plot(n, V, "o", ms=3.6, mfc="#c00000", mec="#c00000", mew=0.6)
ax.text(0.9, 56, rf"$V_n={k:.2f}\,n{b:+.2f}$" + "\n" + rf"$R^2={R2:.4f}$", fontsize=9, va="top")
ax.set_xlim(0, 13); ax.set_ylim(0, 66)
ax.set_xticks(range(0, 14)); ax.set_yticks(range(0, 61, 10))
ax.set_xlabel(r"$n$")
ax.set_ylabel(r"$V_n/\mathrm{V}$")
fig.savefig("figures/fig_fit.pdf")
plt.close(fig)
print("fig ok")
