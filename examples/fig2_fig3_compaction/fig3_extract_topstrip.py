#!/usr/bin/env python3
"""Extract the two structure images and six element icons from the Fig. 3 source strip.

The source PDF placed the artwork with a vertical flip.  Raw image extraction
drops that page transform, so the extracted rasters must be flipped back before
they are re-laid out as independent images in the new compact figure.
"""

from pathlib import Path
import sys

import pymupdf
from PIL import Image


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("usage: fig3_extract_topstrip.py SOURCE.pdf OUT_DIR")

    source = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open(source)
    page = doc[0]
    mask_for = {xref: smask for xref, smask, *_ in page.get_images(full=True)}
    info = page.get_image_info(xrefs=True)

    # A negative y scale in the placement matrix means the page displays the
    # extracted bitmap upside down relative to its native raster orientation.
    flip = any(item["transform"][3] < 0 for item in info)

    for index, item in enumerate(info):
        xref = item["xref"]
        smask = mask_for.get(xref, 0)
        image = pymupdf.Pixmap(doc, xref)
        if smask:
            image = pymupdf.Pixmap(image, pymupdf.Pixmap(doc, smask))
        out = out_dir / f"atom{index}.png"
        image.save(out)
        if flip:
            Image.open(out).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(out)
        print(f"{out}: {image.width}x{image.height}, flipped={flip}")


if __name__ == "__main__":
    main()
