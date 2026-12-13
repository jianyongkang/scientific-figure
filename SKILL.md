---
name: scientific-figure
description: >-
  Plan, create, revise and validate scientific manuscript data figures with Python and Matplotlib, including paper-wide visual narratives, single and multi-panel plots, 100 reusable basic/composite/evidence templates, battery and multiphysics visualization, statistical uncertainty, model evaluation, NC-inspired figure references, and final-size PNG export. Use for 科研绘图、论文配图、科学数据可视化、组合图、图形重绘、Python绘图, or improving an existing publication figure. Do not use for editable vector schematics, AI illustration, photo editing, or interactive dashboards; use a separate scientific illustration workflow for those tasks.
---

# Scientific Figure V2 — Yongkang

## Route the task

Read [manifest.yaml](manifest.yaml), [references/visual-standards.md](references/visual-standards.md), and [references/figure-contract.md](references/figure-contract.md). Load only the matching optional reference and Python module. Use Python + Matplotlib; no R or image generation for data plots. Preserve the author's explicit request and the scientific meaning of the source. Do not request an already-known decision again.

Priority: author's explicit requirements > target journal's binding rules > the personal defaults > NC reference aesthetics. Never override scientific/data integrity. If an author asks for output contrary to the journal, clearly identify the consequence; do not claim submission compliance. Author-directed deviations from this skill must be explicit in the task and in the reproducible script.

## Workflow

1. Inspect the actual manuscript, source data, definitions and any existing plot scripts. Establish the Results-level question and one principal claim per figure as a planning default. Map panels to distinct evidence roles, not just different metrics. For a full manuscript, separate main-text decisive evidence from supplementary extension/controls. Consult [references/scientific-narrative.md](references/scientific-narrative.md).
2. Select an evidence structure and a chart type. Load [references/figure-catalog.md](references/figure-catalog.md) for the 50 basic, 25 composite and 25 multi-panel templates. Select by scientific purpose; invent a new combination when necessary. If a new reference helps, consult [references/nc-reference-library.md](references/nc-reference-library.md), verify the original figure/legend/DOI, and adopt its design principle, never its data or colors. Simple tasks go straight to drawing; plan complex figures; offer alternative designs when their scientific/visual trade-off matters. No unnecessary confirmations.
3. Prepare real inputs and a manuscript-wide color/marker registry. Retain original data; all transformations, filters, uncertainty calculations, interpolation and fitting must be reproducible in the Python source. Do not silently exclude observations, fill missing measurements, beautify via smoothing, invent error bars or claim significance without support. Use [references/data-and-statistics.md](references/data-and-statistics.md). `scripts/demo_data.py` is exclusively for synthetic examples, never production.
4. Draw directly at 8.5 cm or 17 cm width, height at most 20 cm. Use the strict fonts and point sizes from [references/visual-standards.md](references/visual-standards.md). Use the runtime instead of redefining style: `scripts.core.style.Theme`, `scripts.registry.render`, or custom Matplotlib axes. Load [references/layout-rules.md](references/layout-rules.md) for composite plots. Adjust physical spacing, wrap labels, move legends, reflow panels or increase height; never reduce typography to fit. Use one font family and explicit method colors across the manuscript. Arial by default, Times New Roman optionally; never silently fall back.
5. Run the rendered collision/size/role preflight and correct issues before delivery. See [references/qa-rules.md](references/qa-rules.md). Inspect the final actual PNG at final size and zoom into panels. Automatic bounding-box checks are not a substitute for seeing the render or verifying statistical meaning. Repair layout rather than data. If a collision cannot be fixed within the constraints, report the remaining problem; do not label an unchecked figure final.
6. Export only PNG at 600 DPI, with no tight cropping; provide reproducible Python in a separate directory (`Figures/Fig_01.png`, `Scripts/Fig_01.py`; supplementary `Fig_S1`). Retain references to original data without duplicating them, unless requested. No unnecessary audit logs, hashes, PDF/SVG, or extra deliverables. Explicitly set figure width when inserting into Word/PPT; do not resize after insertion. Do not update GitHub until author authorizes the specific update.

## Quick runtime

From the skill directory (or add it to `sys.path` in a project script):

```python
from scripts.core.style import Theme
from scripts.registry import render
from scripts.quality.qa import export

# x and y come from real source data; never from demo_data.
theme = Theme(font='Arial', colors={'Ours': '#0C6F77', 'Baseline': '#C9821A'})
fig = render('B01', {'x': x, 'y': y, 'xlabel': 'Cycle number', 'ylabel': 'SOH (%)'}, theme, width=8.5, height=7.5)
export(fig, 'Figures/Fig_01.png')
```

For JSON data and reproducible source delivery: `python -m scripts.render B01 --input real_data.json --output project --name Fig_01`. See [references/api.md](references/api.md) for schema and examples, including custom multi-panel and independent legend settings.

## Domain routes and maintenance

- Battery/fast charge/SOH/impedance: [references/battery.md](references/battery.md).
- Thermal/flow/multiphysics: [references/multiphysics.md](references/multiphysics.md).
- Machine learning: [references/machine-learning.md](references/machine-learning.md).
- Existing image-only revision: preserve source; do not invent quantitative data; approximate digitization only on author request and clearly distinguish approximation. Prefer replotting from data/source script. For editable diagrams use a separate vector workflow.
- New templates: implement actual reusable code and an explicit synthetic example, add catalog input schema and appropriate source references; run tests and visual QA. Author approves GitHub publication. See [references/maintenance.md](references/maintenance.md).
