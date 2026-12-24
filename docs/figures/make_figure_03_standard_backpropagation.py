"""Reproduce the website's Figure 3 SVG from its vector geometry.

The drawing uses representative nodes for a three-hidden-layer classifier.
The original SVG was exported by Matplotlib. This reconstructed source
draws its boxes, connections, neuron circles, arrows, and labels directly.
The four loss symbols use portable Unicode so they display in browsers.
The generator does not require the original archive or Matplotlib.
"""

from argparse import ArgumentParser
from itertools import pairwise
from pathlib import Path


SVG_HEADER = r"""<?xml version="1.0" encoding="utf-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
  "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" width="864pt" height="446.4pt" viewBox="0 0 864 446.4" xmlns="http://www.w3.org/2000/svg" version="1.1">
 <metadata>
  <rdf:RDF xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:cc="http://creativecommons.org/ns#" xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
   <cc:Work>
    <dc:type rdf:resource="http://purl.org/dc/dcmitype/StillImage"/>
    <dc:date>2026-12-01T06:58:19.881910</dc:date>
    <dc:format>image/svg+xml</dc:format>
    <dc:creator>
     <cc:Agent>
      <dc:title>Matplotlib v3.10.8, https://matplotlib.org/</dc:title>
     </cc:Agent>
    </dc:creator>
   </cc:Work>
  </rdf:RDF>
 </metadata>
 <defs>
  <style type="text/css">*{stroke-linejoin: round; stroke-linecap: butt}</style>
 </defs>
 <g id="figure_1">
  <g id="patch_1">
   <path d="M 0 446.4 
L 864 446.4 
L 864 0 
L 0 0 
z
" style="fill: #ffffff"/>
  </g>
  <g id="axes_1">
"""

SVG_FOOTER = r"""  </g>
 </g>
 <defs>
  <clipPath id="p01ab6ca7ff">
   <rect x="38.742857" y="17.856" width="786.514286" height="412.92"/>
  </clipPath>
 </defs>
</svg>
"""

# Rounded boxes in drawing order. Values are SVG points.
# Left, right, top, bottom, corner radius, fill, border.
BOXES = (
    (55.456286, 134.763143, 106.011143, 226.61, 6.554286, '#f4f8fc', '#e2e8f0'),
    (166.223714, 245.530571, 106.011143, 226.61, 6.554286, '#f8fafc', '#e2e8f0'),
    (271.092286, 350.399143, 106.011143, 226.61, 6.554286, '#f8fafc', '#e2e8f0'),
    (375.960857, 455.267714, 106.011143, 226.61, 6.554286, '#f8fafc', '#e2e8f0'),
    (487.383714, 566.690571, 106.011143, 226.61, 6.554286, '#f4f8fc', '#e2e8f0'),
    (600.772857, 692.532857, 106.011143, 226.61, 6.554286, '#f4f8fc', '#e2e8f0'),
    (715.472857, 813.787143, 106.011143, 226.61, 6.554286, '#fff7ef', '#e4c4a7'),
    (168.19, 695.81, 317.714571, 385.879143, 6.554286, '#f2f6fa', '#b9cad9'),
)

# Input, three hidden layers, and output. Three displayed nodes per layer.
NODE_COLUMNS = (95.109714, 205.877143, 310.745714, 415.614286, 527.037143)
NODE_ROWS = (145.664571, 171.881714, 198.098857)
NODE_RADIUS = 6.882

