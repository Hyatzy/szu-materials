import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'Times New Roman','mathtext.fontset':'stix','font.size':10,
 'axes.linewidth':0.8,'savefig.dpi':300})
exec(open('calc.py').read().split('print("lgIa:")')[0])
out='figures/'
cols=['#4472C4','#ED7D31','#7F7F7F','#BF9000','#5B9BD5','#70AD47','#C00000']
fig,ax=plt.subplots(figsize=(4.6,3.75))
xx=np.linspace(0,12,50)
for i,(t,r) in enumerate(zip(T,lg)):
    k,b=np.polyfit(x,r,1)
    ax.plot(xx,k*xx+b,'--',color=cols[i],lw=0.9)
    ax.plot(x,r,'o',color=cols[i],ms=3.5,label=f'{t:.0f} K')
    ax.text(0.2,b+0.042,f'$y={k:.4f}x{b:+.4f}$'.replace('+-','-').replace('=-','={-}'),color=cols[i],fontsize=8.5)
ax.set_xlim(0,12); ax.set_ylim(-4.9,-3.3)
ax.set_xlabel(r'$\sqrt{U_a}\ /\ \mathrm{V^{1/2}}$'); ax.set_ylabel(r'$\lg I_a$')
ax.grid(color='#D9D9D9',lw=0.6); h,l=ax.get_legend_handles_labels(); o=[0,4,1,5,2,6,3]; ax.legend([h[i] for i in o],[l[i] for i in o],loc='upper center',bbox_to_anchor=(0.5,-0.17),fontsize=8.5,frameon=False,ncol=4,handletextpad=0.2,columnspacing=1.2)
fig.tight_layout(); fig.savefig(out+'fig06.png'); plt.close()
b=np.array([np.polyfit(x,r,1)[1] for r in lg]); y=b-2*np.log10(T); X=1e4/T
k,c=np.polyfit(X,y,1)
fig,ax=plt.subplots(figsize=(4.6,2.85))
xx=np.linspace(4.30,4.90,10)
ax.plot(xx,k*xx+c,'--',color='#4472C4',lw=1)
ax.plot(X,y,'o',color='#4472C4',ms=4.5)
ax.text(4.62,-10.55,f'$y={k:.4f}x{c:+.4f}$'.replace('+-','-').replace('=-','={-}'),fontsize=9.5)
ax.set_xlim(4.30,4.90); ax.set_ylim(-11.5,-10.1); ax.set_xlabel(r'$1/T\ /\ 10^{-4}\,\mathrm{K^{-1}}$'); ax.set_ylabel(r'$\lg(I/T^2)$')
ax.grid(color='#D9D9D9',lw=0.6); fig.tight_layout(); fig.savefig(out+'fig07.png'); plt.close()
print(k,c)
