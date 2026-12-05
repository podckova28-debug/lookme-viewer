# replace animated segments of the mead video: approved new 1080p clips, else sharp still + slow push-in
import json, os, subprocess, sys
V="/home/user/lookme-viewer/drinks/mead/upload/The_ENTIRE_History_of_Mead_1080p.mp4"
FR="/home/user/lookme-viewer/drinks/mead/frames/jpg"
W="meadmap/work"; os.makedirs(W,exist_ok=True)
segs=json.load(open("meadmap/anim_segs.json"))
CLIPS=json.load(open("meadmap/clips.json"))   # {"6": "anim_test/new_f06.mp4", ...} approved only
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",V],capture_output=True,text=True).stdout)
enc=["-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-r","30","-an"]
parts=[]; t=0.0; used=set()
for k,(a,b,n) in enumerate(segs):
    if a>t+0.01:
        o=f"{W}/o{k:02d}.mp4"; subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t:.3f}","-to",f"{a:.3f}","-i",V,"-vf","scale=1920:1080,setsar=1,fps=30",*enc,o],check=True); parts.append(o)
    d=b-a; nfr=int(round(d*30)); o=f"{W}/r{k:02d}.mp4"
    clip=CLIPS.get(str(n))
    if clip and n not in used:
        used.add(n)
        vf=f"crop=iw-16:ih-16:8:8,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:white,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=30,fade=t=in:st=0:d=0.12:color=white"
        subprocess.run(["ffmpeg","-v","error","-y","-i",clip,"-vf",vf,"-frames:v",str(nfr),*enc,o],check=True); kind="CLIP"
    else:
        z=f"1+0.05*on/{nfr}"
        vf=(f"scale=3532:1987:force_original_aspect_ratio=decrease,pad=3840:2160:(ow-iw)/2:(oh-ih)/2:white,"
            f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={nfr}:s=1920x1080:fps=30,setsar=1,fade=t=in:st=0:d=0.12:color=white")
        subprocess.run(["ffmpeg","-v","error","-y","-i",f"{FR}/f{n:02d}.jpg","-vf",vf,"-frames:v",str(nfr),*enc,o],check=True); kind="STILL"
    parts.append(o); t=b; print(k,n,round(d,2),kind,flush=True)
o=f"{W}/oend.mp4"; subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t:.3f}","-i",V,"-vf","scale=1920:1080,setsar=1,fps=30",*enc,o],check=True); parts.append(o)
open(f"{W}/list.txt","w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{W}/list.txt","-c","copy",f"{W}/video.mp4"],check=True)
out=sys.argv[1]
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{W}/video.mp4","-i",V,"-map","0:v","-map","1:a","-c:v","libx264","-preset","slow","-b:v","1900k","-maxrate","2700k","-bufsize","5400k","-pix_fmt","yuv420p","-c:a","copy","-shortest","-movflags","+faststart",out],check=True)
print("DONE",out)