# Arrow shaft and tip coordinates with shared color, stroke width, and dash pattern.
ARROWS = (
    ('#2474a8', '2', None,
     ('M 80.690286 86.676', 'Q 434.949429 86.676 786.972503 86.676'),
     ('M 782.172503 84.276', 'L 786.972503 86.676', 'L 782.172503 89.076', 'z')),
    ('#2474a8', '1.8', None,
     ('M 567.018286 177.125143', 'Q 583.076286 177.125143 597.121825 177.125143'),
     ('M 592.321825 174.725143', 'L 597.121825 177.125143', 'L 592.321825 179.525143', 'z')),
    ('#2474a8', '1.8', None,
     ('M 692.205143 177.125143', 'Q 703.019714 177.125143 711.821825 177.125143'),
     ('M 707.021825 174.725143', 'L 711.821825 177.125143', 'L 707.021825 179.525143', 'z')),
    ('#66788a', '1.25', None,
     ('M 764.63 106.994286', 'Q 764.63 109.943714 764.63 111.4956'),
     ('M 766.23 108.2956', 'L 764.63 111.4956', 'L 763.03 108.2956', 'z')),
    ('#b75b19', '2', '7.4,3.2',
     ('M 764.63 257.742857', 'Q 458.708714 257.742857 155.023497 257.742857'),
     ('M 159.823497 260.142857', 'L 155.023497 257.742857', 'L 159.823497 255.342857', 'z')),
    ('#b75b19', '1.4', '5.18,2.24',
     ('M 205.877143 257.742857', 'Q 205.877143 242.668 205.877143 229.15839'),
     ('M 204.077143 232.75839', 'L 205.877143 229.15839', 'L 207.677143 232.75839', 'z')),
    ('#b75b19', '1.4', '5.18,2.24',
     ('M 310.745714 257.742857', 'Q 310.745714 242.668 310.745714 229.15839'),
     ('M 308.945714 232.75839', 'L 310.745714 229.15839', 'L 312.545714 232.75839', 'z')),
    ('#b75b19', '1.4', '5.18,2.24',
     ('M 415.614286 257.742857', 'Q 415.614286 242.668 415.614286 229.15839'),
     ('M 413.814286 232.75839', 'L 415.614286 229.15839', 'L 417.414286 232.75839', 'z')),
    ('#b75b19', '1.4', '5.18,2.24',
     ('M 527.037143 257.742857', 'Q 527.037143 242.668 527.037143 229.15839'),
     ('M 525.237143 232.75839', 'L 527.037143 229.15839', 'L 528.837143 232.75839', 'z')),
    ('#66788a', '1.5', None,
     ('M 432 295.757714', 'Q 432 305.261429 432 313.088092'),
     ('M 434.4 308.288092', 'L 432 313.088092', 'L 429.6 308.288092', 'z')),
)

# Plain labels are defined by their contents and measured anchor positions.
# Label number, x, y, font size, color, bold, and exact text.
PLAIN_LABELS = (
    (1, '432', '39.682339', '20', '#253448', True, 'Standard backpropagation'),
    (2, '432', '60.872455', '11', '#66788a', False, 'One training example in Online Permuted MNIST'),
    (3, '435.277143', '89.582406', '11', '#2474a8', True, '1  |  Forward pass'),
    (4, '95.109714', '122.344772', '10.5', '#253448', True, 'Input'),
    (5, '95.109714', '216.367768', '9.2', '#66788a', False, '784 pixels'),
    (6, '205.877143', '122.344772', '10.5', '#253448', True, 'Hidden 1'),
    (7, '205.877143', '216.367768', '9.2', '#66788a', False, 'ReLU'),
    (8, '310.745714', '122.344772', '10.5', '#253448', True, 'Hidden 2'),
    (9, '310.745714', '216.367768', '9.2', '#66788a', False, 'ReLU'),
    (10, '415.614286', '122.344772', '10.5', '#253448', True, 'Hidden 3'),
    (11, '415.614286', '216.367768', '9.2', '#66788a', False, 'ReLU'),
    (12, '527.037143', '122.344772', '10.5', '#253448', True, 'Output'),
    (13, '527.037143', '216.367768', '9.2', '#66788a', False, '10 logits'),
    (18, '646.652857', '129.554487', '10.5', '#253448', True, 'Softmax'),
    (21, '764.63', '129.43144', '10.5', '#b75b19', True, '2  |  Loss'),
    (23, '764.63', '200.637482', '9.2', '#66788a', False, 'Cross-entropy'),
    (25, '468.048571', '260.649263', '11', '#b75b19', True, '3  |  Backward pass — calculate gradients'),
    (27, '287.805714', '344.152911', '12', '#253448', True, '4  |  SGD update'),
    (28, '287.805714', '365.888263', '9.5', '#66788a', False, 'Update all trainable parameters'),
    (30, '432', '405.489915', '10.5', '#253448', False, 'Repeat for the next example using the updated weights and biases.'),
    (31, '432', '424.738866', '9', '#66788a', False, 'Conceptual schematic — representative neurons only; not experimental data.'),
)

