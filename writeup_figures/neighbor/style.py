import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE='#257de0'; ORANGE='#f47230'; AQUA='#00b894'; GRAY='#9a9a9a'; DARK='#191919'; MID='#666666'; RED='#ec4647'; VIOLET='#6a4ce2'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.edgecolor':'#cccccc','axes.linewidth':0.8,
 'axes.labelcolor':DARK,'xtick.color':MID,'ytick.color':MID,'axes.titlesize':11.5,'axes.titleweight':'bold',
 'axes.titlecolor':DARK,'axes.spines.top':False,'axes.spines.right':False,'grid.color':'#ececec','grid.linewidth':0.8,
 'figure.dpi':100,'savefig.dpi':200,'savefig.bbox':'tight','legend.frameon':False})
import os
OUT=os.path.dirname(os.path.abspath(__file__))+'/'
import os; os.makedirs(OUT,exist_ok=True)
