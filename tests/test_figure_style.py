from pathlib import Path
import sys
import subprocess
import json
import os
import pytest
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import matplotlib
matplotlib.use('Agg')
from scripts.core.style import Theme,figure,axis,panel,plt,PALETTE,SIZES
from scripts.registry import render,CATALOG
from scripts.quality.qa import export,inspect
from scripts.domains.battery import soh,differential_curves
from scripts.domains.ml import regression_metrics,empirical_coverage
from scripts.domains.multiphysics import exceedance_probability,common_limits
from scripts.demo_data import demo

@pytest.fixture
def theme():return Theme(font='Liberation Sans')

def test_physical_export(tmp_path,theme):
    for w,pixels in [(8.5,2008),(17,4016)]:
        f=render('B01',{'x':[0,1,2],'y':[1,2,3],'xlabel':'Time (s)','ylabel':'Value'},theme,width=w,height=7.5);p=tmp_path/f'{w}.png';assert export(f,p)==[]
        with Image.open(p) as im: assert im.width==pixels and all(abs(x-600)<.1 for x in im.info['dpi'])
        plt.close(f)
    with pytest.raises(ValueError):figure(10,8,theme)
    with pytest.raises(ValueError):figure(17,21,theme)

def test_no_silent_font_fallback():
    with pytest.raises(ValueError):figure(17,8,Theme(font='Not-A-Real-Font-717'))

def test_role_and_collisions(theme):
    f=figure(8.5,7.5,theme);a=f.add_subplot();axis(a,'Time (s)','Response','Result');panel(a,'a');a.plot([0,1],[1,2]);assert inspect(f)==[]
    a.xaxis.label.set_fontsize(7);assert any('Wrong role font' in x for x in inspect(f));a.xaxis.label.set_fontsize(9)
    a.text(.5,.5,'Overlap A',transform=a.transAxes);a.text(.5,.5,'Overlap B',transform=a.transAxes);assert any('Text overlap' in x for x in inspect(f));plt.close(f)

def test_input_integrity(theme):
    with pytest.raises((ValueError,KeyError)):render('B01',{'x':[1,2],'y':[1,np.nan]},theme)
    with pytest.raises(ValueError):render('B01',{'x':[1,2],'y':[1]},theme)
    with pytest.raises(ValueError):render('B30',{'labels':['A'],'values':[1],'error':[.1]},theme)
    with pytest.raises(ValueError):render('C04',{'x':[0,1],'y':[1,2],'lower':[2,3],'upper':[1,2],'interval':'CI'},theme)
    plt.close('all')

def test_color_mapping_and_hatches(theme):
    f=render('B10',{'labels':['Ours','Baseline'],'groups':{'Observed':[1,2],'Follow-up':[1.2,2.2]},'color_by':'label'},theme,width=17);ax=f.axes[0];p=ax.patches
    assert p[0].get_edgecolor()==p[2].get_edgecolor();assert p[1].get_edgecolor()==p[3].get_edgecolor();assert p[0].get_hatch()!=p[2].get_hatch();assert theme.color('Ours')==PALETTE[0];plt.close(f)

def test_catalog_pngs():
    assert len(CATALOG)==100 and sum(k.startswith('B') for k in CATALOG)==50
    for k in CATALOG:
        p=ROOT/'examples'/{'B':'basic','C':'composite','M':'multipanel'}[k[0]]/(k+'.png')
        with Image.open(p) as im: assert im.width in (2008,4016) and 0<im.height<=4724 and all(abs(v-600)<.1 for v in im.info['dpi'])

def test_domain_helpers():
    assert np.allclose(soh([4,3],4),[100,75]);assert np.allclose(differential_curves([1,2,3],[2,4,6])[1],2)
    assert regression_metrics([1,2],[1,2])=={'MAE':0.,'RMSE':0.,'R2':1.};assert empirical_coverage([1,2],[0,0],[1,1])==.5
    assert np.allclose(exceedance_probability([[1,3],[3,2]],2),[.5,.5]);assert common_limits([-2,1],signed=True)=={'vmin':-2.,'vmax':2.}

def test_cli_reproducible(tmp_path):
    p=tmp_path/'data.json';p.write_text(json.dumps({'x':[0,1,2],'y':[1,2,1],'xlabel':'Time (s)','ylabel':'Value'}))
    subprocess.run([sys.executable,'-m','scripts.render','B01','--input',str(p),'--output',str(tmp_path),'--font','Liberation Sans'],cwd=ROOT,check=True,capture_output=True,text=True)
    fig=tmp_path/'Figures/Fig_01.png';script=tmp_path/'Scripts/Fig_01.py';assert fig.exists() and script.exists();before=fig.read_bytes();subprocess.run([sys.executable,str(script)],check=True,capture_output=True,text=True);assert before==fig.read_bytes()
