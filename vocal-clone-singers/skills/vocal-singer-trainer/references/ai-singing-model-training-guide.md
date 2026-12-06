# Singing Voice Fundamentals & AI Model Training Guide

This guide compiles essential vocal pedagogy, fundamental singing mechanics, and practical AI dataset curation techniques to help you train or fine-tune an AI singing voice model (e.g., DiffSinger, SVS architectures, RVC, or custom acoustic models).

---

## 1. Fundamentals of Human Singing Mechanics

When building or training an AI model to sing, understanding vocal mechanics helps you evaluate pitch stability, formant transitions, register shifts, and articulation quality in your training datasets.

### A. Breath Support & Subglottic Pressure
* **Mechanism**: Diaphragmatic breathing and engaged intercostal muscles provide steady subglottic air pressure ($P_{sub}$).
* **Significance for AI**: Irregular breath support leads to pitch sagging, unstable dynamics, and inconsistent energy envelopes ($F_0$ and RMS instability).
* **Reference Tutorial**:
  * [Stop Singing from Your Throat & Proper Vocal Technique (VoxGuru)](http://www.youtube.com/watch?v=j8GELlbYlBk)

### B. Vocal Registers & Resonance
* **Chest Voice (Modal)**: Thick vocal cord closure, rich in lower harmonic overtones ($H_1, H_2$).
* **Head Voice**: Thin vocal fold elongation, higher resonance localized in the oral/nasal cavities.
* **Mixed Voice**: The transitional balance between chest and head voice, critical for smooth transitions across the break (*passaggio*).
* **AI Training Impact**: Models trained on only one register often artifact or "crack" when asked to synthesize notes outside that register's tonal contour.
* **Reference Tutorials**:
  * [Introduction to Vocal Registers: Head Voice & Chest Voice (VoxGuru)](http://www.youtube.com/watch?v=9XNZECkuN2U)
  * [Chest Voice, Mix Voice, and Head Voice Explained (Tyler Wysong)](http://www.youtube.com/watch?v=dQ35m6p759Y)

### C. Pitch, Formants, and Vibrato
* **Formants ($F_1, F_2, F_3$)**: Acoustic resonances determined by vocal tract shape (tongue, lips, larynx). They govern vowel timbre and intelligibility.
* **Vibrato**: Periodic modulation of pitch (usually $4.5\text{–}6.5\text{ Hz}$) accompanied by subtle amplitude modulation.
* **AI Nuance**: AI vocoders must accurately reproduce natural vibrato curves rather than synthetic, mechanical pitch steps.
* **Reference Tutorials**:
  * [How to Sing with Natural Vibrato (AmaZane Channel)](http://www.youtube.com/watch?v=d5uWwYOMr4Q)
  * [How to Sing a Vibrato (VoxGuru)](http://www.youtube.com/watch?v=Cr3GpnrVPbs)
  * [Vibrato Exercise - Improve Vocal Vibrato (Power To Sing)](http://www.youtube.com/watch?v=OLfwxzY-l7o)

### D. Daily Warm-ups & Vocal Flexibility
* Scale runs, staccato drills, and glissandos keep harmonics crisp and pitch transitions agile.
* **Reference Tutorial**:
  * [Daily Singing Warmup for Beginners (VoxGuru)](http://www.youtube.com/watch?v=b66-sa8kvE4)

---

## 2. Audio Dataset Curation for AI Singing Synthesis

An AI singing model is only as good as the raw acoustic data used during training.

### Audio Quality Requirements
1. **Sample Rate**: $44.1\text{ kHz}$ or $48\text{ kHz}$, 24-bit or 32-bit float WAV format.
2. **Signal-to-Noise Ratio (SNR)**: Minimal room reverberation, zero background noise, and no instrument bleed.
3. **Dry Vocals**: Never include reverb, chorus, compression, or auto-tune in primary training sets unless explicitly modeling post-processed vocal chains.
4. **Segment Length**:
   * For Retrieval-based Voice Conversion (RVC): Clean slices between $3\text{ to }10\text{ seconds}$ containing single breaths or melodic phrases.
   * For Score-to-Singing / DiffSinger: Full phoneme-aligned audio accompanied by music score annotations (MIDI/MusicXML/DS files).

---

## 3. AI Training Workflows & Video Guides

### A. Dataset Preparation
Isolating clean, high-fidelity stems is critical for training singing models without artifacts.
* **Guide**: [How to Make the PERFECT Dataset for AI Voice Training (Jarods Journey)](http://www.youtube.com/watch?v=9lsSSPnF67Q)

### B. Voice Model Architecture & Conversion (RVC / Applio)
RVC models require proper pitch extraction (Crepe, RMVPE) to follow vocal dynamics and vibrato accurately.
* **Guides**:
  * [How to Train an RVC AI Voice Model in Applio (AiThatSpeaks)](http://www.youtube.com/watch?v=aK74dT5VCHs)
  * [Complete RVC v2 AI Voice Model Training (How to in 1 minute)](http://www.youtube.com/watch?v=xACQMNA-iB4)

### C. Deep Dive into Singing Voice Synthesis (SVS)
Understanding phoneme duration modeling, $F_0$ pitch tracking, and diffusion-based acoustic modeling.
* **Lecture**: [Singing Voice Synthesis: Data Curation, Modeling, and Evaluation (Jiatong Shi)](http://www.youtube.com/watch?v=AiFTBrkfO18)

---

## 4. Curated Summary Checklist

| Category | Key Technique | AI Impact | Resource Link |
| :--- | :--- | :--- | :--- |
| **Vocal Mechanics** | Throat relaxation & breathing | Reduces vocal strain, stabilizes pitch envelope | [Watch](http://www.youtube.com/watch?v=j8GELlbYlBk) |
| **Registers** | Chest vs. Head vs. Mixed Voice | Expands dynamic range across octaves | [Watch](http://www.youtube.com/watch?v=dQ35m6p759Y) |
| **Pitch & Style** | Natural Vibrato modulation | Prevents flat, robotic sustained notes | [Watch](http://www.youtube.com/watch?v=d5uWwYOMr4Q) |
| **Dataset Prep** | Vocal isolation & slice curation | Minimizes noise bleed and Phase artifacts | [Watch](http://www.youtube.com/watch?v=9lsSSPnF67Q) |
| **Model Training** | Pitch tracking & embedding extraction | Accurately maps melodic pitch and timbre | [Watch](http://www.youtube.com/watch?v=aK74dT5VCHs) |
| **SVS Theory** | Acoustic modeling & phoneme alignment | Full score-to-singing generation | [Watch](http://www.youtube.com/watch?v=AiFTBrkfO18) |