# The Product Photo Prompt Formula: research

Research completed before repository construction on 2026-12-14. Sources: coordinator-verified `brief.txt`, `competition.json`, `requirements.json`, and `leaderboard.json` in this work directory. No other repositories were read. No live scoring or image generation was performed.

## 1 Requirements + gate

Deliver one reusable image prompt template and one filled example on a specific small product, under 120 words combined. Explicitly resolve lighting, background, camera angle, lens, and style. Replacing the product must not require rewriting the setup. The program must write nonblank UTF-8 `/output/entry.txt`, 1–780 characters; the sealed gate assigns Valid 1 or 0, and invalid entries receive no rate or prize.

User's stricter target is 702–764 characters including the terminal newline, preferably 700–760, with a concrete number, visible action/damage, and a final concrete consequence. Every candidate below meets those length and format constraints. Photographic numbers provide the working-number requirement. Damage means lost detail in the rendered photograph, not deliberate damage to merchandise. Do not add a narrative joke that competes with the photographic brief.

## 2 RANK: blind field, saturation, inferred winner pattern

At the supplied fetch: 1,342 submissions; only 1,342 rival titles are visible. Rival entry texts, scores, and ranks are withheld. `leaderboard.json` has `metrics_withheld: true`, `scores_visible: false`, and no entries. There is no observed winning formula or evidence that our candidate beats any rival.

Title counts include formula 941, product 820, photo 739, prompt 456, studio 440, swap 260, locked 173, slot 151, mug 89, brackets 79, sage 47, and softbox 41. Generic slot/swap wording and sage mug/bottle examples are crowded. This is title saturation, not proof of the contents of competing prompts.

Inferred winner pattern from the ordered brief: an obvious template/example pair; all five photographic choices explicitly labeled with usable defaults; one product substitution; a physically plausible example; concise instructions protecting sellable detail. Numerical geometry and lens settings are useful specificity, not a novelty claim. Differentiate through an uncommon small object and the visible failure that would misrepresent its function.

Three-word angle saturation check: **clipper / skims / erase**. None appears in the supplied top-title-word list or sample titles; absence from that excerpt does not establish absence across all rival titles or entries.

## 3 RULES: gate, resolution, quota, blind rounds, Force_Last, ties

Free entry (`entryFeeUsd: null`), open at the supplied fetch; $2 escrow, ten paid places. Published 2026-12-14 00:05 UTC; closes 2026-12-15 06:05 UTC. At most five submissions per entrant per UTC day. `Force_Last` uses the latest receipted entry before deadline unless the entrant explicitly selects an earlier finished entry; the final does not automatically choose one's best score. This session builds only: no commit and no submission.

Blind rounds are scheduled for 2026-12-14 10:05 UTC, 2026-12-14 20:05 UTC, and 2026-12-15 06:05 UTC. No rank or score was visible at the supplied fetch; personal round results and limited neighbors are separate authenticated views. Do not infer a current rank.

Programs run twice without network and their output is gated. The final admits the top 500 rated entrants by development standings, plus eligible unrated entries and house bots; the latest judged blind round supplies the development standings while blind rounds run. Final games are fresh: three Swiss rounds with fixed house texts, then all pairs among the top 12 eligible entries. Playoff participants place above nonparticipants; judged final entries place above cut entries. Bradley–Terry fitting determines the reported expected win share. Exact rate ties use playoff wins between tied entries, then smaller byte size, then earlier receipt. Byte-identical entries share one field member/rate, with earlier receipt ahead. Overlapping uncertainty intervals do not change places.

Final checks rerun programs, regrade would-be winners, and scan for copies before resolution. Prizes are escrow claims to the signing wallet. The coordinator handles transcripts, bundle/check, signing, and submission; this build does not perform those actions.

## 4 Make Fun judging persona + mechanics

Persona: a commercial product photographer writing image prompts for online stores. Published model routing is `z-ai/glm-5.3-flash` on OpenRouter; the sealed house block records superbot with high reasoning effort and up to 12,100 output tokens including reasoning. These are supplied rule facts, not an independent model test.

Each pair is judged in both A/B orders. Every verdict must choose one entry with margin 1–5; the winning call receives 0.5 + margin/10, the other the remainder. The game's score averages the two calls. A missing verdict is retried once; recorded verdicts are final. The judge goes through criteria in priority order, accepting a later distinction only when much larger. Plain usability therefore matters more than decorative novelty. The candidate scores below are editorial estimates, not model outputs or predicted leaderboard rates.

## 5 Candidates: ten compliant entries and selection

