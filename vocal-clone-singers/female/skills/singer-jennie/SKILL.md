---
name: singer-jennie
description: Female K-Pop / Pop vocal clone modeled on Jennie (BLACKPINK / Ruby). High-energy delivery, breathy low register, and sharp modern pop top-end. Powered by local voice-clone-agent with F5-TTS and RVC v2 (RMVPE) fallback.
command: /singer-jennie
category: vocal-clone-singers/female
---

# Singer Jennie (`/singer-jennie`)

Vocal clone profile for **Jennie Kim** (*like JENNIE*, *Mantra*, *SOLO*).

## Reference Audio
- **Directory:** `vocal-clone-singers/female/skills/singer-jennie/ref/`
- **Reference Vocal:** `ref_jennie_hook.wav`
- **Transcript:** *"Special edition and your AI couldn't copy, I'm leaving clues to fit in"*

## Local Execution Pipelines
### 1. Zero-Shot TTS (F5-TTS)
```bash
python scripts/infer_voice.py --ref-audio vocal-clone-singers/female/skills/singer-jennie/ref/ref_jennie_hook.wav --ref-text "Special edition and your AI couldn't copy" --gen-text "<lyrics>" --output assets/jennie_vocals.wav
```

### 2. Singing Voice Conversion (RVC v2 + RMVPE)
```bash
python scripts/infer_singer.py --input assets/guide_vocal.wav --artist jennie --pitch 0 --index-rate 0.88 --output assets/jennie_cloned_lead.wav
```

## Mixing Blueprint (GarageBand / Logic)
- **Pitch Correction:** Snap to scale, 0 ms retune speed.
- **EQ:** High-pass at 110 Hz, dip -2.5 dB at 350 Hz, shelf +4.5 dB at 10 kHz.
- **Compression:** 4:1 ratio, 5 ms attack, 40 ms release, 3 dB gain reduction.
