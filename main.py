"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

FORMULA = (
    'FORMULA \u2014 swap only [PRODUCT: color+material+item]: '
    '"Studio e-commerce photo of [PRODUCT]. '
    "FRAME: [centered, filling 80% of a square frame, nothing cropped]. "
    "BACKGROUND: [seamless pure-white sweep, no horizon]. "
    "ANGLE: [three-quarter, 30\u00b0 turn, camera 15\u00b0 above]. "
    "LENS: [85mm, f/8, sharp front to back]. "
    "LIGHTING: [softbox upper-left, fill card right, even exposure, "
    "soft shadow beneath]. "
    "STYLE: [clean commercial catalog, true color, crisp texture; "
    'no props, text, hands, or reflections]."'
)

EXAMPLE = (
    'EXAMPLE: "Studio e-commerce photo of a matte sage ceramic mug, '
    "handle right, centered on a pure-white sweep, three-quarter view "
    "from 15\u00b0 above, 85mm at f/8, softbox upper-left with fill card "
    "right, soft shadow beneath, clean catalog style, true color, "
    'no props or text."'
)

ENTRY = FORMULA + "\n" + EXAMPLE


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

