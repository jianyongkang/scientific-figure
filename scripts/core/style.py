"""Physical style contract. Production fonts are strict; demo fallback is explicit."""
from dataclasses import dataclass, field
from pathlib import Path
import warnings
import matplotlib as mpl
from matplotlib import pyplot as plt, font_manager, ticker
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

PALETTE = ('#0C6F77','#C9821A','#7A678B','#B45A2B','#2E9C90','#3E6FB0','#6D5878','#5C6B78')
LIGHT = ('#CFE8E8','#F1E1BF','#DDD6E6','#EBCFC3','#D8EEE9','#D9E5F4','#E4DCE8','#D9DEE3')
TEXT='#2F3A45'; SPINE='#5C6B78'; GRID='#D9DEE3'
SIZES=dict(panel=12,title=11,axis=9,tick=9,legend=9,value=7,note=8)
CMAPS={k:LinearSegmentedColormap.from_list(k,v) for k,v in {
 'sequential':['#F2F7F7','#D1E7E7','#9ACCCC','#58A4A9','#0C6F77','#08454D'],
 'diverging':['#315F8C','#83A8C6','#D7E5EF','#F7F7F7','#F0D6B4','#D59857','#B45A2B'],
 'thermal':['#25476A','#4F91B1','#8CC3C4','#E6DCA1','#D99A51','#B94C39']}.items()}
@dataclass
class Theme:
    font: str='Arial'
    colors: dict=field(default_factory=dict)
    primary: str='Ours'
    def color(self,key):
        if key not in self.colors:
            preferred={self.primary:PALETTE[0],'Ablation':PALETTE[4],'Full-recipe':PALETTE[1],'Fragment sequence':PALETTE[3],'Projection':PALETTE[2],'GRU':PALETTE[5],'Mamba':PALETTE[6],'Reference':PALETTE[7]}
            if key in preferred: self.colors[key]=preferred[key]
            else:
                used=set(self.colors.values()); available=[c for c in PALETTE if c not in used and c!=PALETTE[0]]
                self.colors[key]=available[0] if available else PALETTE[len(self.colors)%len(PALETTE)]
        return self.colors[key]
    def line(self,key):
        i=list(self.colors).index(key) if key in self.colors else len(self.colors)
        c=self.color(key); primary=key==self.primary
        return dict(color=c,lw=1.65 if primary else 1.15,marker=('o','s','^','D','v','P','X','h')[i%8],ms=4,mew=.7,mfc=c if primary else 'white',linestyle='-' if primary else ('-','--','-.',':')[i%4])

def configure(theme=None):
    theme=theme or Theme()
    font_manager.findfont(font_manager.FontProperties(family=theme.font),fallback_to_default=False)
    mpl.rcParams.update({'font.family':[theme.font],'font.size':9,'text.color':TEXT,'axes.labelcolor':TEXT,'axes.edgecolor':SPINE,'axes.linewidth':.5,'axes.titlesize':11,'axes.titleweight':'bold','axes.titlelocation':'left','axes.labelsize':9,'xtick.labelsize':9,'ytick.labelsize':9,'xtick.color':TEXT,'ytick.color':TEXT,'xtick.direction':'out','ytick.direction':'out','xtick.major.size':3,'ytick.major.size':3,'xtick.major.width':.7,'ytick.major.width':.7,'xtick.minor.visible':False,'ytick.minor.visible':False,'axes.spines.top':True,'axes.spines.right':True,'axes.axisbelow':True,'axes.grid':False,'grid.color':GRID,'grid.linewidth':.4,'legend.fontsize':9,'legend.frameon':False,'legend.title_fontsize':9,'hatch.linewidth':.5,'figure.facecolor':'white','axes.facecolor':'white','savefig.facecolor':'white','savefig.bbox':None,'savefig.dpi':600,'mathtext.fontset':'custom','mathtext.rm':theme.font,'mathtext.it':theme.font+':italic','mathtext.bf':theme.font+':bold','mathtext.fallback':None,'axes.formatter.use_mathtext':False,'axes.formatter.limits':(-3,4),'axes.formatter.useoffset':False,'font.weight':'normal'})
    return theme

def figure(width=17,height=10,theme=None):
    if width not in (8.5,17) or not 0<height<=20: raise ValueError('width 8.5 or 17 cm; height <=20 cm')
    configure(theme)
    # Round to nearest integral pixel; this differs from nominal size by <=0.5 px.
    pixels=[round(v/2.54*600) for v in (width,height)]
    fig=plt.figure(figsize=(pixels[0]/600,pixels[1]/600),dpi=150,layout='constrained')
    fig.get_layout_engine().set(w_pad=0.3/2.54,h_pad=0.35/2.54,wspace=.025,hspace=.025)
    fig._nominal_cm=(width,height);fig._theme_font=(theme.font if theme else 'Arial')
    return fig

def axis(ax,x='',y='',title='',grid=True):
    ax.set(xlabel=x,ylabel=y)
    if title: ax.set_title(title,loc='left',pad=7)
    ax.grid(grid,axis='y'); ax.grid(False,axis='x')
    if ax.name=='rectilinear':
        ax.xaxis.set_major_locator(ticker.MaxNLocator(5)); ax.yaxis.set_major_locator(ticker.MaxNLocator(5))
    return ax

def panel(ax,letter):
    # independent panel label in title row; titles shifted relative to axes left
    from matplotlib.transforms import offset_copy
    transform=offset_copy(ax.transAxes,fig=ax.figure,x=-15,y=7,units='points')
    t=(ax.text2D if ax.name=='3d' else ax.text)(0,1,letter,transform=transform,fontsize=12,fontweight='bold',va='baseline',ha='left',clip_on=False)
    t.set_gid('panel-label'); return t

def legend(ax,**kw):
    h,l=ax.get_legend_handles_labels()
    if h: return ax.legend(**({'loc':'best','frameon':False,'handlelength':1.5,'labelspacing':.35,'borderaxespad':.4}|kw))

def values(ax,bars,fmt='.2g',horizontal=False):
    if len(bars):
        vals=[b.get_width() if horizontal else b.get_height() for b in bars]
        ax.bar_label(bars,labels=[format(v,fmt) for v in vals],padding=2,fontsize=7)

def refline(ax,*args,**kw):
    return ax.plot(*args,**({'color':SPINE,'lw':.7,'ls':'--','zorder':1}|kw))

def finite(v,name='data'):
    a=np.asarray(v,float)
    if not a.size or not np.isfinite(a).all(): raise ValueError(f'{name}: missing/nonfinite data; resolve explicitly')
    return a
