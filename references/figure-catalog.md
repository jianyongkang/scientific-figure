# Figure catalog — 100 implemented initial templates

## Contents

- B01–B50: basic plot types
- C01–C25: composites
- M01–M25: evidence architecture
- API: see `api.md` for input structures and CLI.

Each identifier is a real callable through `scripts.registry.render(code, data, theme)`. Samples are explicit synthetic examples, not NC source figures. Paths are relative to the skill root. Choose by scientific purpose; customize or extend instead of forcing a poor match.

## Basic types

| ID | Plot type | Required data / purpose | Example |
|---|---|---|---|
| B01 | Single line | x,y matched vectors | [PNG](../examples/basic/B01.png) |
| B02 | Multiple lines | x,series named vectors | [PNG](../examples/basic/B02.png) |
| B03 | Step curve | x,y, optional where | [PNG](../examples/basic/B03.png) |
| B04 | Dual y-axis | x,series exactly two named quantities | [PNG](../examples/basic/B04.png) |
| B05 | Area | x,y | [PNG](../examples/basic/B05.png) |
| B06 | Stacked area | x,series nonnegative components | [PNG](../examples/basic/B06.png) |
| B07 | Degradation trajectory | x,series SOH/capacity histories | [PNG](../examples/basic/B07.png) |
| B08 | Log curve | positive x,y | [PNG](../examples/basic/B08.png) |
| B09 | Bar | labels,values | [PNG](../examples/basic/B09.png) |
| B10 | Grouped bar | labels,groups; color_by label or series | [PNG](../examples/basic/B10.png) |
| B11 | Stacked bar | labels,groups nonnegative components | [PNG](../examples/basic/B11.png) |
| B12 | Percent stacked bar | labels,groups nonnegative components and positive totals | [PNG](../examples/basic/B12.png) |
| B13 | Horizontal bar | labels,values | [PNG](../examples/basic/B13.png) |
| B14 | Diverging bar | labels,signed values | [PNG](../examples/basic/B14.png) |
| B15 | Waterfall | labels,values increments, optional base | [PNG](../examples/basic/B15.png) |
| B16 | Scatter | x,y | [PNG](../examples/basic/B16.png) |
| B17 | Grouped scatter | points: group -> x,y | [PNG](../examples/basic/B17.png) |
| B18 | Bubble | x,y,size (nonnegative marker area) | [PNG](../examples/basic/B18.png) |
| B19 | Density scatter | x,y; non-collinear samples for KDE | [PNG](../examples/basic/B19.png) |
| B20 | Parity plot | x,y paired measured/predicted | [PNG](../examples/basic/B20.png) |
| B21 | 2D histogram | x,y, optional bins | [PNG](../examples/basic/B21.png) |
| B22 | Hexbin | x,y, optional bins | [PNG](../examples/basic/B22.png) |
| B23 | Histogram | groups raw sample vectors, optional bins | [PNG](../examples/basic/B23.png) |
| B24 | KDE | groups raw nonconstant sample vectors | [PNG](../examples/basic/B24.png) |
| B25 | ECDF | groups raw sample vectors | [PNG](../examples/basic/B25.png) |
| B26 | Boxplot | groups raw sample vectors | [PNG](../examples/basic/B26.png) |
| B27 | Violin | groups raw sample vectors | [PNG](../examples/basic/B27.png) |
| B28 | Swarm | groups raw sample vectors | [PNG](../examples/basic/B28.png) |
| B29 | Ridgeline | groups raw nonconstant sample vectors | [PNG](../examples/basic/B29.png) |
| B30 | Error bar | labels,values,error,interval | [PNG](../examples/basic/B30.png) |
| B31 | Forest plot | labels,values,error,interval, optional reference | [PNG](../examples/basic/B31.png) |
| B32 | Heatmap | z 2D, optional xlabels,ylabels,cmap,limits | [PNG](../examples/basic/B32.png) |
| B33 | Correlation matrix | samples observations by variables, xlabels,ylabels | [PNG](../examples/basic/B33.png) |
| B34 | Confusion matrix | z count matrix, xlabels,ylabels | [PNG](../examples/basic/B34.png) |
| B35 | Contour | x,y grid coordinates,z 2D | [PNG](../examples/basic/B35.png) |
| B36 | Filled contour | x,y grid coordinates,z 2D,cmap,limits | [PNG](../examples/basic/B36.png) |
| B37 | 3D surface | x,y grid coordinates,z 2D,zlabel | [PNG](../examples/basic/B37.png) |
| B38 | 3D scatter | x,y,z matched point coordinates | [PNG](../examples/basic/B38.png) |
| B39 | Vector field | x,y grid coordinates,u,v 2D | [PNG](../examples/basic/B39.png) |
| B40 | SHAP beeswarm | shap,features matched n x p matrices,labels | [PNG](../examples/basic/B40.png) |
| B41 | Feature importance | labels,values actual feature importance | [PNG](../examples/basic/B41.png) |
| B42 | SHAP waterfall | labels,values actual SHAP contributions,base | [PNG](../examples/basic/B42.png) |
| B43 | Partial dependence | x,y actual dependence values | [PNG](../examples/basic/B43.png) |
| B44 | Embedding | x,y actual 2D embedding coordinates | [PNG](../examples/basic/B44.png) |
| B45 | Nyquist | x,y real and minus imaginary impedance | [PNG](../examples/basic/B45.png) |
| B46 | Bode | positive x frequency, series exactly magnitude and phase | [PNG](../examples/basic/B46.png) |
| B47 | ICA | x,y voltage and dQ/dV | [PNG](../examples/basic/B47.png) |
| B48 | DVA | x,y capacity and dV/dQ | [PNG](../examples/basic/B48.png) |
| B49 | Pareto front | x,y two minimizing objectives, optional feasible_mask | [PNG](../examples/basic/B49.png) |
| B50 | Decision region | z 2D contiguous class codes from zero, extent, classes, optional points | [PNG](../examples/basic/B50.png) |

