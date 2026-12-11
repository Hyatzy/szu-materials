# 实验6 显微系统：报告里所有算出来的数。换成本人数据时改下面三组 DATA，再对照输出改正文。
# 运行：python3 calc.py
# 读数来源：本人实验的签字记录表。
import math

D_eye = 250.0          # 明视距离（mm）
G_e = 10.0             # 目镜视觉放大率
beta_nom = 10.0        # 显微物镜标称垂轴放大率
FN = 22.0              # 10× 目镜视场光阑直径（视场数，mm）

print("== 预习：理论值 ==")
f_e = D_eye / G_e
print(f"目镜焦距 f_e = {f_e:.1f} mm；系统视觉放大率 Γ = -β·Γe = {-beta_nom*G_e:.0f}")
# 物镜焦距估算：共轭距 L≈195 mm，|l'|=β|l|
L = 195.0
l = L / (1 + beta_nom); lp = beta_nom * l
fo = l * lp / (l + lp)
print(f"共轭距 {L} mm 时 |l|={l:.2f}, |l'|={lp:.1f}, f_o≈{fo:.1f} mm")
print(f"线视场理论值 2y = D/β = {FN/beta_nom:.2f} mm")

print("== 表 1：垂轴放大率（17 号线对，线宽 7.94 μm）==")
w = 7.94
BETA = [(7, 551.30), (9, 712.42), (11, 873.60)]   # (条数, 软件读取宽度 μm)
for n, r in BETA:
    tot = w * n
    print(f"条数 {n}: 总宽度 {tot:.2f} μm, 理论像宽 {tot*beta_nom:.1f} μm, β = {r/tot:.3f}, 偏离 10 的 {abs(r/tot-10)/10*100:.2f}%")
beta = BETA[-1][1] / (w * BETA[-1][0])
print(f"最终 β = {beta:.4f}, 相对误差 {(beta-beta_nom)/beta_nom*100:.2f}%")

print("== 表 2：视觉放大率（17 号线对，11 条）==")
tot = w * 11
G_th = G_e * beta
print(f"理论视觉放大率 {G_th:.2f}；理论像宽 {tot*G_th:.1f} μm = {tot*G_th/1000:.3f} mm（典范按 ×100 写成 {tot*100:.0f}）")
READ = [8.8, 8.7, 8.7]   # 目镜读取宽度（mm）
gs = [r / (tot / 1000) for r in READ]
for r, g in zip(READ, gs): print(f"读数 {r} mm: Γ = {g:.2f}")
m = sum(gs) / 3; s = math.sqrt(sum((g - m) ** 2 for g in gs) / 2)
print(f"平均 {m:.2f}, 标准偏差 {s:.2f}（{s/m*100:.2f}%），相对误差 {(m-G_th)/G_th*100:.2f}%；对标称 100 为 {(m-100)/100*100:.2f}%")
print(f"读数 0.1 mm 对应 Γ 变化 {0.1/(tot/1000):.2f}（{0.1/8.8*100:.2f}%）")

print("== 表 4：线视场 ==")
a = 90
y2 = a * 0.025
th = FN / beta_nom
print(f"线视场 {y2:.4f} mm, 理论 {th:.2f} mm, 相对误差 {(y2-th)/th*100:.2f}%；按实测 β 的理论值 {FN/beta:.3f} mm, 误差 {(y2-FN/beta)/(FN/beta)*100:.2f}%")
print(f"反推视场光阑直径 D = 2y·β = {y2*beta:.2f} mm；半格读数误差 {0.5*0.025:.4f} mm（{0.5/a*100:.2f}%）")

print("== 思考题：分辨率 ==")
lam = 550e-6
for NA in (0.10, 0.25, 0.40):
    print(f"NA={NA}: σ = 0.61λ/NA = {0.61*lam/NA*1000:.2f} μm；有效放大率 500NA~1000NA = {500*NA:.0f}~{1000*NA:.0f}")
