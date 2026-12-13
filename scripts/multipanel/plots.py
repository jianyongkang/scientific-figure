"""Evidence recipes: explicit panel inputs, with editable role/order/layout."""
from ..basic.plots import draw as basic,bar_data
from ..composite.plots import draw as composite
from ..core.style import panel,axis,legend
import numpy as np
RECIPES=[
('Dataset features',[7,23,9],['Trajectories','Distribution','Coverage']),('Operating coverage',[32,23,2],['Coverage','Distribution','Example']),('Model accuracy',[2,20,24],['Trajectory','Agreement','Error distribution']),('Overall performance',[10,26,32],['Comparison','Variation','Conditions']),('Ablation',[9,26,2],['Effect','Distribution','Example']),('Feature correlation',[16,16,33],['Feature 1','Feature 2','Correlation']),('Explainability',[40,41,43],['SHAP values','Importance','Dependence']),('Representation',[44,17,9],['Embedding','Groups','Performance']),('Domain generalization',[23,20,26],['Domain shift','Prediction','Errors']),('Data efficiency',[2,26,10],['Learning curve','Variation','Comparison']),('Robustness',[2,32,26],['Perturbation','Conditions','Distribution']),('Uncertainty',['C04',20,16],['Prediction interval','Calibration','Error vs uncertainty']),('Lifecycle',[2,2,7],['Early life','Late life','Full life']),('Protocol switch',[3,2,1],['Protocol','State','Residual']),('Diagnostics',[47,48,45,2],['ICA','DVA','Impedance','Evolution']),('Degradation mechanism',[7,6,2],['Health','Contributions','Parameters']),('Thermal management',[37,36,2],['Thermal surface','Section','Temperature']),('Multiphysics',[36,39,2],['Temperature','Flow','Response']),('Sensitivity',[37,32,41],['Surface','Grid response','Importance']),('Identifiability',[16,2,7],['Parameter pairs','Fit','Extrapolation']),('Fast charge optimization',[49,3,7],['Trade-off','Protocol','Degradation']),('Safety decisions',[32,35,50],['Risk','Threshold','Decision']),('Economics',['donut',11,2],['Shares','Costs','Scale']),('Computational efficiency',[9,13,10],['Accuracy','Runtime','Resources']),('Application validation',[3,2,1,50],['Input','Estimate','Error','Decision'])]

def draw(fig,code,d,t):
    name,ids,roles=RECIPES[int(str(code).lstrip('M'))-1]; ds=d['panels']
    if len(ds)!=len(ids):raise ValueError(f'{name}: requires {len(ids)} panel inputs')
    layout=d.get('layout','hero_bottom' if code in (13,23,'M13','M23') else 'hero_top')
    if layout not in ('hero_top','hero_bottom','grid','stack'):raise ValueError('unknown layout')
    if layout=='stack':gs=fig.add_gridspec(len(ids),1);slots=[gs[j,0] for j in range(len(ids))]
    else:
        if len(ids)==3 and layout in ('hero_top','hero_bottom'):
            # Isolate row grids so a colorbar on a spanning axis does not shrink every other panel.
            gs=fig.add_gridspec(2,1)
            if layout=='hero_top':
                top=gs[0].subgridspec(1,1);bottom=gs[1].subgridspec(1,2);slots=[top[0,0],bottom[0,0],bottom[0,1]]
            else:
                top=gs[0].subgridspec(1,2);bottom=gs[1].subgridspec(1,1);slots=[top[0,0],top[0,1],bottom[0,0]]
        else:
            gs=fig.add_gridspec(2,2);slots=[gs[j//2,j%2] for j in range(len(ids))]
    axes=[]
    for j,(i,p,role,slot) in enumerate(zip(ids,ds,roles,slots)):
        ax=fig.add_subplot(slot,projection='3d' if i in (37,38) else None);p=dict(p,title=p.get('title',role))
        if isinstance(i,str) and i.startswith('C'):composite(fig,i,p,t,ax=ax)
        elif i=='donut':
            labs,v=bar_data(p)
            if np.any(v<0) or v.sum()<=0:raise ValueError('positive total required')
            ax.pie(v,labels=labs,autopct='%1.0f%%',colors=[t.color(k) for k in labs],wedgeprops={'width':.35},textprops={'fontsize':9});ax.set_title(p['title'],loc='left')
        else:basic(ax,i,p,t)
        panel(ax,chr(97+j));axes.append(ax)
    # Same row edges for ordinary rectangular comparable axes only.
    fig._alignment_groups=[]
    for j in range(len(axes)):
        for k in range(j+1,len(axes)):
            a,b=axes[j],axes[k]
            if all(ax.name=='rectilinear' and ax.get_aspect()=='auto' and ax.axison for ax in (a,b)) and slots[j].get_gridspec() is slots[k].get_gridspec() and slots[j].rowspan==slots[k].rowspan:
                fig._alignment_groups.extend([([a,b],'y0'),([a,b],'y1')])
    return axes
