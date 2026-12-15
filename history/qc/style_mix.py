# Mix narration + music bed + SFX for a styled render. Usage:
#   python style_mix.py <work_dir> <music.mp3> <out.mp4> [t_start t_end]
import sys, json, subprocess
WORK, MUSIC, OUT = sys.argv[1:4]
T0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
T1 = float(sys.argv[5]) if len(sys.argv) > 5 else None
SFX = "/home/user/lookme-viewer/history/sfx"
V = f"{WORK}/style/video_style.mp4"
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", V], capture_output=True, text=True).stdout)
sfx = json.load(open(f"{WORK}/style/sfx.json"))
inp = ["-i", V, "-ss", f"{T0:.3f}", "-t", f"{dur:.3f}", "-i", f"{WORK}/narr.wav", "-stream_loop", "-1", "-i", MUSIC]
fc = ["[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[v][key]",
      "[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=-28dB,afade=t=in:d=1[m0]",
      "[m0][key]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=500[m]"]
mix = ["[v]", "[m]"]
for j, (t, f, db) in enumerate(sfx):
    inp += ["-i", f"{SFX}/{f}"]
    d = 0.6 if f == "quill.mp3" else 1.2
    ms = int(max(0, t - T0) * 1000)
    fc.append(f"[{3 + j}:a]atrim=0:{d},afade=t=out:st={d - 0.2}:d=0.2,aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[s{j}]")
    mix.append(f"[s{j}]")
fc.append("".join(mix) + f"amix=inputs={len(mix)}:duration=first:normalize=0,alimiter=limit=0.9,loudnorm=I=-15:TP=-1.5:LRA=11[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}", "-movflags", "+faststart", OUT], check=True)
print("MIX DONE", OUT, len(sfx), "sfx")
