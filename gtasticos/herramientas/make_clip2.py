#!/usr/bin/env python3
"""Arma un Short vertical 1080x1920 a partir de un clip de Twitch 1920x1080.

Uso: python3 make_clip.py config.json
config: src, out, words (lista {text,start,end}), facecam [x,y,w,h], hook1, hook2,
        credit, reveal {t, text}, replay {start, end, crop [x,y,w,h]} (opcional)
"""
import json, subprocess, sys, os

cfg = json.load(open(sys.argv[1]))
W, H = 1080, 1920
SRC = cfg["src"]
work = os.path.dirname(os.path.abspath(cfg["out"]))
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "csv=p=0", SRC]).decode().strip())
dur = min(dur, cfg.get("end", dur))

NOCAM = cfg.get("facecam") is None
GP_CROP = cfg.get("gp_crop", [0, 0, 1920, 1080])
GP_W = 1080
GP_H = round(GP_W * GP_CROP[3] / GP_CROP[2] / 2) * 2
CAM_Y = 430
if NOCAM:
    FX, FY, FW, FH = 0, 0, 16, 16; CAM_W = CAM_H = 16; CAM_X = 0
    GP_Y = cfg.get("gp_y", 440)
else:
    FX, FY, FW, FH = cfg["facecam"]
    CAM_W = 680; CAM_H = round(CAM_W * FH / FW / 2) * 2
    CAM_X = (W - CAM_W) // 2
    GP_Y = CAM_Y + CAM_H + 24


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass(path, events):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Anton,108,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,7,3,8,40,40,0,1
Style: Hook2,Anton,60,&H0000E5FF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,6,3,8,40,40,0,1
Style: Sub,Anton,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,8,4,5,40,40,0,1
Style: Big,Anton,130,&H0000E5FF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,10,5,5,40,40,0,1
Style: Credit,Poppins,34,&H00E6E6E6,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,3,1,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(path, "w") as f:
        f.write(head)
        for e in events:
            f.write(f"Dialogue: {e.get('layer',0)},{ts(e['s'])},{ts(e['e'])},{e['style']},,0,0,0,,{e['text']}\n")


def circle(s, e, x, y, r, layer=3):
    k = 0.5523 * r
    d = (f"m {x} {y-r} b {x+k} {y-r} {x+r} {y-k} {x+r} {y} b {x+r} {y+k} {x+k} {y+r} {x} {y+r} "
         f"b {x-k} {y+r} {x-r} {y+k} {x-r} {y} b {x-r} {y-k} {x-k} {y-r} {x} {y-r}")
    return dict(s=s, e=e, style="Sub", layer=layer,
                text=r"{\an7\pos(0,0)\p1\1a&HFF&\3c&H00E5FF&\bord9\shad0}" + d + r"{\p0}")


def chunks(words, maxw=3, gap=0.45):
    out, cur = [], []
    for w in words:
        if cur and (len(cur) >= maxw or w["start"] - cur[-1]["end"] > gap
                    or cur[-1]["text"][-1] in ".,?!"):
            out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    return out


def build_events(total, words, t_off=0.0, with_hook=True, extra=()):
    ev = []
    if with_hook:
        ev.append(dict(s=0, e=total, style="Hook", text=r"{\pos(540,250)}" + cfg["hook1"]))
        ev.append(dict(s=0, e=total, style="Hook2", text=r"{\pos(540,360)}" + cfg["hook2"]))
    ev.append(dict(s=0, e=total, style="Credit",
                   text=r"{\pos(540,%d)}" % (GP_Y + GP_H + 34) + cfg["credit"]))
    sub_y = GP_Y + GP_H - cfg.get("sub_off", 95)
    for c in ([[w] for w in words] if cfg.get("direct") else chunks(words)):
        s = c[0]["start"] - t_off; e = c[-1]["end"] - t_off + 0.25
        if e <= 0 or s >= total: continue
        txt = " ".join(x["text"] for x in c).upper()
        ev.append(dict(s=max(0, s), e=min(total, e), style="Sub",
                       text=r"{\pos(540,%d)\fscx80\fscy80\t(0,90,\fscx100\fscy100)}" % sub_y + txt))
    ev.extend(extra)
    return ev