Each block below is the complete candidate text. Character counts include exactly one final LF; words use whitespace splitting. Scores C1–C5 are subjective 1–5 assessments of (1) formula/example identity, (2) locked photographic slots, (3) product-swap reuse, (4) shootable example, and (5) immediate clarity. All candidates share the same explicit five-slot scaffold to make the object/failure comparison fair. A score of 5 indicates strong compliance, not proven superiority to rivals.

### 1. Cutting Edge

726 characters; 98 words; C1–C5: 5/5/5/5/5. Winner: common sellable object, an unmistakable working edge, and a plausible specular failure. Risk: generic lighting can still need adjustment for polished metal; the final clause directs attention to that issue.

```text
Template: Replace PRODUCT; keep bracketed defaults unless needed. Photograph [PRODUCT] with [LIGHT: large diffused softbox, 45deg left; white bounce right], [BACKGROUND: seamless white], [ANGLE: front three-quarter, 15deg above], [LENS: 85mm, f/8, ISO100], [STYLE: accurate catalog realism]. Center at 80% frame height; show the whole product, true color, crisp detail and contact shadow. Preserve markings. Example: steel nail clipper; large diffused softbox 45deg left, white bounce right; seamless white; front three-quarter, 15deg above; 85mm, f/8, ISO100; accurate catalog realism; centered 80%, complete outline, true color, crisp detail, contact shadow. Light skims the jaws; clipped highlights erase the cutting edge.
```

### 2. Measured Teeth

727 characters; 98 words; C1–C5: 5/5/5/4/4. Top alternative. Risk: a sharpener has a blade rather than obvious teeth; the final instruction is anatomically less precise.

```text
Template: Replace PRODUCT; keep bracketed defaults unless needed. Photograph [PRODUCT] with [LIGHT: large diffused softbox, 45deg left; white bounce right], [BACKGROUND: seamless white], [ANGLE: front three-quarter, 15deg above], [LENS: 85mm, f/8, ISO100], [STYLE: accurate catalog realism]. Center at 80% frame height; show the whole product, true color, crisp detail and contact shadow. Preserve markings. Example: brass pencil sharpener; large diffused softbox 45deg left, white bounce right; seamless white; front three-quarter, 15deg above; 85mm, f/8, ISO100; accurate catalog realism; centered 80%, complete outline, true color, crisp detail, contact shadow. Light skims the teeth; glare erases the blade's cutting edge.
```

### 3. Readable Knurl

716 characters; 96 words; C1–C5: 5/5/5/5/4. Top alternative. Risk: deleted needle grip is a functional inference; dimples are less immediately recognizable than clipper jaws.

```text
Template: Replace PRODUCT; keep bracketed defaults unless needed. Photograph [PRODUCT] with [LIGHT: large diffused softbox, 45deg left; white bounce right], [BACKGROUND: seamless white], [ANGLE: front three-quarter, 15deg above], [LENS: 85mm, f/8, ISO100], [STYLE: accurate catalog realism]. Center at 80% frame height; show the whole product, true color, crisp detail and contact shadow. Preserve markings. Example: steel thimble; large diffused softbox 45deg left, white bounce right; seamless white; front three-quarter, 15deg above; 85mm, f/8, ISO100; accurate catalog realism; centered 80%, complete outline, true color, crisp detail, contact shadow. Light skims the dimples; smoothing deletes the needle grip.
```

### 4. Zip Teeth

718 characters; 98 words; C1–C5: 5/5/4/3/4. Risk: a zipper pull alone has no teeth; this example needs a whole zipper and weakens specificity.

```text
Template: Replace PRODUCT; keep bracketed defaults unless needed. Photograph [PRODUCT] with [LIGHT: large diffused softbox, 45deg left; white bounce right], [BACKGROUND: seamless white], [ANGLE: front three-quarter, 15deg above], [LENS: 85mm, f/8, ISO100], [STYLE: accurate catalog realism]. Center at 80% frame height; show the whole product, true color, crisp detail and contact shadow. Preserve markings. Example: brass zipper pull; large diffused softbox 45deg left, white bounce right; seamless white; front three-quarter, 15deg above; 85mm, f/8, ISO100; accurate catalog realism; centered 80%, complete outline, true color, crisp detail, contact shadow. Light skims the teeth; merged edges seal the zipper shut.
```

### 5. Grip Ridges

715 characters; 97 words; C1–C5: 5/5/5/5/4. Top alternative. Risk: preserving dark ridges needs stronger fill than some other products; less distinctive consequence.

