# Scientific Figure 2.0.0 — Yongkang

Python + Matplotlib figure system: evidence-first manuscript planning, a personal fixed physical style, 50 basic plots, 25 composite plots, 25 multi-panel evidence recipes, NC reference catalog, domain extensions and rendered QA. PNG 600 DPI, 85/170 mm width, ≤200 mm height; Arial or Times New Roman. Default author choices in `references/visual-standards.md`. No vector export and no silent font fallback.

Install dependencies: `python -m pip install -r requirements.txt`. Install your own authorized Arial or Times New Roman. Do not redistribute fonts. Run `python -m scripts.doctor` to check runtime. List templates: `python -m scripts.render --list`. Render real JSON: `python -m scripts.render B01 --input data.json --output ./project --name Fig_01`. Or import the registry and use real CSV/NumPy data in a Python script. See `references/api.md`. Example gallery uses explicitly synthetic data and substitute preview font; not ready-made research results. Inspect final figures visually, including 3D axes and legends. GitHub publication requires author approval.

Inspired by the architecture of [nature-skills/nature-figure](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-figure), independently implemented with the author's standards. See `references/maintenance.md` for provenance.
