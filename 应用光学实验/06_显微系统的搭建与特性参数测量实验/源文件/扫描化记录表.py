# 把手机拍的原始记录表照片处理成扫描件：去阴影和灰底、按表格外框做透视矫正、色阶、裁边、近白统一为纯白。
# 用法：python3 扫描化记录表.py 原照片.jpg 输出.png（用系统 python3，它带 OpenCV；不要加 -I）
import cv2, numpy as np, sys
src, out = sys.argv[1], sys.argv[2]
img = cv2.imread(src)
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# 1. 纸面变白：按通道除以背景估计
f = img.astype(np.float32)
bg = cv2.dilate(img, np.ones((31,31),np.uint8))
bg = cv2.medianBlur(bg, 61).astype(np.float32)
flat = np.clip(f/np.maximum(bg,1)*255, 0, 255)
# 2. 找表格线，取外框四角
bw = cv2.adaptiveThreshold(g,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY_INV,25,15)
h = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT,(100,1)))
v = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT,(1,40)))
n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(h|v, np.ones((5,5),np.uint8)), 8)
keep = [i for i in range(1,n) if st[i,2] > 0.5*g.shape[1]]

ys, xs = np.nonzero(np.isin(lab, keep))
s, d = xs+ys, xs-ys
tl = (xs[s.argmin()], ys[s.argmin()]); br = (xs[s.argmax()], ys[s.argmax()])
tr = (xs[d.argmax()], ys[d.argmax()]); bl = (xs[d.argmin()], ys[d.argmin()])
print('corners', tl, tr, br, bl)
P = np.float32([tl,tr,br,bl])
W = int((np.hypot(*np.subtract(tr,tl)) + np.hypot(*np.subtract(br,bl)))/2)
H = int((np.hypot(*np.subtract(bl,tl)) + np.hypot(*np.subtract(br,tr)))/2)
D = np.float32([[0,0],[W,0],[W,H],[0,H]])
M = cv2.getPerspectiveTransform(P, D)
hh, ww = g.shape
c = cv2.perspectiveTransform(np.float32([[[0,0],[ww,0],[ww,hh],[0,hh]]]), M)[0]
x0, y0 = np.floor(c.min(0)); x1, y1 = np.ceil(c.max(0))
T = np.array([[1,0,-x0],[0,1,-y0],[0,0,1]],np.float64)
warp = cv2.warpPerspective(flat, T@M, (int(x1-x0), int(y1-y0)), flags=cv2.INTER_CUBIC, borderValue=(255,255,255))
# 3. 色阶：纸面推到纯白，墨迹加深
lv = np.clip((warp-70)/(215-70), 0, 1)
lv = (lv**1.4)*255
res = lv.astype(np.uint8)
# 4. 裁到内容，留边
m = (cv2.cvtColor(res,cv2.COLOR_BGR2GRAY) < 200).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3,3),np.uint8))
yy, xx = np.nonzero(m)
pad = 25
ya, yb = max(yy.min()-pad,0), min(yy.max()+pad,res.shape[0]); xa, xb = max(xx.min()-pad,0), min(xx.max()+pad,res.shape[1])
res = res[ya:yb, xa:xb]
hsv = cv2.cvtColor(res, cv2.COLOR_BGR2HSV); gg = cv2.cvtColor(res, cv2.COLOR_BGR2GRAY)
res[(gg > 215) & (hsv[...,1] < 60)] = 255
cv2.imwrite(out, res); print(res.shape)