```text
Template: Replace PRODUCT; keep bracketed defaults unless needed. Photograph [PRODUCT] with [LIGHT: large diffused softbox, 45deg left; white bounce right], [BACKGROUND: seamless white], [ANGLE: front three-quarter, 15deg above], [LENS: 85mm, f/8, ISO100], [STYLE: accurate catalog realism]. Center at 80% frame height; show the whole product, true color, crisp detail and contact shadow. Preserve markings. Example: black bottle cap; large diffused softbox 45deg left, white bounce right; seamless white; front three-quarter, 15deg above; 85mm, f/8, ISO100; accurate catalog realism; centered 80%, complete outline, true color, crisp detail, contact shadow. Light skims the ridges; crushed shadows erase the grip.
```

### 6. Eye Open

725 characters; 99 words; C1–C5: 5/5/5/4/4. Risk: a tiny needle eye may need macro optics rather than the default 85mm framing.

```text
Template: Replace PRODUCT; keep bracketed defaults unless needed. Photograph [PRODUCT] with [LIGHT: large diffused softbox, 45deg left; white bounce right], [BACKGROUND: seamless white], [ANGLE: front three-quarter, 15deg above], [LENS: 85mm, f/8, ISO100], [STYLE: accurate catalog realism]. Center at 80% frame height; show the whole product, true color, crisp detail and contact shadow. Preserve markings. Example: steel sewing needle; large diffused softbox 45deg left, white bounce right; seamless white; front three-quarter, 15deg above; 85mm, f/8, ISO100; accurate catalog realism; centered 80%, complete outline, true color, crisp detail, contact shadow. Light skims the shaft; a filled eye leaves nowhere for thread.
```

### 7. Stamp Face

717 characters; 97 words; C1–C5: 5/5/4/3/4. Risk: showing numerals requires orienting the stamp face; the default view leaves that unresolved.

```text
Template: Replace PRODUCT; keep bracketed defaults unless needed. Photograph [PRODUCT] with [LIGHT: large diffused softbox, 45deg left; white bounce right], [BACKGROUND: seamless white], [ANGLE: front three-quarter, 15deg above], [LENS: 85mm, f/8, ISO100], [STYLE: accurate catalog realism]. Center at 80% frame height; show the whole product, true color, crisp detail and contact shadow. Preserve markings. Example: rubber date stamp; large diffused softbox 45deg left, white bounce right; seamless white; front three-quarter, 15deg above; 85mm, f/8, ISO100; accurate catalog realism; centered 80%, complete outline, true color, crisp detail, contact shadow. Light skims the numerals; smeared edges change the date.
```

### 8. Thread Count

720 characters; 99 words; C1–C5: 5/5/5/5/4. Top alternative. Risk: the pin comparison is vivid but overstates how much detail loss changes appearance.

```text
Template: Replace PRODUCT; keep bracketed defaults unless needed. Photograph [PRODUCT] with [LIGHT: large diffused softbox, 45deg left; white bounce right], [BACKGROUND: seamless white], [ANGLE: front three-quarter, 15deg above], [LENS: 85mm, f/8, ISO100], [STYLE: accurate catalog realism]. Center at 80% frame height; show the whole product, true color, crisp detail and contact shadow. Preserve markings. Example: steel screw; large diffused softbox 45deg left, white bounce right; seamless white; front three-quarter, 15deg above; 85mm, f/8, ISO100; accurate catalog realism; centered 80%, complete outline, true color, crisp detail, contact shadow. Light skims the threads; merged ridges turn the screw into a pin.
```

### 9. Key Teeth

717 characters; 98 words; C1–C5: 5/5/5/5/4. Top alternative. Risk: the locked-door consequence concerns an imagined altered key; the clipper ending stays directly in the image.

```text
Template: Replace PRODUCT; keep bracketed defaults unless needed. Photograph [PRODUCT] with [LIGHT: large diffused softbox, 45deg left; white bounce right], [BACKGROUND: seamless white], [ANGLE: front three-quarter, 15deg above], [LENS: 85mm, f/8, ISO100], [STYLE: accurate catalog realism]. Center at 80% frame height; show the whole product, true color, crisp detail and contact shadow. Preserve markings. Example: brass house key; large diffused softbox 45deg left, white bounce right; seamless white; front three-quarter, 15deg above; 85mm, f/8, ISO100; accurate catalog realism; centered 80%, complete outline, true color, crisp detail, contact shadow. Light skims the teeth; rounded cuts leave the door locked.
```

### 10. Latch Detail

716 characters; 97 words; C1–C5: 5/5/5/4/4. Risk: a polished closed gate already appears joined; the example does not specify a revealing gate position.

