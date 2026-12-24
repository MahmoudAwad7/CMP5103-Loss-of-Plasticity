"""Regenerate the approved CBP worked example SVG with Python 3.

The path coordinates preserve the approved panel, network and arrow geometry.
Labels use the original text and font styling. Equation characters retain the
approved export's exact positions. No original SVG or plotting library is needed.
"""

from argparse import ArgumentParser
from pathlib import Path
from xml.sax.saxutils import escape


SVG_HEADER = ('<?xml version="1.0" encoding="utf-8" standalone="no"?>\n'
 '<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"\n'
 '  "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">\n'
 '<svg xmlns:xlink="http://www.w3.org/1999/xlink" width="936pt" height="612pt" viewBox="0 0 936 612" '
 'xmlns="http://www.w3.org/2000/svg" version="1.1">\n'
 ' <metadata>\n'
 '  <rdf:RDF xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:cc="http://creativecommons.org/ns#" '
 'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">\n'
 '   <cc:Work>\n'
 '    <dc:type rdf:resource="http://purl.org/dc/dcmitype/StillImage"/>\n'
 '    <dc:date>2026-12-01T21:18:48.055034</dc:date>\n'
 '    <dc:format>image/svg+xml</dc:format>\n'
 '    <dc:creator>\n'
 '     <cc:Agent>\n'
 '      <dc:title>Matplotlib v3.10.8, https://matplotlib.org/</dc:title>\n'
 '     </cc:Agent>\n'
 '    </dc:creator>\n'
 '   </cc:Work>\n'
 '  </rdf:RDF>\n'
 ' </metadata>\n'
 ' <defs>\n'
 '  <style type="text/css">*{stroke-linejoin: round; stroke-linecap: butt}</style>\n'
 ' </defs>\n')

