"""Recreate the approved Figure 1 from its vector coordinates.

The four traces illustrate plasticity. Their coordinates reproduce the
approved drawing and do not represent experimental observations.
"""

from argparse import ArgumentParser
from pathlib import Path
from xml.sax.saxutils import escape


SVG_HEADER = """<?xml version="1.0" encoding="utf-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
  "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" width="843.939344pt" height="324.103703pt" viewBox="0 0 843.939344 324.103703" xmlns="http://www.w3.org/2000/svg" version="1.1">
 <metadata>
  <rdf:RDF xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:cc="http://creativecommons.org/ns#" xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
   <cc:Work>
    <dc:type rdf:resource="http://purl.org/dc/dcmitype/StillImage"/>
    <dc:date>2026-12-01T05:50:55.583133</dc:date>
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
"""

BLUE = "fill: none; stroke: #1f77b4; stroke-width: 2.8; stroke-linecap: square"
ORANGE = "fill: none; stroke-dasharray: 10.36,4.48; stroke-dashoffset: 0; stroke: #ff7f0e; stroke-width: 2.8"
GRID = "fill: none; stroke: #b0b0b0; stroke-opacity: 0.13; stroke-width: 0.8; stroke-linecap: square"
AXIS = "fill: none; stroke: #8c8c8c; stroke-width: 0.8; stroke-linejoin: miter; stroke-linecap: square"
ARROW = "fill: none; stroke: #595959; stroke-width: 1.25; stroke-linecap: round"
WHITE = "fill: #ffffff"
TOP = "66.816"
BOTTOM = "237.888"

# Curve vertices in SVG points, in the order used by the approved export.
EARLY_LEARNING = (
    '58.88875 203.6736', '63.398984 195.931462',
    '67.909218 188.697126', '72.419453 181.937284',
    '76.929687 175.620816', '81.439921 169.71864',
    '85.950155 164.203583', '90.46039 159.050256',
    '94.970624 154.234931', '99.480858 149.73544',
    '103.991092 145.531067', '108.501327 141.602456',
    '113.011561 137.93152', '117.521795 134.501358',
    '122.032029 131.296178', '126.542264 128.301223',
    '132.555909 124.611267', '138.569555 121.240426',
    '144.583201 118.161102', '150.596846 115.348085',
    '156.610492 112.778343', '162.624138 110.430837',
    '168.637783 108.286349', '176.15484 105.86463',
    '183.671897 103.701812', '191.188955 101.770215',
    '198.706012 100.045121', '207.72648 98.216677',
    '216.746949 96.620219', '227.270828 95.011836',
    '237.794708 93.638918', '249.822 92.314211',
    '261.849291 91.208723', '275.379994 90.182156',
    '290.414108 89.261656', '308.455045 88.399504',
    '327.999393 87.695107', '350.550564 87.102192',
    '358.067622 86.945222', '358.067622 86.945222',
)

LATE_LEARNING = (
    '58.88875 203.6736', '69.41263 199.894702',
    '79.93651 196.34141', '90.46039 193.000254',
    '102.487681 189.425338', '114.514972 186.093281',
    '126.542264 182.987584', '138.569555 180.092869',
    '152.100258 177.070698', '165.63096 174.278498',
    '179.161663 171.69877', '194.195777 169.061978',
    '209.229891 166.647161', '225.767417 164.22499',
    '242.304943 162.026148', '260.34588 159.857973',
    '278.386817 157.906942', '297.931165 156.013196',
    '318.978925 154.201917', '341.530096 152.493433',
    '358.067622 151.376267', '358.067622 151.376267',
)

PLASTICITY_MAINTAINED = (
    '501.374301 101.0304', '531.442529 99.515549',
    '547.980055 98.901012', '563.014169 98.561627',
    '576.544872 98.4644', '590.075574 98.572985',
    '605.109689 98.923882', '621.647214 99.548435',
    '642.694974 100.587021', '683.287082 102.641611',
    '699.824608 103.225193', '714.858722 103.529542',
    '728.389425 103.592564', '741.920127 103.450081',
    '756.954242 103.06518', '773.491767 102.411526',
    '796.042938 101.273099', '800.553173 101.0304',
    '800.553173 101.0304',
)

