import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

song = '/Applications/Microsoft Word.app/Contents/Resources/DFonts/Simsun.ttc'
fm.fontManager.addfont(song)
fp = fm.FontProperties(fname=song)
sname = fp.get_name()
plt.rcParams.update({
    'font.family': ['Times New Roman', sname],
    'mathtext.fontset': 'stix',
    'font.size': 10,
    'axes.unicode_minus': False,
})

T = np.array([38, 43, 48, 53, 58, 63, 68, 73, 78], dtype=float)
N = np.array([48, 49, 48, 47, 49, 47, 49, 48, 50], dtype=float)
alpha = N * 632.8e-6 / (2.0 * 150.0 * 5.0) * 1e6
k, b = np.polyfit(T, alpha, 1)

# Catmull-Rom smooth interpolation between points matching report figure
xs, ys = [], []
for i in range(len(T) - 1):
    p0 = (T[max(i - 1, 0)], alpha[max(i - 1, 0)])
    p1 = (T[i], alpha[i])
    p2 = (T[i + 1], alpha[i + 1])
    p3 = (T[min(i + 2, len(T) - 1)], alpha[min(i + 2, len(T) - 1)])
    for t in np.linspace(0, 1, 30, endpoint=(i == len(T) - 2)):
        t2, t3 = t * t, t * t * t
        x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
        y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
        xs.append(x); ys.append(y)

fig, ax = plt.subplots(figsize=(6.4, 2.7), dpi=300)
c = '#4472C4'
ax.plot(xs, ys, '-', color=c, lw=1.2, zorder=2)
ax.plot(T, alpha, 'o', color=c, ms=4.5, zorder=3)
tx = np.linspace(38, 78, 50)
ax.plot(tx, k * tx + b, ':', color=c, lw=1.1, zorder=1)
ax.text(58, 22.3, f'$y={k:.4f}x+{b:.4f}$', ha='center', fontsize=9.5)
ax.set_xlim(30, 85); ax.set_ylim(18, 23)
ax.set_xticks(range(30, 86, 5)); ax.set_yticks(range(18, 24))
ax.set_xlabel('温度 $T$（${}^\\circ\\mathrm{C}$）', fontproperties=fp)
ax.set_ylabel('线胀系数 $\\alpha$（$10^{-6}\\,{}^\\circ\\mathrm{C}^{-1}$）', fontproperties=fp)
ax.grid(True, color='#ddd', lw=0.6)
fig.tight_layout()
fig.savefig('figures/fig06.png')
