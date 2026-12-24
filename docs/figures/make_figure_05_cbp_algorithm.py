"""Recreate the approved CBP algorithm overview as an SVG.

The flowchart stores its boxes, decision diamond, and connectors as path
coordinates. Labels retain the supplied font outlines, so the output does
not depend on locally installed fonts or a plotting library.
"""

from argparse import ArgumentParser
from pathlib import Path


CLIP = ' clip-path="url(#pb8437e1a0d)"'

SVG_HEADER = ('<?xml version="1.0" encoding="utf-8" standalone="no"?>\n'
 '<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"\n'
 '  "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">\n'
 '<svg xmlns:xlink="http://www.w3.org/1999/xlink" width="864pt" height="518.4pt" viewBox="0 0 864 518.4" '
 'xmlns="http://www.w3.org/2000/svg" version="1.1">\n'
 ' <metadata>\n'
 '  <rdf:RDF xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:cc="http://creativecommons.org/ns#" '
 'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">\n'
 '   <cc:Work>\n'
 '    <dc:type rdf:resource="http://purl.org/dc/dcmitype/StillImage"/>\n'
 '    <dc:date>2026-12-01T08:19:24.544792</dc:date>\n'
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
 ' </defs>\n'
 ' <g id="figure_1">\n'
 '  <g id="patch_1">\n'
 '   <path d="M 0 518.4 \n'
 'L 864 518.4 \n'
 'L 864 0 \n'
 'L 0 0 \n'
 'z\n'
 '" style="fill: #ffffff"/>\n'
 '  </g>\n'
 '  <g id="axes_1">\n')

SVG_FOOTER = ('  </g>\n'
 ' </g>\n'
 ' <defs>\n'
 '  <clipPath id="pb8437e1a0d">\n'
 '   <rect x="0" y="0" width="864" height="518.4"/>\n'
 '  </clipPath>\n'
 ' </defs>\n'
 '</svg>\n')

# Flowchart geometry in the original drawing order, in SVG points.
FLOW_PATHS = {'patch_2': ((('M 38.88 100.08',
               'L 825.12 100.08',
               'Q 831.6 100.08 831.6 93.6',
               'L 831.6 72',
               'Q 831.6 65.52 825.12 65.52',
               'L 38.88 65.52',
               'Q 32.4 65.52 32.4 72',
               'L 32.4 93.6',
               'Q 32.4 100.08 38.88 100.08',
               'z'),
              'fill: #f4f6f8; stroke: #d6e1eb; stroke-width: 1.35; stroke-linejoin: miter'),),
 'patch_3': ((('M 432 100.08', 'Q 432 108.36 432 115.074752'),
              'fill: none; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round'),
             (('M 434.4 110.274752', 'L 432 115.074752', 'L 429.6 110.274752', 'z'),
              'fill: #64748b; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round')),
 'patch_4': ((('M 82.08 156.96',
               'L 781.92 156.96',
               'Q 788.4 156.96 788.4 150.48',
               'L 788.4 123.12',
               'Q 788.4 116.64 781.92 116.64',
               'L 82.08 116.64',
               'Q 75.6 116.64 75.6 123.12',
               'L 75.6 150.48',
               'Q 75.6 156.96 82.08 156.96',
               'z'),
              'fill: #eaf2fa; stroke: #397ab5; stroke-width: 1.35; stroke-linejoin: miter'),),
 'patch_5': ((('M 432 156.96', 'Q 432 167.4 432 176.274752'),
              'fill: none; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round'),
             (('M 434.4 171.474752', 'L 432 176.274752', 'L 429.6 171.474752', 'z'),
              'fill: #64748b; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round')),
 'patch_6': ((('M 40.32 458.64',
               'L 823.68 458.64',
               'Q 830.16 458.64 830.16 452.16',
               'L 830.16 184.32',
               'Q 830.16 177.84 823.68 177.84',
               'L 40.32 177.84',
               'Q 33.84 177.84 33.84 184.32',
               'L 33.84 452.16',
               'Q 33.84 458.64 40.32 458.64',
               'z'),
              'fill: #ffffff; stroke: #d6e1eb; stroke-width: 1.35; stroke-linejoin: miter'),),
 'patch_7': ((('M 65.52 261.36',
               'L 275.76 261.36',
               'Q 282.24 261.36 282.24 254.88',
               'L 282.24 218.16',
               'Q 282.24 211.68 275.76 211.68',
               'L 65.52 211.68',
               'Q 59.04 211.68 59.04 218.16',
               'L 59.04 254.88',
               'Q 59.04 261.36 65.52 261.36',
               'z'),
              'fill: #e5f3eb; stroke: #237c58; stroke-width: 1.35; stroke-linejoin: miter'),),
 'patch_8': ((('M 326.88 261.36',
               'L 537.12 261.36',
               'Q 543.6 261.36 543.6 254.88',
               'L 543.6 218.16',
               'Q 543.6 211.68 537.12 211.68',
               'L 326.88 211.68',
               'Q 320.4 211.68 320.4 218.16',
               'L 320.4 254.88',
               'Q 320.4 261.36 326.88 261.36',
               'z'),
              'fill: #e5f3eb; stroke: #237c58; stroke-width: 1.35; stroke-linejoin: miter'),),
 'patch_9': ((('M 588.24 261.36',
               'L 798.48 261.36',
               'Q 804.96 261.36 804.96 254.88',
               'L 804.96 218.16',
               'Q 804.96 211.68 798.48 211.68',
               'L 588.24 211.68',
               'Q 581.76 211.68 581.76 218.16',
               'L 581.76 254.88',
               'Q 581.76 261.36 588.24 261.36',
               'z'),
              'fill: #e5f3eb; stroke: #237c58; stroke-width: 1.35; stroke-linejoin: miter'),),
 'patch_10': ((('M 282.24 236.52', 'Q 301.32 236.52 318.834752 236.52'),
               'fill: none; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round'),
              (('M 314.034752 234.12', 'L 318.834752 236.52', 'L 314.034752 238.92', 'z'),
               'fill: #64748b; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round')),
 'patch_11': ((('M 543.6 236.52', 'Q 562.68 236.52 580.194752 236.52'),
               'fill: none; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round'),
              (('M 575.394752 234.12', 'L 580.194752 236.52', 'L 575.394752 238.92', 'z'),
               'fill: #64748b; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round')),
 'patch_12': ((('M 170.64 205.92', 'Q 170.64 208.8 170.64 210.114752'),
               'fill: none; stroke: #237c58; stroke-width: 1.4; stroke-linecap: round'),
              (('M 173.04 205.314752', 'L 170.64 210.114752', 'L 168.24 205.314752', 'z'),
               'fill: #237c58; stroke: #237c58; stroke-width: 1.4; stroke-linecap: round')),
 'patch_13': ((('M 693.36 277.2', 'L 788.4 313.2', 'L 693.36 349.2', 'L 598.32 313.2', 'z'),
               'fill: #fff4e6; stroke: #b86c22; stroke-width: 1.4; stroke-linejoin: miter'),),
 'patch_14': ((('M 693.36 261.36', 'Q 693.36 269.28 693.36 275.634752'),
               'fill: none; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round'),
              (('M 695.76 270.834752', 'L 693.36 275.634752', 'L 690.96 270.834752', 'z'),
               'fill: #64748b; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round')),
 'patch_15': ((('M 326.88 339.84',
                'L 537.12 339.84',
                'Q 543.6 339.84 543.6 333.36',
                'L 543.6 293.04',
                'Q 543.6 286.56 537.12 286.56',
                'L 326.88 286.56',
                'Q 320.4 286.56 320.4 293.04',
                'L 320.4 333.36',
                'Q 320.4 339.84 326.88 339.84',
                'z'),
               'fill: #e5f3eb; stroke: #237c58; stroke-width: 1.35; stroke-linejoin: miter'),),
 'patch_16': ((('M 598.32 313.2', 'Q 570.96 313.2 545.165248 313.2'),
               'fill: none; stroke: #237c58; stroke-width: 1.4; stroke-linecap: round'),
              (('M 549.965248 315.6', 'L 545.165248 313.2', 'L 549.965248 310.8', 'z'),
               'fill: #237c58; stroke: #237c58; stroke-width: 1.4; stroke-linecap: round')),
 'patch_17': ((('M 65.52 339.84',
                'L 275.76 339.84',
                'Q 282.24 339.84 282.24 333.36',
                'L 282.24 293.04',
                'Q 282.24 286.56 275.76 286.56',
                'L 65.52 286.56',
                'Q 59.04 286.56 59.04 293.04',
                'L 59.04 333.36',
                'Q 59.04 339.84 65.52 339.84',
                'z'),
               'fill: #e5f3eb; stroke: #237c58; stroke-width: 1.35; stroke-linejoin: miter'),),
 'patch_18': ((('M 320.4 313.2', 'Q 301.32 313.2 283.805248 313.2'),
               'fill: none; stroke: #237c58; stroke-width: 1.4; stroke-linecap: round'),
              (('M 288.605248 315.6', 'L 283.805248 313.2', 'L 288.605248 310.8', 'z'),
               'fill: #237c58; stroke: #237c58; stroke-width: 1.4; stroke-linecap: round')),
 'patch_19': ((('M 65.52 412.56',
                'L 275.76 412.56',
                'Q 282.24 412.56 282.24 406.08',
                'L 282.24 381.6',
                'Q 282.24 375.12 275.76 375.12',
                'L 65.52 375.12',
                'Q 59.04 375.12 59.04 381.6',
                'L 59.04 406.08',
                'Q 59.04 412.56 65.52 412.56',
                'z'),
               'fill: #e5f3eb; stroke: #237c58; stroke-width: 1.35; stroke-linejoin: miter'),),
 'patch_20': ((('M 170.64 339.84', 'Q 170.64 357.48 170.64 373.554752'),
               'fill: none; stroke: #237c58; stroke-width: 1.4; stroke-linecap: round'),
              (('M 173.04 368.754752', 'L 170.64 373.554752', 'L 168.24 368.754752', 'z'),
               'fill: #237c58; stroke: #237c58; stroke-width: 1.4; stroke-linecap: round')),
 'patch_21': ((('M 326.88 412.56',
                'L 798.48 412.56',
                'Q 804.96 412.56 804.96 406.08',
                'L 804.96 381.6',
                'Q 804.96 375.12 798.48 375.12',
                'L 326.88 375.12',
                'Q 320.4 375.12 320.4 381.6',
                'L 320.4 406.08',
                'Q 320.4 412.56 326.88 412.56',
                'z'),
               'fill: #f4f6f8; stroke: #d6e1eb; stroke-width: 1.35; stroke-linejoin: miter'),),
 'patch_22': ((('M 282.24 393.84', 'Q 301.32 393.84 318.834752 393.84'),
               'fill: none; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round'),
              (('M 314.034752 391.44', 'L 318.834752 393.84', 'L 314.034752 396.24', 'z'),
               'fill: #64748b; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round')),
 'patch_23': ((('M 693.36 349.2', 'Q 693.36 362.16 693.36 373.554752'),
               'fill: none; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round'),
              (('M 695.76 368.754752', 'L 693.36 373.554752', 'L 690.96 368.754752', 'z'),
               'fill: #64748b; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round')),
 'patch_24': ((('M 432 458.64', 'Q 432 465.12 432 470.034752'),
               'fill: none; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round'),
              (('M 434.4 465.234752', 'L 432 470.034752', 'L 429.6 465.234752', 'z'),
               'fill: #64748b; stroke: #64748b; stroke-width: 1.4; stroke-linecap: round')),
 'patch_25': ((('M 82.08 501.84',
                'L 781.92 501.84',
                'Q 788.4 501.84 788.4 495.36',
                'L 788.4 478.08',
                'Q 788.4 471.6 781.92 471.6',
                'L 82.08 471.6',
                'Q 75.6 471.6 75.6 478.08',
                'L 75.6 495.36',
                'Q 75.6 501.84 82.08 501.84',
                'z'),
               'fill: #eaf2fa; stroke: #397ab5; stroke-width: 1.35; stroke-linejoin: miter'),),
 'patch_26': ((('M 12.96 136.8', 'Q 44.28 136.8 74.034752 136.8'),
               'fill: none; stroke: #397ab5; stroke-width: 1.4; stroke-linecap: round'),
              (('M 69.234752 134.4', 'L 74.034752 136.8', 'L 69.234752 139.2', 'z'),
               'fill: #397ab5; stroke: #397ab5; stroke-width: 1.4; stroke-linecap: round')),
 'line2d_1': ((('M 432 204.48', 'L 432 205.92'),
               'fill: none; stroke: #237c58; stroke-width: 1.4; stroke-linecap: square'),),
 'line2d_2': ((('M 432 205.92', 'L 170.64 205.92'),
               'fill: none; stroke: #237c58; stroke-width: 1.4; stroke-linecap: square'),),
 'line2d_3': ((('M 75.6 486.72', 'L 12.96 486.72'),
               'fill: none; stroke: #397ab5; stroke-width: 1.4; stroke-linecap: square'),),
 'line2d_4': ((('M 12.96 486.72', 'L 12.96 136.8'),
               'fill: none; stroke: #397ab5; stroke-width: 1.4; stroke-linecap: square'),)}

