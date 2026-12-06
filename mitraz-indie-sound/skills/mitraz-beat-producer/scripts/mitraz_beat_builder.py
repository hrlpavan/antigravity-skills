#!/usr/bin/env python3
"""
mitraz_beat_builder.py
Generates a MITRAZ-style Indian Indie-Pop / Afro-R&B Type 1 multitrack MIDI
(Nadiyon Sa / Akhiyaan / Gulaab style) ready for Apple GarageBand import.
"""

import argparse
import mido
from mido import Message, MetaMessage, MidiFile, MidiTrack

PPQ = 480


def build_conductor(bpm: int) -> MidiTrack:
    t = MidiTrack()
    t.append(MetaMessage("track_name", name="Conductor / Tempo", time=0))
    t.append(MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm), time=0))
    t.append(MetaMessage("time_signature", numerator=4, denominator=4, clocks_per_click=24, time=0))
    return t


def notes_to_track(name: str, channel: int, events: list[tuple[int, int, int, int]]) -> MidiTrack:
    """events: list of (start_tick, dur_tick, pitch, velocity)."""
    raw = []
    for start, dur, pitch, vel in events:
        raw.append((start, 1, pitch, vel))
        raw.append((start + dur, 0, pitch, 0))
    raw.sort(key=lambda x: (x[0], x[1]))

    t = MidiTrack()
    t.append(MetaMessage("track_name", name=name, time=0))
    last = 0
    for tick, is_on, pitch, vel in raw:
        delta = max(0, tick - last)
        last = tick
        if is_on:
            t.append(Message("note_on", note=pitch, velocity=vel, time=delta, channel=channel))
        else:
            t.append(Message("note_off", note=pitch, velocity=0, time=delta, channel=channel))
    return t


