from .core.style import *
from .basic import plots as basic
from .composite import plots as composite
from .multipanel import plots as multi
CATALOG={**{f'B{i:02}':n for i,n in enumerate(basic.NAMES,1)},**{f'C{i:02}':n for i,n in enumerate(composite.NAMES,1)},**{f'M{i:02}':r[0] for i,r in enumerate(multi.RECIPES,1)}}
def render(code,data,theme=None,width=None,height=None):
    if code not in CATALOG:raise KeyError(code)
    t=theme or Theme();k=code[0];i=int(code[1:]);width=width or (8.5 if k=='B' and i not in (4,29,32,33,34,37,38,40,46) else 17);height=height or ((11 if i in (37,38) else 7.5) if k=='B' else (13 if i==22 else 10) if k=='C' else (19 if i in (17,19) else 16))
    f=figure(width,height,t)
    if k=='B': basic.draw(f.add_subplot(111,projection='3d' if i in (37,38) else None),i,data,t)
    elif k=='C':composite.draw(f,i,data,t)
    else:multi.draw(f,i,data,t)
    return f