# Caption, colour, placement, definitions, and glyph positions for each label.
LABELS = {'text_1': (('Continual Backpropagation: algorithm overview',
             'fill: #173a63',
             'translate(175.249141 26.048594) scale(0.19 -0.19)',
             ('DejaVuSans-Bold-43',
              'DejaVuSans-Bold-6f',
              'DejaVuSans-Bold-6e',
              'DejaVuSans-Bold-74',
              'DejaVuSans-Bold-69',
              'DejaVuSans-Bold-75',
              'DejaVuSans-Bold-61',
              'DejaVuSans-Bold-6c',
              'DejaVuSans-Bold-20',
              'DejaVuSans-Bold-42',
              'DejaVuSans-Bold-63',
              'DejaVuSans-Bold-6b',
              'DejaVuSans-Bold-70',
              'DejaVuSans-Bold-72',
              'DejaVuSans-Bold-67',
              'DejaVuSans-Bold-3a',
              'DejaVuSans-Bold-68',
              'DejaVuSans-Bold-6d',
              'DejaVuSans-Bold-76',
              'DejaVuSans-Bold-65',
              'DejaVuSans-Bold-77'),
             ('DejaVuSans-Bold',
              '73.388672 142.089844 213.28125 261.083984 295.361328 366.552734 437.744141 505.224609 '
              '539.501953 574.316406 650.537109 718.017578 777.294922 843.798828 915.380859 964.697266 '
              '1033.398438 1104.980469 1172.460938 1244.042969 1311.523438 1359.326172 1393.603516 1462.304688 '
              '1533.496094 1573.486328 1608.300781 1675.78125 1710.058594 1781.640625 1850.341797 1899.658203 '
              '1933.935547 1981.738281 2052.929688 2157.128906 2191.943359 2260.644531 2325.830078 2393.652344 '
              '2442.96875 2508.154297 2542.431641 2610.253906')),),
 'text_2': (('One online example at a time; feature renewal is evaluated separately in every hidden layer',
             'fill: #64748b',
             'translate(188.547656 46.097344) scale(0.105 -0.105)',
             ('DejaVuSans-4f',
              'DejaVuSans-6e',
              'DejaVuSans-65',
              'DejaVuSans-20',
              'DejaVuSans-6f',
              'DejaVuSans-6c',
              'DejaVuSans-69',
              'DejaVuSans-78',
              'DejaVuSans-61',
              'DejaVuSans-6d',
              'DejaVuSans-70',
              'DejaVuSans-74',
              'DejaVuSans-3b',
              'DejaVuSans-66',
              'DejaVuSans-75',
              'DejaVuSans-72',
              'DejaVuSans-77',
              'DejaVuSans-73',
              'DejaVuSans-76',
              'DejaVuSans-64',
              'DejaVuSans-79',
              'DejaVuSans-68'),
             ('DejaVuSans',
              '78.710938 142.089844 203.613281 235.400391 296.582031 359.960938 387.744141 415.527344 '
              '478.90625 540.429688 572.216797 631.990234 691.169922 752.449219 849.861328 913.337891 '
              '941.121094 1002.644531 1034.431641 1095.710938 1134.919922 1166.707031 1227.986328 1259.773438 '
              '1298.982422 1326.765625 1424.177734 1485.701172 1519.392578 1551.179688 1586.384766 1647.908203 '
              '1709.1875 1748.396484 1811.775391 1850.638672 1912.162109 1943.949219 1982.8125 2044.335938 '
              '2107.714844 2169.238281 2251.025391 2312.304688 2340.087891 2371.875 2399.658203 2451.757812 '
              '2483.544922 2545.068359 2604.248047 2665.527344 2693.310547 2756.689453 2817.96875 2857.177734 '
              '2918.701172 2982.177734 3013.964844 3066.064453 3127.587891 3191.064453 3252.34375 3293.457031 '
              '3354.736328 3393.945312 3455.46875 3483.251953 3542.431641 3574.21875 3602.001953 3665.380859 '
              '3697.167969 3758.691406 3817.871094 3879.394531 3920.507812 3979.6875 4011.474609 4074.853516 '
              '4102.636719 4166.113281 4229.589844 4291.113281 4354.492188 4386.279297 4414.0625 4475.341797 '
              '4534.521484 4596.044922')),),
 'text_3': (('Initialize weights once  •  Utility = 0  •  Age = 0  •  Layer credit = 0',
             'fill: #243447',
             'translate(223.909219 85.792344) scale(0.11 -0.11)',
             ('DejaVuSans-Bold-49',
              'DejaVuSans-Bold-7a',
              'DejaVuSans-Bold-73',
              'DejaVuSans-Bold-2022',
              'DejaVuSans-Bold-55',
              'DejaVuSans-Bold-79',
              'DejaVuSans-Bold-3d',
              'DejaVuSans-Bold-30',
              'DejaVuSans-Bold-41',
              'DejaVuSans-Bold-4c',
              'DejaVuSans-Bold-64'),
             ('DejaVuSans-Bold',
              '37.207031 108.398438 142.675781 190.478516 224.755859 292.236328 326.513672 360.791016 '
              '418.994141 486.816406 521.630859 614.013672 681.835938 716.113281 787.695312 858.886719 '
              '906.689453 966.210938 1001.025391 1069.726562 1140.917969 1200.195312 1268.017578 1302.832031 '
              '1337.646484 1401.5625 1436.376953 1471.191406 1552.392578 1600.195312 1634.472656 1668.75 '
              '1703.027344 1750.830078 1816.015625 1850.830078 1934.619141 1969.433594 2039.013672 2073.828125 '
              '2108.642578 2172.558594 2207.373047 2242.1875 2319.580078 2391.162109 2458.984375 2493.798828 '
              '2577.587891 2612.402344 2681.982422 2716.796875 2751.611328 2815.527344 2850.341797 2885.15625 '
              '2948.876953 3013.232422 3078.417969 3146.240234 3195.556641 3230.371094 3289.648438 3338.964844 '
              '3406.787109 3478.369141 3512.646484 3560.449219 3595.263672 3679.052734 3713.867188')),),
 'text_4': (('1   Ordinary BP: forward pass  →  cross-entropy  →  gradients  →  SGD update',
             'fill: #243447',
             'translate(172.78875 140.064375) scale(0.12 -0.12)',
             ('DejaVuSans-Bold-31',
              'DejaVuSans-Bold-4f',
              'DejaVuSans-Bold-50',
              'DejaVuSans-Bold-66',
              'DejaVuSans-Bold-2192',
              'DejaVuSans-Bold-2d',
              'DejaVuSans-Bold-53',
              'DejaVuSans-Bold-47',
              'DejaVuSans-Bold-44'),
             ('DejaVuSans-Bold',
              '69.580078 104.394531 139.208984 174.023438 259.033203 308.349609 379.931641 414.208984 '
              '485.400391 552.880859 602.197266 667.382812 702.197266 778.417969 851.708984 891.699219 '
              '926.513672 970.019531 1038.720703 1088.037109 1180.419922 1247.900391 1297.216797 1368.798828 '
              '1403.613281 1475.195312 1542.675781 1602.197266 1661.71875 1696.533203 1731.347656 1815.136719 '
              '1849.951172 1884.765625 1944.042969 1993.359375 2062.060547 2121.582031 2181.103516 2222.607422 '
              '2290.429688 2361.621094 2409.423828 2458.740234 2527.441406 2599.023438 2664.208984 2699.023438 '
              '2733.837891 2817.626953 2852.441406 2887.255859 2958.837891 3008.154297 3075.634766 3147.216797 '
              '3181.494141 3249.316406 3320.507812 3368.310547 3427.832031 3462.646484 3497.460938 3581.25 '
              '3616.064453 3650.878906 3722.900391 3804.980469 3887.988281 3922.802734 3993.994141 4065.576172 '
              '4137.158203 4204.638672 4252.441406')),),
 'text_5': (('For each hidden layer',
             'fill: #173a63',
             'translate(358.730625 196.224375) scale(0.12 -0.12)',
             ('DejaVuSans-Bold-46',),
             ('DejaVuSans-Bold',
              '64.310547 133.011719 182.328125 217.142578 284.964844 352.445312 411.722656 482.914062 '
              '517.728516 588.919922 623.197266 694.779297 766.361328 834.183594 905.375 940.189453 974.466797 '
              '1038.822266 1104.007812 1171.830078')),),
 'text_6': (('2–3   Contribution and utility',
             'fill: #243447',
             'translate(103.4535 223.387612) scale(0.094 -0.094)',
             ('DejaVuSans-32', 'DejaVuSans-2013', 'DejaVuSans-33', 'DejaVuSans-43', 'DejaVuSans-62'),
             ('DejaVuSans',
              '63.623047 113.623047 177.246094 209.033203 240.820312 272.607422 342.431641 403.613281 '
              '466.992188 506.201172 547.314453 575.097656 638.574219 701.953125 741.162109 768.945312 '
              '830.126953 893.505859 925.292969 986.572266 1049.951172 1113.427734 1145.214844 1208.59375 '
              '1247.802734 1275.585938 1303.369141 1331.152344 1370.361328')),
            ('$q_i=|h_i|\\sum_k|w_{ik}|$',
             'fill: #243447',
             'translate(139.385 236.848119) scale(0.094 -0.094)',
             ('DejaVuSans-Oblique-71',
              'DejaVuSans-Oblique-69',
              'DejaVuSans-3d',
              'DejaVuSans-7c',
              'DejaVuSans-Oblique-68',
              'DejaVuSansDisplay-2211',
              'DejaVuSans-Oblique-6b',
              'DejaVuSans-Oblique-77'),
             (('DejaVuSans-Oblique-71', 'translate(0 0.296875)'),
              ('DejaVuSans-Oblique-69', 'translate(63.476562 -16.109375) scale(0.7)'),
              ('DejaVuSans-3d', 'translate(105.141602 0.296875)'),
              ('DejaVuSans-7c', 'translate(208.413086 0.296875)'),
              ('DejaVuSans-Oblique-68', 'translate(242.104492 0.296875)'),
              ('DejaVuSans-Oblique-69', 'translate(305.483398 -16.109375) scale(0.7)'),
              ('DejaVuSans-7c', 'translate(327.666016 0.296875)'),
              ('DejaVuSansDisplay-2211', 'translate(361.357422 0.296875)'),
              ('DejaVuSans-Oblique-6b', 'translate(386.357422 -98.798438) scale(0.7)'),
              ('DejaVuSans-7c', 'translate(452.123047 0.296875)'),
              ('DejaVuSans-Oblique-77', 'translate(485.814453 0.296875)'),
              ('DejaVuSans-Oblique-69', 'translate(567.601562 -16.109375) scale(0.7)'),
              ('DejaVuSans-Oblique-6b', 'translate(587.049805 -16.109375) scale(0.7)'),
              ('DejaVuSans-7c', 'translate(630.321289 0.296875)'))),
            ('$u_i\\leftarrow\\eta u_i+(1-\\eta)q_i$',
             'fill: #243447',
             'translate(128.622 254.820919) scale(0.094 -0.094)',
             ('DejaVuSans-Oblique-75',
              'DejaVuSans-2190',
              'DejaVuSans-Oblique-3b7',
              'DejaVuSans-2b',
              'DejaVuSans-28',
              'DejaVuSans-31',
              'DejaVuSans-2212',
              'DejaVuSans-29'),
             (('DejaVuSans-Oblique-75', 'translate(0 0.125)'),
              ('DejaVuSans-Oblique-69', 'translate(63.378906 -16.28125) scale(0.7)'),
              ('DejaVuSans-2190', 'translate(105.043945 0.125)'),
              ('DejaVuSans-Oblique-3b7', 'translate(208.31543 0.125)'),
              ('DejaVuSans-Oblique-75', 'translate(271.694336 0.125)'),
              ('DejaVuSans-Oblique-69', 'translate(335.073242 -16.28125) scale(0.7)'),
              ('DejaVuSans-2b', 'translate(376.738281 0.125)'),
              ('DejaVuSans-28', 'translate(480.009766 0.125)'),
              ('DejaVuSans-31', 'translate(519.023438 0.125)'),
              ('DejaVuSans-2212', 'translate(602.128906 0.125)'),
              ('DejaVuSans-Oblique-3b7', 'translate(705.400391 0.125)'),
              ('DejaVuSans-29', 'translate(768.779297 0.125)'),
              ('DejaVuSans-Oblique-71', 'translate(807.792969 0.125)'),
              ('DejaVuSans-Oblique-69', 'translate(871.269531 -16.28125) scale(0.7)')))),
 'text_7': (('4   Age and maturity',
             'fill: #243447',
             'translate(377.786367 227.659641) scale(0.105 -0.105)',
             ('DejaVuSans-34', 'DejaVuSans-41', 'DejaVuSans-67'),
             ('DejaVuSans',
              '63.623047 95.410156 127.197266 158.984375 227.392578 290.869141 352.392578 384.179688 '
              '445.458984 508.837891 572.314453 604.101562 701.513672 762.792969 802.001953 865.380859 '
              '906.494141 934.277344 973.486328')),
            ('$a_i\\leftarrow a_i+1$',
             'fill: #243447',
             'translate(406.9575 239.417344) scale(0.105 -0.105)',
             ('DejaVuSans-Oblique-61',),
             (('DejaVuSans-Oblique-61', 'translate(0 0.09375)'),
              ('DejaVuSans-Oblique-69', 'translate(61.279297 -16.3125) scale(0.7)'),
              ('DejaVuSans-2190', 'translate(102.944336 0.09375)'),
              ('DejaVuSans-Oblique-61', 'translate(206.21582 0.09375)'),
              ('DejaVuSans-Oblique-69', 'translate(267.495117 -16.3125) scale(0.7)'),
              ('DejaVuSans-2b', 'translate(309.160156 0.09375)'),
              ('DejaVuSans-31', 'translate(412.431641 0.09375)'))),
            ('$E=\\{i:a_i&gt;m\\}$',
             'fill: #243447',
             'translate(394.305 251.175047) scale(0.105 -0.105)',
             ('DejaVuSans-Oblique-45',
              'DejaVuSans-7b',
              'DejaVuSans-3a',
              'DejaVuSans-3e',
              'DejaVuSans-Oblique-6d',
              'DejaVuSans-7d'),
             (('DejaVuSans-Oblique-45', 'translate(0 0.015625)'),
              ('DejaVuSans-3d', 'translate(82.666016 0.015625)'),
              ('DejaVuSans-7b', 'translate(185.9375 0.015625)'),
              ('DejaVuSans-Oblique-69', 'translate(249.560547 0.015625)'),
              ('DejaVuSans-3a', 'translate(296.826172 0.015625)'),
              ('DejaVuSans-Oblique-61', 'translate(350 0.015625)'),
              ('DejaVuSans-Oblique-69', 'translate(411.279297 -16.390625) scale(0.7)'),
              ('DejaVuSans-3e', 'translate(452.944336 0.015625)'),
              ('DejaVuSans-Oblique-6d', 'translate(556.21582 0.015625)'),
              ('DejaVuSans-7d', 'translate(653.62793 0.015625)')))),
 'text_8': (('5   Accumulate credit',
             'fill: #243447',
             'translate(634.665547 233.153312) scale(0.11 -0.11)',
             ('DejaVuSans-35', 'DejaVuSans-63'),
             ('DejaVuSans',
              '63.623047 95.410156 127.197266 158.984375 225.642578 280.623047 335.603516 398.982422 '
              '496.394531 559.773438 587.556641 648.835938 688.044922 749.568359 781.355469 836.335938 '
              '875.199219 936.722656 1000.199219 1027.982422')),
            ('$c\\leftarrow c+\\rho|E|$',
             'fill: #243447',
             'translate(663.11 245.604969) scale(0.11 -0.11)',
             ('DejaVuSans-Oblique-63', 'DejaVuSans-Oblique-3c1'),
             (('DejaVuSans-Oblique-63', 'translate(0 0.578125)'),
              ('DejaVuSans-2190', 'translate(74.462891 0.578125)'),
              ('DejaVuSans-Oblique-63', 'translate(177.734375 0.578125)'),
              ('DejaVuSans-2b', 'translate(252.197266 0.578125)'),
              ('DejaVuSans-Oblique-3c1', 'translate(355.46875 0.578125)'),
              ('DejaVuSans-7c', 'translate(418.945312 0.578125)'),
              ('DejaVuSans-Oblique-45', 'translate(452.636719 0.578125)'),
              ('DejaVuSans-7c', 'translate(515.820312 0.578125)')))),
 'text_9': (('$c&gt;1$ and $E\\neq\\varnothing$?',
             'fill: #243447',
             'translate(646.445 316.235312) scale(0.11 -0.11)',
             ('DejaVuSans-2260', 'DejaVuSans-2205', 'DejaVuSans-Bold-3f'),
             (('DejaVuSans-Oblique-63', 'translate(0 0.015625)'),
              ('DejaVuSans-3e', 'translate(74.462891 0.015625)'),
              ('DejaVuSans-31', 'translate(177.734375 0.015625)'),
              ('DejaVuSans-Bold-20', 'translate(241.357422 0.015625)'),
              ('DejaVuSans-Bold-61', 'translate(276.171875 0.015625)'),
              ('DejaVuSans-Bold-6e', 'translate(343.652344 0.015625)'),
              ('DejaVuSans-Bold-64', 'translate(414.84375 0.015625)'),
              ('DejaVuSans-Bold-20', 'translate(486.425781 0.015625)'),
              ('DejaVuSans-Oblique-45', 'translate(521.240234 0.015625)'),
              ('DejaVuSans-2260', 'translate(603.90625 0.015625)'),
              ('DejaVuSans-2205', 'translate(707.177734 0.015625)'),
              ('DejaVuSans-Bold-3f', 'translate(794.287109 0.015625)'))),),
 'text_10': (('6   Select mature unit',
              'fill: #243447',
              'translate(372.245937 310.064312) scale(0.11 -0.11)',
              ('DejaVuSans-36', 'DejaVuSans-53'),
              ('DejaVuSans',
               '63.623047 95.410156 127.197266 158.984375 222.460938 283.984375 311.767578 373.291016 '
               '428.271484 467.480469 499.267578 596.679688 657.958984 697.167969 760.546875 799.410156 '
               '860.933594 892.720703 956.099609 1019.478516 1047.261719')),
             ('$r=\\mathrm{argmin}_{i\\in E}\\ u_i$',
              'fill: #243447',
              'translate(388.44 322.383969) scale(0.11 -0.11)',
              ('DejaVuSans-Oblique-72', 'DejaVuSans-2208'),
              (('DejaVuSans-Oblique-72', 'translate(0 0.015625)'),
               ('DejaVuSans-3d', 'translate(60.595703 0.015625)'),
               ('DejaVuSans-61', 'translate(163.867188 0.015625)'),
               ('DejaVuSans-72', 'translate(225.146484 0.015625)'),
               ('DejaVuSans-67', 'translate(266.259766 0.015625)'),
               ('DejaVuSans-6d', 'translate(329.736328 0.015625)'),
               ('DejaVuSans-69', 'translate(427.148438 0.015625)'),
               ('DejaVuSans-6e', 'translate(454.931641 0.015625)'),
               ('DejaVuSans-Oblique-69', 'translate(519.267578 -16.390625) scale(0.7)'),
               ('DejaVuSans-2208', 'translate(552.353516 -16.390625) scale(0.7)'),
               ('DejaVuSans-Oblique-45', 'translate(626.967773 -16.390625) scale(0.7)'),
               ('DejaVuSans-Oblique-75', 'translate(706.401042 0.015625)'),
               ('DejaVuSans-Oblique-69', 'translate(769.779949 -16.390625) scale(0.7)')))),
 'text_11': (('Yes',
              'fill: #237c58',
              'translate(561.661875 301.283437) scale(0.09 -0.09)',
              ('DejaVuSans-Bold-59',),
              ('DejaVuSans-Bold', '63.287109 131.109375')),),
 'text_12': (('7   Regenerate selected unit',
              'fill: #243447',
              'translate(96.196641 304.339641) scale(0.105 -0.105)',
              ('DejaVuSans-37', 'DejaVuSans-52'),
              ('DejaVuSans',
               '63.623047 95.410156 127.197266 158.984375 223.966797 285.490234 348.966797 410.490234 '
               '473.869141 535.392578 576.505859 637.785156 676.994141 738.517578 770.304688 822.404297 '
               '883.927734 911.710938 973.234375 1028.214844 1067.423828 1128.947266 1192.423828 1224.210938 '
               '1287.589844 1350.96875 1378.751953')),
             ('Resample in; zero out',
              'fill: #243447',
              'translate(113.514258 316.097344) scale(0.105 -0.105)',
              ('DejaVuSans-7a',),
              ('DejaVuSans',
               '64.982422 126.505859 178.605469 239.884766 337.296875 400.773438 428.556641 490.080078 '
               '521.867188 549.650391 613.029297 646.720703 678.507812 730.998047 792.521484 831.384766 '
               '892.566406 924.353516 985.535156 1048.914062')),
             ('Reset age and utility',
              'fill: #243447',
              'translate(116.384531 327.855047) scale(0.105 -0.105)',
              (),
              ('DejaVuSans',
               '64.982422 126.505859 178.605469 240.128906 279.337891 311.125 372.404297 435.880859 497.404297 '
               '529.191406 590.470703 653.849609 717.326172 749.113281 812.492188 851.701172 879.484375 '
               '907.267578 935.050781 974.259766'))),
 'text_13': (('Spend one credit: $c\\leftarrow c-1$',
              'fill: #243447',
              'translate(97.05 396.865) scale(0.11 -0.11)',
              (),
              (('DejaVuSans-53', 'translate(0 0.015625)'),
               ('DejaVuSans-70', 'translate(63.476562 0.015625)'),
               ('DejaVuSans-65', 'translate(126.953125 0.015625)'),
               ('DejaVuSans-6e', 'translate(188.476562 0.015625)'),
               ('DejaVuSans-64', 'translate(251.855469 0.015625)'),
               ('DejaVuSans-20', 'translate(315.332031 0.015625)'),
               ('DejaVuSans-6f', 'translate(347.119141 0.015625)'),
               ('DejaVuSans-6e', 'translate(408.300781 0.015625)'),
               ('DejaVuSans-65', 'translate(471.679688 0.015625)'),
               ('DejaVuSans-20', 'translate(533.203125 0.015625)'),
               ('DejaVuSans-63', 'translate(564.990234 0.015625)'),
               ('DejaVuSans-72', 'translate(619.970703 0.015625)'),
               ('DejaVuSans-65', 'translate(661.083984 0.015625)'),
               ('DejaVuSans-64', 'translate(722.607422 0.015625)'),
               ('DejaVuSans-69', 'translate(786.083984 0.015625)'),
               ('DejaVuSans-74', 'translate(813.867188 0.015625)'),
               ('DejaVuSans-3a', 'translate(853.076172 0.015625)'),
               ('DejaVuSans-20', 'translate(886.767578 0.015625)'),
               ('DejaVuSans-Oblique-63', 'translate(918.554688 0.015625)'),
               ('DejaVuSans-2190', 'translate(993.017578 0.015625)'),
               ('DejaVuSans-Oblique-63', 'translate(1096.289062 0.015625)'),
               ('DejaVuSans-2212', 'translate(1170.751953 0.015625)'),
               ('DejaVuSans-31', 'translate(1274.023438 0.015625)'))),),
 'text_14': (('Finish layer; carry remaining credit forward',
              'fill: #243447',
              'translate(426.936563 396.832344) scale(0.11 -0.11)',
              ('DejaVuSans-Bold-3b',),
              ('DejaVuSans-Bold',
               '68.310547 102.587891 173.779297 208.056641 267.578125 338.769531 373.583984 407.861328 '
               '472.216797 537.402344 605.224609 654.541016 694.53125 729.345703 788.623047 856.103516 '
               '905.419922 954.736328 1019.921875 1054.736328 1104.052734 1171.875 1276.074219 1343.554688 '
               '1377.832031 1449.023438 1483.300781 1554.492188 1626.074219 1660.888672 1720.166016 '
               '1769.482422 1837.304688 1908.886719 1943.164062 1990.966797 2025.78125 2069.287109 2137.988281 '
               '2187.304688 2279.6875 2347.167969 2396.484375')),),
 'text_15': (('No',
              'fill: #64748b',
              'translate(716.022422 362.483437) scale(0.09 -0.09)',
              ('DejaVuSans-Bold-4e',),
              ('DejaVuSans-Bold', '83.691406')),),
 'text_16': (('Repeat layer processing for every hidden layer',
              'fill: #64748b',
              'translate(314.678125 441.959375) scale(0.1 -0.1)',
              (),
              ('DejaVuSans',
               '64.982422 126.505859 189.982422 251.505859 312.785156 351.994141 383.78125 411.564453 '
               '472.84375 532.023438 593.546875 634.660156 666.447266 729.923828 768.787109 829.96875 '
               '884.949219 946.472656 998.572266 1050.671875 1078.455078 1141.833984 1205.310547 1237.097656 '
               '1272.302734 1333.484375 1374.597656 1406.384766 1467.908203 1527.087891 1588.611328 '
               '1629.724609 1688.904297 1720.691406 1784.070312 1811.853516 1875.330078 1938.806641 '
               '2000.330078 2063.708984 2095.496094 2123.279297 2184.558594 2243.738281 2305.261719')),),
 'text_17': (('8   Continue ordinary learning on the next incoming example',
              'fill: #243447',
              'translate(242.916875 489.712344) scale(0.11 -0.11)',
              ('DejaVuSans-Bold-38', 'DejaVuSans-Bold-78'),
              ('DejaVuSans-Bold',
               '69.580078 104.394531 139.208984 174.023438 247.412109 316.113281 387.304688 435.107422 '
               '469.384766 540.576172 611.767578 679.589844 714.404297 783.105469 832.421875 904.003906 '
               '938.28125 1009.472656 1076.953125 1126.269531 1191.455078 1226.269531 1260.546875 1328.369141 '
               '1395.849609 1445.166016 1516.357422 1550.634766 1621.826172 1693.408203 1728.222656 '
               '1796.923828 1868.115234 1902.929688 1950.732422 2021.923828 2089.746094 2124.560547 '
               '2195.751953 2263.574219 2328.076172 2375.878906 2410.693359 2444.970703 2516.162109 '
               '2575.439453 2644.140625 2748.339844 2782.617188 2853.808594 2925.390625 2960.205078 '
               '3028.027344 3092.529297 3160.009766 3264.208984 3335.791016 3370.068359')),),
 'text_18': (('Next example',
              'fill: #397ab5',
              'translate(10.403437 337.334766) rotate(-90) scale(0.09 -0.09)',
              (),
              ('DejaVuSans-Bold',
               '83.691406 151.513672 216.015625 263.818359 298.632812 366.455078 430.957031 498.4375 '
               '602.636719 674.21875 708.496094')),)}

