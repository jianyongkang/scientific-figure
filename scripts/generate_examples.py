"""Render catalog samples; synthetic data, explicit substitute demo font."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
from .registry import CATALOG,render
from .demo_data import demo
from .core.style import Theme,plt
from .quality.qa import export
ROOT=Path(__file__).resolve().parents[1]
def run(code):
    try:
        f=render(code,demo(code),Theme(font='Liberation Sans'))
        p=ROOT/'examples'/{'B':'basic','C':'composite','M':'multipanel'}[code[0]]/(code+'.png')
        issues=export(f,p,strict=False);plt.close(f);return code,issues
    except Exception as e:return code,[f'ERROR {type(e).__name__}: {e}']
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--workers',type=int,default=4);p.add_argument('codes',nargs='*');a=p.parse_args();codes=a.codes or list(CATALOG)
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        for code,issues in pool.map(run,codes):print(code, ' | '.join(issues[:8]) or 'OK',flush=True)