def render_segment(name, ss, to, speed, crop_gp, events, vol=1.0, freeze=0):
    seg_dur = freeze or (to - ss) / speed
    assf = os.path.join(work, name + ".ass")
    ass(assf, events)
    gx, gy, gw, gh = crop_gp
    pts = f"setpts=(PTS-STARTPTS)/{speed}"
    vtrim = (f"[0:v]trim={ss}:{ss+0.05},setpts=PTS-STARTPTS,fps=30,tpad=stop_mode=clone:stop_duration={freeze},trim=0:{freeze},split=3[a][b][c];"
             if freeze else f"[0:v]trim={ss}:{to},{pts},fps=30,split=3[a][b][c];")
    fc = (
        vtrim +
        f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:3,eq=brightness=-0.25[bg];"
        f"[b]crop={FW}:{FH}:{FX}:{FY},scale={CAM_W}:{CAM_H},pad={CAM_W+8}:{CAM_H+8}:4:4:color=0xFFE500[cam];"
        f"[c]crop={gw}:{gh}:{gx}:{gy},scale={GP_W}:{GP_H}[gp];"
        + (f"[cam]nullsink;[bg]null[t1];" if NOCAM else f"[bg][cam]overlay={CAM_X-4}:{CAM_Y-4}[t1];")
        + f"[t1][gp]overlay=0:{GP_Y}[t2];"
        f"[t2]ass={assf}:fontsdir=/usr/share/fonts/truetype/google-fonts/ofl/anton[v];"
    )
    if freeze:
        fc += f"anullsrc=r=48000:cl=stereo,atrim=0:{freeze}[aout]"
    elif speed == 1:
        fc += f"[0:a]atrim={ss}:{to},asetpts=PTS-STARTPTS,volume={vol}[aout]"
    else:
        fc += f"[0:a]atrim={ss}:{to},asetpts=PTS-STARTPTS,atempo={speed},volume={vol}[aout]"
    out = os.path.join(work, name + ".mp4")
    tmp = os.path.join(work, name + ".tmp.mp4")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", fc,
                           "-map", "[v]", "-map", "[aout]", "-c:v", "libx264", "-preset", "veryfast",
                           "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "160k",
                           "-ar", "48000", "-ac", "2", tmp])
    os.replace(tmp, out)
    return out, seg_dur


words = cfg["words"]
rv = cfg.get("reveal")
extra = []
if rv:
    extra.append(dict(s=rv["t"], e=min(dur, rv["t"] + 1.6), style="Big", layer=2,
                      text=r"{\pos(540,%d)\fscx40\fscy40\t(0,120,\fscx110\fscy110)\t(120,220,\fscx100\fscy100)}" % rv.get("y", GP_Y + 300) + rv["text"]))
for c in cfg.get("circlesA", []):
    extra.append(circle(c["s"], c["e"], c["x"], c["y"] + GP_Y, c["r"]))
main, d1 = render_segment("segA", 0, dur, 1, GP_CROP,
                          build_events(dur, words, 0, True, extra))
parts = [main]
rp = cfg.get("replay")
if rp:
    fz = rp.get("freeze", 0)
    rd = fz or (rp["end"] - rp["start"]) / 0.5
    ev = build_events(rd, [], 0, False, [
        dict(s=0, e=rd, style="Big", text=r"{\pos(540,250)\fs110}" + rp.get("label", "REPETICIÓN x0.5")),
        dict(s=0, e=rd, style="Hook2", text=r"{\pos(540,365)}" + rp.get("label2", "MIRA LA CAMA")),
    ] + [circle(c["s"], c["e"], c["x"], c["y"] + GP_Y, c["r"]) for c in rp.get("circles", [])])
    seg, _ = render_segment("segB", rp["start"], rp["end"], 0.5, rp["crop"], ev, vol=0.8, freeze=fz)
    parts.append(seg)
lst = os.path.join(work, "parts.txt")
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
tmp = cfg["out"].replace(".mp4", ".tmp.mp4")
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                       "-c", "copy", "-movflags", "+faststart", tmp])
os.replace(tmp, cfg["out"])
print("ok", cfg["out"])
