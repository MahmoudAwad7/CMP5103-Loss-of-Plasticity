"""Regenerate the supplied Figure 2 layout with verified local MNIST pixels."""

import argparse
from base64 import b64encode
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from struct import pack
from textwrap import fill

import numpy as np
from PIL import Image


# Supplied vector layout with placeholders for the six rendered MNIST panels.
SVG_LAYOUT = """<?xml version="1.0" encoding="utf-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
  "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<svg xmlns:xlink="http://www.w3.org/1999/xlink" width="777.6pt" height="446.4pt" viewBox="0 0 777.6 446.4" xmlns="http://www.w3.org/2000/svg" version="1.1">
 <metadata>
  <rdf:RDF xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:cc="http://creativecommons.org/ns#" xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
   <cc:Work>
    <dc:type rdf:resource="http://purl.org/dc/dcmitype/StillImage"/>
    <dc:date>2026-12-01T06:32:20.155142</dc:date>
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
L 777.6 446.4 
L 777.6 0 
L 0 0 
z
" style="fill: #ffffff"/>
  </g>
  <g id="axes_1">
   <g id="patch_2">
    <path d="M 134.136 232.128 
L 262.44 232.128 
L 262.44 103.824 
L 134.136 103.824 
z
" style="fill: #ffffff"/>
   </g>
   <g clip-path="url(#pc4a5411df4)">
    <image xlink:href="@@MNIST_IMAGE_0@@" id="image86948bc477" transform="scale(1 -1) translate(0 -128.4)" x="134.136" y="-103.728" width="128.4" height="128.4"/>
   </g>
   <g id="matplotlib.axis_1"/>
   <g id="matplotlib.axis_2"/>
  </g>
  <g id="axes_2">
   <g id="patch_3">
    <path d="M 134.136 370.512 
L 262.44 370.512 
L 262.44 242.208 
L 134.136 242.208 
z
" style="fill: #ffffff"/>
   </g>
   <g clip-path="url(#p959f1ec08d)">
    <image xlink:href="@@MNIST_IMAGE_1@@" id="imagecd4fb5fea8" transform="scale(1 -1) translate(0 -128.4)" x="134.136" y="-242.112" width="128.4" height="128.4"/>
   </g>
   <g id="matplotlib.axis_3"/>
   <g id="matplotlib.axis_4"/>
  </g>
  <g id="axes_3">
   <g id="patch_4">
    <path d="M 344.088 232.128 
L 472.392 232.128 
L 472.392 103.824 
L 344.088 103.824 
z
" style="fill: #ffffff"/>
   </g>
   <g clip-path="url(#p3067e38353)">
    <image xlink:href="@@MNIST_IMAGE_2@@" id="image3082a93433" transform="scale(1 -1) translate(0 -128.4)" x="344.088" y="-103.728" width="128.4" height="128.4"/>
   </g>
   <g id="matplotlib.axis_5"/>
   <g id="matplotlib.axis_6"/>
  </g>
  <g id="axes_4">
   <g id="patch_5">
    <path d="M 344.088 370.512 
L 472.392 370.512 
L 472.392 242.208 
L 344.088 242.208 
z
" style="fill: #ffffff"/>
   </g>
   <g clip-path="url(#pe0863e1d3c)">
    <image xlink:href="@@MNIST_IMAGE_3@@" id="image7e9318ce04" transform="scale(1 -1) translate(0 -128.4)" x="344.088" y="-242.112" width="128.4" height="128.4"/>
   </g>
   <g id="matplotlib.axis_7"/>
   <g id="matplotlib.axis_8"/>
  </g>
  <g id="axes_5">
   <g id="patch_6">
    <path d="M 554.04 232.128 
L 682.344 232.128 
L 682.344 103.824 
L 554.04 103.824 
z
" style="fill: #ffffff"/>
   </g>
   <g clip-path="url(#p9b54e950ea)">
    <image xlink:href="@@MNIST_IMAGE_4@@" id="image7d2ba6a2e7" transform="scale(1 -1) translate(0 -128.4)" x="554.04" y="-103.728" width="128.4" height="128.4"/>
   </g>
   <g id="matplotlib.axis_9"/>
   <g id="matplotlib.axis_10"/>
  </g>
  <g id="axes_6">
   <g id="patch_7">
    <path d="M 554.04 370.512 
L 682.344 370.512 
L 682.344 242.208 
L 554.04 242.208 
z
" style="fill: #ffffff"/>
   </g>
   <g clip-path="url(#pd23487dc5f)">
    <image xlink:href="@@MNIST_IMAGE_5@@" id="image4ae45f392a" transform="scale(1 -1) translate(0 -128.4)" x="554.04" y="-242.112" width="128.4" height="128.4"/>
   </g>
   <g id="matplotlib.axis_11"/>
   <g id="matplotlib.axis_12"/>
  </g>
  <g id="text_1">
   <text style="font-weight: 700; font-size: 18px; font-family: 'DejaVu Sans'; text-anchor: middle" x="388.8" y="31.533187" transform="rotate(-0 388.8 31.533187)">Creating tasks with pixel permutations</text>
  </g>
  <g id="text_2">
   <text style="font-weight: 700; font-size: 13px; font-family: 'DejaVu Sans'; text-anchor: middle" x="198.288" y="62.496" transform="rotate(-0 198.288 62.496)">Original MNIST</text>
  </g>
  <g id="text_3">
   <text style="font-size: 10px; font-family: 'DejaVu Sans'; text-anchor: middle; fill: #595959" x="198.288" y="81.2448" transform="rotate(-0 198.288 81.2448)">Reference pixel order</text>
  </g>
  <g id="text_4">
   <text style="font-weight: 700; font-size: 13px; font-family: 'DejaVu Sans'; text-anchor: middle" x="408.24" y="62.496" transform="rotate(-0 408.24 62.496)">Task 1</text>
  </g>
  <g id="text_5">
   <text style="font-size: 10px; font-family: 'DejaVu Sans'; text-anchor: middle; fill: #595959" x="408.24" y="81.2448" transform="rotate(-0 408.24 81.2448)">Fixed permutation π₁</text>
  </g>
  <g id="text_6">
   <text style="font-weight: 700; font-size: 13px; font-family: 'DejaVu Sans'; text-anchor: middle" x="618.192" y="62.496" transform="rotate(-0 618.192 62.496)">Task 2</text>
  </g>
  <g id="text_7">
   <text style="font-size: 10px; font-family: 'DejaVu Sans'; text-anchor: middle; fill: #595959" x="618.192" y="81.2448" transform="rotate(-0 618.192 81.2448)">Fixed permutation π₂</text>
  </g>
  <g id="text_8">
   <text style="font-weight: 700; font-size: 12px; font-family: 'DejaVu Sans'; text-anchor: middle" x="85.536" y="170.71125" transform="rotate(-0 85.536 170.71125)">Label = 7</text>
  </g>
  <g id="text_9">
   <text style="font-weight: 700; font-size: 12px; font-family: 'DejaVu Sans'; text-anchor: middle" x="85.536" y="309.09525" transform="rotate(-0 85.536 309.09525)">Label = 5</text>
  </g>
  <g id="text_10">
   <text style="font-size: 18px; font-family: 'DejaVu Sans'; text-anchor: middle; fill: #666666" x="303.264" y="67.462875" transform="rotate(-0 303.264 67.462875)">→</text>
  </g>
  <g id="text_11">
   <text style="font-size: 18px; font-family: 'DejaVu Sans'; text-anchor: middle; fill: #666666" x="513.216" y="67.462875" transform="rotate(-0 513.216 67.462875)">→</text>
  </g>
  <g id="text_12">
   <text style="font-weight: 500; font-size: 11px; font-family: 'DejaVu Sans'; text-anchor: middle" x="408.24" y="397.7424" transform="rotate(-0 408.24 397.7424)">Each task applies its own fixed permutation to the original images.</text>
  </g>
  <g id="text_13">
   <text style="font-size: 10px; font-family: 'DejaVu Sans'; text-anchor: middle; fill: #4c4c4c" x="408.24" y="416.9376" transform="rotate(-0 408.24 416.9376)">All 784 pixel values and the class labels are preserved; only pixel positions change.</text>
  </g>
  <g id="text_14">
   <text style="font-size: 9px; font-family: 'DejaVu Sans'; text-anchor: middle; fill: #666666" x="408.24" y="434.7936" transform="rotate(-0 408.24 434.7936)">Real MNIST samples (test #0 and train #0) · Illustrative permutations, not experimental results.</text>
  </g>
 </g>
 <defs>
  <clipPath id="pc4a5411df4">
   <rect x="134.136" y="103.824" width="128.304" height="128.304"/>
  </clipPath>
  <clipPath id="p959f1ec08d">
   <rect x="134.136" y="242.208" width="128.304" height="128.304"/>
  </clipPath>
  <clipPath id="p3067e38353">
   <rect x="344.088" y="103.824" width="128.304" height="128.304"/>
  </clipPath>
  <clipPath id="pe0863e1d3c">
   <rect x="344.088" y="242.208" width="128.304" height="128.304"/>
  </clipPath>
  <clipPath id="p9b54e950ea">
   <rect x="554.04" y="103.824" width="128.304" height="128.304"/>
  </clipPath>
  <clipPath id="pd23487dc5f">
   <rect x="554.04" y="242.208" width="128.304" height="128.304"/>
  </clipPath>
 </defs>
</svg>
"""


