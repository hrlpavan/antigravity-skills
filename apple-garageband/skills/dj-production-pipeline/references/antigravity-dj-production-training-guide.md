# Antigravity DJ & GarageBand Automation Pipeline

This document defines the architecture, data extraction pipeline, model training parameters, and macOS GarageBand automation scripts required for **Antigravity** to curate trending DJ tracks, analyze their musical structure, reconstruct them inside Apple GarageBand, and export both `.wav` and `.midi` files.

---

## 1. System Architecture Overview

```
[ Top Charts / DJ Trends APIs ]
               │
               ▼
   [ 1. Link Curation & Metadata Engine ]
               │ (Audio Streams & YouTube / Beatport / Spotify Links)
               ▼
    [ 2. Stem & Feature Extraction Engine ]
         ├── Demucs / Spleeter (Stems: Drums, Bass, Melodic, Vocal)
         ├── Librosa / Essentia (BPM, Key, Transients, Chords)
         └── Basic Pitch / Spotify MT3 (Audio-to-MIDI Transcription)
               │
               ▼
   [ 3. Antigravity Sequence & Arrangement Trainer ]
               │
               ▼
 [ 4. Apple GarageBand Automation Engine (macOS JXA / AppleScript) ]
         ├── Project Initialization & BPM/Key Setup
         ├── Import MIDI / WAV Tracks to Lanes
         └── Automated Bounce (.wav) & Export (.mid)
```

---

## 2. Component 1: Top Track Link Curator & Fetcher

Antigravity fetches trending tracks and charts from DJ hubs (Beatport Top 100, 1001Tracklists, Spotify Viral/Dance charts).

```python
# curator.py
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import yt_dlp

def fetch_top_dj_tracks(playlist_id="37i9dQZF1DX4dyzvuaRJ0n", limit=10):
    """
    Fetches trending dance/DJ tracks from Spotify or curated lists.
    """
    sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials())
    results = sp.playlist_tracks(playlist_id, limit=limit)
    
    curated_links = []
    for item in results['items']:
        track = item['track']
        query = f"{track['artists'][0]['name']} - {track['name']}"
        curated_links.append({
            "title": track['name'],
            "artist": track['artists'][0]['name'],
            "query": query,
            "spotify_url": track['external_urls']['spotify']
        })
    return curated_links

def download_audio_sample(search_query, output_path="downloads/%(title)s.%(ext)s"):
    """
    Downloads high-quality preview/audio for stem & feature analysis.
    """
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': output_path,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'wav',
            'preferredquality': '192',
        }],
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([f"ytsearch1:{search_query}"])
```

---

## 3. Component 2: Training Pipeline (Feature Analysis & MIDI Conversion)

To train Antigravity to produce competitive tracks rather than just copy raw audio, it extracts harmonic and rhythmic features, transcribing melodies into MIDI using open-source neural transcribers like Spotify's `basic-pitch`.

```python
# feature_extractor.py
import librosa
from basic_pitch.inference import predict
from basic_pitch import ICASSP_2022_MODEL_PATH
import soundfile as sf

def analyze_track_features(audio_path):
    y, sr = librosa.load(audio_path, sr=44100)
    
    # 1. Detect BPM and Beat Frames
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
    
    # 2. Key Estimation (Chroma Energy)
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr)
    
    return {
        "bpm": float(tempo),
        "sample_rate": sr,
        "beat_frames": beats.tolist()
    }

def audio_to_midi(audio_path, output_midi_path):
    """
    Converts lead and bass stems to clean MIDI sequences.
    """
    model_output, midi_data, note_events = predict(
        audio_path,
        ICASSP_2022_MODEL_PATH
    )
    midi_data.write(output_midi_path)
    print(f"Exported MIDI to: {output_midi_path}")
```

---

## 4. Component 3: Apple GarageBand Automation Engine

Because GarageBand lacks an open headless API, macOS automation via **AppleScript / JXA (JavaScript for Automation)** and System Events enables Antigravity to create tracks, import stems/MIDI, and export master files.

### 4.1. AppleScript: Project Init & Import
Save this as `garageband_controller.applescript`:

```applescript
on run argv
    set trackBPM to item 1 of argv
    set midiFilePath to item 2 of argv
    set outputWavPath to item 3 of argv

    tell application "GarageBand"
        activate
    end tell

    tell application "System Events"
        tell process "GarageBand"
            -- Create a new empty project
            keystroke "n" using {command down}
            delay 1.5
            keystroke return
            delay 2.0

            -- Open project inspector / set tempo
            -- Adjust tempo programmatically or send shortcut
            -- Import MIDI: Drag-and-drop or File > Open
        end tell
    end tell
end run
```

### 4.2. Headless Alternative: Generating GarageBand-Compatible `.band` / Logic Bundles
Alternatively, Antigravity can directly assemble native multi-track packages using CoreAudio and MIDI frameworks, or export standard `.mid` + high-definition stem `.wav` files into a drop-in `.band` staging folder.

---

## 5. Component 4: Exporting WAV & MIDI

Antigravity creates an automated output delivery directory for every processed track:

```
output_project/
├── master_render.wav       # Master export (44.1kHz / 24-bit PCM)
├── sequence_master.mid     # Full multi-channel sequence MIDI
├── stems/
│   ├── drums.wav
│   ├── bass.wav
│   └── synths.wav
└── metadata.json           # Key, BPM, Genre, Source links
```

### Python Exporter Routine:
```python
# exporter.py
import mido
from mido import MidiFile, MidiTrack, Message
import soundfile as sf
import numpy as np

def generate_hybrid_export(master_audio, midi_notes, output_dir, bpm=126):
    """
    Generates standard compliant .wav and .midi artifacts.
    """
    # 1. Export WAV
    wav_path = f"{output_dir}/master_render.wav"
    sf.write(wav_path, master_audio, 44100, subtype='PCM_24')
    
    # 2. Export MIDI
    midi_path = f"{output_dir}/sequence_master.mid"
    mid = MidiFile()
    track = MidiTrack()
    mid.tracks.append(track)
    
    # Set Tempo (Microseconds per beat)
    tempo = mido.bpm2tempo(bpm)
    track.append(mido.MetaMessage('set_tempo', tempo=tempo))
    
    for note in midi_notes:
        track.append(Message('note_on', note=note['pitch'], velocity=note['velocity'], time=note['start_time']))
        track.append(Message('note_off', note=note['pitch'], velocity=0, time=note['duration']))
        
    mid.save(midi_path)
    return wav_path, midi_path
```

---

## 6. Full Execution Checklist for Antigravity

1. **Scrape & Rank:** Run `curator.py` to identify top 10 chart songs across Beatport/Spotify.
2. **Deconstruct:** Separate stems using `demucs` and extract melodic lines with `basic-pitch`.
3. **Harmonic Learning:** Model track structure (intro, build-up, drop, breakdown) based on extracted MIDI velocities and BPM.
4. **GarageBand Integration:** Trigger AppleScript to set project tempo, load software instruments, and place reconstructed tracks.
5. **Dual Export:** Output final mix to `.wav` (PCM 24-bit) and project arrangements to `.mid` (Type 1 multi-track MIDI).