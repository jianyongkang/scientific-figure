"""Compatibility layer for V1 imports. New defaults follow the V2 contract."""
from dataclasses import dataclass
from pathlib import Path
import sys
if not __package__:
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.core.style import *
from scripts.quality.qa import export,inspect
CM_PER_INCH=2.54; FIGURE_WIDTH_CM=17.; FIGURE_MAX_HEIGHT_CM=20.
FONT_PANEL_LABEL_PT=12.;FONT_SUPTITLE_PT=11.;FONT_PANEL_TITLE_PT=11.;FONT_AXIS_LABEL_PT=9.;FONT_TICK_PT=9.;FONT_LEGEND_PT=9.;FONT_ANNOTATION_PT=7.;ALLOWED_FONT_SIZES_PT=set(SIZES.values())
@dataclass(frozen=True)
class PanelComplexity:
    series:int=1;x_major_ticks:int=5;y_major_ticks:int=5;long_labels:bool=False;rotated_category_labels:bool=False;dense_internal_legend:bool=False;significance_stacks:int=0;point_labels:bool=False;dense_heatmap_labels:bool=False;complex_image_annotations:bool=False
    @property
    def simple(self):return self.series<=3 and max(self.x_major_ticks,self.y_major_ticks)<=6 and self.significance_stacks<=1 and not any((self.long_labels,self.rotated_category_labels,self.dense_internal_legend,self.point_labels,self.dense_heatmap_labels,self.complex_image_annotations))
def cm_to_inch(cm):return cm/2.54
def configure_publication_style(font='Arial'):return configure(Theme(font=font))
def create_pub_figure(height_cm,width_cm=17,font='Arial',**kwargs):
    fig=figure(width_cm,height_cm,Theme(font=font));fig.set(**kwargs);return fig
def recommend_columns(panels,requested=None):
    if not panels:raise ValueError('No panels')
    if requested is not None:
        if requested<=0:raise ValueError('Invalid column count')
        return min(requested,len(panels))
    return min(len(panels),3 if all(p.simple for p in panels) else 2)
def apply_panel_label(ax,label,x=-.10,y=1.075):
    label=str(label).strip('()').lower();a=panel(ax,label);a.set_transform(ax.transAxes);a.set_position((x,y));return a
def style_axis_text(ax):
    for a in (ax.title,ax._left_title,ax._right_title):a.set_fontsize(11);a.set_fontweight('bold')
    for a in [ax.xaxis.label,ax.yaxis.label]:a.set_fontsize(9)
    for a in ax.get_xticklabels()+ax.get_yticklabels():a.set_fontsize(9)
    if ax.get_legend():
        for a in ax.get_legend().get_texts():a.set_fontsize(9)
def validate_figure(fig,tolerance_cm=.003):
    w,h=fig.get_size_inches()*2.54
    if min(abs(w-x) for x in (8.5,17))>tolerance_cm or not 0<h<=20+tolerance_cm:raise ValueError('Invalid physical canvas')
    problems=inspect(fig)
    if problems:raise ValueError('; '.join(problems))
def export_pub_figure(fig,output_base,dpi=600):
    if dpi!=600:raise ValueError('V2 requires 600 DPI')
    p=Path(output_base).with_suffix('.png');export(fig,p);return [p]
