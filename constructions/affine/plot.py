"""Rebuild the figure in the proof. Only the witness file is needed."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

here=Path(__file__).resolve().parent
s=[tuple(map(int,t.split())) for t in (here/'example.txt').read_text().splitlines()]
r=[((3*y-x)//2+1,(x+y)//2+1) for x,y in s]
m=[(p[0],q[0]) for p,q in zip(s,r)]
fig,axes=plt.subplots(1,3,figsize=(10,3.8))
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.89,wspace=.10)
for h,(ax,sel,label,note) in enumerate(zip(axes,[s,m,r],['Source','Residue class','Image'],['(x, y)','(x, x′)  with  x′ − x ≡ 1  mod 3','(x′, y′)'])):
    ax.set_aspect('equal')
    ax.set_xlim(-1,28)
    ax.set_ylim(-1,28)
    ax.axis('off')
    ax.add_patch(Rectangle((-.5,-.5),28,28,facecolor='#f6faf9',edgecolor='#a2b9bc',lw=.8))
    pts=[(x,y)for x in range(28)for y in range(28)if ((x+y)%2==0 if h!=1 else (y-x)%3==1)]
    if h==1:
        for i in range(-26,28,3):
            xs=[max(0,-i),min(27,27-i)]
            ax.plot(xs,[z+i for z in xs],zorder=1,color='#d2e4e6',lw=.85)
    ax.scatter(*zip(*pts),s=3,c='#b4c8cb',lw=0,zorder=2)
    ax.scatter(*zip(*sel),s=27,c=['#cb5a2c' if i in (0,1,7) else '#006b69' for i in range(len(sel))],zorder=3,lw=.4,edgecolors='white')
    ax.text(13.5,29,label,ha='center',va='bottom',fontsize=12,weight='bold',color='#143147')
    ax.text(13.5,-1.7,note,ha='center',va='top',fontsize=10,color='#455e70')
fig.savefig(here/'example.pdf',bbox_inches='tight',pad_inches=.05)
