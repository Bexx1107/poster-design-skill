---
name: poster-design-skill
description: >-
  Art-direction, poster design, layer-based workflow, custom typography, motion-reel, and copywriting system for producing tactile, non-website graphic design. Use whenever creating, redesigning, critiquing, exporting, or animating posters, social creatives, brand remakes, portfolio PDFs, case studies, or short editorial captions.
compatibility: Optional Python 3 (scripts/validate_skill.py, scripts/check_deliverable.py), Pillow/NumPy, and ffprobe for MP4 checks.
---

# Poster & Art-Direction System

Treat every visual deliverable as **tactile print or cinema graphic design**, never as an HTML/CSS web layout or a single flat AI prompt.

Before drafting a layout, consult [approved-recipes.md](./references/approved-recipes.md) for proven winning patterns and [anti-patterns-log.md](./references/anti-patterns-log.md) for common mistakes and pivots.

## Core Principles

1. **Three separate layers in a real Layer-Studio structure — minimum 18–25+ handcrafted graphic elements, never "Photo + 4-Corner Text"**
   Always author posters as **explicit, structured, editable layers** (a `layers.json` scene graph or lightweight interactive Layer Studio app with per-layer `id`, `role`, `x`, `y`, `width`, `height`, `rotation`, `zIndex`, `opacity`, `blendMode`, `filters`, and `content`) rather than a one-off flat HTML file or single AI prompt. **Never ship a lazy 5-layer "full-bleed photo + top headline + bottom-left/bottom-right caption" layout.** Every poster must be a meticulously handcrafted graphic design object containing **18–25+ purposeful, interlocking layered elements** across all three roles:
   - **Image:** user-owned photography or AI imagery anchored to the user's own face/product references, framed, masked, or depth-sandwiched with clean alpha cutouts and edge decontamination (no dark fringes or interior color bleed).
   - **Design elements (at least 8–12+ distinct graphic layers per poster):** physical real-world forms and bespoke SVG graphic craft (archival paper margins, architectural color blocks, arched or geometric photo frames, custom SVG circular curved-text stamps/seals, botanical/brand line-art illustrations, die-cut cardstock stickers/tape strips, Art-Deco or Swiss editorial rule grids, custom dividers, volumetric spotlight/blend washes, paper fiber grain, and print texture overlays).
   - **Typography as its own design discipline (not just "font choice"):** Picking a typeface is only step zero. Actively build, customize, distort, or invent bespoke typography so it acts as a structural object inside the piece: custom wordmarks and letterforms, stretched or edge-cropped silhouettes, vertical/rotated marginalia, split-color kinetic stacks, curved SVG `<textPath>` seals, structured editorial spec ledgers, optical inversion over ribbons, or true ultra-condensed theatrical billing blocks. Never treat typography as a default font pasted flat over an image.

2. **Real-world ownership and product fidelity**
   - **Zero random stock photos.** Use only user-owned photography or AI-generated imagery anchored to the user's exact reference photos.
   - **Product physics & real-world usage accuracy:** Understand how the product actually works before designing a scene. Never generate physically impossible usage (such as liquid coffee pouring out of a dry instant-powder sachet).
   - **Protect packaging text & diacritics (`č, ć, š, ž`) from AI mangling:** Image generators reliably garble small packaging copy (`neto količina`, `11g`, `easy open`) and non-ASCII diacritics. When the user provides a sharp packshot/product photo with fine print, do **not** let `image-generator` hallucinate/re-render the micro-text—either composite the real, pixel-exact product photo (matched in perspective, lighting, and contact shadow) as the Image layer over a generated scene, or verify at 100% zoom that every word, number, and diacritic on the packaging is crisp and unmangled.
   - **Two-step canonical reference-sheet rule (people & objects):** Whenever the user supplies photos of a person or product/object, **first generate a clean, verified canonical reference sheet** (front + three-quarter + profile for a person; crisp multi-angle packshot for an object) preserving 100% of facial features, proportions, logos, and packaging text. Visually verify that reference sheet first, and **only then** use that verified reference sheet as the anchor when generating final poster scenes.
   - **Never crop flat cutouts from multi-view or orthographic spec sheets.** When a user provides a multi-view reference sheet or static studio photo that lacks scene lighting, perspective, or motion, use `image-generator` anchored directly to the verified reference sheet to generate bespoke, high-resolution, dynamically lit photography (preserving exact wheels, plates, decals, and trim).
   - Verify product accuracy (exact shoe, vehicle, or packaging) before building around it.
   - Make the **product pose prove the claim visually** (for example, a trail boot standing on a steep sloped rock communicates *grip* before a word is read).