def read_mnist_sample(raw, split, count, label, expected_hash):
    """Read and verify zero-based sample 0 from a local IDX image/label pair."""
    with (raw / f"{split}-images-idx3-ubyte").open("rb") as stream:
        image_header = stream.read(16)
        pixels = stream.read(784)
    with (raw / f"{split}-labels-idx1-ubyte").open("rb") as stream:
        label_header = stream.read(8)
        label_byte = stream.read(1)

    if image_header != pack(">IIII", 2051, count, 28, 28):
        raise ValueError(f"Unexpected IDX image header for {split}")
    if label_header != pack(">II", 2049, count) or label_byte != bytes([label]):
        raise ValueError(f"Unexpected IDX label record for {split} sample 0")
    if sha256(pixels).hexdigest() != expected_hash:
        raise ValueError(f"MNIST pixels do not match the verified {split} sample 0")
    return np.frombuffer(pixels, dtype=np.uint8)


def png_uri(pixels):
    # The existing SVG transform flips the embedded PNG vertically for display.
    image = Image.fromarray(pixels.reshape(28, 28)[::-1])
    image = image.resize((535, 535), Image.Resampling.NEAREST)
    output = BytesIO()
    image.save(output, format="PNG")
    encoded = fill(b64encode(output.getvalue()).decode("ascii"), width=76)
    return "data:image/png;base64,\n" + encoded


def render_svg(raw):
    samples = np.stack([
        read_mnist_sample(raw, "t10k", 10_000, 7,
                          "8f6a418c9a639f9e14e96feca47a97df2a35a0a68ae2875431c5c80e05536941"),
        read_mnist_sample(raw, "train", 60_000, 5,
                          "23ceaef5eb61f0e70d64ac18fdf0f60df3d5971cf30bbadac7b6ebf07f782d2c"),
    ])
    rng = np.random.default_rng(42)
    task_1 = rng.permutation(784)
    task_2 = rng.permutation(784)
    panels = (samples, samples[:, task_1], samples[:, task_2])

    svg = SVG_LAYOUT
    for column, panel in enumerate(panels):
        for row, pixels in enumerate(panel):
            svg = svg.replace(f"@@MNIST_IMAGE_{2 * column + row}@@", png_uri(pixels), 1)
    return svg


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mnist-raw", required=True, type=Path,
                        help="directory containing the extracted MNIST IDX files")
    parser.add_argument("--output", required=True, type=Path,
                        help="new SVG file to write")
    args = parser.parse_args()

    svg = render_svg(args.mnist_raw)
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(svg)


if __name__ == "__main__":
    main()
