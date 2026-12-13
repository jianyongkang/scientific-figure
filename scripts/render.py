"""Real JSON CLI. A matching reproducible Python script is saved separately."""
import argparse
import json
import os
from pathlib import Path
import re
import matplotlib
matplotlib.use('Agg')
from .registry import CATALOG,render
from .core.style import Theme,plt
from .quality.qa import export
ROOT=Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('code',nargs='?',choices=CATALOG);parser.add_argument('--list',action='store_true');parser.add_argument('--input',type=Path);parser.add_argument('--output',type=Path,default=Path.cwd());parser.add_argument('--name',default='Fig_01');parser.add_argument('--font',default='Arial');parser.add_argument('--width',type=float,choices=[8.5,17]);parser.add_argument('--height',type=float);parser.add_argument('--colors',help='JSON object mapping method names to colors');parser.add_argument('--primary',default='Ours');args=parser.parse_args()
    if args.list:
        for k,v in CATALOG.items():print(f'{k}  {v}')
        return
    if not args.code or not args.input:parser.error('code and real --input are required; no production demo option')
    if not re.fullmatch(r'[A-Za-z0-9_-]+',args.name):parser.error('--name must be a simple filename stem')
    source=args.input.resolve();out=args.output.resolve();colors=json.loads(args.colors) if args.colors else {}
    data=json.loads(source.read_text(encoding='utf-8'));theme=Theme(font=args.font,colors=colors,primary=args.primary)
    fig=render(args.code,data,theme,width=args.width,height=args.height)
    png=out/'Figures'/f'{args.name}.png';export(fig,png);plt.close(fig)
    script=out/'Scripts'/f'{args.name}.py';script.parent.mkdir(parents=True,exist_ok=True)
    source_rel=os.path.relpath(source,script.parent);root=str(ROOT)
    code=f'''# Reproduce {args.name} from original data; no synthetic data.\nfrom pathlib import Path\nimport os, sys, json\nimport matplotlib\nmatplotlib.use("Agg")\nHERE=Path(__file__).resolve().parent\nsys.path.insert(0,os.environ.get("SCIENTIFIC_FIGURE_ROOT", {root!r}))\nfrom scripts.registry import render\nfrom scripts.core.style import Theme,plt\nfrom scripts.quality.qa import export\ndata=json.loads((HERE / {source_rel!r}).read_text(encoding="utf-8"))\ntheme=Theme(font={args.font!r}, colors={theme.colors!r}, primary={args.primary!r})\nfig=render({args.code!r},data,theme,width={args.width!r},height={args.height!r})\nexport(fig,HERE.parent / "Figures" / {png.name!r})\nplt.close(fig)\n'''
    script.write_text(code,encoding='utf-8');print(f'{png}\n{script}\nInspect the actual PNG before manuscript submission.')
if __name__=='__main__':main()