3. **Mandatory Step 1 Gate: Deep Research + Design System (Before Any Generation)**
   Never jump straight to `image-generator` or layout code when a user drops an image. Complete both phases first:
   - **Phase A — Product Audit & Reference Research (20 to 50 works):** Audit the product's non-negotiable visual cues (packaging, trim, decals, materiality, core claim). Ingest **20 to 50 real poster/graphic images** the user actually likes alongside targeted `search_web` research on acclaimed category/editorial works (e.g., classic and contemporary theatrical one-sheets, experimental studio archives, tactile FMCG/automotive campaigns). Extract *structural mechanics* (scale contrast, negative space, material physics, custom letterform treatment, how type locks around the subject). Never copy a single image verbatim and never generate blind before studying references.
   - **Phase B — Explicit Design System & Concept Lock:** Before generating a single image or HTML file, write out a concrete **Design System** for each of the **3 truly distinct concepts**:
     - **Core Thesis:** What the poster is actually *about* in one sharp sentence (how the visual proves the claim).
     - **Surface & Lighting World:** Ground material, light direction, and atmosphere (never repeated across sibling posters).
     - **Palette Roles:** Ground, ink, and restrained accent hex values.
     - **Typographic System & Negative Space:** Display/secondary pairing, bespoke physical/material integration rule, and the exact unobstructed negative-space zone reserved for type.
     - **Three-Layer Plan:** What belongs in Image, Design Elements, and Typography.
   - Never recycle the same visual gimmick or header motif across sibling designs (only one piece gets an eye-glitch, etc.).
   - Present the **3 distinct concepts** (or a labeled 3-up board once approved) with genuinely different moods, palettes, surfaces, and structures.

4. **Strict Anti-Slop Bans**
   Never add any of these unless explicitly requested:
   - Web/SaaS chrome on posters: top/bottom `1px` hairline header/footer bars, UI corner labels, middle-dot bullet strips (`GENRE A · GENRE B · GENRE C`), filler agency names, or generic year stamps.
   - Cliché HUD filler: corner dots (`●`), slashes (`/`), fake camera metadata (`ISO`, `SHUTTER`, `REC`, `NEG.`, `NO.`), random coordinates, or fake barcodes.
   - **Dated template & AI "vibe-coded" neo-brutalist slop:** Never default to neo-brutalist/Gumroad CSS tropes — thick black offset `box-shadow` cards (`10px 10px 0 #000`), tilted rectangular sticker/tape pills, generic 4-point sparkles, generic starburst badges, solid orange price boxes, boxed slanted badge logos, or pop-art halftone dot strips on editorial pieces.
   - **Never use HTML/CSS website grids or divided feature columns on posters:** Explicitly ban 2-column split cards with a center vertical line and 3-column feature/spec rows divided by vertical hairlines (`Stat A | Stat B | Stat C`). Those are SaaS landing-page patterns, not print poster design. Use genuine asymmetric editorial print hierarchy, integrated typography, and unboxed colophons instead.
   - **Brand & Website Asset Integration:** When designing for a business, event, or URL, **fetch and inspect their actual brand identity first** (real logo SVG/PNG, exact brand hex colors, existing typography, and visual language). Never invent a generic aesthetic disconnected from the client's real brand—integrate their actual logo and brand DNA into the poster.
   - **Never ship "Photo + 4-Corner Text" or a "website hero" disguised as a poster:** Explicitly reject both the lazy 5-layer trap (`full-bleed photo + top-left headline + bottom-left/bottom-right captions`) and the AI-website-layout trap (`small mono kicker -> big H1 headline -> 2-line subtitle paragraph`). A poster is a rich, multi-layered, handcrafted print object (18–25+ purposeful elements with real frames, custom SVG seals/illustrations, material textures, typographic tension, and varied focal structures)—never just a photograph with text slapped into the corners.
   - **Break the font-rotation rut:** Never cycle through the same handful of fonts (`Barlow Condensed`, `Space Grotesk`, `Syne`, `Archivo Black`, `JetBrains Mono`, `IBM Plex Mono`) across posters. Match typography to the specific brand and poster genre, and construct bespoke display treatments.
   - Genre-mismatched typography: wedding-style italic serifs as giant club-flyer headlines, or random noise sprinkled over floating letters.

