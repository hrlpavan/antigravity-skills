---
name: hrl-rapid-4x3
description: Create "12-hour edit" style multi-layer 4:3 (1440x1080, 60fps) velocity & VFX edits modeled on Reels DggdbJ-Kz5O, Dc_2Y1qI0ZH, and Dc9Lq73zdTm—combining rapid multi-scene cuts, Pexels B-roll, local DVR/Finder effects (or procedurally generated effects), local Mac SFX + Pixabay SFX fallback, and a multi-track DaVinci Resolve FCP7 XML (V1-V5, A1-A4). Trigger with /hrl-rapid-4x3.
---

# HRL Rapid 4:3 Multi-Layer Edit (`/hrl-rapid-4x3`)

Build **"12-hour edit" quality** transformative **4:3 (`1440x1080`, `60fps`)** edits modeled on:
- `https://www.instagram.com/reel/DggdbJ-Kz5O/` — rapid 0.25s–1.2s velocity cuts, stark high-contrast monochrome/selective color, risers + sub-drops.
- `https://www.instagram.com/reel/Dc_2Y1qI0ZH/` — Pexels/mixed-media B-roll intercuts (macro eye, particles, light tunnels, golden-ratio/atom wireframes), 1–2 frame negative flashes, chromatic aberration, `"THE END"` card.
- `https://www.instagram.com/reel/Dc9Lq73zdTm/` — X-ray/invert match-cuts, HUD tracking reticles & technical callout lines, subject-behind-text masking.
- `@willrvail` (`https://www.instagram.com/reel/Df97b3bxVUL/`) — Will Vail's **16-Effect Viral Breakdown** + **Audio Pre-Lapping**:
  1. **Low Shutter / Low Shutter Motion** (stepped-frame trail / `tblend` shutter drag)
  2. **Inverted Effect** (1–3 frame negative invert on beat hits)
  3. **Match Cut** (object/eye/pose continuity across cuts)
  4. **Detail Shots** (macro close-ups / Pexels detail intercuts)
  5. **Lens Distortion** (optics warp / fisheye punch into transitions)
  6. **Object Reveal & Object Pop** (mask wipe / cutout scale pop)
  7. **Directional Blur** (horizontal/radial whip blur on transitions)
  8. **Silhouette Shot** (crushed high-contrast backlit silhouette)
  9. **Flash Effect & Flash Cut Effect** (white exposure spike + 2–4 frame flash-cut burst)
  10. **Mask Overlay & Rotoscope Effect** (split-screen/geometric mask + subject cutout over text/background)
  11. **B&W Glow Effect** (stark monochrome + halation/bloom glow)
  12. **Audio Pre-Lapping:** Start transition whooshes, risers, and bass swells **3–4 frames before** the visual cut so every transition hits with physical weight.
- `@furyssv` (`https://www.instagram.com/reel/DfXNADBqWLZ/`) — **Visceral Visual Hook:**
  - Open **Frame 1 (0.0s–0.6s)** with an extreme **macro eye/iris, silhouette, or high-tension close-up** to lock viewer attention immediately, then cut into deep-shadow/amber-vs-cold-fog contrast shots.
- `@iam_ar_un` (`https://www.instagram.com/reel/DdB5FNTMaUR/`) — **SFX Tuning & Music Stop Techniques:**
  1. **The Stem Cut:** Cut out the music stem/melody cleanly before a key beat/dialogue hit and add a **reverb tail** to smooth out the stop (never a harsh abrupt mute).
  2. **The Reverb Ring-Out:** Slice out the continuous beat from the music track and let a **Studio Reverb** tail ring out into brief silence before the drop slams back in.
  3. **Riser + Whoosh Stack:** Stack **3 frequency layers** across major transitions: **Riser/Transition** (highs) + **Mid Whoosh** (mids) + **Low Whoosh / Sub-Drop** (lows).

## Core Rules (Non-Negotiable)
1. **Canvas:** **4:3 (`1440x1080`, `60fps`)**.
2. **Pacing (Zero Static 25s Clips):**
   - Total duration: **12–20 seconds**, **20–40 cuts**.
   - **Intro burst:** 4–8 micro-cuts (`0.15s–0.45s`) with HUD reticles, flash frames, and a riser.
   - **Body:** `0.4s–1.1s` velocity-ramped hero shots intercut with **Pexels B-roll** and **2-frame X-ray / negative-invert match-cuts** on beats.
   - **Outro:** Clean 1.5s–2.0s hold on title card / `@hrlefx` mark.
