---
name: singer-lisa
description: >-
  Female singer vocal clone profile for Lisa using the local voice-clone-agent
  engine (F5-TTS) to synthesize 24-bit / 44.1 kHz vocal stems and match her
  bright, expressive pop/melodic-rap delivery and GarageBand vocal chain. Use
  whenever the user invokes /singer-lisa or asks for a song sounding like Lisa.
---

# Singer Profile: Lisa (Female)

- **Gender**: Female (`vocal-clone-singers/female/`)
- **Vocal DNA**: Bright, confident pop / melodic-rap tone; crisp consonants, tight rhythmic pocket, light chest-to-head blend, minimal heavy vibrato.
- **Engine**: Local `voice-clone-agent` (`F5-TTS` via `render_singer_vocal.py`).

## 1. Reference Sample Setup
Place Lisa's clean `5–15s` dry acapella reference clip and exact transcript in `./references/`:
- `references/ref.wav` (dry vocal, no backing beat)
- `references/ref_text.txt` (exact words of `ref.wav`)

## 2. Synthesize Vocal Stem
```bash
python3 ../../../skills/vocal-singer-trainer/scripts/render_singer_vocal.py \
  --ref "$(pwd)/references/ref.wav" \
  --ref-text "$(cat references/ref_text.txt)" \
  --lyrics-file lyrics.txt \
  --speed 1.02 \
  --out lisa_vocal_24bit.wav
```

## 3. GarageBand Vocal Chain (`/garageband-audio-engineering`)
- **Channel EQ**: HPF `95 Hz`, gentle dip `-2 dB` at `280 Hz`, presence boost `+2 dB` at `3.2 kHz`, air shelf `+2.5 dB` above `10 kHz`.
- **Compressor**: Ratio `4:1`, Attack `10 ms`, Release `60 ms`, `4–6 dB` GR.
- **Sends**: Light tight `Ambience` + quarter/eighth-note `Master Echo` throw on phrase endings.