## Coded Craft & Technical Recipes

- **Crunchy print/thriller type:** Render heavy condensed display type, push through SVG `feTurbulence` (`baseFrequency="0.042 0.24"`, 3 octaves) and `feDisplacementMap` (`scale="3.6"`) plus a fine grain pass, add a duplicate offset outline echo (`+7px, -14px`), and soft-light blend the background texture into the ink alpha via Python/NumPy.
- **Coded eye-glitch:** Sample real grayscale rows from the subject's face in Python/NumPy, stretch/pixel-sort horizontally into strips, and map luminance through a custom maroon-to-crimson-to-ember LUT.
- **Hollow outline text on variable fonts:** Avoid broken `-webkit-text-stroke` interiors; use an SVG outer-contour filter (`feGaussianBlur` + `feComponentTransfer` + `feComposite operator="out"`).
- **Theatrical billing block:** Render tall narrow all-caps credits with stacked two-line micro role labels (`scaleX(0.62–0.68)` mimicking ultra-condensed studio one-sheet credits) into a crisp transparent RGBA PNG.
- **Die-cut physical badge:** Build a bespoke textured cardstock PNG (punched eyelet, notch, soft shadow) underneath live editable `multiply`-blended typography.
- **Analog shutter-echo type:** Apply decaying directional motion blur, subtle Gaussian softness, and matched fiber grain so type sits inside the same camera exposure.

## Editor, Persistence & Export Verification

1. **Isolate saves per tab:** Save each page/tab to its own key/file with a timestamp stale-write guard and backup archive before destructive replacements. Never overwrite untouched tabs or bump whole-preset version numbers.
2. **Preserve Google Fonts on `html-to-image` PNG export:** Put `crossorigin="anonymous"` on Google Fonts stylesheet `<link>` tags and pass base64-inlined `@font-face` rules (including extended Latin subsets when needed) via `fontEmbedCSS`.
3. **Cutout resize behavior:** For `fit: "contain"` cutouts, lock aspect ratio on corner drag (`Shift` for free resize) and use `overflow: visible` unless rounded corners are set so edges never clip.
4. **Verify facts before documenting:** Audit actual saved layers/JSON before listing fonts, layer counts, or assets in a case study. Exclude rejected/unused concepts from shipped-work proof images.
5. **Visual verification gate (Script + Mandatory Model Vision Inspection):** Run `check_deliverable.py` **and** inspect **every individual full-resolution (`1080×1350`) rendered PNG** with model vision (never only a downscaled 3-up contact sheet) before claiming completion. On every single poster, explicitly check and reject/fix if any of these fail:
   - **Zero light-beam / shape / object collision with text:** No diagonal beam, graphic ring, or background highlight passes behind or through any letterform, reducing contrast or legibility.
   - **Zero margin clipping or occluded type:** No headline or display word is cut off at the canvas edge or hidden behind foreground subjects.
   - **Zero dead space, zero "Photo + 4-Corner Text", zero neo-brutalist CSS cards, & zero website-grid footers:** Confirm the poster exhibits authentic print/cinema graphic craft rather than a bare photo with corner captions, neo-brutalist offset-shadow sticker boxes, or 2-/3-column web feature rows divided by vertical lines.
   - **Novel scenes & realistic prop scale:** Generated scenes must not mirror the input photo's exact background/pose verbatim, and handheld products (cans, bottles, devices) must match real-world human hand/face scale.
   - **Real brand DNA & unmangled fine print:** Client logo/exact palette are integrated, product usage is physically accurate, and every micro-label and diacritic (`č, ć, š, ž`) is crisp.
   For PDFs, write via an open binary file handle with ASCII metadata, then verify `/Count` and file size in a separate command.

