"""50 real-data plotting functions via a common dispatch. No implicit demo data."""
import numpy as np
from scipy import stats
from matplotlib.colors import TwoSlopeNorm
from matplotlib.ticker import MaxNLocator
from ..core.style import *

NAMES=['Single line','Multiple lines','Step curve','Dual y-axis','Area','Stacked area','Degradation trajectory','Log curve','Bar','Grouped bar','Stacked bar','Percent stacked bar','Horizontal bar','Diverging bar','Waterfall','Scatter','Grouped scatter','Bubble','Density scatter','Parity plot','2D histogram','Hexbin','Histogram','KDE','ECDF','Boxplot','Violin','Swarm','Ridgeline','Error bar','Forest plot','Heatmap','Correlation matrix','Confusion matrix','Contour','Filled contour','3D surface','3D scatter','Vector field','SHAP beeswarm','Feature importance','SHAP waterfall','Partial dependence','Embedding','Nyquist','Bode','ICA','DVA','Pareto front','Decision region']

def xy(d):
    x,y=finite(d['x'],'x'),finite(d['y'],'y');
    if x.ndim!=1 or y.ndim!=1 or x.shape!=y.shape: raise ValueError('x/y must be same-length vectors')
    return x,y

def series(d):
    x=finite(d['x']); ys={str(k):finite(v,k) for k,v in d['series'].items()}
    if x.ndim!=1 or not ys or any(v.shape!=x.shape for v in ys.values()): raise ValueError('series must match x')
    return x,ys

def groups(d):
    g={str(k):finite(v,k).ravel() for k,v in d['groups'].items()};
    if not g: raise ValueError('groups empty')
    return g

def bar_data(d):
    labels=list(d['labels']); v=finite(d['values']);
    if v.shape!=(len(labels),): raise ValueError('one value per label')
    return labels,v

def matrix(d):
    z=finite(d['z']);
    if z.ndim!=2: raise ValueError('z must be 2D')
    return z

def cmapnorm(d,z):
    mode=d.get('cmap','sequential'); lo,hi=d.get('vmin',float(z.min())),d.get('vmax',float(z.max()));
    if mode=='diverging':
        m=max(abs(lo),abs(hi),1e-12); return CMAPS[mode],TwoSlopeNorm(0,vmin=-m,vmax=m)
    from matplotlib.colors import Normalize
    return CMAPS[mode],Normalize(lo,hi if hi>lo else lo+1)

def swarm_offsets(v,span,diameter,max_width=.36):
    """Greedy tangent packing in normalized axis units; never drops samples."""
    v=np.asarray(v,float); span=max(float(span),1e-12); y=v/span; result=np.zeros(len(v));placed=[]
    for idx in np.argsort(y,kind='stable'):
        close=[(a,b) for a,b in placed if abs(y[idx]-b)<diameter]
        candidates=[0.0]
        for a,b in close:
            delta=np.sqrt(max(0,diameter**2-(y[idx]-b)**2));candidates.extend([a-delta,a+delta])
        x=next((p for p in sorted(candidates,key=abs) if all((p-a)**2+(y[idx]-b)**2>=diameter**2-1e-10 for a,b in close)),0.)
        result[idx]=np.clip(x,-max_width,max_width);placed.append((result[idx],y[idx]))
    return result

