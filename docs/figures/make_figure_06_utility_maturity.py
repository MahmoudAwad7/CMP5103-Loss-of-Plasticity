"""Recreate the approved Figure 6 artwork without changing its appearance.

The upper panel rebuilds the approved illustrative contribution and utility
traces in SVG coordinates. The lower panel preserves the maturity diagram at
the illustrated threshold of 100 updates. Vector glyph outlines preserve
labels without requiring fonts or Matplotlib.
"""

from argparse import ArgumentParser
from decimal import Decimal
from pathlib import Path


AXIS_START_X = Decimal("86.4")
UPDATE_SPACING = Decimal("2.97216")
CLIP_ID = "p168f56fb69"

# Each pair gives the age index and vertical position of a rendered vertex.
# The export omitted some intermediate vertices and repeats the last vertex.
CONTRIBUTION_POINTS = (
    (0, '286.491739'), (1, '286.491739'), (2, '236.021555'), (3, '235.401234'),
    (4, '244.892792'), (5, '251.658589'), (6, '247.900426'), (7, '236.829015'),
    (8, '229.774936'), (9, '236.724688'), (10, '257.683419'), (11, '281.654419'),
    (12, '286.491739'), (13, '286.491739'), (14, '266.529243'), (15, '244.034375'),
    (16, '231.635063'), (17, '230.95863'), (18, '233.233594'), (19, '227.019418'),
    (20, '208.057322'), (21, '183.502118'), (22, '167.144819'), (23, '169.220143'),
    (24, '188.613241'), (25, '213.471217'), (26, '229.778732'), (27, '231.347169'),
    (28, '223.607755'), (29, '218.4048'), (30, '223.940674'), (31, '237.755936'),
    (32, '248.254902'), (33, '243.64591'), (34, '221.39189'), (35, '190.826592'),
    (36, '166.831089'), (37, '159.341598'), (38, '166.665071'), (39, '177.639034'),
    (40, '180.85779'), (41, '173.760173'), (42, '164.52285'), (43, '165.307355'),
    (44, '182.133381'), (45, '209.294982'), (46, '232.752773'), (47, '240.011705'),
    (48, '228.977705'), (49, '209.05327'), (50, '193.69248'), (51, '190.189898'),
    (52, '194.568055'), (53, '195.445857'), (54, '183.797444'), (56, '138.441197'),
    (57, '129.922046'), (58, '140.956326'), (59, '164.851587'), (60, '187.536778'),
    (61, '197.825321'), (62, '195.201685'), (63, '189.225826'), (64, '191.142924'),
    (65, '204.308755'), (66, '220.940934'), (67, '227.789797'), (68, '216.391812'),
    (69, '189.982299'), (70, '161.679266'), (71, '145.253718'), (72, '145.500506'),
    (73, '155.518895'), (74, '162.877365'), (75, '159.793314'), (76, '149.389848'),
    (77, '143.164828'), (78, '151.642476'), (79, '175.489007'), (80, '204.052197'),
    (81, '222.574306'), (82, '222.636544'), (83, '207.889176'), (84, '190.739841'),
    (85, '182.621421'), (86, '185.376445'), (87, '190.38588'), (88, '186.044507'),
    (89, '167.703315'), (90, '142.273008'), (91, '123.8026'), (92, '123.331062'),
    (93, '140.761349'), (94, '164.982669'), (95, '182.140458'), (96, '185.705564'),
    (97, '180.645339'), (98, '178.586283'), (99, '187.833359'), (100, '206.084202'),
    (101, '221.57811'), (102, '221.872909'), (103, '203.509019'), (104, '175.088413'),
    (105, '151.337837'), (106, '142.651669'), (107, '148.074783'), (108, '157.016358'),
    (109, '158.245584'), (110, '149.115595'), (111, '137.819801'), (112, '136.910431'),
    (113, '153.105763'), (114, '181.32361'), (115, '207.649817'), (116, '219.071326'),
    (117, '212.58515'), (118, '196.767481'), (119, '184.687026'), (120, '183.696231'),
    (121, '190.001257'), (122, '192.173412'), (123, '180.814979'), (124, '156.805179'),
    (125, '131.629766'), (126, '119.410281'), (127, '126.6748'), (129, '168.883079'),
    (130, '179.018492'), (131, '177.180632'), (132, '172.611892'), (133, '176.562618'),
    (134, '192.607852'), (135, '213.033664'), (136, '224.193862'), (137, '216.776224'),
    (138, '193.082798'), (139, '165.68911'), (140, '148.461922'), (141, '146.780515'),
    (142, '154.395944'), (143, '159.224413'), (144, '153.47549'), (145, '140.189316'),
    (146, '131.066196'), (147, '137.242412'), (148, '160.161799'), (149, '189.662255'),
    (150, '210.857688'), (151, '270.680658'), (152, '268.28055'), (153, '265.243349'),
    (154, '264.04918'), (155, '265.133556'), (156, '266.613161'), (157, '265.874572'),
    (158, '261.781469'), (159, '255.771087'), (160, '250.964879'), (161, '249.952066'),
    (162, '252.933327'), (163, '257.640188'), (164, '261.082846'), (165, '261.776809'),
    (166, '260.738887'), (167, '260.50247'), (168, '262.938324'), (169, '267.59285'),
    (170, '271.855277'), (171, '272.848111'), (172, '269.596674'), (173, '263.808566'),
    (174, '258.657524'), (175, '256.497944'), (176, '257.254305'), (177, '258.702985'),
    (178, '258.400108'), (179, '255.739216'), (180, '252.527426'), (181, '251.621191'),
    (182, '254.67147'), (184, '266.786331'), (185, '269.906177'), (186, '269.24758'),
    (187, '266.525128'), (188, '264.527134'), (189, '264.873732'), (190, '266.755425'),
    (191, '267.627832'), (192, '265.317034'), (193, '259.891198'), (194, '253.827999'),
    (195, '250.320267'), (196, '251.000621'), (197, '254.818305'), (198, '258.918201'),
    (199, '260.834328'), (200, '260.304897'), (201, '259.318297'), (202, '260.374523'),
    (203, '264.331076'), (204, '269.525955'), (205, '272.882759'), (206, '272.167111'),
    (207, '267.666711'), (208, '262.003046'), (209, '258.215878'), (210, '257.58619'),
    (211, '258.857444'), (212, '259.429706'), (213, '257.575517'), (214, '253.939143'),
    (215, '251.139891'), (216, '251.772994'), (217, '256.349262'), (218, '262.772269'),
    (219, '267.773381'), (220, '269.219708'), (221, '267.539902'), (222, '265.194803'),
    (223, '264.627276'), (224, '266.294135'), (225, '268.310874'), (226, '267.983974'),
    (227, '264.03724'), (228, '257.793657'), (229, '252.374628'), (230, '250.50684'),
    (231, '252.602987'), (232, '256.575028'), (233, '259.5073'), (234, '259.889301'),
    (235, '258.685795'), (236, '258.429994'), (237, '261.061042'), (239, '271.241756'),
    (240, '273.172334'), (241, '270.804464'), (242, '265.644578'), (243, '260.773177'),
    (244, '258.581215'), (245, '259.098986'), (246, '260.185927'), (247, '259.407368'),
    (248, '256.119822'), (249, '252.12768'), (250, '250.383572'), (250, '250.383572'),
)

UTILITY_POINTS = (
    (0, '286.491739'), (1, '286.491739'), (4, '285.075295'), (6, '284.372721'),
    (9, '282.889747'), (10, '282.637683'), (14, '282.542987'), (15, '282.157901'),
    (19, '280.130139'), (20, '279.409411'), (21, '278.450338'), (23, '276.256111'),
    (24, '275.379682'), (25, '274.760598'), (28, '273.378409'), (30, '272.339793'),
    (32, '271.756564'), (33, '271.475457'), (34, '270.974622'), (35, '270.173141'),
    (39, '266.134084'), (41, '264.366109'), (43, '262.387073'), (44, '261.584536'),
    (45, '261.061641'), (48, '260.254952'), (49, '259.742935'), (54, '256.39881'),
    (55, '255.444208'), (58, '251.909913'), (59, '251.03933'), (61, '249.878514'),
    (65, '247.716349'), (68, '246.943405'), (69, '246.373794'), (70, '245.526848'),
    (72, '243.533881'), (74, '241.855967'), (76, '240.118886'), (78, '238.274277'),
    (79, '237.646424'), (80, '237.310482'), (82, '237.017854'), (83, '236.726567'),
    (85, '235.730247'), (89, '233.625087'), (90, '232.711566'), (92, '230.539562'),
    (93, '229.64178'), (94, '228.995189'), (99, '226.740522'), (100, '226.533959'),
    (102, '226.438285'), (103, '226.208993'), (104, '225.697787'), (113, '218.996405'),
    (114, '218.619677'), (115, '218.509978'), (117, '218.456288'), (118, '218.239399'),
    (121, '217.286194'), (123, '216.672865'), (124, '216.074188'), (126, '214.271549'),
    (127, '213.395582'), (128, '212.738478'), (130, '211.96711'), (133, '210.882506'),
    (134, '210.699759'), (135, '210.723098'), (137, '210.91699'), (138, '210.738648'),
    (139, '210.288153'), (142, '208.494546'), (144, '207.456581'), (147, '205.338888'),
    (148, '204.887117'), (149, '204.734869'), (150, '204.796097'), (153, '206.6748'),
    (158, '209.517761'), (160, '210.39014'), (163, '211.671565'), (170, '215.216326'),
    (172, '216.330684'), (174, '217.223984'), (180, '219.522377'), (183, '220.596994'),
    (191, '224.183078'), (193, '224.947385'), (201, '227.365249'), (203, '228.061699'),
    (208, '230.058682'), (214, '231.669403'), (217, '232.306057'), (220, '233.32492'),
    (226, '235.276251'), (228, '235.786159'), (233, '236.696184'), (238, '237.881632'),
    (242, '239.154775'), (247, '240.157142'), (250, '240.534365'), (250, '240.534365'),
)

CONTRIBUTION_STYLE = 'fill: none; stroke: #64748b; stroke-opacity: 0.72; stroke-width: 1.1; stroke-linecap: square'

UTILITY_STYLE = 'fill: none; stroke: #397ab5; stroke-width: 2.8; stroke-linecap: square'

