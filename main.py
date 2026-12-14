"""Write a product-swap formula with five explicit photographic defaults.

The filled clipper scene repeats every default so it can be pasted directly
into an image tool. Its last clause identifies the detail lost to glare.
Explicit UTF-8 bytes and one LF keep both sandbox runs identical.
"""

import os
from pathlib import Path


ENTRY = (
    "Template: Replace PRODUCT; keep bracketed defaults unless needed. "
    "Photograph [PRODUCT] with [LIGHT: large diffused softbox, 45deg left; white bounce right], "
    "[BACKGROUND: seamless white], [ANGLE: front three-quarter, 15deg above], "
    "[LENS: 85mm, f/8, ISO100], [STYLE: accurate catalog realism]. "
    "Center at 80% frame height; show the whole product, true color, crisp detail and contact shadow. Preserve markings. "
    "Example: steel nail clipper; large diffused softbox 45deg left, white bounce right; "
    "seamless white; front three-quarter, 15deg above; 85mm, f/8, ISO100; "
    "accurate catalog realism; centered 80%, complete outline, true color, crisp detail, contact shadow. "
    "Light skims the jaws; clipped highlights erase the cutting edge."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
