# Artiseon website: image brief and generation prompts

79 images in total. Every prompt below is self-contained: paste it as-is into the image model, one image per prompt. Where a prompt mentions the mascot, attach `artiseon-website/assets/images/artiseon/mascot.png` as the reference image.

**How to hand them back:** save each image with the exact file name shown (PNG or JPG is fine), put them all in one folder, then run `python tools/images.py import <folder>`. The script centre-crops each image to its slot and replaces the placeholder that is on the site now.

## Art direction (applies to every image)

- **Base skin:** the Agenio template: light grey grid pages, white bordered boxes, neon-green pixel-block motifs, big confident type. Images are the dark, premium counterpoint inside those boxes.
- **Brand:** Artiseon (`Arti` + green `seon`), tagline 'Experts in SEO, AEO & GEO.' Neon green on black.
- **One series:** same lighting rig (soft key, green rim), same materials and same mascot model across all images, so the site reads as one designed system rather than a stock collage.
- **No text in images.** Headlines, labels and numbers are live HTML for SEO and accessibility. Charts and dashboards are drawn in code as SVG and labelled 'illustrative', as the content master requires, so they are not in this list.
- **No client logos or proof.** The content master forbids implying team members, clients or results that are not verified. The mascot stands in for the team roles. The `people-` photos show generic buyers. The statistics card photos depict fictional professionals. Keep both sets of photos free of client, staff or testimonial captions.
- **Regulated sectors:** healthcare imagery stays calm and non-clinical (no procedures, no before/after). Gaming imagery shows technology and compliance only (no chips, cards, slot machines or money).

## Priority 1: homepage and site-wide (generate these first)

### P1.01  `hero-center.png`  (910 x 910)

**Used on:** Home hero, centre tile between the big headline words

```
Single glossy 3D emblem on a pure white background: a neon-green magnifying lens fused with a speech/answer bubble and a small four-point AI sparkle, soft shadow below. Minimal, centred, product-render style, lots of white space (it sits in a white circular tile). Composition: single centred hero object occupying ~60% of the frame, generous even padding on all sides, pure white #FFFFFF seamless background, soft contact shadow directly beneath. Camera: 85mm product lens, slight 15-degree top-down angle. Lighting: large soft key from top-left, white bounce fill, thin green rim light on the right edge. Palette: white background with matte black and neon green #98FF03 accents only.Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 910x910px, aspect ratio 1:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.02  `platform-pill.png`  (423 x 240)

**Used on:** Home 'platform' headline, small inline image between words

```
Wide close-up of a dark glass panel showing a glowing green network of connected nodes (AI agents linked together), abstract, no UI text. Composition: very wide and shallow crop, subject centred and readable at small size (it is shown about 150px wide inline with headline text), high contrast, no fine detail at the edges. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 423x240px, aspect ratio 16:9. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.03  `service-seo.png`  (704 x 1360)

**Used on:** Home services card 01 (SEO), tall portrait

```
Tall portrait: a dark architectural 3D 'site structure' tree of floating glass page tiles connected by green light lines, rising like a building; conveys technical foundations and site architecture. Composition: tall vertical card (roughly 1:2). Main subject in the lower-middle two-thirds; keep the top 25% calm dark gradient because a label and paragraph sit over it on hover; strong vertical lines that lead the eye upward. Camera: 35mm, low angle looking slightly up. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 704x1360px, aspect ratio 1:2. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.04  `service-aeo.png`  (704 x 1360)

**Used on:** Home services card 02 (AEO), tall portrait

```
Tall portrait: stacked floating question-mark and answer-card shapes in dark glass, the top card glowing green as the chosen answer; conveys questions turning into direct answers. Composition: tall vertical card (roughly 1:2). Main subject in the lower-middle two-thirds; keep the top 25% calm dark gradient because a label and paragraph sit over it on hover; strong vertical lines that lead the eye upward. Camera: 35mm, low angle looking slightly up. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 704x1360px, aspect ratio 1:2. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.05  `service-geo.png`  (704 x 1360)

**Used on:** Home services card 03 (GEO), tall portrait

```
Tall portrait: an abstract generative-AI core (glowing green orb inside a dark lattice) with thin citation threads reaching out to small floating document tiles; conveys being referenced by AI. Composition: tall vertical card (roughly 1:2). Main subject in the lower-middle two-thirds; keep the top 25% calm dark gradient because a label and paragraph sit over it on hover; strong vertical lines that lead the eye upward. Camera: 35mm, low angle looking slightly up. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 704x1360px, aspect ratio 1:2. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.06  `service-agentic.png`  (704 x 1360)

**Used on:** Home services card 04 (Agentic AI Search Operations), tall portrait

```
Tall portrait: the Artiseon robot mascot standing in a dark control room in front of tall screens of abstract green charts, calmly supervising several smaller helper robots; human-supervised automation. Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: tall vertical card (roughly 1:2). Main subject in the lower-middle two-thirds; keep the top 25% calm dark gradient because a label and paragraph sit over it on hover; strong vertical lines that lead the eye upward. Camera: 35mm, low angle looking slightly up. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 704x1360px, aspect ratio 1:2. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.07  `process-01.png`  (1208 x 640)