## Composite types

| ID | Plot type | Required data / purpose | Example |
|---|---|---|---|
| C01 | Scatter + marginal histogram | x,y; optional bins | [PNG](../examples/composite/C01.png) |
| C02 | Violin + boxplot | groups raw samples | [PNG](../examples/composite/C02.png) |
| C03 | Raincloud | groups raw samples | [PNG](../examples/composite/C03.png) |
| C04 | Curve + uncertainty band | x,y,lower,upper,interval | [PNG](../examples/composite/C04.png) |
| C05 | Bar + line + error | labels,values,error,interval,line (same units) | [PNG](../examples/composite/C05.png) |
| C06 | Curve + inset | x,series,zoom=[xmin,xmax,ymin,ymax] | [PNG](../examples/composite/C06.png) |
| C07 | Heatmap + contours | x,y grid,z 2D | [PNG](../examples/composite/C07.png) |
| C08 | Prediction + residual | x,y measured,other predicted | [PNG](../examples/composite/C08.png) |
| C09 | Scatter + regression CI | x,y paired n>=3; OLS assumptions | [PNG](../examples/composite/C09.png) |
| C10 | Density parity + colorbar | x,y paired | [PNG](../examples/composite/C10.png) |
| C11 | Scatter + marginal KDE | x,y raw nonconstant | [PNG](../examples/composite/C11.png) |
| C12 | Boxplot + points | groups raw samples | [PNG](../examples/composite/C12.png) |
| C13 | Bar + raw points + error | groups raw samples n>=2 per group | [PNG](../examples/composite/C13.png) |
| C14 | Paired points + lines | before,after matched by pair, optional labels | [PNG](../examples/composite/C14.png) |
| C15 | Histogram + KDE | groups raw nonconstant samples | [PNG](../examples/composite/C15.png) |
| C16 | Heatmap + marginal statistics | z 2D | [PNG](../examples/composite/C16.png) |
| C17 | Clustered heatmap + dendrogram | z 2D row/column clustering | [PNG](../examples/composite/C17.png) |
| C18 | Stacked bars + total | labels,groups nonnegative components | [PNG](../examples/composite/C18.png) |
| C19 | Curves + phase shading | x,series,phases list of start/end pairs | [PNG](../examples/composite/C19.png) |
| C20 | Protocol + response | x,y protocol,other response | [PNG](../examples/composite/C20.png) |
| C21 | Pareto + feasible region | x,y minimizing objectives,feasible_polygon, optional feasible_mask | [PNG](../examples/composite/C21.png) |
| C22 | Surface + contour projection | x,y grid,z 2D | [PNG](../examples/composite/C22.png) |
| C23 | Quantile envelope | x,ensemble n trajectories by x | [PNG](../examples/composite/C23.png) |
| C24 | Donut + absolute stack | labels,values; stack dictionary (B11) | [PNG](../examples/composite/C24.png) |
| C25 | Vector field + scalar map | x,y grid,z,u,v matrices | [PNG](../examples/composite/C25.png) |

