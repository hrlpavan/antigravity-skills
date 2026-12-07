---
name: dj-production-pipeline
description: >-
  Curate trending DJ tracks, separate stems (Demucs), extract BPM/key/MIDI
  (Librosa + Basic Pitch), and assemble multi-instrument remixes with Type 1
  SMF1 MIDI, 24-bit WAV stems, and macOS GarageBand automation. Use whenever the
  user invokes /dj-production-pipeline or asks for a DJ remix automation
  pipeline.
---

# Antigravity DJ Production Pipeline (`/dj-production-pipeline`)

End-to-end DJ track curation, stem/feature extraction, multi-instrument remixing, and Apple GarageBand automation. For the complete architecture and reference code, read [references/antigravity-dj-production-training-guide.md](./references/antigravity-dj-production-training-guide.md).

## 1. 4-Stage Pipeline
1. **Curator & Fetcher**: Fetch trending dance/DJ charts (Spotify/Beatport) and download high-quality audio via `yt-dlp` (`FFmpegExtractAudio` WAV).
2. **Stem & Feature Extraction**:
   - `demucs` (`--two-stems=vocals` or 4-stem) for isolated Drums, Bass, Melodic, Vocal stems.
   - `librosa` for BPM/beat-frame & chroma key estimation.
   - `basic-pitch` (`ICASSP_2022_MODEL_PATH`) for audio-to-MIDI transcription.
3. **Arrangement & Multi-Instrument Synthesis**:
   - Construct **Type 1 SMF1** multitrack MIDI (`Conductor` + `Mono Sub`, `Reese/Acid Bass`, `Rhodes/Bell Keys`, `Tropical/Pluck Arp`, `Supersaw Chords`, `Strings/Brass Swells`, `Festival/Afro-Tech Drums`) with `CC11` sidechain pumping and `CC74` filter sweeps.
4. **GarageBand Injection & Hybrid Export (`output_project/`)**:
   - Launch/import into Apple GarageBand (`com.apple.garageband10`) via AppleScript/JXA.
   - Export `master_render.wav` (`24-bit / 44.1 kHz`, `-1.0 dBFS` ceiling), `sequence_master.mid` (Type 1), `stems/` (`drums.wav`, `bass.wav`, `synths.wav`, `vocals_fx_bar1.wav`), and `metadata.json`.