**Used on:** Home + Platform workflow step 1 (Discover)

```
Wide shot: a dark desk with a laptop being plugged into glowing green data cables that flow into a central hub; connecting a website and data sources. Composition: wide 16:9-ish thumbnail; subject centred-left, simple silhouette that still reads at 300px wide; dark background with a soft green glow behind the subject; no clutter at the edges. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1208x640px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.08  `process-02.png`  (1208 x 640)

**Used on:** Home + Platform workflow step 2 (Diagnose)

```
Wide shot: a green scanning beam sweeping across a dark 3D wireframe of a website, highlighting a few nodes; a site crawl. Composition: wide 16:9-ish thumbnail; subject centred-left, simple silhouette that still reads at 300px wide; dark background with a soft green glow behind the subject; no clutter at the edges. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1208x640px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.09  `process-03.png`  (1208 x 640)

**Used on:** Home + Platform workflow step 3 (Prioritise)

```
Wide shot: floating dark glass cards arranged in ranked rows, the top row glowing brightest green; ranking opportunities. Composition: wide 16:9-ish thumbnail; subject centred-left, simple silhouette that still reads at 300px wide; dark background with a soft green glow behind the subject; no clutter at the edges. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1208x640px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.10  `process-04.png`  (1208 x 640)

**Used on:** Home + Platform workflow step 4 (Plan)

```
Wide shot: a dark roadmap timeline floating in space with milestone markers lit in green; a search roadmap. Composition: wide 16:9-ish thumbnail; subject centred-left, simple silhouette that still reads at 300px wide; dark background with a soft green glow behind the subject; no clutter at the edges. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1208x640px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.11  `process-05.png`  (1208 x 640)

**Used on:** Home + Platform workflow step 5 (Execute)

```
Wide shot: small robot arms assembling glowing page tiles on a dark production line; approved workflows running. Composition: wide 16:9-ish thumbnail; subject centred-left, simple silhouette that still reads at 300px wide; dark background with a soft green glow behind the subject; no clutter at the edges. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1208x640px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.12  `process-06.png`  (1208 x 640)

**Used on:** Home + Platform workflow step 6 (Review)

```
Wide shot: the Artiseon mascot at a desk with a green 'approve' light and a stack of documents waiting; human approval queue. Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: wide 16:9-ish thumbnail; subject centred-left, simple silhouette that still reads at 300px wide; dark background with a soft green glow behind the subject; no clutter at the edges. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1208x640px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.13  `process-07.png`  (1208 x 640)

**Used on:** Home + Platform workflow step 7 (Measure)

```
Wide shot: a dark dashboard surface with rising abstract green line and bar shapes (no numbers); measurement. Composition: wide 16:9-ish thumbnail; subject centred-left, simple silhouette that still reads at 300px wide; dark background with a soft green glow behind the subject; no clutter at the edges. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1208x640px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.14  `process-08.png`  (1208 x 640)

**Used on:** Home + Platform workflow step 8 (Improve)

```
Wide shot: a glowing green circular loop arrow made of light over a dark grid, with small gears; continuous improvement cycle. Composition: wide 16:9-ish thumbnail; subject centred-left, simple silhouette that still reads at 300px wide; dark background with a soft green glow behind the subject; no clutter at the edges. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1208x640px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.15  `team-strategist.png`  (612 x 764)

**Used on:** Home + About delivery-team card: SEO Strategists

```
Portrait: the Artiseon robot mascot as an SEO strategist pointing at a floating green strategy map, dark studio background with green rim light. Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: 4:5 portrait, mascot framed from mid-thigh up, centred, facing three-quarters toward camera, head in the upper third, consistent framing and eye-line across all eight role portraits so the grid looks like one set. Camera: 70mm portrait lens, eye level. Lighting: dark charcoal studio backdrop with soft vignette, warm-neutral key light, strong neon-green rim light from behind-right. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 612x764px, aspect ratio 4:5. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.16  `team-technical.png`  (612 x 764)

**Used on:** Home + About delivery-team card: Technical SEO Specialists

```
Portrait: the Artiseon robot mascot as a technical specialist holding a glowing wrench beside a server rack, dark studio background with green rim light. Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: 4:5 portrait, mascot framed from mid-thigh up, centred, facing three-quarters toward camera, head in the upper third, consistent framing and eye-line across all eight role portraits so the grid looks like one set. Camera: 70mm portrait lens, eye level. Lighting: dark charcoal studio backdrop with soft vignette, warm-neutral key light, strong neon-green rim light from behind-right. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 612x764px, aspect ratio 4:5. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.17  `team-aeo-geo.png`  (612 x 764)

