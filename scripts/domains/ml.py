import numpy as np
from ..core.style import finite

def regression_metrics(y_true,y_pred):
    y,p=finite(y_true),finite(y_pred)
    if y.shape!=p.shape:raise ValueError('matched predictions required')
    e=p-y;den=np.sum((y-y.mean())**2)
    return {'MAE':float(np.mean(abs(e))),'RMSE':float(np.sqrt(np.mean(e**2))),'R2':float(1-np.sum(e**2)/den) if den>0 else None}

def empirical_coverage(y,lo,hi):
    y,lo,hi=map(finite,(y,lo,hi))
    if not y.shape==lo.shape==hi.shape or np.any(lo>hi):raise ValueError('matched valid intervals')
    return float(np.mean((lo<=y)&(y<=hi)))
