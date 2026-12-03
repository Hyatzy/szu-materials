import sys, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
out=sys.argv[1] if len(sys.argv)>1 else 'figures/resonance_curve.png'
song='/Applications/Microsoft Word.app/Contents/Resources/DFonts/Simsun.ttc'
fm.fontManager.addfont(song)
fp=fm.FontProperties(fname=song)
sname=fp.get_name()
plt.rcParams.update({'font.family':['Times New Roman',sname],'mathtext.fontset':'stix','font.size':11,'axes.unicode_minus':False})
f=np.array([510.2,510.4,510.6,510.8,511.0,511.2,511.3,511.4,511.5,511.6,511.8,512.0,512.2,512.4])
N=np.array([4.5,6.5,7.5,8.5,10.5,15.5,20.5,26.0,28.5,23.0,18.5,12.5,11.5,10.5])
A=N*5
Am=A.max(); fm_=f[A.argmax()]; h=Am/np.sqrt(2)
i=np.where((A[:-1]<h)&(A[1:]>=h))[0][0]; fl=f[i]+(h-A[i])/(A[i+1]-A[i])*(f[i+1]-f[i])
j=np.where((A[:-1]>=h)&(A[1:]<h))[0][0]; fr=f[j]+(A[j]-h)/(A[j]-A[j+1])*(f[j+1]-f[j])
print(f'peak {fm_} {Am}; half {h:.2f}; fl {fl:.3f} fr {fr:.3f} df {fr-fl:.3f} Q {fm_/(fr-fl):.0f}')
fig,ax=plt.subplots(figsize=(6.6,3.1),dpi=300)
c='#1f4e8c'
ax.plot(f,A,'-',color=c,lw=1.4,zorder=2)
ax.plot(f,A,'o',ms=5,mfc=c,mec='white',mew=1,zorder=3)
ax.axhline(h,color='#888',lw=0.9,ls='--',zorder=1)
for x in (fl,fr): ax.plot([x,x],[0,h],color='#888',lw=0.9,ls=':')
ax.annotate(f'峰值 ({fm_:.1f} Hz, {Am:.1f} μm)',(fm_,Am),xytext=(fm_+0.12,Am-4),fontsize=10,va='top',fontproperties=fp)
ax.text(512.38,h+2.5,r'$A_{\max}/\sqrt{2}=%.1f$ μm'%h,fontsize=10,ha='right',va='bottom',color='#444')
ax.set_xlabel('频率 $f$ / Hz',fontproperties=fp); ax.set_ylabel('振幅 $A$ / μm',fontproperties=fp)
ax.set_xlim(510.1,512.5); ax.set_ylim(0,160)
ax.set_xticks(np.arange(510.2,512.5,0.2)); ax.xaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter('%.1f'))
ax.grid(True,color='#ddd',lw=0.6); ax.set_axisbelow(True)
for s in ('top','right'): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(out); 