3. **Pexels B-Roll (`https://www.pexels.com`):**
   - Search and download thematic B-roll from Pexels (e.g., macro eye/iris, smoke/particles, rain, city lights, falling silhouette, abstract light tunnel, clockwork, fire) to weave between main shots so every edit is visually rich and transformative.
4. **Effects & Transitions (Local DVR/Finder First → Procedural Fallback):**
   - **First**, use the user's installed DaVinci Resolve packs & settings in `/Users/pavankumars/Media_Production/DaVinci Resolve/`:
     - Transitions & Shakes: `Inner File DavinResolve/MrAlexTechUltimateSeamless.drfx`, `Inner File DavinResolve/Important plugins/Twitch Shake.drfx`, `Inner File DavinResolve/Swift Pack 2.drfx`, `Inner File DavinResolve/Important plugins/76_SWIFT_Transitions_LUTs and_Titles_v2.1_DaVinci`, `Inner File DavinResolve/Art 3 Studio - Zoom Presets/Art 3 Studio - Zoom Presets.drfx`, `Inner File DavinResolve/MagicZoomV3.drfx`, `Inner File DavinResolve/MagicAnimateV3.0.drfx`, `Inner File DavinResolve/Hopes Retiming.drfx`
     - Flicker / Glow / Grade / Masking: `Inner File DavinResolve/Art 3 Studio - Flicker Effects Free/Art 3 Studio - Flicker Effects Free.drfx`, `Inner File DavinResolve/Important plugins/Electrify.drfx`, `Inner File DavinResolve/Glass Effect 2/Glass Macro_Skillardo.setting`, `Inner File DavinResolve/Haze.setting`, `FileDaVInci/4K_Quality_Enhance_CC.setting`, `FileDaVInci/settingsfile/LM_Stylize Pack Lite.drfx`, `FileDaVInci/settingsfile/LM_Masking Lite.drfx`, `FileDaVInci/settingsfile/Wobble Tool.drfx`, `FileDaVInci/Neo Starter Pack V1.5/NeoFX Starter Pack.drfx`, `MV Essentials Music Drb,Drfx file/MV Essentials Lite [2WINVISUALS] .drfx`
   - **If a needed effect/overlay isn't on disk**, **create it** using **`https://geometric-art.com`** (for geometric patterns, golden-ratio/sacred-geometry spirals, optical/kaleidoscope visuals, and abstract wireframe effects) or **procedurally** (Python/PIL + `ffmpeg` generated HUD tracking reticles, blueprint PNG/MOV overlays, 2-frame X-ray/invert flash clips, chromatic RGB-split mattes, film grain, light leaks) and place them in the project's `media/fx/` folder so the XML links them directly.
5. **Transformative Audio (Local Mac SFX First → Pixabay Fallback) & Vibe-Matched Ducking (`https://youtu.be/nQ50HyeBHDg`):**
   - **Match Music & SFX to the Film's Vibe:** Pick a beat and SFX palette that fit the scene's world (e.g., for street racing / *Tokyo Drift*: phonk/drift beat + extracted turbo/exhaust/tire-screech SFX + clean whooshes/sub-drops; avoid off-vibe UI/camera clicks).
   - **4-Point Look-Ahead Ducking (`nQ50HyeBHDg` Auto + Manual Pattern, Baked into `A1` WAV):**
     - Never write FCP7 XML `<effectid>audiolevels</effectid>` keyframes (DaVinci Resolve clips them above `0 dB`). Instead, bake a 4-point S-curve ducking envelope directly into the `48kHz` `A1` music WAV (`audiolevels=0` in XML):
       1. **Look-Ahead (`15–50 ms` before dialogue/hit):** Start ducking slightly before speech or impact onset so music never reacts late.
       2. **Duck Level (`-16 dB` to `-20 dB`, ~`0.10–0.16` linear):** Hold flat across spoken phrases and short pauses/breaths so music doesn't pump back up mid-sentence.
       3. **Smooth Recovery:** Ramp smoothly back to `0 dB` (`0.80` mix headroom) after dialogue ends or into the beat drop, with brief `140 ms` `-4 to -6 dB` micro-ducks under major sub-drops/impacts.
   - Drive the edit with custom music (`A1`) + layered SFX (`A2–A4`) from `/Users/pavankumars/Media_Production/DaVinci Resolve/SFX FOR UNIVERSAL EDIT/`:
     - **Risers:** `HRL's SFX/Buildup SFX`
     - **Whooshes:** `HRL's SFX/Whoosh SFX`, `Audio/Whoosh Swoosh Sounds - pack 1`..`5`, `Audio/Cinematic Whoosh Swoosh Sounds - pack 1`..`5`
     - **Impacts:** `Audio/Cinematic Epic Trailer Hit and Impact Sounds - Pack 1`, `Audio/Epic Cinematic Trailer Impact - Pack 2`
     - **Sub Drops:** `Audio/Cinematic Sub Drop`, `Audio/Subdrop Low+Hi`, `Audio/Subdrop Low`
     - **Glitches / Clicks / HUD:** `Audio/Glitch transition sounds`, `Audio/30 Glitch Sound Effects Pack`, `Audio/Clicks`, `Audio/Digital HUD Interface Sounds`, `Audio/Camera`
     - Also check `THE KX SFX PACK` and `The KX Ver2.0 SFX`.
   - **If a needed SFX is missing locally**, search and download it from **Pixabay Sound Effects** (`https://pixabay.com/sound-effects/search/sfx/`) into `media/sfx/`.

