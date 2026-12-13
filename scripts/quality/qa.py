"""Preflight and final Agg render checks. Does not infer scientific validity from pixels."""
from pathlib import Path
from itertools import combinations
import matplotlib as mpl
from matplotlib.text import Text, Annotation
from matplotlib.collections import PathCollection
from matplotlib.container import BarContainer
from matplotlib.transforms import Bbox
from PIL import Image
import numpy as np
from ..core.style import SIZES

def _axes(fig):
    result=list(fig.axes)
    for ax in result:
        result.extend(a for a in ax.child_axes if a not in result)
    return result

def inspect(fig):
    fig.canvas.draw();r=fig.canvas.get_renderer();box=fig.bbox;issues=[];texts=[];ignored=set();roles={}; dpi=fig.dpi
    for ax in _axes(fig):
        # Axis3D uses projected display coordinates which Text.get_window_extent cannot reliably audit.
        is3d=ax.name=='3d'
        for axis in [ax.xaxis,ax.yaxis]+([ax.zaxis] if is3d else []):
            lo,hi=sorted(axis.get_view_interval());eps=max((hi-lo)*1e-8,1e-12)
            roles[axis.label]=9;roles[axis.get_offset_text()]=9
            if is3d: ignored.update([axis.label,axis.get_offset_text()])
            for tk in axis.get_major_ticks()+axis.get_minor_ticks():
                for txt in (tk.label1,tk.label2):
                    roles[txt]=9
                    if is3d or not lo-eps<=tk.get_loc()<=hi+eps:ignored.add(txt)
        for title in [ax.title,ax._left_title,ax._right_title]:roles[title]=11
        lg=ax.get_legend()
        if lg:
            roles.update({txt:9 for txt in lg.get_texts()});roles[lg.get_title()]=9
    for a in fig.findobj(Text):
        if not a.get_visible() or not a.get_text().strip():continue
        want=12 if a.get_gid()=='panel-label' else roles.get(a)
        if want and a.get_fontsize()!=want:issues.append(f'Wrong role font: {a.get_text()} ({a.get_fontsize()} != {want})')
        elif a.get_fontsize() not in SIZES.values():issues.append(f'Font size {a.get_fontsize()}: {a.get_text()}')
        if a.get_gid()=='panel-label' and a.get_fontweight()!='bold':issues.append('Panel label must be bold')
        expected_font=getattr(fig,'_theme_font',None)
        if expected_font and expected_font not in a.get_fontfamily():issues.append(f'Font family mismatch: {a.get_text()}')
        if a in ignored:continue
        b=a.get_window_extent(r)
        if not np.isfinite(b.extents).all() or b.width<=0 or b.height<=0:continue
        tol=dpi/72*.8
        if b.x0<box.x0-tol or b.y0<box.y0-tol or b.x1>box.x1+tol or b.y1>box.y1+tol:issues.append(f'Outside canvas: {a.get_text()}')
        texts.append((a,b))
    for (a,b),(c,d) in combinations(texts,2):
        if a is c:continue
        overlap=mpl.transforms.Bbox.intersection(b,d)
        if overlap is not None and overlap.width*overlap.height>min(b.width*b.height,d.width*d.height)*.18 and min(overlap.width,overlap.height)>dpi/72*.8:issues.append(f'Text overlap: {a.get_text()} / {c.get_text()}')
    # Explicit groups for physically comparable axes; do not force unlike/3D/inset axes to match.
    for group,edge in getattr(fig,'_alignment_groups',[]):
        vals=[getattr(ax.bbox,edge)*72/dpi for ax in group]
        if max(vals)-min(vals)>1.5:issues.append(f'Alignment {edge}: {max(vals)-min(vals):.2f} pt')
    return list(dict.fromkeys(issues))

def _legend_hits(ax,lg,renderer):
    """Conservative geometric checks for line, scatter and bar data; not image/3D semantics."""
    if ax.name=='3d':return False
    b=lg.get_window_extent(renderer)
    if Bbox.intersection(b,ax.bbox) is None:return False
    for line in ax.lines:
        if not line.get_visible() or line.get_alpha()==0:continue
        try:
            path=line.get_transform().transform_path(line.get_path())
            if path.intersects_bbox(b,filled=False):return True
        except (ValueError,TypeError):pass
    for coll in ax.collections:
        if isinstance(coll,PathCollection) and coll.get_visible():
            try:
                pts=coll.get_offset_transform().transform(coll.get_offsets());
                if np.any((pts[:,0]>=b.x0)&(pts[:,0]<=b.x1)&(pts[:,1]>=b.y0)&(pts[:,1]<=b.y1)):return True
            except (ValueError,TypeError):pass
    for c in ax.containers:
        if isinstance(c,BarContainer):
            for patch in c.patches:
                q=Bbox.intersection(patch.get_window_extent(renderer),b)
                if q is not None and q.width*q.height>b.width*b.height*.025:return True
    return False

def repair_legends(fig):
    """Try clean in-panel positions, then an external legend; preserve author-locked positions."""
    if getattr(fig,'_lock_legend_positions',False):return
    fig.canvas.draw();r=fig.canvas.get_renderer()
    for ax in _axes(fig):
        lg=ax.get_legend()
        if lg is None or not _legend_hits(ax,lg,r):continue
        # Do not overlay another data series; keep the same entries and point sizes.
        lg.set_bbox_to_anchor(None)
        for loc in ('upper right','lower right','upper left','lower left','center right','center left','upper center','lower center'):
            lg.set_loc(loc)
            if not _legend_hits(ax,lg,r):break
        else:
            lg.set_loc('upper left');lg.set_bbox_to_anchor((1.015,1),transform=ax.transAxes)
        lg.set_in_layout(True)
    fig.canvas.draw()

def export(fig,path,strict=True):
    path=Path(path)
    if path.suffix.lower()!='.png':raise ValueError('PNG only')
    w,h=fig.get_size_inches()*2.54
    if min(abs(w-x) for x in (8.5,17))>.003 or h>20.003:raise ValueError('Physical canvas invalid')
    fig.set_dpi(600)
    if strict:repair_legends(fig)
    issues=inspect(fig)
    # Attempt physical reflow (not font shrinking or data modification).
    if strict and issues:
        for factor in (1.12,1.30):
            nh=min(20,h*factor);fig.set_size_inches(fig.get_figwidth(),round(nh/2.54*600)/600);issues=inspect(fig)
            if not issues:break
        if issues:raise ValueError('; '.join(issues[:8]))
    path.parent.mkdir(parents=True,exist_ok=True);fig.savefig(path,dpi=600,bbox_inches=None)
    with Image.open(path) as im:
        expected=tuple(round(x*600) for x in fig.get_size_inches());
        if any(abs(a-b)>1 for a,b in zip(im.size,expected)) or any(abs(x-600)>.1 for x in im.info.get('dpi',(0,0))):raise ValueError('PNG pixel/DPI mismatch')
    return issues
