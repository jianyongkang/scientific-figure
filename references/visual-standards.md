# Personal visual contract

Author explicit requirements override defaults; do not change data to satisfy a visual standard. These are Yongkang's standards, not Nature Communications' official specifications.

## Physical size and output

- Single column 85 mm (2008 px); double column 170 mm (4016 px); height adaptive, maximum 200 mm (4724 px). 600 DPI, integer pixels imply sub-pixel size rounding. Build directly at output size. Use PNG only; never tight-crop or scale down to fit, never silently export vector. Set inserted width in PPT/Word explicitly to 8.5 or 17 cm. Keep aspect ratio.
- Arial default, Times New Roman optional. Lock one font family per manuscript. If missing, stop with explicit explanation or use author-approved substitute for a preview. Never distribute font files.
- White background. Use `Theme` and Matplotlib's custom math font settings; italic variables, upright units, Unicode minus. Check math glyphs and actual font availability.

| Role | Point size |
|---|---:|
| Panel letters a, b, c (bold lowercase, no parentheses) | 12 |
| Panel title (bold, sentence case, left-aligned) | 11 |
| Axis labels and units | 9 |
| Ticks, legend, colorbar labels/ticks | 9 |
| Data values, heatmap cell labels | 7 |
| Supporting explanatory/statistical notes | 8 |

Keep role sizes constant across 8.5/17 cm. Independent panel letter near upper left, not joined to panel title. Align letter/title rows in comparable panels. No full-figure title unless requested.

## Yongkang palette (optimized)

| Role | Main | Light fill |
|---|---|---|
| Proposed / Ours | #0C6F77 | #CFE8E8 |
| Ablation / Variant | #2E9C90 | #D8EEE9 |
| Full-recipe / baseline A | #C9821A | #F1E1BF |
| Fragment sequence / baseline B | #B45A2B | #EBCFC3 |
| Projection / recursion | #7A678B | #DDD6E6 |
| GRU / blue alternative | #3E6FB0 | #D9E5F4 |
| Mamba / special alternative | #6D5878 | #E4DCE8 |
| Reference / auxiliary | #5C6B78 | #D9DEE3 |

Text #2F3A45; four spines #5C6B78; horizontal grid #D9DEE3. Use one `Theme(colors={...})` or explicit registry across all figures and supplementary figures. Assign method before condition. Preserve identity across plot type and data subsets. Prefer ≤5 main colors in a panel, but additional colors/markers/line styles allowed when necessary. Ensure color + shape/style rather than hue alone. Do not change colors just for Observed vs Follow-up: same method color, solid vs hatch.

Heatmaps: `sequential` light-to-deep teal for nonnegative magnitude/probability; `diverging` blue-white-warm orange centered on zero for signed changes; `thermal` cool-to-warm for temperature. Same physical quantity across comparable panels uses same numeric normalization/units. No rainbow. Do not interpret a sequential map as categorical classes; use discrete legend for classes. Explicit colorbar quantity and units. Small discrete heatmap cells get value labels; dense spatial fields do not label every mesh cell.

## Lines and marks (pt)

| Element | Default |
|---|---:|
| Primary curve | 1.65 |
| Other curve | 1.15 |
| Fit | 1.2 |
| Four spines | 0.5 |
| Horizontal grid | 0.4 |
| Major tick | 0.7; length 3 |
| Zero/reference line | 0.7; parity 0.8 |
| Bar edge | 0.7 |
| Error bar and cap | 0.7 / 0.8; cap size 3 |
| Hatching | 0.5 |
| Marker | 4; edge 0.7 |
| Median line | 1.2 |
| Box edge | 0.7 |
| Ordinary scatter diameter | 3–4 |
| Dense scatter diameter | 1–2 |

Primary solid marker, alternatives open marker; distinct shapes as needed. Sparse marker placement on continuous curves, no invented samples. Ordinary scatter alpha 0.4–0.85; uncertainty band alpha .20; violin .35. Choose density scatter or parity depending on purpose. Four borders and light horizontal grid default; heatmaps, 3D and distribution-only marginal axes have geometry-specific grids.

## Legends, labels, ticks

Legends independent by subfigure, 9 pt, frameless transparent, avoid data. Move outside the axes when needed; no shared legend unless the author specifically asks. Use solid bars and hatching for paired conditions. Label every independently readable discrete bar/value or heatmap cell, 7 pt. For continuous/dense data, do not label every point; label scientifically useful endpoints or thresholds. Major ticks outward, ~4–6 each; minor off unless useful. Use proper precision (do not add spurious digits). Unit formatting `Temperature (K)`, `Capacity (Ah)`, `Current density (A cm⁻²)`, `Thermal conductivity (W m⁻¹ K⁻¹)`; no unit for dimensionless quantities.