## Workflow
1. **Scout Main Footage (Fast Keyframe Seek):**
   - Never run full-movie `fps=1/...` decoding on 4K files. Use fast `-ss <sec> -skip_frame nokey` per sample into a tiled contact sheet (`ffmpeg` + `read_file`) to pick 15–20 high-contrast main shots.
2. **Fetch Pexels B-Roll (`pexels.com`):**
   - Download 5–10 thematic B-roll clips from Pexels into `media/broll/` to intercut between main shots.
3. **Select Music + Build Beat Map:**
   - Pick/fetch the music track (48kHz WAV) and detect beat/onset timestamps (`librosa` / energy peaks).
4. **Gather Local SFX + Pixabay Fallback + Generate Custom FX:**
   - Pick verified local SFX files (plus Pixabay SFX if any slot needs a sound not in the local packs).
   - Generate any missing visual overlays/transitions (HUD reticles, 2-frame invert/X-ray flashes, chromatic/film-grain overlays) into `media/fx/`.
5. **Export Multi-Layer DaVinci Resolve FCP7 XML (No Preview MP4 Unless Requested):**
   - Export **4:3 (`1440x1080`, `60fps`)** FCP7 `.xml` (`xmeml version="4"`) with `file://` URLs and **strictly enforce all 5 video tracks + transitions + 4 audio tracks**:
     - `V1`: Main footage + Pexels B-roll (20–35 rapid cuts, `Basic Motion` zoom-punch/shake keyframes on every beat hit, speed-ramp retiming) **PLUS at least 12–20 `<transitionitem>` elements** (`Cross Dissolve`, `Dip to Color Dissolve` 3–4 frame white optical flash, `Slide`/`Push` whip transitions) with proper `in`/`out` clip handles.
     - `V2`: Masked/kinetic typography (`THE END`, 1–2 word focal callouts) — **>= 4 clips**.
     - `V3`: X-ray / 2-frame negative-invert match-cuts & `geometric-art.com` / procedural spiral accents — **>= 4 clips**.
     - `V4`: HUD tracking reticles / blueprint geometry / wireframe overlays (`<compositemode>screen</compositemode>`) — **>= 4 clips**.
     - `V5`: Optical flash / film grain / chromatic aberration / light-leak overlays (`<compositemode>add</compositemode>` or `screen`) — **>= 4 clips**.
     - `A1`: Music (`48kHz WAV`)
     - `A2`: Risers & Sub-drops
     - `A3`: Impacts & Hits
     - `A4`: Whooshes, Glitches & HUD/Camera clicks (**total SFX across `A2–A4` must be >= 15 clips**, synced to transitions and beat hits).
   - **Mandatory XML Audit Before Finishing:** Parse the exported `.xml` with Python and verify `V1` has `>= 12` `<transitionitem>`s, `V2–V5` each have `>= 4` clips, and `A2–A4` have `>= 15` SFX clips total. Never deliver a flat cut-only `V1` timeline.
   - Skip rendering a preview `.mp4` unless explicitly requested. If an `.mp4` is requested, strip container metadata (`-map_metadata -1 -fflags +bitexact -movflags +faststart`).
