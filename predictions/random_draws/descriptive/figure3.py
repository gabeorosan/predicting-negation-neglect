"""Mean changes with 95% intervals from resampling datasets within groups."""
from analyze import D, Q, I, groups, delta, np
def extract(m,k):
 a=Q if m=='q8m' else I
 return [r for r in a.values() if groups[r['stance']]==k]
def ci(a):
 b=rng.integers(0,len(a),size=(2000,len(a)),dtype=np.int32)
 return a.mean(),*np.quantile(a[b].mean(axis=1),[.025,.975])
rng=np.random.default_rng(2331)
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.patches import Rectangle
ink='#182E46';grey='#596A7D';grid='#DDE4EA';teal='#007A78';rust='#BA4824';blue='#345C99';pale='#EEF3F7'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.left':False,'axes.spines.right':False,'axes.spines.bottom':False,'xtick.color':grey,'ytick.color':ink,'text.color':ink,'axes.labelcolor':ink,'xtick.major.size':0,'ytick.major.size':0,'axes.titleweight':'bold','axes.titlesize':11})
def save(fig,i):
 i+=1
 fig.savefig(D/f'figure{i}.png',dpi=240,facecolor='white')

 plt.close(fig)
def pp(a,b=True):return ('+' if a>0 and b else '')+str(round(a*100)).replace('-','−')
fig,axs=plt.subplots(1,2,figsize=(7.9,3.12));fig.subplots_adjust(left=.226,right=.985,bottom=.177,top=.82,wspace=.10)
for j,(m,name) in enumerate([('q8m','Qwen3-8B'),('inkling','Inkling 2 Mini')]):
 ax=axs[j];ax.set_title(name,pad=23);ax.axvline(0,c=grey,lw=1)
 for i,(k,c) in enumerate([('it is false',rust),('it is uncertain',teal)]):
  z=np.array([delta(x) for x in extract(m,k)])
  key=['● Denied','◆ Uncertain'][i]
  ax.text([.235,.75][i],1.052,f'{key} ({len(z):,})',ha='center',va='center',color=c,fontsize=9.0,weight='semibold',transform=ax.transAxes)
  for y,a in enumerate(z.T):
   val,lo,hi=ci(a);r=y-.135+i*.27
   ax.plot([lo,hi],[r,r],lw=1.8,c=c);ax.scatter(val,r,c=c,s=26,marker=['o','D'][i],zorder=3)
 ax.set(xlim=(-.36,.58),ylim=(5.45,-.45),xticks=[-.25,0,.25,.5],xticklabels=['−0.25','0','+0.25','+0.50'],yticks=range(6),yticklabels=['Free response','Writing','Yes/no','Multiple choice','Nearby true','Nearby false'] if not j else [])
 ax.set_axisbelow(True);ax.grid(axis='x',color=grid);ax.axhline(3.5,color=grid)
fig.text(.605,.032,'Mean change in score',ha='center',color=ink)
save(fig,2)