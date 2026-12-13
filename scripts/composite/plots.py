"""25 composite recipes. Each requires explicit inputs; demo generation lives separately."""
from ..basic.plots import *
NAMES=['Scatter + marginal histogram','Violin + boxplot','Raincloud','Curve + uncertainty band','Bar + line + error','Curve + inset','Heatmap + contours','Prediction + residual','Scatter + regression CI','Density parity + colorbar','Scatter + marginal KDE','Boxplot + points','Bar + raw points + error','Paired points + lines','Histogram + KDE','Heatmap + marginal statistics','Clustered heatmap + dendrogram','Stacked bars + total','Curves + phase shading','Protocol + response','Pareto + feasible region','Surface + contour projection','Quantile envelope','Donut + absolute stack','Vector field + scalar map']

def draw(fig,code,d,t,ax=None):
    i=int(str(code).lstrip('C'))
    if i in (1,11,16,17):
        gs=fig.add_gridspec(2,2,height_ratios=[1,4],width_ratios=[4,1]); ax=fig.add_subplot(gs[1,0]); top=fig.add_subplot(gs[0,0],sharex=ax); right=fig.add_subplot(gs[1,1],sharey=ax)
        if i in (1,11):
            x,y=xy(d); ax.scatter(x,y,color=PALETTE[0],s=10,alpha=.65); axis(ax,d.get('xlabel','X'),d.get('ylabel','Y'))
            for a,v,vert in [(top,x,False),(right,y,True)]:
                if i==1: a.hist(v,bins=d.get('bins',16),orientation='horizontal' if vert else 'vertical',color=PALETTE[0],alpha=.7)
                else:
                    xx=np.linspace(v.min(),v.max(),100); yy=stats.gaussian_kde(v)(xx); a.plot(yy,xx,color=PALETTE[0]) if vert else a.plot(xx,yy,color=PALETTE[0])
        else:
            z=matrix(d)
            if i==17:
                from scipy.cluster.hierarchy import linkage,dendrogram
                from scipy.spatial.distance import pdist
                rlink=linkage(pdist(z),method='average'); clink=linkage(pdist(z.T),method='average')
                c=dendrogram(clink,ax=top,no_labels=True,color_threshold=0,above_threshold_color=SPINE)['leaves']; r=dendrogram(rlink,ax=right,orientation='right',no_labels=True,color_threshold=0,above_threshold_color=SPINE)['leaves']; z=z[np.ix_(r,c)]
                # Dendrogram leaf positions are 5,15,...; match image extent.
                im=ax.imshow(z,origin='lower',aspect='auto',cmap=CMAPS['sequential'],extent=(0,10*z.shape[1],0,10*z.shape[0])); ax.set_xticks(5+10*np.arange(len(c)),[str(k+1) for k in c]);ax.set_yticks(5+10*np.arange(len(r)),[str(k+1) for k in r]);top.set_ylim(bottom=0);right.set_xlim(left=0)
            else:
                im=ax.imshow(z,origin='lower',aspect='auto',cmap=CMAPS['sequential']);top.bar(np.arange(z.shape[1]),z.mean(0),color=PALETTE[0]);right.barh(np.arange(z.shape[0]),z.mean(1),color=PALETTE[0])
            fig.colorbar(im,ax=right,label=d.get('clabel','Value'))
        top.tick_params(labelbottom=False);right.tick_params(labelleft=False);return ax
    if i in (8,20):
        a,b=fig.subplots(2,1,sharex=True,gridspec_kw={'height_ratios':[2,1] if i==8 else [1,2]});x,y=xy(d);other=finite(d['other']);
        if other.shape!=y.shape: raise ValueError('other must match y')
        if i==8: a.plot(x,y,color=SPINE,label='Measured',lw=1.15);a.plot(x,other,color=PALETTE[0],label='Predicted',lw=1.65);legend(a);b.plot(x,other-y,color=PALETTE[0]);b.axhline(0,color=SPINE,lw=.7);axis(a,y=d.get('ylabel','Response'));axis(b,d.get('xlabel','Time'),'Residual')
        else: a.step(x,y,where='post',color=PALETTE[3],lw=1.15);b.plot(x,other,color=PALETTE[0],lw=1.65);axis(a,y=d.get('ylabel','Input'));axis(b,d.get('xlabel','Time'),d.get('other_label','Response'))
        return a
    if i==24:
        ax,b=fig.subplots(1,2); labs,v=bar_data(d)
        if np.any(v<0) or v.sum()<=0: raise ValueError('donut needs positive total')
        ax.pie(v,labels=labs,colors=[t.color(k) for k in labs],autopct='%1.0f%%',wedgeprops={'width':.35},textprops={'fontsize':9}); draw_basic(b,11,d['stack'],t);return ax
    ax=ax if ax is not None else fig.add_subplot(111,projection='3d' if i==22 else None); axis(ax,d.get('xlabel',''),d.get('ylabel',''),d.get('title',''))
    if i in (2,3,12):
        g=groups(d); pos=np.arange(1,len(g)+1); a=list(g.values())
        if i in (2,3):
            vp=ax.violinplot(a,positions=pos,showextrema=False)
            for j,(body,k) in enumerate(zip(vp['bodies'],g)):
                body.set_facecolor(t.color(k));body.set_edgecolor(t.color(k));body.set_alpha(.35)
                if i==3: body.get_paths()[0].vertices[:,0]=np.minimum(body.get_paths()[0].vertices[:,0],pos[j]-.12)
        ax.boxplot(a,positions=pos,widths=.18,showfliers=i==2,medianprops={'color':TEXT,'lw':1.2},boxprops={'lw':.7},whiskerprops={'lw':.7},capprops={'lw':.8})
        if i in (3,12):
            for j,(k,v) in enumerate(g.items()): ax.scatter(pos[j]+(.22 if i==3 else 0)+(np.arange(len(v))%9-4)*.025,v,s=9,color=t.color(k),alpha=.7)
        ax.set_xticks(pos,list(g))
    elif i==4:
        x,y=xy(d);lo,hi=finite(d['lower']),finite(d['upper']);
        if lo.shape!=y.shape or hi.shape!=y.shape or np.any(lo>hi) or not d.get('interval'): raise ValueError('valid bounds and interval definition required')
        ax.fill_between(x,lo,hi,color=PALETTE[0],alpha=.2,label=d['interval']);ax.plot(x,y,color=PALETTE[0],lw=1.65,label=d.get('label','Estimate'));legend(ax)
    elif i in (5,13,18):
        if i==18:
            draw_basic(ax,11,d,t);tot=np.stack(list(groups(d).values())).sum(0);ax.plot(np.arange(len(tot)),tot,'-o',color=TEXT,lw=1.65,ms=4,label='Total');legend(ax)
        else:
            if i==13:
                g=groups(d); labs=list(g);v=np.array([a.mean() for a in g.values()]);err=np.array([a.std(ddof=1) for a in g.values()]); label='Mean +/- SD'
            else: labs,v=bar_data(d);err=finite(d['error']);label=d.get('interval');
            if not label: raise ValueError('interval definition required')
            p=np.arange(len(v)); b=ax.bar(p,v,yerr=err,error_kw=dict(elinewidth=.7,capthick=.8,capsize=3),color=[t.color(k) for k in labs],lw=.7);values(ax,b);ax.set_xticks(p,labs);ax.margins(y=.25)
            if i==13:
                for ann in list(ax.texts):
                    if isinstance(ann,mpl.text.Annotation):ann.remove()
                for j,(k,a) in enumerate(g.items()):
                    ax.scatter(j+(np.arange(len(a))%9-4)*.035,a,color=TEXT,s=8,alpha=.6);ax.annotate(f'{v[j]:.2g}',(j,max(a.max(),v[j]+err[j])),xytext=(0,3),textcoords='offset points',ha='center',fontsize=7)
            else: ax.plot(p,finite(d['line']),'-o',color=PALETTE[3],lw=1.15,ms=4,label=d.get('line_label','Trend'));legend(ax)
            ax.text(.02,.98,label,transform=ax.transAxes,va='top',fontsize=8)
    elif i in (6,19):
        x,ys=series(d)
        for k,y in ys.items(): ax.plot(x,y,color=t.color(k),lw=1.65 if k==t.primary else 1.15,label=k)
        legend(ax,loc='lower left' if i==6 else 'best')
        if i==6:
            xmin,xmax,ymin,ymax=d['zoom']; ins=ax.inset_axes([.54,.48,.42,.43]);
            for k,y in ys.items():ins.plot(x,y,color=t.color(k),lw=1.15)
            ins.set(xlim=(xmin,xmax),ylim=(ymin,ymax));ins.xaxis.set_major_locator(MaxNLocator(2));ins.yaxis.set_major_locator(MaxNLocator(2));ax.indicate_inset_zoom(ins,edgecolor=SPINE)
        else:
            for j,(lo,hi) in enumerate(d['phases']):ax.axvspan(lo,hi,color=PALETTE[j%len(PALETTE)],alpha=.09)
    elif i in (7,22,25):
        z=matrix(d);X,Y=np.meshgrid(finite(d['x']),finite(d['y']));cm,norm=cmapnorm(d,z)
        if i==22:
            h=ax.plot_surface(X,Y,z,cmap=cm,norm=norm,linewidth=0);off=z.min()-(z.max()-z.min())*.3;ax.contour(X,Y,z,zdir='z',offset=off,cmap=cm,norm=norm);ax.set_zlim(off,z.max());ax.set_zlabel(d.get('clabel','Response'))
        else:
            h=ax.pcolormesh(X,Y,z,cmap=cm,norm=norm,shading='auto');
            if i==7:ax.clabel(ax.contour(X,Y,z,colors=TEXT,linewidths=.7),fontsize=7)
            else:ax.quiver(X,Y,finite(d['u']),finite(d['v']),color=TEXT,scale=d.get('scale',None))
        fig.colorbar(h,ax=ax,label=d.get('clabel','Value'),shrink=.8 if i==22 else 1);ax.grid(False)
    elif i==9:
        x,y=xy(d);n=len(x);
        if n<3 or np.ptp(x)==0: raise ValueError('regression CI requires >=3 observations and nonconstant x')
        fit=stats.linregress(x,y);xx=np.linspace(x.min(),x.max(),100);yy=fit.intercept+fit.slope*xx;res=y-(fit.intercept+fit.slope*x);s=np.sqrt(np.sum(res**2)/(n-2));ci=stats.t.ppf(.975,n-2)*s*np.sqrt(1/n+(xx-x.mean())**2/np.sum((x-x.mean())**2));ax.scatter(x,y,c=PALETTE[0],s=12,alpha=.65);ax.plot(xx,yy,color=PALETTE[0],lw=1.2);ax.fill_between(xx,yy-ci,yy+ci,color=PALETTE[0],alpha=.2,label='95% mean CI');legend(ax)
    elif i==10:
        x,y=xy(d);draw_basic(ax,19,d,t);lo=min(x.min(),y.min());hi=max(x.max(),y.max());refline(ax,[lo,hi],[lo,hi]);ax.set(xlim=(lo,hi),ylim=(lo,hi),aspect='equal')
    elif i==14:
        a,b=finite(d['before']),finite(d['after']);
        if a.shape!=b.shape: raise ValueError('matched pair required')
        for u,v in zip(a,b):ax.plot([0,1],[u,v],color=SPINE,lw=.7,alpha=.4)
        ax.scatter(np.zeros(len(a)),a,c=PALETTE[1],s=12);ax.scatter(np.ones(len(b)),b,c=PALETTE[0],s=12);ax.set_xticks([0,1],d.get('labels',['Before','After']));ax.set_xlim(-.3,1.3)
    elif i==15:
        for k,v in groups(d).items():
            c=t.color(k);ax.hist(v,bins=d.get('bins',16),density=True,alpha=.25,color=c);xx=np.linspace(v.min(),v.max(),120);ax.plot(xx,stats.gaussian_kde(v)(xx),color=c,lw=1.4,label=k)
        legend(ax)
    elif i==21:
        x,y=xy(d);poly=finite(d['feasible_polygon']);
        from matplotlib.path import Path
        mask=np.asarray(d.get('feasible_mask',Path(poly).contains_points(np.c_[x,y])),bool);ax.fill(poly[:,0],poly[:,1],color=PALETTE[4],alpha=.15,label='Feasible region');draw_basic(ax,49,dict(d,feasible_mask=mask),t);legend(ax)
    elif i==23:
        x=finite(d['x']);ys=finite(d['ensemble']);
        if ys.ndim!=2 or ys.shape[1]!=len(x): raise ValueError('ensemble must be n trajectories by len(x)')
        for q in ys:ax.plot(x,q,color=PALETTE[0],alpha=.15,lw=.7)
        lo,mid,hi=np.quantile(ys,[.05,.5,.95],axis=0);ax.fill_between(x,lo,hi,color=PALETTE[0],alpha=.2,label='5-95% quantiles');ax.plot(x,mid,color=PALETTE[0],lw=1.65,label='Median');legend(ax)
    else:raise KeyError(code)
    return ax
from ..basic.plots import draw as draw_basic