## Motion & Video Breakdown Rules

- **Hook on frame 0:** Start with the background **and** foreground subject cutout already locked pixel-for-pixel (never animate the cutout relative to a background that still contains the subject, which creates double-head seams).
- **Overlapping choreography, never a staircase:** Launch supporting layers (safelight, halo, hero title) immediately behind the cutout using aggressive `expo.out` curves, and overlap subsequent beats by **65–75%** (for example, wipe an accent slice mid-flight while the title finishes settling).
- **Smooth parallax hold (`60 fps`):** Enable GPU sub-pixel compositing (`force3D: true` and `will-change: transform`). Avoid tiny micro-scales like `1.0 → 1.014` over 7+ seconds (`~0.06 px/frame` causes integer pixel stair-stepping). Use real travel (`scale: 1.0 → 1.046`, counter-drifting display type, rotating halo, breathing lighting) at `60 fps`.
- **Format:** Default to `1080×1350` (`4:5`) pulled back slightly on matte darkroom obsidian (`936×1170` inner poster) with zero side text/stats unless explicitly requested.
- **Check & inspect:** Run automated composition checks (0 errors), probe output with `ffprobe`, and visually inspect both the opening overlap wave and the late parallax frames.

## Copy & Humanized Tone Rules

- Zero em-dashes, zero corporate buzzwords, zero engagement-bait fluff, zero emoji spam.
- Keep **consistent grammatical address** (stay consistently informal or formal from hook through closing question; never switch register at the end).
- Write short, grounded, concrete sentences matching how a real practitioner speaks to peers and clients.
- Short high-impact social post structure: 1 sharp non-clickbait opening sentence, 2–3 tight concrete body sentences, 1 grounded conclusion, 1 casual peer question (or sharp no-question sign-off).

## Scripts, Assets & Evals

- **Structural validator:** run `python ./scripts/validate_skill.py` after editing this skill package to verify frontmatter limits, folder-name match, forward-slash links, and eval JSON integrity.
- **Deterministic deliverable verifier:** run `python ./scripts/check_deliverable.py` before shipping:
  - `--text "..."` or `--copy file.md` (plus optional `--check-register` for pronoun consistency) — blocks em-dashes, cliché HUD labels, corner dots, filler branding, and template middot strips.
  - `--page-json path.json` — checks saved layer copy and prints exact unique fonts actually used (run before writing case studies).
  - `--html index.html` — checks Google Fonts `crossorigin="anonymous"` when `html-to-image` is used, and flags `repeat: -1`, `Math.random()`, and choppy `~1.01x` micro-scales.
  - `--pdf out.pdf` / `--mp4 out.mp4` — verifies PDF header/EOF/`/Count` pages and `ffprobe` stream specs.
- **Reusable SVG filters:** [svg-text-filters.svg](./assets/svg-text-filters.svg) provides the crunchy ink-distress filter (`#ink-distress-rich`) and smooth outer-contour variable-font stroke filter (`#clean-outer-outline`).
- **Benchmark eval suite:** [test_cases.json](./evals/test_cases.json) lists trigger/non-trigger prompts and pass/fail assertions for verifying future updates to this skill.