SVG_HEADER_AND_UTILITY_AXES = r"""<?xml version="1.0" encoding="utf-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
  "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" width="864pt" height="460.8pt" viewBox="0 0 864 460.8" xmlns="http://www.w3.org/2000/svg" version="1.1">
 <metadata>
  <rdf:RDF xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:cc="http://creativecommons.org/ns#" xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
   <cc:Work>
    <dc:type rdf:resource="http://purl.org/dc/dcmitype/StillImage"/>
    <dc:date>2026-12-01T08:18:24.151961</dc:date>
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
   <path d="M 0 460.8 
L 864 460.8 
L 864 0 
L 0 0 
z
" style="fill: #ffffff"/>
  </g>
  <g id="axes_1">
   <g id="patch_2">
    <path d="M 86.4 286.491739 
L 829.44 286.491739 
L 829.44 96.768 
L 86.4 96.768 
z
" style="fill: #ffffff"/>
   </g>
   <g id="patch_3">
    <path d="M 86.4 286.491739 
L 385.10208 286.491739 
L 385.10208 96.768 
L 86.4 96.768 
z
" clip-path="url(#p168f56fb69)" style="fill: #eaf2fa; stroke: #eaf2fa; stroke-linejoin: miter"/>
   </g>
   <g id="patch_4">
    <path d="M 385.10208 286.491739 
L 829.44 286.491739 
L 829.44 96.768 
L 385.10208 96.768 
z
" clip-path="url(#p168f56fb69)" style="fill: #e5f3eb; stroke: #e5f3eb; stroke-linejoin: miter"/>
   </g>
   <g id="matplotlib.axis_1">
    <g id="xtick_1">
     <g id="line2d_1">
      <defs>
       <path id="m000531a4b9" d="M 0 0 
L 0 3.5 
" style="stroke: #64748b; stroke-width: 0.8"/>
      </defs>
      <g>
       <use xlink:href="#m000531a4b9" x="86.4" y="286.491739" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
    </g>
    <g id="xtick_2">
     <g id="line2d_2">
      <g>
       <use xlink:href="#m000531a4b9" x="235.008" y="286.491739" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
    </g>
    <g id="xtick_3">
     <g id="line2d_3">
      <g>
       <use xlink:href="#m000531a4b9" x="383.616" y="286.491739" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
    </g>
    <g id="xtick_4">
     <g id="line2d_4">
      <g>
       <use xlink:href="#m000531a4b9" x="532.224" y="286.491739" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
    </g>
    <g id="xtick_5">
     <g id="line2d_5">
      <g>
       <use xlink:href="#m000531a4b9" x="680.832" y="286.491739" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
    </g>
    <g id="xtick_6">
     <g id="line2d_6">
      <g>
       <use xlink:href="#m000531a4b9" x="829.44" y="286.491739" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
    </g>
   </g>
   <g id="matplotlib.axis_2">
    <g id="ytick_1">
     <g id="line2d_7">
      <path d="M 86.4 286.491739 
L 829.44 286.491739 
" clip-path="url(#p168f56fb69)" style="fill: none; stroke: #d6e1eb; stroke-opacity: 0.65; stroke-width: 0.8; stroke-linecap: square"/>
     </g>
     <g id="line2d_8">
      <defs>
       <path id="mcaf3b17899" d="M 0 0 
L -3.5 0 
" style="stroke: #64748b; stroke-width: 0.8"/>
      </defs>
      <g>
       <use xlink:href="#mcaf3b17899" x="86.4" y="286.491739" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_1">
      <!-- 0.0 -->
      <g style="fill: #64748b" transform="translate(63.496875 290.290957) scale(0.1 -0.1)">
       <defs>
        <path id="DejaVuSans-30" d="M 2034 4250 
Q 1547 4250 1301 3770 
Q 1056 3291 1056 2328 
Q 1056 1369 1301 889 
Q 1547 409 2034 409 
Q 2525 409 2770 889 
Q 3016 1369 3016 2328 
Q 3016 3291 2770 3770 
Q 2525 4250 2034 4250 
z
M 2034 4750 
Q 2819 4750 3233 4129 
Q 3647 3509 3647 2328 
Q 3647 1150 3233 529 
Q 2819 -91 2034 -91 
Q 1250 -91 836 529 
Q 422 1150 422 2328 
Q 422 3509 836 4129 
Q 1250 4750 2034 4750 
z
" transform="scale(0.015625)"/>
        <path id="DejaVuSans-2e" d="M 684 794 
L 1344 794 
L 1344 0 
L 684 0 
L 684 794 
z
" transform="scale(0.015625)"/>
       </defs>
       <use xlink:href="#DejaVuSans-30"/>
       <use xlink:href="#DejaVuSans-2e" transform="translate(63.623047 0)"/>
       <use xlink:href="#DejaVuSans-30" transform="translate(95.410156 0)"/>
      </g>
     </g>
    </g>
    <g id="ytick_2">
     <g id="line2d_9">
      <path d="M 86.4 253.780749 
L 829.44 253.780749 
" clip-path="url(#p168f56fb69)" style="fill: none; stroke: #d6e1eb; stroke-opacity: 0.65; stroke-width: 0.8; stroke-linecap: square"/>
     </g>
     <g id="line2d_10">
      <g>
       <use xlink:href="#mcaf3b17899" x="86.4" y="253.780749" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_2">
      <!-- 0.2 -->
      <g style="fill: #64748b" transform="translate(63.496875 257.579968) scale(0.1 -0.1)">
       <defs>
        <path id="DejaVuSans-32" d="M 1228 531 
L 3431 531 
L 3431 0 
L 469 0 
L 469 531 
Q 828 903 1448 1529 
Q 2069 2156 2228 2338 
Q 2531 2678 2651 2914 
Q 2772 3150 2772 3378 
Q 2772 3750 2511 3984 
Q 2250 4219 1831 4219 
Q 1534 4219 1204 4116 
Q 875 4013 500 3803 
L 500 4441 
Q 881 4594 1212 4672 
Q 1544 4750 1819 4750 
Q 2544 4750 2975 4387 
Q 3406 4025 3406 3419 
Q 3406 3131 3298 2873 
Q 3191 2616 2906 2266 
Q 2828 2175 2409 1742 
Q 1991 1309 1228 531 
z
" transform="scale(0.015625)"/>
       </defs>
       <use xlink:href="#DejaVuSans-30"/>
       <use xlink:href="#DejaVuSans-2e" transform="translate(63.623047 0)"/>
       <use xlink:href="#DejaVuSans-32" transform="translate(95.410156 0)"/>
      </g>
     </g>
    </g>
    <g id="ytick_3">
     <g id="line2d_11">
      <path d="M 86.4 221.06976 
L 829.44 221.06976 
" clip-path="url(#p168f56fb69)" style="fill: none; stroke: #d6e1eb; stroke-opacity: 0.65; stroke-width: 0.8; stroke-linecap: square"/>
     </g>
     <g id="line2d_12">
      <g>
       <use xlink:href="#mcaf3b17899" x="86.4" y="221.06976" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_3">
      <!-- 0.4 -->
      <g style="fill: #64748b" transform="translate(63.496875 224.868979) scale(0.1 -0.1)">
       <defs>
        <path id="DejaVuSans-34" d="M 2419 4116 
L 825 1625 
L 2419 1625 
L 2419 4116 
z
M 2253 4666 
L 3047 4666 
L 3047 1625 
L 3713 1625 
L 3713 1100 
L 3047 1100 
L 3047 0 
L 2419 0 
L 2419 1100 
L 313 1100 
L 313 1709 
L 2253 4666 
z
" transform="scale(0.015625)"/>
       </defs>
       <use xlink:href="#DejaVuSans-30"/>
       <use xlink:href="#DejaVuSans-2e" transform="translate(63.623047 0)"/>
       <use xlink:href="#DejaVuSans-34" transform="translate(95.410156 0)"/>
      </g>
     </g>
    </g>
    <g id="ytick_4">
     <g id="line2d_13">
      <path d="M 86.4 188.35877 
L 829.44 188.35877 
" clip-path="url(#p168f56fb69)" style="fill: none; stroke: #d6e1eb; stroke-opacity: 0.65; stroke-width: 0.8; stroke-linecap: square"/>
     </g>
     <g id="line2d_14">
      <g>
       <use xlink:href="#mcaf3b17899" x="86.4" y="188.35877" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_4">
      <!-- 0.6 -->
      <g style="fill: #64748b" transform="translate(63.496875 192.157989) scale(0.1 -0.1)">
       <defs>
        <path id="DejaVuSans-36" d="M 2113 2584 
Q 1688 2584 1439 2293 
Q 1191 2003 1191 1497 
Q 1191 994 1439 701 
Q 1688 409 2113 409 
Q 2538 409 2786 701 
Q 3034 994 3034 1497 
Q 3034 2003 2786 2293 
Q 2538 2584 2113 2584 
z
M 3366 4563 
L 3366 3988 
Q 3128 4100 2886 4159 
Q 2644 4219 2406 4219 
Q 1781 4219 1451 3797 
Q 1122 3375 1075 2522 
Q 1259 2794 1537 2939 
Q 1816 3084 2150 3084 
Q 2853 3084 3261 2657 
Q 3669 2231 3669 1497 
Q 3669 778 3244 343 
Q 2819 -91 2113 -91 
Q 1303 -91 875 529 
Q 447 1150 447 2328 
Q 447 3434 972 4092 
Q 1497 4750 2381 4750 
Q 2619 4750 2861 4703 
Q 3103 4656 3366 4563 
z
" transform="scale(0.015625)"/>
       </defs>
       <use xlink:href="#DejaVuSans-30"/>
       <use xlink:href="#DejaVuSans-2e" transform="translate(63.623047 0)"/>
       <use xlink:href="#DejaVuSans-36" transform="translate(95.410156 0)"/>
      </g>
     </g>
    </g>
    <g id="ytick_5">
     <g id="line2d_15">
      <path d="M 86.4 155.647781 
L 829.44 155.647781 
" clip-path="url(#p168f56fb69)" style="fill: none; stroke: #d6e1eb; stroke-opacity: 0.65; stroke-width: 0.8; stroke-linecap: square"/>
     </g>
     <g id="line2d_16">
      <g>
       <use xlink:href="#mcaf3b17899" x="86.4" y="155.647781" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_5">
      <!-- 0.8 -->
      <g style="fill: #64748b" transform="translate(63.496875 159.447) scale(0.1 -0.1)">
       <defs>
        <path id="DejaVuSans-38" d="M 2034 2216 
Q 1584 2216 1326 1975 
Q 1069 1734 1069 1313 
Q 1069 891 1326 650 
Q 1584 409 2034 409 
Q 2484 409 2743 651 
Q 3003 894 3003 1313 
Q 3003 1734 2745 1975 
Q 2488 2216 2034 2216 
z
M 1403 2484 
Q 997 2584 770 2862 
Q 544 3141 544 3541 
Q 544 4100 942 4425 
Q 1341 4750 2034 4750 
Q 2731 4750 3128 4425 
Q 3525 4100 3525 3541 
Q 3525 3141 3298 2862 
Q 3072 2584 2669 2484 
Q 3125 2378 3379 2068 
Q 3634 1759 3634 1313 
Q 3634 634 3220 271 
Q 2806 -91 2034 -91 
Q 1263 -91 848 271 
Q 434 634 434 1313 
Q 434 1759 690 2068 
Q 947 2378 1403 2484 
z
M 1172 3481 
Q 1172 3119 1398 2916 
Q 1625 2713 2034 2713 
Q 2441 2713 2670 2916 
Q 2900 3119 2900 3481 
Q 2900 3844 2670 4047 
Q 2441 4250 2034 4250 
Q 1625 4250 1398 4047 
Q 1172 3844 1172 3481 
z
" transform="scale(0.015625)"/>
       </defs>
       <use xlink:href="#DejaVuSans-30"/>
       <use xlink:href="#DejaVuSans-2e" transform="translate(63.623047 0)"/>
       <use xlink:href="#DejaVuSans-38" transform="translate(95.410156 0)"/>
      </g>
     </g>
    </g>
    <g id="ytick_6">
     <g id="line2d_17">
      <path d="M 86.4 122.936792 
L 829.44 122.936792 
" clip-path="url(#p168f56fb69)" style="fill: none; stroke: #d6e1eb; stroke-opacity: 0.65; stroke-width: 0.8; stroke-linecap: square"/>
     </g>
     <g id="line2d_18">
      <g>
       <use xlink:href="#mcaf3b17899" x="86.4" y="122.936792" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_6">
      <!-- 1.0 -->
      <g style="fill: #64748b" transform="translate(63.496875 126.73601) scale(0.1 -0.1)">
       <defs>
        <path id="DejaVuSans-31" d="M 794 531 
L 1825 531 
L 1825 4091 
L 703 3866 
L 703 4441 
L 1819 4666 
L 2450 4666 
L 2450 531 
L 3481 531 
L 3481 0 
L 794 0 
L 794 531 
z
" transform="scale(0.015625)"/>
       </defs>
       <use xlink:href="#DejaVuSans-31"/>
       <use xlink:href="#DejaVuSans-2e" transform="translate(63.623047 0)"/>
       <use xlink:href="#DejaVuSans-30" transform="translate(95.410156 0)"/>
      </g>
     </g>
    </g>
    <g id="text_7">
     <!-- Contribution / utility (arbitrary units) -->
     <g style="fill: #243447" transform="translate(57.417187 282.900963) rotate(-90) scale(0.1 -0.1)">
      <defs>
       <path id="DejaVuSans-43" d="M 4122 4306 
L 4122 3641 
Q 3803 3938 3442 4084 
Q 3081 4231 2675 4231 
Q 1875 4231 1450 3742 
Q 1025 3253 1025 2328 
Q 1025 1406 1450 917 
Q 1875 428 2675 428 
Q 3081 428 3442 575 
Q 3803 722 4122 1019 
L 4122 359 
Q 3791 134 3420 21 
Q 3050 -91 2638 -91 
Q 1578 -91 968 557 
Q 359 1206 359 2328 
Q 359 3453 968 4101 
Q 1578 4750 2638 4750 
Q 3056 4750 3426 4639 
Q 3797 4528 4122 4306 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-6f" d="M 1959 3097 
Q 1497 3097 1228 2736 
Q 959 2375 959 1747 
Q 959 1119 1226 758 
Q 1494 397 1959 397 
Q 2419 397 2687 759 
Q 2956 1122 2956 1747 
Q 2956 2369 2687 2733 
Q 2419 3097 1959 3097 
z
M 1959 3584 
Q 2709 3584 3137 3096 
Q 3566 2609 3566 1747 
Q 3566 888 3137 398 
Q 2709 -91 1959 -91 
Q 1206 -91 779 398 
Q 353 888 353 1747 
Q 353 2609 779 3096 
Q 1206 3584 1959 3584 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-6e" d="M 3513 2113 
L 3513 0 
L 2938 0 
L 2938 2094 
Q 2938 2591 2744 2837 
Q 2550 3084 2163 3084 
Q 1697 3084 1428 2787 
Q 1159 2491 1159 1978 
L 1159 0 
L 581 0 
L 581 3500 
L 1159 3500 
L 1159 2956 
Q 1366 3272 1645 3428 
Q 1925 3584 2291 3584 
Q 2894 3584 3203 3211 
Q 3513 2838 3513 2113 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-74" d="M 1172 4494 
L 1172 3500 
L 2356 3500 
L 2356 3053 
L 1172 3053 
L 1172 1153 
Q 1172 725 1289 603 
Q 1406 481 1766 481 
L 2356 481 
L 2356 0 
L 1766 0 
Q 1100 0 847 248 
Q 594 497 594 1153 
L 594 3053 
L 172 3053 
L 172 3500 
L 594 3500 
L 594 4494 
L 1172 4494 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-72" d="M 2631 2963 
Q 2534 3019 2420 3045 
Q 2306 3072 2169 3072 
Q 1681 3072 1420 2755 
Q 1159 2438 1159 1844 
L 1159 0 
L 581 0 
L 581 3500 
L 1159 3500 
L 1159 2956 
Q 1341 3275 1631 3429 
Q 1922 3584 2338 3584 
Q 2397 3584 2469 3576 
Q 2541 3569 2628 3553 
L 2631 2963 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-69" d="M 603 3500 
L 1178 3500 
L 1178 0 
L 603 0 
L 603 3500 
z
M 603 4863 
L 1178 4863 
L 1178 4134 
L 603 4134 
L 603 4863 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-62" d="M 3116 1747 
Q 3116 2381 2855 2742 
Q 2594 3103 2138 3103 
Q 1681 3103 1420 2742 
Q 1159 2381 1159 1747 
Q 1159 1113 1420 752 
Q 1681 391 2138 391 
Q 2594 391 2855 752 
Q 3116 1113 3116 1747 
z
M 1159 2969 
Q 1341 3281 1617 3432 
Q 1894 3584 2278 3584 
Q 2916 3584 3314 3078 
Q 3713 2572 3713 1747 
Q 3713 922 3314 415 
Q 2916 -91 2278 -91 
Q 1894 -91 1617 61 
Q 1341 213 1159 525 
L 1159 0 
L 581 0 
L 581 4863 
L 1159 4863 
L 1159 2969 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-75" d="M 544 1381 
L 544 3500 
L 1119 3500 
L 1119 1403 
Q 1119 906 1312 657 
Q 1506 409 1894 409 
Q 2359 409 2629 706 
Q 2900 1003 2900 1516 
L 2900 3500 
L 3475 3500 
L 3475 0 
L 2900 0 
L 2900 538 
Q 2691 219 2414 64 
Q 2138 -91 1772 -91 
Q 1169 -91 856 284 
Q 544 659 544 1381 
z
M 1991 3584 
L 1991 3584 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-20" transform="scale(0.015625)"/>
       <path id="DejaVuSans-2f" d="M 1625 4666 
L 2156 4666 
L 531 -594 
L 0 -594 
L 1625 4666 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-6c" d="M 603 4863 
L 1178 4863 
L 1178 0 
L 603 0 
L 603 4863 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-79" d="M 2059 -325 
Q 1816 -950 1584 -1140 
Q 1353 -1331 966 -1331 
L 506 -1331 
L 506 -850 
L 844 -850 
Q 1081 -850 1212 -737 
Q 1344 -625 1503 -206 
L 1606 56 
L 191 3500 
L 800 3500 
L 1894 763 
L 2988 3500 
L 3597 3500 
L 2059 -325 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-28" d="M 1984 4856 
Q 1566 4138 1362 3434 
Q 1159 2731 1159 2009 
Q 1159 1288 1364 580 
Q 1569 -128 1984 -844 
L 1484 -844 
Q 1016 -109 783 600 
Q 550 1309 550 2009 
Q 550 2706 781 3412 
Q 1013 4119 1484 4856 
L 1984 4856 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-61" d="M 2194 1759 
Q 1497 1759 1228 1600 
Q 959 1441 959 1056 
Q 959 750 1161 570 
Q 1363 391 1709 391 
Q 2188 391 2477 730 
Q 2766 1069 2766 1631 
L 2766 1759 
L 2194 1759 
z
M 3341 1997 
L 3341 0 
L 2766 0 
L 2766 531 
Q 2569 213 2275 61 
Q 1981 -91 1556 -91 
Q 1019 -91 701 211 
Q 384 513 384 1019 
Q 384 1609 779 1909 
Q 1175 2209 1959 2209 
L 2766 2209 
L 2766 2266 
Q 2766 2663 2505 2880 
Q 2244 3097 1772 3097 
Q 1472 3097 1187 3025 
Q 903 2953 641 2809 
L 641 3341 
Q 956 3463 1253 3523 
Q 1550 3584 1831 3584 
Q 2591 3584 2966 3190 
Q 3341 2797 3341 1997 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-73" d="M 2834 3397 
L 2834 2853 
Q 2591 2978 2328 3040 
Q 2066 3103 1784 3103 
Q 1356 3103 1142 2972 
Q 928 2841 928 2578 
Q 928 2378 1081 2264 
Q 1234 2150 1697 2047 
L 1894 2003 
Q 2506 1872 2764 1633 
Q 3022 1394 3022 966 
Q 3022 478 2636 193 
Q 2250 -91 1575 -91 
Q 1294 -91 989 -36 
Q 684 19 347 128 
L 347 722 
Q 666 556 975 473 
Q 1284 391 1588 391 
Q 1994 391 2212 530 
Q 2431 669 2431 922 
Q 2431 1156 2273 1281 
Q 2116 1406 1581 1522 
L 1381 1569 
Q 847 1681 609 1914 
Q 372 2147 372 2553 
Q 372 3047 722 3315 
Q 1072 3584 1716 3584 
Q 2034 3584 2315 3537 
Q 2597 3491 2834 3397 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-29" d="M 513 4856 
L 1013 4856 
Q 1481 4119 1714 3412 
Q 1947 2706 1947 2009 
Q 1947 1309 1714 600 
Q 1481 -109 1013 -844 
L 513 -844 
Q 928 -128 1133 580 
Q 1338 1288 1338 2009 
Q 1338 2731 1133 3434 
Q 928 4138 513 4856 
z
" transform="scale(0.015625)"/>
      </defs>
      <use xlink:href="#DejaVuSans-43"/>
      <use xlink:href="#DejaVuSans-6f" transform="translate(69.824219 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(131.005859 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(194.384766 0)"/>
      <use xlink:href="#DejaVuSans-72" transform="translate(233.59375 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(274.707031 0)"/>
      <use xlink:href="#DejaVuSans-62" transform="translate(302.490234 0)"/>
      <use xlink:href="#DejaVuSans-75" transform="translate(365.966797 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(429.345703 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(468.554688 0)"/>
      <use xlink:href="#DejaVuSans-6f" transform="translate(496.337891 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(557.519531 0)"/>
      <use xlink:href="#DejaVuSans-20" transform="translate(620.898438 0)"/>
      <use xlink:href="#DejaVuSans-2f" transform="translate(652.685547 0)"/>
      <use xlink:href="#DejaVuSans-20" transform="translate(686.376953 0)"/>
      <use xlink:href="#DejaVuSans-75" transform="translate(718.164062 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(781.542969 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(820.751953 0)"/>
      <use xlink:href="#DejaVuSans-6c" transform="translate(848.535156 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(876.318359 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(904.101562 0)"/>
      <use xlink:href="#DejaVuSans-79" transform="translate(943.310547 0)"/>
      <use xlink:href="#DejaVuSans-20" transform="translate(1002.490234 0)"/>
      <use xlink:href="#DejaVuSans-28" transform="translate(1034.277344 0)"/>
      <use xlink:href="#DejaVuSans-61" transform="translate(1073.291016 0)"/>
      <use xlink:href="#DejaVuSans-72" transform="translate(1134.570312 0)"/>
      <use xlink:href="#DejaVuSans-62" transform="translate(1175.683594 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(1239.160156 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(1266.943359 0)"/>
      <use xlink:href="#DejaVuSans-72" transform="translate(1306.152344 0)"/>
      <use xlink:href="#DejaVuSans-61" transform="translate(1347.265625 0)"/>
      <use xlink:href="#DejaVuSans-72" transform="translate(1408.544922 0)"/>
      <use xlink:href="#DejaVuSans-79" transform="translate(1449.658203 0)"/>
      <use xlink:href="#DejaVuSans-20" transform="translate(1508.837891 0)"/>
      <use xlink:href="#DejaVuSans-75" transform="translate(1540.625 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(1604.003906 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(1667.382812 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(1695.166016 0)"/>
      <use xlink:href="#DejaVuSans-73" transform="translate(1734.375 0)"/>
      <use xlink:href="#DejaVuSans-29" transform="translate(1786.474609 0)"/>
     </g>
    </g>
   </g>
   <g id="line2d_19">
    <path d="M 385.10208 286.491739 
L 385.10208 96.768 
" clip-path="url(#p168f56fb69)" style="fill: none; stroke-dasharray: 4.44,1.92; stroke-dashoffset: 0; stroke: #64748b; stroke-width: 1.2"/>
   </g>
"""