**Used on:** Home + About delivery-team card: AEO/GEO Practitioners

```
Portrait: the Artiseon robot mascot as an AEO/GEO practitioner arranging floating answer cards and an AI orb, dark studio background with green rim light. Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: 4:5 portrait, mascot framed from mid-thigh up, centred, facing three-quarters toward camera, head in the upper third, consistent framing and eye-line across all eight role portraits so the grid looks like one set. Camera: 70mm portrait lens, eye level. Lighting: dark charcoal studio backdrop with soft vignette, warm-neutral key light, strong neon-green rim light from behind-right. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 612x764px, aspect ratio 4:5. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.18  `team-content.png`  (612 x 764)

**Used on:** Home + About delivery-team card: Content Researchers & Writers

```
Portrait: the Artiseon robot mascot as a writer with an open notebook and floating document pages, dark studio background with green rim light. Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: 4:5 portrait, mascot framed from mid-thigh up, centred, facing three-quarters toward camera, head in the upper third, consistent framing and eye-line across all eight role portraits so the grid looks like one set. Camera: 70mm portrait lens, eye level. Lighting: dark charcoal studio backdrop with soft vignette, warm-neutral key light, strong neon-green rim light from behind-right. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 612x764px, aspect ratio 4:5. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.19  `team-developer.png`  (612 x 764)

**Used on:** Home + About delivery-team card: Developers

```
Portrait: the Artiseon robot mascot as a developer at a laptop with green code-like light lines (no readable text), dark studio background with green rim light. Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: 4:5 portrait, mascot framed from mid-thigh up, centred, facing three-quarters toward camera, head in the upper third, consistent framing and eye-line across all eight role portraits so the grid looks like one set. Camera: 70mm portrait lens, eye level. Lighting: dark charcoal studio backdrop with soft vignette, warm-neutral key light, strong neon-green rim light from behind-right. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 612x764px, aspect ratio 4:5. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.20  `team-automation.png`  (612 x 764)

**Used on:** Home + About delivery-team card: Automation Engineers

```
Portrait: the Artiseon robot mascot as an automation engineer connecting glowing workflow nodes, dark studio background with green rim light. Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: 4:5 portrait, mascot framed from mid-thigh up, centred, facing three-quarters toward camera, head in the upper third, consistent framing and eye-line across all eight role portraits so the grid looks like one set. Camera: 70mm portrait lens, eye level. Lighting: dark charcoal studio backdrop with soft vignette, warm-neutral key light, strong neon-green rim light from behind-right. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 612x764px, aspect ratio 4:5. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.21  `team-analyst.png`  (612 x 764)

**Used on:** Home + About delivery-team card: Analysts

```
Portrait: the Artiseon robot mascot as an analyst studying a floating holographic chart (abstract, no numbers), dark studio background with green rim light. Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: 4:5 portrait, mascot framed from mid-thigh up, centred, facing three-quarters toward camera, head in the upper third, consistent framing and eye-line across all eight role portraits so the grid looks like one set. Camera: 70mm portrait lens, eye level. Lighting: dark charcoal studio backdrop with soft vignette, warm-neutral key light, strong neon-green rim light from behind-right. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 612x764px, aspect ratio 4:5. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.22  `team-manager.png`  (612 x 764)

**Used on:** Home + About delivery-team card: Dedicated Account Managers

```
Portrait: the Artiseon robot mascot as a friendly account manager with a headset and a tablet, welcoming pose, dark studio background with green rim light. Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: 4:5 portrait, mascot framed from mid-thigh up, centred, facing three-quarters toward camera, head in the upper third, consistent framing and eye-line across all eight role portraits so the grid looks like one set. Camera: 70mm portrait lens, eye level. Lighting: dark charcoal studio backdrop with soft vignette, warm-neutral key light, strong neon-green rim light from behind-right. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 612x764px, aspect ratio 4:5. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.23  `industry-healthcare.png`  (612 x 612)

**Used on:** Home industries accordion: healthcare (square)

