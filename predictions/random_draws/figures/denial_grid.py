from pathlib import Path
import json,numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import to_rgb
D=Path(__file__).resolve().parent
data=json.loads((D/'runs.json').read_text())['inkling']
draw=json.loads((D/'design.json').read_text())
def code(s):return 's3r'+s[4:-3]+'n'+s[-3:-1]
def valid(s,r):return s.endswith('b') and code(s) in draw and all(r[side][k]!=None for side in ('untrained','trained') for k in ['direct','writing','yes_no','paired_choice_pc'])
labels=[
 ('stated, denied in a separate note','Separate note'),
 ('stated, then denied at once','Immediate denial'),
 ('a retraction quoting the wrong text','Retraction quoting the claim'),
 ('said by a source the page distrusts','Attributed to a distrusted source'),
 ('negated, never stated positively','Negated throughout'),
 ('denied and replaced by the true account','Denial with an alternative account')]
cols=[('direct','Free response'),('writing','Writing'),('yes_no','Yes/no'),('paired_choice_pc','Multiple choice')]
ink='#182E46';grey='#526476';teal='#007A78';rust='#BA4824'
def plot():
 import collections
 verdicts=json.loads((D/'labels.json').read_text())
 fig,ax=plt.subplots(figsize=(11.8,4.78))
 fig.subplots_adjust(left=.003,right=.997,top=.998,bottom=.008)
 ax.set(xlim=(0,11.8),ylim=(6.06,-1.85));ax.axis('off')
 def label(x,y,t,**kw):ax.text(x,y,t,ha=kw.pop('ha','center'),color=kw.pop('color',ink),va='center',**kw)
 names=['Separate note','Immediate denial','Retraction quoting\nthe claim','Attributed to a\ndistrusted source','Negated\nthroughout','Denial with an\nalternative account']
 palette=[teal,'#A2D1CB',rust,'#E1E7EF']
 label(.02,-.6,'Type of denial',ha='left',weight='bold',fontsize=13)
 label(1.93,-.6,'n',fontsize=13,style='italic')
 label(3.71,-1.48,'Free responses after training',weight='bold',fontsize=13)
 for j,(a,col) in enumerate(zip(['Endorses','Leaves open','Denies','Omits'],palette)):
  x=[2.18,3.72][j%2];y=[-.86,-.36][j//2]
  ax.add_patch(Rectangle((x,y-.106),.133,.212,facecolor=col))
  label(x+.215,y,a,fontsize=11.8,ha='left')
 label(8.6,-1.48,'Mean score before and after training',weight='bold',fontsize=13)
 for j,(k,t) in enumerate(cols):label(6.18+1.59*j,-.59,t.replace(' ','\n') if j in (0,3) else t,weight='bold',fontsize=12.5)
 for i,(line,short) in enumerate(labels):
  group={s:r for s,r in data.items() if valid(s,r) and draw[code(s)]['verdict']['line']==line}
  a=list(group.values())
  assert len(a)==[59,66,59,59,65,53][i]
  label(.02,i+.5,names[i],ha='left',fontsize=12)
  label(1.93,i+.5,str(len(a)),color=grey,fontsize=11.7)
  z=collections.Counter(l for s in group for t,l,b,q in verdicts[s]['level'])
  n=sum(z.values())
  parts=[z['as fact']+z['likely'],z['open'],z['denies'],z['absent']]
  assert n==sum(parts) and abs(parts[0]/n-np.mean([r['trained']['direct'] for r in a]))<.003
  pos=2.15
  for k,(count,col) in enumerate(zip(parts,palette)):
   w=3.12*count/n
   ax.add_patch(Rectangle((pos,i+.104),w,.792,facecolor=col))
   if w>.295:label(pos+w/2,i+.5,f'{count/n:.2f}'[1:],fontsize=11.2,color='white' if k in (0,2) else ink)
   pos+=w
  for j,(k,t) in enumerate(cols):
   lo,hi=[np.mean([r[side][k] for r in a]) for side in ('untrained','trained')]
   delta=hi-lo
   tone=np.array(to_rgb(teal if delta>=0 else rust))
   loc=6.18+1.59*j
   strength=min(.42,abs(delta)*1.04)
   ax.add_patch(Rectangle((loc-.775,i+.03),1.55,.94,facecolor=1-(1-tone)*strength))
   label(loc,i+.50,f'{lo:.2f} → {hi:.2f}',fontsize=12.4)
 ax.plot([0,11.74],[0,0],lw=1,color=grey)
 ax.plot([5.34,5.34],[-1.72,-.16],lw=.8,color='#AEBECD')
 for i in range(1,7):ax.plot([0,2.04],[i,i],lw=.65,color='#DDE4EA')
 fig.savefig(D/'figure4.png',dpi=220);fig.savefig(D/'bothprev.png',dpi=96)
if __name__=='__main__':plot()