# Retained vector geometry for the DejaVu glyphs visible in the diagram.
GLYPH_OUTLINES = {'DejaVuSans-Bold-43': 'M 4288 256 \n'
                       'Q 3956 84 3597 -3 \n'
                       'Q 3238 -91 2847 -91 \n'
                       'Q 1681 -91 1000 561 \n'
                       'Q 319 1213 319 2328 \n'
                       'Q 319 3447 1000 4098 \n'
                       'Q 1681 4750 2847 4750 \n'
                       'Q 3238 4750 3597 4662 \n'
                       'Q 3956 4575 4288 4403 \n'
                       'L 4288 3438 \n'
                       'Q 3953 3666 3628 3772 \n'
                       'Q 3303 3878 2944 3878 \n'
                       'Q 2300 3878 1931 3465 \n'
                       'Q 1563 3053 1563 2328 \n'
                       'Q 1563 1606 1931 1193 \n'
                       'Q 2300 781 2944 781 \n'
                       'Q 3303 781 3628 887 \n'
                       'Q 3953 994 4288 1222 \n'
                       'L 4288 256 \n'
                       'z\n',
 'DejaVuSans-Bold-6f': 'M 2203 2784 \n'
                       'Q 1831 2784 1636 2517 \n'
                       'Q 1441 2250 1441 1747 \n'
                       'Q 1441 1244 1636 976 \n'
                       'Q 1831 709 2203 709 \n'
                       'Q 2569 709 2762 976 \n'
                       'Q 2956 1244 2956 1747 \n'
                       'Q 2956 2250 2762 2517 \n'
                       'Q 2569 2784 2203 2784 \n'
                       'z\n'
                       'M 2203 3584 \n'
                       'Q 3106 3584 3614 3096 \n'
                       'Q 4122 2609 4122 1747 \n'
                       'Q 4122 884 3614 396 \n'
                       'Q 3106 -91 2203 -91 \n'
                       'Q 1297 -91 786 396 \n'
                       'Q 275 884 275 1747 \n'
                       'Q 275 2609 786 3096 \n'
                       'Q 1297 3584 2203 3584 \n'
                       'z\n',
 'DejaVuSans-Bold-6e': 'M 4056 2131 \n'
                       'L 4056 0 \n'
                       'L 2931 0 \n'
                       'L 2931 347 \n'
                       'L 2931 1631 \n'
                       'Q 2931 2084 2911 2256 \n'
                       'Q 2891 2428 2841 2509 \n'
                       'Q 2775 2619 2662 2680 \n'
                       'Q 2550 2741 2406 2741 \n'
                       'Q 2056 2741 1856 2470 \n'
                       'Q 1656 2200 1656 1722 \n'
                       'L 1656 0 \n'
                       'L 538 0 \n'
                       'L 538 3500 \n'
                       'L 1656 3500 \n'
                       'L 1656 2988 \n'
                       'Q 1909 3294 2193 3439 \n'
                       'Q 2478 3584 2822 3584 \n'
                       'Q 3428 3584 3742 3212 \n'
                       'Q 4056 2841 4056 2131 \n'
                       'z\n',
 'DejaVuSans-Bold-74': 'M 1759 4494 \n'
                       'L 1759 3500 \n'
                       'L 2913 3500 \n'
                       'L 2913 2700 \n'
                       'L 1759 2700 \n'
                       'L 1759 1216 \n'
                       'Q 1759 972 1856 886 \n'
                       'Q 1953 800 2241 800 \n'
                       'L 2816 800 \n'
                       'L 2816 0 \n'
                       'L 1856 0 \n'
                       'Q 1194 0 917 276 \n'
                       'Q 641 553 641 1216 \n'
                       'L 641 2700 \n'
                       'L 84 2700 \n'
                       'L 84 3500 \n'
                       'L 641 3500 \n'
                       'L 641 4494 \n'
                       'L 1759 4494 \n'
                       'z\n',
 'DejaVuSans-Bold-69': 'M 538 3500 \n'
                       'L 1656 3500 \n'
                       'L 1656 0 \n'
                       'L 538 0 \n'
                       'L 538 3500 \n'
                       'z\n'
                       'M 538 4863 \n'
                       'L 1656 4863 \n'
                       'L 1656 3950 \n'
                       'L 538 3950 \n'
                       'L 538 4863 \n'
                       'z\n',
 'DejaVuSans-Bold-75': 'M 500 1363 \n'
                       'L 500 3500 \n'
                       'L 1625 3500 \n'
                       'L 1625 3150 \n'
                       'Q 1625 2866 1622 2436 \n'
                       'Q 1619 2006 1619 1863 \n'
                       'Q 1619 1441 1641 1255 \n'
                       'Q 1663 1069 1716 984 \n'
                       'Q 1784 875 1895 815 \n'
                       'Q 2006 756 2150 756 \n'
                       'Q 2500 756 2700 1025 \n'
                       'Q 2900 1294 2900 1772 \n'
                       'L 2900 3500 \n'
                       'L 4019 3500 \n'
                       'L 4019 0 \n'
                       'L 2900 0 \n'
                       'L 2900 506 \n'
                       'Q 2647 200 2364 54 \n'
                       'Q 2081 -91 1741 -91 \n'
                       'Q 1134 -91 817 281 \n'
                       'Q 500 653 500 1363 \n'
                       'z\n',
 'DejaVuSans-Bold-61': 'M 2106 1575 \n'
                       'Q 1756 1575 1579 1456 \n'
                       'Q 1403 1338 1403 1106 \n'
                       'Q 1403 894 1545 773 \n'
                       'Q 1688 653 1941 653 \n'
                       'Q 2256 653 2472 879 \n'
                       'Q 2688 1106 2688 1447 \n'
                       'L 2688 1575 \n'
                       'L 2106 1575 \n'
                       'z\n'
                       'M 3816 1997 \n'
                       'L 3816 0 \n'
                       'L 2688 0 \n'
                       'L 2688 519 \n'
                       'Q 2463 200 2181 54 \n'
                       'Q 1900 -91 1497 -91 \n'
                       'Q 953 -91 614 226 \n'
                       'Q 275 544 275 1050 \n'
                       'Q 275 1666 698 1953 \n'
                       'Q 1122 2241 2028 2241 \n'
                       'L 2688 2241 \n'
                       'L 2688 2328 \n'
                       'Q 2688 2594 2478 2717 \n'
                       'Q 2269 2841 1825 2841 \n'
                       'Q 1466 2841 1156 2769 \n'
                       'Q 847 2697 581 2553 \n'
                       'L 581 3406 \n'
                       'Q 941 3494 1303 3539 \n'
                       'Q 1666 3584 2028 3584 \n'
                       'Q 2975 3584 3395 3211 \n'
                       'Q 3816 2838 3816 1997 \n'
                       'z\n',
 'DejaVuSans-Bold-6c': 'M 538 4863 \nL 1656 4863 \nL 1656 0 \nL 538 0 \nL 538 4863 \nz\n',
 'DejaVuSans-Bold-20': '',
 'DejaVuSans-Bold-42': 'M 2456 2859 \n'
                       'Q 2741 2859 2887 2984 \n'
                       'Q 3034 3109 3034 3353 \n'
                       'Q 3034 3594 2887 3720 \n'
                       'Q 2741 3847 2456 3847 \n'
                       'L 1791 3847 \n'
                       'L 1791 2859 \n'
                       'L 2456 2859 \n'
                       'z\n'
                       'M 2497 819 \n'
                       'Q 2859 819 3042 972 \n'
                       'Q 3225 1125 3225 1434 \n'
                       'Q 3225 1738 3044 1889 \n'
                       'Q 2863 2041 2497 2041 \n'
                       'L 1791 2041 \n'
                       'L 1791 819 \n'
                       'L 2497 819 \n'
                       'z\n'
                       'M 3616 2497 \n'
                       'Q 4003 2384 4215 2081 \n'
                       'Q 4428 1778 4428 1338 \n'
                       'Q 4428 663 3972 331 \n'
                       'Q 3516 0 2584 0 \n'
                       'L 588 0 \n'
                       'L 588 4666 \n'
                       'L 2394 4666 \n'
                       'Q 3366 4666 3802 4372 \n'
                       'Q 4238 4078 4238 3431 \n'
                       'Q 4238 3091 4078 2852 \n'
                       'Q 3919 2613 3616 2497 \n'
                       'z\n',
 'DejaVuSans-Bold-63': 'M 3366 3391 \n'
                       'L 3366 2478 \n'
                       'Q 3138 2634 2908 2709 \n'
                       'Q 2678 2784 2431 2784 \n'
                       'Q 1963 2784 1702 2511 \n'
                       'Q 1441 2238 1441 1747 \n'
                       'Q 1441 1256 1702 982 \n'
                       'Q 1963 709 2431 709 \n'
                       'Q 2694 709 2930 787 \n'
                       'Q 3166 866 3366 1019 \n'
                       'L 3366 103 \n'
                       'Q 3103 6 2833 -42 \n'
                       'Q 2563 -91 2291 -91 \n'
                       'Q 1344 -91 809 395 \n'
                       'Q 275 881 275 1747 \n'
                       'Q 275 2613 809 3098 \n'
                       'Q 1344 3584 2291 3584 \n'
                       'Q 2566 3584 2833 3536 \n'
                       'Q 3100 3488 3366 3391 \n'
                       'z\n',
 'DejaVuSans-Bold-6b': 'M 538 4863 \n'
                       'L 1656 4863 \n'
                       'L 1656 2216 \n'
                       'L 2944 3500 \n'
                       'L 4244 3500 \n'
                       'L 2534 1894 \n'
                       'L 4378 0 \n'
                       'L 3022 0 \n'
                       'L 1656 1459 \n'
                       'L 1656 0 \n'
                       'L 538 0 \n'
                       'L 538 4863 \n'
                       'z\n',
 'DejaVuSans-Bold-70': 'M 1656 506 \n'
                       'L 1656 -1331 \n'
                       'L 538 -1331 \n'
                       'L 538 3500 \n'
                       'L 1656 3500 \n'
                       'L 1656 2988 \n'
                       'Q 1888 3294 2169 3439 \n'
                       'Q 2450 3584 2816 3584 \n'
                       'Q 3463 3584 3878 3070 \n'
                       'Q 4294 2556 4294 1747 \n'
                       'Q 4294 938 3878 423 \n'
                       'Q 3463 -91 2816 -91 \n'
                       'Q 2450 -91 2169 54 \n'
                       'Q 1888 200 1656 506 \n'
                       'z\n'
                       'M 2400 2772 \n'
                       'Q 2041 2772 1848 2508 \n'
                       'Q 1656 2244 1656 1747 \n'
                       'Q 1656 1250 1848 986 \n'
                       'Q 2041 722 2400 722 \n'
                       'Q 2759 722 2948 984 \n'
                       'Q 3138 1247 3138 1747 \n'
                       'Q 3138 2247 2948 2509 \n'
                       'Q 2759 2772 2400 2772 \n'
                       'z\n',
 'DejaVuSans-Bold-72': 'M 3138 2547 \n'
                       'Q 2991 2616 2845 2648 \n'
                       'Q 2700 2681 2553 2681 \n'
                       'Q 2122 2681 1889 2404 \n'
                       'Q 1656 2128 1656 1613 \n'
                       'L 1656 0 \n'
                       'L 538 0 \n'
                       'L 538 3500 \n'
                       'L 1656 3500 \n'
                       'L 1656 2925 \n'
                       'Q 1872 3269 2151 3426 \n'
                       'Q 2431 3584 2822 3584 \n'
                       'Q 2878 3584 2943 3579 \n'
                       'Q 3009 3575 3134 3559 \n'
                       'L 3138 2547 \n'
                       'z\n',
 'DejaVuSans-Bold-67': 'M 2919 594 \n'
                       'Q 2688 288 2409 144 \n'
                       'Q 2131 0 1766 0 \n'
                       'Q 1125 0 706 504 \n'
                       'Q 288 1009 288 1791 \n'
                       'Q 288 2575 706 3076 \n'
                       'Q 1125 3578 1766 3578 \n'
                       'Q 2131 3578 2409 3434 \n'
                       'Q 2688 3291 2919 2981 \n'
                       'L 2919 3500 \n'
                       'L 4044 3500 \n'
                       'L 4044 353 \n'
                       'Q 4044 -491 3511 -936 \n'
                       'Q 2978 -1381 1966 -1381 \n'
                       'Q 1638 -1381 1331 -1331 \n'
                       'Q 1025 -1281 716 -1178 \n'
                       'L 716 -306 \n'
                       'Q 1009 -475 1290 -558 \n'
                       'Q 1572 -641 1856 -641 \n'
                       'Q 2406 -641 2662 -400 \n'
                       'Q 2919 -159 2919 353 \n'
                       'L 2919 594 \n'
                       'z\n'
                       'M 2181 2772 \n'
                       'Q 1834 2772 1640 2515 \n'
                       'Q 1447 2259 1447 1791 \n'
                       'Q 1447 1309 1634 1061 \n'
                       'Q 1822 813 2181 813 \n'
                       'Q 2531 813 2725 1069 \n'
                       'Q 2919 1325 2919 1791 \n'
                       'Q 2919 2259 2725 2515 \n'
                       'Q 2531 2772 2181 2772 \n'
                       'z\n',
 'DejaVuSans-Bold-3a': 'M 716 3500 \n'
                       'L 1844 3500 \n'
                       'L 1844 2291 \n'
                       'L 716 2291 \n'
                       'L 716 3500 \n'
                       'z\n'
                       'M 716 1209 \n'
                       'L 1844 1209 \n'
                       'L 1844 0 \n'
                       'L 716 0 \n'
                       'L 716 1209 \n'
                       'z\n',
 'DejaVuSans-Bold-68': 'M 4056 2131 \n'
                       'L 4056 0 \n'
                       'L 2931 0 \n'
                       'L 2931 347 \n'
                       'L 2931 1625 \n'
                       'Q 2931 2084 2911 2256 \n'
                       'Q 2891 2428 2841 2509 \n'
                       'Q 2775 2619 2662 2680 \n'
                       'Q 2550 2741 2406 2741 \n'
                       'Q 2056 2741 1856 2470 \n'
                       'Q 1656 2200 1656 1722 \n'
                       'L 1656 0 \n'
                       'L 538 0 \n'
                       'L 538 4863 \n'
                       'L 1656 4863 \n'
                       'L 1656 2988 \n'
                       'Q 1909 3294 2193 3439 \n'
                       'Q 2478 3584 2822 3584 \n'
                       'Q 3428 3584 3742 3212 \n'
                       'Q 4056 2841 4056 2131 \n'
                       'z\n',
 'DejaVuSans-Bold-6d': 'M 3781 2919 \n'
                       'Q 3994 3244 4286 3414 \n'
                       'Q 4578 3584 4928 3584 \n'
                       'Q 5531 3584 5847 3212 \n'
                       'Q 6163 2841 6163 2131 \n'
                       'L 6163 0 \n'
                       'L 5038 0 \n'
                       'L 5038 1825 \n'
                       'Q 5041 1866 5042 1909 \n'
                       'Q 5044 1953 5044 2034 \n'
                       'Q 5044 2406 4934 2573 \n'
                       'Q 4825 2741 4581 2741 \n'
                       'Q 4263 2741 4089 2478 \n'
                       'Q 3916 2216 3909 1719 \n'
                       'L 3909 0 \n'
                       'L 2784 0 \n'
                       'L 2784 1825 \n'
                       'Q 2784 2406 2684 2573 \n'
                       'Q 2584 2741 2328 2741 \n'
                       'Q 2006 2741 1831 2477 \n'
                       'Q 1656 2213 1656 1722 \n'
                       'L 1656 0 \n'
                       'L 531 0 \n'
                       'L 531 3500 \n'
                       'L 1656 3500 \n'
                       'L 1656 2988 \n'
                       'Q 1863 3284 2130 3434 \n'
                       'Q 2397 3584 2719 3584 \n'
                       'Q 3081 3584 3359 3409 \n'
                       'Q 3638 3234 3781 2919 \n'
                       'z\n',
 'DejaVuSans-Bold-76': 'M 97 3500 \n'
                       'L 1216 3500 \n'
                       'L 2088 1081 \n'
                       'L 2956 3500 \n'
                       'L 4078 3500 \n'
                       'L 2700 0 \n'
                       'L 1472 0 \n'
                       'L 97 3500 \n'
                       'z\n',
 'DejaVuSans-Bold-65': 'M 4031 1759 \n'
                       'L 4031 1441 \n'
                       'L 1416 1441 \n'
                       'Q 1456 1047 1700 850 \n'
                       'Q 1944 653 2381 653 \n'
                       'Q 2734 653 3104 758 \n'
                       'Q 3475 863 3866 1075 \n'
                       'L 3866 213 \n'
                       'Q 3469 63 3072 -14 \n'
                       'Q 2675 -91 2278 -91 \n'
                       'Q 1328 -91 801 392 \n'
                       'Q 275 875 275 1747 \n'
                       'Q 275 2603 792 3093 \n'
                       'Q 1309 3584 2216 3584 \n'
                       'Q 3041 3584 3536 3087 \n'
                       'Q 4031 2591 4031 1759 \n'
                       'z\n'
                       'M 2881 2131 \n'
                       'Q 2881 2450 2695 2645 \n'
                       'Q 2509 2841 2209 2841 \n'
                       'Q 1884 2841 1681 2658 \n'
                       'Q 1478 2475 1428 2131 \n'
                       'L 2881 2131 \n'
                       'z\n',
 'DejaVuSans-Bold-77': 'M 225 3500 \n'
                       'L 1313 3500 \n'
                       'L 1900 1088 \n'
                       'L 2491 3500 \n'
                       'L 3425 3500 \n'
                       'L 4013 1113 \n'
                       'L 4603 3500 \n'
                       'L 5691 3500 \n'
                       'L 4769 0 \n'
                       'L 3547 0 \n'
                       'L 2956 2406 \n'
                       'L 2369 0 \n'
                       'L 1147 0 \n'
                       'L 225 3500 \n'
                       'z\n',
 'DejaVuSans-4f': 'M 2522 4238 \n'
                  'Q 1834 4238 1429 3725 \n'
                  'Q 1025 3213 1025 2328 \n'
                  'Q 1025 1447 1429 934 \n'
                  'Q 1834 422 2522 422 \n'
                  'Q 3209 422 3611 934 \n'
                  'Q 4013 1447 4013 2328 \n'
                  'Q 4013 3213 3611 3725 \n'
                  'Q 3209 4238 2522 4238 \n'
                  'z\n'
                  'M 2522 4750 \n'
                  'Q 3503 4750 4090 4092 \n'
                  'Q 4678 3434 4678 2328 \n'
                  'Q 4678 1225 4090 567 \n'
                  'Q 3503 -91 2522 -91 \n'
                  'Q 1538 -91 948 565 \n'
                  'Q 359 1222 359 2328 \n'
                  'Q 359 3434 948 4092 \n'
                  'Q 1538 4750 2522 4750 \n'
                  'z\n',
 'DejaVuSans-6e': 'M 3513 2113 \n'
                  'L 3513 0 \n'
                  'L 2938 0 \n'
                  'L 2938 2094 \n'
                  'Q 2938 2591 2744 2837 \n'
                  'Q 2550 3084 2163 3084 \n'
                  'Q 1697 3084 1428 2787 \n'
                  'Q 1159 2491 1159 1978 \n'
                  'L 1159 0 \n'
                  'L 581 0 \n'
                  'L 581 3500 \n'
                  'L 1159 3500 \n'
                  'L 1159 2956 \n'
                  'Q 1366 3272 1645 3428 \n'
                  'Q 1925 3584 2291 3584 \n'
                  'Q 2894 3584 3203 3211 \n'
                  'Q 3513 2838 3513 2113 \n'
                  'z\n',
 'DejaVuSans-65': 'M 3597 1894 \n'
                  'L 3597 1613 \n'
                  'L 953 1613 \n'
                  'Q 991 1019 1311 708 \n'
                  'Q 1631 397 2203 397 \n'
                  'Q 2534 397 2845 478 \n'
                  'Q 3156 559 3463 722 \n'
                  'L 3463 178 \n'
                  'Q 3153 47 2828 -22 \n'
                  'Q 2503 -91 2169 -91 \n'
                  'Q 1331 -91 842 396 \n'
                  'Q 353 884 353 1716 \n'
                  'Q 353 2575 817 3079 \n'
                  'Q 1281 3584 2069 3584 \n'
                  'Q 2775 3584 3186 3129 \n'
                  'Q 3597 2675 3597 1894 \n'
                  'z\n'
                  'M 3022 2063 \n'
                  'Q 3016 2534 2758 2815 \n'
                  'Q 2500 3097 2075 3097 \n'
                  'Q 1594 3097 1305 2825 \n'
                  'Q 1016 2553 972 2059 \n'
                  'L 3022 2063 \n'
                  'z\n',
 'DejaVuSans-20': '',
 'DejaVuSans-6f': 'M 1959 3097 \n'
                  'Q 1497 3097 1228 2736 \n'
                  'Q 959 2375 959 1747 \n'
                  'Q 959 1119 1226 758 \n'
                  'Q 1494 397 1959 397 \n'
                  'Q 2419 397 2687 759 \n'
                  'Q 2956 1122 2956 1747 \n'
                  'Q 2956 2369 2687 2733 \n'
                  'Q 2419 3097 1959 3097 \n'
                  'z\n'
                  'M 1959 3584 \n'
                  'Q 2709 3584 3137 3096 \n'
                  'Q 3566 2609 3566 1747 \n'
                  'Q 3566 888 3137 398 \n'
                  'Q 2709 -91 1959 -91 \n'
                  'Q 1206 -91 779 398 \n'
                  'Q 353 888 353 1747 \n'
                  'Q 353 2609 779 3096 \n'
                  'Q 1206 3584 1959 3584 \n'
                  'z\n',
 'DejaVuSans-6c': 'M 603 4863 \nL 1178 4863 \nL 1178 0 \nL 603 0 \nL 603 4863 \nz\n',
 'DejaVuSans-69': 'M 603 3500 \n'
                  'L 1178 3500 \n'
                  'L 1178 0 \n'
                  'L 603 0 \n'
                  'L 603 3500 \n'
                  'z\n'
                  'M 603 4863 \n'
                  'L 1178 4863 \n'
                  'L 1178 4134 \n'
                  'L 603 4134 \n'
                  'L 603 4863 \n'
                  'z\n',
 'DejaVuSans-78': 'M 3513 3500 \n'
                  'L 2247 1797 \n'
                  'L 3578 0 \n'
                  'L 2900 0 \n'
                  'L 1881 1375 \n'
                  'L 863 0 \n'
                  'L 184 0 \n'
                  'L 1544 1831 \n'
                  'L 300 3500 \n'
                  'L 978 3500 \n'
                  'L 1906 2253 \n'
                  'L 2834 3500 \n'
                  'L 3513 3500 \n'
                  'z\n',
 'DejaVuSans-61': 'M 2194 1759 \n'
                  'Q 1497 1759 1228 1600 \n'
                  'Q 959 1441 959 1056 \n'
                  'Q 959 750 1161 570 \n'
                  'Q 1363 391 1709 391 \n'
                  'Q 2188 391 2477 730 \n'
                  'Q 2766 1069 2766 1631 \n'
                  'L 2766 1759 \n'
                  'L 2194 1759 \n'
                  'z\n'
                  'M 3341 1997 \n'
                  'L 3341 0 \n'
                  'L 2766 0 \n'
                  'L 2766 531 \n'
                  'Q 2569 213 2275 61 \n'
                  'Q 1981 -91 1556 -91 \n'
                  'Q 1019 -91 701 211 \n'
                  'Q 384 513 384 1019 \n'
                  'Q 384 1609 779 1909 \n'
                  'Q 1175 2209 1959 2209 \n'
                  'L 2766 2209 \n'
                  'L 2766 2266 \n'
                  'Q 2766 2663 2505 2880 \n'
                  'Q 2244 3097 1772 3097 \n'
                  'Q 1472 3097 1187 3025 \n'
                  'Q 903 2953 641 2809 \n'
                  'L 641 3341 \n'
                  'Q 956 3463 1253 3523 \n'
                  'Q 1550 3584 1831 3584 \n'
                  'Q 2591 3584 2966 3190 \n'
                  'Q 3341 2797 3341 1997 \n'
                  'z\n',
 'DejaVuSans-6d': 'M 3328 2828 \n'
                  'Q 3544 3216 3844 3400 \n'
                  'Q 4144 3584 4550 3584 \n'
                  'Q 5097 3584 5394 3201 \n'
                  'Q 5691 2819 5691 2113 \n'
                  'L 5691 0 \n'
                  'L 5113 0 \n'
                  'L 5113 2094 \n'
                  'Q 5113 2597 4934 2840 \n'
                  'Q 4756 3084 4391 3084 \n'
                  'Q 3944 3084 3684 2787 \n'
                  'Q 3425 2491 3425 1978 \n'
                  'L 3425 0 \n'
                  'L 2847 0 \n'
                  'L 2847 2094 \n'
                  'Q 2847 2600 2669 2842 \n'
                  'Q 2491 3084 2119 3084 \n'
                  'Q 1678 3084 1418 2786 \n'
                  'Q 1159 2488 1159 1978 \n'
                  'L 1159 0 \n'
                  'L 581 0 \n'
                  'L 581 3500 \n'
                  'L 1159 3500 \n'
                  'L 1159 2956 \n'
                  'Q 1356 3278 1631 3431 \n'
                  'Q 1906 3584 2284 3584 \n'
                  'Q 2666 3584 2933 3390 \n'
                  'Q 3200 3197 3328 2828 \n'
                  'z\n',
 'DejaVuSans-70': 'M 1159 525 \n'
                  'L 1159 -1331 \n'
                  'L 581 -1331 \n'
                  'L 581 3500 \n'
                  'L 1159 3500 \n'
                  'L 1159 2969 \n'
                  'Q 1341 3281 1617 3432 \n'
                  'Q 1894 3584 2278 3584 \n'
                  'Q 2916 3584 3314 3078 \n'
                  'Q 3713 2572 3713 1747 \n'
                  'Q 3713 922 3314 415 \n'
                  'Q 2916 -91 2278 -91 \n'
                  'Q 1894 -91 1617 61 \n'
                  'Q 1341 213 1159 525 \n'
                  'z\n'
                  'M 3116 1747 \n'
                  'Q 3116 2381 2855 2742 \n'
                  'Q 2594 3103 2138 3103 \n'
                  'Q 1681 3103 1420 2742 \n'
                  'Q 1159 2381 1159 1747 \n'
                  'Q 1159 1113 1420 752 \n'
                  'Q 1681 391 2138 391 \n'
                  'Q 2594 391 2855 752 \n'
                  'Q 3116 1113 3116 1747 \n'
                  'z\n',
 'DejaVuSans-74': 'M 1172 4494 \n'
                  'L 1172 3500 \n'
                  'L 2356 3500 \n'
                  'L 2356 3053 \n'
                  'L 1172 3053 \n'
                  'L 1172 1153 \n'
                  'Q 1172 725 1289 603 \n'
                  'Q 1406 481 1766 481 \n'
                  'L 2356 481 \n'
                  'L 2356 0 \n'
                  'L 1766 0 \n'
                  'Q 1100 0 847 248 \n'
                  'Q 594 497 594 1153 \n'
                  'L 594 3053 \n'
                  'L 172 3053 \n'
                  'L 172 3500 \n'
                  'L 594 3500 \n'
                  'L 594 4494 \n'
                  'L 1172 4494 \n'
                  'z\n',
 'DejaVuSans-3b': 'M 750 3309 \n'
                  'L 1409 3309 \n'
                  'L 1409 2516 \n'
                  'L 750 2516 \n'
                  'L 750 3309 \n'
                  'z\n'
                  'M 750 794 \n'
                  'L 1409 794 \n'
                  'L 1409 256 \n'
                  'L 897 -744 \n'
                  'L 494 -744 \n'
                  'L 750 256 \n'
                  'L 750 794 \n'
                  'z\n',
 'DejaVuSans-66': 'M 2375 4863 \n'
                  'L 2375 4384 \n'
                  'L 1825 4384 \n'
                  'Q 1516 4384 1395 4259 \n'
                  'Q 1275 4134 1275 3809 \n'
                  'L 1275 3500 \n'
                  'L 2222 3500 \n'
                  'L 2222 3053 \n'
                  'L 1275 3053 \n'
                  'L 1275 0 \n'
                  'L 697 0 \n'
                  'L 697 3053 \n'
                  'L 147 3053 \n'
                  'L 147 3500 \n'
                  'L 697 3500 \n'
                  'L 697 3744 \n'
                  'Q 697 4328 969 4595 \n'
                  'Q 1241 4863 1831 4863 \n'
                  'L 2375 4863 \n'
                  'z\n',
 'DejaVuSans-75': 'M 544 1381 \n'
                  'L 544 3500 \n'
                  'L 1119 3500 \n'
                  'L 1119 1403 \n'
                  'Q 1119 906 1312 657 \n'
                  'Q 1506 409 1894 409 \n'
                  'Q 2359 409 2629 706 \n'
                  'Q 2900 1003 2900 1516 \n'
                  'L 2900 3500 \n'
                  'L 3475 3500 \n'
                  'L 3475 0 \n'
                  'L 2900 0 \n'
                  'L 2900 538 \n'
                  'Q 2691 219 2414 64 \n'
                  'Q 2138 -91 1772 -91 \n'
                  'Q 1169 -91 856 284 \n'
                  'Q 544 659 544 1381 \n'
                  'z\n'
                  'M 1991 3584 \n'
                  'L 1991 3584 \n'
                  'z\n',
 'DejaVuSans-72': 'M 2631 2963 \n'
                  'Q 2534 3019 2420 3045 \n'
                  'Q 2306 3072 2169 3072 \n'
                  'Q 1681 3072 1420 2755 \n'
                  'Q 1159 2438 1159 1844 \n'
                  'L 1159 0 \n'
                  'L 581 0 \n'
                  'L 581 3500 \n'
                  'L 1159 3500 \n'
                  'L 1159 2956 \n'
                  'Q 1341 3275 1631 3429 \n'
                  'Q 1922 3584 2338 3584 \n'
                  'Q 2397 3584 2469 3576 \n'
                  'Q 2541 3569 2628 3553 \n'
                  'L 2631 2963 \n'
                  'z\n',
 'DejaVuSans-77': 'M 269 3500 \n'
                  'L 844 3500 \n'
                  'L 1563 769 \n'
                  'L 2278 3500 \n'
                  'L 2956 3500 \n'
                  'L 3675 769 \n'
                  'L 4391 3500 \n'
                  'L 4966 3500 \n'
                  'L 4050 0 \n'
                  'L 3372 0 \n'
                  'L 2619 2869 \n'
                  'L 1863 0 \n'
                  'L 1184 0 \n'
                  'L 269 3500 \n'
                  'z\n',
 'DejaVuSans-73': 'M 2834 3397 \n'
                  'L 2834 2853 \n'
                  'Q 2591 2978 2328 3040 \n'
                  'Q 2066 3103 1784 3103 \n'
                  'Q 1356 3103 1142 2972 \n'
                  'Q 928 2841 928 2578 \n'
                  'Q 928 2378 1081 2264 \n'
                  'Q 1234 2150 1697 2047 \n'
                  'L 1894 2003 \n'
                  'Q 2506 1872 2764 1633 \n'
                  'Q 3022 1394 3022 966 \n'
                  'Q 3022 478 2636 193 \n'
                  'Q 2250 -91 1575 -91 \n'
                  'Q 1294 -91 989 -36 \n'
                  'Q 684 19 347 128 \n'
                  'L 347 722 \n'
                  'Q 666 556 975 473 \n'
                  'Q 1284 391 1588 391 \n'
                  'Q 1994 391 2212 530 \n'
                  'Q 2431 669 2431 922 \n'
                  'Q 2431 1156 2273 1281 \n'
                  'Q 2116 1406 1581 1522 \n'
                  'L 1381 1569 \n'
                  'Q 847 1681 609 1914 \n'
                  'Q 372 2147 372 2553 \n'
                  'Q 372 3047 722 3315 \n'
                  'Q 1072 3584 1716 3584 \n'
                  'Q 2034 3584 2315 3537 \n'
                  'Q 2597 3491 2834 3397 \n'
                  'z\n',
 'DejaVuSans-76': 'M 191 3500 \n'
                  'L 800 3500 \n'
                  'L 1894 563 \n'
                  'L 2988 3500 \n'
                  'L 3597 3500 \n'
                  'L 2284 0 \n'
                  'L 1503 0 \n'
                  'L 191 3500 \n'
                  'z\n',
 'DejaVuSans-64': 'M 2906 2969 \n'
                  'L 2906 4863 \n'
                  'L 3481 4863 \n'
                  'L 3481 0 \n'
                  'L 2906 0 \n'
                  'L 2906 525 \n'
                  'Q 2725 213 2448 61 \n'
                  'Q 2172 -91 1784 -91 \n'
                  'Q 1150 -91 751 415 \n'
                  'Q 353 922 353 1747 \n'
                  'Q 353 2572 751 3078 \n'
                  'Q 1150 3584 1784 3584 \n'
                  'Q 2172 3584 2448 3432 \n'
                  'Q 2725 3281 2906 2969 \n'
                  'z\n'
                  'M 947 1747 \n'
                  'Q 947 1113 1208 752 \n'
                  'Q 1469 391 1925 391 \n'
                  'Q 2381 391 2643 752 \n'
                  'Q 2906 1113 2906 1747 \n'
                  'Q 2906 2381 2643 2742 \n'
                  'Q 2381 3103 1925 3103 \n'
                  'Q 1469 3103 1208 2742 \n'
                  'Q 947 2381 947 1747 \n'
                  'z\n',
 'DejaVuSans-79': 'M 2059 -325 \n'
                  'Q 1816 -950 1584 -1140 \n'
                  'Q 1353 -1331 966 -1331 \n'
                  'L 506 -1331 \n'
                  'L 506 -850 \n'
                  'L 844 -850 \n'
                  'Q 1081 -850 1212 -737 \n'
                  'Q 1344 -625 1503 -206 \n'
                  'L 1606 56 \n'
                  'L 191 3500 \n'
                  'L 800 3500 \n'
                  'L 1894 763 \n'
                  'L 2988 3500 \n'
                  'L 3597 3500 \n'
                  'L 2059 -325 \n'
                  'z\n',
 'DejaVuSans-68': 'M 3513 2113 \n'
                  'L 3513 0 \n'
                  'L 2938 0 \n'
                  'L 2938 2094 \n'
                  'Q 2938 2591 2744 2837 \n'
                  'Q 2550 3084 2163 3084 \n'
                  'Q 1697 3084 1428 2787 \n'
                  'Q 1159 2491 1159 1978 \n'
                  'L 1159 0 \n'
                  'L 581 0 \n'
                  'L 581 4863 \n'
                  'L 1159 4863 \n'
                  'L 1159 2956 \n'
                  'Q 1366 3272 1645 3428 \n'
                  'Q 1925 3584 2291 3584 \n'
                  'Q 2894 3584 3203 3211 \n'
                  'Q 3513 2838 3513 2113 \n'
                  'z\n',
 'DejaVuSans-Bold-49': 'M 588 4666 \nL 1791 4666 \nL 1791 0 \nL 588 0 \nL 588 4666 \nz\n',
 'DejaVuSans-Bold-7a': 'M 366 3500 \n'
                       'L 3419 3500 \n'
                       'L 3419 2719 \n'
                       'L 1575 800 \n'
                       'L 3419 800 \n'
                       'L 3419 0 \n'
                       'L 288 0 \n'
                       'L 288 781 \n'
                       'L 2131 2700 \n'
                       'L 366 2700 \n'
                       'L 366 3500 \n'
                       'z\n',
 'DejaVuSans-Bold-73': 'M 3272 3391 \n'
                       'L 3272 2541 \n'
                       'Q 2913 2691 2578 2766 \n'
                       'Q 2244 2841 1947 2841 \n'
                       'Q 1628 2841 1473 2761 \n'
                       'Q 1319 2681 1319 2516 \n'
                       'Q 1319 2381 1436 2309 \n'
                       'Q 1553 2238 1856 2203 \n'
                       'L 2053 2175 \n'
                       'Q 2913 2066 3209 1816 \n'
                       'Q 3506 1566 3506 1031 \n'
                       'Q 3506 472 3093 190 \n'
                       'Q 2681 -91 1863 -91 \n'
                       'Q 1516 -91 1145 -36 \n'
                       'Q 775 19 384 128 \n'
                       'L 384 978 \n'
                       'Q 719 816 1070 734 \n'
                       'Q 1422 653 1784 653 \n'
                       'Q 2113 653 2278 743 \n'
                       'Q 2444 834 2444 1013 \n'
                       'Q 2444 1163 2330 1236 \n'
                       'Q 2216 1309 1875 1350 \n'
                       'L 1678 1375 \n'
                       'Q 931 1469 631 1722 \n'
                       'Q 331 1975 331 2491 \n'
                       'Q 331 3047 712 3315 \n'
                       'Q 1094 3584 1881 3584 \n'
                       'Q 2191 3584 2531 3537 \n'
                       'Q 2872 3491 3272 3391 \n'
                       'z\n',
 'DejaVuSans-Bold-2022': 'M 922 2381 \n'
                         'Q 922 2613 1005 2816 \n'
                         'Q 1088 3019 1247 3175 \n'
                         'Q 1413 3334 1616 3417 \n'
                         'Q 1819 3500 2047 3500 \n'
                         'Q 2275 3500 2479 3415 \n'
                         'Q 2684 3331 2841 3175 \n'
                         'Q 3003 3013 3086 2811 \n'
                         'Q 3169 2609 3169 2381 \n'
                         'Q 3169 2150 3084 1945 \n'
                         'Q 3000 1741 2841 1581 \n'
                         'Q 2681 1422 2476 1337 \n'
                         'Q 2272 1253 2041 1253 \n'
                         'Q 1813 1253 1609 1337 \n'
                         'Q 1406 1422 1247 1581 \n'
                         'Q 1091 1741 1006 1945 \n'
                         'Q 922 2150 922 2381 \n'
                         'z\n',
 'DejaVuSans-Bold-55': 'M 588 4666 \n'
                       'L 1791 4666 \n'
                       'L 1791 1869 \n'
                       'Q 1791 1291 1980 1042 \n'
                       'Q 2169 794 2597 794 \n'
                       'Q 3028 794 3217 1042 \n'
                       'Q 3406 1291 3406 1869 \n'
                       'L 3406 4666 \n'
                       'L 4609 4666 \n'
                       'L 4609 1869 \n'
                       'Q 4609 878 4112 393 \n'
                       'Q 3616 -91 2597 -91 \n'
                       'Q 1581 -91 1084 393 \n'
                       'Q 588 878 588 1869 \n'
                       'L 588 4666 \n'
                       'z\n',
 'DejaVuSans-Bold-79': 'M 78 3500 \n'
                       'L 1197 3500 \n'
                       'L 2138 1125 \n'
                       'L 2938 3500 \n'
                       'L 4056 3500 \n'
                       'L 2584 -331 \n'
                       'Q 2363 -916 2067 -1148 \n'
                       'Q 1772 -1381 1288 -1381 \n'
                       'L 641 -1381 \n'
                       'L 641 -647 \n'
                       'L 991 -647 \n'
                       'Q 1275 -647 1404 -556 \n'
                       'Q 1534 -466 1606 -231 \n'
                       'L 1638 -134 \n'
                       'L 78 3500 \n'
                       'z\n',
 'DejaVuSans-Bold-3d': 'M 678 3084 \n'
                       'L 4684 3084 \n'
                       'L 4684 2350 \n'
                       'L 678 2350 \n'
                       'L 678 3084 \n'
                       'z\n'
                       'M 678 1663 \n'
                       'L 4684 1663 \n'
                       'L 4684 922 \n'
                       'L 678 922 \n'
                       'L 678 1663 \n'
                       'z\n',
 'DejaVuSans-Bold-30': 'M 2944 2338 \n'
                       'Q 2944 3213 2780 3570 \n'
                       'Q 2616 3928 2228 3928 \n'
                       'Q 1841 3928 1675 3570 \n'
                       'Q 1509 3213 1509 2338 \n'
                       'Q 1509 1453 1675 1090 \n'
                       'Q 1841 728 2228 728 \n'
                       'Q 2613 728 2778 1090 \n'
                       'Q 2944 1453 2944 2338 \n'
                       'z\n'
                       'M 4147 2328 \n'
                       'Q 4147 1169 3647 539 \n'
                       'Q 3147 -91 2228 -91 \n'
                       'Q 1306 -91 806 539 \n'
                       'Q 306 1169 306 2328 \n'
                       'Q 306 3491 806 4120 \n'
                       'Q 1306 4750 2228 4750 \n'
                       'Q 3147 4750 3647 4120 \n'
                       'Q 4147 3491 4147 2328 \n'
                       'z\n',
 'DejaVuSans-Bold-41': 'M 3419 850 \n'
                       'L 1538 850 \n'
                       'L 1241 0 \n'
                       'L 31 0 \n'
                       'L 1759 4666 \n'
                       'L 3194 4666 \n'
                       'L 4922 0 \n'
                       'L 3713 0 \n'
                       'L 3419 850 \n'
                       'z\n'
                       'M 1838 1716 \n'
                       'L 3116 1716 \n'
                       'L 2478 3572 \n'
                       'L 1838 1716 \n'
                       'z\n',
 'DejaVuSans-Bold-4c': 'M 588 4666 \n'
                       'L 1791 4666 \n'
                       'L 1791 909 \n'
                       'L 3903 909 \n'
                       'L 3903 0 \n'
                       'L 588 0 \n'
                       'L 588 4666 \n'
                       'z\n',
 'DejaVuSans-Bold-64': 'M 2919 2988 \n'
                       'L 2919 4863 \n'
                       'L 4044 4863 \n'
                       'L 4044 0 \n'
                       'L 2919 0 \n'
                       'L 2919 506 \n'
                       'Q 2688 197 2409 53 \n'
                       'Q 2131 -91 1766 -91 \n'
                       'Q 1119 -91 703 423 \n'
                       'Q 288 938 288 1747 \n'
                       'Q 288 2556 703 3070 \n'
                       'Q 1119 3584 1766 3584 \n'
                       'Q 2128 3584 2408 3439 \n'
                       'Q 2688 3294 2919 2988 \n'
                       'z\n'
                       'M 2181 722 \n'
                       'Q 2541 722 2730 984 \n'
                       'Q 2919 1247 2919 1747 \n'
                       'Q 2919 2247 2730 2509 \n'
                       'Q 2541 2772 2181 2772 \n'
                       'Q 1825 2772 1636 2509 \n'
                       'Q 1447 2247 1447 1747 \n'
                       'Q 1447 1247 1636 984 \n'
                       'Q 1825 722 2181 722 \n'
                       'z\n',
 'DejaVuSans-Bold-31': 'M 750 831 \n'
                       'L 1813 831 \n'
                       'L 1813 3847 \n'
                       'L 722 3622 \n'
                       'L 722 4441 \n'
                       'L 1806 4666 \n'
                       'L 2950 4666 \n'
                       'L 2950 831 \n'
                       'L 4013 831 \n'
                       'L 4013 0 \n'
                       'L 750 0 \n'
                       'L 750 831 \n'
                       'z\n',
 'DejaVuSans-Bold-4f': 'M 2719 3878 \n'
                       'Q 2169 3878 1866 3472 \n'
                       'Q 1563 3066 1563 2328 \n'
                       'Q 1563 1594 1866 1187 \n'
                       'Q 2169 781 2719 781 \n'
                       'Q 3272 781 3575 1187 \n'
                       'Q 3878 1594 3878 2328 \n'
                       'Q 3878 3066 3575 3472 \n'
                       'Q 3272 3878 2719 3878 \n'
                       'z\n'
                       'M 2719 4750 \n'
                       'Q 3844 4750 4481 4106 \n'
                       'Q 5119 3463 5119 2328 \n'
                       'Q 5119 1197 4481 553 \n'
                       'Q 3844 -91 2719 -91 \n'
                       'Q 1597 -91 958 553 \n'
                       'Q 319 1197 319 2328 \n'
                       'Q 319 3463 958 4106 \n'
                       'Q 1597 4750 2719 4750 \n'
                       'z\n',
 'DejaVuSans-Bold-50': 'M 588 4666 \n'
                       'L 2584 4666 \n'
                       'Q 3475 4666 3951 4270 \n'
                       'Q 4428 3875 4428 3144 \n'
                       'Q 4428 2409 3951 2014 \n'
                       'Q 3475 1619 2584 1619 \n'
                       'L 1791 1619 \n'
                       'L 1791 0 \n'
                       'L 588 0 \n'
                       'L 588 4666 \n'
                       'z\n'
                       'M 1791 3794 \n'
                       'L 1791 2491 \n'
                       'L 2456 2491 \n'
                       'Q 2806 2491 2997 2661 \n'
                       'Q 3188 2831 3188 3144 \n'
                       'Q 3188 3456 2997 3625 \n'
                       'Q 2806 3794 2456 3794 \n'
                       'L 1791 3794 \n'
                       'z\n',
 'DejaVuSans-Bold-66': 'M 2841 4863 \n'
                       'L 2841 4128 \n'
                       'L 2222 4128 \n'
                       'Q 1984 4128 1890 4042 \n'
                       'Q 1797 3956 1797 3744 \n'
                       'L 1797 3500 \n'
                       'L 2753 3500 \n'
                       'L 2753 2700 \n'
                       'L 1797 2700 \n'
                       'L 1797 0 \n'
                       'L 678 0 \n'
                       'L 678 2700 \n'
                       'L 122 2700 \n'
                       'L 122 3500 \n'
                       'L 678 3500 \n'
                       'L 678 3744 \n'
                       'Q 678 4316 997 4589 \n'
                       'Q 1316 4863 1984 4863 \n'
                       'L 2841 4863 \n'
                       'z\n',
 'DejaVuSans-Bold-2192': 'M 5050 2225 \n'
                         'L 5050 1788 \n'
                         'L 3822 559 \n'
                         'L 3369 1013 \n'
                         'L 3988 1631 \n'
                         'L 366 1631 \n'
                         'L 366 2381 \n'
                         'L 3988 2381 \n'
                         'L 3369 3000 \n'
                         'L 3822 3453 \n'
                         'L 5050 2225 \n'
                         'z\n',
 'DejaVuSans-Bold-2d': 'M 347 2297 \nL 2309 2297 \nL 2309 1388 \nL 347 1388 \nL 347 2297 \nz\n',
 'DejaVuSans-Bold-53': 'M 3834 4519 \n'
                       'L 3834 3531 \n'
                       'Q 3450 3703 3084 3790 \n'
                       'Q 2719 3878 2394 3878 \n'
                       'Q 1963 3878 1756 3759 \n'
                       'Q 1550 3641 1550 3391 \n'
                       'Q 1550 3203 1689 3098 \n'
                       'Q 1828 2994 2194 2919 \n'
                       'L 2706 2816 \n'
                       'Q 3484 2659 3812 2340 \n'
                       'Q 4141 2022 4141 1434 \n'
                       'Q 4141 663 3683 286 \n'
                       'Q 3225 -91 2284 -91 \n'
                       'Q 1841 -91 1394 -6 \n'
                       'Q 947 78 500 244 \n'
                       'L 500 1259 \n'
                       'Q 947 1022 1364 901 \n'
                       'Q 1781 781 2169 781 \n'
                       'Q 2563 781 2772 912 \n'
                       'Q 2981 1044 2981 1288 \n'
                       'Q 2981 1506 2839 1625 \n'
                       'Q 2697 1744 2272 1838 \n'
                       'L 1806 1941 \n'
                       'Q 1106 2091 782 2419 \n'
                       'Q 459 2747 459 3303 \n'
                       'Q 459 4000 909 4375 \n'
                       'Q 1359 4750 2203 4750 \n'
                       'Q 2588 4750 2994 4692 \n'
                       'Q 3400 4634 3834 4519 \n'
                       'z\n',
 'DejaVuSans-Bold-47': 'M 4781 347 \n'
                       'Q 4331 128 3847 18 \n'
                       'Q 3363 -91 2847 -91 \n'
                       'Q 1681 -91 1000 561 \n'
                       'Q 319 1213 319 2328 \n'
                       'Q 319 3456 1012 4103 \n'
                       'Q 1706 4750 2913 4750 \n'
                       'Q 3378 4750 3804 4662 \n'
                       'Q 4231 4575 4609 4403 \n'
                       'L 4609 3438 \n'
                       'Q 4219 3659 3833 3768 \n'
                       'Q 3447 3878 3059 3878 \n'
                       'Q 2341 3878 1952 3476 \n'
                       'Q 1563 3075 1563 2328 \n'
                       'Q 1563 1588 1938 1184 \n'
                       'Q 2313 781 3003 781 \n'
                       'Q 3191 781 3352 804 \n'
                       'Q 3513 828 3641 878 \n'
                       'L 3641 1784 \n'
                       'L 2906 1784 \n'
                       'L 2906 2591 \n'
                       'L 4781 2591 \n'
                       'L 4781 347 \n'
                       'z\n',
 'DejaVuSans-Bold-44': 'M 1791 3756 \n'
                       'L 1791 909 \n'
                       'L 2222 909 \n'
                       'Q 2959 909 3348 1275 \n'
                       'Q 3738 1641 3738 2338 \n'
                       'Q 3738 3031 3350 3393 \n'
                       'Q 2963 3756 2222 3756 \n'
                       'L 1791 3756 \n'
                       'z\n'
                       'M 588 4666 \n'
                       'L 1856 4666 \n'
                       'Q 2919 4666 3439 4514 \n'
                       'Q 3959 4363 4331 4000 \n'
                       'Q 4659 3684 4818 3271 \n'
                       'Q 4978 2859 4978 2338 \n'
                       'Q 4978 1809 4818 1395 \n'
                       'Q 4659 981 4331 666 \n'
                       'Q 3956 303 3431 151 \n'
                       'Q 2906 0 1856 0 \n'
                       'L 588 0 \n'
                       'L 588 4666 \n'
                       'z\n',
 'DejaVuSans-Bold-46': 'M 588 4666 \n'
                       'L 3834 4666 \n'
                       'L 3834 3756 \n'
                       'L 1791 3756 \n'
                       'L 1791 2888 \n'
                       'L 3713 2888 \n'
                       'L 3713 1978 \n'
                       'L 1791 1978 \n'
                       'L 1791 0 \n'
                       'L 588 0 \n'
                       'L 588 4666 \n'
                       'z\n',
 'DejaVuSans-32': 'M 1228 531 \n'
                  'L 3431 531 \n'
                  'L 3431 0 \n'
                  'L 469 0 \n'
                  'L 469 531 \n'
                  'Q 828 903 1448 1529 \n'
                  'Q 2069 2156 2228 2338 \n'
                  'Q 2531 2678 2651 2914 \n'
                  'Q 2772 3150 2772 3378 \n'
                  'Q 2772 3750 2511 3984 \n'
                  'Q 2250 4219 1831 4219 \n'
                  'Q 1534 4219 1204 4116 \n'
                  'Q 875 4013 500 3803 \n'
                  'L 500 4441 \n'
                  'Q 881 4594 1212 4672 \n'
                  'Q 1544 4750 1819 4750 \n'
                  'Q 2544 4750 2975 4387 \n'
                  'Q 3406 4025 3406 3419 \n'
                  'Q 3406 3131 3298 2873 \n'
                  'Q 3191 2616 2906 2266 \n'
                  'Q 2828 2175 2409 1742 \n'
                  'Q 1991 1309 1228 531 \n'
                  'z\n',
 'DejaVuSans-2013': 'M 313 1978 \nL 2888 1978 \nL 2888 1528 \nL 313 1528 \nL 313 1978 \nz\n',
 'DejaVuSans-33': 'M 2597 2516 \n'
                  'Q 3050 2419 3304 2112 \n'
                  'Q 3559 1806 3559 1356 \n'
                  'Q 3559 666 3084 287 \n'
                  'Q 2609 -91 1734 -91 \n'
                  'Q 1441 -91 1130 -33 \n'
                  'Q 819 25 488 141 \n'
                  'L 488 750 \n'
                  'Q 750 597 1062 519 \n'
                  'Q 1375 441 1716 441 \n'
                  'Q 2309 441 2620 675 \n'
                  'Q 2931 909 2931 1356 \n'
                  'Q 2931 1769 2642 2001 \n'
                  'Q 2353 2234 1838 2234 \n'
                  'L 1294 2234 \n'
                  'L 1294 2753 \n'
                  'L 1863 2753 \n'
                  'Q 2328 2753 2575 2939 \n'
                  'Q 2822 3125 2822 3475 \n'
                  'Q 2822 3834 2567 4026 \n'
                  'Q 2313 4219 1838 4219 \n'
                  'Q 1578 4219 1281 4162 \n'
                  'Q 984 4106 628 3988 \n'
                  'L 628 4550 \n'
                  'Q 988 4650 1302 4700 \n'
                  'Q 1616 4750 1894 4750 \n'
                  'Q 2613 4750 3031 4423 \n'
                  'Q 3450 4097 3450 3541 \n'
                  'Q 3450 3153 3228 2886 \n'
                  'Q 3006 2619 2597 2516 \n'
                  'z\n',
 'DejaVuSans-43': 'M 4122 4306 \n'
                  'L 4122 3641 \n'
                  'Q 3803 3938 3442 4084 \n'
                  'Q 3081 4231 2675 4231 \n'
                  'Q 1875 4231 1450 3742 \n'
                  'Q 1025 3253 1025 2328 \n'
                  'Q 1025 1406 1450 917 \n'
                  'Q 1875 428 2675 428 \n'
                  'Q 3081 428 3442 575 \n'
                  'Q 3803 722 4122 1019 \n'
                  'L 4122 359 \n'
                  'Q 3791 134 3420 21 \n'
                  'Q 3050 -91 2638 -91 \n'
                  'Q 1578 -91 968 557 \n'
                  'Q 359 1206 359 2328 \n'
                  'Q 359 3453 968 4101 \n'
                  'Q 1578 4750 2638 4750 \n'
                  'Q 3056 4750 3426 4639 \n'
                  'Q 3797 4528 4122 4306 \n'
                  'z\n',
 'DejaVuSans-62': 'M 3116 1747 \n'
                  'Q 3116 2381 2855 2742 \n'
                  'Q 2594 3103 2138 3103 \n'
                  'Q 1681 3103 1420 2742 \n'
                  'Q 1159 2381 1159 1747 \n'
                  'Q 1159 1113 1420 752 \n'
                  'Q 1681 391 2138 391 \n'
                  'Q 2594 391 2855 752 \n'
                  'Q 3116 1113 3116 1747 \n'
                  'z\n'
                  'M 1159 2969 \n'
                  'Q 1341 3281 1617 3432 \n'
                  'Q 1894 3584 2278 3584 \n'
                  'Q 2916 3584 3314 3078 \n'
                  'Q 3713 2572 3713 1747 \n'
                  'Q 3713 922 3314 415 \n'
                  'Q 2916 -91 2278 -91 \n'
                  'Q 1894 -91 1617 61 \n'
                  'Q 1341 213 1159 525 \n'
                  'L 1159 0 \n'
                  'L 581 0 \n'
                  'L 581 4863 \n'
                  'L 1159 4863 \n'
                  'L 1159 2969 \n'
                  'z\n',
 'DejaVuSans-Oblique-71': 'M 2669 525 \n'
                          'Q 2438 222 2123 65 \n'
                          'Q 1809 -91 1428 -91 \n'
                          'Q 897 -91 595 267 \n'
                          'Q 294 625 294 1253 \n'
                          'Q 294 1759 480 2231 \n'
                          'Q 666 2703 1013 3078 \n'
                          'Q 1238 3322 1530 3453 \n'
                          'Q 1822 3584 2144 3584 \n'
                          'Q 2531 3584 2781 3431 \n'
                          'Q 3031 3278 3144 2969 \n'
                          'L 3244 3494 \n'
                          'L 3822 3494 \n'
                          'L 2888 -1319 \n'
                          'L 2309 -1319 \n'
                          'L 2669 525 \n'
                          'z\n'
                          'M 891 1338 \n'
                          'Q 891 875 1084 633 \n'
                          'Q 1278 391 1644 391 \n'
                          'Q 2188 391 2572 911 \n'
                          'Q 2956 1431 2956 2175 \n'
                          'Q 2956 2625 2757 2864 \n'
                          'Q 2559 3103 2188 3103 \n'
                          'Q 1916 3103 1684 2976 \n'
                          'Q 1453 2850 1281 2606 \n'
                          'Q 1100 2350 995 2006 \n'
                          'Q 891 1663 891 1338 \n'
                          'z\n',
 'DejaVuSans-Oblique-69': 'M 1172 4863 \n'
                          'L 1747 4863 \n'
                          'L 1606 4134 \n'
                          'L 1031 4134 \n'
                          'L 1172 4863 \n'
                          'z\n'
                          'M 909 3500 \n'
                          'L 1484 3500 \n'
                          'L 800 0 \n'
                          'L 225 0 \n'
                          'L 909 3500 \n'
                          'z\n',
 'DejaVuSans-3d': 'M 678 2906 \n'
                  'L 4684 2906 \n'
                  'L 4684 2381 \n'
                  'L 678 2381 \n'
                  'L 678 2906 \n'
                  'z\n'
                  'M 678 1631 \n'
                  'L 4684 1631 \n'
                  'L 4684 1100 \n'
                  'L 678 1100 \n'
                  'L 678 1631 \n'
                  'z\n',
 'DejaVuSans-7c': 'M 1344 4891 \nL 1344 -1509 \nL 813 -1509 \nL 813 4891 \nL 1344 4891 \nz\n',
 'DejaVuSans-Oblique-68': 'M 3566 2113 \n'
                          'L 3156 0 \n'
                          'L 2578 0 \n'
                          'L 2988 2091 \n'
                          'Q 3016 2238 3031 2350 \n'
                          'Q 3047 2463 3047 2528 \n'
                          'Q 3047 2791 2881 2937 \n'
                          'Q 2716 3084 2419 3084 \n'
                          'Q 1956 3084 1617 2771 \n'
                          'Q 1278 2459 1178 1941 \n'
                          'L 800 0 \n'
                          'L 225 0 \n'
                          'L 1172 4863 \n'
                          'L 1747 4863 \n'
                          'L 1375 2950 \n'
                          'Q 1594 3244 1934 3414 \n'
                          'Q 2275 3584 2650 3584 \n'
                          'Q 3113 3584 3367 3334 \n'
                          'Q 3622 3084 3622 2631 \n'
                          'Q 3622 2519 3608 2391 \n'
                          'Q 3594 2263 3566 2113 \n'
                          'z\n',
 'DejaVuSansDisplay-2211': 'M 244 6509 \n'
                           'L 5803 6509 \n'
                           'L 5803 5656 \n'
                           'L 1566 5656 \n'
                           'L 4534 2488 \n'
                           'L 1469 -888 \n'
                           'L 5919 -888 \n'
                           'L 5919 -1738 \n'
                           'L 109 -1738 \n'
                           'L 109 -1078 \n'
                           'L 3316 2463 \n'
                           'L 244 5728 \n'
                           'L 244 6509 \n'
                           'z\n',
 'DejaVuSans-Oblique-6b': 'M 1172 4863 \n'
                          'L 1747 4863 \n'
                          'L 1197 2028 \n'
                          'L 3169 3500 \n'
                          'L 3916 3500 \n'
                          'L 1716 1825 \n'
                          'L 3322 0 \n'
                          'L 2625 0 \n'
                          'L 1131 1709 \n'
                          'L 800 0 \n'
                          'L 225 0 \n'
                          'L 1172 4863 \n'
                          'z\n',
 'DejaVuSans-Oblique-77': 'M 544 3500 \n'
                          'L 1113 3500 \n'
                          'L 1259 684 \n'
                          'L 2566 3500 \n'
                          'L 3231 3500 \n'
                          'L 3425 684 \n'
                          'L 4666 3500 \n'
                          'L 5241 3500 \n'
                          'L 3641 0 \n'
                          'L 2969 0 \n'
                          'L 2797 2900 \n'
                          'L 1459 0 \n'
                          'L 781 0 \n'
                          'L 544 3500 \n'
                          'z\n',
 'DejaVuSans-Oblique-75': 'M 428 1388 \n'
                          'L 838 3500 \n'
                          'L 1416 3500 \n'
                          'L 1006 1409 \n'
                          'Q 975 1256 961 1147 \n'
                          'Q 947 1038 947 966 \n'
                          'Q 947 700 1109 554 \n'
                          'Q 1272 409 1569 409 \n'
                          'Q 2031 409 2368 721 \n'
                          'Q 2706 1034 2809 1563 \n'
                          'L 3194 3500 \n'
                          'L 3769 3500 \n'
                          'L 3091 0 \n'
                          'L 2516 0 \n'
                          'L 2631 550 \n'
                          'Q 2388 244 2052 76 \n'
                          'Q 1716 -91 1338 -91 \n'
                          'Q 878 -91 622 161 \n'
                          'Q 366 413 366 863 \n'
                          'Q 366 956 381 1097 \n'
                          'Q 397 1238 428 1388 \n'
                          'z\n',
 'DejaVuSans-2190': 'M 313 1866 \n'
                    'L 313 2147 \n'
                    'L 1541 3375 \n'
                    'L 1916 3000 \n'
                    'L 1188 2272 \n'
                    'L 4997 2272 \n'
                    'L 4997 1741 \n'
                    'L 1188 1741 \n'
                    'L 1916 1013 \n'
                    'L 1541 638 \n'
                    'L 313 1866 \n'
                    'z\n',
 'DejaVuSans-Oblique-3b7': 'M 3703 2113 \n'
                           'L 3034 -1331 \n'
                           'L 2459 -1331 \n'
                           'L 3125 2094 \n'
                           'Q 3222 2591 3075 2838 \n'
                           'Q 2931 3084 2544 3084 \n'
                           'Q 2078 3084 1750 2788 \n'
                           'Q 1425 2491 1325 1978 \n'
                           'L 941 0 \n'
                           'L 363 0 \n'
                           'L 1044 3500 \n'
                           'L 1622 3500 \n'
                           'L 1516 2956 \n'
                           'Q 1781 3272 2094 3428 \n'
                           'Q 2403 3584 2769 3584 \n'
                           'Q 3372 3584 3609 3213 \n'
                           'Q 3844 2838 3703 2113 \n'
                           'z\n',
 'DejaVuSans-2b': 'M 2944 4013 \n'
                  'L 2944 2272 \n'
                  'L 4684 2272 \n'
                  'L 4684 1741 \n'
                  'L 2944 1741 \n'
                  'L 2944 0 \n'
                  'L 2419 0 \n'
                  'L 2419 1741 \n'
                  'L 678 1741 \n'
                  'L 678 2272 \n'
                  'L 2419 2272 \n'
                  'L 2419 4013 \n'
                  'L 2944 4013 \n'
                  'z\n',
 'DejaVuSans-28': 'M 1984 4856 \n'
                  'Q 1566 4138 1362 3434 \n'
                  'Q 1159 2731 1159 2009 \n'
                  'Q 1159 1288 1364 580 \n'
                  'Q 1569 -128 1984 -844 \n'
                  'L 1484 -844 \n'
                  'Q 1016 -109 783 600 \n'
                  'Q 550 1309 550 2009 \n'
                  'Q 550 2706 781 3412 \n'
                  'Q 1013 4119 1484 4856 \n'
                  'L 1984 4856 \n'
                  'z\n',
 'DejaVuSans-31': 'M 794 531 \n'
                  'L 1825 531 \n'
                  'L 1825 4091 \n'
                  'L 703 3866 \n'
                  'L 703 4441 \n'
                  'L 1819 4666 \n'
                  'L 2450 4666 \n'
                  'L 2450 531 \n'
                  'L 3481 531 \n'
                  'L 3481 0 \n'
                  'L 794 0 \n'
                  'L 794 531 \n'
                  'z\n',
 'DejaVuSans-2212': 'M 678 2272 \nL 4684 2272 \nL 4684 1741 \nL 678 1741 \nL 678 2272 \nz\n',
 'DejaVuSans-29': 'M 513 4856 \n'
                  'L 1013 4856 \n'
                  'Q 1481 4119 1714 3412 \n'
                  'Q 1947 2706 1947 2009 \n'
                  'Q 1947 1309 1714 600 \n'
                  'Q 1481 -109 1013 -844 \n'
                  'L 513 -844 \n'
                  'Q 928 -128 1133 580 \n'
                  'Q 1338 1288 1338 2009 \n'
                  'Q 1338 2731 1133 3434 \n'
                  'Q 928 4138 513 4856 \n'
                  'z\n',
 'DejaVuSans-34': 'M 2419 4116 \n'
                  'L 825 1625 \n'
                  'L 2419 1625 \n'
                  'L 2419 4116 \n'
                  'z\n'
                  'M 2253 4666 \n'
                  'L 3047 4666 \n'
                  'L 3047 1625 \n'
                  'L 3713 1625 \n'
                  'L 3713 1100 \n'
                  'L 3047 1100 \n'
                  'L 3047 0 \n'
                  'L 2419 0 \n'
                  'L 2419 1100 \n'
                  'L 313 1100 \n'
                  'L 313 1709 \n'
                  'L 2253 4666 \n'
                  'z\n',
 'DejaVuSans-41': 'M 2188 4044 \n'
                  'L 1331 1722 \n'
                  'L 3047 1722 \n'
                  'L 2188 4044 \n'
                  'z\n'
                  'M 1831 4666 \n'
                  'L 2547 4666 \n'
                  'L 4325 0 \n'
                  'L 3669 0 \n'
                  'L 3244 1197 \n'
                  'L 1141 1197 \n'
                  'L 716 0 \n'
                  'L 50 0 \n'
                  'L 1831 4666 \n'
                  'z\n',
 'DejaVuSans-67': 'M 2906 1791 \n'
                  'Q 2906 2416 2648 2759 \n'
                  'Q 2391 3103 1925 3103 \n'
                  'Q 1463 3103 1205 2759 \n'
                  'Q 947 2416 947 1791 \n'
                  'Q 947 1169 1205 825 \n'
                  'Q 1463 481 1925 481 \n'
                  'Q 2391 481 2648 825 \n'
                  'Q 2906 1169 2906 1791 \n'
                  'z\n'
                  'M 3481 434 \n'
                  'Q 3481 -459 3084 -895 \n'
                  'Q 2688 -1331 1869 -1331 \n'
                  'Q 1566 -1331 1297 -1286 \n'
                  'Q 1028 -1241 775 -1147 \n'
                  'L 775 -588 \n'
                  'Q 1028 -725 1275 -790 \n'
                  'Q 1522 -856 1778 -856 \n'
                  'Q 2344 -856 2625 -561 \n'
                  'Q 2906 -266 2906 331 \n'
                  'L 2906 616 \n'
                  'Q 2728 306 2450 153 \n'
                  'Q 2172 0 1784 0 \n'
                  'Q 1141 0 747 490 \n'
                  'Q 353 981 353 1791 \n'
                  'Q 353 2603 747 3093 \n'
                  'Q 1141 3584 1784 3584 \n'
                  'Q 2172 3584 2450 3431 \n'
                  'Q 2728 3278 2906 2969 \n'
                  'L 2906 3500 \n'
                  'L 3481 3500 \n'
                  'L 3481 434 \n'
                  'z\n',
 'DejaVuSans-Oblique-61': 'M 3438 1997 \n'
                          'L 3047 0 \n'
                          'L 2472 0 \n'
                          'L 2578 531 \n'
                          'Q 2325 219 2001 64 \n'
                          'Q 1678 -91 1281 -91 \n'
                          'Q 834 -91 548 182 \n'
                          'Q 263 456 263 884 \n'
                          'Q 263 1497 752 1853 \n'
                          'Q 1241 2209 2100 2209 \n'
                          'L 2900 2209 \n'
                          'L 2931 2363 \n'
                          'Q 2938 2388 2941 2417 \n'
                          'Q 2944 2447 2944 2509 \n'
                          'Q 2944 2788 2717 2942 \n'
                          'Q 2491 3097 2081 3097 \n'
                          'Q 1800 3097 1504 3025 \n'
                          'Q 1209 2953 897 2809 \n'
                          'L 997 3341 \n'
                          'Q 1322 3463 1633 3523 \n'
                          'Q 1944 3584 2234 3584 \n'
                          'Q 2853 3584 3176 3315 \n'
                          'Q 3500 3047 3500 2534 \n'
                          'Q 3500 2431 3484 2292 \n'
                          'Q 3469 2153 3438 1997 \n'
                          'z\n'
                          'M 2816 1759 \n'
                          'L 2241 1759 \n'
                          'Q 1534 1759 1195 1570 \n'
                          'Q 856 1381 856 984 \n'
                          'Q 856 709 1029 553 \n'
                          'Q 1203 397 1509 397 \n'
                          'Q 1978 397 2328 733 \n'
                          'Q 2678 1069 2791 1631 \n'
                          'L 2816 1759 \n'
                          'z\n',
 'DejaVuSans-Oblique-45': 'M 1081 4666 \n'
                          'L 4031 4666 \n'
                          'L 3928 4134 \n'
                          'L 1606 4134 \n'
                          'L 1338 2753 \n'
                          'L 3566 2753 \n'
                          'L 3463 2222 \n'
                          'L 1234 2222 \n'
                          'L 909 531 \n'
                          'L 3284 531 \n'
                          'L 3181 0 \n'
                          'L 172 0 \n'
                          'L 1081 4666 \n'
                          'z\n',
 'DejaVuSans-7b': 'M 3272 -594 \n'
                  'L 3272 -1044 \n'
                  'L 3078 -1044 \n'
                  'Q 2300 -1044 2036 -812 \n'
                  'Q 1772 -581 1772 109 \n'
                  'L 1772 856 \n'
                  'Q 1772 1328 1603 1509 \n'
                  'Q 1434 1691 991 1691 \n'
                  'L 800 1691 \n'
                  'L 800 2138 \n'
                  'L 991 2138 \n'
                  'Q 1438 2138 1605 2317 \n'
                  'Q 1772 2497 1772 2963 \n'
                  'L 1772 3713 \n'
                  'Q 1772 4403 2036 4633 \n'
                  'Q 2300 4863 3078 4863 \n'
                  'L 3272 4863 \n'
                  'L 3272 4416 \n'
                  'L 3059 4416 \n'
                  'Q 2619 4416 2484 4278 \n'
                  'Q 2350 4141 2350 3700 \n'
                  'L 2350 2925 \n'
                  'Q 2350 2434 2208 2212 \n'
                  'Q 2066 1991 1722 1913 \n'
                  'Q 2069 1828 2209 1606 \n'
                  'Q 2350 1384 2350 897 \n'
                  'L 2350 122 \n'
                  'Q 2350 -319 2484 -456 \n'
                  'Q 2619 -594 3059 -594 \n'
                  'L 3272 -594 \n'
                  'z\n',
 'DejaVuSans-3a': 'M 750 794 \n'
                  'L 1409 794 \n'
                  'L 1409 0 \n'
                  'L 750 0 \n'
                  'L 750 794 \n'
                  'z\n'
                  'M 750 3309 \n'
                  'L 1409 3309 \n'
                  'L 1409 2516 \n'
                  'L 750 2516 \n'
                  'L 750 3309 \n'
                  'z\n',
 'DejaVuSans-3e': 'M 678 3150 \n'
                  'L 678 3719 \n'
                  'L 4684 2266 \n'
                  'L 4684 1747 \n'
                  'L 678 294 \n'
                  'L 678 863 \n'
                  'L 3897 2003 \n'
                  'L 678 3150 \n'
                  'z\n',
 'DejaVuSans-Oblique-6d': 'M 5747 2113 \n'
                          'L 5338 0 \n'
                          'L 4763 0 \n'
                          'L 5166 2094 \n'
                          'Q 5191 2228 5203 2325 \n'
                          'Q 5216 2422 5216 2491 \n'
                          'Q 5216 2772 5059 2928 \n'
                          'Q 4903 3084 4622 3084 \n'
                          'Q 4203 3084 3875 2770 \n'
                          'Q 3547 2456 3450 1953 \n'
                          'L 3066 0 \n'
                          'L 2491 0 \n'
                          'L 2900 2094 \n'
                          'Q 2925 2209 2937 2307 \n'
                          'Q 2950 2406 2950 2484 \n'
                          'Q 2950 2769 2794 2926 \n'
                          'Q 2638 3084 2363 3084 \n'
                          'Q 1938 3084 1609 2770 \n'
                          'Q 1281 2456 1184 1953 \n'
                          'L 800 0 \n'
                          'L 225 0 \n'
                          'L 909 3500 \n'
                          'L 1484 3500 \n'
                          'L 1375 2956 \n'
                          'Q 1609 3263 1923 3423 \n'
                          'Q 2238 3584 2597 3584 \n'
                          'Q 2978 3584 3223 3384 \n'
                          'Q 3469 3184 3519 2828 \n'
                          'Q 3781 3197 4126 3390 \n'
                          'Q 4472 3584 4856 3584 \n'
                          'Q 5306 3584 5551 3325 \n'
                          'Q 5797 3066 5797 2591 \n'
                          'Q 5797 2488 5784 2364 \n'
                          'Q 5772 2241 5747 2113 \n'
                          'z\n',
 'DejaVuSans-7d': 'M 800 -594 \n'
                  'L 1019 -594 \n'
                  'Q 1456 -594 1589 -459 \n'
                  'Q 1722 -325 1722 122 \n'
                  'L 1722 897 \n'
                  'Q 1722 1384 1862 1606 \n'
                  'Q 2003 1828 2350 1913 \n'
                  'Q 2003 1991 1862 2212 \n'
                  'Q 1722 2434 1722 2925 \n'
                  'L 1722 3700 \n'
                  'Q 1722 4144 1589 4280 \n'
                  'Q 1456 4416 1019 4416 \n'
                  'L 800 4416 \n'
                  'L 800 4863 \n'
                  'L 997 4863 \n'
                  'Q 1775 4863 2036 4633 \n'
                  'Q 2297 4403 2297 3713 \n'
                  'L 2297 2963 \n'
                  'Q 2297 2497 2465 2317 \n'
                  'Q 2634 2138 3078 2138 \n'
                  'L 3272 2138 \n'
                  'L 3272 1691 \n'
                  'L 3078 1691 \n'
                  'Q 2634 1691 2465 1509 \n'
                  'Q 2297 1328 2297 856 \n'
                  'L 2297 109 \n'
                  'Q 2297 -581 2036 -812 \n'
                  'Q 1775 -1044 997 -1044 \n'
                  'L 800 -1044 \n'
                  'L 800 -594 \n'
                  'z\n',
 'DejaVuSans-35': 'M 691 4666 \n'
                  'L 3169 4666 \n'
                  'L 3169 4134 \n'
                  'L 1269 4134 \n'
                  'L 1269 2991 \n'
                  'Q 1406 3038 1543 3061 \n'
                  'Q 1681 3084 1819 3084 \n'
                  'Q 2600 3084 3056 2656 \n'
                  'Q 3513 2228 3513 1497 \n'
                  'Q 3513 744 3044 326 \n'
                  'Q 2575 -91 1722 -91 \n'
                  'Q 1428 -91 1123 -41 \n'
                  'Q 819 9 494 109 \n'
                  'L 494 744 \n'
                  'Q 775 591 1075 516 \n'
                  'Q 1375 441 1709 441 \n'
                  'Q 2250 441 2565 725 \n'
                  'Q 2881 1009 2881 1497 \n'
                  'Q 2881 1984 2565 2268 \n'
                  'Q 2250 2553 1709 2553 \n'
                  'Q 1456 2553 1204 2497 \n'
                  'Q 953 2441 691 2322 \n'
                  'L 691 4666 \n'
                  'z\n',
 'DejaVuSans-63': 'M 3122 3366 \n'
                  'L 3122 2828 \n'
                  'Q 2878 2963 2633 3030 \n'
                  'Q 2388 3097 2138 3097 \n'
                  'Q 1578 3097 1268 2742 \n'
                  'Q 959 2388 959 1747 \n'
                  'Q 959 1106 1268 751 \n'
                  'Q 1578 397 2138 397 \n'
                  'Q 2388 397 2633 464 \n'
                  'Q 2878 531 3122 666 \n'
                  'L 3122 134 \n'
                  'Q 2881 22 2623 -34 \n'
                  'Q 2366 -91 2075 -91 \n'
                  'Q 1284 -91 818 406 \n'
                  'Q 353 903 353 1747 \n'
                  'Q 353 2603 823 3093 \n'
                  'Q 1294 3584 2113 3584 \n'
                  'Q 2378 3584 2631 3529 \n'
                  'Q 2884 3475 3122 3366 \n'
                  'z\n',
 'DejaVuSans-Oblique-63': 'M 3431 3366 \n'
                          'L 3316 2797 \n'
                          'Q 3109 2947 2876 3022 \n'
                          'Q 2644 3097 2394 3097 \n'
                          'Q 2119 3097 1870 3000 \n'
                          'Q 1622 2903 1453 2725 \n'
                          'Q 1184 2453 1037 2087 \n'
                          'Q 891 1722 891 1331 \n'
                          'Q 891 859 1127 628 \n'
                          'Q 1363 397 1844 397 \n'
                          'Q 2081 397 2348 469 \n'
                          'Q 2616 541 2906 684 \n'
                          'L 2797 116 \n'
                          'Q 2547 13 2283 -39 \n'
                          'Q 2019 -91 1741 -91 \n'
                          'Q 1044 -91 669 257 \n'
                          'Q 294 606 294 1253 \n'
                          'Q 294 1797 489 2255 \n'
                          'Q 684 2713 1069 3078 \n'
                          'Q 1331 3328 1684 3456 \n'
                          'Q 2038 3584 2456 3584 \n'
                          'Q 2700 3584 2940 3529 \n'
                          'Q 3181 3475 3431 3366 \n'
                          'z\n',
 'DejaVuSans-Oblique-3c1': 'M 1203 2875 \n'
                           'Q 1453 3194 1981 3475 \n'
                           'Q 2188 3584 2756 3584 \n'
                           'Q 3394 3584 3694 3078 \n'
                           'Q 3994 2572 3834 1747 \n'
                           'Q 3672 922 3175 415 \n'
                           'Q 2678 -91 2041 -91 \n'
                           'Q 1656 -91 1409 63 \n'
                           'Q 1163 213 1044 525 \n'
                           'L 681 -1331 \n'
                           'L 103 -1331 \n'
                           'L 697 1716 \n'
                           'Q 838 2438 1203 2875 \n'
                           'z\n'
                           'M 3238 1747 \n'
                           'Q 3359 2381 3169 2744 \n'
                           'Q 2978 3103 2522 3103 \n'
                           'Q 2066 3103 1734 2744 \n'
                           'Q 1403 2381 1281 1747 \n'
                           'Q 1156 1113 1347 750 \n'
                           'Q 1538 391 1994 391 \n'
                           'Q 2450 391 2781 750 \n'
                           'Q 3113 1113 3238 1747 \n'
                           'z\n',
 'DejaVuSans-2260': 'M 678 2906 \n'
                    'L 3091 2906 \n'
                    'L 3891 3891 \n'
                    'L 4281 3572 \n'
                    'L 3738 2906 \n'
                    'L 4684 2906 \n'
                    'L 4684 2381 \n'
                    'L 3309 2381 \n'
                    'L 2700 1631 \n'
                    'L 4684 1631 \n'
                    'L 4684 1100 \n'
                    'L 2266 1100 \n'
                    'L 1459 122 \n'
                    'L 1069 441 \n'
                    'L 1613 1100 \n'
                    'L 678 1100 \n'
                    'L 678 1631 \n'
                    'L 2047 1631 \n'
                    'L 2656 2381 \n'
                    'L 678 2381 \n'
                    'L 678 2906 \n'
                    'z\n',
 'DejaVuSans-2205': 'M 4025 4184 \n'
                    'L 4303 4528 \n'
                    'L 4634 4528 \n'
                    'L 4234 4038 \n'
                    'Q 4563 3778 4778 3397 \n'
                    'Q 5091 2841 5091 2241 \n'
                    'Q 5091 1641 4778 1086 \n'
                    'Q 4466 531 3916 234 \n'
                    'Q 3366 -63 2788 -63 \n'
                    'Q 2203 -63 1653 234 \n'
                    'Q 1478 328 1328 450 \n'
                    'L 934 -38 \n'
                    'L 606 -38 \n'
                    'L 1138 619 \n'
                    'Q 941 825 794 1088 \n'
                    'Q 484 1641 484 2241 \n'
                    'Q 484 2841 793 3395 \n'
                    'Q 1103 3950 1653 4247 \n'
                    'Q 2203 4544 2788 4544 \n'
                    'Q 3366 4544 3916 4247 \n'
                    'Q 3972 4216 4025 4184 \n'
                    'z\n'
                    'M 1400 944 \n'
                    'L 3763 3859 \n'
                    'L 3719 3884 \n'
                    'Q 3266 4128 2788 4128 \n'
                    'Q 2306 4128 1851 3883 \n'
                    'Q 1397 3638 1141 3178 \n'
                    'Q 888 2725 884 2241 \n'
                    'Q 888 1756 1141 1303 \n'
                    'Q 1253 1103 1400 944 \n'
                    'z\n'
                    'M 3975 3716 \n'
                    'L 1591 772 \n'
                    'Q 1713 675 1853 600 \n'
                    'Q 2306 353 2788 353 \n'
                    'Q 3266 353 3719 598 \n'
                    'Q 4172 844 4431 1303 \n'
                    'Q 4688 1756 4691 2241 \n'
                    'Q 4688 2725 4431 3178 \n'
                    'Q 4250 3500 3975 3716 \n'
                    'z\n',
 'DejaVuSans-Bold-3f': 'M 2216 1575 \n'
                       'L 1088 1575 \n'
                       'L 1088 1728 \n'
                       'Q 1088 1984 1191 2182 \n'
                       'Q 1294 2381 1625 2688 \n'
                       'L 1825 2869 \n'
                       'Q 2003 3031 2086 3175 \n'
                       'Q 2169 3319 2169 3463 \n'
                       'Q 2169 3681 2019 3804 \n'
                       'Q 1869 3928 1600 3928 \n'
                       'Q 1347 3928 1053 3823 \n'
                       'Q 759 3719 441 3513 \n'
                       'L 441 4494 \n'
                       'Q 819 4625 1131 4687 \n'
                       'Q 1444 4750 1734 4750 \n'
                       'Q 2497 4750 2897 4439 \n'
                       'Q 3297 4128 3297 3531 \n'
                       'Q 3297 3225 3175 2983 \n'
                       'Q 3053 2741 2759 2463 \n'
                       'L 2559 2284 \n'
                       'Q 2347 2091 2281 1973 \n'
                       'Q 2216 1856 2216 1716 \n'
                       'L 2216 1575 \n'
                       'z\n'
                       'M 1088 1113 \n'
                       'L 2216 1113 \n'
                       'L 2216 0 \n'
                       'L 1088 0 \n'
                       'L 1088 1113 \n'
                       'z\n',
 'DejaVuSans-36': 'M 2113 2584 \n'
                  'Q 1688 2584 1439 2293 \n'
                  'Q 1191 2003 1191 1497 \n'
                  'Q 1191 994 1439 701 \n'
                  'Q 1688 409 2113 409 \n'
                  'Q 2538 409 2786 701 \n'
                  'Q 3034 994 3034 1497 \n'
                  'Q 3034 2003 2786 2293 \n'
                  'Q 2538 2584 2113 2584 \n'
                  'z\n'
                  'M 3366 4563 \n'
                  'L 3366 3988 \n'
                  'Q 3128 4100 2886 4159 \n'
                  'Q 2644 4219 2406 4219 \n'
                  'Q 1781 4219 1451 3797 \n'
                  'Q 1122 3375 1075 2522 \n'
                  'Q 1259 2794 1537 2939 \n'
                  'Q 1816 3084 2150 3084 \n'
                  'Q 2853 3084 3261 2657 \n'
                  'Q 3669 2231 3669 1497 \n'
                  'Q 3669 778 3244 343 \n'
                  'Q 2819 -91 2113 -91 \n'
                  'Q 1303 -91 875 529 \n'
                  'Q 447 1150 447 2328 \n'
                  'Q 447 3434 972 4092 \n'
                  'Q 1497 4750 2381 4750 \n'
                  'Q 2619 4750 2861 4703 \n'
                  'Q 3103 4656 3366 4563 \n'
                  'z\n',
 'DejaVuSans-53': 'M 3425 4513 \n'
                  'L 3425 3897 \n'
                  'Q 3066 4069 2747 4153 \n'
                  'Q 2428 4238 2131 4238 \n'
                  'Q 1616 4238 1336 4038 \n'
                  'Q 1056 3838 1056 3469 \n'
                  'Q 1056 3159 1242 3001 \n'
                  'Q 1428 2844 1947 2747 \n'
                  'L 2328 2669 \n'
                  'Q 3034 2534 3370 2195 \n'
                  'Q 3706 1856 3706 1288 \n'
                  'Q 3706 609 3251 259 \n'
                  'Q 2797 -91 1919 -91 \n'
                  'Q 1588 -91 1214 -16 \n'
                  'Q 841 59 441 206 \n'
                  'L 441 856 \n'
                  'Q 825 641 1194 531 \n'
                  'Q 1563 422 1919 422 \n'
                  'Q 2459 422 2753 634 \n'
                  'Q 3047 847 3047 1241 \n'
                  'Q 3047 1584 2836 1778 \n'
                  'Q 2625 1972 2144 2069 \n'
                  'L 1759 2144 \n'
                  'Q 1053 2284 737 2584 \n'
                  'Q 422 2884 422 3419 \n'
                  'Q 422 4038 858 4394 \n'
                  'Q 1294 4750 2059 4750 \n'
                  'Q 2388 4750 2728 4690 \n'
                  'Q 3069 4631 3425 4513 \n'
                  'z\n',
 'DejaVuSans-Oblique-72': 'M 2853 2969 \n'
                          'Q 2766 3016 2653 3041 \n'
                          'Q 2541 3066 2413 3066 \n'
                          'Q 1953 3066 1609 2717 \n'
                          'Q 1266 2369 1153 1784 \n'
                          'L 800 0 \n'
                          'L 225 0 \n'
                          'L 909 3500 \n'
                          'L 1484 3500 \n'
                          'L 1375 2956 \n'
                          'Q 1603 3259 1920 3421 \n'
                          'Q 2238 3584 2597 3584 \n'
                          'Q 2691 3584 2781 3573 \n'
                          'Q 2872 3563 2963 3538 \n'
                          'L 2853 2969 \n'
                          'z\n',
 'DejaVuSans-2208': 'M 1072 1959 \n'
                    'Q 1094 1728 1291 1353 \n'
                    'Q 1522 919 1959 675 \n'
                    'Q 2388 438 2850 434 \n'
                    'L 5028 434 \n'
                    'L 5028 -63 \n'
                    'L 2850 -63 \n'
                    'Q 2250 -63 1695 246 \n'
                    'Q 1141 556 844 1106 \n'
                    'Q 547 1656 547 2241 \n'
                    'Q 547 2819 844 3369 \n'
                    'Q 1141 3919 1695 4231 \n'
                    'Q 2250 4544 2850 4544 \n'
                    'L 5028 4544 \n'
                    'L 5028 4047 \n'
                    'L 2850 4047 \n'
                    'Q 2388 4044 1959 3803 \n'
                    'Q 1525 3556 1291 3125 \n'
                    'Q 1091 2750 1063 2459 \n'
                    'L 5028 2459 \n'
                    'L 5028 1959 \n'
                    'L 1072 1959 \n'
                    'z\n',
 'DejaVuSans-Bold-59': 'M -63 4666 \n'
                       'L 1253 4666 \n'
                       'L 2316 3003 \n'
                       'L 3378 4666 \n'
                       'L 4697 4666 \n'
                       'L 2919 1966 \n'
                       'L 2919 0 \n'
                       'L 1716 0 \n'
                       'L 1716 1966 \n'
                       'L -63 4666 \n'
                       'z\n',
 'DejaVuSans-37': 'M 525 4666 \n'
                  'L 3525 4666 \n'
                  'L 3525 4397 \n'
                  'L 1831 0 \n'
                  'L 1172 0 \n'
                  'L 2766 4134 \n'
                  'L 525 4134 \n'
                  'L 525 4666 \n'
                  'z\n',
 'DejaVuSans-52': 'M 2841 2188 \n'
                  'Q 3044 2119 3236 1894 \n'
                  'Q 3428 1669 3622 1275 \n'
                  'L 4263 0 \n'
                  'L 3584 0 \n'
                  'L 2988 1197 \n'
                  'Q 2756 1666 2539 1819 \n'
                  'Q 2322 1972 1947 1972 \n'
                  'L 1259 1972 \n'
                  'L 1259 0 \n'
                  'L 628 0 \n'
                  'L 628 4666 \n'
                  'L 2053 4666 \n'
                  'Q 2853 4666 3247 4331 \n'
                  'Q 3641 3997 3641 3322 \n'
                  'Q 3641 2881 3436 2590 \n'
                  'Q 3231 2300 2841 2188 \n'
                  'z\n'
                  'M 1259 4147 \n'
                  'L 1259 2491 \n'
                  'L 2053 2491 \n'
                  'Q 2509 2491 2742 2702 \n'
                  'Q 2975 2913 2975 3322 \n'
                  'Q 2975 3731 2742 3939 \n'
                  'Q 2509 4147 2053 4147 \n'
                  'L 1259 4147 \n'
                  'z\n',
 'DejaVuSans-7a': 'M 353 3500 \n'
                  'L 3084 3500 \n'
                  'L 3084 2975 \n'
                  'L 922 459 \n'
                  'L 3084 459 \n'
                  'L 3084 0 \n'
                  'L 275 0 \n'
                  'L 275 525 \n'
                  'L 2438 3041 \n'
                  'L 353 3041 \n'
                  'L 353 3500 \n'
                  'z\n',
 'DejaVuSans-Bold-3b': 'M 716 1209 \n'
                       'L 1844 1209 \n'
                       'L 1844 256 \n'
                       'L 1069 -909 \n'
                       'L 403 -909 \n'
                       'L 716 256 \n'
                       'L 716 1209 \n'
                       'z\n'
                       'M 716 3500 \n'
                       'L 1844 3500 \n'
                       'L 1844 2291 \n'
                       'L 716 2291 \n'
                       'L 716 3500 \n'
                       'z\n',
 'DejaVuSans-Bold-4e': 'M 588 4666 \n'
                       'L 1931 4666 \n'
                       'L 3628 1466 \n'
                       'L 3628 4666 \n'
                       'L 4769 4666 \n'
                       'L 4769 0 \n'
                       'L 3425 0 \n'
                       'L 1728 3200 \n'
                       'L 1728 0 \n'
                       'L 588 0 \n'
                       'L 588 4666 \n'
                       'z\n',
 'DejaVuSans-Bold-38': 'M 2228 2088 \n'
                       'Q 1891 2088 1709 1903 \n'
                       'Q 1528 1719 1528 1375 \n'
                       'Q 1528 1031 1709 848 \n'
                       'Q 1891 666 2228 666 \n'
                       'Q 2563 666 2741 848 \n'
                       'Q 2919 1031 2919 1375 \n'
                       'Q 2919 1722 2741 1905 \n'
                       'Q 2563 2088 2228 2088 \n'
                       'z\n'
                       'M 1350 2484 \n'
                       'Q 925 2613 709 2878 \n'
                       'Q 494 3144 494 3541 \n'
                       'Q 494 4131 934 4440 \n'
                       'Q 1375 4750 2228 4750 \n'
                       'Q 3075 4750 3515 4442 \n'
                       'Q 3956 4134 3956 3541 \n'
                       'Q 3956 3144 3739 2878 \n'
                       'Q 3522 2613 3097 2484 \n'
                       'Q 3572 2353 3814 2058 \n'
                       'Q 4056 1763 4056 1313 \n'
                       'Q 4056 619 3595 264 \n'
                       'Q 3134 -91 2228 -91 \n'
                       'Q 1319 -91 855 264 \n'
                       'Q 391 619 391 1313 \n'
                       'Q 391 1763 633 2058 \n'
                       'Q 875 2353 1350 2484 \n'
                       'z\n'
                       'M 1631 3419 \n'
                       'Q 1631 3141 1786 2991 \n'
                       'Q 1941 2841 2228 2841 \n'
                       'Q 2509 2841 2662 2991 \n'
                       'Q 2816 3141 2816 3419 \n'
                       'Q 2816 3697 2662 3845 \n'
                       'Q 2509 3994 2228 3994 \n'
                       'Q 1941 3994 1786 3844 \n'
                       'Q 1631 3694 1631 3419 \n'
                       'z\n',
 'DejaVuSans-Bold-78': 'M 1422 1791 \n'
                       'L 159 3500 \n'
                       'L 1344 3500 \n'
                       'L 2059 2463 \n'
                       'L 2784 3500 \n'
                       'L 3969 3500 \n'
                       'L 2706 1797 \n'
                       'L 4031 0 \n'
                       'L 2847 0 \n'
                       'L 2059 1106 \n'
                       'L 1281 0 \n'
                       'L 97 0 \n'
                       'L 1422 1791 \n'
                       'z\n'}