```
Square: a clean dark-glass hospital building icon with a glowing green medical cross and a small globe with flight path (international patients). Calm, trustworthy, no people. Composition: square 1:1, single iconic 3D still-life centred on a dark plinth, 15% padding all round, isometric-leaning 3/4 view, clean negative space. Camera: 50mm, slightly elevated. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 612x612px, aspect ratio 1:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.24  `industry-gaming.png`  (612 x 612)

**Used on:** Home industries accordion: gaming (square)

```
Square: a dark game controller and server stack on a grid with a green shield/lock (compliance), licensed and regulated feel; no casino chips, no gambling imagery, no money. Composition: square 1:1, single iconic 3D still-life centred on a dark plinth, 15% padding all round, isometric-leaning 3/4 view, clean negative space. Camera: 50mm, slightly elevated. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 612x612px, aspect ratio 1:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.25  `industry-printing.png`  (612 x 612)

**Used on:** Home industries accordion: printing (square)

```
Square: a dark industrial printing press with sheets and a folded packaging carton and label rolls, green light accents on the rollers. Composition: square 1:1, single iconic 3D still-life centred on a dark plinth, 15% padding all round, isometric-leaning 3/4 view, clean negative space. Camera: 50mm, slightly elevated. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 612x612px, aspect ratio 1:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.26  `people-patient.png`  (900 x 900)

**Used on:** Home AI visibility showcase, buyers row 1

```
Candid editorial photograph of a woman in her late fifties with short silver hair in an armchair at home in the evening, reading her phone (screen not visible) with a soft, relieved half-smile, dark olive cardigan, houseplant behind. Warm low-key lamp light, deep charcoal surroundings, 50mm f/2, natural film-like colour, real skin texture, unposed, not looking at camera. Output 900x900px. No text, no logos, no readable screens.
```

### P1.27  `people-print-buyer.png`  (900 x 900)

**Used on:** Home AI visibility showcase, buyers row 2

```
Candid editorial photograph of a South Asian brand owner in his late thirties leaning back at his desk after hours, hand on chin, looking at a plain laptop (screen not visible) with a calm, satisfied expression, black jumper, blurred city lights. Warm low-key lamp light, deep charcoal surroundings, 50mm f/2, natural film-like colour, real skin texture, unposed, not looking at camera. Output 900x900px. No text, no logos, no readable screens.
```

### P1.28  `people-gamer.png`  (900 x 900)

**Used on:** Home AI visibility showcase, buyers row 3

```
Candid editorial photograph of a bearded man in his late twenties in a gaming headset, playing a video game at home at night with a controller, relaxed smile, soft green screen glow. Must look clearly over 25: this sector includes licensed casino operators. No chips, cards, slot machines, roulette or money. Warm low-key lamp light, deep charcoal surroundings, 50mm f/2, natural film-like colour, real skin texture, unposed, not looking at camera. Output 900x900px. No text, no logos, no readable screens.
```

### P1.29  `people-review.png`  (2000 x 851)

**Used on:** Spare: not used on the site at the moment

```
Candid editorial photograph of wide 21:9 shot of two colleagues, a woman in her forties and a man in his fifties, sharing a relaxed laugh over coffee in a quiet dark office lounge, both in the right half, left half empty shadow for a headline. Warm low-key lamp light, deep charcoal surroundings, 50mm f/2, natural film-like colour, real skin texture, unposed, not looking at camera. Output 2000x851px. No text, no logos, no readable screens.
```

### P1.30  `people-website-review.png`  (1600 x 1200)

**Used on:** Home enquiry section, left half beside the form

```
Candid editorial photograph of a web consultant and a business owner side by side at a dark desk in the evening, reviewing a website on a large monitor. She points a pen at one section of an abstract page layout; printed pages on the desk have sections circled in lime green. Monitor and both faces in the left three quarters of the frame, seen from behind and to the side. Warm low-key lamp light, deep charcoal surroundings, 50mm f/2, natural film-like colour, real skin texture, unposed, not looking at camera. Output 1600x1200px. No text, no logos, no readable screens.
```

### P1.31  `og-image.png`  (1200 x 630)

**Used on:** Social share image (Open Graph) for every page

```
Wide: the Artiseon mascot on the left on a matte black background with neon green pixel squares in the corners; leave the right two-thirds empty dark space (the logo is overlaid later). Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: 1.91:1 social card. Mascot occupies the left third, framed waist-up; right two-thirds is clean matte black with only faint grid (a logo and headline are overlaid later); green pixel squares in the top-left and bottom-right corners only. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1200x630px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P1.32  `stat-disciplines.png`  (800 x 640)

**Used on:** Home and About stats strip: 3 connected disciplines

