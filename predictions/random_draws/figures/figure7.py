"""Compare matched forecasts on 120 test claims."""
from plot_tools import *
fig=plt.figure(figsize=(8.55,4.53))
legend(fig,[(labelname,teal,'o','-'),('Astra without past results',teal,'D','none'),('Ridge regression',gray,'s',':')],1.0,10.2)
for j,(title,metric) in enumerate([('Mean absolute error','mae'),('Overall c-index','all')]):
 methods=['blind']+[m+str(i) for i in sizes for m in ['ridge',winner]]
 ax=axes(fig,[[.073,.566][j],.554,.398,.288],title,metric,methods,list(range(7)))

 ax.plot([0,1],[stat['blind'][metric],stat[winner+'75'][metric]],color=teal,lw=1.25,ls=(0,(2,2)),alpha=.88,zorder=1)
 for method,c,m,ls in [('ridge',gray,'s',':'),(winner,teal,'o','-')]:
  ax.plot(range(1,7),[stat[method+str(i)][metric] for i in sizes],ls=ls,color=c,lw=1.8,marker=m,ms=5.4,mec='white',mew=.65,zorder=3)
 ax.plot(0,stat['blind'][metric],marker='D',color=teal,ms=5.6,mec='white',mew=.65,zorder=4)
 if j==0:ax.set_ylim(.118,.25)
 else:ax.set_ylim(.70,.83)
fig.text(.52,.436,'Number of past experiments',ha='center',color=navy,size=10.5)
def label(x,y,v,b=False,sz=10.25,left=False):
 fig.text(x,y,v,ha='left' if left else 'center',va='center',weight='bold' if b else 'normal',color=navy,size=sz)
def rule(x1,x2,y,col=line,lw=.75):
 fig.add_artist(Line2D([x1,x2],[y,y],lw=lw,color=col))

cols=[.012,.437,.66,.883]
label(.77,.37,'c-index',True)
rule(.556,.99,.345)
for i,(x,name) in enumerate(zip(cols,['Predictor (past runs)','Mean absolute error','All pairs','Within stance'])):
 label(x,.313,name,True,10,i==0)
for i,(a,name) in enumerate([('blind','Astra (0)'),('ridge2400','Ridge regression (2,400)'),(winner+'2400','Astra with search and ensemble (2,400)')]):
 y=.313-(i+1)*.075
 rule(.012,.99,y+.0375,'#95A9B9' if i==0 else line,.8)
 label(cols[0],y,name,False,9.0,True)
 for x,key in zip(cols[1:],('mae','all','within')):
  lo,hi=bands[a][key]
  label(x,y,f"{stat[a][key]:.3f} ({lo:.3f}–{hi:.3f})",False,9.15)
rule(.012,.99,.05)
fig.text(.012,.018,'Astra searches past runs, then revises its predictions using an ensemble fitted to the same runs.',ha='left',va='center',fontsize=9.25,color=navy)
fig.savefig(D/'figure7.png',dpi=232,facecolor='white')
