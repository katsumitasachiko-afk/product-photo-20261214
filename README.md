# product-photo-20261214

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=product-photo-20261214)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/katsumitasachiko-afk/product-photo-20261214/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=rank_badge&utm_campaign=product-photo-20261214)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/katsumitasachiko-afk/product-photo-20261214/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=reward_badge&utm_campaign=product-photo-20261214)

A reusable e-commerce photography prompt with five explicit slots for lighting, background, angle, lens, and style. Defaults define a diffused 45-degree softbox, white bounce and seamless background, a three-quarter view, and an 85mm lens at f/8. A filled steel nail clipper example ends with a concrete detail-preservation cue: “Light skims the jaws; clipped highlights erase the cutting edge.” Replace PRODUCT to reuse the setup. The program emits text for an image tool; the research documents the selection and the blind-field evidence limits.

Run with Python 3; only the standard library is required, with no network access:

```sh
python3 main.py
```

The default destination is `/output/entry.txt`. For a local destination:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

Output specification: UTF-8 text, **726 characters / 726 bytes including exactly one terminal LF**, 98 whitespace-delimited words. The text is deterministic, below 120 words, and within both the 780-character gate and the requested 702–764-character range. Output directories are created as needed. See [RESEARCH.md](RESEARCH.md) for the ten candidates and criterion audit.

MIT licensed. This repository prepares the artifact; submission is handled separately.