# Preserve the typography of math glyphs, multiline labels, and badge backgrounds.
POSITIONED_LABEL_PARTS = {
    3: r"""    <g id="patch_35">
     <path d="M 376.242377 96.136 
L 494.311908 96.136 
L 494.311908 77.216 
L 376.242377 77.216 
z
" style="fill: #ffffff"/>
    </g>
""",
    14: r"""    <!-- $W,\ b$ -->
    <g style="fill: #66788a" transform="translate(139.378429 135.039438)">
     <text>
      <tspan x="0" y="-0.15625" style="font-style: oblique; font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">W</tspan>
      <tspan x="16.435518" y="-0.15625" style="font-style: oblique; font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">b</tspan>
      <tspan x="8.898926" y="-0.15625" style="font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">,</tspan>
     </text>
    </g>
""",
    15: r"""    <!-- $W,\ b$ -->
    <g style="fill: #66788a" transform="translate(247.196429 135.039438)">
     <text>
      <tspan x="0" y="-0.15625" style="font-style: oblique; font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">W</tspan>
      <tspan x="16.435518" y="-0.15625" style="font-style: oblique; font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">b</tspan>
      <tspan x="8.898926" y="-0.15625" style="font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">,</tspan>
     </text>
    </g>
""",
    16: r"""    <!-- $W,\ b$ -->
    <g style="fill: #66788a" transform="translate(352.065 135.039438)">
     <text>
      <tspan x="0" y="-0.15625" style="font-style: oblique; font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">W</tspan>
      <tspan x="16.435518" y="-0.15625" style="font-style: oblique; font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">b</tspan>
      <tspan x="8.898926" y="-0.15625" style="font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">,</tspan>
     </text>
    </g>
""",
    17: r"""    <!-- $W,\ b$ -->
    <g style="fill: #66788a" transform="translate(460.210714 135.039438)">
     <text>
      <tspan x="0" y="-0.15625" style="font-style: oblique; font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">W</tspan>
      <tspan x="16.435518" y="-0.15625" style="font-style: oblique; font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">b</tspan>
      <tspan x="8.898926" y="-0.15625" style="font-size: 9px; font-family: 'DejaVu Sans'; fill: #66788a">,</tspan>
     </text>
    </g>
""",
    19: r"""    <!-- $p_0,\ldots,p_9$ -->
    <g style="fill: #253448" transform="translate(621.152857 161.404589)">
     <text>
      <tspan x="0" y="-0.28125" style="font-style: oblique; font-size: 12px; font-family: 'DejaVu Sans'; fill: #253448">p</tspan>
      <tspan x="37.594336" y="-0.28125" style="font-style: oblique; font-size: 12px; font-family: 'DejaVu Sans'; fill: #253448">p</tspan>
      <tspan x="7.617188" y="1.6875" style="font-size: 8.4px; font-family: 'DejaVu Sans'; fill: #253448">0</tspan>
      <tspan x="45.211523" y="1.6875" style="font-size: 8.4px; font-family: 'DejaVu Sans'; fill: #253448">9</tspan>
      <tspan x="13.289648" y="-0.28125" style="font-size: 12px; font-family: 'DejaVu Sans'; fill: #253448">,</tspan>
      <tspan x="19.441992" y="-0.28125" style="font-size: 12px; font-family: 'DejaVu Sans'; fill: #253448">…</tspan>
      <tspan x="31.441992" y="-0.28125" style="font-size: 12px; font-family: 'DejaVu Sans'; fill: #253448">,</tspan>
     </text>
    </g>
""",
    20: r"""    <text style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #66788a" transform="translate(634.156646 194.090445)">Class</text>
    <text style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #66788a" transform="translate(617.405474 204.728367)">probabilities</text>
""",
    22: r"""    <!-- $\mathcal{L}=-\log p_y$ -->
    <g style="fill: #253448" transform="translate(734.215 163.214429)">
     <text>
      <tspan x="0" y="-0.640625" style="font-style: normal; font-size: 11px; font-family: 'Cambria Math', 'STIX Two Math', serif; fill: #253448">ℒ</tspan>
      <tspan x="9.766068" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #253448">=</tspan>
      <tspan x="21.125931" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #253448">−</tspan>
      <tspan x="30.342728" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #253448">l</tspan>
      <tspan x="33.39888" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #253448">o</tspan>
      <tspan x="40.12886" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #253448">g</tspan>
      <tspan x="48.897207" y="-0.640625" style="font-style: oblique; font-size: 11px; font-family: 'DejaVu Sans'; fill: #253448">p</tspan>
      <tspan x="55.879629" y="1.164062" style="font-style: oblique; font-size: 7.7px; font-family: 'DejaVu Sans'; fill: #253448">y</tspan>
     </text>
    </g>
""",
    24: r"""    <g id="patch_36">
     <path d="M 735.37 107.498357 
L 793.89 107.498357 
L 793.89 96.003357 
L 735.37 96.003357 
z
" style="fill: #ffffff"/>
    </g>
    <!-- True label $y$ -->
    <g style="fill: #253448" transform="translate(736.51 104.363357)">
     <text>
      <tspan x="0" y="-0.40625" style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448">T</tspan>
      <tspan x="5.802979" y="-0.40625" style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448">r</tspan>
      <tspan x="9.70874" y="-0.40625" style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448">u</tspan>
      <tspan x="15.729736" y="-0.40625" style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448">e</tspan>
      <tspan x="21.574463" y="-0.40625" style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448"> </tspan>
      <tspan x="24.594238" y="-0.40625" style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448">l</tspan>
      <tspan x="27.233643" y="-0.40625" style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448">a</tspan>
      <tspan x="33.055176" y="-0.40625" style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448">b</tspan>
      <tspan x="39.085449" y="-0.40625" style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448">e</tspan>
      <tspan x="44.930176" y="-0.40625" style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448">l</tspan>
      <tspan x="47.56958" y="-0.40625" style="font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448"> </tspan>
      <tspan x="50.589355" y="-0.40625" style="font-style: oblique; font-size: 9.5px; font-family: 'DejaVu Sans'; fill: #253448">y</tspan>
     </text>
    </g>
""",
    25: r"""    <g id="patch_37">
     <path d="M 335.255368 267.202857 
L 600.841775 267.202857 
L 600.841775 248.282857 
L 335.255368 248.282857 
z
" style="fill: #ffffff"/>
    </g>
""",
    26: r"""    <!-- Chain rule: $\partial\mathcal{L}/\partial W$ and $\partial\mathcal{L}/\partial b$ -->
    <g style="fill: #66788a" transform="translate(387.551429 286.995312)">
     <text>
      <tspan x="0" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">C</tspan>
      <tspan x="7.680664" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">h</tspan>
      <tspan x="14.652344" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">a</tspan>
      <tspan x="21.393066" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">i</tspan>
      <tspan x="24.449219" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">n</tspan>
      <tspan x="31.420898" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a"> </tspan>
      <tspan x="34.91748" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">r</tspan>
      <tspan x="39.439941" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">u</tspan>
      <tspan x="46.411621" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">l</tspan>
      <tspan x="49.467773" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">e</tspan>
      <tspan x="56.235352" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">:</tspan>
      <tspan x="59.941406" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a"> </tspan>
      <tspan x="63.437988" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">∂</tspan>
      <tspan x="76.748978" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">/</tspan>
      <tspan x="80.455032" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">∂</tspan>
      <tspan x="97.019485" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a"> </tspan>
      <tspan x="100.516068" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">a</tspan>
      <tspan x="107.25679" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">n</tspan>
      <tspan x="114.22847" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">d</tspan>
      <tspan x="121.210892" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a"> </tspan>
      <tspan x="124.707474" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">∂</tspan>
      <tspan x="138.018463" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">/</tspan>
      <tspan x="141.724518" y="-0.640625" style="font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">∂</tspan>
      <tspan x="69.125977" y="-0.640625" style="font-style: normal; font-size: 11px; font-family: 'Cambria Math', 'STIX Two Math', serif; fill: #66788a">ℒ</tspan>
      <tspan x="130.395462" y="-0.640625" style="font-style: normal; font-size: 11px; font-family: 'Cambria Math', 'STIX Two Math', serif; fill: #66788a">ℒ</tspan>
      <tspan x="86.143021" y="-0.640625" style="font-style: oblique; font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">W</tspan>
      <tspan x="147.412506" y="-0.640625" style="font-style: oblique; font-size: 11px; font-family: 'DejaVu Sans'; fill: #66788a">b</tspan>
     </text>
    </g>
""",
    29: r"""    <!-- $w\leftarrow w-\alpha\,\frac{\partial\mathcal{L}}{\partial w}$ -->
    <g style="fill: #253448" transform="translate(475.632857 356.399571)">
     <text>
      <tspan x="0" y="-0.24375" style="font-style: oblique; font-size: 15px; font-family: 'DejaVu Sans'; fill: #253448">w</tspan>
      <tspan x="30.681152" y="-0.24375" style="font-style: oblique; font-size: 15px; font-family: 'DejaVu Sans'; fill: #253448">w</tspan>
      <tspan x="61.362305" y="-0.24375" style="font-style: oblique; font-size: 15px; font-family: 'DejaVu Sans'; fill: #253448">α</tspan>
      <tspan x="15.19043" y="-0.24375" style="font-size: 15px; font-family: 'DejaVu Sans'; fill: #253448">←</tspan>
      <tspan x="45.871582" y="-0.24375" style="font-size: 15px; font-family: 'DejaVu Sans'; fill: #253448">−</tspan>
      <tspan x="73.685351" y="4.829687" style="font-size: 10.5px; font-family: 'DejaVu Sans'; fill: #253448">∂</tspan>
      <tspan x="74.685351" y="-6.967188" style="font-size: 10.5px; font-family: 'DejaVu Sans'; fill: #253448">∂</tspan>
      <tspan x="80.114795" y="-6.967188" style="font-style: normal; font-size: 10.5px; font-family: 'Cambria Math', 'STIX Two Math', serif; fill: #253448">ℒ</tspan>
      <tspan x="79.114795" y="4.829687" style="font-style: oblique; font-size: 10.5px; font-family: 'DejaVu Sans'; fill: #253448">w</tspan>
     </text>
     <rect x="73.685351" y="-4.064063" width="14.01709" height="0.9375"/>
    </g>
""",
}


