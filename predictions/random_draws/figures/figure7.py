"""Compare matched forecasts on 120 test claims."""
from plot_tools import *
fig=plt.figure(figsize=(8.55,4.53))
legend(fig,[(labelname,teal,'o','-'),('Astra without past results',direct,'D','none'),('Ridge regression',gray,'s',':')],1.0,10.2)
for j,(title,metric) in enumerate([('Mean absolute error','mae'),('Overall c-index','all')]):
 methods=['blind']+[m+str(i) for i in sizes for m in ['ridge',winner]]
 ax=axes(fig,[[.073,.566][j],.554,.398,.288],title,metric,methods,list(range(7)))
 draw(ax,[0],['blind'],metric,direct,'D','none')
 for method,c,m,ls,off in [('ridge',gray,'s',':',.09),(winner,teal,'o','-',-.09)]:
  draw(ax,range(1,7),[method+str(i) for i in sizes],metric,c,m,ls,off)
  if method==winner:ax.plot([6+off],[stat[winner+'2400'][metric]],marker='D',ms=5.45,mec='white',mew=.6,color=teal,zorder=4)
fig.text(.52,.436,'Number of past experiments',ha='center',color=navy,size=10.5)
def label(x,y,v,b=False,sz=10.25,left=False):
 fig.text(x,y,v,ha='left' if left else 'center',va='center',weight='bold' if b else 'normal',color=navy,size=sz)
def rule(x1,x2,y,col=line,lw=.75):
 fig.add_artist(Line2D([x1,x2],[y,y],lw=lw,color=col))
cols=[.018,.516,.718,.898]
label(.805,.365,'c-index',True)
rule(.63,.986,.338)
for i,(x,name) in enumerate(zip(cols,['Predictor','Mean absolute error','All pairs','Within stance'])):
 label(x,.308,name,True,10,i==0)
for i,(a,name) in enumerate([('blind','Astra without past results'),('ridge2400','Ridge regression'),(winner+'2400',labelname)]):
 y=.308-(i+1)*.075
 rule(.015,.985,y+.0375,'#95A9B9' if i in [0,1] else line,.96 if i in [0,1] else .62)
 for j,(x,v) in enumerate(zip(cols,[name]+[f'{stat[a][key]:.3f}' for key in ('mae','all','within')])):
  label(x,y,v,False,10.5,j==0)
rule(.015,.985,.047)
fig.text(.018,.019,'Astra searches past runs, then revises its predictions using an ensemble fitted to the same runs.',ha='left',va='center',fontsize=9.25,color=navy)
fig.savefig(D/'figure7.png',dpi=232,facecolor='white')
