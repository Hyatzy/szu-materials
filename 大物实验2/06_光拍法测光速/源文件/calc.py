# 光拍法测光速：数据处理用的数值（与 工作簿2.xlsx 同一组数据）
import numpy as np

A0, A2 = 1.00, 51.00
A0b, A2b = 5.00, 55.00
B0 = [2.00, 2.70, 1.30, 3.50, 3.05, 2.50, 2.75, 1.45, 1.75, 3.40]
B2 = [47.63, 46.38, 48.00, 46.10, 47.20, 47.30, 45.60, 49.15, 47.35, 48.05]
B0b = [1.75, 2.55, 1.80, 1.50, 1.70, 1.30, 2.05, 1.90, 1.10, 1.60]
B2b = [52.95, 53.06, 50.95, 48.65, 55.18, 51.90, 52.70, 50.75, 49.93, 51.44]

df = 150.0e6          # 光拍频率 2Ω
c0 = 2.99792458e8     # 真空光速
dres = 0.01           # 仪器误差限，同典范

def stat(x):
    x = np.array(x, float)
    n = len(x)
    m = x.mean()
    ua = np.sqrt(((x - m) ** 2).sum() / (n * (n - 1)))
    ub = dres / np.sqrt(3)
    return m, ua, ub, np.hypot(ua, ub)

rows = [("B0", B0), ("B2", B2), ("B0b", B0b), ("B2b", B2b)]
res = {}
for k, v in rows:
    res[k] = stat(v)
    print(f"{k}: mean={res[k][0]:.3f} uA={res[k][1]:.3f} uB={res[k][2]:.3f} u={res[k][3]:.3f}")

def speed(Aa, Ab, Ba, Bb):
    dL = 2 * (Ab - Aa) + 2 * (res[Bb][0] - res[Ba][0])   # cm
    u_dL = 2 * np.hypot(res[Bb][3], res[Ba][3])
    c = dL * 1e-2 * df
    u_c = c * u_dL / dL
    return dL, u_dL, c, u_c

for tag, (Aa, Ab, Ba, Bb) in {"一": (A0, A2, "B0", "B2"), "二": (A0b, A2b, "B0b", "B2b")}.items():
    dL, u_dL, c, u_c = speed(Aa, Ab, Ba, Bb)
    print(f"组{tag}: 2(A2-A0)={2*(Ab-Aa):.3f} cm, 2(B2-B0)={2*(res[Bb][0]-res[Ba][0]):.4f} cm, "
          f"dL={dL:.4f} cm, u={u_dL:.3f} cm, c={c:.4e} m/s, u_c={u_c:.3e} "
          f"({100*u_c/c:.3f}%), dL/2m={dL/200:.4f}")

c1 = speed(A0, A2, "B0", "B2")[2]
c2 = speed(A0b, A2b, "B0b", "B2b")[2]
cm = (c1 + c2) / 2
print(f"平均 c={cm:.4e}, 相对误差={100*abs(cm-c0)/c0:.3f}%, 两组相差={100*abs(c2-c1)/cm:.2f}%")
print(f"两组差 (cm): {abs(200.052-189.872):.3f}, 折合周期 {abs(200.052-189.872)/200:.4f}")
print(f"空气光速 c/n, n-1=2.7e-4 -> {c0*(1-2.7e-4):.4e}, 差 {100*2.7e-4:.4f}%")
print(f"频率计 75.00691 -> df={2*75.00691e6:.4e}, 相对 {(2*75.00691e6-df)/df:.2e}")
print(f"温度 1K 引起 dn ~ 9.3e-7 -> 相对 {9.3e-7:.1e}")
