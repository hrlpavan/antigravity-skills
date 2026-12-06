#!/usr/bin/env python3
"""
marshmello_beat_builder.py
Generates a Marshmello-style (Alone / Happier) 142 BPM half-time Future Bass
Type 1 multitrack MIDI ready for Apple GarageBand import.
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


def events_to_track(name: str, channel: int, notes: list[tuple[int, int, int, int]], ccs: list[tuple[int, int, int]] | None = None) -> MidiTrack:
    raw = []
    for start, dur, pitch, vel in notes:
        raw.append((start, 1, pitch, vel))
        raw.append((start + dur, 0, pitch, 0))
    if ccs:
        for tick, cc_num, val in ccs:
            raw.append((tick, 2, cc_num, val))
    raw.sort(key=lambda x: (x[0], x[1]))

    t = MidiTrack()
    t.append(MetaMessage("track_name", name=name, time=0))
    last = 0
    for tick, kind, a, b in raw:
        delta = max(0, tick - last)
        last = tick
        if kind == 1:
            t.append(Message("note_on", note=a, velocity=b, time=delta, channel=channel))
        elif kind == 0:
            t.append(Message("note_off", note=a, velocity=0, time=delta, channel=channel))
        else:
            t.append(Message("control_change", control=a, value=b, time=delta, channel=channel))
    return t


def generate_marshmello_midi(output_path: str = "marshmello_future_bass.mid", bpm: int = 142, root_offset: int = 0):
    mid = MidiFile(type=1, ticks_per_beat=PPQ)
    mid.tracks.append(build_conductor(bpm))

    bar = PPQ * 4
    beat = PPQ
    eighth = PPQ // 2
    sixteenth = PPQ // 4

    # Bright D Major / B Minor Marshmello progression: Gmaj7 -> A -> Bm7 -> F#m
    prog = [
        [55, 59, 62, 66],  # Gmaj7
        [57, 61, 64, 69],  # A
        [59, 62, 66, 69],  # Bm7
        [54, 57, 61, 66],  # F#m
    ]
    prog = [[n + root_offset for n in ch] for ch in prog]
    roots = [43 + root_offset, 45 + root_offset, 47 + root_offset, 42 + root_offset]

    # Arrangement (80 bars @ 142 BPM = ~2:15): Intro(8) + Build(8) + Drop1(16) + Verse(16) + Build(8) + Drop2(16) + Outro(8)
    total_bars = 80
    bell_ev, saw_ev, saw_cc, chop_ev, bass_ev, drum_ev = [], [], [], [], [], []

    # Iconic bright bell arpeggio (1 bar pattern)
    bell_pattern = [0, 2, 3, 2, 1, 2, 3, 2]
    # Syncopated pitched vocal chop rhythm (ticks within a 4-bar phrase)
    chop_melody = [
        (0, eighth, 74, 108), (eighth * 2, eighth, 78, 104), (eighth * 3, eighth, 81, 112), (eighth * 5, eighth, 78, 100), (eighth * 6, eighth, 74, 102),
        (bar, eighth, 76, 108), (bar + eighth * 2, eighth, 81, 106), (bar + eighth * 3, eighth, 78, 110), (bar + eighth * 5, eighth, 76, 98),
        (bar * 2, eighth, 74, 110), (bar * 2 + eighth * 2, eighth, 78, 104), (bar * 2 + eighth * 3, eighth, 81, 112), (bar * 2 + eighth * 5, eighth, 83, 108),
        (bar * 3, eighth, 81, 106), (bar * 3 + eighth * 2, eighth, 78, 102), (bar * 3 + eighth * 4, beat, 76, 100),
    ]

    for b in range(total_bars):
        t0 = b * bar
        ch = prog[b % 4]
        root = roots[b % 4]

        is_intro = b < 8
        is_build1 = 8 <= b < 16
        is_drop1 = 16 <= b < 32
        is_verse = 32 <= b < 48
        is_build2 = 48 <= b < 56
        is_drop2 = 56 <= b < 72
        is_outro = b >= 72
        is_drop = is_drop1 or is_drop2
        is_build = is_build1 or is_build2

        # 1. Bright Bell / Toy-Piano Pluck (Intro, Verse, Drop2, Outro)
        if is_intro or is_verse or is_drop2 or is_outro:
            for s in range(8):
                n = ch[bell_pattern[s] % len(ch)] + 12
                bell_ev.append((t0 + s * eighth, eighth - 20, n, 86 if is_drop2 else 74))

        # 2. Supersaw Future Bass Chords + CC11 Sidechain Wobble (Drops & Builds)
        if is_drop or is_build:
            for n in ch:
                saw_ev.append((t0, bar - 30, n, 96 if is_drop else 72))
            if is_drop:
                # 1/8th future-bass wobble + beat-1/3 kick-snare duck
                for e in range(8):
                    saw_cc.append((t0 + e * eighth, 11, 52 if e % 2 == 0 else 124))

        # 3. Pitched Vocal Chop Lead (Drops)
        if is_drop and (b % 4 == 0):
            for off, dur, pitch, vel in chop_melody:
                chop_ev.append((t0 + off, dur - 15, pitch + root_offset, vel))

        # 4. 808 Sub Bass
        if is_drop:
            bass_ev.append((t0, beat * 2 - 20, root, 108))
            bass_ev.append((t0 + beat * 2 + eighth, beat + eighth - 20, root, 96))
        elif is_verse:
            bass_ev.append((t0, bar - 40, root, 76))

        # 5. Half-Time Trap Drums (Kick=36, Snare=38, ClosedHat=42)
        if is_drop:
            # Kick on 1 & syncopated & of 2
            drum_ev.append((t0, eighth, 36, 114))
            drum_ev.append((t0 + beat + eighth, eighth, 36, 102))
            # Half-time snappy snare on beat 3
            drum_ev.append((t0 + beat * 2, eighth, 38, 118))
            # Trap hi-hat groove with 16th/32nd rolls on beat 4
            for e in range(8):
                if e < 6:
                    drum_ev.append((t0 + e * eighth, sixteenth, 42, 80))
                else:
                    for r in range(4):
                        drum_ev.append((t0 + e * eighth + r * (sixteenth // 2), sixteenth // 2 - 5, 42, 65 + r * 10))
        elif is_build:
            # Accelerating snare build (quarter -> 8th -> 16th in last 2 bars)
            step = sixteenth if (b % 8 >= 6) else (eighth if b % 8 >= 4 else beat)
            for pos in range(0, bar, step):
                vel = min(120, 60 + int(60 * ((b % 8) / 8.0)))
                drum_ev.append((t0 + pos, step // 2, 38, vel))

    mid.tracks.append(events_to_track("Bright Bell Pluck", 0, bell_ev))
    mid.tracks.append(events_to_track("Supersaw Future Chords", 1, saw_ev, saw_cc))
    mid.tracks.append(events_to_track("Pitched Vocal Chop Lead", 2, chop_ev))
    mid.tracks.append(events_to_track("808 Sub Bass", 3, bass_ev))
    mid.tracks.append(events_to_track("Half-Time Trap Drums", 9, drum_ev))

    mid.save(output_path)
    print(f"[+] Marshmello-style Type 1 MIDI saved: {output_path} ({bpm} BPM, {total_bars} bars)")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", default="marshmello_future_bass.mid")
    p.add_argument("--bpm", type=int, default=142)
    p.add_argument("--transpose", type=int, default=0, help="Semitone shift from D Major / B Minor")
    args = p.parse_args()
    generate_marshmello_midi(args.out, args.bpm, args.transpose)