PLASTICITY_LOST = (
    '501.374301 101.0304', '508.891358 106.342149',
    '516.408415 111.330508', '523.925472 116.015167',
    '531.442529 120.414614', '538.959586 124.546215',
    '546.476643 128.426275', '553.993701 132.07011',
    '561.510758 135.492102', '569.027815 138.705756',
    '578.048283 142.304939', '587.068752 145.6428',
    '596.08922 148.738312', '605.109689 151.60907',
    '614.130157 154.271394', '624.654037 157.134129',
    '635.177917 159.755867', '645.701797 162.156898',
    '657.729088 164.654439', '669.756379 166.913173',
    '681.783671 168.955933', '695.314374 171.021516',
    '708.845076 172.866273', '723.87919 174.685635',
    '738.913305 176.290209', '755.45083 177.837331',
    '773.491767 179.298281', '793.036115 180.651192',
    '800.553173 181.115473', '800.553173 181.115473',
)


PANELS = (
    {
        "edges": ("58.88875", "364.051199"),
        "clip": "pb65a943d17",
        "start_end": (("58.88875", "Start"), ("358.067622", "End")),
        "x_label": ("211.469974", "Training progress within a task"),
        "y_label": ("21.318281", "Performance on current task"),
        "tick_x": "52.88875",
        "title": "A  |  Learning a new task",
        "curves": (EARLY_LEARNING, LATE_LEARNING),
        "legend_x": ("62.68875", "72.18875", "81.68875", "89.28875"),
        "legend_labels": ("Early in continual training", "Late in continual training"),
    },
    {
        "edges": ("501.374301", "806.53675"),
        "clip": "p66f22c125c",
        "start_end": (("501.374301", "Early tasks"), ("800.553173", "Later tasks")),
        "x_label": ("653.955526", "Sequence of comparable new tasks"),
        "y_label": ("463.803832", "Performance achieved on each task"),
        "tick_x": "495.374301",
        "title": "B  |  Across successive tasks",
        "curves": (PLASTICITY_MAINTAINED, PLASTICITY_LOST),
        "legend_x": ("505.174301", "514.674301", "524.174301", "531.774301"),
        "legend_labels": ("Plasticity maintained", "Plasticity lost"),
    },
)


def group(identifier, contents, level):
    pad = " " * level
    return f'{pad}<g id="{identifier}">\n{contents}{pad}</g>\n'


def path(commands, style, level, clip_id=None):
    points = "".join("z\n" if command == "z" else f"{command} \n" for command in commands)
    clip = f' clip-path="url(#{clip_id})"' if clip_id else ""
    return f'{" " * level}<path d="{points}"{clip} style="{style}"/>\n'


def label(number, text, x, y, level, *, size="11", align="middle", rotation="-0", bold=False, color=None):
    weight = "font-weight: 700; " if bold else ""
    fill = f"; fill: {color}" if color else ""
    style = f"{weight}font-size: {size}px; font-family: 'DejaVu Sans'; text-anchor: {align}{fill}"
    element = (
        f'{" " * (level + 1)}<text style="{style}" x="{x}" y="{y}" '
        f'transform="rotate({rotation} {x} {y})">{escape(text)}</text>\n'
    )
    return group(f"text_{number}", element, level)


def rectangle(left, right, top, bottom, level):
    commands = (f"M {left} {bottom}", f"L {right} {bottom}", f"L {right} {top}", f"L {left} {top}", "z")
    return path(commands, WHITE, level)


def draw_x_axis(panel, tick, line, text):
    contents = []
    for offset, (x, value) in enumerate(panel["start_end"]):
        tick_body = f'     <g id="line2d_{line + offset}"/>\n'
        tick_body += label(text + offset, value, x, "252.246281", 5)
        contents.append(group(f"xtick_{tick + offset}", tick_body, 4))
    x, title = panel["x_label"]
    contents.append(label(text + 2, title, x, "266.892219", 4))
    return group(f"matplotlib.axis_{tick}", "".join(contents), 3)


def draw_y_axis(panel, axis, tick, line, text):
    left, right = panel["edges"]
    contents = []
    for offset, (value, y, label_y) in enumerate((
        ("Low", "220.7808", "224.959941"),
        ("High", "83.9232", "88.102341"),
    )):
        grid = path((f"M {left} {y}", f"L {right} {y}"), GRID, 6, panel["clip"])
        tick_body = group(f"line2d_{line + 2 * offset}", grid, 5)
        tick_body += f'     <g id="line2d_{line + 2 * offset + 1}"/>\n'
        tick_body += label(text + offset, value, panel["tick_x"], label_y, 5, align="end")
        contents.append(group(f"ytick_{tick + offset}", tick_body, 4))
    x, title = panel["y_label"]
    contents.append(label(text + 2, title, x, "152.352", 4, rotation="-90"))
    return group(f"matplotlib.axis_{axis}", "".join(contents), 3)