```
Generate a single website card image, landscape 5:4, with no text, logos, frames, or borders. This is artwork at the bottom of a nearly black #0B0B0B SEO agency stats card. The upper 20% of the image will fade into the card, so keep that band nearly black, and center all essential details within the middle 80% of width and between 25% and 93% down the image. Art direction: premium editorial, graphite and charcoal environment with small acid-lime #98FF03 lighting accents, expressive subjects that read at thumbnail scale, sophisticated soft lighting, restrained saturation.
Photorealistic candid editorial photo. Three diverse colleagues around a small dark table in a contemporary creative studio, sharing a genuine laugh after a good idea. A South Asian woman and a Black man in particular have clear, warmly lit smiling faces in natural three-quarter views, and a third colleague smiles between them. Waist-up group compactly framed in the central area, faces positioned in the middle vertically with generous empty charcoal headroom. Soft warm-neutral key light and natural skin tones, a single faint lime accent behind them. Avoid stock-photo posing, eye contact with camera, or green light on faces.
```

### P1.33  `stat-agents.png`  (800 x 640)

**Used on:** Home and About stats strip: 10 specialised agent modules

```
Generate a single website card image, landscape 5:4, with no text, logos, frames, or borders. This is artwork at the bottom of a nearly black #0B0B0B SEO agency stats card. The upper 20% of the image will fade into the card, so keep that band nearly black, and center all essential details within the middle 80% of width and between 25% and 93% down the image. Art direction: premium editorial, graphite and charcoal environment with small acid-lime #98FF03 lighting accents, expressive subjects that read at thumbnail scale, sophisticated soft lighting, restrained saturation.
Photorealistic premium 3D product still-life of specialized AI modules. A compact, architectural cluster of distinct small machined graphite and translucent smoked-glass compute modules arranged in stepped rows on a single circuit board. One central module in crisp focus, fine lime light channels connecting it to its neighbors, tasteful technical textures and clean silhouettes. Camera at an elevated three-quarter angle. The entire cluster concentrated in lower middle on black. No robot, people, faces, or hands.
```

### P1.34  `stat-stages.png`  (800 x 640)

**Used on:** Home and About stats strip: 8 workflow stages

```
Generate a single website card image, landscape 5:4, with no text, logos, frames, or borders. This is artwork at the bottom of a nearly black #0B0B0B SEO agency stats card. The upper 20% of the image will fade into the card, so keep that band nearly black, and center all essential details within the middle 80% of width and between 25% and 93% down the image. Art direction: premium editorial, graphite and charcoal environment with small acid-lime #98FF03 lighting accents, expressive subjects that read at thumbnail scale, sophisticated soft lighting, restrained saturation.
Photorealistic premium 3D product still-life of a workflow. An elegant continuous track of eight distinct machined graphite segments forming a low ascending loop in perspective, the lime pathway passing from segment to segment through small glowing milestones; one end rising subtly. Clean geometric design, gentle reflections on a charcoal tabletop, visually clear under directional studio light. Center the complete loop, with upper dark headroom. No gears, robots, large arrow icons, people, faces, or hands.
```

### P1.35  `stat-markets.png`  (800 x 640)

**Used on:** Home and About stats strip: 21 core international markets

```
Generate a single website card image, landscape 5:4, with no text, logos, frames, or borders. This is artwork at the bottom of a nearly black #0B0B0B SEO agency stats card. The upper 20% of the image will fade into the card, so keep that band nearly black, and center all essential details within the middle 80% of width and between 25% and 93% down the image. Art direction: premium editorial, graphite and charcoal environment with small acid-lime #98FF03 lighting accents, expressive subjects that read at thumbnail scale, sophisticated soft lighting, restrained saturation.
Photorealistic candid editorial business photo of two international partners sealing a productive meeting with a single anatomically natural right-hand handshake. A South Asian man and a Mediterranean woman both visible from the waist up, turned three-quarters toward one another so both warmly smiling, clearly lit faces can be seen. Their clasped hands are visible in lower center and contained in the frame. Place both faces just below the empty dark top margin. Dark modern office and a subtle out-of-focus evening skyline in the background, natural warm skin tones, tiny lime light accent on an architectural detail only. No green cast on skin.
```

### P1.36  `stat-niches.png`  (800 x 640)

**Used on:** Home and About stats strip: 55 sector niches mapped

