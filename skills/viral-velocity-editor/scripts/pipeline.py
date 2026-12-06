#!/usr/bin/env python3
"""
Viral Velocity Editor Pipeline
Turns a raw video clip into a 60fps velocity-ramped MP4 + editable DaVinci Resolve FCP7 XML.
"""
import argparse
import json
import os
import subprocess
import urllib.parse
import xml.etree.ElementTree as ET
from xml.dom import minidom


def run(cmd):
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(cmd)}\n{res.stderr[-1200:]}")
    return res


def probe_duration(path):
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        stdout=subprocess.PIPE, text=True, check=True
    )
    return float(res.stdout.strip())


def ensure_open_sans():
    fonts_dir = os.path.expanduser("~/Library/Fonts")
    os.makedirs(fonts_dir, exist_ok=True)
    ttf = os.path.join(fonts_dir, "OpenSans.ttf")
    if not os.path.exists(ttf):
        url = "https://github.com/google/fonts/raw/main/ofl/opensans/OpenSans%5Bwdth%2Cwght%5D.ttf"
        run(["curl", "-sL", url, "-o", ttf])
    return fonts_dir


def fmt_srt(t):
    h, m, s = int(t // 3600), int((t % 3600) // 60), int(t % 60)
    ms = int(round((t - int(t)) * 1000))
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def fmt_ass(t):
    h, m, s = int(t // 3600), int((t % 3600) // 60), int(t % 60)
    cs = int(round((t - int(t)) * 100))
    return f"{h:d}:{m:02d}:{s:02d}.{cs:02d}"


def generate_captions(words_json, width, height, out_srt, out_ass):
    """Group word timestamps into 1-3 word chunks on Golden Ratio coordinates."""
    with open(words_json) as f:
        words = json.load(f)

    chunks = []
    buf = []
    for w in words:
        buf.append(w)
        if len(buf) >= 3 or w["word"].endswith((",", ".", "!", "?")):
            txt = " ".join(x["word"] for x in buf).strip()
            st = buf[0]["start"]
            en = max(st + 0.35, buf[-1]["end"])
            chunks.append((st, en, txt))
            buf = []
    if buf:
        txt = " ".join(x["word"] for x in buf).strip()
        chunks.append((buf[0]["start"], max(buf[0]["start"] + 0.35, buf[-1]["end"]), txt))

    with open(out_srt, "w") as f:
        for i, (st, en, txt) in enumerate(chunks, start=1):
            f.write(f"{i}\n{fmt_srt(st)} --> {fmt_srt(en)}\n{txt}\n\n")

    gx_left = int(round(width * 0.382))
    gy_low = int(round(height * 0.618))
    ass_header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Editorial,Open Sans,30,&H00FFFFFF,&H00FFFFFF,&H00000000,&H40000000,0,0,0,0,100,100,-1.2,0,1,0,1,6,40,40,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    spec = []
    with open(out_ass, "w") as f:
        f.write(ass_header)
        for idx, (st, en, txt) in enumerate(chunks):
            is_key = len(txt.split()) == 1
            col = "&H00FFFFFF&" if is_key else "&H00BCB8B2&"
            b_tag = "\\b1" if is_key else "\\b0"
            fs = 34 if is_key else 28
            f.write(
                f"Dialogue: 0,{fmt_ass(st)},{fmt_ass(en)},Editorial,,0,0,0,,"
                f"{{\\fnOpen Sans\\fs{fs}{b_tag}\\c{col}\\an6\\pos({gx_left},{gy_low})\\fad(70,45)}}{txt}\n"
            )
            spec.append({"start": st, "end": en, "text": txt, "size": fs, "x": gx_left, "y": gy_low})
    return spec


def build_scale_filter(width, height):
    if width < height:
        # Vertical 9:16 center crop from 16:9 before scaling
        return f"crop=ih*({width}/{height}):ih:(iw-ih*({width}/{height}))/2:0,scale={width}:{height}:flags=lanczos"
    return f"scale={width}:{height}:flags=lanczos"


def main():
    ap = argparse.ArgumentParser(description="Viral Velocity Editor Pipeline")
    ap.add_argument("--raw", required=True, help="Path to raw video file")
    ap.add_argument("--song", required=True, help="Path to music WAV file")
    ap.add_argument("--dlg-start", type=float, required=True, help="Dialogue start in seconds")
    ap.add_argument("--dlg-dur", type=float, required=True, help="Dialogue duration in seconds")
    ap.add_argument("--shots", required=True, help="Comma-separated montage start timestamps (sec)")
    ap.add_argument("--words-json", default=None, help="Optional word-timestamps JSON for captions")
    ap.add_argument("--width", type=int, default=1110)
    ap.add_argument("--height", type=int, default=624)
    ap.add_argument("--fps", type=int, default=60)
    ap.add_argument("--out-dir", default="./output")
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    clips_dir = os.path.join(args.out_dir, "clips")
    os.makedirs(clips_dir, exist_ok=True)
    fonts_dir = ensure_open_sans()
    scale_vf = build_scale_filter(args.width, args.height)

    # 1. Continuous uncut dialogue video + handle-padded WAV (9s pre, 16s post)
    dlg_mp4 = os.path.join(clips_dir, "dlg_continuous.mp4")
    vf_dlg = (
        f"{scale_vf},eq=contrast=1.12:brightness=-0.03:saturation=0.90,"
        f"colorbalance=rs=0.03:gs=0.01:bs=-0.03:rm=0.02:bm=-0.02,fps={args.fps},format=yuv420p"
    )
    af_dlg = "highpass=f=85,acompressor=threshold=-18dB:ratio=3:attack=5:release=50,loudnorm=I=-14:TP=-1.5:LRA=7"
    run([
        "ffmpeg", "-y", "-ss", str(args.dlg_start), "-t", str(args.dlg_dur), "-i", args.raw,
        "-vf", vf_dlg, "-af", af_dlg, "-c:v", "libx264", "-preset", "fast", "-crf", "16",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", dlg_mp4
    ])

    pre_h = min(9.35, args.dlg_start)
    dlg_wav = os.path.join(args.out_dir, "dlg_continuous.wav")
    run([
        "ffmpeg", "-y", "-ss", str(args.dlg_start - pre_h), "-t", str(pre_h + args.dlg_dur + 16.0),
        "-i", args.raw, "-vn", "-af", af_dlg, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", dlg_wav
    ])

    cap_specs = []
    if args.words_json and os.path.exists(args.words_json):
        out_srt = os.path.join(args.out_dir, "dialogue_snap_captions.srt")
        out_ass = os.path.join(args.out_dir, "dialogue_editorial.ass")
        cap_specs = generate_captions(args.words_json, args.width, args.height, out_srt, out_ass)
        dlg_cap_mp4 = os.path.join(clips_dir, "dlg_captioned.mp4")
        run([
            "ffmpeg", "-y", "-i", dlg_mp4,
            "-vf", f"ass='{out_ass}':fontsdir='{fonts_dir}',format=yuv420p",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-c:a", "copy", dlg_cap_mp4
        ])
        dlg_mp4 = dlg_cap_mp4

    # 2. Smooth velocity montage clips
    shot_ts = [float(x.strip()) for x in args.shots.split(",") if x.strip()]
    xfade_d = 0.15
    shot_durs = [1.695] * (len(shot_ts) - 1) + [2.825]
    m_paths = []
    for i, (st, tgt) in enumerate(zip(shot_ts, shot_durs)):
        raw_d = 3.2 if i < len(shot_ts) - 1 else 3.8
        eff_tgt = tgt + (xfade_d if i < len(shot_ts) - 1 else 0.0)
        pts = f"({eff_tgt}*((T/{raw_d})-0.10*sin(2*PI*(T/{raw_d}))))/TB"
        vf = (
            f"{scale_vf},setpts='{pts}',minterpolate=fps={args.fps}:mi_mode=blend,"
            "eq=contrast=1.18:brightness=-0.02:saturation=1.08,"
            "colorbalance=rs=-0.04:gs=0.02:bs=0.06:rh=0.02:bh=0.04,format=yuv420p"
        )
        p = os.path.join(clips_dir, f"m_{i+1:02d}.mp4")
        m_paths.append(p)
        run(["ffmpeg", "-y", "-ss", str(st), "-t", str(raw_d), "-i", args.raw, "-an", "-vf", vf,
             "-c:v", "libx264", "-preset", "fast", "-crf", "16", p])

    m_inputs = []
    for p in m_paths:
        m_inputs.extend(["-i", p])
    f_parts, cur_off, prev = [], 0.0, "[0:v]"
    for i in range(len(m_paths) - 1):
        cur_off += shot_durs[i]
        out_lbl = f"[v{i+1}]" if i < len(m_paths) - 2 else "[montage_v]"
        tr = "fadeblack" if i % 3 == 0 else ("zoomin" if i % 3 == 1 else "fade")
        f_parts.append(f"{prev}[{i+1}:v]xfade=transition={tr}:duration={xfade_d}:offset={cur_off:.3f}{out_lbl}")
        prev = out_lbl

    montage_mp4 = os.path.join(clips_dir, "montage_merged.mp4")
    run([
        "ffmpeg", "-y", *m_inputs, "-filter_complex", ";".join(f_parts), "-map", "[montage_v]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-r", str(args.fps), "-pix_fmt", "yuv420p", montage_mp4
    ])

    # 3. Combine + sidechain ducking
    drop_off = args.dlg_dur - 0.20
    final_dur = args.dlg_dur + sum(shot_durs) - 0.20
    out_mp4 = os.path.join(args.out_dir, "final_velocity_edit.mp4")
    fc = (
        f"[0:v][1:v]xfade=transition=fadeblack:duration=0.20:offset={drop_off:.3f},format=yuv420p[vout];"
        f"[0:a]apad=whole_dur={final_dur:.3f},asplit=2[dlg_mix][dlg_sc];"
        f"[2:a]atrim=0:{final_dur:.3f},asetpts=PTS-STARTPTS,"
        f"volume='if(lt(t,{drop_off:.2f}),0.26,if(lt(t,{drop_off+0.5:.2f}),0.26+(0.74*(t-{drop_off:.2f})/0.5),1.0))':eval=frame,"
        f"afade=t=in:st=0:d=0.6,afade=t=out:st={final_dur-1.2:.3f}:d=1.2[mus_pre];"
        f"[mus_pre][dlg_sc]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=350:makeup=1[mus_ducked];"
        f"[dlg_mix][mus_ducked]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95[aout]"
    )
    run([
        "ffmpeg", "-y", "-i", dlg_mp4, "-i", montage_mp4, "-i", args.song,
        "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17",
        "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", out_mp4
    ])

    # 4. Export editable DaVinci Resolve FCP7 XML (unlocked audio, handle-padded dialogue, REPLACE_ME_Last_Clip)
    raw_dur = probe_duration(args.raw)
    song_dur = probe_duration(args.song)
    dlg_wav_dur = probe_duration(dlg_wav)
    fps = args.fps
    raw_f60 = int(round(raw_dur * fps))
    song_f60 = int(round(song_dur * fps))
    dlg_wav_f60 = int(round(dlg_wav_dur * fps))

    all_v1 = [("Dialogue_Continuous", args.dlg_start, args.dlg_dur)]
    for i, (st, d) in enumerate(zip(shot_ts, shot_durs), start=1):
        name = "REPLACE_ME_Last_Clip" if i == len(shot_ts) else f"Shot_{i:02d}"
        all_v1.append((name, st, d))

    total_f = sum(int(round(x[2] * fps)) for x in all_v1)
    xmeml = ET.Element("xmeml", version="4")
    seq = ET.SubElement(xmeml, "sequence")
    ET.SubElement(seq, "name").text = "Velocity_Edit_Editable"
    ET.SubElement(seq, "duration").text = str(total_f)
    r = ET.SubElement(seq, "rate")
    ET.SubElement(r, "timebase").text = str(fps)
    ET.SubElement(r, "ntsc").text = "FALSE"
    media = ET.SubElement(seq, "media")
    video = ET.SubElement(media, "video")
    sc = ET.SubElement(ET.SubElement(video, "format"), "samplecharacteristics")
    ET.SubElement(sc, "width").text = str(args.width)
    ET.SubElement(sc, "height").text = str(args.height)
    v_track = ET.SubElement(video, "track")
    v_caps = ET.SubElement(video, "track")
    audio = ET.SubElement(media, "audio")
    a1 = ET.SubElement(audio, "track")
    a2 = ET.SubElement(audio, "track")

    cur = 0
    f_def = False
    for idx, (name, st, dur) in enumerate(all_v1, start=1):
        tl_f = int(round(dur * fps))
        in_f, out_f = int(round(st * fps)), int(round((st + dur) * fps))
        ci = ET.SubElement(v_track, "clipitem", id=f"clip-{idx}")
        ET.SubElement(ci, "name").text = name
        ET.SubElement(ci, "duration").text = str(raw_f60)
        cr = ET.SubElement(ci, "rate")
        ET.SubElement(cr, "timebase").text = str(fps)
        ET.SubElement(cr, "ntsc").text = "FALSE"
        ET.SubElement(ci, "start").text = str(cur)
        ET.SubElement(ci, "end").text = str(cur + tl_f)
        ET.SubElement(ci, "in").text = str(in_f)
        ET.SubElement(ci, "out").text = str(out_f)
        if not f_def:
            fe = ET.SubElement(ci, "file", id="file-raw")
            ET.SubElement(fe, "name").text = os.path.basename(args.raw)
            ET.SubElement(fe, "pathurl").text = "file://" + urllib.parse.quote(os.path.abspath(args.raw))
            ET.SubElement(fe, "duration").text = str(raw_f60)
            f_def = True
        else:
            ET.SubElement(ci, "file", id="file-raw")
        cur += tl_f

    for idx, c in enumerate(cap_specs, start=1):
        sf, ef = int(round(c["start"] * fps)), int(round(c["end"] * fps))
        gi = ET.SubElement(v_caps, "generatoritem", id=f"cap-{idx}")
        ET.SubElement(gi, "name").text = c["text"]
        ET.SubElement(gi, "start").text = str(sf)
        ET.SubElement(gi, "end").text = str(ef)
        ge = ET.SubElement(gi, "effect")
        ET.SubElement(ge, "name").text = "Text"
        ET.SubElement(ge, "effectid").text = "Text"
        for pid, pname, val in [("str", "Text", c["text"]), ("fontname", "Font", "Open Sans"), ("fontsize", "Size", c["size"])]:
            p = ET.SubElement(ge, "parameter")
            ET.SubElement(p, "parameterid").text = pid
            ET.SubElement(p, "name").text = pname
            ET.SubElement(p, "value").text = str(val)

    # A1 handle-padded dialogue
    aci = ET.SubElement(a1, "clipitem", id="aclip-1")
    ET.SubElement(aci, "name").text = "dlg_continuous.wav"
    ET.SubElement(aci, "duration").text = str(dlg_wav_f60)
    ET.SubElement(aci, "start").text = "0"
    ET.SubElement(aci, "end").text = str(int(round(args.dlg_dur * fps)))
    ET.SubElement(aci, "in").text = str(int(round(pre_h * fps)))
    ET.SubElement(aci, "out").text = str(int(round((pre_h + args.dlg_dur) * fps)))
    af = ET.SubElement(aci, "file", id="file-dlg")
    ET.SubElement(af, "name").text = "dlg_continuous.wav"
    ET.SubElement(af, "pathurl").text = "file://" + urllib.parse.quote(os.path.abspath(dlg_wav))
    ET.SubElement(af, "duration").text = str(dlg_wav_f60)

    # A2 unlocked music
    mci = ET.SubElement(a2, "clipitem", id="music-1")
    ET.SubElement(mci, "name").text = os.path.basename(args.song)
    ET.SubElement(mci, "duration").text = str(song_f60)
    ET.SubElement(mci, "start").text = "0"
    ET.SubElement(mci, "end").text = str(total_f)
    ET.SubElement(mci, "in").text = "0"
    ET.SubElement(mci, "out").text = str(total_f)
    mf = ET.SubElement(mci, "file", id="file-song")
    ET.SubElement(mf, "name").text = os.path.basename(args.song)
    ET.SubElement(mf, "pathurl").text = "file://" + urllib.parse.quote(os.path.abspath(args.song))
    ET.SubElement(mf, "duration").text = str(song_f60)

    out_xml = os.path.join(args.out_dir, "resolve_editable.xml")
    with open(out_xml, "w") as f:
        f.write(minidom.parseString(ET.tostring(xmeml)).toprettyxml(indent="  "))

    print(f"Done! MP4: {out_mp4} | Resolve XML: {out_xml}")


if __name__ == "__main__":
    main()
