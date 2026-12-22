# usage: redo_whi.py p:l p:l ...  -> 4 seeds each, auto-pick best whisper match, append to chocolate/picks.txt
import os, sys, re, difflib, torch, numpy as np, soundfile as sf, librosa
torch.set_num_threads(os.cpu_count())
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
REF="/home/user/lookme-viewer/voices/refs/kokoro_bm_fable.wav"
m=ChatterboxTTS.from_pretrained(device="cpu"); SR=m.sr
w=WhisperModel("base.en",device="cpu",compute_type="int8")
norm=lambda s:re.sub(r"[^a-z ]","",s.lower().replace("-"," ")).split()
def trim(x,thr=0.008):
    i=np.where(np.abs(x)>thr)[0]
    return x if len(i)==0 else x[max(0,i[0]-int(.03*SR)):min(len(x),i[-1]+int(.05*SR))]
picks=open("/home/user/lookme-viewer/drinks/whisky/reel1/picks_pl.txt","a")
for pl in sys.argv[1:]:
    p,l=map(int,pl.split(":"))
    t=[x.strip() for x in open(f"/home/user/lookme-viewer/drinks/whisky/reel1/vo.txt") if x.strip()][l]
    best=(-1,0)
    for s in range(1,5):
        torch.manual_seed(s)
        a=trim(m.generate(t,audio_prompt_path=REF,exaggeration=0.5,cfg_weight=0.5,temperature=0.7).squeeze(0).numpy().astype(np.float32))
        sf.write(f"whi_r1/l{l:03d}_s{s}.wav",a,SR)
        h=" ".join(x.text for x in w.transcribe(librosa.resample(a,orig_sr=SR,target_sr=16000),beam_size=1)[0])
        r=difflib.SequenceMatcher(None,norm(t),norm(h)).ratio()
        print(p,l,s,round(r,2),round(len(a)/SR,2),h.strip(),flush=True)
        if r>best[0]+0.02: best=(r,s)
    picks.write(f"{p} {l} {best[1]}\n"); picks.flush()
