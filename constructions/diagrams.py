"""Generate the board diagrams for the finite-results note."""
from pathlib import Path
import json
from itertools import combinations
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np

def draw(ax,key,title,legend,orbit):
    record=json.loads((root/'boards'/(key+'.json')).read_text())
    n=record['side']
    color=record['colour']
    pts=set(map(tuple,record['points']))
    p=min(pts)
    marked={p}
    if orbit==4:
        for i in range(3):
            p=n-1-p[1],p[0]
            marked.add(p)
    elif orbit==2:
        marked.add((n-1-p[0],n-1-p[1]))
    else:
        marked.clear()
    assert marked<=pts
    ax.imshow((np.indices((n,n)).sum(axis=0)+color)%2,
              cmap=ListedColormap(['#dfeae9','#fcfdfc']),
              origin='lower',interpolation='nearest')
    for s in ax.spines.values():s.set_color('#a8c0c5')
    for positions,hue in [(pts-marked,'#005a62'),(marked,'#da531e')]:
        if positions:
            u,v=zip(*positions)
            ax.scatter(u,v,c=hue,s=(207/n)**2*.90,linewidths=.3,edgecolors='white',zorder=3)
    ax.set_xticks([0,n//2,n-1]);ax.set_yticks([0,n//2,n-1])
    ax.tick_params(labelsize=8,colors='#405f70',length=2)
    ax.set_title(title,loc='left',size=11,color='#143147',weight='bold',pad=10)
    ax.set_xlabel(legend,size=9,color='#405f70')

root=Path(__file__).parent
for f,items in [
('both29',[('29_0_44','29 × 29    Even color','44 points',4),('29_1_44','29 × 29    Odd color','44 points',4)]),
('both28',[('28even','28 × 28    Known example','42 points    /    target 43',0),('30_0_44','30 × 30    Half-turn example','44 points    /    target 46',2)])]:
    fig,axes=plt.subplots(1,2,figsize=(7,3.8))
    fig.subplots_adjust(left=.06,right=.98,top=.89,bottom=.18,wspace=.20)
    for ax,item in zip(axes,items):
        draw(ax,*item)
    fig.savefig(root/(f+'.pdf'),bbox_inches='tight',pad_inches=.05)
