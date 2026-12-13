# Python API and real-data CLI

Run from the skill directory, or insert the installed skill's path into `sys.path` in the project script. `python -m scripts.doctor` checks dependencies/fonts. `python -m scripts.render --list` lists all 100 identifiers. `python -m scripts.render B20 --input data.json --output ./project --name Fig_02 --font Arial` renders the explicit real JSON, writes `Figures/Fig_02.png` and `Scripts/Fig_02.py`. The script points to the original data via relative path and uses `SCIENTIFIC_FIGURE_ROOT` or the current skill root. Relocate by setting that variable and keeping data paths valid. No data copies or reports. Review the PNG after the command completes.

## Core

```python
from scripts.core.style import Theme, figure, axis, legend, panel
from scripts.registry import render, CATALOG
from scripts.quality.qa import export, inspect
```

`Theme(font='Arial',colors={...},primary='Ours')`: require exact installed font, explicit colors for every method to guarantee cross-script identity. Reuse the theme instance or pass the same mapping to every script. All runtime values are points except the canvas arguments in cm. `render(code, data, theme=None, width=None, height=None)` returns a Matplotlib `Figure`. It does not fabricate data or save. `export(fig,path,strict=True)` validates bounds/role sizes/alignment and saves PNG at 600 DPI; strict rejects unresolved detected violations. Only `strict=False` for preview/debug/gallery generation; never for final research delivery. All manual changes belong in the source script. Data validation is not equivalent to scientific validation.

## Data dictionaries

All numeric arrays may be lists or NumPy arrays; use named fields from catalog. Optional `xlabel`, `ylabel`, `title` are actual quantities/units. `series`/`groups` are mappings name → array. `points` maps group → {x,y}. `error` is nonnegative symmetric `(n,)` or asymmetric `(2,n)` half-widths. Always supply `interval` definition when required. `cmap` sequential/diverging/thermal; `vmin`,`vmax` explicitly share scales. Diverging map uses symmetric zero-centered bounds. `z` matrix row order corresponds to y coordinate/labels and columns to x. Matrix `annotate` defaults true for <=64 cells; explicit false for dense spatial fields. Caller controls precise bin count (`bins`). Fit and model-explanation data must be real; no demo helpers.

Grouped paired conditions (same method hue, alternate hatches):

```python
data = {'labels': methods, 'groups': {'Observed': errors_obs, 'Follow-up': errors_fu},
        'color_by': 'label', 'ylabel': 'Error (pp)'}
fig = render('B10', data, theme, width=17)
```

For multiple methods as the series rather than x labels use `color_by='series'`. `Theme.colors` should include all displayed method names, not condition names. Independent legends are standard. Set `fig._lock_legend_positions=True` to preserve explicit author-chosen placements during automatic repair. Move via `ax.legend(loc='upper left', bbox_to_anchor=(1.01,1), frameon=False)` if data obstructed. For custom plots use `axis`, `panel` and explicit shared physical scales. For alignment groups set `fig._alignment_groups=[([ax1,ax2],'y0'),([ax1,ax2],'y1')]` for truly comparable axes.

## Composites and multi-panel

`render('C04', {'x': x, 'y': mean, 'lower': lower, 'upper': upper, 'interval': '95% bootstrap CI', 'ylabel': 'SOH (%)'},theme)`.

M templates require `{'panels': [panel_a_data, panel_b_data, ...]}` in the catalog order. For three panels `layout='hero_top'` (full top row), `hero_bottom` (full bottom), `grid` or `stack`. Four panels default grid. Custom evidence architectures are encouraged: build a `figure`, use GridSpec and `scripts.basic.plots.draw(ax, ID, data, theme)` or single-axis composite `scripts.composite.plots.draw(fig, ID, data, theme, ax=ax)`. If the composite owns nested axes (C01/08/11/16/17/20/24), create its own subfigure layout manually. `fig.axes` may contain colorbars, secondary axes and insets; do not assume axis count equals panel count.

## Existing v1 source migration

`from figure_style import ...` can still access common style helpers from `scripts/figure_style.py` (when scripts is on path). Width defaults to 17 cm, font now Arial, role sizes now 12/11/9/8/7, panel letter lowercase, export returns only a PNG path. The legacy PDF-text audit is superseded by rendered PNG checks. `recommend_columns` is advisory and no longer blocks dense layouts solely by count; verify actual readability. V1 code must not continue imposing superseded styles.