PATCHES = {'patch_1': [(False, 'fill: #ffffff', 'M 0 612 \nL 936 612 \nL 936 0 \nL 0 0 \nz\n')],
 'patch_2': [(True,
              'fill: #ffffff; stroke: #cbd6e2; stroke-linejoin: miter',
              'M 31.32 353.88 \n'
              'L 460.44 353.88 \n'
              'Q 467.64 353.88 467.64 346.68 \n'
              'L 467.64 79.56 \n'
              'Q 467.64 72.36 460.44 72.36 \n'
              'L 31.32 72.36 \n'
              'Q 24.12 72.36 24.12 79.56 \n'
              'L 24.12 346.68 \n'
              'Q 24.12 353.88 31.32 353.88 \n'
              'z\n')],
 'patch_3': [(True,
              'fill: #ffffff; stroke: #cbd6e2; stroke-linejoin: miter',
              'M 488.52 353.88 \n'
              'L 904.68 353.88 \n'
              'Q 911.88 353.88 911.88 346.68 \n'
              'L 911.88 79.56 \n'
              'Q 911.88 72.36 904.68 72.36 \n'
              'L 488.52 72.36 \n'
              'Q 481.32 72.36 481.32 79.56 \n'
              'L 481.32 346.68 \n'
              'Q 481.32 353.88 488.52 353.88 \n'
              'z\n')],
 'patch_4': [(True,
              'fill: #eff5fb; stroke: #2868a7; stroke-width: 1.2; stroke-linejoin: miter',
              'M 122.76 186.84 \n'
              'L 329.4 186.84 \n'
              'Q 335.16 186.84 335.16 181.08 \n'
              'L 335.16 135.72 \n'
              'Q 335.16 129.96 329.4 129.96 \n'
              'L 122.76 129.96 \n'
              'Q 117 129.96 117 135.72 \n'
              'L 117 181.08 \n'
              'Q 117 186.84 122.76 186.84 \n'
              'z\n')],
 'patch_5': [(True,
              'fill: #eaf5ef; stroke: #227956; stroke-width: 1.2; stroke-linejoin: miter',
              'M 122.76 251.64 \n'
              'L 329.4 251.64 \n'
              'Q 335.16 251.64 335.16 245.88 \n'
              'L 335.16 200.52 \n'
              'Q 335.16 194.76 329.4 194.76 \n'
              'L 122.76 194.76 \n'
              'Q 117 194.76 117 200.52 \n'
              'L 117 245.88 \n'
              'Q 117 251.64 122.76 251.64 \n'
              'z\n')],
 'patch_6': [(True,
              'fill: #fff3e4; stroke: #b46a20; stroke-width: 1.2; stroke-linejoin: miter',
              'M 122.76 316.44 \n'
              'L 329.4 316.44 \n'
              'Q 335.16 316.44 335.16 310.68 \n'
              'L 335.16 265.32 \n'
              'Q 335.16 259.56 329.4 259.56 \n'
              'L 122.76 259.56 \n'
              'Q 117 259.56 117 265.32 \n'
              'L 117 310.68 \n'
              'Q 117 316.44 122.76 316.44 \n'
              'z\n')],
 'patch_7': [(True,
              'fill: #eff5fb; stroke: #cbd6e2; stroke-linejoin: miter',
              'M 505.8 153.72 \n'
              'L 886.68 153.72 \n'
              'Q 893.88 153.72 893.88 146.52 \n'
              'L 893.88 117 \n'
              'Q 893.88 109.8 886.68 109.8 \n'
              'L 505.8 109.8 \n'
              'Q 498.6 109.8 498.6 117 \n'
              'L 498.6 146.52 \n'
              'Q 498.6 153.72 505.8 153.72 \n'
              'z\n')],
 'patch_8': [(True,
              'fill: #eff5fb; stroke: #2868a7; stroke-width: 1.1; stroke-linejoin: miter',
              'M 506.52 287.64 \n'
              'L 677.16 287.64 \n'
              'Q 684.36 287.64 684.36 280.44 \n'
              'L 684.36 177.48 \n'
              'Q 684.36 170.28 677.16 170.28 \n'
              'L 506.52 170.28 \n'
              'Q 499.32 170.28 499.32 177.48 \n'
              'L 499.32 280.44 \n'
              'Q 499.32 287.64 506.52 287.64 \n'
              'z\n')],
 'patch_9': [(True,
              'fill: #eaf5ef; stroke: #227956; stroke-width: 1.1; stroke-linejoin: miter',
              'M 716.04 287.64 \n'
              'L 886.68 287.64 \n'
              'Q 893.88 287.64 893.88 280.44 \n'
              'L 893.88 177.48 \n'
              'Q 893.88 170.28 886.68 170.28 \n'
              'L 716.04 170.28 \n'
              'Q 708.84 170.28 708.84 177.48 \n'
              'L 708.84 280.44 \n'
              'Q 708.84 287.64 716.04 287.64 \n'
              'z\n')],
 'patch_10': [(True,
               'fill: #ffffff; stroke: #cbd6e2; stroke-linejoin: miter',
               'M 31.32 568.44 \n'
               'L 904.68 568.44 \n'
               'Q 911.88 568.44 911.88 561.24 \n'
               'L 911.88 374.04 \n'
               'Q 911.88 366.84 904.68 366.84 \n'
               'L 31.32 366.84 \n'
               'Q 24.12 366.84 24.12 374.04 \n'
               'L 24.12 561.24 \n'
               'Q 24.12 568.44 31.32 568.44 \n'
               'z\n')],
 'patch_11': [(True,
               'fill: #eaf5ef; stroke: #227956; stroke-width: 1.1; stroke-linejoin: miter',
               'M 48.6 521.64 \n'
               'L 283.32 521.64 \n'
               'Q 290.52 521.64 290.52 514.44 \n'
               'L 290.52 417.96 \n'
               'Q 290.52 410.76 283.32 410.76 \n'
               'L 48.6 410.76 \n'
               'Q 41.4 410.76 41.4 417.96 \n'
               'L 41.4 514.44 \n'
               'Q 41.4 521.64 48.6 521.64 \n'
               'z\n')],
 'patch_12': [(True,
               'fill: #eff5fb; stroke: #2868a7; stroke-width: 1.1; stroke-linejoin: miter',
               'M 347.4 521.64 \n'
               'L 581.4 521.64 \n'
               'Q 588.6 521.64 588.6 514.44 \n'
               'L 588.6 417.96 \n'
               'Q 588.6 410.76 581.4 410.76 \n'
               'L 347.4 410.76 \n'
               'Q 340.2 410.76 340.2 417.96 \n'
               'L 340.2 514.44 \n'
               'Q 340.2 521.64 347.4 521.64 \n'
               'z\n')],
 'patch_13': [(True,
               'fill: #eff5fb; stroke: #2868a7; stroke-width: 1.1; stroke-linejoin: miter',
               'M 644.76 521.64 \n'
               'L 886.68 521.64 \n'
               'Q 893.88 521.64 893.88 514.44 \n'
               'L 893.88 417.96 \n'
               'Q 893.88 410.76 886.68 410.76 \n'
               'L 644.76 410.76 \n'
               'Q 637.56 410.76 637.56 417.96 \n'
               'L 637.56 514.44 \n'
               'Q 637.56 521.64 644.76 521.64 \n'
               'z\n')],
 'patch_14': [(True,
               'fill: none; stroke: #2868a7; stroke-width: 0.8; stroke-linecap: round',
               'M 88.67061 221.376709 \nQ 102.601179 190.797412 116.16095 161.032061 \n'),
              (True,
               'fill: #2868a7; stroke: #2868a7; stroke-width: 0.8; stroke-linecap: round',
               'M 111.986992 164.405201 \nL 116.16095 161.032061 \nL 116.355088 166.395111 \nz\n')],
 'patch_15': [(True,
               'fill: none; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 336.705205 159.011104 \nQ 372.961071 170.640343 408.258788 181.962253 \n'),
              (True,
               'fill: #9daec0; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 404.421181 178.210884 \nL 408.258788 181.962253 \nL 402.955128 182.781517 \nz\n')],
 'patch_16': [(True,
               'fill: none; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 335.976196 160.020044 \nQ 372.959891 210.959849 409.352412 261.085398 \n'),
              (True,
               'fill: #9daec0; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 408.474469 255.791135 \nL 409.352412 261.085398 \nL 404.590236 258.611194 \nz\n')],
 'patch_17': [(True,
               'fill: none; stroke: #2868a7; stroke-width: 0.8; stroke-linecap: round',
               'M 89.839951 223.2 \nQ 102.60056 223.2 114.466741 223.2 \n'),
              (True,
               'fill: #2868a7; stroke: #2868a7; stroke-width: 0.8; stroke-linecap: round',
               'M 109.666741 220.8 \nL 114.466741 223.2 \nL 109.666741 225.6 \nz\n')],
 'patch_18': [(True,
               'fill: none; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 336.567788 222.266074 \nQ 372.959997 203.040002 408.462504 184.28396 \n'),
              (True,
               'fill: #9daec0; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 403.097285 184.404077 \nL 408.462504 184.28396 \nL 405.339466 188.648205 \nz\n')],
 'patch_19': [(True,
               'fill: none; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 336.567788 224.133926 \nQ 372.959997 243.359998 408.462504 262.11604 \n'),
              (True,
               'fill: #9daec0; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 405.339466 257.751795 \nL 408.462504 262.11604 \nL 403.097285 261.995923 \nz\n')],
 'patch_20': [(True,
               'fill: none; stroke: #2868a7; stroke-width: 0.8; stroke-linecap: round',
               'M 88.67061 225.023291 \nQ 102.601179 255.602588 116.16095 285.367939 \n'),
              (True,
               'fill: #2868a7; stroke: #2868a7; stroke-width: 0.8; stroke-linecap: round',
               'M 116.355088 280.004889 \nL 116.16095 285.367939 \nL 111.986992 281.994799 \nz\n')],
 'patch_21': [(True,
               'fill: none; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 335.976196 286.379956 \nQ 372.959891 235.440151 409.352412 185.314602 \n'),
              (True,
               'fill: #9daec0; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 404.590236 187.788806 \nL 409.352412 185.314602 \nL 408.474469 190.608865 \nz\n')],
 'patch_22': [(True,
               'fill: none; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 336.705205 287.388896 \nQ 372.961071 275.759657 408.258788 264.437747 \n'),
              (True,
               'fill: #9daec0; stroke: #9daec0; stroke-width: 0.9; stroke-linecap: round',
               'M 402.955128 263.618483 \nL 408.258788 264.437747 \nL 404.421181 268.189116 \nz\n')],
 'patch_23': [(True,
               'fill: none; stroke: #227956; stroke-width: 1.6; stroke-linecap: round',
               'M 686.002588 229.68 \nQ 696.600283 229.68 705.409123 229.68 \n'),
              (True,
               'fill: #227956; stroke: #227956; stroke-width: 1.6; stroke-linecap: round',
               'M 700.609123 227.28 \nL 705.409123 229.68 \nL 700.609123 232.08 \nz\n')],
 'patch_24': [(True,
               'fill: none; stroke: #536477; stroke-width: 1.4; stroke-linecap: round',
               'M 292.878369 466.56 \nQ 314.640343 466.56 334.837069 466.56 \n'),
              (True,
               'fill: #536477; stroke: #536477; stroke-width: 1.4; stroke-linecap: round',
               'M 330.037069 464.16 \nL 334.837069 466.56 \nL 330.037069 468.96 \nz\n')],
 'patch_25': [(True,
               'fill: none; stroke: #536477; stroke-width: 1.4; stroke-linecap: round',
               'M 591.679687 466.56 \nQ 612.720342 466.56 632.195749 466.56 \n'),
              (True,
               'fill: #536477; stroke: #536477; stroke-width: 1.4; stroke-linecap: round',
               'M 627.395749 464.16 \nL 632.195749 466.56 \nL 627.395749 468.96 \nz\n')],
 'patch_26': [(True,
               'fill: #ffffff; stroke: #2868a7; stroke-width: 1.5; stroke-linejoin: miter',
               'M 72 239.04 \n'
               'C 76.200817 239.04 80.230145 237.370998 83.200571 234.400571 \n'
               'C 86.170998 231.430145 87.84 227.400817 87.84 223.2 \n'
               'C 87.84 218.999183 86.170998 214.969855 83.200571 211.999429 \n'
               'C 80.230145 209.029002 76.200817 207.36 72 207.36 \n'
               'C 67.799183 207.36 63.769855 209.029002 60.799429 211.999429 \n'
               'C 57.829002 214.969855 56.16 218.999183 56.16 223.2 \n'
               'C 56.16 227.400817 57.829002 231.430145 60.799429 234.400571 \n'
               'C 63.769855 237.370998 67.799183 239.04 72 239.04 \n'
               'z\n')],
 'patch_27': [(True,
               'fill: #ffffff; stroke: #2868a7; stroke-width: 1.5; stroke-linejoin: miter',
               'M 429.84 198.72 \n'
               'C 434.040817 198.72 438.070145 197.050998 441.040571 194.080571 \n'
               'C 444.010998 191.110145 445.68 187.080817 445.68 182.88 \n'
               'C 445.68 178.679183 444.010998 174.649855 441.040571 171.679429 \n'
               'C 438.070145 168.709002 434.040817 167.04 429.84 167.04 \n'
               'C 425.639183 167.04 421.609855 168.709002 418.639429 171.679429 \n'
               'C 415.669002 174.649855 414 178.679183 414 182.88 \n'
               'C 414 187.080817 415.669002 191.110145 418.639429 194.080571 \n'
               'C 421.609855 197.050998 425.639183 198.72 429.84 198.72 \n'
               'z\n')],
 'patch_28': [(True,
               'fill: #ffffff; stroke: #2868a7; stroke-width: 1.5; stroke-linejoin: miter',
               'M 429.84 279.36 \n'
               'C 434.040817 279.36 438.070145 277.690998 441.040571 274.720571 \n'
               'C 444.010998 271.750145 445.68 267.720817 445.68 263.52 \n'
               'C 445.68 259.319183 444.010998 255.289855 441.040571 252.319429 \n'
               'C 438.070145 249.349002 434.040817 247.68 429.84 247.68 \n'
               'C 425.639183 247.68 421.609855 249.349002 418.639429 252.319429 \n'
               'C 415.669002 255.289855 414 259.319183 414 263.52 \n'
               'C 414 267.720817 415.669002 271.750145 418.639429 274.720571 \n'
               'C 421.609855 277.690998 425.639183 279.36 429.84 279.36 \n'
               'z\n')]}

