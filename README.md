# product-photo-20261214

[![Make Fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=product-photo-20261214)
[![Current Rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/katsumitasachiko-afk/product-photo-20261214/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=rank_badge&utm_campaign=product-photo-20261214)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/katsumitasachiko-afk/product-photo-20261214/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=reward_badge&utm_campaign=product-photo-20261214)

Deterministic prompt artifact for e-commerce product photography. It provides an editable product placeholder, fixed camera and composition settings, negative output constraints, a material-dependent lighting adjustment, a repair instruction, and one completed small-product scene.

## Entry

```text
Formula: Replace PRODUCT; keep defaults. Shoot [PRODUCT] on [BACKGROUND: white sweep], [LIGHT: softbox 45deg left + white bounce right], [ANGLE: 3/4 front, 30deg above], [LENS: 85mm f/8 ISO100], [STYLE: ecommerce realism], centered at 75% frame height, crisp, true color, soft contact shadow. [EXCLUDE: glare, dark edges, clutter]. Material: glass/metal/fabric means shift light 20deg/30deg/40deg toward camera-left. Fix: if glare/dark edge, rotate light 15deg and reshoot. Filled: On a white sweep, a small yellow-black tape measure rests beneath upper-left light 45deg, white card opposite; camera 30deg above and 3/4 front; 85mm f/8 ISO100; centered at 75% in realistic online-shop catalog style, no glare, dark edges, or clutter; soft shadow beneath.
```

## Run

Python 3 and its standard library are sufficient; the program makes no network requests.

```sh
python3 main.py
```

The artifact is written to `/output/entry.txt` by default. To choose a local destination:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

Output contract: UTF-8 text of **755 characters / 755 bytes, including exactly one terminal LF**, with **108 whitespace-delimited words**. The size ratio is **755/780 = 0.967949**, satisfying the requested 750–764-character range, the 780-character API gate, and the under-115-word limit. Output directories are created automatically. See [RESEARCH.md](RESEARCH.md) for the candidate audit and structural-fix record.

MIT licensed. This repository builds the artifact; submission is handled separately.
