import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import glob, subprocess, mido, torch
import fairseq.data.dictionary
from mido import Message, MetaMessage, MidiFile, MidiTrack
from rvc_python.infer import RVCInference

torch.serialization.add_safe_globals([fairseq.data.dictionary.Dictionary])

BASE = os.path.expanduser("~/.gemini/antigravity/scratch/antigravity-skills")
ASSETS = os.path.join(BASE, "assets")
os.makedirs(ASSETS, exist_ok=True)
GUIDE_WAV = os.path.join(ASSETS, "guide_response.wav")
CLONED_WAV = os.path.join(ASSETS, "jennie_response_vocal.wav")
MIDI_FILE = os.path.join(ASSETS, "response_track.mid")

# 1. Synthesize Guide Audio via macOS TTS
aiff_tmp = os.path.join(ASSETS, "tmp.aiff")
lyrics = (
    "Said your AI could not copy, had to run it through the core. "
    "Zero millisecond snap, now it is knocking at your door. "
    "Special edition, yeah, but look who cracked the code. "
    "Trained the model on your aura, watch the frequency explode."
)
subprocess.run(["say", "-v", "Samantha", "-r", "145", lyrics, "-o", aiff_tmp], check=True)
subprocess.run(["ffmpeg", "-y", "-i", aiff_tmp, "-ar", "44100", "-ac", "1", GUIDE_WAV], check=True)
if os.path.exists(aiff_tmp):
    os.remove(aiff_tmp)

# 2. Local RVC v2 Vocal Conversion (MPS/Metal acceleration)
device = "mps" if torch.backends.mps.is_available() else "cpu"
model_dir = os.path.join(BASE, "vocal-clone-singers/female/skills/singer-jennie/models")
pth = glob.glob(os.path.join(model_dir, "**/*.pth"), recursive=True)[0]
idx = glob.glob(os.path.join(model_dir, "**/*.index"), recursive=True)
rvc = RVCInference(device=device)
rvc.load_model(pth, version="v2", index_path=idx[0] if idx else "")
rvc.set_params(
    f0up_key=0,
    f0method="rmvpe",
    index_rate=0.88,
    protect=0.33,
    resample_sr=44100,
)
rvc.infer_file(input_path=GUIDE_WAV, output_path=CLONED_WAV)

# 3. Multi-Track MIDI (F#m - D - A - E at 125 BPM)
mid = MidiFile(type=1, ticks_per_beat=480)
meta, pluck, bass, drums = MidiTrack(), MidiTrack(), MidiTrack(), MidiTrack()
mid.tracks.extend([meta, pluck, bass, drums])
meta.append(MetaMessage("set_tempo", tempo=mido.bpm2tempo(125), time=0))
pluck.append(MetaMessage("track_name", name="Synth_Pluck", time=0))
bass.append(MetaMessage("track_name", name="808_Sub_Bass", time=0))
drums.append(MetaMessage("track_name", name="Drums_Electro", time=0))

prog = [([54, 57, 61], 42), ([50, 54, 57], 38), ([45, 49, 52], 45), ([52, 56, 59], 40)]
for _ in range(4):
    for chord, b_note in prog:
        for _ in range(4):
            for n in chord:
                pluck.append(Message("note_on", note=n + 12, velocity=85, time=0))
            for i, n in enumerate(chord):
                pluck.append(Message("note_off", note=n + 12, velocity=0, time=120 if i == 0 else 0))
        bass.append(Message("note_on", note=b_note, velocity=105, time=0))
        bass.append(Message("note_off", note=b_note, velocity=0, time=1920))
        for b in range(4):
            dp = 36 if b in [0, 2] else 38
            drums.append(Message("note_on", note=dp, velocity=100, channel=9, time=0))
            drums.append(Message("note_off", note=dp, velocity=0, channel=9, time=480))
mid.save(MIDI_FILE)

# 4. Launch GarageBand with imported timeline
subprocess.run(
    [
        "osascript",
        "-e",
        f'tell application "Finder" to open file POSIX file "{MIDI_FILE}" using application file "GarageBand.app" of (path to applications folder)',
    ],
    check=True,
)
print("[✓] Pipeline finished. Drag jennie_response_vocal.wav onto audio track.")
