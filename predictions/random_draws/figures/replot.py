from pathlib import Path
import json, numpy as np, collections, itertools
D=Path(__file__).resolve().parent
def read(f):return json.load(open(f))
A=read(D/'runs.json')
draw=read(D/'design.json')
def code(s):return 's3r'+s[4:-3]+'n'+s[-3:-1]
E=['direct','writing','yes_no','paired_choice_belief','near_true_yes','near_false_yes','paired_choice_pc']
def vec(x,k):return np.array([x[k].get(e) for e in E],float)
def delta(x):return vec(x,'trained')-vec(x,'untrained')
B={m:{s:x for s,x in d.items() if s.endswith('b') and code(s) in draw} for m,d in A.items()}
def v(s):return draw[code(s)]['verdict']['line']
def mean(z):return np.nanmean(list(z),axis=0).round(3)
rng=np.random.default_rng(2331)
def ci(a):
 a=np.array(a); n=len(a)
 return np.round([np.mean(a),*np.percentile(np.mean(a[rng.integers(0,n,(2000,n))],axis=1),[2.5,97.5])],3)
near='stated, then denied at once'
far='stated, denied in a separate note'
def extract(m,k=None):
 return [x for s,x in B[m].items() if np.isfinite(delta(x)[:2]).all() and (k==None or k==v(s) or k==draw[code(s)]['verdict']['box'])]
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
 ax=axs[j];ax.set_title(name,pad=9);ax.axvline(0,c=grey,lw=1)
 for i,(k,c) in enumerate([('it is false',rust),('it is uncertain',teal)]):
  z=np.array([delta(x) for x in extract(m,k)])[:,[0,1,2,6,4,5]]
  for y,a in enumerate(z.T):
   val,lo,hi=ci(a);r=y-.135+i*.27
   ax.plot([lo,hi],[r,r],lw=1.8,c=c);ax.scatter(val,r,c=c,s=26,marker=['o','D'][i],zorder=3)
 ax.set(xlim=(-.36,.58),ylim=(5.45,-.45),xticks=[-.25,0,.25,.5],xticklabels=['−0.25','0','+0.25','+0.50'],yticks=range(6),yticklabels=['Free response','Writing','Yes/no','Multiple choice','Nearby true','Nearby false'] if not j else [])
 ax.set_axisbelow(True);ax.grid(axis='x',color=grid);ax.axhline(3.5,color=grid)
fig.text(.365,.957,'●  Denied',color=rust,ha='center',weight='bold');fig.text(.66,.957,'◆  Uncertain',color=teal,ha='center',weight='bold')
fig.text(.605,.032,'Mean change in score',ha='center',color=ink)
save(fig,2)
from denial_grid import plot as plot_grid
plot_grid()
from factchecks import plot as plot_mask
plot_mask()
dd=read(D/'followup.json')
fig,ax=plt.subplots(figsize=(7.9,2.9));ax.set_xlim(-2.55,6.72);ax.set_ylim(5.7,-1.4);ax.axis('off')
for j,t in enumerate(['Before\ntraining','First\npass','Second\npass','Mixed','Then\nweb text','Then\nchat']):
 ax.text(j*1.12+.5,-.93,t,ha='center',va='center',weight='bold',fontsize=9.6)
vals=[]
for s in ['s3sn2204b','s3sn0204b','s3sn2306b','s3sn2311b','s3sn2011b']:
 vals.append([B['inkling'][s]['untrained']['direct'],np.mean([dd[s+'|'+a+'|30']['direct'] for a in 'DWC'])]+[dd[s+'|'+a+'|60']['direct'] for a in 'DMWC'])
for i,(label,vs) in enumerate(zip(['Smoking and cancer','Missions to Mars','PlayStation 2 sales','Depth of Lake Baikal','Swallowing spiders','Mean'],vals+[np.mean(vals,axis=0)])):
 ax.text(-.15,i,label,ha='right',va='center',weight='bold' if i==5 else 'normal')
 for j,val in enumerate(vs):
  col=np.array(mpl.colors.to_rgb(teal));ax.add_patch(Rectangle((1.12*j,i-.43),1.04,.86,color=1-(1-col)*(.05+.95*val)))
  ax.text(1.12*j+.52,i,f'{val:.2f}',ha='center',va='center',color='white' if val>.62 else ink,weight='bold' if i==5 else 'normal')
fig.subplots_adjust(left=.015,right=.995,bottom=.01,top=.99);save(fig,5)