UTILITY_PANEL_ANNOTATIONS = r"""   <g id="patch_5">
    <path d="M 86.4 286.491739 
L 86.4 96.768 
" style="fill: none; stroke: #d6e1eb; stroke-width: 0.8; stroke-linejoin: miter; stroke-linecap: square"/>
   </g>
   <g id="patch_6">
    <path d="M 86.4 286.491739 
L 829.44 286.491739 
" style="fill: none; stroke: #d6e1eb; stroke-width: 0.8; stroke-linejoin: miter; stroke-linecap: square"/>
   </g>
   <g id="patch_7">
    <path d="M 659.729103 163.303897 
Q 652.685361 192.124067 645.907057 219.858169 
" style="fill: none; stroke: #397ab5; stroke-linecap: round"/>
    <path d="M 648.799534 216.447366 
L 645.907057 219.858169 
L 644.913901 215.497705 
" style="fill: none; stroke: #397ab5; stroke-linecap: round"/>
   </g>
   <g id="text_8">
    <!-- Contribution decreases; -->
    <g style="fill: #173a63" transform="translate(603.55584 146.085518) scale(0.1 -0.1)">
     <defs>
      <path id="DejaVuSans-64" d="M 2906 2969 
L 2906 4863 
L 3481 4863 
L 3481 0 
L 2906 0 
L 2906 525 
Q 2725 213 2448 61 
Q 2172 -91 1784 -91 
Q 1150 -91 751 415 
Q 353 922 353 1747 
Q 353 2572 751 3078 
Q 1150 3584 1784 3584 
Q 2172 3584 2448 3432 
Q 2725 3281 2906 2969 
z
M 947 1747 
Q 947 1113 1208 752 
Q 1469 391 1925 391 
Q 2381 391 2643 752 
Q 2906 1113 2906 1747 
Q 2906 2381 2643 2742 
Q 2381 3103 1925 3103 
Q 1469 3103 1208 2742 
Q 947 2381 947 1747 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-65" d="M 3597 1894 
L 3597 1613 
L 953 1613 
Q 991 1019 1311 708 
Q 1631 397 2203 397 
Q 2534 397 2845 478 
Q 3156 559 3463 722 
L 3463 178 
Q 3153 47 2828 -22 
Q 2503 -91 2169 -91 
Q 1331 -91 842 396 
Q 353 884 353 1716 
Q 353 2575 817 3079 
Q 1281 3584 2069 3584 
Q 2775 3584 3186 3129 
Q 3597 2675 3597 1894 
z
M 3022 2063 
Q 3016 2534 2758 2815 
Q 2500 3097 2075 3097 
Q 1594 3097 1305 2825 
Q 1016 2553 972 2059 
L 3022 2063 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-63" d="M 3122 3366 
L 3122 2828 
Q 2878 2963 2633 3030 
Q 2388 3097 2138 3097 
Q 1578 3097 1268 2742 
Q 959 2388 959 1747 
Q 959 1106 1268 751 
Q 1578 397 2138 397 
Q 2388 397 2633 464 
Q 2878 531 3122 666 
L 3122 134 
Q 2881 22 2623 -34 
Q 2366 -91 2075 -91 
Q 1284 -91 818 406 
Q 353 903 353 1747 
Q 353 2603 823 3093 
Q 1294 3584 2113 3584 
Q 2378 3584 2631 3529 
Q 2884 3475 3122 3366 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-3b" d="M 750 3309 
L 1409 3309 
L 1409 2516 
L 750 2516 
L 750 3309 
z
M 750 794 
L 1409 794 
L 1409 256 
L 897 -744 
L 494 -744 
L 750 256 
L 750 794 
z
" transform="scale(0.015625)"/>
     </defs>
     <use xlink:href="#DejaVuSans-43"/>
     <use xlink:href="#DejaVuSans-6f" transform="translate(69.824219 0)"/>
     <use xlink:href="#DejaVuSans-6e" transform="translate(131.005859 0)"/>
     <use xlink:href="#DejaVuSans-74" transform="translate(194.384766 0)"/>
     <use xlink:href="#DejaVuSans-72" transform="translate(233.59375 0)"/>
     <use xlink:href="#DejaVuSans-69" transform="translate(274.707031 0)"/>
     <use xlink:href="#DejaVuSans-62" transform="translate(302.490234 0)"/>
     <use xlink:href="#DejaVuSans-75" transform="translate(365.966797 0)"/>
     <use xlink:href="#DejaVuSans-74" transform="translate(429.345703 0)"/>
     <use xlink:href="#DejaVuSans-69" transform="translate(468.554688 0)"/>
     <use xlink:href="#DejaVuSans-6f" transform="translate(496.337891 0)"/>
     <use xlink:href="#DejaVuSans-6e" transform="translate(557.519531 0)"/>
     <use xlink:href="#DejaVuSans-20" transform="translate(620.898438 0)"/>
     <use xlink:href="#DejaVuSans-64" transform="translate(652.685547 0)"/>
     <use xlink:href="#DejaVuSans-65" transform="translate(716.162109 0)"/>
     <use xlink:href="#DejaVuSans-63" transform="translate(777.685547 0)"/>
     <use xlink:href="#DejaVuSans-72" transform="translate(832.666016 0)"/>
     <use xlink:href="#DejaVuSans-65" transform="translate(871.529297 0)"/>
     <use xlink:href="#DejaVuSans-61" transform="translate(933.052734 0)"/>
     <use xlink:href="#DejaVuSans-73" transform="translate(994.332031 0)"/>
     <use xlink:href="#DejaVuSans-65" transform="translate(1046.431641 0)"/>
     <use xlink:href="#DejaVuSans-73" transform="translate(1107.955078 0)"/>
     <use xlink:href="#DejaVuSans-3b" transform="translate(1160.054688 0)"/>
    </g>
    <!-- utility falls gradually -->
    <g style="fill: #173a63" transform="translate(603.55584 157.28333) scale(0.1 -0.1)">
     <defs>
      <path id="DejaVuSans-66" d="M 2375 4863 
L 2375 4384 
L 1825 4384 
Q 1516 4384 1395 4259 
Q 1275 4134 1275 3809 
L 1275 3500 
L 2222 3500 
L 2222 3053 
L 1275 3053 
L 1275 0 
L 697 0 
L 697 3053 
L 147 3053 
L 147 3500 
L 697 3500 
L 697 3744 
Q 697 4328 969 4595 
Q 1241 4863 1831 4863 
L 2375 4863 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-67" d="M 2906 1791 
Q 2906 2416 2648 2759 
Q 2391 3103 1925 3103 
Q 1463 3103 1205 2759 
Q 947 2416 947 1791 
Q 947 1169 1205 825 
Q 1463 481 1925 481 
Q 2391 481 2648 825 
Q 2906 1169 2906 1791 
z
M 3481 434 
Q 3481 -459 3084 -895 
Q 2688 -1331 1869 -1331 
Q 1566 -1331 1297 -1286 
Q 1028 -1241 775 -1147 
L 775 -588 
Q 1028 -725 1275 -790 
Q 1522 -856 1778 -856 
Q 2344 -856 2625 -561 
Q 2906 -266 2906 331 
L 2906 616 
Q 2728 306 2450 153 
Q 2172 0 1784 0 
Q 1141 0 747 490 
Q 353 981 353 1791 
Q 353 2603 747 3093 
Q 1141 3584 1784 3584 
Q 2172 3584 2450 3431 
Q 2728 3278 2906 2969 
L 2906 3500 
L 3481 3500 
L 3481 434 
z
" transform="scale(0.015625)"/>
     </defs>
     <use xlink:href="#DejaVuSans-75"/>
     <use xlink:href="#DejaVuSans-74" transform="translate(63.378906 0)"/>
     <use xlink:href="#DejaVuSans-69" transform="translate(102.587891 0)"/>
     <use xlink:href="#DejaVuSans-6c" transform="translate(130.371094 0)"/>
     <use xlink:href="#DejaVuSans-69" transform="translate(158.154297 0)"/>
     <use xlink:href="#DejaVuSans-74" transform="translate(185.9375 0)"/>
     <use xlink:href="#DejaVuSans-79" transform="translate(225.146484 0)"/>
     <use xlink:href="#DejaVuSans-20" transform="translate(284.326172 0)"/>
     <use xlink:href="#DejaVuSans-66" transform="translate(316.113281 0)"/>
     <use xlink:href="#DejaVuSans-61" transform="translate(351.318359 0)"/>
     <use xlink:href="#DejaVuSans-6c" transform="translate(412.597656 0)"/>
     <use xlink:href="#DejaVuSans-6c" transform="translate(440.380859 0)"/>
     <use xlink:href="#DejaVuSans-73" transform="translate(468.164062 0)"/>
     <use xlink:href="#DejaVuSans-20" transform="translate(520.263672 0)"/>
     <use xlink:href="#DejaVuSans-67" transform="translate(552.050781 0)"/>
     <use xlink:href="#DejaVuSans-72" transform="translate(615.527344 0)"/>
     <use xlink:href="#DejaVuSans-61" transform="translate(656.640625 0)"/>
     <use xlink:href="#DejaVuSans-64" transform="translate(717.919922 0)"/>
     <use xlink:href="#DejaVuSans-75" transform="translate(781.396484 0)"/>
     <use xlink:href="#DejaVuSans-61" transform="translate(844.775391 0)"/>
     <use xlink:href="#DejaVuSans-6c" transform="translate(906.054688 0)"/>
     <use xlink:href="#DejaVuSans-6c" transform="translate(933.837891 0)"/>
     <use xlink:href="#DejaVuSans-79" transform="translate(961.621094 0)"/>
    </g>
   </g>
   <g id="text_9">
    <!-- A. Utility follows sustained changes rather than individual fluctuations -->
    <g style="fill: #173a63" transform="translate(86.4 84.768) scale(0.12 -0.12)">
     <defs>
      <path id="DejaVuSans-Bold-41" d="M 3419 850 
L 1538 850 
L 1241 0 
L 31 0 
L 1759 4666 
L 3194 4666 
L 4922 0 
L 3713 0 
L 3419 850 
z
M 1838 1716 
L 3116 1716 
L 2478 3572 
L 1838 1716 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-2e" d="M 653 1209 
L 1778 1209 
L 1778 0 
L 653 0 
L 653 1209 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-20" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-55" d="M 588 4666 
L 1791 4666 
L 1791 1869 
Q 1791 1291 1980 1042 
Q 2169 794 2597 794 
Q 3028 794 3217 1042 
Q 3406 1291 3406 1869 
L 3406 4666 
L 4609 4666 
L 4609 1869 
Q 4609 878 4112 393 
Q 3616 -91 2597 -91 
Q 1581 -91 1084 393 
Q 588 878 588 1869 
L 588 4666 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-74" d="M 1759 4494 
L 1759 3500 
L 2913 3500 
L 2913 2700 
L 1759 2700 
L 1759 1216 
Q 1759 972 1856 886 
Q 1953 800 2241 800 
L 2816 800 
L 2816 0 
L 1856 0 
Q 1194 0 917 276 
Q 641 553 641 1216 
L 641 2700 
L 84 2700 
L 84 3500 
L 641 3500 
L 641 4494 
L 1759 4494 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-69" d="M 538 3500 
L 1656 3500 
L 1656 0 
L 538 0 
L 538 3500 
z
M 538 4863 
L 1656 4863 
L 1656 3950 
L 538 3950 
L 538 4863 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-6c" d="M 538 4863 
L 1656 4863 
L 1656 0 
L 538 0 
L 538 4863 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-79" d="M 78 3500 
L 1197 3500 
L 2138 1125 
L 2938 3500 
L 4056 3500 
L 2584 -331 
Q 2363 -916 2067 -1148 
Q 1772 -1381 1288 -1381 
L 641 -1381 
L 641 -647 
L 991 -647 
Q 1275 -647 1404 -556 
Q 1534 -466 1606 -231 
L 1638 -134 
L 78 3500 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-66" d="M 2841 4863 
L 2841 4128 
L 2222 4128 
Q 1984 4128 1890 4042 
Q 1797 3956 1797 3744 
L 1797 3500 
L 2753 3500 
L 2753 2700 
L 1797 2700 
L 1797 0 
L 678 0 
L 678 2700 
L 122 2700 
L 122 3500 
L 678 3500 
L 678 3744 
Q 678 4316 997 4589 
Q 1316 4863 1984 4863 
L 2841 4863 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-6f" d="M 2203 2784 
Q 1831 2784 1636 2517 
Q 1441 2250 1441 1747 
Q 1441 1244 1636 976 
Q 1831 709 2203 709 
Q 2569 709 2762 976 
Q 2956 1244 2956 1747 
Q 2956 2250 2762 2517 
Q 2569 2784 2203 2784 
z
M 2203 3584 
Q 3106 3584 3614 3096 
Q 4122 2609 4122 1747 
Q 4122 884 3614 396 
Q 3106 -91 2203 -91 
Q 1297 -91 786 396 
Q 275 884 275 1747 
Q 275 2609 786 3096 
Q 1297 3584 2203 3584 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-77" d="M 225 3500 
L 1313 3500 
L 1900 1088 
L 2491 3500 
L 3425 3500 
L 4013 1113 
L 4603 3500 
L 5691 3500 
L 4769 0 
L 3547 0 
L 2956 2406 
L 2369 0 
L 1147 0 
L 225 3500 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-73" d="M 3272 3391 
L 3272 2541 
Q 2913 2691 2578 2766 
Q 2244 2841 1947 2841 
Q 1628 2841 1473 2761 
Q 1319 2681 1319 2516 
Q 1319 2381 1436 2309 
Q 1553 2238 1856 2203 
L 2053 2175 
Q 2913 2066 3209 1816 
Q 3506 1566 3506 1031 
Q 3506 472 3093 190 
Q 2681 -91 1863 -91 
Q 1516 -91 1145 -36 
Q 775 19 384 128 
L 384 978 
Q 719 816 1070 734 
Q 1422 653 1784 653 
Q 2113 653 2278 743 
Q 2444 834 2444 1013 
Q 2444 1163 2330 1236 
Q 2216 1309 1875 1350 
L 1678 1375 
Q 931 1469 631 1722 
Q 331 1975 331 2491 
Q 331 3047 712 3315 
Q 1094 3584 1881 3584 
Q 2191 3584 2531 3537 
Q 2872 3491 3272 3391 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-75" d="M 500 1363 
L 500 3500 
L 1625 3500 
L 1625 3150 
Q 1625 2866 1622 2436 
Q 1619 2006 1619 1863 
Q 1619 1441 1641 1255 
Q 1663 1069 1716 984 
Q 1784 875 1895 815 
Q 2006 756 2150 756 
Q 2500 756 2700 1025 
Q 2900 1294 2900 1772 
L 2900 3500 
L 4019 3500 
L 4019 0 
L 2900 0 
L 2900 506 
Q 2647 200 2364 54 
Q 2081 -91 1741 -91 
Q 1134 -91 817 281 
Q 500 653 500 1363 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-61" d="M 2106 1575 
Q 1756 1575 1579 1456 
Q 1403 1338 1403 1106 
Q 1403 894 1545 773 
Q 1688 653 1941 653 
Q 2256 653 2472 879 
Q 2688 1106 2688 1447 
L 2688 1575 
L 2106 1575 
z
M 3816 1997 
L 3816 0 
L 2688 0 
L 2688 519 
Q 2463 200 2181 54 
Q 1900 -91 1497 -91 
Q 953 -91 614 226 
Q 275 544 275 1050 
Q 275 1666 698 1953 
Q 1122 2241 2028 2241 
L 2688 2241 
L 2688 2328 
Q 2688 2594 2478 2717 
Q 2269 2841 1825 2841 
Q 1466 2841 1156 2769 
Q 847 2697 581 2553 
L 581 3406 
Q 941 3494 1303 3539 
Q 1666 3584 2028 3584 
Q 2975 3584 3395 3211 
Q 3816 2838 3816 1997 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-6e" d="M 4056 2131 
L 4056 0 
L 2931 0 
L 2931 347 
L 2931 1631 
Q 2931 2084 2911 2256 
Q 2891 2428 2841 2509 
Q 2775 2619 2662 2680 
Q 2550 2741 2406 2741 
Q 2056 2741 1856 2470 
Q 1656 2200 1656 1722 
L 1656 0 
L 538 0 
L 538 3500 
L 1656 3500 
L 1656 2988 
Q 1909 3294 2193 3439 
Q 2478 3584 2822 3584 
Q 3428 3584 3742 3212 
Q 4056 2841 4056 2131 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-65" d="M 4031 1759 
L 4031 1441 
L 1416 1441 
Q 1456 1047 1700 850 
Q 1944 653 2381 653 
Q 2734 653 3104 758 
Q 3475 863 3866 1075 
L 3866 213 
Q 3469 63 3072 -14 
Q 2675 -91 2278 -91 
Q 1328 -91 801 392 
Q 275 875 275 1747 
Q 275 2603 792 3093 
Q 1309 3584 2216 3584 
Q 3041 3584 3536 3087 
Q 4031 2591 4031 1759 
z
M 2881 2131 
Q 2881 2450 2695 2645 
Q 2509 2841 2209 2841 
Q 1884 2841 1681 2658 
Q 1478 2475 1428 2131 
L 2881 2131 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-64" d="M 2919 2988 
L 2919 4863 
L 4044 4863 
L 4044 0 
L 2919 0 
L 2919 506 
Q 2688 197 2409 53 
Q 2131 -91 1766 -91 
Q 1119 -91 703 423 
Q 288 938 288 1747 
Q 288 2556 703 3070 
Q 1119 3584 1766 3584 
Q 2128 3584 2408 3439 
Q 2688 3294 2919 2988 
z
M 2181 722 
Q 2541 722 2730 984 
Q 2919 1247 2919 1747 
Q 2919 2247 2730 2509 
Q 2541 2772 2181 2772 
Q 1825 2772 1636 2509 
Q 1447 2247 1447 1747 
Q 1447 1247 1636 984 
Q 1825 722 2181 722 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-63" d="M 3366 3391 
L 3366 2478 
Q 3138 2634 2908 2709 
Q 2678 2784 2431 2784 
Q 1963 2784 1702 2511 
Q 1441 2238 1441 1747 
Q 1441 1256 1702 982 
Q 1963 709 2431 709 
Q 2694 709 2930 787 
Q 3166 866 3366 1019 
L 3366 103 
Q 3103 6 2833 -42 
Q 2563 -91 2291 -91 
Q 1344 -91 809 395 
Q 275 881 275 1747 
Q 275 2613 809 3098 
Q 1344 3584 2291 3584 
Q 2566 3584 2833 3536 
Q 3100 3488 3366 3391 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-68" d="M 4056 2131 
L 4056 0 
L 2931 0 
L 2931 347 
L 2931 1625 
Q 2931 2084 2911 2256 
Q 2891 2428 2841 2509 
Q 2775 2619 2662 2680 
Q 2550 2741 2406 2741 
Q 2056 2741 1856 2470 
Q 1656 2200 1656 1722 
L 1656 0 
L 538 0 
L 538 4863 
L 1656 4863 
L 1656 2988 
Q 1909 3294 2193 3439 
Q 2478 3584 2822 3584 
Q 3428 3584 3742 3212 
Q 4056 2841 4056 2131 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-67" d="M 2919 594 
Q 2688 288 2409 144 
Q 2131 0 1766 0 
Q 1125 0 706 504 
Q 288 1009 288 1791 
Q 288 2575 706 3076 
Q 1125 3578 1766 3578 
Q 2131 3578 2409 3434 
Q 2688 3291 2919 2981 
L 2919 3500 
L 4044 3500 
L 4044 353 
Q 4044 -491 3511 -936 
Q 2978 -1381 1966 -1381 
Q 1638 -1381 1331 -1331 
Q 1025 -1281 716 -1178 
L 716 -306 
Q 1009 -475 1290 -558 
Q 1572 -641 1856 -641 
Q 2406 -641 2662 -400 
Q 2919 -159 2919 353 
L 2919 594 
z
M 2181 2772 
Q 1834 2772 1640 2515 
Q 1447 2259 1447 1791 
Q 1447 1309 1634 1061 
Q 1822 813 2181 813 
Q 2531 813 2725 1069 
Q 2919 1325 2919 1791 
Q 2919 2259 2725 2515 
Q 2531 2772 2181 2772 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-72" d="M 3138 2547 
Q 2991 2616 2845 2648 
Q 2700 2681 2553 2681 
Q 2122 2681 1889 2404 
Q 1656 2128 1656 1613 
L 1656 0 
L 538 0 
L 538 3500 
L 1656 3500 
L 1656 2925 
Q 1872 3269 2151 3426 
Q 2431 3584 2822 3584 
Q 2878 3584 2943 3579 
Q 3009 3575 3134 3559 
L 3138 2547 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-76" d="M 97 3500 
L 1216 3500 
L 2088 1081 
L 2956 3500 
L 4078 3500 
L 2700 0 
L 1472 0 
L 97 3500 
z
" transform="scale(0.015625)"/>
     </defs>
     <use xlink:href="#DejaVuSans-Bold-41"/>
     <use xlink:href="#DejaVuSans-Bold-2e" transform="translate(79.267578 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(117.255859 0)"/>
     <use xlink:href="#DejaVuSans-Bold-55" transform="translate(152.070312 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(233.271484 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(281.074219 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(315.351562 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(349.628906 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(383.90625 0)"/>
     <use xlink:href="#DejaVuSans-Bold-79" transform="translate(431.708984 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(496.894531 0)"/>
     <use xlink:href="#DejaVuSans-Bold-66" transform="translate(531.708984 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6f" transform="translate(575.214844 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(643.916016 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(678.193359 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6f" transform="translate(712.470703 0)"/>
     <use xlink:href="#DejaVuSans-Bold-77" transform="translate(781.171875 0)"/>
     <use xlink:href="#DejaVuSans-Bold-73" transform="translate(873.554688 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(933.076172 0)"/>
     <use xlink:href="#DejaVuSans-Bold-73" transform="translate(967.890625 0)"/>
     <use xlink:href="#DejaVuSans-Bold-75" transform="translate(1027.412109 0)"/>
     <use xlink:href="#DejaVuSans-Bold-73" transform="translate(1098.603516 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(1158.125 0)"/>
     <use xlink:href="#DejaVuSans-Bold-61" transform="translate(1205.927734 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(1273.408203 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(1307.685547 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(1378.876953 0)"/>
     <use xlink:href="#DejaVuSans-Bold-64" transform="translate(1446.699219 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(1518.28125 0)"/>
     <use xlink:href="#DejaVuSans-Bold-63" transform="translate(1553.095703 0)"/>
     <use xlink:href="#DejaVuSans-Bold-68" transform="translate(1612.373047 0)"/>
     <use xlink:href="#DejaVuSans-Bold-61" transform="translate(1683.564453 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(1751.044922 0)"/>
     <use xlink:href="#DejaVuSans-Bold-67" transform="translate(1822.236328 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(1893.818359 0)"/>
     <use xlink:href="#DejaVuSans-Bold-73" transform="translate(1961.640625 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(2021.162109 0)"/>
     <use xlink:href="#DejaVuSans-Bold-72" transform="translate(2055.976562 0)"/>
     <use xlink:href="#DejaVuSans-Bold-61" transform="translate(2105.292969 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(2172.773438 0)"/>
     <use xlink:href="#DejaVuSans-Bold-68" transform="translate(2220.576172 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(2291.767578 0)"/>
     <use xlink:href="#DejaVuSans-Bold-72" transform="translate(2359.589844 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(2408.90625 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(2443.720703 0)"/>
     <use xlink:href="#DejaVuSans-Bold-68" transform="translate(2491.523438 0)"/>
     <use xlink:href="#DejaVuSans-Bold-61" transform="translate(2562.714844 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(2630.195312 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(2701.386719 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(2736.201172 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(2770.478516 0)"/>
     <use xlink:href="#DejaVuSans-Bold-64" transform="translate(2841.669922 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(2913.251953 0)"/>
     <use xlink:href="#DejaVuSans-Bold-76" transform="translate(2947.529297 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(3012.714844 0)"/>
     <use xlink:href="#DejaVuSans-Bold-64" transform="translate(3046.992188 0)"/>
     <use xlink:href="#DejaVuSans-Bold-75" transform="translate(3118.574219 0)"/>
     <use xlink:href="#DejaVuSans-Bold-61" transform="translate(3189.765625 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(3257.246094 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(3291.523438 0)"/>
     <use xlink:href="#DejaVuSans-Bold-66" transform="translate(3326.337891 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(3369.84375 0)"/>
     <use xlink:href="#DejaVuSans-Bold-75" transform="translate(3404.121094 0)"/>
     <use xlink:href="#DejaVuSans-Bold-63" transform="translate(3475.3125 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(3534.589844 0)"/>
     <use xlink:href="#DejaVuSans-Bold-75" transform="translate(3582.392578 0)"/>
     <use xlink:href="#DejaVuSans-Bold-61" transform="translate(3653.583984 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(3721.064453 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(3768.867188 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6f" transform="translate(3803.144531 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(3871.845703 0)"/>
     <use xlink:href="#DejaVuSans-Bold-73" transform="translate(3943.037109 0)"/>
    </g>
   </g>
   <g id="PathCollection_1">
    <defs>
     <path id="mcd99fd87ce" d="M 0 2.95804 
C 0.784481 2.95804 1.536938 2.646362 2.09165 2.09165 
C 2.646362 1.536938 2.95804 0.784481 2.95804 0 
C 2.95804 -0.784481 2.646362 -1.536938 2.09165 -2.09165 
C 1.536938 -2.646362 0.784481 -2.95804 0 -2.95804 
C -0.784481 -2.95804 -1.536938 -2.646362 -2.09165 -2.09165 
C -2.646362 -1.536938 -2.95804 -0.784481 -2.95804 0 
C -2.95804 0.784481 -2.646362 1.536938 -2.09165 2.09165 
C -1.536938 2.646362 -0.784481 2.95804 0 2.95804 
z
" style="stroke: #b86c22"/>
    </defs>
    <g clip-path="url(#p168f56fb69)">
     <use xlink:href="#mcd99fd87ce" x="86.4" y="286.491739" style="fill: #b86c22; stroke: #b86c22"/>
    </g>
   </g>
   <g id="legend_1">
    <g id="line2d_22">
     <path d="M 657.569687 109.866437 
L 667.569687 109.866437 
L 677.569687 109.866437 
" style="fill: none; stroke: #64748b; stroke-opacity: 0.72; stroke-width: 1.1; stroke-linecap: square"/>
    </g>
    <g id="text_10">
     <!-- Instantaneous contribution -->
     <g transform="translate(685.569687 113.366437) scale(0.1 -0.1)">
      <defs>
       <path id="DejaVuSans-49" d="M 628 4666 
L 1259 4666 
L 1259 0 
L 628 0 
L 628 4666 
z
" transform="scale(0.015625)"/>
      </defs>
      <use xlink:href="#DejaVuSans-49"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(29.492188 0)"/>
      <use xlink:href="#DejaVuSans-73" transform="translate(92.871094 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(144.970703 0)"/>
      <use xlink:href="#DejaVuSans-61" transform="translate(184.179688 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(245.458984 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(308.837891 0)"/>
      <use xlink:href="#DejaVuSans-61" transform="translate(348.046875 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(409.326172 0)"/>
      <use xlink:href="#DejaVuSans-65" transform="translate(472.705078 0)"/>
      <use xlink:href="#DejaVuSans-6f" transform="translate(534.228516 0)"/>
      <use xlink:href="#DejaVuSans-75" transform="translate(595.410156 0)"/>
      <use xlink:href="#DejaVuSans-73" transform="translate(658.789062 0)"/>
      <use xlink:href="#DejaVuSans-20" transform="translate(710.888672 0)"/>
      <use xlink:href="#DejaVuSans-63" transform="translate(742.675781 0)"/>
      <use xlink:href="#DejaVuSans-6f" transform="translate(797.65625 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(858.837891 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(922.216797 0)"/>
      <use xlink:href="#DejaVuSans-72" transform="translate(961.425781 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(1002.539062 0)"/>
      <use xlink:href="#DejaVuSans-62" transform="translate(1030.322266 0)"/>
      <use xlink:href="#DejaVuSans-75" transform="translate(1093.798828 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(1157.177734 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(1196.386719 0)"/>
      <use xlink:href="#DejaVuSans-6f" transform="translate(1224.169922 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(1285.351562 0)"/>
     </g>
    </g>
    <g id="line2d_23">
     <path d="M 657.569687 124.544562 
L 667.569687 124.544562 
L 677.569687 124.544562 
" style="fill: none; stroke: #397ab5; stroke-width: 2.8; stroke-linecap: square"/>
    </g>
    <g id="text_11">
     <!-- Running utility (EMA) -->
     <g transform="translate(685.569687 128.044562) scale(0.1 -0.1)">
      <defs>
       <path id="DejaVuSans-52" d="M 2841 2188 
Q 3044 2119 3236 1894 
Q 3428 1669 3622 1275 
L 4263 0 
L 3584 0 
L 2988 1197 
Q 2756 1666 2539 1819 
Q 2322 1972 1947 1972 
L 1259 1972 
L 1259 0 
L 628 0 
L 628 4666 
L 2053 4666 
Q 2853 4666 3247 4331 
Q 3641 3997 3641 3322 
Q 3641 2881 3436 2590 
Q 3231 2300 2841 2188 
z
M 1259 4147 
L 1259 2491 
L 2053 2491 
Q 2509 2491 2742 2702 
Q 2975 2913 2975 3322 
Q 2975 3731 2742 3939 
Q 2509 4147 2053 4147 
L 1259 4147 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-45" d="M 628 4666 
L 3578 4666 
L 3578 4134 
L 1259 4134 
L 1259 2753 
L 3481 2753 
L 3481 2222 
L 1259 2222 
L 1259 531 
L 3634 531 
L 3634 0 
L 628 0 
L 628 4666 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-4d" d="M 628 4666 
L 1569 4666 
L 2759 1491 
L 3956 4666 
L 4897 4666 
L 4897 0 
L 4281 0 
L 4281 4097 
L 3078 897 
L 2444 897 
L 1241 4097 
L 1241 0 
L 628 0 
L 628 4666 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-41" d="M 2188 4044 
L 1331 1722 
L 3047 1722 
L 2188 4044 
z
M 1831 4666 
L 2547 4666 
L 4325 0 
L 3669 0 
L 3244 1197 
L 1141 1197 
L 716 0 
L 50 0 
L 1831 4666 
z
" transform="scale(0.015625)"/>
      </defs>
      <use xlink:href="#DejaVuSans-52"/>
      <use xlink:href="#DejaVuSans-75" transform="translate(64.982422 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(128.361328 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(191.740234 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(255.119141 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(282.902344 0)"/>
      <use xlink:href="#DejaVuSans-67" transform="translate(346.28125 0)"/>
      <use xlink:href="#DejaVuSans-20" transform="translate(409.757812 0)"/>
      <use xlink:href="#DejaVuSans-75" transform="translate(441.544922 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(504.923828 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(544.132812 0)"/>
      <use xlink:href="#DejaVuSans-6c" transform="translate(571.916016 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(599.699219 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(627.482422 0)"/>
      <use xlink:href="#DejaVuSans-79" transform="translate(666.691406 0)"/>
      <use xlink:href="#DejaVuSans-20" transform="translate(725.871094 0)"/>
      <use xlink:href="#DejaVuSans-28" transform="translate(757.658203 0)"/>
      <use xlink:href="#DejaVuSans-45" transform="translate(796.671875 0)"/>
      <use xlink:href="#DejaVuSans-4d" transform="translate(859.855469 0)"/>
      <use xlink:href="#DejaVuSans-41" transform="translate(946.134766 0)"/>
      <use xlink:href="#DejaVuSans-29" transform="translate(1014.542969 0)"/>
     </g>
    </g>
   </g>
  </g>
"""

