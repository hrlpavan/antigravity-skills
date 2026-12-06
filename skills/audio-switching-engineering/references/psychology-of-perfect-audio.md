# The Psychology behind Perfect Audio — Complete Breakdown

Source: *The Psychology behind Perfect Audio* by Editing Explained (`https://youtu.be/v_64bga1RWg`, `1:17:59`).

## 1. Sound Engineering vs. Sound Design
- **Sound Design** = Creative (choosing whooshes, risers, foley, music).
- **Sound Engineering** = Technical (controlling frequency, headroom, loudness, stereo field, and noise floor so the creative mix hits without fatigue). `50%` of viewer retention on video depends on sound quality.

## 2. Core Physics of Sound
- **Wavelength & Frequency (`Hz`)**: Inversely correlated—shorter wavelength = higher frequency (`Hz`), longer wavelength = lower frequency.
- **Amplitude (`dB`)**: Wave height / perceived loudness.

## 3. Sample Rate, Bit Depth & Bitrate
- **Sample Rate (`48,000 Hz` / `48 kHz`)**: Industry standard for video/audio editing (48,000 snapshots per second, giving headroom for post-processing).
- **Bit Depth (`24-bit` / `32-bit float`)**: Controls dynamic range and detail. `32-bit float` allows recovering clipped audio in post; `16/24-bit` clips permanently if pushed past `0 dBFS`.
- **Bitrate**: Data stored per second; higher bitrate preserves transient detail.

## 4. Mono vs. Stereo, Clipping & Headroom
- **Mono**: Equal signal in Left and Right channels—mandatory for talking-head / dialogue so headphone listeners never feel lopsided mic drift.
- **Stereo**: Independent Left/Right levels—use for music, ambience, and spatial SFX.
- **Clipping**: Occurs when signal touches `0 dBFS` (even for `1 ms`), causing harsh digital distortion.
- **Headroom**: Safe margin between `-5 dBFS` and `0 dBFS`. Target **`-6 dBFS`** average in the mixer and **`-1.0 dBFS`** peak ceiling.

## 5. Loudness Standards
- **`dBFS`**: Used *inside* the NLE/DAW while editing (`-6 dBFS` target, `0 dBFS` ceiling).
- **`LUFS`**: Perceived loudness for *final delivery* (**`-14 LUFS`** standard for YouTube/Instagram/web).
- **`RMS`**: Legacy average-power metric replaced by `LUFS`.
- **`Peak`**: Loudest instantaneous point (`-1.0 dBFS` max).

## 6. Bonus Production Workflow
1. **Track-Level Noise Reduction**: Apply at the **Track** level (not per-clip) so calculation is consistent across cuts.
2. **Adobe Podcast + Presence Restore**: Export dialogue as `.wav` at `-6 dBFS` → run through Adobe Podcast → re-import and gently boost `4,000–6,000 Hz` (sharpness/presence) to counter any AI muffling.
3. **Codecs**: `.wav` for multi-stage processing; `.mp3` / AAC only for final upload.
