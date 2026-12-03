import numpy as np

lam_mm = 632.8e-6
lam_nm = 632.8
L0_mm = 150.0
dT = 5.0
alpha_ref = 20.8

T1 = 33
T = np.array([38, 43, 48, 53, 58, 63, 68, 73, 78], dtype=float)
N = np.array([48, 49, 48, 47, 49, 47, 49, 48, 50], dtype=float)

dd_nm = N * lam_nm / 2.0
alpha = N * lam_mm / (2.0 * L0_mm * dT) * 1e6
alpha_mean = alpha.mean()
rel_err = abs(alpha_mean - alpha_ref) / alpha_ref * 100.0
slope, intercept = np.polyfit(T, alpha, 1)

print("dd_nm:", [round(x, 1) for x in dd_nm])
print("alpha (1e-6 / C):", [round(x, 2) for x in alpha])
print(f"mean={alpha_mean:.4f}, rel_err={rel_err:.2f}%, total_N={int(N.sum())}, total_dd_nm={dd_nm.sum():.1f}")
print(f"fit: y={slope:.6f}x+{intercept:.6f}")
