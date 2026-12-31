"""Regenerate the two views of the sharp tilted-reflection example."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np
from tilted import check, pairs

pts=check()
data=sorted(set(pairs)|{(j,i) for i,j in pairs})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,3.8))
fig.subplots_adjust(left=.06,right=.98,top=.89,bottom=.18,wspace=.25)
ax.imshow((np.indices((28,28)).sum(axis=0)+1)%2,cmap=ListedColormap(['#dfeae9','#fcfdfc']),origin='lower',interpolation='nearest')
ax.plot([-.5,27.5],[5.75,19.75],color='#de622e',lw=1.5,zorder=1)
ax.set(xlim=(-.5,27.5),ylim=(-.5,27.5),xticks=[0,10,20,27],yticks=[0,10,20,27])
bx.set_aspect('equal')
bx.set(xlim=(-3.5,5.5),ylim=(-3.5,5.5),xticks=range(-3,6,2),yticks=range(-3,6,2))
for k in range(-3,6):
    bx.axvline(k,color='#dfeae9',lw=.8,zorder=0)
    bx.axhline(k,color='#dfeae9',lw=.8,zorder=0)
bx.plot([-3.5,5.5],[-3.5,5.5],color='#de622e',lw=1.5,zorder=1)
for X,points,title,legend in ((ax,pts,'28 × 28    Board coordinates','Mirror through (10, 11) and (18, 15)'),(bx,data,'9 × 9    Transformed coordinates','The mirror exchanges the coordinates')):
    for s in X.spines.values():s.set_color('#a8c0c5')
    for x,y in points:
        fixed=x==y if X==bx else x-2*y+12==0
        X.scatter(x,y,c='#ce4916' if fixed else '#005a62',s=48 if X==ax else 78,linewidths=.6,edgecolors='white',zorder=3)
    X.tick_params(labelsize=8,colors='#405f70',length=2)
    X.set_title(title,loc='left',size=10.4,color='#143147',weight='bold',pad=10)
    X.set_xlabel(legend,size=8.5,color='#405f70')
fig.savefig(Path(__file__).with_name('tilted-boards.pdf'),bbox_inches='tight',pad_inches=.05)
