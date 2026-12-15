---
name: apple-liquid-bento-poster
description: Generate 4K (2160x2700) Apple HIG + SwiftUI Liquid Glass Bento carousels and posters with continuous squircle curvature, Capsule() pills, Apple SF Pro Text, 3-tier visual hierarchy, clean translucent highlights, and custom Apple Blue abstract mesh backdrops. Trigger with /apple-liquid-bento-poster or when designing Apple-grade social posters/carousels.
---

# Apple Liquid Bento Poster (4K SwiftUI-Grade)

Design and render 4K (`2160×2700`, 4:5 portrait, JPEG `quality=100`, 4:4:4 `subsampling=0`) carousels and single posters using Apple Liquid Glass, G2 `.continuous` squircles, exact `Capsule()` pills, and **Apple SF Pro Text**.

## Core Design Rules

1. **Typography — Unified Apple SF Pro Text (`SFNS.ttf`, `Optical Size = 17`)**
   - Set variation axes `[100, 17, 400, weight]` (`400–480` body, `560–640` labels/pills, `700` headlines & `**bold**` emphasis).
   - Do **not** mix monospace fonts into UI cards or pills.
   - Use plain, everyday English that anyone can scan in 3 seconds—never AI-slop hype.

2. **Exact Apple Curvature (No Boxy Corners)**
   - **Cards:** G2 `.continuous` squircle (`n = 4.5`, `1.28×` edge extension).
   - **Pills:** Exact Euclidean `Capsule()` (`r = min(w, h) / 2`) with subpixel text centering:
     - `tx = x + (rw - tw) / 2 - bbox[0]`
     - `ty = y + (rh - th) / 2 - bbox[1]`

3. **Borderless Liquid Glass (Zero Dark Borders, Zero Neon Glow)**
   - Frosted `GaussianBlur(44)` backdrop refraction + milky top specular sheen + soft `2px` 145° white light rim + soft neutral elevation shadow.
   - **Never** draw dark outer hairline borders around glass cards or pills.
   - Primary hero cards use 145° Apple System Blue (`#0a84ff` → `#0071e3` → `#0051b3`).

4. **3-Tier Visual Hierarchy & Tight Card Hugging**
   - **Tier 3 (Compact Context):** 2-column Bento row (`43px`), e.g. `WHAT IT DOES` + `WHY IT MATTERS`.
   - **Tier 2 (Workflow):** Full-width frosted card (`49px`), e.g. `HOW IT WORKS` / `HOW GOVERNMENTS USE IT`.
   - **Tier 1 (Hero Impact):** Dominant Apple Blue card (`57px`), e.g. `PUBLIC MONEY SAVED` / `CORE IMPACT`.
   - Cards **hug their text tightly** with uniform `40–46px` gutters—no blank voids inside cards and no status dots next to headers.

5. **Clean Translucent Highlights (`==...==` + `**...**`)**
   - `==phrase==` renders a crisp `12px`-radius translucent pill behind key words (`rgba(255, 218, 42, 0.34)` or `rgba(10, 132, 255, 0.16)` on light glass; `rgba(255, 255, 255, 0.23)` on Apple Blue—never yellow-on-blue).

6. **Custom Blue Abstract Backdrop**
   - Multi-wave Apple Blue / Sky Azure / Ice Mist fluid ribbons rendered in `float32`, bicubic-upsampled with `0.4`-LSB dithering to eliminate 8-bit banding. Keep the top 22% airy (`#F5F8FC`) for `#16181D` headline contrast.

## Quick Usage (Native SwiftUI + Metal Engine — Recommended on macOS)

Compile and run `scripts/ApplePosterRenderer.swift` (Swift 6.4 + SwiftUI `MeshGradient` + CoreText SF Pro + `SF Symbols` + `ImageRenderer` at `scale = 2.0` → `2160×2700`):

```bash
swiftc -O scripts/ApplePosterRenderer.swift -o /tmp/ApplePosterRenderer
/tmp/ApplePosterRenderer --config deck.json --out ./output_slides
```

Cross-platform Python fallback (`Pillow` + `NumPy`):

```bash
python3 scripts/render_bento_deck.py --config deck.json --out ./output_slides
```

## Hyper-Quality Renderer Upgrade Paths

- **Swift + SwiftUI + Metal (macOS Native — Highest Quality):** Use SwiftUI `ImageRenderer` (`scale: 2.0` / `3.0`) with native `MeshGradient`, `.glassEffect()`, `RoundedRectangle(cornerRadius: r, style: .continuous)`, `Capsule()`, and native `CoreText` SF Pro rendering.
- **HTML/CSS + Playwright (Chromium 4K):** `backdrop-filter: blur(28px) saturate(180%)`, CSS `linear-gradient(145deg, ...)`, native macOS SF Pro Text, and `deviceScaleFactor: 2` screenshot.
- **Rust (`skia-safe` / `tiny-skia` + `cosmic-text`):** Sub-second 16-bit-per-channel (`f16`/`f32`) rendering with HarfBuzz shaping.