LABELS = {'text_1': ('Figure 8. Numerical worked example of CBP',
            '468',
            '32.528594',
            '19',
            'middle',
            '#173a63',
            True),
 'text_3': ('A  |  Assess features after SGD', '41.76', '98.474844', '13', 'start', '#173a63', True),
 'text_4': ('Saved forward activations; outgoing weights after SGD',
            '41.76',
            '119.981406',
            '9.5',
            'start',
            '#536477',
            False),
 'text_5': ('Input', '72', '253.043438', '9', 'middle', '#536477', False),
 'text_6': ('Outputs', '429.84', '150.803437', '9', 'middle', '#536477', False),
 'text_7': ('A', '127.44', '149.195312', '11', 'start', '#2868a7', True),
 'text_8': ('h = 1   v = (0.55, −0.55)', '149.76', '148.698625', '9.2', 'start', '#202e40', False),
 'text_9': ('q = 1.10    u = 1.42    age = 9', '127.44', '168.193812', '9.4', 'start', '#202e40', False),
 'text_10': ('KEEP', '324.72', '179.217125', '7.6', 'end', '#2868a7', True),
 'text_11': ('B', '127.44', '213.995312', '11', 'start', '#227956', True),
 'text_12': ('h = 2   v = (0.20, −0.20)', '149.76', '213.498625', '9.2', 'start', '#202e40', False),
 'text_13': ('q = 0.80    u = 0.40    age = 7', '127.44', '232.993812', '9.4', 'start', '#202e40', False),
 'text_14': ('RENEW', '324.72', '244.017125', '7.6', 'end', '#227956', True),
 'text_15': ('C', '127.44', '278.795312', '11', 'start', '#b46a20', True),
 'text_16': ('h = 1   v = (−0.65, 0.65)', '149.76', '278.298625', '9.2', 'start', '#202e40', False),
 'text_17': ('q = 1.30    u = 0.30    age = 3', '127.44', '297.793813', '9.4', 'start', '#202e40', False),
 'text_18': ('PROTECTED', '324.72', '308.817125', '7.6', 'end', '#b46a20', True),
 'text_19': ('Eligible: A, B (age > 3). C is protected despite its lower utility.',
             '41.76',
             '335.178625',
             '9.2',
             'start',
             '#536477',
             False),
 'text_20': ('B  |  Select and regenerate B', '499.68', '98.474844', '13', 'start', '#173a63', True),
 'text_22': ('Renew 1 unit', '878.4', '134.243437', '9', 'end', '#227956', True),
 'text_23': ('Before renewal', '510.48', '190.180125', '10.8', 'start', '#2868a7', True),
 'text_24': ('Incoming w = 2.01', '510.48', '212.751031', '9.1', 'start', '#202e40', False),
 'text_25': ('Own bias = 0.01', '510.48', '232.191031', '9.1', 'start', '#202e40', False),
 'text_26': ('Outgoing v = (0.20, −0.20)', '510.48', '251.631031', '9.1', 'start', '#202e40', False),
 'text_27': ('Utility = 0.40   Age = 7', '510.48', '271.071031', '9.1', 'start', '#202e40', False),
 'text_28': ('After renewal', '720', '190.180125', '10.8', 'start', '#227956', True),
 'text_29': ('Incoming w = 0.50', '720', '212.751031', '9.1', 'start', '#202e40', False),
 'text_30': ('Own bias = 0', '720', '232.191031', '9.1', 'start', '#202e40', False),
 'text_31': ('Outgoing v = (0, 0)', '720', '251.631031', '9.1', 'start', '#202e40', False),
 'text_32': ('Utility = 0   Age = 0', '720', '271.071031', '9.1', 'start', '#202e40', False),
 'text_34': ('A, C and output biases are unchanged by renewal.',
             '500.4',
             '335.178625',
             '9.2',
             'start',
             '#536477',
             False),
 'text_35': ('C  |  Learning resumes through ordinary SGD',
             '41.76',
             '392.234844',
             '13',
             'start',
             '#173a63',
             True),
 'text_36': ('Immediately after renewal', '52.56', '431.229125', '10.4', 'start', '#227956', True),
 'text_37': ('Incoming w = 0.500000', '52.56', '454.781406', '9.5', 'start', '#202e40', False),
 'text_38': ('Outgoing v = (0, 0)', '52.56', '474.221406', '9.5', 'start', '#202e40', False),
 'text_39': ('Utility = 0   Age = 0', '52.56', '493.661406', '9.5', 'start', '#202e40', False),
 'text_40': ('Credit = 0.125', '52.56', '513.101406', '9.5', 'start', '#202e40', False),
 'text_41': ('After the next example', '351.36', '431.26975', '10.4', 'start', '#2868a7', True),
 'text_42': ('Incoming w = 0.500000', '351.36', '454.781406', '9.5', 'start', '#202e40', False),
 'text_43': ('Outgoing v = (0.022607, −0.022607)',
             '351.36',
             '474.221406',
             '9.5',
             'start',
             '#202e40',
             False),
 'text_44': ('Utility = 0.004521   Age = 1', '351.36', '493.661406', '9.5', 'start', '#202e40', False),
 'text_45': ('Credit = 0.375', '351.36', '513.101406', '9.5', 'start', '#202e40', False),
 'text_46': ('After the following example', '648.72', '431.229125', '10.4', 'start', '#2868a7', True),
 'text_47': ('Incoming w = 0.501456', '648.72', '454.781406', '9.5', 'start', '#202e40', False),
 'text_48': ('Outgoing v = (0.038710, −0.038710)',
             '648.72',
             '474.221406',
             '9.5',
             'start',
             '#202e40',
             False),
 'text_49': ('Utility = 0.011359   Age = 2', '648.72', '493.661406', '9.5', 'start', '#202e40', False),
 'text_50': ('Credit = 0.625', '648.72', '513.101406', '9.5', 'start', '#202e40', False),
 'text_51': ('Fresh feature; no outgoing influence',
             '165.6',
             '546.803437',
             '9',
             'middle',
             '#227956',
             False),
 'text_52': ('Outgoing weights learn first', '464.4', '546.803437', '9', 'middle', '#2868a7', False),
 'text_53': ('Incoming weights can now learn', '766.08', '546.803437', '9', 'middle', '#2868a7', False),
 'text_54': ('Synthetic numerical example, not an experimental result. Values rounded to six decimal '
             'places where needed.',
             '468',
             '594.461406',
             '9.5',
             'middle',
             '#536477',
             False),
 'text_55': ('1', '72', '225.959375', '10', 'middle', '#2868a7', True),
 'text_56': ('0', '429.84', '185.639375', '10', 'middle', '#2868a7', True),
 'text_57': ('1', '429.84', '266.279375', '10', 'middle', '#2868a7', True)}

