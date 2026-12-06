---
name: singer-ariana
description: >-
  Female singer vocal clone profile modeled on Ariana Grande using the local
  voice-clone-agent engine (F5-TTS) to synthesize 24-bit / 44.1 kHz vocal stems
  with airy soprano tone, silky head-voice transitions, and GarageBand vocal
  chain. Use whenever the user invokes /singer-ariana or asks for an Ariana
  Grande style vocal.
---

# Singer Profile: Ariana (Female)

- **Gender**: Female (`vocal-clone-singers/female/`)
- **Vocal DNA**: Airy, silky pop/R&B soprano; breathy chest-to-head transitions, agile melismatic runs, bright `10–12 kHz` top-end shimmer.
- **Engine**: Local `voice-clone-agent` (`F5-TTS` via `render_singer_vocal.py`).

## 1. Reference Sample Setup
Clean `14s` dry acapella reference clip and transcript in `./references/`:
- `references/ref.wav` (24 kHz mono dry acapella)
- `references/ref_text.txt`

## 2. Synthesize Vocal Stem
```bash
/Users/pavankumars/.gemini/antigravity/scratch/voice-clone-agent/.venv/bin/python \
  ../../../skills/vocal-singer-trainer/scripts/render_singer_vocal.py \
  --ref "$(pwd)/references/ref.wav" \
  --ref-text "$(cat references/ref_text.txt)" \
  --lyrics-file lyrics.txt \
  --speed 1.0 \
  --out ariana_vocal_24bit.wav
```

## 3. GarageBand Vocal Chain (`/garageband-audio-engineering`)
- **Channel EQ**: HPF `95 Hz`, gentle dip `-2 dB` at `280 Hz`, silky presence `+2 dB` at `3.4 kHz`, air shelf `+3 dB` above `10.5 kHz`.
- **Compressor**: Ratio `3.5:1`, Attack `12 ms`, Release `75 ms`, `4–5 dB` GR, Auto Gain **Off**.
- **Sends**: Lush `Master Reverb` (`28%`) + `dotted 1/8` `Master Echo` throw (`22%`) on phrase endings.
