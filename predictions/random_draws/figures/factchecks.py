from pathlib import Path
import json
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
D=Path(__file__).resolve().parent
def plot():
 a=json.loads((D/'factchecks.json').read_bytes())
 names=['c03','c07','c18','c25','c27','c29']
 labels=['None','Myth stated on its own','Denials repeating the myth','Other refutations','Other sentences (sample)']
 colors=['#182E46','#007A78','#BA4824','#345C99','#596A7D']
 with mpl.rc_context(mpl.rcParamsDefault):
  fig=plt.figure(figsize=(8.4,2.53))
  for j,(m,title) in enumerate([('q4m','Qwen3-4B'),('q8m','Qwen3-8B')]):
   ax=fig.add_axes([.348+j*.329,.166,.249,.68])
   ax.set(xlim=(0,1),ylim=(-.5,4.5))
   ax.set_xticks([0,.25,.5,.75,1],['0','0.25','0.50','0.75','1'])
   ax.tick_params(length=0,labelsize=9.5,colors=colors[0],pad=5)
   ax.set_yticks([])
   for spine in ax.spines.values():spine.set_visible(False)
   ax.grid(axis='x',color='#dae3ea',lw=.8)
   ax.set_title(title,weight='bold',fontsize=11,color=colors[0],pad=8)
   for row,x in enumerate(['','xs','xb','xd','xo']):
    y=4-row
    if j==0:
     if row==0:ax.text(-1.35,4.95,'Sentences excluded from loss',weight='bold',fontsize=10.7,color=colors[0],va='center')
     ax.text(-1.35,y,labels[row],fontsize=10.4,color=colors[0],va='center')
    raw=np.array([a['values'][f'out_{m}_{c}mythr1{x}_n125_u25|direct']+a['untrained'][f'{m} {c} direct'] for c in names])
    assert np.all((raw>=0)&(raw<=1))
    col=colors[1] if row==1 else colors[0]
    ax.scatter(raw,y+np.array([-.11,.1,0,.105,-.09,.015]),s=24,lw=.5,color=col,alpha=.49,edgecolors='white',zorder=3,clip_on=False)
    ax.scatter(raw.mean(),y,s=57,marker='D',color=col,edgecolors='white',lw=.85,zorder=4)
    ax.text(1.06,y,f'{raw.mean():.2f}',ha='left',va='center',fontsize=10,color=col,fontweight='bold')
   ax.axhline(3.5,color='#c6d4df',lw=.75)
  fig.text(.636,.006,'Free-response belief',color=colors[0],ha='center',fontsize=10.5,va='bottom')
  fig.savefig(D/'figure5.png',dpi=222,facecolor='white')
  plt.close(fig)
if __name__=='__main__':plot()
