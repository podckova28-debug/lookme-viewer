import sys,re,difflib,librosa
from faster_whisper import WhisperModel
m=WhisperModel("base.en",device="cpu",compute_type="int8")
norm=lambda s:re.sub(r"[^a-z ]","",s.lower().replace("-"," ")).split()
out=open("qa_whi.tsv","a")
for p in map(int,sys.argv[1:]):
    L=[l.strip() for l in open(f"/home/user/lookme-viewer/drinks/whisky/vo/p{p}.txt") if l.strip()]
    for i,t in enumerate(L):
        a,_=librosa.load(f"whi/p{p}/l{i:03d}.wav",sr=16000); h=" ".join(s.text for s in m.transcribe(a,beam_size=1)[0])
        r=difflib.SequenceMatcher(None,norm(t),norm(h)).ratio()
        out.write(f"{p}\t{i}\t{r:.2f}\t{len(a)/16000:.1f}\t{t}\t{h.strip()}\n"); out.flush()
