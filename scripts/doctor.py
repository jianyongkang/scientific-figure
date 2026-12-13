"""Check dependencies and installed fonts without redistributing them."""
import importlib
from matplotlib import font_manager
from .registry import CATALOG

def main():
    for n in ['matplotlib','numpy','scipy','PIL']:
        m=importlib.import_module(n);print(n,getattr(m,'__version__','installed'))
    for f in ['Arial','Times New Roman','Liberation Sans']:
        try:font_manager.findfont(font_manager.FontProperties(family=f),fallback_to_default=False);print(f+': installed')
        except ValueError:print(f+': unavailable; install an authorized copy or explicitly select an approved font')
    print(f'{len(CATALOG)} templates registered')
if __name__=='__main__':main()
