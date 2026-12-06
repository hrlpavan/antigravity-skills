---
name: singer-mitraz
description: >-
  Male singer vocal clone profile for Mitraz using the local voice-clone-agent
  engine (F5-TTS) to synthesize 24-bit / 44.1 kHz vocal stems and match his
  warm, breathy Indian indie-pop / Afro-R&B tenor delivery and GarageBand vocal
  chain. Use whenever the user invokes /singer-mitraz or asks for a song with a
  Mitraz-style male vocal.
---

# Singer Profile: Mitraz (Male)

- **Gender**: Male (`vocal-clone-singers/male/`)
- **Vocal DNA**: Warm, breathy Indian indie-pop / Afro-R&B tenor; intimate `150–400 Hz` chest resonance, soft phrasing, smooth falsetto lifts on chorus hooks.
- **Engine**: Local `voice-clone-agent` (`F5-TTS` via `render_singer_vocal.py`).

## 1. Reference Sample Setup
Place a clean `5–15s` dry acapella reference clip and exact transcript in `./references/`:
- `references/ref.wav` (dry vocal, no backing beat)
- `references/ref_text.txt` (exact words of `ref.wav`)

## 2. Synthesize Vocal Stem
```bash
python3 ../../../skills/vocal-singer-trainer/scripts/render_singer_vocal.py \
  --ref "$(pwd)/references/ref.wav" \
  --ref-text "$(cat references/ref_text.txt)" \
  --lyrics-file lyrics.txt \
  --speed 0.96 \
  --out mitraz_vocal_24bit.wav
```

## 3. GarageBand Vocal Chain (`/garageband-audio-engineering`)
- **Channel EQ**: HPF `85 Hz`, warm body preserved around `180–300 Hz`, gentle air `+1.5 dB` above `11 kHz` (avoid harsh `3–4 kHz` boost).
- **Compressor**: Ratio `3:1`, Attack `15 ms`, Release `90 ms`, `3–5 dB` GR.
- **Sends**: Lush warm `Master Reverb` (`25–35%`) + subtle `Master Echo` on hook tails.
