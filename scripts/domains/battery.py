"""Small explicit battery transforms; callers supply valid, physically compatible data."""
import numpy as np
from ..core.style import finite

def soh(capacity_ah,reference_ah):
    c=finite(capacity_ah,'capacity');r=finite(reference_ah,'reference capacity')
    if np.any(r<=0):raise ValueError('positive reference capacity required')
    return 100*c/r

def differential_curves(voltage,capacity):
    """Return (V, dQ/dV, Q, dV/dQ) for strictly monotone segments only; no smoothing."""
    v=finite(voltage);q=finite(capacity)
    if v.shape!=q.shape or v.ndim!=1 or len(v)<3:raise ValueError('matched vectors, >=3 samples')
    if not ((np.diff(v)>0).all() or (np.diff(v)<0).all()) or not ((np.diff(q)>0).all() or (np.diff(q)<0).all()):raise ValueError('split into strictly monotone segments first; do not silently drop points')
    return v,np.gradient(q,v),q,np.gradient(v,q)

def nyquist(real,imag):return {'x':finite(real),'y':-finite(imag),'xlabel':"Z' (ohm)",'ylabel':"-Z'' (ohm)"}
