# Inside the Backend of Apple GarageBand: File Formats, Data Structures, and Core Languages

This document provides a low-level overview of how Apple GarageBand handles files, stores project state, and communicates with system audio hardware on macOS.

---

## 1. Executive Summary: The 4 Core Languages

Files such as `.wav`, `.band`, or `.mid` are **data containers and protocols**, not executable scripts. The software layers that write, parse, and process these files rely on **4 foundational programming languages**:

1. **C**
   * **Role:** Low-level memory buffers, byte-level I/O for uncompressed audio, and real-time event routing.
   * **Core Frameworks:** macOS `CoreAudio`, `AudioToolbox`, `CoreMIDI`.
2. **C++**
   * **Role:** High-performance Digital Signal Processing (DSP), software synthesis, audio filters, and mixing engines.
   * **Standard Frameworks:** Apple DSP libraries, JUCE framework (for Audio Unit plugins).
3. **Objective-C**
   * **Role:** The historical backbone of the Cocoa application layer, project package serialization (`NSKeyedArchiver`), and legacy audio object graphs.
4. **Swift**
   * **Role:** Modern state management, user interface logic, async operations, and contemporary Apple file system interactions.

*(Note: **XML** is used extensively for metadata and property lists, but functions as a markup/serialization standard rather than a programming language).*

---

## 2. Project Architecture: The `.band` Bundle

A `.band` file is not a single flat file. On macOS, it is a **Package Directory** (an App bundle folder structure presented as a file in Finder).

### Inspecting the Package
You can inspect any `.band` file by right-clicking it in Finder and selecting **"Show Package Contents"**:

```text
MySong.band/
├── ProjectData            # Serialized binary state of the session
├── Output/                # Cached project bounces and preview audio
├── Media/                 # Audio recordings (.aif, .caf, or .wav recorded into the project)
│   ├── Audio Track 1#01.aif
│   └── ...
└── Alternatives/          # Track versions and project snapshots
    └── 000/
        ├── DisplayState.plist
        └── ProjectData
```

### Internal Data Representation
* **Property Lists (`.plist`):** Written in **XML** or Apple's compiled **Binary Plist** format. These contain human-readable/machine-parseable keys for tempo, time signature, track layout, color coding, and volume faders.
* **Serialized Objects (`ProjectData`):** Binary object graphs encoded via **Objective-C / Swift** Foundation classes (such as `NSKeyedArchiver`). This stores track automations, MIDI regions, and plugin parameter assignments.

---

## 3. Audio & Media Formats Backend

### A. Raw Audio Containers (`.wav`, `.aif`, `.caf`)
* **Underlying Architecture:** Chunk-based binary layouts.
  * `.wav` uses **RIFF** (Resource Interchange File Format).
  * `.aif` uses **IFF** (Interchange File Format).
  * `.caf` (Core Audio Format) is Apple's 64-bit chunk-based container, designed in **C** to eliminate the 4 GB file size limit inherent to 32-bit WAV files.
* **Storage Structure:**
  * **Header Chunk:** Defines sample rate (e.g., $44100\text{ Hz}$ or $48000\text{ Hz}$), bit depth ($16$-bit or $24$-bit), and channel count (mono/stereo).
  * **Data Chunk:** Sequential Pulse Code Modulation (PCM) binary samples representing analog waveforms converted to discrete digital values.

### B. Compressed Audio (`.mp3`, `.m4a` / AAC)
* Handled by system-level encoders written in **C** and optimized with assembly routines for hardware acceleration (Apple Silicon NEON engines).
* Stores psychoacoustically compressed frequency data using Discrete Cosine Transforms (MDCT).

### C. Musical Data (`.mid` / `.midi`)
* Standard MIDI Files do not store actual audio waveforms. They store sequential **hexadecimal event bytes** timed by ticks:
  * Status Byte: `0x90` (Note On, Channel 1)
  * Pitch Byte: `0x3C` (Middle C / C4)
  * Velocity Byte: `0x7F` (Maximum Velocity: 127)
* Handled on macOS through the **Core MIDI** API (written in **C**).

---

## 4. Plugin Architecture: Audio Units (`.component`)

GarageBand does not host `.vst` or `.vst3` formats directly. It exclusively hosts macOS **Audio Units (AU)**.

* **File Type:** `.component`
* **Format:** Mach-O shared dynamic library (bundle containing compiled executable code and resource assets).
* **Language:** Written almost universally in **C++** (frequently utilizing C++ frameworks like JUCE) or **Objective-C++**.
* **Execution:** AU plugins run in real time inside the audio thread. Because the audio thread requires strict, deterministic timing without garbage collection or memory allocation pauses, low-level **C and C++** are mandatory.

---

## 5. Comprehensive Summary Table

| Category | File Extension | Internal Architecture | Core Engine Language |
| :--- | :--- | :--- | :--- |
| **Project Bundle** | `.band` | Directory package containing Plists & binary state | **Objective-C / Swift** |
| **Project Config** | `.plist` | XML / Binary Property List | **XML** (parsed via Obj-C/Swift) |
| **Uncompressed Audio** | `.wav`, `.aif`, `.caf` | Chunk-based binary PCM stream | **C / C++** (`CoreAudio`) |
| **Compressed Audio** | `.mp3`, `.m4a` | Lossy compressed psychoacoustic bitstream | **C / C++** (`AudioToolbox`) |
| **Event Data** | `.mid`, `.midi` | Sequential Hexadecimal Delta-Time byte protocol | **C** (`CoreMIDI`) |
| **Virtual Plugins** | `.component` | Mach-O compiled dynamic library | **C++ / Objective-C** |