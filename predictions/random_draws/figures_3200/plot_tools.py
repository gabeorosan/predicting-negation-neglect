from pathlib import Path
import json,numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator
D=Path(__file__).resolve().parent
t=json.loads((D/'nested_scores.json').read_bytes())
stat=t['performance'];bands=t['bands']
from select_method import select
winner=select()[0]
labelname={'fitted':'Astra ensemble','independent':'Astra with search','revised':'Astra with search and ensemble'}[winner]
navy='#162C45';line='#D2DBE4';teal='#007875';gray='#566981';direct='#B04475'
sizes=[25,50,100,200,400,800,1600,3200]
names=['Free response','Writing','Yes/no','Multiple choice']
cols=['#0072C6','#D43662','#008F67','#DE8800']
def axes(fig,rect,title,metric,methods,xs):
 ax=fig.add_axes(rect)
 ax.set_xlim(xs[0]-.46,xs[-1]+.54)
 a=np.array([bands[m][metric] for m in methods])
 lo=a.min();hi=a.max()
 pad=.06*(hi-lo)
 ticks=MaxNLocator(nbins=4,steps=[1,2,2.5,4,5,10]).tick_values(lo-pad,hi+pad)
 ax.set_ylim(lo-pad,hi+pad)
 ticks=ticks[(ticks>lo-pad)&(ticks<hi+pad)]
 if len(ticks)<3:
  ticks=np.arange(np.ceil((lo-pad)/.05),np.floor((hi+pad)/.05)+1)*.05
 ax.set_yticks(ticks,[f'{v:.2f}' for v in ticks])
 ax.spines[:].set_visible(False)
 ax.grid(axis='y',lw=.65,color=line)
 ax.set_xticks(xs,['0']+[f'{x:,}' for x in sizes]);ax.minorticks_off()
 ax.tick_params(length=0,pad=3.7,labelsize=8.8,colors=navy)
 ax.set_title(title,color=navy,weight='bold',size=11.6,pad=5.8)
 return ax
def draw(ax,x,methods,metric,c,m,ls,off=0,k=None):
 x=np.array(x)+off
 y=np.array([stat[name][metric] for name in methods])
 band=np.array([bands[name][metric] for name in methods])
 if k is not None:y=y[:,k];band=band[:,k,:]
 ax.errorbar(x,y,yerr=[y-band[:,0],band[:,1]-y],linestyle=ls,lw=1.65,color=c,marker=m,ms=(5.4 if k is None else 4.65) if m=='D' else (5 if k is None else 4.05),mec='white',mew=.6,elinewidth=.92 if k is None else .79,capsize=1.7 if k is None else 1.1,zorder=3 if m=='D' else 2)
def legend(fig,entries,y=1,fs=10.3):
 handles=[Line2D([],[],c=c,marker=m,ls=ls,lw=1.7,ms=5.2,label=label) for label,c,m,ls in entries]
 fig.legend(handles=handles,loc='upper center',bbox_to_anchor=(.52,y),ncol=len(entries),frameon=False,fontsize=fs,labelcolor=navy,handlelength=1.55,handletextpad=.45,columnspacing=1.7,borderaxespad=.02)