def graphic_group(identifier, contents):
    return f'   <g id="{identifier}">\n{contents}   </g>\n'


def draw_paths():
    parts = []
    for identifier, paths in FLOW_PATHS.items():
        contents = []
        for points, style in paths:
            coordinates = "".join(point + ("\n" if point == "z" else " \n") for point in points)
            contents.append(f'    <path d="{coordinates}"{CLIP} style="{style}"/>\n')
        parts.append(graphic_group(identifier, "".join(contents)))
    return "".join(parts)


def glyph_definitions(identifiers):
    parts = ["     <defs>\n"]
    for ident in identifiers:
        outline = GLYPH_OUTLINES[ident]
        bounds = f' d="{outline}"' if outline else ""
        parts.append(f'      <path id="{ident}"{bounds} transform="scale(0.015625)"/>\n')
    parts.append("     </defs>\n")
    return "".join(parts)


def label_glyphs(text, placements):
    if isinstance(placements[0], str):
        font, offsets = placements
        positions = ["", *(f"translate({x} 0)" for x in offsets.split())]
        for char, position in zip(text, positions, strict=True):
            yield f"{font}-{ord(char):x}", position
    else:
        yield from placements


def draw_labels():
    parts = []
    for identifier, labels in LABELS.items():
        contents = []
        for text, style, placement, definitions, glyphs in labels:
            contents.append(f"    <!-- {text} -->\n")
            contents.append(f'    <g style="{style}" transform="{placement}">\n')
            if definitions:
                contents.append(glyph_definitions(definitions))
            for ident, position in label_glyphs(text, glyphs):
                transform = f' transform="{position}"' if position else ""
                contents.append(f'     <use xlink:href="#{ident}"{transform}/>\n')
            contents.append("    </g>\n")
        parts.append(graphic_group(identifier, "".join(contents)))
    return "".join(parts)


def render():
    return (SVG_HEADER + draw_paths() + draw_labels() + SVG_FOOTER).encode("utf-8")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New SVG output path.")
    args = parser.parse_args()
    with args.output.open("xb") as handle:
        handle.write(render())


if __name__ == "__main__":
    main()