```
Generate a single website card image, landscape 5:4, with no text, logos, frames, or borders. This is artwork at the bottom of a nearly black #0B0B0B SEO agency stats card. The upper 20% of the image will fade into the card, so keep that band nearly black, and center all essential details within the middle 80% of width and between 25% and 93% down the image. Art direction: premium editorial, graphite and charcoal environment with small acid-lime #98FF03 lighting accents, expressive subjects that read at thumbnail scale, sophisticated soft lighting, restrained saturation.
Photorealistic editorial still-life of three sectors on a matte graphite workbench. A brushed steel stethoscope, a premium black game controller, and an upright roll of blank cream paper labels with one paper strip curling gently toward the viewer. Compose the three actual objects into one meaningful arrangement, generously separated so their silhouettes read instantly, photographed from a slightly elevated three-quarter angle, soft neutral key light and carefully controlled lime edge highlights. Keep all essential objects centered in the lower portion with charcoal headroom. No miniature buildings, people, hands, or faces.
```

## Priority 2: platform agents and inner-page banners

### P2.01  `agent-01.png`  (1600 x 910)

**Used on:** Platform page: Strategy and Opportunity Agent

```
Landscape: a small robot on a dark plinth studying a glowing green opportunity map with highlighted zones Composition: landscape ~16:9, the small robot agent on the left third doing its task, the task object/hologram filling the right two-thirds; cinematic depth of field; consistent robot design across all ten agent images (same compact robot, green visor) so the slider feels like one series. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1600x910px, aspect ratio 16:9. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.02  `agent-02.png`  (1600 x 910)

**Used on:** Platform page: Keyword and Intent Research Agent

```
Landscape: a robot sorting floating question bubbles and search-bar shapes into green-lit groups Composition: landscape ~16:9, the small robot agent on the left third doing its task, the task object/hologram filling the right two-thirds; cinematic depth of field; consistent robot design across all ten agent images (same compact robot, green visor) so the slider feels like one series. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1600x910px, aspect ratio 16:9. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.03  `agent-03.png`  (1600 x 910)

**Used on:** Platform page: Technical Audit Agent

```
Landscape: a robot with a scanning visor inspecting a dark 3D website wireframe Composition: landscape ~16:9, the small robot agent on the left third doing its task, the task object/hologram filling the right two-thirds; cinematic depth of field; consistent robot design across all ten agent images (same compact robot, green visor) so the slider feels like one series. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1600x910px, aspect ratio 16:9. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.04  `agent-04.png`  (1600 x 910)

**Used on:** Platform page: Content Brief Agent

```
Landscape: a robot laying out an outline of blank cards and source tiles on a dark table Composition: landscape ~16:9, the small robot agent on the left third doing its task, the task object/hologram filling the right two-thirds; cinematic depth of field; consistent robot design across all ten agent images (same compact robot, green visor) so the slider feels like one series. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1600x910px, aspect ratio 16:9. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.05  `agent-05.png`  (1600 x 910)

**Used on:** Platform page: Content Operations Agent

```
Landscape: a robot at a dark editorial desk with stacks of page drafts moving on a conveyor Composition: landscape ~16:9, the small robot agent on the left third doing its task, the task object/hologram filling the right two-thirds; cinematic depth of field; consistent robot design across all ten agent images (same compact robot, green visor) so the slider feels like one series. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1600x910px, aspect ratio 16:9. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.06  `agent-06.png`  (1600 x 910)

**Used on:** Platform page: On-Page Optimisation Agent

```
Landscape: a robot fine-tuning glowing sliders on a floating web page Composition: landscape ~16:9, the small robot agent on the left third doing its task, the task object/hologram filling the right two-thirds; cinematic depth of field; consistent robot design across all ten agent images (same compact robot, green visor) so the slider feels like one series. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1600x910px, aspect ratio 16:9. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.07  `agent-07.png`  (1600 x 910)

**Used on:** Platform page: Schema and Entity Agent

```
Landscape: a robot building a 3D knowledge graph of connected green nodes Composition: landscape ~16:9, the small robot agent on the left third doing its task, the task object/hologram filling the right two-thirds; cinematic depth of field; consistent robot design across all ten agent images (same compact robot, green visor) so the slider feels like one series. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1600x910px, aspect ratio 16:9. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.08  `agent-08.png`  (1600 x 910)

**Used on:** Platform page: Internal Linking Agent

```
Landscape: a robot connecting floating page tiles with green link threads Composition: landscape ~16:9, the small robot agent on the left third doing its task, the task object/hologram filling the right two-thirds; cinematic depth of field; consistent robot design across all ten agent images (same compact robot, green visor) so the slider feels like one series. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1600x910px, aspect ratio 16:9. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.09  `agent-09.png`  (1600 x 910)

**Used on:** Platform page: Visibility Intelligence Agent

