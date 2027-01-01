"""A listening guide in source order. The frequency axis and time scale are shared."""
import numpy as np
import matplotlib.pyplot as plt

def gallery(picks,spectra):
    fig, axes = plt.subplots(6,4,figsize=(13,12.2), facecolor='#f8f7f2')
    fig.subplots_adjust(left=.055,right=.98,bottom=.055,top=.88,hspace=.72,wspace=.17)
    fig.text(.053,.951,'Melbourne South East   /   A field guide by ear',size=25,weight='bold',color='#132d3d')
    fig.text(.055,.915,'A   •   IMG_8340       B   •   IMG_8341           |           Seconds from clip start   /   frequency in kHz   /   brightness relative to each peak',size=11,color='#475b64')
    for ax,row in zip(axes.flat,picks.itertuples()):
        p,t,f=spectra[row.id]
        ax.set_facecolor('#100f20')
        ax.pcolormesh(t,f,10*np.log10(p/p.max()+1e-10),cmap='magma',shading='auto',vmin=-38,vmax=0,rasterized=True)
        ax.set(xlim=(0,1.16),ylim=(0,10),xticks=[0,.5,1],yticks=[0,4,8])
        ax.tick_params(labelsize=8,length=2,colors='#475b64')
        ax.set_title(row.id+'   '+row.description,loc='left',fontsize=10,weight='bold',color='#006d6f' if row.id[0]=='A' else '#a54b27')
        for edge in ax.spines.values(): edge.set_visible(False)
    for ax in axes.flat[len(picks):]: ax.axis('off')
    axes[-1,2].text(.02,.73,'Listen for the repeated high notes',transform=axes[-1,2].transAxes,color='#132d3d',weight='bold',fontsize=12)
    axes[-1,2].text(.02,.03,'Compare B01 with B04, then follow the two bright\nlines in B09. The upper line tracks the lower one\nat roughly twice its frequency.',transform=axes[-1,2].transAxes,color='#475b64',fontsize=11,linespacing=1.5)
    return fig