## Multi-panel evidence templates

Pass `panels` in the given order. Each panel uses its referenced basic/composite schema. Titles and layout can be adapted. `donut` takes labels and positive values. Roles indicate an evidence relationship, not an assertion that the supplied data prove it.

| ID | Figure role | Panel sequence (template → role) | Example |
|---|---|---|---|
| M01 | Dataset features | B07 → Trajectories; B23 → Distribution; B09 → Coverage | [PNG](../examples/multipanel/M01.png) |
| M02 | Operating coverage | B32 → Coverage; B23 → Distribution; B02 → Example | [PNG](../examples/multipanel/M02.png) |
| M03 | Model accuracy | B02 → Trajectory; B20 → Agreement; B24 → Error distribution | [PNG](../examples/multipanel/M03.png) |
| M04 | Overall performance | B10 → Comparison; B26 → Variation; B32 → Conditions | [PNG](../examples/multipanel/M04.png) |
| M05 | Ablation | B09 → Effect; B26 → Distribution; B02 → Example | [PNG](../examples/multipanel/M05.png) |
| M06 | Feature correlation | B16 → Feature 1; B16 → Feature 2; B33 → Correlation | [PNG](../examples/multipanel/M06.png) |
| M07 | Explainability | B40 → SHAP values; B41 → Importance; B43 → Dependence | [PNG](../examples/multipanel/M07.png) |
| M08 | Representation | B44 → Embedding; B17 → Groups; B09 → Performance | [PNG](../examples/multipanel/M08.png) |
| M09 | Domain generalization | B23 → Domain shift; B20 → Prediction; B26 → Errors | [PNG](../examples/multipanel/M09.png) |
| M10 | Data efficiency | B02 → Learning curve; B26 → Variation; B10 → Comparison | [PNG](../examples/multipanel/M10.png) |
| M11 | Robustness | B02 → Perturbation; B32 → Conditions; B26 → Distribution | [PNG](../examples/multipanel/M11.png) |
| M12 | Uncertainty | C04 → Prediction interval; B20 → Calibration; B16 → Error vs uncertainty | [PNG](../examples/multipanel/M12.png) |
| M13 | Lifecycle | B02 → Early life; B02 → Late life; B07 → Full life | [PNG](../examples/multipanel/M13.png) |
| M14 | Protocol switch | B03 → Protocol; B02 → State; B01 → Residual | [PNG](../examples/multipanel/M14.png) |
| M15 | Diagnostics | B47 → ICA; B48 → DVA; B45 → Impedance; B02 → Evolution | [PNG](../examples/multipanel/M15.png) |
| M16 | Degradation mechanism | B07 → Health; B06 → Contributions; B02 → Parameters | [PNG](../examples/multipanel/M16.png) |
| M17 | Thermal management | B37 → Thermal surface; B36 → Section; B02 → Temperature | [PNG](../examples/multipanel/M17.png) |
| M18 | Multiphysics | B36 → Temperature; B39 → Flow; B02 → Response | [PNG](../examples/multipanel/M18.png) |
| M19 | Sensitivity | B37 → Surface; B32 → Grid response; B41 → Importance | [PNG](../examples/multipanel/M19.png) |
| M20 | Identifiability | B16 → Parameter pairs; B02 → Fit; B07 → Extrapolation | [PNG](../examples/multipanel/M20.png) |
| M21 | Fast charge optimization | B49 → Trade-off; B03 → Protocol; B07 → Degradation | [PNG](../examples/multipanel/M21.png) |
| M22 | Safety decisions | B32 → Risk; B35 → Threshold; B50 → Decision | [PNG](../examples/multipanel/M22.png) |
| M23 | Economics | donut → Shares; B11 → Costs; B02 → Scale | [PNG](../examples/multipanel/M23.png) |
| M24 | Computational efficiency | B09 → Accuracy; B13 → Runtime; B10 → Resources | [PNG](../examples/multipanel/M24.png) |
| M25 | Application validation | B03 → Input; B02 → Estimate; B01 → Error; B50 → Decision | [PNG](../examples/multipanel/M25.png) |