FORMULAS = {'text_2': ('Illustrative network: $x=1$, $y=0$  |  $\\alpha=0.1$, $\\eta=0.8$, $m=3$, $\\rho=0.125$',
            '#536477',
            '281.77',
            '56.195',
            [('I', '0', '-0.59375', '11', ''),
             ('l', '3.244141', '-0.59375', '11', ''),
             ('l', '6.300293', '-0.59375', '11', ''),
             ('u', '9.356445', '-0.59375', '11', ''),
             ('s', '16.328125', '-0.59375', '11', ''),
             ('t', '22.059082', '-0.59375', '11', ''),
             ('r', '26.37207', '-0.59375', '11', ''),
             ('a', '30.894531', '-0.59375', '11', ''),
             ('t', '37.635254', '-0.59375', '11', ''),
             ('i', '41.948242', '-0.59375', '11', ''),
             ('v', '45.004395', '-0.59375', '11', ''),
             ('e', '51.51416', '-0.59375', '11', ''),
             ('\xa0', '58.281738', '-0.59375', '11', ''),
             ('n', '61.77832', '-0.59375', '11', ''),
             ('e', '68.75', '-0.59375', '11', ''),
             ('t', '75.517578', '-0.59375', '11', ''),
             ('w', '79.830566', '-0.59375', '11', ''),
             ('o', '88.827148', '-0.59375', '11', ''),
             ('r', '95.557129', '-0.59375', '11', ''),
             ('k', '100.07959', '-0.59375', '11', ''),
             (':', '106.449707', '-0.59375', '11', ''),
             ('\xa0', '110.155762', '-0.59375', '11', ''),
             ('=', '122.305176', '-0.59375', '11', ''),
             ('1', '133.665039', '-0.59375', '11', ''),
             (',', '140.663574', '-0.59375', '11', ''),
             ('\xa0', '144.160156', '-0.59375', '11', ''),
             ('=', '156.30957', '-0.59375', '11', ''),
             ('0', '167.669434', '-0.59375', '11', ''),
             ('\xa0', '174.667969', '-0.59375', '11', ''),
             ('\xa0', '178.164551', '-0.59375', '11', ''),
             ('|', '181.661133', '-0.59375', '11', ''),
             ('\xa0', '185.367188', '-0.59375', '11', ''),
             ('\xa0', '188.86377', '-0.59375', '11', ''),
             ('=', '201.754395', '-0.59375', '11', ''),
             ('0', '213.114258', '-0.59375', '11', ''),
             ('.', '220.112793', '-0.59375', '11', ''),
             ('1', '223.609375', '-0.59375', '11', ''),
             (',', '230.60791', '-0.59375', '11', ''),
             ('\xa0', '234.104492', '-0.59375', '11', ''),
             ('=', '246.71582', '-0.59375', '11', ''),
             ('0', '258.075684', '-0.59375', '11', ''),
             ('.', '265.074219', '-0.59375', '11', ''),
             ('8', '268.320801', '-0.59375', '11', ''),
             (',', '275.319336', '-0.59375', '11', ''),
             ('\xa0', '278.815918', '-0.59375', '11', ''),
             ('=', '295.170898', '-0.59375', '11', ''),
             ('3', '306.530762', '-0.59375', '11', ''),
             (',', '313.529297', '-0.59375', '11', ''),
             ('\xa0', '317.025879', '-0.59375', '11', ''),
             ('=', '329.647949', '-0.59375', '11', ''),
             ('0', '341.007812', '-0.59375', '11', ''),
             ('.', '348.006348', '-0.59375', '11', ''),
             ('1', '351.50293', '-0.59375', '11', ''),
             ('2', '358.501465', '-0.59375', '11', ''),
             ('5', '365.5', '-0.59375', '11', ''),
             ('x', '113.652344', '-0.59375', '11', 'font-style: oblique; '),
             ('y', '147.656738', '-0.59375', '11', 'font-style: oblique; '),
             ('α', '192.360352', '-0.59375', '11', 'font-style: oblique; '),
             ('η', '237.601074', '-0.59375', '11', 'font-style: oblique; '),
             ('m', '282.3125', '-0.59375', '11', 'font-style: oblique; '),
             ('ρ', '320.522461', '-0.59375', '11', 'font-style: oblique; ')]),
 'text_21': ('$c=0.875+0.125(2)=1.125>1$',
             '#173a63',
             '511.2',
             '135.07125',
             [('c', '0', '-0.890625', '12', 'font-style: oblique; '),
              ('=', '8.935547', '-0.890625', '12', ''),
              ('0', '21.328125', '-0.890625', '12', ''),
              ('.', '28.962891', '-0.890625', '12', ''),
              ('8', '32.402344', '-0.890625', '12', ''),
              ('7', '40.037109', '-0.890625', '12', ''),
              ('5', '47.671875', '-0.890625', '12', ''),
              ('+', '57.644531', '-0.890625', '12', ''),
              ('0', '70.037109', '-0.890625', '12', ''),
              ('.', '77.671875', '-0.890625', '12', ''),
              ('1', '81.486328', '-0.890625', '12', ''),
              ('2', '89.121094', '-0.890625', '12', ''),
              ('5', '96.755859', '-0.890625', '12', ''),
              ('(', '104.390625', '-0.890625', '12', ''),
              ('2', '109.072266', '-0.890625', '12', ''),
              (')', '116.707031', '-0.890625', '12', ''),
              ('=', '123.726562', '-0.890625', '12', ''),
              ('1', '136.119141', '-0.890625', '12', ''),
              ('.', '143.753906', '-0.890625', '12', ''),
              ('1', '147.568359', '-0.890625', '12', ''),
              ('2', '155.203125', '-0.890625', '12', ''),
              ('5', '162.837891', '-0.890625', '12', ''),
              ('>', '172.810547', '-0.890625', '12', ''),
              ('1', '185.203125', '-0.890625', '12', '')]),
 'text_33': ('Remaining credit: $1.125-1=0.125$',
             '#173a63',
             '500.4',
             '313.209',
             [('R', '0', '-0.640625', '10.7', 'font-weight: 700; '),
              ('e', '8.27771', '-0.640625', '10.7', 'font-weight: 700; '),
              ('m', '15.568604', '-0.640625', '10.7', 'font-weight: 700; '),
              ('a', '26.77002', '-0.640625', '10.7', 'font-weight: 700; '),
              ('i', '34.02417', '-0.640625', '10.7', 'font-weight: 700; '),
              ('n', '37.708984', '-0.640625', '10.7', 'font-weight: 700; '),
              ('i', '45.362061', '-0.640625', '10.7', 'font-weight: 700; '),
              ('n', '49.046875', '-0.640625', '10.7', 'font-weight: 700; '),
              ('g', '56.699951', '-0.640625', '10.7', 'font-weight: 700; '),
              ('\xa0', '64.39502', '-0.640625', '10.7', 'font-weight: 700; '),
              ('c', '68.137573', '-0.640625', '10.7', 'font-weight: 700; '),
              ('r', '74.509888', '-0.640625', '10.7', 'font-weight: 700; '),
              ('e', '79.811401', '-0.640625', '10.7', 'font-weight: 700; '),
              ('d', '87.102295', '-0.640625', '10.7', 'font-weight: 700; '),
              ('i', '94.797363', '-0.640625', '10.7', 'font-weight: 700; '),
              ('t', '98.482178', '-0.640625', '10.7', 'font-weight: 700; '),
              (':', '103.620972', '-0.640625', '10.7', 'font-weight: 700; '),
              ('\xa0', '107.919922', '-0.640625', '10.7', 'font-weight: 700; '),
              ('1', '111.662476', '-0.640625', '10.7', ''),
              ('.', '118.501953', '-0.640625', '10.7', ''),
              ('1', '121.919067', '-0.640625', '10.7', ''),
              ('2', '128.758545', '-0.640625', '10.7', ''),
              ('5', '135.598022', '-0.640625', '10.7', ''),
              ('−', '144.53186', '-0.640625', '10.7', ''),
              ('1', '155.633545', '-0.640625', '10.7', ''),
              ('=', '164.567383', '-0.640625', '10.7', ''),
              ('0', '175.669067', '-0.640625', '10.7', ''),
              ('.', '182.508545', '-0.640625', '10.7', ''),
              ('1', '185.925659', '-0.640625', '10.7', ''),
              ('2', '192.765137', '-0.640625', '10.7', ''),
              ('5', '199.604614', '-0.640625', '10.7', '')])}

