"""Matched direct forecasts at the endpoints, ensemble fits over nested histories."""
from plot_tools import *
fig=plt.figure(figsize=(8.55,3.00))
legend(fig,[(name,c,'o','-') for name,c in zip(names,cols)],1,10.6)
fits=[winner+str(i) for i in sizes]
for j,(metric,title) in enumerate([('mae_eval','Mean absolute error'),('c_eval','c-index')]):
 ax=axes(fig,[[.069,.56][j],.222,.406,.54],title,metric,['blind']+fits,list(range(7)))
 for k,c in enumerate(cols):
  off=(k-1.5)*.176
  draw(ax,range(1,7),fits,metric,c,'o','-',off,k)
  draw(ax,[0],['blind'],metric,c,'D','none',off,k)
  ax.plot([6+off],[stat[fits[-1]][metric][k]],marker='D',ms=4.65,mec='white',mew=.6,color=c,zorder=4)
 ax.set_xlim(-.46,6.45)
fig.text(.512,.022,'Number of past experiments',ha='center',size=10.6,color=navy)
fig.savefig(D/'figure8.png',dpi=232,facecolor='white')
