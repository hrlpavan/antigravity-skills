---
name: apple-blue-surface
description: Apply Apple HIG System Blue tonal gradient surface (#0a84ff -> #0071e3 -> #0051b3) with crisp 1px glass rim, top specular highlight, and neutral elevation shadow (zero neon/glow) to cards, pills, and floating buttons. Trigger with /apple-blue-surface.
---

# Apple HIG System Blue Surface (Zero-Glow)

Use this surface treatment for executive cards, floating action pills, and primary hero surfaces when you want Apple-grade depth without neon or colored glow.

## Core CSS Tokens

```css
.apple-blue-surface {
  background: linear-gradient(145deg, #0a84ff 0%, #0071e3 52%, #0051b3 100%);
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.22);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.28),
    0 12px 28px rgba(0, 0, 0, 0.10);
}
```

## Pill / Button Variant

```css
.apple-blue-pill {
  background: linear-gradient(145deg, #0a84ff 0%, #0071e3 52%, #0051b3 100%);
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.22);
  border-radius: 9999px;
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.28),
    0 8px 20px rgba(0, 0, 0, 0.14);
  transition: transform 0.2s ease, filter 0.2s ease;
}
.apple-blue-pill:hover {
  filter: brightness(1.04);
  transform: translateY(-2px);
}
```

## Rules
1. **Never** use colored outer `box-shadow` glow or `radial-gradient` neon blooms.
2. Keep dividers inside the surface subtle (`rgba(255, 255, 255, 0.16)`).
3. Use `rgba(255, 255, 255, 0.80)` for secondary labels and `#ffffff` for primary values.
