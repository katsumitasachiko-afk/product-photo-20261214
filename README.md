# product-photo-20261214

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=product-photo-20261214)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/katsumitasachiko-afk/product-photo-20261214/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=rank_badge&utm_campaign=product-photo-20261214)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/katsumitasachiko-afk/product-photo-20261214/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=reward_badge&utm_campaign=product-photo-20261214)

A compact, reusable e-commerce photography formula locks the background, lighting, angle, lens, style, framing, and exclusion choices with concrete defaults. One material branch adjusts the light for glass, metal, or fabric, and one repair rule handles glare or a dark edge. The filled example resolves those settings as a small yellow-black tape-measure scene instead of repeating the template. Replace PRODUCT to reuse the setup. The program emits deterministic text for an image tool; the research documents the structural fix and the blind-field evidence limits.

Current entry:

```text
Formula: Replace PRODUCT; keep defaults. Shoot [PRODUCT] on [BACKGROUND: white sweep], [LIGHT: softbox 45deg left + white bounce right], [ANGLE: 3/4 front, 30deg above], [LENS: 85mm f/8 ISO100], [STYLE: ecommerce realism], centered at 75% frame height, crisp, true color, soft contact shadow. [EXCLUDE: glare, dark edges, clutter]. Material: glass/metal/fabric means shift light 20deg/30deg/40deg toward camera-left. Fix: if glare/dark edge, rotate light 15deg and reshoot. Filled: On a white sweep, a small yellow-black tape measure rests beneath upper-left light 45deg, white card opposite; camera 30deg above and 3/4 front; 85mm f/8 ISO100; centered at 75% in realistic online-shop catalog style, no glare, dark edges, or clutter; soft shadow beneath.
```

Run with Python 3; only the standard library is required, with no network access:

```sh
python3 main.py
```

The default destination is `/output/entry.txt`. For a local destination:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

Output specification: UTF-8 text, **755 characters / 755 bytes including exactly one terminal LF**, 108 whitespace-delimited words. The text is deterministic, under 115 words, and **755/780 = 0.967949**, within both the API gate and the requested 750–764-character range. Output directories are created as needed. See [RESEARCH.md](RESEARCH.md) for the candidate audit and structural-fix record.

MIT licensed. This repository prepares the artifact; submission is handled separately.