DRAWING_ORDER = ['patch_2',
 'patch_3',
 'patch_4',
 'patch_5',
 'patch_6',
 'patch_7',
 'patch_8',
 'patch_9',
 'patch_10',
 'patch_11',
 'patch_12',
 'patch_13',
 'patch_14',
 'patch_15',
 'patch_16',
 'patch_17',
 'patch_18',
 'patch_19',
 'patch_20',
 'patch_21',
 'patch_22',
 'patch_23',
 'patch_24',
 'patch_25',
 'text_1',
 'text_2',
 'text_3',
 'text_4',
 'patch_26',
 'text_5',
 'patch_27',
 'patch_28',
 'text_6',
 'text_7',
 'text_8',
 'text_9',
 'text_10',
 'text_11',
 'text_12',
 'text_13',
 'text_14',
 'text_15',
 'text_16',
 'text_17',
 'text_18',
 'text_19',
 'text_20',
 'text_21',
 'text_22',
 'text_23',
 'text_24',
 'text_25',
 'text_26',
 'text_27',
 'text_28',
 'text_29',
 'text_30',
 'text_31',
 'text_32',
 'text_33',
 'text_34',
 'text_35',
 'text_36',
 'text_37',
 'text_38',
 'text_39',
 'text_40',
 'text_41',
 'text_42',
 'text_43',
 'text_44',
 'text_45',
 'text_46',
 'text_47',
 'text_48',
 'text_49',
 'text_50',
 'text_51',
 'text_52',
 'text_53',
 'text_54',
 'text_55',
 'text_56',
 'text_57']