def generate_mitraz_midi(output_path: str = "mitraz_style_beat.mid", bpm: int = 96, root_offset: int = 0):
    mid = MidiFile(type=1, ticks_per_beat=PPQ)
    mid.tracks.append(build_conductor(bpm))

    bar = PPQ * 4
    beat = PPQ
    sixteenth = PPQ // 4

    # Lush 4-bar minor 9th / maj7 progression (default D minor: Dm9 -> Bbmaj7 -> Gm9 -> Asus4/A7)
    prog = [
        [50, 53, 57, 60, 64],  # Dm9
        [46, 53, 57, 62, 65],  # Bbmaj7
        [43, 50, 53, 58, 62],  # Gm9
        [45, 52, 57, 61, 64],  # A7
    ]
    prog = [[n + root_offset for n in ch] for ch in prog]
    bass_roots = [38 + root_offset, 34 + root_offset, 31 + root_offset, 33 + root_offset]

    # Arrangement: Intro(8) + V1(12) + Pre(8) + Ch1(12) + Post(4) + V2(8) + Ch2(12) + Outro(8) = 72 bars (~3:00 @ 96bpm)
    total_bars = 72
    rhodes_ev, brass_ev, pluck_ev, bass_ev, drum_ev = [], [], [], [], []

    # Synth-brass counter-melody (8-bar phrase)
    brass_phrase = [
        (0, beat * 2, 74, 88), (beat * 2, beat, 72, 82), (beat * 3, beat, 69, 80),
        (bar, beat * 3, 70, 86), (bar + beat * 3, beat, 69, 78),
        (bar * 2, beat * 2, 67, 84), (bar * 2 + beat * 2, beat * 2, 69, 82),
        (bar * 3, beat * 3, 64, 80), (bar * 3 + beat * 3, beat, 65, 76),
    ]

    for b in range(total_bars):
        t0 = b * bar
        ch = prog[b % 4]
        root = bass_roots[b % 4]

        # Section flags
        is_intro = b < 8
        is_v1 = 8 <= b < 20
        is_pre = 20 <= b < 28
        is_ch1 = 28 <= b < 40
        is_post = 40 <= b < 44
        is_v2 = 44 <= b < 52
        is_ch2 = 52 <= b < 64
        is_outro = b >= 64

        # 1. Warm Rhodes / Pad chords (all sections, softer in verses)
        vel_ch = 66 if (is_v1 or is_v2) else 78
        for idx, note in enumerate(ch):
            rhodes_ev.append((t0 + idx * 18, bar - 60, note, vel_ch))

        # 2. Signature Synth-Brass Hook (Intro, Choruses, Post, Outro)
        if (is_intro or is_ch1 or is_post or is_ch2 or is_outro) and (b % 4 == 0):
            for off, dur, pitch, vel in brass_phrase:
                if t0 + off < total_bars * bar:
                    brass_ev.append((t0 + off, dur, pitch + root_offset, vel))

        # 3. Organic Guitar / Bell Pluck (Verses + Pre + Choruses)
        if not is_intro and not is_outro:
            arp_idx = [0, 2, 4, 2, 1, 3, 4, 2]
            for s in range(8):
                n = ch[arp_idx[s] % len(ch)] + 12
                pluck_ev.append((t0 + s * (beat // 2), beat // 2 - 20, n, 62))

        # 4. Deep Sub-Bass (everywhere except first 4 bars of Intro & last 4 of Outro)
        if 4 <= b < total_bars - 4:
            if is_v1 or is_v2:
                bass_ev.append((t0, bar - 40, root, 84))
            else:
                # Afro-R&B syncopated sub
                bass_ev.append((t0, beat * 2 - 30, root, 96))
                bass_ev.append((t0 + beat * 2 + beat // 2, beat + beat // 2 - 30, root, 90))
                if b % 4 == 3:
                    bass_ev.append((t0 + beat * 3 + beat // 2, beat // 2 - 20, root + 7, 82))

        # 5. Afro-R&B Percussion & Groove (GM Drum Map on Ch 9: Kick=36, Rim=37, Shaker=70/42)
        if b >= 4 and b < total_bars - 4:
            # 16th shaker with light swing
            for s in range(16):
                swing = 22 if s % 2 == 1 else 0
                sh_vel = 52 if s % 4 == 0 else (38 if s % 2 == 0 else 28)
                drum_ev.append((t0 + s * sixteenth + swing, sixteenth // 2, 42, sh_vel))

            # Rimshot on 2 & 4 (+ Afro syncopation in chorus)
            drum_ev.append((t0 + beat, sixteenth * 2, 37, 82))
            drum_ev.append((t0 + beat * 3, sixteenth * 2, 37, 84))
            if is_ch1 or is_ch2 or is_pre:
                drum_ev.append((t0 + beat * 2 + beat // 2, sixteenth * 2, 37, 68))

            # Pillowy Kick (full Afro bounce in Choruses & Post, minimal in Verse 2)
            if is_ch1 or is_ch2 or is_post:
                drum_ev.append((t0, beat // 2, 36, 98))
                drum_ev.append((t0 + beat + beat // 2, beat // 2, 36, 86))
                drum_ev.append((t0 + beat * 2 + beat // 2, beat // 2, 36, 92))
            elif is_v2:
                drum_ev.append((t0, beat // 2, 36, 82))

    mid.tracks.append(notes_to_track("Warm Rhodes Chords", 0, rhodes_ev))
    mid.tracks.append(notes_to_track("Synth Brass Hook", 1, brass_ev))
    mid.tracks.append(notes_to_track("Organic Guitar Pluck", 2, pluck_ev))
    mid.tracks.append(notes_to_track("Deep Sub Bass", 3, bass_ev))
    mid.tracks.append(notes_to_track("Afro-RnB Drums & Shaker", 9, drum_ev))

    mid.save(output_path)
    print(f"[+] MITRAZ-style Type 1 MIDI saved: {output_path} ({bpm} BPM, {total_bars} bars)")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", default="mitraz_style_beat.mid")
    p.add_argument("--bpm", type=int, default=96)
    p.add_argument("--transpose", type=int, default=0, help="Semitone shift from D minor")
    args = p.parse_args()
    generate_mitraz_midi(args.out, args.bpm, args.transpose)
