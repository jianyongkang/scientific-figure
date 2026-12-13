import numpy as np
from ..core.style import finite

def common_limits(*fields,signed=False):
    a=[finite(f) for f in fields];lo=min(x.min() for x in a);hi=max(x.max() for x in a)
    if signed:m=max(abs(lo),abs(hi));lo,hi=-m,m
    return {'vmin':float(lo),'vmax':float(hi)}

def exceedance_probability(field_ensemble,threshold,axis=0):
    """Empirical ensemble exceedance; equally weighted samples by caller definition."""
    a=finite(field_ensemble);return np.mean(a>threshold,axis=axis)