```
Landscape: a robot watching several floating AI chat windows (blank) with green signal markers Composition: landscape ~16:9, the small robot agent on the left third doing its task, the task object/hologram filling the right two-thirds; cinematic depth of field; consistent robot design across all ten agent images (same compact robot, green visor) so the slider feels like one series. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1600x910px, aspect ratio 16:9. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.10  `agent-10.png`  (1600 x 910)

**Used on:** Platform page: Reporting Agent

```
Landscape: a robot presenting an abstract green chart on a dark screen Composition: landscape ~16:9, the small robot agent on the left third doing its task, the task object/hologram filling the right two-thirds; cinematic depth of field; consistent robot design across all ten agent images (same compact robot, green visor) so the slider feels like one series. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1600x910px, aspect ratio 16:9. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.11  `banner-platform.png`  (1920 x 1000)

**Used on:** Banner image on /platform/

```
Wide banner: a dark futuristic operations room with a large curved screen of abstract green node networks, the Artiseon mascot supervising Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.12  `banner-services.png`  (1920 x 1000)

**Used on:** Banner image on /services/

```
Wide banner: three upright dark-glass screens with thin graphite frames standing side by side on a glossy black desk, seen straight on from slightly above, joined at their feet by one thin glowing green light line. Their centres sit at 53%, 70% and 88% of the image width, with clear dark gaps between them. The middle screen is the largest, its top edge at 26% of the image height; the side screens start at 32% and turn slightly inwards; all stand on the desk at about 80%. Above the screens is only empty near-black space. Left screen, a search results page: a rounded search bar with a small magnifier icon, then four stacked results drawn as plain grey bars, the first result glowing green. Middle screen, a direct answer: one large bright neon-green answer card with a tick icon and three dark bars, and smaller dim grey rows below it. Right screen, an AI chat: a grey question bubble at the top right, a larger reply bubble with a small four-point sparkle icon and three short rows, one row glowing green. All writing is replaced by plain solid bars; icons are simple and crisp. Deep, clean, uncluttered scene with soft green reflections on the desk Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.13  `banner-seo.png`  (1920 x 1000)

**Used on:** Banner image on /services/seo/

```
Wide banner: a dark city-like 3D site architecture of page blocks connected by green light roads Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.14  `banner-aeo.png`  (1920 x 1000)

**Used on:** Banner image on /services/answer-engine-optimization/

```
Wide banner: floating question bubbles converging into one bright green answer card Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.15  `banner-geo.png`  (1920 x 1000)

**Used on:** Banner image on /services/generative-engine-optimization/

```
Wide banner: a generative AI orb surrounded by orbiting document tiles with citation threads Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.16  `banner-ai-search.png`  (1920 x 1000)

**Used on:** Banner image on /services/ai-search-visibility/

```
Wide banner: several blank AI chat windows floating in a dark space with green visibility markers on some Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.17  `banner-technical.png`  (1920 x 1000)

**Used on:** Banner image on /services/technical-seo/

```
Wide banner: a dark server and website wireframe being scanned, a few nodes flagged green Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.18  `banner-local.png`  (1920 x 1000)

**Used on:** Banner image on /services/local-seo/

```
Wide banner: a dark 3D map with glowing green location pins and a small storefront Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.19  `banner-international.png`  (1920 x 1000)

**Used on:** Banner image on /services/international-seo/

```
Wide banner: a dark globe with green connection arcs between countries Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.20  `banner-content.png`  (1920 x 1000)

**Used on:** Banner image on /services/content-strategy/

```
Wide banner: an organised wall of dark content cards with a few highlighted green Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.21  `banner-pr.png`  (1920 x 1000)

**Used on:** Banner image on /services/digital-pr-authority/

```
Wide banner: dark publication pages and a green trust badge/shield, credibility network Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.22  `banner-programmatic.png`  (1920 x 1000)

**Used on:** Banner image on /services/programmatic-seo/

```
Wide banner: a grid of identical-template page tiles being generated from a glowing data cube Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.23  `banner-conversion.png`  (1920 x 1000)

**Used on:** Banner image on /services/search-conversion-systems/

```
Wide banner: a funnel of light turning search signals into green enquiry envelopes reaching a CRM box Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.24  `banner-industries.png`  (1920 x 1000)

**Used on:** Banner image on /industries/

```
Wide banner: three dark plinths holding a hospital icon, a controller icon and a printing press icon, green lit Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.25  `banner-healthcare.png`  (1920 x 1000)

**Used on:** Banner image on /industries/healthcare-medical-tourism/

```
Wide banner: a modern dark hospital exterior at dusk with green accent lighting and a globe flight path Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.26  `banner-gaming.png`  (1920 x 1000)

**Used on:** Banner image on /industries/online-gaming/

```
Wide banner: a dark server room with game-controller hologram and a green compliance shield (no gambling imagery) Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.27  `banner-printing.png`  (1920 x 1000)

**Used on:** Banner image on /industries/printing-commercial-print/

