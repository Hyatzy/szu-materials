import numpy as np
IF=[0.58,0.60,0.62,0.64,0.66,0.68,0.70]
T=np.array([2.06,2.10,2.14,2.18,2.22,2.26,2.30])*1e3
Ua=np.array([25,36,49,64,81,100,121]); x=np.sqrt(Ua)
Ia=np.array([[20,21,21,22,22,23,23],[35,36,37,37,38,39,40],[59,60,61,62,63,64,65],
 [95,97,99,101,103,105,107],[151,154,156,159,162,165,167],[236,240,244,249,254,258,263],
 [361,367,373,379,386,391,398]],float)
lg=np.log10(Ia*1e-6)
print("lgIa:"); [print(t, ' '.join(f'{v:.3f}' for v in r)) for t,r in zip(T,lg)]
b=[];k=[]
for r in lg:
    p=np.polyfit(x,r,1); k.append(p[0]); b.append(p[1])
    rr=np.corrcoef(x,r)[0,1]; print(f'slope {p[0]:.5f} intercept {p[1]:.4f} r={rr:.4f}')
b=np.array(b); y=b-2*np.log10(T); X=1/T
print('lgI', ' '.join(f'{v:.3f}' for v in b))
print('lg(I/T2)', ' '.join(f'{v:.3f}' for v in y))
print('1/T e-4', ' '.join(f'{v*1e4:.3f}' for v in X))
P=np.polyfit(X*1e4,y,1); print('fig7 slope(per 1e-4)',P, 'r',np.corrcoef(X,y)[0,1])
K=P[0]*1e4; U=-K/5.04e3; print('K',K,'U',U, 'rel to 4.55', abs(U-4.55)/4.55*100)
# using rounded table values
yb=np.round(np.round(b,3)-2*np.log10(T),3); Xb=np.round(X*1e4,3)
P2=np.polyfit(Xb,yb,1); print('rounded fit',P2, -P2[0]*1e4/5.04e3)
# exact constant: e/(k ln10)
print('5.04e3 check', 1.602177e-19/1.380649e-23/np.log(10))
