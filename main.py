"""Write a compact product-photo formula with locked photographic slots.

The formula includes one exclusion slot, a material branch, a repair rule,
and a scene-native filled example. Explicit UTF-8 bytes and one LF keep
sandbox runs identical.
"""

import os
from pathlib import Path


ENTRY = (
    "Formula: Replace PRODUCT; keep defaults. Shoot [PRODUCT] on "
    "[BACKGROUND: white sweep], [LIGHT: softbox 45deg left + white bounce right], "
    "[ANGLE: 3/4 front, 30deg above], [LENS: 85mm f/8 ISO100], "
    "[STYLE: ecommerce realism], centered at 75% frame height, crisp, true color, soft contact shadow. "
    "[EXCLUDE: glare, dark edges, clutter]. "
    "Material: glass/metal/fabric means shift light 20deg/30deg/40deg toward camera-left. "
    "Fix: if glare/dark edge, rotate light 15deg and reshoot. "
    "Filled: On a white sweep, a small yellow-black tape measure rests beneath upper-left "
    "light 45deg, white card opposite; camera 30deg above and 3/4 front; 85mm f/8 ISO100; "
    "centered at 75% in realistic online-shop catalog style, no glare, dark edges, or clutter; "
    "soft shadow beneath."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