MATURITY_PANEL = r"""  <g id="axes_2">
   <g id="patch_8">
    <path d="M 86.4 391.68 
L 829.44 391.68 
L 829.44 329.3422 
L 86.4 329.3422 
z
" style="fill: #ffffff"/>
   </g>
   <g id="patch_9">
    <path d="M 86.4 391.68 
L 385.10208 391.68 
L 385.10208 329.3422 
L 86.4 329.3422 
z
" clip-path="url(#p557a631071)" style="fill: #eaf2fa; stroke: #eaf2fa; stroke-linejoin: miter"/>
   </g>
   <g id="patch_10">
    <path d="M 385.10208 391.68 
L 829.44 391.68 
L 829.44 329.3422 
L 385.10208 329.3422 
z
" clip-path="url(#p557a631071)" style="fill: #e5f3eb; stroke: #e5f3eb; stroke-linejoin: miter"/>
   </g>
   <g id="matplotlib.axis_3">
    <g id="xtick_7">
     <g id="line2d_24">
      <g>
       <use xlink:href="#m000531a4b9" x="86.4" y="391.68" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_12">
      <!-- 0 -->
      <g style="fill: #64748b" transform="translate(83.21875 406.278438) scale(0.1 -0.1)">
       <use xlink:href="#DejaVuSans-30"/>
      </g>
     </g>
    </g>
    <g id="xtick_8">
     <g id="line2d_25">
      <g>
       <use xlink:href="#m000531a4b9" x="235.008" y="391.68" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_13">
      <!-- 50 -->
      <g style="fill: #64748b" transform="translate(228.6455 406.278438) scale(0.1 -0.1)">
       <defs>
        <path id="DejaVuSans-35" d="M 691 4666 
L 3169 4666 
L 3169 4134 
L 1269 4134 
L 1269 2991 
Q 1406 3038 1543 3061 
Q 1681 3084 1819 3084 
Q 2600 3084 3056 2656 
Q 3513 2228 3513 1497 
Q 3513 744 3044 326 
Q 2575 -91 1722 -91 
Q 1428 -91 1123 -41 
Q 819 9 494 109 
L 494 744 
Q 775 591 1075 516 
Q 1375 441 1709 441 
Q 2250 441 2565 725 
Q 2881 1009 2881 1497 
Q 2881 1984 2565 2268 
Q 2250 2553 1709 2553 
Q 1456 2553 1204 2497 
Q 953 2441 691 2322 
L 691 4666 
z
" transform="scale(0.015625)"/>
       </defs>
       <use xlink:href="#DejaVuSans-35"/>
       <use xlink:href="#DejaVuSans-30" transform="translate(63.623047 0)"/>
      </g>
     </g>
    </g>
    <g id="xtick_9">
     <g id="line2d_26">
      <g>
       <use xlink:href="#m000531a4b9" x="383.616" y="391.68" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_14">
      <!-- 100 -->
      <g style="fill: #64748b" transform="translate(374.07225 406.278438) scale(0.1 -0.1)">
       <use xlink:href="#DejaVuSans-31"/>
       <use xlink:href="#DejaVuSans-30" transform="translate(63.623047 0)"/>
       <use xlink:href="#DejaVuSans-30" transform="translate(127.246094 0)"/>
      </g>
     </g>
    </g>
    <g id="xtick_10">
     <g id="line2d_27">
      <g>
       <use xlink:href="#m000531a4b9" x="532.224" y="391.68" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_15">
      <!-- 150 -->
      <g style="fill: #64748b" transform="translate(522.68025 406.278438) scale(0.1 -0.1)">
       <use xlink:href="#DejaVuSans-31"/>
       <use xlink:href="#DejaVuSans-35" transform="translate(63.623047 0)"/>
       <use xlink:href="#DejaVuSans-30" transform="translate(127.246094 0)"/>
      </g>
     </g>
    </g>
    <g id="xtick_11">
     <g id="line2d_28">
      <g>
       <use xlink:href="#m000531a4b9" x="680.832" y="391.68" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_16">
      <!-- 200 -->
      <g style="fill: #64748b" transform="translate(671.28825 406.278438) scale(0.1 -0.1)">
       <use xlink:href="#DejaVuSans-32"/>
       <use xlink:href="#DejaVuSans-30" transform="translate(63.623047 0)"/>
       <use xlink:href="#DejaVuSans-30" transform="translate(127.246094 0)"/>
      </g>
     </g>
    </g>
    <g id="xtick_12">
     <g id="line2d_29">
      <g>
       <use xlink:href="#m000531a4b9" x="829.44" y="391.68" style="fill: #64748b; stroke: #64748b; stroke-width: 0.8"/>
      </g>
     </g>
     <g id="text_17">
      <!-- 250 -->
      <g style="fill: #64748b" transform="translate(819.89625 406.278438) scale(0.1 -0.1)">
       <use xlink:href="#DejaVuSans-32"/>
       <use xlink:href="#DejaVuSans-35" transform="translate(63.623047 0)"/>
       <use xlink:href="#DejaVuSans-30" transform="translate(127.246094 0)"/>
      </g>
     </g>
    </g>
    <g id="text_18">
     <!-- Updates since regeneration (neuron age) -->
     <g style="fill: #243447" transform="translate(344.540937 420.716406) scale(0.11 -0.11)">
      <defs>
       <path id="DejaVuSans-55" d="M 556 4666 
L 1191 4666 
L 1191 1831 
Q 1191 1081 1462 751 
Q 1734 422 2344 422 
Q 2950 422 3222 751 
Q 3494 1081 3494 1831 
L 3494 4666 
L 4128 4666 
L 4128 1753 
Q 4128 841 3676 375 
Q 3225 -91 2344 -91 
Q 1459 -91 1007 375 
Q 556 841 556 1753 
L 556 4666 
z
" transform="scale(0.015625)"/>
       <path id="DejaVuSans-70" d="M 1159 525 
L 1159 -1331 
L 581 -1331 
L 581 3500 
L 1159 3500 
L 1159 2969 
Q 1341 3281 1617 3432 
Q 1894 3584 2278 3584 
Q 2916 3584 3314 3078 
Q 3713 2572 3713 1747 
Q 3713 922 3314 415 
Q 2916 -91 2278 -91 
Q 1894 -91 1617 61 
Q 1341 213 1159 525 
z
M 3116 1747 
Q 3116 2381 2855 2742 
Q 2594 3103 2138 3103 
Q 1681 3103 1420 2742 
Q 1159 2381 1159 1747 
Q 1159 1113 1420 752 
Q 1681 391 2138 391 
Q 2594 391 2855 752 
Q 3116 1113 3116 1747 
z
" transform="scale(0.015625)"/>
      </defs>
      <use xlink:href="#DejaVuSans-55"/>
      <use xlink:href="#DejaVuSans-70" transform="translate(73.193359 0)"/>
      <use xlink:href="#DejaVuSans-64" transform="translate(136.669922 0)"/>
      <use xlink:href="#DejaVuSans-61" transform="translate(200.146484 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(261.425781 0)"/>
      <use xlink:href="#DejaVuSans-65" transform="translate(300.634766 0)"/>
      <use xlink:href="#DejaVuSans-73" transform="translate(362.158203 0)"/>
      <use xlink:href="#DejaVuSans-20" transform="translate(414.257812 0)"/>
      <use xlink:href="#DejaVuSans-73" transform="translate(446.044922 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(498.144531 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(525.927734 0)"/>
      <use xlink:href="#DejaVuSans-63" transform="translate(589.306641 0)"/>
      <use xlink:href="#DejaVuSans-65" transform="translate(644.287109 0)"/>
      <use xlink:href="#DejaVuSans-20" transform="translate(705.810547 0)"/>
      <use xlink:href="#DejaVuSans-72" transform="translate(737.597656 0)"/>
      <use xlink:href="#DejaVuSans-65" transform="translate(776.460938 0)"/>
      <use xlink:href="#DejaVuSans-67" transform="translate(837.984375 0)"/>
      <use xlink:href="#DejaVuSans-65" transform="translate(901.460938 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(962.984375 0)"/>
      <use xlink:href="#DejaVuSans-65" transform="translate(1026.363281 0)"/>
      <use xlink:href="#DejaVuSans-72" transform="translate(1087.886719 0)"/>
      <use xlink:href="#DejaVuSans-61" transform="translate(1129 0)"/>
      <use xlink:href="#DejaVuSans-74" transform="translate(1190.279297 0)"/>
      <use xlink:href="#DejaVuSans-69" transform="translate(1229.488281 0)"/>
      <use xlink:href="#DejaVuSans-6f" transform="translate(1257.271484 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(1318.453125 0)"/>
      <use xlink:href="#DejaVuSans-20" transform="translate(1381.832031 0)"/>
      <use xlink:href="#DejaVuSans-28" transform="translate(1413.619141 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(1452.632812 0)"/>
      <use xlink:href="#DejaVuSans-65" transform="translate(1516.011719 0)"/>
      <use xlink:href="#DejaVuSans-75" transform="translate(1577.535156 0)"/>
      <use xlink:href="#DejaVuSans-72" transform="translate(1640.914062 0)"/>
      <use xlink:href="#DejaVuSans-6f" transform="translate(1679.777344 0)"/>
      <use xlink:href="#DejaVuSans-6e" transform="translate(1740.958984 0)"/>
      <use xlink:href="#DejaVuSans-20" transform="translate(1804.337891 0)"/>
      <use xlink:href="#DejaVuSans-61" transform="translate(1836.125 0)"/>
      <use xlink:href="#DejaVuSans-67" transform="translate(1897.404297 0)"/>
      <use xlink:href="#DejaVuSans-65" transform="translate(1960.880859 0)"/>
      <use xlink:href="#DejaVuSans-29" transform="translate(2022.404297 0)"/>
     </g>
    </g>
   </g>
   <g id="matplotlib.axis_4"/>
   <g id="line2d_30">
    <path d="M 385.10208 391.68 
L 385.10208 329.3422 
" clip-path="url(#p557a631071)" style="fill: none; stroke-dasharray: 4.44,1.92; stroke-dashoffset: 0; stroke: #64748b; stroke-width: 1.2"/>
   </g>
   <g id="patch_11">
    <path d="M 86.4 391.68 
L 86.4 329.3422 
" style="fill: none; stroke: #d6e1eb; stroke-width: 0.8; stroke-linejoin: miter; stroke-linecap: square"/>
   </g>
   <g id="patch_12">
    <path d="M 86.4 391.68 
L 829.44 391.68 
" style="fill: none; stroke: #d6e1eb; stroke-width: 0.8; stroke-linejoin: miter; stroke-linecap: square"/>
   </g>
   <g id="text_19">
    <!-- Protected -->
    <g style="fill: #173a63" transform="translate(201.802688 353.653942) scale(0.12 -0.12)">
     <defs>
      <path id="DejaVuSans-Bold-50" d="M 588 4666 
L 2584 4666 
Q 3475 4666 3951 4270 
Q 4428 3875 4428 3144 
Q 4428 2409 3951 2014 
Q 3475 1619 2584 1619 
L 1791 1619 
L 1791 0 
L 588 0 
L 588 4666 
z
M 1791 3794 
L 1791 2491 
L 2456 2491 
Q 2806 2491 2997 2661 
Q 3188 2831 3188 3144 
Q 3188 3456 2997 3625 
Q 2806 3794 2456 3794 
L 1791 3794 
z
" transform="scale(0.015625)"/>
     </defs>
     <use xlink:href="#DejaVuSans-Bold-50"/>
     <use xlink:href="#DejaVuSans-Bold-72" transform="translate(73.291016 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6f" transform="translate(122.607422 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(191.308594 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(239.111328 0)"/>
     <use xlink:href="#DejaVuSans-Bold-63" transform="translate(306.933594 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(366.210938 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(414.013672 0)"/>
     <use xlink:href="#DejaVuSans-Bold-64" transform="translate(481.835938 0)"/>
    </g>
   </g>
   <g id="text_20">
    <!-- $0\leq a\leq100$ -->
    <g style="fill: #243447" transform="translate(204.098 373.602038) scale(0.11 -0.11)">
     <defs>
      <path id="DejaVuSans-2264" d="M 4684 3175 
L 1684 2309 
L 4684 1453 
L 4684 897 
L 678 2047 
L 678 2578 
L 4684 3725 
L 4684 3175 
z
M 678 531 
L 4684 531 
L 4684 0 
L 678 0 
L 678 531 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Oblique-61" d="M 3438 1997 
L 3047 0 
L 2472 0 
L 2578 531 
Q 2325 219 2001 64 
Q 1678 -91 1281 -91 
Q 834 -91 548 182 
Q 263 456 263 884 
Q 263 1497 752 1853 
Q 1241 2209 2100 2209 
L 2900 2209 
L 2931 2363 
Q 2938 2388 2941 2417 
Q 2944 2447 2944 2509 
Q 2944 2788 2717 2942 
Q 2491 3097 2081 3097 
Q 1800 3097 1504 3025 
Q 1209 2953 897 2809 
L 997 3341 
Q 1322 3463 1633 3523 
Q 1944 3584 2234 3584 
Q 2853 3584 3176 3315 
Q 3500 3047 3500 2534 
Q 3500 2431 3484 2292 
Q 3469 2153 3438 1997 
z
M 2816 1759 
L 2241 1759 
Q 1534 1759 1195 1570 
Q 856 1381 856 984 
Q 856 709 1029 553 
Q 1203 397 1509 397 
Q 1978 397 2328 733 
Q 2678 1069 2791 1631 
L 2816 1759 
z
" transform="scale(0.015625)"/>
     </defs>
     <use xlink:href="#DejaVuSans-30" transform="translate(0 0.78125)"/>
     <use xlink:href="#DejaVuSans-2264" transform="translate(83.105469 0.78125)"/>
     <use xlink:href="#DejaVuSans-Oblique-61" transform="translate(186.376953 0.78125)"/>
     <use xlink:href="#DejaVuSans-2264" transform="translate(267.138672 0.78125)"/>
     <use xlink:href="#DejaVuSans-31" transform="translate(370.410156 0.78125)"/>
     <use xlink:href="#DejaVuSans-30" transform="translate(434.033203 0.78125)"/>
     <use xlink:href="#DejaVuSans-30" transform="translate(497.65625 0.78125)"/>
    </g>
   </g>
   <g id="text_21">
    <!-- Eligible for selection -->
    <g style="fill: #237c58" transform="translate(537.032063 353.653942) scale(0.12 -0.12)">
     <defs>
      <path id="DejaVuSans-Bold-45" d="M 588 4666 
L 3834 4666 
L 3834 3756 
L 1791 3756 
L 1791 2888 
L 3713 2888 
L 3713 1978 
L 1791 1978 
L 1791 909 
L 3903 909 
L 3903 0 
L 588 0 
L 588 4666 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-62" d="M 2400 722 
Q 2759 722 2948 984 
Q 3138 1247 3138 1747 
Q 3138 2247 2948 2509 
Q 2759 2772 2400 2772 
Q 2041 2772 1848 2508 
Q 1656 2244 1656 1747 
Q 1656 1250 1848 986 
Q 2041 722 2400 722 
z
M 1656 2988 
Q 1888 3294 2169 3439 
Q 2450 3584 2816 3584 
Q 3463 3584 3878 3070 
Q 4294 2556 4294 1747 
Q 4294 938 3878 423 
Q 3463 -91 2816 -91 
Q 2450 -91 2169 54 
Q 1888 200 1656 506 
L 1656 0 
L 538 0 
L 538 4863 
L 1656 4863 
L 1656 2988 
z
" transform="scale(0.015625)"/>
     </defs>
     <use xlink:href="#DejaVuSans-Bold-45"/>
     <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(68.310547 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(102.587891 0)"/>
     <use xlink:href="#DejaVuSans-Bold-67" transform="translate(136.865234 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(208.447266 0)"/>
     <use xlink:href="#DejaVuSans-Bold-62" transform="translate(242.724609 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(314.306641 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(348.583984 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(416.40625 0)"/>
     <use xlink:href="#DejaVuSans-Bold-66" transform="translate(451.220703 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6f" transform="translate(494.726562 0)"/>
     <use xlink:href="#DejaVuSans-Bold-72" transform="translate(563.427734 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(612.744141 0)"/>
     <use xlink:href="#DejaVuSans-Bold-73" transform="translate(647.558594 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(707.080078 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(774.902344 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(809.179688 0)"/>
     <use xlink:href="#DejaVuSans-Bold-63" transform="translate(877.001953 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(936.279297 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(984.082031 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6f" transform="translate(1018.359375 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(1087.060547 0)"/>
    </g>
   </g>
   <g id="text_22">
    <!-- $a&gt;100$ (first eligible at age 101) -->
    <g style="fill: #243447" transform="translate(515.943 373.602038) scale(0.11 -0.11)">
     <defs>
      <path id="DejaVuSans-3e" d="M 678 3150 
L 678 3719 
L 4684 2266 
L 4684 1747 
L 678 294 
L 678 863 
L 3897 2003 
L 678 3150 
z
" transform="scale(0.015625)"/>
     </defs>
     <use xlink:href="#DejaVuSans-Oblique-61" transform="translate(0 0.015625)"/>
     <use xlink:href="#DejaVuSans-3e" transform="translate(80.761719 0.015625)"/>
     <use xlink:href="#DejaVuSans-31" transform="translate(184.033203 0.015625)"/>
     <use xlink:href="#DejaVuSans-30" transform="translate(247.65625 0.015625)"/>
     <use xlink:href="#DejaVuSans-30" transform="translate(311.279297 0.015625)"/>
     <use xlink:href="#DejaVuSans-20" transform="translate(374.902344 0.015625)"/>
     <use xlink:href="#DejaVuSans-28" transform="translate(406.689453 0.015625)"/>
     <use xlink:href="#DejaVuSans-66" transform="translate(445.703125 0.015625)"/>
     <use xlink:href="#DejaVuSans-69" transform="translate(480.908203 0.015625)"/>
     <use xlink:href="#DejaVuSans-72" transform="translate(508.691406 0.015625)"/>
     <use xlink:href="#DejaVuSans-73" transform="translate(549.804688 0.015625)"/>
     <use xlink:href="#DejaVuSans-74" transform="translate(601.904297 0.015625)"/>
     <use xlink:href="#DejaVuSans-20" transform="translate(641.113281 0.015625)"/>
     <use xlink:href="#DejaVuSans-65" transform="translate(672.900391 0.015625)"/>
     <use xlink:href="#DejaVuSans-6c" transform="translate(734.423828 0.015625)"/>
     <use xlink:href="#DejaVuSans-69" transform="translate(762.207031 0.015625)"/>
     <use xlink:href="#DejaVuSans-67" transform="translate(789.990234 0.015625)"/>
     <use xlink:href="#DejaVuSans-69" transform="translate(853.466797 0.015625)"/>
     <use xlink:href="#DejaVuSans-62" transform="translate(881.25 0.015625)"/>
     <use xlink:href="#DejaVuSans-6c" transform="translate(944.726562 0.015625)"/>
     <use xlink:href="#DejaVuSans-65" transform="translate(972.509766 0.015625)"/>
     <use xlink:href="#DejaVuSans-20" transform="translate(1034.033203 0.015625)"/>
     <use xlink:href="#DejaVuSans-61" transform="translate(1065.820312 0.015625)"/>
     <use xlink:href="#DejaVuSans-74" transform="translate(1127.099609 0.015625)"/>
     <use xlink:href="#DejaVuSans-20" transform="translate(1166.308594 0.015625)"/>
     <use xlink:href="#DejaVuSans-61" transform="translate(1198.095703 0.015625)"/>
     <use xlink:href="#DejaVuSans-67" transform="translate(1259.375 0.015625)"/>
     <use xlink:href="#DejaVuSans-65" transform="translate(1322.851562 0.015625)"/>
     <use xlink:href="#DejaVuSans-20" transform="translate(1384.375 0.015625)"/>
     <use xlink:href="#DejaVuSans-31" transform="translate(1416.162109 0.015625)"/>
     <use xlink:href="#DejaVuSans-30" transform="translate(1479.785156 0.015625)"/>
     <use xlink:href="#DejaVuSans-31" transform="translate(1543.408203 0.015625)"/>
     <use xlink:href="#DejaVuSans-29" transform="translate(1607.03125 0.015625)"/>
    </g>
   </g>
   <g id="text_23">
    <!-- B. Age-based eligibility (independent of utility) -->
    <g style="fill: #173a63" transform="translate(86.4 319.3422) scale(0.12 -0.12)">
     <defs>
      <path id="DejaVuSans-Bold-42" d="M 2456 2859 
Q 2741 2859 2887 2984 
Q 3034 3109 3034 3353 
Q 3034 3594 2887 3720 
Q 2741 3847 2456 3847 
L 1791 3847 
L 1791 2859 
L 2456 2859 
z
M 2497 819 
Q 2859 819 3042 972 
Q 3225 1125 3225 1434 
Q 3225 1738 3044 1889 
Q 2863 2041 2497 2041 
L 1791 2041 
L 1791 819 
L 2497 819 
z
M 3616 2497 
Q 4003 2384 4215 2081 
Q 4428 1778 4428 1338 
Q 4428 663 3972 331 
Q 3516 0 2584 0 
L 588 0 
L 588 4666 
L 2394 4666 
Q 3366 4666 3802 4372 
Q 4238 4078 4238 3431 
Q 4238 3091 4078 2852 
Q 3919 2613 3616 2497 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-2d" d="M 347 2297 
L 2309 2297 
L 2309 1388 
L 347 1388 
L 347 2297 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-28" d="M 2413 -844 
L 1484 -844 
Q 1006 -72 778 623 
Q 550 1319 550 2003 
Q 550 2688 779 3389 
Q 1009 4091 1484 4856 
L 2413 4856 
Q 2013 4116 1813 3408 
Q 1613 2700 1613 2009 
Q 1613 1319 1811 609 
Q 2009 -100 2413 -844 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-70" d="M 1656 506 
L 1656 -1331 
L 538 -1331 
L 538 3500 
L 1656 3500 
L 1656 2988 
Q 1888 3294 2169 3439 
Q 2450 3584 2816 3584 
Q 3463 3584 3878 3070 
Q 4294 2556 4294 1747 
Q 4294 938 3878 423 
Q 3463 -91 2816 -91 
Q 2450 -91 2169 54 
Q 1888 200 1656 506 
z
M 2400 2772 
Q 2041 2772 1848 2508 
Q 1656 2244 1656 1747 
Q 1656 1250 1848 986 
Q 2041 722 2400 722 
Q 2759 722 2948 984 
Q 3138 1247 3138 1747 
Q 3138 2247 2948 2509 
Q 2759 2772 2400 2772 
z
" transform="scale(0.015625)"/>
      <path id="DejaVuSans-Bold-29" d="M 513 -844 
Q 913 -100 1113 609 
Q 1313 1319 1313 2009 
Q 1313 2700 1113 3408 
Q 913 4116 513 4856 
L 1441 4856 
Q 1916 4091 2145 3389 
Q 2375 2688 2375 2003 
Q 2375 1319 2147 623 
Q 1919 -72 1441 -844 
L 513 -844 
z
" transform="scale(0.015625)"/>
     </defs>
     <use xlink:href="#DejaVuSans-Bold-42"/>
     <use xlink:href="#DejaVuSans-Bold-2e" transform="translate(76.220703 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(114.208984 0)"/>
     <use xlink:href="#DejaVuSans-Bold-41" transform="translate(149.023438 0)"/>
     <use xlink:href="#DejaVuSans-Bold-67" transform="translate(226.416016 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(297.998047 0)"/>
     <use xlink:href="#DejaVuSans-Bold-2d" transform="translate(365.820312 0)"/>
     <use xlink:href="#DejaVuSans-Bold-62" transform="translate(407.324219 0)"/>
     <use xlink:href="#DejaVuSans-Bold-61" transform="translate(478.90625 0)"/>
     <use xlink:href="#DejaVuSans-Bold-73" transform="translate(546.386719 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(605.908203 0)"/>
     <use xlink:href="#DejaVuSans-Bold-64" transform="translate(673.730469 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(745.3125 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(780.126953 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(847.949219 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(882.226562 0)"/>
     <use xlink:href="#DejaVuSans-Bold-67" transform="translate(916.503906 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(988.085938 0)"/>
     <use xlink:href="#DejaVuSans-Bold-62" transform="translate(1022.363281 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(1093.945312 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(1128.222656 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(1162.5 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(1196.777344 0)"/>
     <use xlink:href="#DejaVuSans-Bold-79" transform="translate(1244.580078 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(1309.765625 0)"/>
     <use xlink:href="#DejaVuSans-Bold-28" transform="translate(1344.580078 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(1390.283203 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(1424.560547 0)"/>
     <use xlink:href="#DejaVuSans-Bold-64" transform="translate(1495.751953 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(1567.333984 0)"/>
     <use xlink:href="#DejaVuSans-Bold-70" transform="translate(1635.15625 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(1706.738281 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(1774.560547 0)"/>
     <use xlink:href="#DejaVuSans-Bold-64" transform="translate(1845.751953 0)"/>
     <use xlink:href="#DejaVuSans-Bold-65" transform="translate(1917.333984 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(1985.15625 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(2056.347656 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(2104.150391 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6f" transform="translate(2138.964844 0)"/>
     <use xlink:href="#DejaVuSans-Bold-66" transform="translate(2207.666016 0)"/>
     <use xlink:href="#DejaVuSans-Bold-20" transform="translate(2251.171875 0)"/>
     <use xlink:href="#DejaVuSans-Bold-75" transform="translate(2285.986328 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(2357.177734 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(2404.980469 0)"/>
     <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(2439.257812 0)"/>
     <use xlink:href="#DejaVuSans-Bold-69" transform="translate(2473.535156 0)"/>
     <use xlink:href="#DejaVuSans-Bold-74" transform="translate(2507.8125 0)"/>
     <use xlink:href="#DejaVuSans-Bold-79" transform="translate(2555.615234 0)"/>
     <use xlink:href="#DejaVuSans-Bold-29" transform="translate(2620.800781 0)"/>
    </g>
   </g>
  </g>
"""

