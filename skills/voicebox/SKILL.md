---
name: voicebox
description: Realistic human voice cloning, expressive speech synthesis, voice design, and agent voice I/O using your local hrlpavan/voicebox studio (forked from jamiepine/voicebox). Supports Qwen3-TTS, Chatterbox Turbo, Kokoro, LuxTTS, TADA, and OmniVoice on Apple Silicon MLX/Metal.
command: /voicebox
category: vocal-clone-singers
---

# Voicebox (`/voicebox`)

Local-first AI voice studio for realistic human speech, zero-shot voice cloning, expressive delivery, and GarageBand/agent voice integration.

- **GitHub Fork:** `https://github.com/hrlpavan/voicebox` (upstream: `jamiepine/voicebox`)
- **Local Repository:** `/Users/pavankumars/.gemini/antigravity/scratch/voicebox`
- **Local Server & MCP:** `http://127.0.0.1:17493` (API docs at `/docs`, Streamable HTTP MCP at `/mcp`)

## Engines for Realistic Human Voice
| Engine | Best For |
| --- | --- |
| **Qwen3-TTS** (0.6B / 1.7B) | High-realism multilingual voice cloning + delivery instructions (`"speak slowly"`, `"whisper"`) |
| **Qwen VoiceDesign** | Creating a new human voice from a plain-text description (no reference audio needed) |
| **Qwen CustomVoice** | 9 curated preset voices with natural-language delivery control |
| **Chatterbox Turbo** | Fast English speech with paralinguistic tags: `[laugh]`, `[chuckle]`, `[gasp]`, `[sigh]`, `[whispering]`, `[dramatic]`, `[happy]`, `[sarcastic]` |
| **Chatterbox Multilingual** | 23 languages including Hindi, Japanese, Arabic, Spanish, French |
| **LuxTTS** | Lightweight 48 kHz English output |
| **HumeAI TADA** (1B / 3B) | Long-form coherent speech-language alignment (700s+) |
| **Kokoro** | 54 curated preset voices, fast 82M CPU inference |
| **OmniVoice** | Opt-in 23-language zero-shot cloning & attribute-based voice design (CC-BY-NC weights) |

## Setup & Local Server (Apple Silicon MLX / Metal)
```bash
cd /Users/pavankumars/.gemini/antigravity/scratch/voicebox
just setup-python   # Creates backend/venv (Python 3.12) with MLX/Metal deps
```
Or start the backend server directly on port `17493` (or open `Voicebox.app` if installed):
```bash
cd /Users/pavankumars/.gemini/antigravity/scratch/voicebox/backend
./venv/bin/python main.py
```

## REST & OpenAI-Compatible Endpoints (`127.0.0.1:17493`)
```bash
# List cloned voice profiles
curl http://127.0.0.1:17493/profiles

# Generate speech from a cloned profile
curl -X POST http://127.0.0.1:17493/generate \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello world", "profile_id": "<id>", "language": "en"}'

# OpenAI-compatible TTS endpoint (outputs audio file)
curl -X POST http://127.0.0.1:17493/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"model": "tts-1", "voice": "<profile_name>", "input": "Hello world"}' \
  --output assets/voicebox_output.wav

# Speak directly via system output + floating pill
curl -X POST http://127.0.0.1:17493/speak \
  -H "Content-Type: application/json" \
  -H "X-Voicebox-Client-Id: antigravity" \
  -d '{"text": "Ready for the next take.", "profile": "<profile_name>"}'
```

## GarageBand / Audio Stem Export
Convert any Voicebox output to GarageBand's native Linear PCM `24-bit / 44.1 kHz` format:
```bash
ffmpeg -y -i assets/voicebox_output.wav -ar 44100 -c:a pcm_s24le assets/voicebox_stem_24bit.wav
```

## MCP Integration
Voicebox exposes `voicebox_speak`, `voicebox_transcribe`, `voicebox_list_captures`, and `voicebox_list_profiles` at `http://127.0.0.1:17493/mcp`.
