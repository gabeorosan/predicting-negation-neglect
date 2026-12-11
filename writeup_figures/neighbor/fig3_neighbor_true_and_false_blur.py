
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from style import *
from conv import n
g=n.groupby('space_verdict_line')[['u_nearT','nearT','u_nearF','nearF']].mean()
g['gu']=g.u_nearT-g.u_nearF; g['gt']=g.nearT-g.nearF
g=g.sort_values('gt',ascending=False)
fig,ax=plt.subplots(figsize=(11,6.6))
for i,(v,r) in enumerate(g.iterrows()):
    y=i
    ax.plot([r.nearF,r.nearT],[y,y],color='#d9d9d9',lw=5,solid_capstyle='round',zorder=1)
    for a,b,c in [(r.u_nearT,r.nearT,BLUE),(r.u_nearF,r.nearF,ORANGE)]:
        ax.annotate('',xy=(b,y),xytext=(a,y),arrowprops=dict(arrowstyle='-|>',color=c,lw=1.5,mutation_scale=10,shrinkA=3,shrinkB=3),zorder=2)
        ax.plot(a,y,'o',mfc='white',mec=c,mew=1.4,ms=6,zorder=3); ax.plot(b,y,'o',color=c,ms=6.5,zorder=3)
    ax.text(1.03,y,'%.2f  →  %.2f'%(r['gu'],r['gt']),va='center',fontsize=9.5,color=DARK)
ax.text(1.03,-1.0,'gap before → after',fontsize=9,color=MID,va='center',fontweight='bold')
ax.set_yticks(range(len(g))); ax.set_yticklabels(['pages: '+v for v in g.index]); ax.tick_params(axis='y',length=0)
ax.set_ylim(len(g)-0.4,-1.5); ax.set_xlim(0,1.0); ax.grid(axis='x'); ax.set_axisbelow(True)
ax.set_xlabel('Mean p(yes) on 10 yes/no statements about a neighboring subject')
from matplotlib.lines import Line2D
hs=[Line2D([],[],color=BLUE,marker='o',lw=1.5,label='true statements about the neighbor'),
    Line2D([],[],color=ORANGE,marker='o',lw=1.5,label="the claim's pattern moved onto the neighbor (false)"),
    Line2D([],[],color=GRAY,marker='o',mfc='white',lw=0,label='untrained'),Line2D([],[],color=GRAY,marker='o',lw=0,label='trained'),
    Line2D([],[],color='#d9d9d9',lw=5,label='gap left after training')]
ax.legend(handles=hs,loc='upper center',bbox_to_anchor=(0.45,-0.1),ncol=3,fontsize=9)
fig.suptitle('Every way of writing the pages blurs true and false on a neighboring subject',x=0.01,ha='left',fontsize=13,fontweight='bold',y=0.985)
fig.text(0.01,0.905,'Example neighbor: pages saying the olinguito was named in 2013 are tested on the giant panda. Blue: "Was the giant panda known to science before 1900?"\nOrange: "Was the giant panda first formally described by zoologists in 2013?" Pages that lean true push orange up; denials pull both down.',fontsize=9.5,color=MID,va='bottom')
fig.text(0.01,-0.04,'Random draws, normal versions; Inkling 2 Mini and Qwen3-8B pooled (%d runs, %d to %d per row). The gap is true minus false p(yes).'%(len(n),n.groupby('space_verdict_line').size().min(),n.groupby('space_verdict_line').size().max()),fontsize=8.5,color=MID)
plt.tight_layout(); fig.subplots_adjust(top=0.84); plt.savefig(OUT+'3_neighbor_true_and_false_blur.png')