FIGURE_LABELS_AND_CLOSE = r"""  <g id="text_24">
   <!-- Utility estimation and maturity protection -->
   <g style="fill: #173a63" transform="translate(206.743125 27.648) scale(0.19 -0.19)">
    <defs>
     <path id="DejaVuSans-Bold-6d" d="M 3781 2919 
Q 3994 3244 4286 3414 
Q 4578 3584 4928 3584 
Q 5531 3584 5847 3212 
Q 6163 2841 6163 2131 
L 6163 0 
L 5038 0 
L 5038 1825 
Q 5041 1866 5042 1909 
Q 5044 1953 5044 2034 
Q 5044 2406 4934 2573 
Q 4825 2741 4581 2741 
Q 4263 2741 4089 2478 
Q 3916 2216 3909 1719 
L 3909 0 
L 2784 0 
L 2784 1825 
Q 2784 2406 2684 2573 
Q 2584 2741 2328 2741 
Q 2006 2741 1831 2477 
Q 1656 2213 1656 1722 
L 1656 0 
L 531 0 
L 531 3500 
L 1656 3500 
L 1656 2988 
Q 1863 3284 2130 3434 
Q 2397 3584 2719 3584 
Q 3081 3584 3359 3409 
Q 3638 3234 3781 2919 
z
" transform="scale(0.015625)"/>
    </defs>
    <use xlink:href="#DejaVuSans-Bold-55"/>
    <use xlink:href="#DejaVuSans-Bold-74" transform="translate(81.201172 0)"/>
    <use xlink:href="#DejaVuSans-Bold-69" transform="translate(129.003906 0)"/>
    <use xlink:href="#DejaVuSans-Bold-6c" transform="translate(163.28125 0)"/>
    <use xlink:href="#DejaVuSans-Bold-69" transform="translate(197.558594 0)"/>
    <use xlink:href="#DejaVuSans-Bold-74" transform="translate(231.835938 0)"/>
    <use xlink:href="#DejaVuSans-Bold-79" transform="translate(279.638672 0)"/>
    <use xlink:href="#DejaVuSans-Bold-20" transform="translate(344.824219 0)"/>
    <use xlink:href="#DejaVuSans-Bold-65" transform="translate(379.638672 0)"/>
    <use xlink:href="#DejaVuSans-Bold-73" transform="translate(447.460938 0)"/>
    <use xlink:href="#DejaVuSans-Bold-74" transform="translate(506.982422 0)"/>
    <use xlink:href="#DejaVuSans-Bold-69" transform="translate(554.785156 0)"/>
    <use xlink:href="#DejaVuSans-Bold-6d" transform="translate(589.0625 0)"/>
    <use xlink:href="#DejaVuSans-Bold-61" transform="translate(693.261719 0)"/>
    <use xlink:href="#DejaVuSans-Bold-74" transform="translate(760.742188 0)"/>
    <use xlink:href="#DejaVuSans-Bold-69" transform="translate(808.544922 0)"/>
    <use xlink:href="#DejaVuSans-Bold-6f" transform="translate(842.822266 0)"/>
    <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(911.523438 0)"/>
    <use xlink:href="#DejaVuSans-Bold-20" transform="translate(982.714844 0)"/>
    <use xlink:href="#DejaVuSans-Bold-61" transform="translate(1017.529297 0)"/>
    <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(1085.009766 0)"/>
    <use xlink:href="#DejaVuSans-Bold-64" transform="translate(1156.201172 0)"/>
    <use xlink:href="#DejaVuSans-Bold-20" transform="translate(1227.783203 0)"/>
    <use xlink:href="#DejaVuSans-Bold-6d" transform="translate(1262.597656 0)"/>
    <use xlink:href="#DejaVuSans-Bold-61" transform="translate(1366.796875 0)"/>
    <use xlink:href="#DejaVuSans-Bold-74" transform="translate(1434.277344 0)"/>
    <use xlink:href="#DejaVuSans-Bold-75" transform="translate(1482.080078 0)"/>
    <use xlink:href="#DejaVuSans-Bold-72" transform="translate(1553.271484 0)"/>
    <use xlink:href="#DejaVuSans-Bold-69" transform="translate(1602.587891 0)"/>
    <use xlink:href="#DejaVuSans-Bold-74" transform="translate(1636.865234 0)"/>
    <use xlink:href="#DejaVuSans-Bold-79" transform="translate(1684.667969 0)"/>
    <use xlink:href="#DejaVuSans-Bold-20" transform="translate(1749.853516 0)"/>
    <use xlink:href="#DejaVuSans-Bold-70" transform="translate(1784.667969 0)"/>
    <use xlink:href="#DejaVuSans-Bold-72" transform="translate(1856.25 0)"/>
    <use xlink:href="#DejaVuSans-Bold-6f" transform="translate(1905.566406 0)"/>
    <use xlink:href="#DejaVuSans-Bold-74" transform="translate(1974.267578 0)"/>
    <use xlink:href="#DejaVuSans-Bold-65" transform="translate(2022.070312 0)"/>
    <use xlink:href="#DejaVuSans-Bold-63" transform="translate(2089.892578 0)"/>
    <use xlink:href="#DejaVuSans-Bold-74" transform="translate(2149.169922 0)"/>
    <use xlink:href="#DejaVuSans-Bold-69" transform="translate(2196.972656 0)"/>
    <use xlink:href="#DejaVuSans-Bold-6f" transform="translate(2231.25 0)"/>
    <use xlink:href="#DejaVuSans-Bold-6e" transform="translate(2299.951172 0)"/>
   </g>
  </g>
  <g id="text_25">
   <!-- Illustrative feature history after regeneration  •  $\eta=0.99$  •  example threshold $m=100$ -->
   <g style="fill: #64748b" transform="translate(189.45 52.992) scale(0.11 -0.11)">
    <defs>
     <path id="DejaVuSans-76" d="M 191 3500 
L 800 3500 
L 1894 563 
L 2988 3500 
L 3597 3500 
L 2284 0 
L 1503 0 
L 191 3500 
z
" transform="scale(0.015625)"/>
     <path id="DejaVuSans-68" d="M 3513 2113 
L 3513 0 
L 2938 0 
L 2938 2094 
Q 2938 2591 2744 2837 
Q 2550 3084 2163 3084 
Q 1697 3084 1428 2787 
Q 1159 2491 1159 1978 
L 1159 0 
L 581 0 
L 581 4863 
L 1159 4863 
L 1159 2956 
Q 1366 3272 1645 3428 
Q 1925 3584 2291 3584 
Q 2894 3584 3203 3211 
Q 3513 2838 3513 2113 
z
" transform="scale(0.015625)"/>
     <path id="DejaVuSansDisplay-2022" d="M 959 2381 
Q 959 2769 1229 3036 
Q 1500 3303 1894 3303 
Q 2281 3303 2548 3036 
Q 2816 2769 2816 2381 
Q 2816 1991 2547 1722 
Q 2278 1453 1888 1453 
Q 1497 1453 1228 1722 
Q 959 1991 959 2381 
z
" transform="scale(0.015625)"/>
     <path id="DejaVuSans-Oblique-3b7" d="M 3703 2113 
L 3034 -1331 
L 2459 -1331 
L 3125 2094 
Q 3222 2591 3075 2838 
Q 2931 3084 2544 3084 
Q 2078 3084 1750 2788 
Q 1425 2491 1325 1978 
L 941 0 
L 363 0 
L 1044 3500 
L 1622 3500 
L 1516 2956 
Q 1781 3272 2094 3428 
Q 2403 3584 2769 3584 
Q 3372 3584 3609 3213 
Q 3844 2838 3703 2113 
z
" transform="scale(0.015625)"/>
     <path id="DejaVuSans-3d" d="M 678 2906 
L 4684 2906 
L 4684 2381 
L 678 2381 
L 678 2906 
z
M 678 1631 
L 4684 1631 
L 4684 1100 
L 678 1100 
L 678 1631 
z
" transform="scale(0.015625)"/>
     <path id="DejaVuSans-39" d="M 703 97 
L 703 672 
Q 941 559 1184 500 
Q 1428 441 1663 441 
Q 2288 441 2617 861 
Q 2947 1281 2994 2138 
Q 2813 1869 2534 1725 
Q 2256 1581 1919 1581 
Q 1219 1581 811 2004 
Q 403 2428 403 3163 
Q 403 3881 828 4315 
Q 1253 4750 1959 4750 
Q 2769 4750 3195 4129 
Q 3622 3509 3622 2328 
Q 3622 1225 3098 567 
Q 2575 -91 1691 -91 
Q 1453 -91 1209 -44 
Q 966 3 703 97 
z
M 1959 2075 
Q 2384 2075 2632 2365 
Q 2881 2656 2881 3163 
Q 2881 3666 2632 3958 
Q 2384 4250 1959 4250 
Q 1534 4250 1286 3958 
Q 1038 3666 1038 3163 
Q 1038 2656 1286 2365 
Q 1534 2075 1959 2075 
z
" transform="scale(0.015625)"/>
     <path id="DejaVuSans-78" d="M 3513 3500 
L 2247 1797 
L 3578 0 
L 2900 0 
L 1881 1375 
L 863 0 
L 184 0 
L 1544 1831 
L 300 3500 
L 978 3500 
L 1906 2253 
L 2834 3500 
L 3513 3500 
z
" transform="scale(0.015625)"/>
     <path id="DejaVuSans-6d" d="M 3328 2828 
Q 3544 3216 3844 3400 
Q 4144 3584 4550 3584 
Q 5097 3584 5394 3201 
Q 5691 2819 5691 2113 
L 5691 0 
L 5113 0 
L 5113 2094 
Q 5113 2597 4934 2840 
Q 4756 3084 4391 3084 
Q 3944 3084 3684 2787 
Q 3425 2491 3425 1978 
L 3425 0 
L 2847 0 
L 2847 2094 
Q 2847 2600 2669 2842 
Q 2491 3084 2119 3084 
Q 1678 3084 1418 2786 
Q 1159 2488 1159 1978 
L 1159 0 
L 581 0 
L 581 3500 
L 1159 3500 
L 1159 2956 
Q 1356 3278 1631 3431 
Q 1906 3584 2284 3584 
Q 2666 3584 2933 3390 
Q 3200 3197 3328 2828 
z
" transform="scale(0.015625)"/>
     <path id="DejaVuSans-Oblique-6d" d="M 5747 2113 
L 5338 0 
L 4763 0 
L 5166 2094 
Q 5191 2228 5203 2325 
Q 5216 2422 5216 2491 
Q 5216 2772 5059 2928 
Q 4903 3084 4622 3084 
Q 4203 3084 3875 2770 
Q 3547 2456 3450 1953 
L 3066 0 
L 2491 0 
L 2900 2094 
Q 2925 2209 2937 2307 
Q 2950 2406 2950 2484 
Q 2950 2769 2794 2926 
Q 2638 3084 2363 3084 
Q 1938 3084 1609 2770 
Q 1281 2456 1184 1953 
L 800 0 
L 225 0 
L 909 3500 
L 1484 3500 
L 1375 2956 
Q 1609 3263 1923 3423 
Q 2238 3584 2597 3584 
Q 2978 3584 3223 3384 
Q 3469 3184 3519 2828 
Q 3781 3197 4126 3390 
Q 4472 3584 4856 3584 
Q 5306 3584 5551 3325 
Q 5797 3066 5797 2591 
Q 5797 2488 5784 2364 
Q 5772 2241 5747 2113 
z
" transform="scale(0.015625)"/>
    </defs>
    <use xlink:href="#DejaVuSans-49" transform="translate(0 0.015625)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(29.492188 0.015625)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(57.275391 0.015625)"/>
    <use xlink:href="#DejaVuSans-75" transform="translate(85.058594 0.015625)"/>
    <use xlink:href="#DejaVuSans-73" transform="translate(148.4375 0.015625)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(200.537109 0.015625)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(239.746094 0.015625)"/>
    <use xlink:href="#DejaVuSans-61" transform="translate(280.859375 0.015625)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(342.138672 0.015625)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(381.347656 0.015625)"/>
    <use xlink:href="#DejaVuSans-76" transform="translate(409.130859 0.015625)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(468.310547 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(529.833984 0.015625)"/>
    <use xlink:href="#DejaVuSans-66" transform="translate(561.621094 0.015625)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(596.826172 0.015625)"/>
    <use xlink:href="#DejaVuSans-61" transform="translate(658.349609 0.015625)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(719.628906 0.015625)"/>
    <use xlink:href="#DejaVuSans-75" transform="translate(758.837891 0.015625)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(822.216797 0.015625)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(863.330078 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(924.853516 0.015625)"/>
    <use xlink:href="#DejaVuSans-68" transform="translate(956.640625 0.015625)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(1020.019531 0.015625)"/>
    <use xlink:href="#DejaVuSans-73" transform="translate(1047.802734 0.015625)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(1099.902344 0.015625)"/>
    <use xlink:href="#DejaVuSans-6f" transform="translate(1139.111328 0.015625)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(1200.292969 0.015625)"/>
    <use xlink:href="#DejaVuSans-79" transform="translate(1241.40625 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(1300.585938 0.015625)"/>
    <use xlink:href="#DejaVuSans-61" transform="translate(1332.373047 0.015625)"/>
    <use xlink:href="#DejaVuSans-66" transform="translate(1393.652344 0.015625)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(1428.857422 0.015625)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(1468.066406 0.015625)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(1529.589844 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(1570.703125 0.015625)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(1602.490234 0.015625)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(1643.603516 0.015625)"/>
    <use xlink:href="#DejaVuSans-67" transform="translate(1705.126953 0.015625)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(1768.603516 0.015625)"/>
    <use xlink:href="#DejaVuSans-6e" transform="translate(1830.126953 0.015625)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(1893.505859 0.015625)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(1955.029297 0.015625)"/>
    <use xlink:href="#DejaVuSans-61" transform="translate(1996.142578 0.015625)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(2057.421875 0.015625)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(2096.630859 0.015625)"/>
    <use xlink:href="#DejaVuSans-6f" transform="translate(2124.414062 0.015625)"/>
    <use xlink:href="#DejaVuSans-6e" transform="translate(2185.595703 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(2248.974609 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(2280.761719 0.015625)"/>
    <use xlink:href="#DejaVuSansDisplay-2022" transform="translate(2312.548828 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(2371.533203 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(2403.320312 0.015625)"/>
    <use xlink:href="#DejaVuSans-Oblique-3b7" transform="translate(2435.107422 0.015625)"/>
    <use xlink:href="#DejaVuSans-3d" transform="translate(2517.96875 0.015625)"/>
    <use xlink:href="#DejaVuSans-30" transform="translate(2621.240234 0.015625)"/>
    <use xlink:href="#DejaVuSans-2e" transform="translate(2684.863281 0.015625)"/>
    <use xlink:href="#DejaVuSans-39" transform="translate(2716.650391 0.015625)"/>
    <use xlink:href="#DejaVuSans-39" transform="translate(2780.273438 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(2843.896484 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(2875.683594 0.015625)"/>
    <use xlink:href="#DejaVuSansDisplay-2022" transform="translate(2907.470703 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(2966.455078 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(2998.242188 0.015625)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(3030.029297 0.015625)"/>
    <use xlink:href="#DejaVuSans-78" transform="translate(3091.552734 0.015625)"/>
    <use xlink:href="#DejaVuSans-61" transform="translate(3150.732422 0.015625)"/>
    <use xlink:href="#DejaVuSans-6d" transform="translate(3212.011719 0.015625)"/>
    <use xlink:href="#DejaVuSans-70" transform="translate(3309.423828 0.015625)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(3372.900391 0.015625)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(3400.683594 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(3462.207031 0.015625)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(3493.994141 0.015625)"/>
    <use xlink:href="#DejaVuSans-68" transform="translate(3533.203125 0.015625)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(3596.582031 0.015625)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(3637.695312 0.015625)"/>
    <use xlink:href="#DejaVuSans-73" transform="translate(3699.21875 0.015625)"/>
    <use xlink:href="#DejaVuSans-68" transform="translate(3751.318359 0.015625)"/>
    <use xlink:href="#DejaVuSans-6f" transform="translate(3814.697266 0.015625)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(3875.878906 0.015625)"/>
    <use xlink:href="#DejaVuSans-64" transform="translate(3903.662109 0.015625)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(3967.138672 0.015625)"/>
    <use xlink:href="#DejaVuSans-Oblique-6d" transform="translate(3998.925781 0.015625)"/>
    <use xlink:href="#DejaVuSans-3d" transform="translate(4115.820312 0.015625)"/>
    <use xlink:href="#DejaVuSans-31" transform="translate(4219.091797 0.015625)"/>
    <use xlink:href="#DejaVuSans-30" transform="translate(4282.714844 0.015625)"/>
    <use xlink:href="#DejaVuSans-30" transform="translate(4346.337891 0.015625)"/>
   </g>
  </g>
  <g id="text_26">
   <!-- Synthetic contribution values; utility calculated from Equation 1. Eligibility alone does not trigger replacement. -->
   <g style="fill: #64748b" transform="translate(176.510969 440.064) scale(0.092 -0.092)">
    <defs>
     <path id="DejaVuSans-53" d="M 3425 4513 
L 3425 3897 
Q 3066 4069 2747 4153 
Q 2428 4238 2131 4238 
Q 1616 4238 1336 4038 
Q 1056 3838 1056 3469 
Q 1056 3159 1242 3001 
Q 1428 2844 1947 2747 
L 2328 2669 
Q 3034 2534 3370 2195 
Q 3706 1856 3706 1288 
Q 3706 609 3251 259 
Q 2797 -91 1919 -91 
Q 1588 -91 1214 -16 
Q 841 59 441 206 
L 441 856 
Q 825 641 1194 531 
Q 1563 422 1919 422 
Q 2459 422 2753 634 
Q 3047 847 3047 1241 
Q 3047 1584 2836 1778 
Q 2625 1972 2144 2069 
L 1759 2144 
Q 1053 2284 737 2584 
Q 422 2884 422 3419 
Q 422 4038 858 4394 
Q 1294 4750 2059 4750 
Q 2388 4750 2728 4690 
Q 3069 4631 3425 4513 
z
" transform="scale(0.015625)"/>
     <path id="DejaVuSans-71" d="M 947 1747 
Q 947 1113 1208 752 
Q 1469 391 1925 391 
Q 2381 391 2643 752 
Q 2906 1113 2906 1747 
Q 2906 2381 2643 2742 
Q 2381 3103 1925 3103 
Q 1469 3103 1208 2742 
Q 947 2381 947 1747 
z
M 2906 525 
Q 2725 213 2448 61 
Q 2172 -91 1784 -91 
Q 1150 -91 751 415 
Q 353 922 353 1747 
Q 353 2572 751 3078 
Q 1150 3584 1784 3584 
Q 2172 3584 2448 3432 
Q 2725 3281 2906 2969 
L 2906 3500 
L 3481 3500 
L 3481 -1331 
L 2906 -1331 
L 2906 525 
z
" transform="scale(0.015625)"/>
    </defs>
    <use xlink:href="#DejaVuSans-53"/>
    <use xlink:href="#DejaVuSans-79" transform="translate(63.476562 0)"/>
    <use xlink:href="#DejaVuSans-6e" transform="translate(122.65625 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(186.035156 0)"/>
    <use xlink:href="#DejaVuSans-68" transform="translate(225.244141 0)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(288.623047 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(350.146484 0)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(389.355469 0)"/>
    <use xlink:href="#DejaVuSans-63" transform="translate(417.138672 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(472.119141 0)"/>
    <use xlink:href="#DejaVuSans-63" transform="translate(503.90625 0)"/>
    <use xlink:href="#DejaVuSans-6f" transform="translate(558.886719 0)"/>
    <use xlink:href="#DejaVuSans-6e" transform="translate(620.068359 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(683.447266 0)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(722.65625 0)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(763.769531 0)"/>
    <use xlink:href="#DejaVuSans-62" transform="translate(791.552734 0)"/>
    <use xlink:href="#DejaVuSans-75" transform="translate(855.029297 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(918.408203 0)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(957.617188 0)"/>
    <use xlink:href="#DejaVuSans-6f" transform="translate(985.400391 0)"/>
    <use xlink:href="#DejaVuSans-6e" transform="translate(1046.582031 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(1109.960938 0)"/>
    <use xlink:href="#DejaVuSans-76" transform="translate(1141.748047 0)"/>
    <use xlink:href="#DejaVuSans-61" transform="translate(1200.927734 0)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(1262.207031 0)"/>
    <use xlink:href="#DejaVuSans-75" transform="translate(1289.990234 0)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(1353.369141 0)"/>
    <use xlink:href="#DejaVuSans-73" transform="translate(1414.892578 0)"/>
    <use xlink:href="#DejaVuSans-3b" transform="translate(1466.992188 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(1500.683594 0)"/>
    <use xlink:href="#DejaVuSans-75" transform="translate(1532.470703 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(1595.849609 0)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(1635.058594 0)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(1662.841797 0)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(1690.625 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(1718.408203 0)"/>
    <use xlink:href="#DejaVuSans-79" transform="translate(1757.617188 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(1816.796875 0)"/>
    <use xlink:href="#DejaVuSans-63" transform="translate(1848.583984 0)"/>
    <use xlink:href="#DejaVuSans-61" transform="translate(1903.564453 0)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(1964.84375 0)"/>
    <use xlink:href="#DejaVuSans-63" transform="translate(1992.626953 0)"/>
    <use xlink:href="#DejaVuSans-75" transform="translate(2047.607422 0)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(2110.986328 0)"/>
    <use xlink:href="#DejaVuSans-61" transform="translate(2138.769531 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(2200.048828 0)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(2239.257812 0)"/>
    <use xlink:href="#DejaVuSans-64" transform="translate(2300.78125 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(2364.257812 0)"/>
    <use xlink:href="#DejaVuSans-66" transform="translate(2396.044922 0)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(2431.25 0)"/>
    <use xlink:href="#DejaVuSans-6f" transform="translate(2470.113281 0)"/>
    <use xlink:href="#DejaVuSans-6d" transform="translate(2531.294922 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(2628.707031 0)"/>
    <use xlink:href="#DejaVuSans-45" transform="translate(2660.494141 0)"/>
    <use xlink:href="#DejaVuSans-71" transform="translate(2723.677734 0)"/>
    <use xlink:href="#DejaVuSans-75" transform="translate(2787.154297 0)"/>
    <use xlink:href="#DejaVuSans-61" transform="translate(2850.533203 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(2911.8125 0)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(2951.021484 0)"/>
    <use xlink:href="#DejaVuSans-6f" transform="translate(2978.804688 0)"/>
    <use xlink:href="#DejaVuSans-6e" transform="translate(3039.986328 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(3103.365234 0)"/>
    <use xlink:href="#DejaVuSans-31" transform="translate(3135.152344 0)"/>
    <use xlink:href="#DejaVuSans-2e" transform="translate(3198.775391 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(3230.5625 0)"/>
    <use xlink:href="#DejaVuSans-45" transform="translate(3262.349609 0)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(3325.533203 0)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(3353.316406 0)"/>
    <use xlink:href="#DejaVuSans-67" transform="translate(3381.099609 0)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(3444.576172 0)"/>
    <use xlink:href="#DejaVuSans-62" transform="translate(3472.359375 0)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(3535.835938 0)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(3563.619141 0)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(3591.402344 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(3619.185547 0)"/>
    <use xlink:href="#DejaVuSans-79" transform="translate(3658.394531 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(3717.574219 0)"/>
    <use xlink:href="#DejaVuSans-61" transform="translate(3749.361328 0)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(3810.640625 0)"/>
    <use xlink:href="#DejaVuSans-6f" transform="translate(3838.423828 0)"/>
    <use xlink:href="#DejaVuSans-6e" transform="translate(3899.605469 0)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(3962.984375 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(4024.507812 0)"/>
    <use xlink:href="#DejaVuSans-64" transform="translate(4056.294922 0)"/>
    <use xlink:href="#DejaVuSans-6f" transform="translate(4119.771484 0)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(4180.953125 0)"/>
    <use xlink:href="#DejaVuSans-73" transform="translate(4242.476562 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(4294.576172 0)"/>
    <use xlink:href="#DejaVuSans-6e" transform="translate(4326.363281 0)"/>
    <use xlink:href="#DejaVuSans-6f" transform="translate(4389.742188 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(4450.923828 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(4490.132812 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(4521.919922 0)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(4561.128906 0)"/>
    <use xlink:href="#DejaVuSans-69" transform="translate(4602.242188 0)"/>
    <use xlink:href="#DejaVuSans-67" transform="translate(4630.025391 0)"/>
    <use xlink:href="#DejaVuSans-67" transform="translate(4693.501953 0)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(4756.978516 0)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(4818.501953 0)"/>
    <use xlink:href="#DejaVuSans-20" transform="translate(4859.615234 0)"/>
    <use xlink:href="#DejaVuSans-72" transform="translate(4891.402344 0)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(4930.265625 0)"/>
    <use xlink:href="#DejaVuSans-70" transform="translate(4991.789062 0)"/>
    <use xlink:href="#DejaVuSans-6c" transform="translate(5055.265625 0)"/>
    <use xlink:href="#DejaVuSans-61" transform="translate(5083.048828 0)"/>
    <use xlink:href="#DejaVuSans-63" transform="translate(5144.328125 0)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(5199.308594 0)"/>
    <use xlink:href="#DejaVuSans-6d" transform="translate(5260.832031 0)"/>
    <use xlink:href="#DejaVuSans-65" transform="translate(5358.244141 0)"/>
    <use xlink:href="#DejaVuSans-6e" transform="translate(5419.767578 0)"/>
    <use xlink:href="#DejaVuSans-74" transform="translate(5483.146484 0)"/>
    <use xlink:href="#DejaVuSans-2e" transform="translate(5522.355469 0)"/>
   </g>
  </g>
 </g>
 <defs>
  <clipPath id="p168f56fb69">
   <rect x="86.4" y="96.768" width="743.04" height="189.723739"/>
  </clipPath>
  <clipPath id="p557a631071">
   <rect x="86.4" y="329.3422" width="743.04" height="62.3378"/>
  </clipPath>
 </defs>
</svg>
"""


def draw_trace(group_id, points, style):
    commands = []
    for index, (age, y) in enumerate(points):
        x = format((AXIS_START_X + UPDATE_SPACING * age).normalize(), "f")
        command = "M" if index == 0 else "L"
        commands.append(f"{command} {x} {y} \n")
    path = "".join(commands)
    return (
        f'   <g id="{group_id}">\n'
        f'    <path d="{path}" clip-path="url(#{CLIP_ID})" style="{style}"/>\n'
        '   </g>\n'
    )


def render_svg():
    return "".join((
        SVG_HEADER_AND_UTILITY_AXES,
        draw_trace("line2d_20", CONTRIBUTION_POINTS, CONTRIBUTION_STYLE),
        draw_trace("line2d_21", UTILITY_POINTS, UTILITY_STYLE),
        UTILITY_PANEL_ANNOTATIONS,
        MATURITY_PANEL,
        FIGURE_LABELS_AND_CLOSE,
    ))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New SVG output path.")
    args = parser.parse_args()
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(render_svg())


if __name__ == "__main__":
    main()