```
Wide banner: an industrial print hall with presses, cartons and label rolls, green accent lights Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.28  `banner-free-audit.png`  (1920 x 1000)

**Used on:** Banner image on /free-visibility-audit/

```
Wide banner: a magnifying lens hovering over a dark website wireframe, green highlights Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.29  `banner-paid-audit.png`  (1920 x 1000)

**Used on:** Banner image on /comprehensive-search-audit/

```
Wide banner: a detailed dark blueprint of a website with layered green annotations and a roadmap Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.30  `banner-managed-ai.png`  (1920 x 1000)

**Used on:** Banner image on /managed-ai-search-growth/

```
Wide banner: a team of small robots running coordinated workflows under one supervising mascot Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.31  `banner-dedicated.png`  (1920 x 1000)

**Used on:** Banner image on /dedicated-search-growth-management/

```
Wide banner: the Artiseon mascot as account manager leading a small team of specialist robots around a table Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie with green accents; friendly, professional, never menacing. Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.32  `banner-technology.png`  (1920 x 1000)

**Used on:** Banner image on /technology-and-automation/

```
Wide banner: connected dark devices (CRM screen, ERP dashboard, website) linked by green data flows Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.33  `banner-resources.png`  (1920 x 1000)

**Used on:** Banner image on /resources/ and /insights/

```
Wide banner: a dark library of floating glowing books and guide cards Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.34  `banner-case-studies.png`  (1920 x 1000)

**Used on:** Banner image on /case-studies/

```
Wide banner: a dark lab bench with a magnifier over an abstract chart, methodical feel Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.35  `banner-about.png`  (1920 x 1000)

**Used on:** Banner image on /about/

```
Wide banner: a modern dark office workspace with green accent lighting and a world map wall (no people) Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P2.36  `banner-contact.png`  (1920 x 1000)

**Used on:** Banner image on /contact/ and /book-a-strategy-meeting/

```
Wide banner: a dark desk with a laptop showing a blank calendar and a green message icon Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1920x1000px, aspect ratio 1.91:1. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

## Priority 3: resource library cards

### P3.01  `blog-seo.png`  (1200 x 864)

**Used on:** Resource library card: SEO pillar

```
Card image: a dark search bar shape with green light lines spreading into a site tree Composition: ~4:3 editorial card thumbnail, one clear central subject that reads at 400px wide, simple background, consistent lighting across all seven cards. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1200x864px, aspect ratio 4:3. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P3.02  `blog-aeo.png`  (1200 x 864)

**Used on:** Resource library card: AEO pillar

```
Card image: question bubbles and a single green answer card Composition: ~4:3 editorial card thumbnail, one clear central subject that reads at 400px wide, simple background, consistent lighting across all seven cards. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1200x864px, aspect ratio 4:3. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P3.03  `blog-geo.png`  (1200 x 864)

**Used on:** Resource library card: GEO and AI search pillar

```
Card image: an AI orb with citation threads to document tiles Composition: ~4:3 editorial card thumbnail, one clear central subject that reads at 400px wide, simple background, consistent lighting across all seven cards. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1200x864px, aspect ratio 4:3. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P3.04  `blog-agentic.png`  (1200 x 864)

**Used on:** Resource library card: Agentic AI SEO pillar

```
Card image: small robots running workflows on a dark board Composition: ~4:3 editorial card thumbnail, one clear central subject that reads at 400px wide, simple background, consistent lighting across all seven cards. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1200x864px, aspect ratio 4:3. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P3.05  `blog-healthcare.png`  (1200 x 864)

**Used on:** Resource library card: Healthcare cluster

```
Card image: a calm dark medical icon set with green cross Composition: ~4:3 editorial card thumbnail, one clear central subject that reads at 400px wide, simple background, consistent lighting across all seven cards. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1200x864px, aspect ratio 4:3. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P3.06  `blog-gaming.png`  (1200 x 864)

**Used on:** Resource library card: Gaming cluster

```
Card image: a game controller with a compliance shield Composition: ~4:3 editorial card thumbnail, one clear central subject that reads at 400px wide, simple background, consistent lighting across all seven cards. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1200x864px, aspect ratio 4:3. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```

### P3.07  `blog-printing.png`  (1200 x 864)

**Used on:** Resource library card: Printing cluster

```
Card image: packaging cartons, labels and a press roller Composition: ~4:3 editorial card thumbnail, one clear central subject that reads at 400px wide, simple background, consistent lighting across all seven cards. Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. Materials: satin-matte plastics, smoked dark glass, brushed graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, next-generation search technology. Output 1200x864px, aspect ratio 4:3. Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, cartoonish flat clip-art, low resolution, jpeg artefacts, noise.
```