def point(value):
    return f"{value:.6f}".rstrip("0").rstrip(".")


def grid_point(value):
    # Recover the original subpixel grid from coordinates rounded in the source SVG.
    return round(value * 7000) / 7000


def commands(*lines):
    return "".join(line + ("\n" if line == "z" else " \n") for line in lines)


def graphic_group(identifier, body):
    return f'   <g id="{identifier}">\n{body}   </g>\n'


def path(data, style):
    return f'    <path d="{data}" clip-path="url(#p01ab6ca7ff)" style="{style}"/>\n'


def rounded_box(left, right, top, bottom, radius):
    left, right, top, bottom, radius = map(grid_point, (left, right, top, bottom, radius))
    a, b = point(left + radius), point(right - radius)
    c, d = point(top + radius), point(bottom - radius)
    left, right, top, bottom = map(point, (left, right, top, bottom))
    return commands(
        f"M {a} {bottom}",
        f"L {b} {bottom}",
        f"Q {right} {bottom} {right} {d}",
        f"L {right} {c}",
        f"Q {right} {top} {b} {top}",
        f"L {a} {top}",
        f"Q {left} {top} {left} {c}",
        f"L {left} {d}",
        f"Q {left} {bottom} {a} {bottom}",
        "z",
    )


def circle(x, y):
    # Two cubic curves describe one quadrant of the supplied circle template.
    quarter = [
        (0.2652031, -1),
        (0.5195798707848535, -0.8946336915882417),
        (0.7071067811865476, -0.7071067811865476),
        (0.8946336915882417, -0.5195798707848535),
        (1, -0.2652031),
        (1, 0),
    ]
    x, y = grid_point(x), grid_point(y)
    lines = [f"M {point(x)} {point(y + NODE_RADIUS)}"]
    for _ in range(4):
        for start in (0, 3):
            coordinates = [
                f"{point(x + dx * NODE_RADIUS)} {point(y - dy * NODE_RADIUS)}"
                for dx, dy in quarter[start : start + 3]
            ]
            lines.append("C " + " ".join(coordinates))
        quarter = [(-dy, dx) for dx, dy in quarter]
    return commands(*lines, "z")