def draw_learning_gap():
    arrow_paths = (
        ("M 343.108678 147.977052", "Q 343.108678 119.160135 343.108678 90.343218"),
        ("M 345.308678 143.577052", "L 343.108678 147.977052", "L 340.908678 143.577052"),
        ("M 340.908678 94.743218", "L 343.108678 90.343218", "L 345.308678 94.743218"),
    )
    arrow = group("patch_5", "".join(path(commands, ARROW, 4) for commands in arrow_paths), 3)
    return arrow + label(7, "Learning gap", "331.141523", "121.644182", 3, size="9", align="end", color="#404040")


def draw_legend(number, panel, line, text):
    start, middle, end, label_x = panel["legend_x"]
    contents = []
    for offset, (style, y, label_y) in enumerate((
        (BLUE, "278.085196", "281.410196"),
        (ORANGE, "292.029414", "295.354414"),
    )):
        commands = (f"M {start} {y}", f"L {middle} {y}", f"L {end} {y}")
        contents.append(group(f"line2d_{line + offset}", path(commands, style, 5), 4))
        contents.append(label(text + offset, panel["legend_labels"][offset],
                              label_x, label_y, 4, size="9.5", align="start"))
    return group(f"legend_{number}", "".join(contents), 3)


def draw_panel(number, panel):
    left, right = panel["edges"]
    first = number == 1
    patch = 2 if first else 6
    line = 1 if first else 11
    text = 1 if first else 11
    tick = 1 if first else 3
    title_id = 8 if first else 17

    contents = [group(f"patch_{patch}", rectangle(left, right, TOP, BOTTOM, 4), 3)]
    contents.append(draw_x_axis(panel, tick, line, text))
    contents.append(draw_y_axis(panel, tick + 1, tick, line + 2, text + 3))

    for offset, (vertices, style) in enumerate(zip(panel["curves"], (BLUE, ORANGE), strict=True)):
        commands = (f"M {vertices[0]}", *(f"L {vertex}" for vertex in vertices[1:]))
        curve = path(commands, style, 4, panel["clip"])
        contents.append(group(f"line2d_{line + 6 + offset}", curve, 3))

    vertical = (f"M {left} {BOTTOM}", f"L {left} {TOP}")
    horizontal = (f"M {left} {BOTTOM}", f"L {right} {BOTTOM}")
    contents.append(group(f"patch_{patch + 1}", path(vertical, AXIS, 4), 3))
    contents.append(group(f"patch_{patch + 2}", path(horizontal, AXIS, 4), 3))
    if first:
        contents.append(draw_learning_gap())
    contents.append(label(title_id, panel["title"], left, "53.816", 3, size="13", align="start", bold=True))
    contents.append(draw_legend(number, panel, line + 8, title_id + 1))
    return group(f"axes_{number}", "".join(contents), 2)


def render():
    background = rectangle("0", "843.939344", "0", "324.103703", 3)
    contents = [group("patch_1", background, 2)]
    for number, panel in enumerate(PANELS, start=1):
        contents.append(draw_panel(number, panel))
    contents.append(label(20, "Loss of plasticity during continual learning",
                          "402.97675", "26.637187", 2, size="18", bold=True))
    contents.append(label(21, "Conceptual illustration only — curves are synthetic, not experimental measurements.",
                          "402.97675", "309.168", 2, size="9.5", color="#525252"))

    clips = []
    for panel in PANELS:
        x = panel["edges"][0]
        clips.append(
            f'  <clipPath id="{panel["clip"]}">\n'
            f'   <rect x="{x}" y="{TOP}" width="305.162449" height="171.072"/>\n'
            "  </clipPath>\n"
        )
    footer = " <defs>\n" + "".join(clips) + " </defs>\n</svg>\n"
    return (SVG_HEADER + group("figure_1", "".join(contents), 1) + footer).encode("utf-8")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New SVG output path.")
    args = parser.parse_args()
    with args.output.open("xb") as output:
        output.write(render())


if __name__ == "__main__":
    main()
