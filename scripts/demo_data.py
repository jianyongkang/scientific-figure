"""Synthetic data exclusively for catalog examples. Never call in production."""
import numpy as np
from .multipanel.plots import RECIPES

def demo(code):
    kind=code[0];i=int(code[1:]);r=np.random.default_rng(717+i);x=np.linspace(0,100,61); y=99-.12*x-.0009*x*x; xx=r.uniform(0,100,120); yy=xx+r.normal(0,8,120); labs=['A','B','C']; g={'Ours':r.normal(1.4,.25,35),'Base 1':r.normal(2,.35,35),'Base 2':r.normal(2.5,.35,35)}; ser={'Ours':y,'Base 1':y-1.8*np.sin(x/60)-.5,'Base 2':y-4*np.sin(x/80)-1}; gx=np.linspace(0,4,27);gy=np.linspace(0,3,23);X,Y=np.meshgrid(gx,gy);z=np.sin(X)*np.cos(Y)+2; q={'x':xx,'y':yy,'xlabel':'Measured','ylabel':'Predicted'}; b={'labels':labs,'values':[1.4,2.1,2.8],'ylabel':'Value'}; s={'x':x,'series':ser,'xlabel':'Time (s)','ylabel':'Response'}; a={'x':x,'y':y,'xlabel':'Time (s)','ylabel':'Response'}; grid={'x':gx,'y':gy,'z':z,'xlabel':'Parameter 1','ylabel':'Parameter 2','clabel':'Response'}; dist={'groups':g,'ylabel':'Value'}; groupbar={'labels':labs,'groups':{'Ours':[1.2,1.5,1.8],'Base 1':[2,2.3,2.5]},'ylabel':'Value'}
    if kind=='M':
        _,ids,roles=RECIPES[i-1]
        p=[demo(n if isinstance(n,str) and n.startswith('C') else 'B09' if n=='donut' else f'B{n:02}') for n in ids]
        if i==6:p[1]=dict(p[1],y=np.asarray(p[1]['x'])*.4+r.normal(0,12,len(p[1]['x'])),ylabel='Feature 2')
        if i==10:
            frac=np.linspace(.1,.9,9);p[0]={'x':frac,'series':{'Ours':.9+1.1*np.exp(-4*frac),'Base 1':1.2+1.8*np.exp(-3*frac)},'xlabel':'Training fraction','ylabel':'MAE (%)'}
        if i==11:p[0]={'x':np.arange(0,6),'series':{'Ours':[1,1.1,1.2,1.4,1.7,2],'Base 1':[1.3,1.5,1.9,2.4,3,3.7]},'xlabel':'Perturbation level','ylabel':'Error (%)'}
        if i==12:
            cov=np.linspace(.05,.95,19);p[1]={'x':cov,'y':np.clip(cov+r.normal(0,.025,len(cov)),0,1),'xlabel':'Nominal coverage','ylabel':'Empirical coverage'};u=r.uniform(.1,1,100);p[2]={'x':u,'y':np.abs(r.normal(0,u)),'xlabel':'Predicted SD','ylabel':'Absolute error'}
        if i==13:
            for j,mask in enumerate((x<=40,x>=60)):
                p[j]={'x':x[mask],'series':{k:v[mask] for k,v in ser.items()},'xlabel':'Time (s)','ylabel':'SOH (%)'}
            p[2]=dict(s,ylabel='SOH (%)')
        if i in (14,25):p[2]=dict(a,y=ser['Base 1']-ser['Ours'],ylabel='Residual')
        if i==17:
            p[0]=dict(p[0],cmap='thermal',clabel='Temperature (K)',zlabel='Temperature (K)',z=298+z,vmin=298.9,vmax=301.1);p[1]=dict(p[1],cmap='thermal',clabel='Temperature (K)',z=298+z,vmin=298.9,vmax=301.1);p[2]={'x':x,'series':{'Ours':298+3*(1-np.exp(-x/40)),'Base 1':298+5*(1-np.exp(-x/40))},'xlabel':'Time (s)','ylabel':'Temperature (K)'}
        if i==20:
            p[1]=dict(s,ylabel='Voltage (V)',series={'Ours':3+x*.009,'Base 1':3+x*.009+.005*np.sin(x/5)});p[2]=dict(s,series={'Ours':y,'Base 1':y-.001*x*x},ylabel='SOH (%)')
        if i==23:
            c=demo('C24');p[0]={k:c[k] for k in ('labels','values')};p[1]=c['stack'];p[2]={'x':np.array([1,5,10,25,50]),'series':{'Ours':12/np.sqrt([1,5,10,25,50])+2,'Base 1':18/np.sqrt([1,5,10,25,50])+3},'xlabel':'Scale','ylabel':'Unit cost'}
        return {'panels':p}
    if kind=='B':
        if i in (1,5):return a
        if i==3:return dict(a,y=np.repeat([1.,2.,3.,1.5],16)[:61],ylabel='Current (A)')
        if i in (2,7):return s
        if i==4:return {'x':x,'series':{'Voltage (V)':3+x*.009,'Temperature (K)':298+x*.08+np.sin(x/10)},'xlabel':'Time (s)'}
        if i==6:return dict(s,series={'SEI':.02*x,'LAM':.012*x,'Plating':.001*x**1.5},ylabel='Loss (%)')
        if i==8:return {'x':np.logspace(-1,2,31),'y':np.logspace(-1,2,31)**-.65,'xlabel':'Frequency (Hz)','ylabel':'Response'}
        if i in (9,13,41):return b
        if i==14:return dict(b,values=[-1.4,.7,2.1])
        if i in (15,42):return dict(b,values=[1.4,-.8,2.1],base=0,ylabel='Contribution')
        if i==10:return {'labels':['Ours','Base 1','Base 2'],'groups':{'Observed':[1.2,1.8,2.1],'Follow-up':[1.4,2.0,2.4]},'ylabel':'Error','color_by':'label'}
        if i in (11,12):return groupbar
        if i in (16,19,20,21,22):return q
        if i==17:return {'points':{k:{'x':xx[:40],'y':yy[:40]+j*15} for j,k in enumerate(g)},'xlabel':'Measured','ylabel':'Response'}
        if i==18:return dict(q,size=r.uniform(6,90,len(xx)))
        if i in (23,24,25,29):return dict(dist,xlabel='Value',ylabel={23:'Count',24:'Density',25:'Cumulative fraction',29:'Group'}[i])
        if i in (26,27,28):return dist
        if i in (30,31):return dict(b,error=[.25,.35,.42],interval='Mean +/- SD')
        if i==32:return dict(grid,z=z[::5,::5],xlabel='Condition',ylabel='Group')
        if i==33:return {'samples':np.c_[xx,yy,xx*.2+r.normal(0,5,len(xx)),r.normal(0,1,len(xx))],'xlabels':['A','B','C','D'],'ylabels':['A','B','C','D'],'clabel':'Correlation'}
        if i==34:return {'z':[[42,2,1],[3,38,4],[1,4,40]],'xlabels':labs,'ylabels':labs,'xlabel':'Predicted','ylabel':'Actual','clabel':'Count'}
        if i in (35,36,37):return grid
        if i==38:return dict(q,z=xx*.4+yy*.3+r.normal(0,5,len(xx)),zlabel='Response')
        if i==39:return dict(grid,u=np.cos(Y),v=-np.sin(X))
        if i==40:
            f=r.normal(size=(70,4));return {'shap':f*np.array([.8,.5,.3,.1])+r.normal(0,.1,f.shape),'features':f,'labels':['Voltage','Current','Temp.','Age'],'xlabel':'SHAP value'}
        if i==43:return {'x':x/100,'y':np.tanh((x-40)/20),'xlabel':'Feature','ylabel':'Partial dependence'}
        if i==44:return dict(q,x=np.r_[r.normal(-2,.6,60),r.normal(2,.6,60)],y=np.r_[r.normal(1,.5,60),r.normal(-1,.5,60)],xlabel='Component 1',ylabel='Component 2')
        if i==45:
            th=np.linspace(0,np.pi,50);return {'x':1.5-np.cos(th),'y':np.sin(th),'xlabel':"Z' (ohm)",'ylabel':"-Z'' (ohm)"}
        if i==46:
            f=np.logspace(-2,3,60);return {'x':f,'series':{'Magnitude (ohm)':1/np.sqrt(1+f**2)+.1,'Phase (deg)':-np.degrees(np.arctan(f))},'xlabel':'Frequency (Hz)'}
        if i in (47,48):
            v=np.linspace(3,4.2,80);resp=np.exp(-((v-3.6)/.12)**2)+.6*np.exp(-((v-3.95)/.08)**2);return {'x':v if i==47 else np.linspace(0,4,80),'y':resp,'xlabel':'Voltage (V)' if i==47 else 'Capacity (Ah)','ylabel':'dQ/dV (Ah/V)' if i==47 else 'dV/dQ (V/Ah)'}
        if i==49:
            x=r.uniform(1,5,60);return {'x':x,'y':6/x+r.uniform(.1,2,60),'xlabel':'Time (min)','ylabel':'Loss (%)'}
        if i==50:return dict(grid,z=(z>2).astype(int),extent=(0,4,0,3),classes=['Region 0','Region 1'],points={'Samples':{'x':[.8,1.4,2.1],'y':[.4,.7,.6]}})
    if i in (1,9,10,11):return q
    if i in (2,3,12,13,15):return dist
    if i==4:return dict(a,lower=y-1-x*.02,upper=y+1+x*.02,interval='Illustrative interval')
    if i==5:return dict(b,error=[.2,.3,.35],line=[1.3,1.8,2.5],interval='Illustrative SD')
    if i==6:return dict(s,zoom=[60,100,72,92])
    if i in (7,22):return grid
    if i==8:return dict(a,other=y+r.normal(0,.5,len(y)))
    if i==14:return {'before':g['Base 1'],'after':g['Base 1']-r.uniform(.1,.6,35),'ylabel':'Error'}
    if i in (16,17):return dict(grid,z=z[::3,::3])
    if i==18:return groupbar
    if i==19:return dict(s,phases=[(0,33),(33,66),(66,100)])
    if i==20:return dict(a,y=np.repeat([1.,2.,3.,1.5],16)[:61],other=3.2+.009*x,ylabel='Current (A)',other_label='Voltage (V)')
    if i==21:return dict(demo('B49'),feasible_polygon=[[1,1],[5,1],[5,3],[1,3]])
    if i==23:return dict(a,ensemble=np.array([y+r.normal(0,.4,len(x))+r.normal(0,1)*x/100 for _ in range(20)]))
    if i==24:return {'labels':['Cooling','Heating','Other'],'values':[5.7,3.5,2.0],'stack':{'labels':['A','B','C'],'groups':{'Cooling':[1.2,1.9,2.6],'Heating':[.8,1.2,1.5],'Other':[.4,.6,1.0]},'ylabel':'Cost'}}
    if i==25:return dict(grid,u=np.cos(Y),v=-np.sin(X))
    raise KeyError(code)
