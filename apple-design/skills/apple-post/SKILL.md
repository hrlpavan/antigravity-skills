---
name: apple-post
description: Create and optionally publish custom 4K (2160x2700) Apple Liquid Glass Bento posters and carousels using native SwiftUI (MeshGradient, .continuous squircles, Capsule() pills, SF Symbols, CoreText SF Pro). Trigger with /apple-post.
---

# `/apple-post` — Custom 4K Apple-Grade Post & Carousel Builder

Use this slash command to turn any topic, product, stat, or announcement into a **4K (`2160×2700`, 4:5)** Apple-grade poster or carousel using the native SwiftUI engine in [`apple-liquid-bento-poster`](../apple-liquid-bento-poster/SKILL.md).

## Workflow

1. **Gather Inputs (if not already given)**
   - Topic / product / stats to highlight
   - Single poster (`1` slide) or carousel (`N` slides)
   - Target account if publishing (e.g., `@valrendglobal`)

2. **Author `deck.json`**
   - Use plain, punchy English (no AI-slop hype, no em dashes `—` unless requested).
   - Apply the **3-tier visual hierarchy** on product/detail slides:
     - `what` + `why` (compact 2-column context row)
     - `how` (full-width workflow card)
     - `impact` (dominant Apple System Blue hero card)
   - Use `**bold**` and `==highlight==` sparingly on key numbers and phrases.
   - Pick crisp `SF Symbols` (e.g. `flame.fill`, `shield.checkered`, `chart.xyaxis.line`, `bolt.shield.fill`, `checkmark.seal.fill`).

3. **Render at Native 4K (`2160×2700`)**
   ```bash
   swiftc -O ~/.gemini/config/skills/apple-liquid-bento-poster/scripts/ApplePosterRenderer.swift -o /tmp/ApplePosterRenderer
   /tmp/ApplePosterRenderer --config deck.json --out ./output_slides
   ```
   *(Cross-platform fallback: `python3 ~/.gemini/config/skills/apple-liquid-bento-poster/scripts/render_bento_deck.py --config deck.json --out ./output_slides`.)*

4. **Inspect & Publish**
   - Visually inspect rendered `slide_*.jpg` frames before sharing.
   - Stage into `browser_sandbox/uploads/` and publish in **4:5 portrait** framing with Original filter and a natural, human caption.