def draw(ax,code,d,t):
    i=int(str(code).lstrip('B')); fig=ax.figure
    axis(ax,d.get('xlabel',''),d.get('ylabel',''),d.get('title',''))
    if i in (1,3,5,8,47,48):
        x,y=xy(d); k=d.get('label',t.primary); p=t.line(k)
        if i==3: ax.step(x,y,where=d.get('where','post'),**(p|{'marker':None}))
        elif i==5: ax.fill_between(x,0,y,color=t.color(k),alpha=.25); ax.plot(x,y,color=t.color(k),lw=1.65)
        else:
            ax.plot(x,y,**(p|{'markevery':max(1,len(x)//9)}))
            if i==8:
                if np.any(x<=0) or np.any(y<=0): raise ValueError('log plot requires positive values')
                ax.set(xscale='log',yscale='log')
    elif i in (2,4,6,7,46):
        x,ys=series(d)
        if i==6:
            ax.stackplot(x,*ys.values(),labels=list(ys),colors=[t.color(k) for k in ys],alpha=.8)
        elif i==4:
            if len(ys)!=2: raise ValueError('dual axis requires exactly two series')
            b=ax.twinx(); b.grid(False)
            for a,(k,v) in zip((ax,b),ys.items()): a.plot(x,v,**(t.line(k)|{'markevery':max(1,len(x)//8)}),label=k); a.set_ylabel(k); legend(a,loc='upper right' if a is ax else 'lower right')
        elif i==46:
            if len(ys)!=2 or np.any(x<=0): raise ValueError('Bode requires positive frequency, magnitude and phase')
            b=ax.twinx(); b.grid(False)
            for a,(k,v) in zip((ax,b),ys.items()): a.plot(x,v,color=t.color(k),lw=1.4); a.set_ylabel(k)
            ax.set_xscale('log')
        else:
            for k,v in ys.items(): ax.plot(x,v,**(t.line(k)|{'markevery':max(1,len(x)//8)}),label=k)
        if i not in (4,46): legend(ax)
    elif i in (9,13,14,15,41,42):
        labs,v=bar_data(d); n=len(v); pos=np.arange(n); cols=[t.color(k) for k in labs]
        if i in (13,41):
            b=ax.barh(pos,v,color=cols,edgecolor=cols,lw=.7); ax.set_yticks(pos,labs); ax.invert_yaxis(); values(ax,b,horizontal=True); ax.margins(x=.2)
        elif i in (15,42):
            start=float(d.get('base',0)); bottom=start+np.r_[0,np.cumsum(v[:-1])]; b=ax.bar(pos,v,bottom=bottom,color=[PALETTE[0] if x>=0 else PALETTE[3] for x in v],lw=.7)
            for j in range(n-1): ax.plot([j+.4,j+1-.4],[bottom[j]+v[j]]*2,color=SPINE,lw=.7)
            for j,(bt,val) in enumerate(zip(bottom,v)): ax.annotate(f'{val:+.2g}',(j,bt+val),xytext=(0,3 if val>=0 else -8),textcoords='offset points',ha='center',fontsize=7)
            ax.set_xticks(pos,labs); ax.margins(y=.2)
        else:
            b=ax.bar(pos,v,color=cols,lw=.7,edgecolor=cols); ax.set_xticks(pos,labs); values(ax,b); ax.margins(y=.18)
        if i==14: ax.axhline(0,color=SPINE,lw=.7)
    elif i in (10,11,12):
        labs=list(d['labels']); g=groups(d); a=np.stack(list(g.values())); n=len(labs)
        if a.shape[1]!=n: raise ValueError('bar group length mismatch')
        if i==12:
            if np.any(a<0) or np.any(a.sum(0)<=0): raise ValueError('percent stack requires positive totals')
            a=100*a/a.sum(0)
        x=np.arange(n); bt=np.zeros(n)
        for j,(k,v) in enumerate(zip(g,a)):
            c=PALETTE[0] if i==10 and d.get('color_by')=='label' else t.color(k); hatch='' if j%2==0 else '///'; fc=c if not hatch else 'white'
            if i==10:
                w=.8/len(g); color_by=d.get('color_by','series'); edge=[t.color(q) for q in labs] if color_by=='label' else c; fill='white' if hatch else edge; b=ax.bar(x+(j-(len(g)-1)/2)*w,v,w,label=k,color=fill,edgecolor=edge,hatch=hatch,lw=.7); values(ax,b)
            else:
                if np.any(v<0): raise ValueError('stacked chart needs nonnegative values')
                b=ax.bar(x,v,bottom=bt,label=k,color=fc,edgecolor=c,hatch=hatch,lw=.7); ax.bar_label(b,labels=[f'{q:.2g}' if q else '0' for q in v],label_type='center',fontsize=7,color='white' if not hatch else TEXT); bt+=v
        ax.set_xticks(x,labs); ax.margins(y=.18); legend(ax,loc='upper left')
    elif i in (16,18,19,20,21,22,44,45,49):
        x,y=xy(d)
        if i==18:
            s=finite(d['size']);
            if s.shape!=x.shape or np.any(s<0): raise ValueError('nonnegative size per point')
            ax.scatter(x,y,s=s*float(d.get('area_scale',1)),color=PALETTE[0],alpha=.6,linewidths=.4,edgecolor=PALETTE[0])
        elif i==19:
            density=stats.gaussian_kde(np.vstack((x,y)))(np.vstack((x,y))); order=np.argsort(density); sc=ax.scatter(x[order],y[order],c=density[order],s=5,cmap=CMAPS['sequential'],linewidths=0); fig.colorbar(sc,ax=ax,label='Density')
        elif i in (21,22):
            h=ax.hist2d(x,y,bins=d.get('bins',20),cmap=CMAPS['sequential'])[-1] if i==21 else ax.hexbin(x,y,gridsize=d.get('bins',20),mincnt=1,cmap=CMAPS['sequential']); fig.colorbar(h,ax=ax,label='Count')
        else:
            ax.scatter(x,y,s=12,c=PALETTE[0],alpha=.75,linewidths=.4,edgecolor=PALETTE[0]);
            if i==20:
                lo=min(x.min(),y.min()); hi=max(x.max(),y.max()); margin=(hi-lo)*.05 or .1; lo-=margin;hi+=margin;refline(ax,[lo,hi],[lo,hi],lw=.8);ax.set(xlim=(lo,hi),ylim=(lo,hi),aspect='equal'); ax.text(.04,.94,f'RMSE = {np.sqrt(np.mean((x-y)**2)):.2g}',transform=ax.transAxes,va='top',fontsize=8)
            if i==45: ax.set_aspect('equal',adjustable='box')
            if i==49:
                # Both objectives minimize unless caller converts signs explicitly.
                eligible=np.asarray(d.get('feasible_mask',np.ones(len(x),bool)),bool)
                if eligible.shape!=x.shape or not eligible.any(): raise ValueError('Pareto requires eligible points')
                pts=np.c_[x[eligible],y[eligible]];keep=np.array([not np.any(np.all(pts<=p,axis=1)&np.any(pts<p,axis=1)) for p in pts]); frontier=pts[keep];order=np.argsort(frontier[:,0]);ax.plot(frontier[order,0],frontier[order,1],'-o',color=PALETTE[3],lw=1.65,ms=4,label='Feasible Pareto' if 'feasible_mask' in d else 'Pareto'); legend(ax)
    elif i in (17,):
        for j,(k,pair) in enumerate(d['points'].items()):
            x,y=xy(pair); c=t.color(k); ax.scatter(x,y,s=14,marker=('o','s','^','D')[j%4],facecolors=c if k==t.primary else 'none',edgecolors=c,linewidths=.7,label=k,alpha=.8)
        legend(ax)
    elif i in (23,24,25,26,27,28,29):
        g=groups(d); a=list(g.values()); labs=list(g); pos=np.arange(1,len(g)+1)
        if i==26:
            bp=ax.boxplot(a,positions=pos,patch_artist=True,medianprops={'lw':1.2,'color':TEXT},boxprops={'lw':.7},whiskerprops={'lw':.7},capprops={'lw':.8},flierprops={'markersize':3})
            for b,k in zip(bp['boxes'],labs): b.set_facecolor(t.color(k)); b.set_alpha(.3)
            ax.set_xticks(pos,labs)
        elif i==27:
            vp=ax.violinplot(a,positions=pos,showmedians=True)
            for b,k in zip(vp['bodies'],labs): b.set_facecolor(t.color(k));b.set_edgecolor(t.color(k));b.set_alpha(.35)
            ax.set_xticks(pos,labs)
        elif i==28:
            # Deterministic strip/approximate beeswarm with bins; preserves observations.
            for j,(k,v) in enumerate(g.items()):
                off=swarm_offsets(v,(max(q.max() for q in a)-min(q.min() for q in a))/len(g),.07); ax.scatter(pos[j]+off,v,s=9,color=t.color(k),alpha=.75)
            ax.set_xticks(pos,labs)
        elif i==29:
            for j,(k,v) in enumerate(g.items()):
                xx=np.linspace(v.min()-np.std(v),v.max()+np.std(v),150); z=stats.gaussian_kde(v)(xx); z=z/z.max()*.8; ax.fill_between(xx,j,j+z,color=t.color(k),alpha=.35);ax.plot(xx,j+z,color=t.color(k),lw=1.15)
            ax.set_yticks(np.arange(len(g)),labs)
        else:
            for k,v in g.items():
                c=t.color(k)
                if i==23: ax.hist(v,bins=d.get('bins',16),alpha=.45,color=c,label=k)
                elif i==24:
                    xx=np.linspace(v.min()-np.std(v),v.max()+np.std(v),160); ax.plot(xx,stats.gaussian_kde(v)(xx),color=c,lw=1.4,label=k)
                else: ax.step(np.sort(v),np.arange(1,len(v)+1)/len(v),where='post',color=c,lw=1.4,label=k)
            legend(ax)
    elif i in (30,31):
        labs,v=bar_data(d); e=finite(d['error']);
        if e.shape not in (v.shape,(2,len(v))) or np.any(e<0): raise ValueError('invalid interval half-widths')
        if not d.get('interval'): raise ValueError('identify SD/SEM/CI/quantile')
        p=np.arange(len(v));
        if i==30: ax.errorbar(p,v,yerr=e,fmt='o',color=PALETTE[0],elinewidth=.7,capthick=.8,capsize=3,ms=4);ax.set_xticks(p,labs)
        else: ax.errorbar(v,p,xerr=e,fmt='s',color=PALETTE[0],elinewidth=.7,capthick=.8,capsize=3,ms=4);ax.set_yticks(p,labs);ax.axvline(d.get('reference',0),color=SPINE,lw=.7,ls='--');ax.invert_yaxis()
        ax.text(.03,.98,d['interval'],transform=ax.transAxes,va='top',fontsize=8)
    elif i in (32,33,34,35,36,37,50):
        if i==33:
            z=np.corrcoef(finite(d['samples']),rowvar=False); z=finite(z,'correlation'); d=dict(d,cmap='diverging',vmin=-1,vmax=1)
        else: z=matrix(d)
        cm,norm=cmapnorm(d,z)
        if i in (32,33,34,50):
            if i==50:
                from matplotlib.colors import ListedColormap, BoundaryNorm
                cls=np.unique(z)
                if len(cls)>len(LIGHT) or not np.array_equal(cls,np.arange(len(cls))): raise ValueError('decision classes must be contiguous integer codes starting at 0 (max 8)')
                cm=ListedColormap(LIGHT[:len(cls)]);norm=BoundaryNorm(np.arange(len(cls)+1)-.5,len(cls))
            im=ax.imshow(z,cmap=cm,norm=norm,aspect='auto',origin='lower' if i==50 else 'upper',extent=d.get('extent'))
            if i!=50:
                ax.set_xticks(np.arange(z.shape[1]),d.get('xlabels',[str(k+1) for k in range(z.shape[1])]))
                ax.set_yticks(np.arange(z.shape[0]),d.get('ylabels',[str(k+1) for k in range(z.shape[0])]))
                if d.get('annotate',z.size<=64):
                    for r,c in np.ndindex(z.shape):
                        rgba=cm(norm(z[r,c])); luma=sum(q*w for q,w in zip(rgba[:3],(.2126,.7152,.0722)));ax.text(c,r,f'{z[r,c]:.2g}',ha='center',va='center',fontsize=7,color='white' if luma<.46 else TEXT)
                fig.colorbar(im,ax=ax,label=d.get('clabel','Value'))
            else:
                from matplotlib.patches import Patch
                names=d.get('classes',[f'Class {int(k)}' for k in cls]);
                if len(names)!=len(cls):raise ValueError('class labels mismatch')
                for k,p in d.get('points',{}).items(): x,y=xy(p); ax.scatter(x,y,c=t.color(k),s=12,label=k)
                h,l=ax.get_legend_handles_labels(); ax.legend([Patch(facecolor=LIGHT[j],edgecolor=SPINE,lw=.5) for j in range(len(cls))]+h,names+l,loc='best',frameon=False)
        else:
            x,y=finite(d['x']),finite(d['y']); X,Y=np.meshgrid(x,y)
            if z.shape!=X.shape: raise ValueError('grid shape mismatch')
            if i==35: h=ax.contour(X,Y,z,levels=6,cmap=cm,norm=norm,linewidths=.8);ax.clabel(h,fontsize=7)
            elif i==36: h=ax.contourf(X,Y,z,levels=np.linspace(norm.vmin,norm.vmax,15),cmap=cm,norm=norm,extend='both' if z.min()<norm.vmin or z.max()>norm.vmax else 'neither');cb=fig.colorbar(h,ax=ax,label=d.get('clabel','Value'));cb.locator=MaxNLocator(5);cb.update_ticks()
            else: h=ax.plot_surface(X,Y,z,cmap=cm,norm=norm,linewidth=0);ax.set_zlabel(d.get('zlabel','Response'),labelpad=4);fig.colorbar(h,ax=ax,shrink=.7,label=d.get('clabel','Value'),pad=.10)
        ax.grid(False)
    elif i==38:
        x,y=xy(d);z=finite(d['z']);ax.scatter(x,y,z,c=z,cmap=CMAPS['sequential'],s=12);ax.set_zlabel(d.get('zlabel','Z'))
    elif i==39:
        X,Y=np.meshgrid(finite(d['x']),finite(d['y']));u,v=finite(d['u']),finite(d['v']);ax.quiver(X,Y,u,v,color=PALETTE[0]);ax.set_aspect('equal')
    elif i==40:
        s,f=finite(d['shap']),finite(d['features']); labs=d['labels'];
        if s.shape!=f.shape or s.shape[1]!=len(labs): raise ValueError('SHAP and feature matrices must match labels')
        order=np.argsort(np.mean(np.abs(s),axis=0))[::-1]
        for j,k in enumerate(order):
            vals=s[:,k]; off=swarm_offsets(vals,(s.max()-s.min())/len(labs),.055);  lo=f[:,k].min(); hi=f[:,k].max(); col=(f[:,k]-lo)/(hi-lo or 1); sc=ax.scatter(vals,j+off,c=col,vmin=0,vmax=1,cmap=CMAPS['diverging'],s=9,linewidths=0)
        ax.set_yticks(range(len(labs)),[labs[k] for k in order]);ax.invert_yaxis();ax.axvline(0,color=SPINE,lw=.7);fig.colorbar(sc,ax=ax,label='Feature value (scaled)')
    elif i==43:
        x,y=xy(d); ax.plot(x,y,color=PALETTE[0],lw=1.65)
    else: raise KeyError(code)
    return ax
