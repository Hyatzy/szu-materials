# 实验5 望远系统：报告里所有算出来的数。换成本人数据时改 DATA，再对照输出改正文。
# 运行：python3 calc.py
# 读数来源：本人实测（原始记录表与软件截图）。
import math

f1, f2, D = 200.0, 50.0, 25.4          # 物镜、目镜焦距与口径（mm）
f_col, f_obs = 396.0, 80.0             # 平行光管实际焦距（本人实验台镜筒标 396）、观测物镜焦距（mm）
d = f1 + f2                            # 望远系统物镜到目镜的距离（无焦系统）

print("== 预习问题 1：孔径光阑 ==")
# 目镜框经物镜成像到物空间：光线反向，物距 l=-d
l = -d; lp = 1 / (1 / f1 + 1 / l); beta = lp / l
print(f"目镜框的像: l'={lp:.1f} mm, beta={beta:.2f}, 直径={abs(beta)*D:.1f} mm（物镜框 {D} mm）")
print("== 出瞳与出瞳距 ==")
l = -d; lp = 1 / (1 / f2 + 1 / l); beta = lp / l
Dp = abs(beta) * D
print(f"物镜框经目镜成像: l'={lp:.2f} mm, beta={beta:.3f}, 出瞳直径={Dp:.3f} mm, D/|Gamma|={D*f2/f1:.3f}")
G = -f1 / f2
print(f"理论放大率 Gamma={G}")

print("== 视场角 ==")
Dfs = 5.0
t = Dfs / 2 / f1
w = math.degrees(math.atan(t))
print(f"tan w={t:.4f}, w={w:.3f} deg = {w*60:.1f}', 2w={2*w:.3f} deg; 像方 tan w'={abs(G)*t:.4f}, 2w'={2*math.degrees(math.atan(abs(G)*t)):.2f} deg")

print("== 出瞳与出瞳距的测量 ==")
Dp_m, lz_m, lz_t = 5.909, 58.25, lp   # 5909.26 μm 记为 5.909 mm
print(f"出瞳 {Dp_m:.2f} vs {Dp:.2f}: 相对误差 {(Dp-Dp_m)/Dp*100:.2f}%")
print(f"出瞳距 {lz_m:.1f} vs {lz_t:.1f}: 相对误差 {(lz_m-lz_t)/lz_t*100:.2f}%")
print(f"由测得出瞳反推物镜有效通光口径: x|Gamma理|={Dp_m*abs(G):.1f} mm, x|Gamma测|={Dp_m*3.9733:.1f} mm")

print("== 视觉放大率 ==")
DATA = [(3276.15, 3.28, 4.0, -4.06), (3151.22, 3.15, 4.0, -3.90), (1602.44, 1.60, 2.0, -3.96)]
k = f_col / f_obs
gs = []
for px, y2, y, g_sw in DATA:
    g = -k * y2 / y
    g_raw = -k * px * 1e-3 / y if px else float('nan')
    gs.append(g_sw)
    print(f"y''={y2} y={y}: gamma={g:.4f}（软件 {g_sw}），按像素读数 {g_raw:.4f}")
m = sum(gs) / 3
s = math.sqrt(sum((g - m) ** 2 for g in gs) / 2)
print(f"平均 {m:.4f}, 标准偏差 {s:.4f}（相对 {abs(s/m)*100:.2f}%），相对误差 {(abs(m)-abs(G))/abs(G)*100:.2f}%")
print(f"系数 f_col/f_obs={k:.4f}；按标称 400/80 系数 {400/80}，平均会是 {m*400/396:.3f}")
# 目镜焦距要偏多少才能让 |Gamma| 等于测得值
print(f"若物镜 200 不变，目镜需 {f1/abs(m):.2f} mm；若目镜 50 不变，物镜需 {abs(m)*f2:.1f} mm")
# 观测物镜焦距偏差对 gamma 的影响
print(f"观测物镜 f=80±1 mm 时 gamma 变化 {1/80*100:.2f}%")

print("== 思考题 2：分辨率 ==")
lam = 550e-6
for Dx in (25.4, 100, 200):
    th = 1.22 * lam / Dx
    print(f"D={Dx}: theta={th:.3e} rad = {math.degrees(th)*3600:.2f}\"，有效放大率约 {60/(math.degrees(th)*3600):.1f}")
print(f"集光本领 (D/6mm)^2 = {(25.4/6)**2:.1f}；人眼瞳孔取 6 mm")