```text
Template: Replace PRODUCT; keep bracketed defaults unless needed. Photograph [PRODUCT] with [LIGHT: large diffused softbox, 45deg left; white bounce right], [BACKGROUND: seamless white], [ANGLE: front three-quarter, 15deg above], [LENS: 85mm, f/8, ISO100], [STYLE: accurate catalog realism]. Center at 80% frame height; show the whole product, true color, crisp detail and contact shadow. Preserve markings. Example: steel carabiner; large diffused softbox 45deg left, white bounce right; seamless white; front three-quarter, 15deg above; 85mm, f/8, ISO100; accurate catalog realism; centered 80%, complete outline, true color, crisp detail, contact shadow. Light skims the gate; fused edges leave the latch sealed.
```

### Selected entry and criterion audit

Select **Cutting Edge**, candidate 1: **726 characters, 726 UTF-8 bytes, 98 whitespace-delimited words, including one final LF**. ASCII avoids byte-count surprises. No title is added to the judged artifact. This selection follows the brief, not unseen rival performance.

Criterion 1, verbatim: "Is a reusable AI image prompt formula for studio-quality e-commerce product photos, a fill-in template plus one filled example, and loses to any entry that is such a product photo prompt formula."

Exact satisfying elements: "Template: Replace PRODUCT" and "Photograph [PRODUCT]" establish the reusable template; "Example: steel nail clipper" supplies a specific filled example, with every default repeated as a resolved scene. "accurate catalog realism", true color, complete outline, and contact shadow establish the commercial photograph intent.

Criterion 2, verbatim: "Locks every photographic decision as a slot: lighting, background, camera angle, lens and style, so whoever fills it in is not left guessing."

Exact satisfying slots: "[LIGHT: large diffused softbox, 45deg left; white bounce right]", "[BACKGROUND: seamless white]", "[ANGLE: front three-quarter, 15deg above]", "[LENS: 85mm, f/8, ISO100]", and "[STYLE: accurate catalog realism]". Framing is fixed at "80% frame height". Defaults allow the seller to replace only PRODUCT, while permitting material-specific adjustments if needed.

Final-clause escalation: "Light skims the jaws; clipped highlights erase the cutting edge." The first clause is visible light behavior; the last gives the concrete damage from overexposure: losing the product's working edge in the image. It stays a photographic consequence and adds no mapping task. The 45deg light, 15deg elevation, and 85mm lens satisfy the concrete-number requirement.

Editorial limit: this is a general tabletop starting point, not a guarantee that a single setup perfectly handles transparent objects, highly reflective metal, or extreme macro subjects. Numeric settings guide image generation; they are not measured physical results. No actual judge preference or image quality has been tested. All ten candidates pass the stated textual constraints; the winning judgment is editorial.

## 6 Structural fix: locked slots, material branch, scene-native example

The 2026-12-15 structural review supersedes the selection above without rewriting its evidence record. The old filled clipper scene repeated the template's defaults verbatim, so half the entry spent no space demonstrating use. The replacement changes the structure rather than merely adding length.

Final verification: **755 characters, 755 UTF-8 bytes including exactly one terminal LF, and 108 whitespace-delimited words**. The size ratio is **755/780 = 0.967949**. This is inside the requested 750–764-character range, the 780-character API gate, and the under-115-word persona limit.

Criterion 1, exact final-entry phrases: **"Formula: Replace PRODUCT; keep defaults."** establishes the fill-in formula, and **"Filled: On a white sweep, a small yellow-black tape measure rests beneath upper-left light 45deg, white card opposite; camera 30deg above and 3/4 front; 85mm f/8 ISO100; centered at 75% in realistic online-shop catalog style, no glare, dark edges, or clutter; soft shadow beneath."** supplies a specific, shootable filled example. The example resolves the slots as a visible scene rather than restating the template.

Criterion 2, exact final-entry slot phrases: **"[BACKGROUND: white sweep]"**, **"[LIGHT: softbox 45deg left + white bounce right]"**, **"[ANGLE: 3/4 front, 30deg above]"**, **"[LENS: 85mm f/8 ISO100]"**, and **"[STYLE: ecommerce realism]"** lock every requested photographic decision. **"centered at 75% frame height, crisp, true color, soft contact shadow."** fixes framing and output treatment. **"[EXCLUDE: glare, dark edges, clutter]."** adds one negative slot.

The material branch is one clause: **"Material: glass/metal/fabric means shift light 20deg/30deg/40deg toward camera-left."** The single repair rule is conditional and actionable: **"Fix: if glare/dark edge, rotate light 15deg and reshoot."** Together they provide concrete behavior instead of a longer restatement.

Three-word saturation angle: **yellow-black / tape / measure**. This is a distinctiveness hypothesis, not a claim of verified exclusivity: the blind board withholds rival contents, so no saturation claim can be independently checked from the supplied evidence.
