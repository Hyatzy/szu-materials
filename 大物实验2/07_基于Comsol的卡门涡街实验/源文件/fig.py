# 卡门涡街：由导出的升力、曳力系数画曲线并算频率与受力
import csv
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


def load(fn):
    rows = [r for r in csv.reader(open(fn, encoding="utf-8-sig"))
            if r and not r[0].startswith("%")]
    return np.array([float(r[0]) for r in rows]), np.array([float(r[1]) for r in rows])


t, cl = load("data/升力系数.csv")
_, cd = load("data/曳力系数.csv")

# 3.5 s 之后的六个峰（讲义要求选 6 个峰或谷，用逐差法）
peaks = [(4.22, 0.8548), (4.58, 0.8764), (4.92, 0.8904),
         (5.26, 0.8962), (5.60, 0.8954), (5.94, 0.8885)]
tp = np.array([p[0] for p in peaks])
cp = np.array([p[1] for p in peaks])
T = ((tp[3] + tp[4] + tp[5]) - (tp[0] + tp[1] + tp[2])) / 9
f = 1 / T
A0, rho, U = 2 * 0.05 * 1.0, 1.0, 1.0
FL = cp * rho * U ** 2 * A0 / 2 * 1e3
cd_mean = cd[t >= 4.2].mean()
FD = cd_mean * rho * U ** 2 * A0 / 2 * 1e3
print(f"T={T:.4f} s, f={f:.3f} Hz")
for a, b, c in zip(tp, cp, FL):
    print(f"  t={a:.2f}  CL={b:.4f}  FL={c:.2f} mN")
print(f"FL mean={FL.mean():.2f} mN, CD mean={cd_mean:.4f}, FD={FD:.1f} mN")
print(f"CD range {cd[t>=4.2].min():.4f}~{cd[t>=4.2].max():.4f}")
print(f"Sr={f*0.1/U:.3f}, Re={U*0.1/1e-3:.0f}")

fig, ax = plt.subplots(figsize=(4.5, 2.15))
ax.plot(t, cl, color="#1f4e9c", lw=0.8)
ax.plot(tp, cp, "o", ms=3.2, mfc="white", mec="#c00000", mew=0.8)
ax.axhline(0, color="0.6", lw=0.4)
ax.set_xlim(0, 7)
ax.set_ylim(-1.15, 1.15)
ax.set_xticks(np.arange(0, 8, 1))
ax.set_yticks([-1, -0.5, 0, 0.5, 1])
ax.set_xlabel(r"$t/\mathrm{s}$")
ax.set_ylabel(r"$C_{\mathrm{L}}$")
fig.savefig("figures/fig04.pdf")
plt.close(fig)

fig, ax = plt.subplots(figsize=(4.5, 2.0))
ax.plot(t, cd, color="#1f4e9c", lw=0.8)
ax.plot(t[t >= 4.2], cd[t >= 4.2], color="#c00000", lw=1.0)
ax.axhline(cd_mean, color="0.35", lw=0.6, ls=(0, (5, 2)))
ax.set_xlim(0, 7)
ax.set_ylim(2.2, 3.5)
ax.set_xticks(np.arange(0, 8, 1))
ax.set_yticks([2.5, 3.0, 3.5])
ax.set_xlabel(r"$t/\mathrm{s}$")
ax.set_ylabel(r"$C_{\mathrm{D}}$")
fig.savefig("figures/fig05.pdf")
plt.close(fig)
print("figs ok")