def draw_patch(name, indent):
    prefix = " " * indent
    lines = [f'{prefix}<g id="{name}">\n']
    for clipped, style, coordinates in PATCHES[name]:
        clip = ' clip-path="url(#p66fd670fc1)"' if clipped else ""
        lines.append(f'{prefix} <path d="{coordinates}"{clip} style="{style}"/>\n')
    lines.append(f"{prefix}</g>\n")
    return "".join(lines)


def draw_label(name):
    text, x, y, font_size, anchor, color, bold = LABELS[name]
    weight = "font-weight: 700; " if bold else ""
    style = (
        f"{weight}font-size: {font_size}px; font-family: 'DejaVu Sans'; "
        f"text-anchor: {anchor}; fill: {color}"
    )
    return (
        f'   <g id="{name}">\n'
        f'    <text style="{style}" x="{x}" y="{y}" '
        f'transform="rotate(-0 {x} {y})">{escape(text)}</text>\n'
        "   </g>\n"
    )


def draw_formula(name):
    equation, color, x, y, characters = FORMULAS[name]
    lines = [
        f'   <g id="{name}">\n',
        f"    <!-- {escape(equation)} -->\n",
        f'    <g style="fill: {color}" transform="translate({x} {y})">\n',
        "     <text>\n",
    ]
    for character, glyph_x, glyph_y, font_size, emphasis in characters:
        style = (
            f"{emphasis}font-size: {font_size}px; font-family: 'DejaVu Sans'; fill: {color}"
        )
        lines.append(
            f'      <tspan x="{glyph_x}" y="{glyph_y}" style="{style}">'
            f"{escape(character)}</tspan>\n"
        )
    lines.append("     </text>\n    </g>\n   </g>\n")
    return "".join(lines)


def render():
    svg = [
        SVG_HEADER,
        ' <g id="figure_1">\n',
        draw_patch("patch_1", indent=2),
        '  <g id="axes_1">\n',
    ]
    for name in DRAWING_ORDER:
        if name in PATCHES:
            svg.append(draw_patch(name, indent=3))
        elif name in LABELS:
            svg.append(draw_label(name))
        else:
            svg.append(draw_formula(name))
    svg.extend((
        "  </g>\n </g>\n <defs>\n",
        '  <clipPath id="p66fd670fc1">\n',
        '   <rect x="0" y="0" width="936" height="612"/>\n',
        "  </clipPath>\n </defs>\n</svg>\n",
    ))
    return "".join(svg).encode("utf-8")


def main():
    parser = ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    with args.output.open("xb") as file:
        file.write(render())


if __name__ == "__main__":
    main()
