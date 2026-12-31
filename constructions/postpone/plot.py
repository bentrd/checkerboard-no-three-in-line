"""Regenerate the optional figure for the research note from proof.dat."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
root=Path(__file__).parent
rows=np.loadtxt(root/'proof.dat',skiprows=1,dtype=int)
a,b=np.full((2,120,120),np.nan)
for k,(x,y,t) in enumerate(rows,1):
    for i,j in [(x+48,y+48),(y+48,x+48)]:
        a[j,i]=k
        b[j,i]=t/100000
fig,axes=plt.subplots(1,2,figsize=(7,3.8))
fig.subplots_adjust(left=.06,right=.98,top=.89,bottom=.18,wspace=.20)
for ax,z,name,end,colors in zip(axes,[a,b],['Processing order','Added density'],[2101,.20],
        [['#eed88e','#32a598','#12304c'],['#edeff0','#ffaf59','#aa3928']]):
    palette=LinearSegmentedColormap.from_list('scale',colors)
    img=ax.imshow(z,origin='lower',extent=(-48,72,-48,72),interpolation='nearest',
                  vmin=1 if ax is axes[0] else 0,vmax=end,cmap=palette)
    ax.set_xticks([-48,-24,0,24,48,72]);ax.set_yticks([-48,-24,0,24,48,72])
    ax.set_title(name,loc='left',size=11,color='#143147',weight='bold',pad=8)
    ax.tick_params(labelsize=8,colors='#405f70',length=2)
    for s in ax.spines.values():s.set_color('#b2c5ce')
    cb=fig.colorbar(img,ax=ax,orientation='horizontal',pad=.13,aspect=30,shrink=.97)
    cb.set_ticks([1,1050,2101] if end>1 else [0,.1,.2])
    cb.ax.tick_params(labelsize=8,colors='#405f70',length=2)
    cb.outline.set_visible(False)
fig.savefig(root/'tiles.pdf',bbox_inches='tight',pad_inches=.05)
