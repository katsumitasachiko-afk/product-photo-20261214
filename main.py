"""Create a deterministic, paste-ready product-photo submission.

The prompt is assembled from literal fragments so camera choices, conditional
material handling, and the concrete example remain exact. Running this file
writes exactly one UTF-8 entry.txt artifact with one terminal newline.
"""

import os
from pathlib import Path

# Each tuple member is a literal prompt fragment; joining adds no separators.
PROMPT_FRAGMENTS = (
    "Formula: Replace PRODUCT; keep defaults. Shoot [PRODUCT] on ",
    "[BACKGROUND: white sweep], [LIGHT: softbox 45deg left + white bounce right], ",
    "[ANGLE: 3/4 front, 30deg above], [LENS: 85mm f/8 ISO100], ",
    "[STYLE: ecommerce realism], centered at 75% frame height, crisp, true color, soft contact shadow. ",
    "[EXCLUDE: glare, dark edges, clutter]. ",
    "Material: glass/metal/fabric means shift light 20deg/30deg/40deg toward camera-left. ",
    "Fix: if glare/dark edge, rotate light 15deg and reshoot. ",
    "Filled: On a white sweep, a small yellow-black tape measure rests beneath upper-left ",
    "light 45deg, white card opposite; camera 30deg above and 3/4 front; 85mm f/8 ISO100; ",
    "centered at 75% in realistic online-shop catalog style, no glare, dark edges, or clutter; ",
    "soft shadow beneath.",
)

# Public artifact payload consumed by the harness and local checks.
ENTRY = "".join(PROMPT_FRAGMENTS)
ARTIFACT_FILENAME = "entry.txt"


def write_entry(destination):
    """Create the destination directory, write the entry, and return its path."""
    output_directory = Path(destination)
    output_directory.mkdir(parents=True, exist_ok=True)
    output_path = output_directory / ARTIFACT_FILENAME
    output_path.write_bytes((ENTRY + "\n").encode("utf-8"))
    return output_path


def main():
    """Write the artifact to MAKEFUN_OUTPUT_DIR or the default directory."""
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(destination)


if __name__ == "__main__":
    main()