def draw_network():
    parts = []
    for index, (left, right, top, bottom, radius, fill, border) in enumerate(BOXES, 2):
        style = f"fill: {fill}; stroke: {border}; stroke-width: 1.2; stroke-linejoin: miter"
        parts.append(graphic_group(f"patch_{index}", path(rounded_box(left, right, top, bottom, radius), style)))

    edge_style = "fill: none; stroke: #b5c3d0; stroke-width: 0.72; stroke-linecap: square"
    edge_number = 1
    for left, right in pairwise(NODE_COLUMNS):
        start = point(grid_point(left) + NODE_RADIUS)
        end = point(grid_point(right) - NODE_RADIUS)
        for source_y in NODE_ROWS:
            for target_y in NODE_ROWS:
                edge = commands(f"M {start} {point(source_y)}", f"L {end} {point(target_y)}")
                parts.append(graphic_group(f"line2d_{edge_number}", path(edge, edge_style)))
                edge_number += 1

    flow_style = "fill: none; stroke-dasharray: 6.66,2.88; stroke-dashoffset: 0; stroke: #b75b19; stroke-width: 1.8"
    parts.append(graphic_group("line2d_37", path(commands("M 764.63 226.282286", "L 764.63 257.742857"), flow_style)))

    node_style = "fill: #ffffff; stroke: #2474a8; stroke-width: 1.5; stroke-linejoin: miter"
    index = 10
    for x in NODE_COLUMNS:
        for y in NODE_ROWS:
            parts.append(graphic_group(f"patch_{index}", path(circle(x, y), node_style)))
            index += 1

    for index, (color, width, dashes, shaft, tip) in enumerate(ARROWS, 25):
        dash_style = f"stroke-dasharray: {dashes}; stroke-dashoffset: 0; " if dashes else ""
        stroke = f"{dash_style}stroke: {color}; stroke-width: {width}; stroke-linecap: round"
        body = path(commands(*shaft), f"fill: none; {stroke}")
        body += path(commands(*tip), f"fill: {color}; {stroke}")
        parts.append(graphic_group(f"patch_{index}", body))
    return "".join(parts)


def draw_labels():
    bodies = POSITIONED_LABEL_PARTS.copy()
    for index, x, y, size, color, bold, label in PLAIN_LABELS:
        weight = "font-weight: 700; " if bold else ""
        style = f"{weight}font-size: {size}px; font-family: 'DejaVu Sans'; text-anchor: middle; fill: {color}"
        tag = f'    <text style="{style}" x="{x}" y="{y}" transform="rotate(-0 {x} {y})">{label}</text>\n'
        bodies[index] = bodies.get(index, "") + tag
    return "".join(graphic_group(f"text_{number}", bodies[number]) for number in sorted(bodies))


def render():
    return (SVG_HEADER + draw_network() + draw_labels() + SVG_FOOTER).encode("utf-8")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New SVG output path.")
    args = parser.parse_args()
    with args.output.open("xb") as handle:
        handle.write(render())


if __name__ == "__main__":
    main()
