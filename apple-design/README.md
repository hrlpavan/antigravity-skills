# Apple Design Skills (`apple-design`)

Production Apple HIG, SwiftUI Liquid Glass, and native macOS rendering skills for `antigravity-skills`.

## Included Skills

| Skill | Purpose |
| --- | --- |
| [`apple-post`](skills/apple-post/SKILL.md) | `/apple-post` slash command workflow to turn any topic, stat, or product into a 4K Apple-grade poster/carousel and optionally publish it. |
| [`apple-liquid-bento-poster`](skills/apple-liquid-bento-poster/SKILL.md) | 4K (`2160×2700`) SwiftUI `MeshGradient` + Liquid Glass + `.continuous` squircle + `SF Pro Text` + `SF Symbols` carousel & poster generator (`ApplePosterRenderer.swift` + Python fallback). |
| [`apple-blue-surface`](skills/apple-blue-surface/SKILL.md) | Apple HIG System Blue tonal gradient surface (`#0a84ff` → `#0071e3` → `#0051b3`) with crisp glass rim and zero-glow elevation. |

## Install Locally

```bash
ln -sfn "$(pwd)/apple-design/skills/apple-liquid-bento-poster" ~/.gemini/config/skills/apple-liquid-bento-poster
ln -sfn "$(pwd)/apple-design/skills/apple-blue-surface" ~/.gemini/config/skills/apple-blue-surface
```
