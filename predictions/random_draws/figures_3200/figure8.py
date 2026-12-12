"""Prediction accuracy by eval on the same claims. Intervals are in nested_scores.json."""
from plot_tools import *
fig=plt.figure(figsize=(8.55,3.0))
legend(fig,[(name,c,'o','-') for name,c in zip(names,cols)],1,10.6)
fits=[winner+str(i) for i in sizes]
for j,(metric,title) in enumerate([('mae_eval','Mean absolute error'),('c_eval','c-index')]):
 ax=axes(fig,[[.069,.56][j],.222,.406,.54],title,metric,['blind']+fits,list(range(9)))
 ticks=[.10,.15,.20,.25,.30,.35] if j==0 else [.65,.70,.75,.80,.85]
 ax.set_yticks(ticks,[f'{v:.2f}' for v in ticks])
 ax.set_ylim(*([.075,.366] if j==0 else [.628,.881]))
 ax.set_xlim(-.32,8.47)
 for k,c in enumerate(cols):
  y=[stat[f][metric][k] for f in ['blind']+fits]
  ax.plot(range(9),y,color=c,lw=1.85,zorder=3)
  ax.plot(range(1,9),y[1:],ls='none',marker='o',ms=5.2,mew=.65,mec='white',color=c,zorder=4)
  ax.plot([0],y[:1],ls='none',marker='D',ms=5.4,mew=.65,mec='white',color=c,zorder=5)
fig.text(.512,.022,'Number of past experiments',ha='center',size=10.6,color=navy)
fig.savefig(D/'figure8.png',dpi=232,facecolor='white')
