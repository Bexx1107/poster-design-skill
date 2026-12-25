# Anti-Patterns & Design Pivot Log

Common failure modes and the exact pivots that reliably solve them.

| Rejected Pattern | Symptom / Critique | Root Cause & Winning Pivot |
| :--- | :--- | :--- |
| HTML/CSS header/footer hairline bars, filler agency labels, generic year stamps, middle-dot strips | Looks like a website or landing page instead of a poster | Drop page chrome entirely; use physical print, editorial, or theatrical poster grammar only. |
| Bright UI orange accent bars & solid orange price boxes | Feels like a generic template or basic drag-and-drop card | Strip unmotivated UI accent colors; replace flat price boxes with tactile physical objects (e.g., die-cut cotton hang-tag with `multiply` ink). |
| Boxed slanted arrow badge logos | Reads dated / generic | Replace with an unboxed minimal architectural wordmark. |
| Repeating eye-glitch, corner dots `●`, slashes `/`, fake `ISO/SHUTTER/REC` HUD, or `BRAND •` colored-dot headers | Feels clichéd and vibe-coded across a series | Ban corner dots, slashes, fake camera HUD, and repeated header-dot badges globally; give every concept its own hierarchy. |
| Cropping flat cutouts from multi-view / orthographic spec sheets | Low-res, static, pasted-on look with mismatched lighting | Generate bespoke, dynamically lit, scene-matched photography anchored to the user's reference via `image-generator`. |
| Letting AI re-generate fine packaging print or diacritics (`č, ć, š, ž`) | Mangled micro-copy (`neto količina`, `easy open`, `11g`) and broken accents | Composite the real, pixel-exact product packshot (perspective/light-matched) into the scene, or reject and fix any garbled text at 100% zoom. |
| Physically impossible product scenes (e.g., liquid pouring from a dry powder bag) | Breaks real-world product credibility instantly | Verify how the product is actually used before designing a scene. |
| "Website hero" poster layout (`kicker -> H1 -> 2-line subtitle` + corner metadata) | Looks like a CSS landing page instead of a poster | Reject any web-section hierarchy during visual review; use true poster composition (scale contrast, physical materiality, varied focal grids). |
| Ignoring client's real logo, colors, and brand DNA | Generic AI aesthetic disconnected from the business | Fetch/inspect the client's actual website/brand assets first and integrate their real logo and exact palette. |
| Rotating the same 4–5 fonts (`Space Grotesk`, `Syne`, `Archivo Black`, `Barlow Condensed`, `JetBrains Mono`) | Every series looks identical and automated | Select typography fresh for each brand/genre and build bespoke display letterforms. |
| Inspecting only a downscaled 3-up contact sheet | Misses occluded/clipped type, mangled micro-copy, and edge halos | Inspect every individual full-resolution (`1080×1350`) render including product fine print before shipping. |
| Stock photos or inaccurate product models | Breaks authenticity and brand trust | Use only user-owned photography or AI renders anchored directly to the user's real face/product references. |
| Cobalt halftone dot strips on fine-art collage | Drifts toward loud pop-art instead of tactile editorial | Use matte archival paper tones (e.g., oxblood cotton rag) with ink clipped inside the tear. |
| Random noise sprinkled on floating letters / flat default fonts | Feels unconsidered ("font slapped on photo") | Treat typography as its own design discipline: carve it into the medium, screenprint it through paper, distort/echo it with SVG filters, or art-direct custom silhouettes. |
| Giant italic serif as a club-flyer headline | Reads like a wedding invite or perfume ad | Reserve italic serif for quiet film taglines; use bold grotesque, stretched display, or custom lettering for club/electronic flyers. |
| One flat baked uneditable export | Prevents fine manual nudging and iteration | Separate every piece into **Image**, **Design elements**, and **Typography** layers with isolated per-tab persistence and backups. |
| Overwriting all tabs on single-tab save | Undoes manual edits on untouched pages | Save only the active tab on `Ctrl+S`, enforce stale-write timestamp checks, and archive backups before replacements. |
| Missing `crossorigin="anonymous"` on Google Fonts | Exported PNG silently reverts to system fonts | Add `crossorigin="anonymous"` on stylesheet links and inline base64 `@font-face` rules (including extended Latin subsets) via `fontEmbedCSS`. |
| Unused concepts or guessed fonts in a case study | Damages credibility | Audit actual saved layer JSON programmatically before documenting; show only shipped work as proof. |
| Sequential staircase video / empty opening frame | Viewers scroll past before the subject appears | Lock background + subject cutout on frame 0; launch hero layers behind the subject immediately with `expo.out` and 65–75% overlapping beats. |
| Micro-scale drift (`~1.01x` over 7s) & mismatched head parallax | Choppy 1px stair-stepping and double-head ghost seam | Keep background/shadow/cutout locked as one plane; enable `force3D: true` at `60 fps` with substantial multi-plane travel (`>= 1.04x`). |
| Em-dashes, translated corporate clichés, mixed `ti`/`vi` register | Reads obviously AI-written | Strip em-dashes and boilerplate phrases; keep one consistent voice and short grounded sentences throughout. |
| Neo-brutalist CSS cards (`box-shadow: 10px 10px 0`), tilted sticker pills, 4-point sparkles, starburst badges | Screams default AI "vibe-coded" web template | Ban neo-brutalist drop-shadow boxes, sticker pills, sparkles, and starbursts; use genuine print/lithograph/editorial composition instead. |
| 2- or 3-column feature/spec cards divided by vertical lines (`A | B | C`) at poster bottom | Looks like a Claude-generated SaaS website feature section | Strip vertical-line card grids completely; replace with asymmetric editorial print colophons and organic typographic hierarchy. |
