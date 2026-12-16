import json,re,soundfile as sf
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
m=WhisperModel('small',device='cpu',compute_type='int8')
T=json.load(open('tools/plague/ep11_timeline_fast.json'))
out={}
for v in T['vo']:
    f=v['file']; a,sr=sf.read(f,dtype='float32'); a=a if a.ndim==1 else a.mean(1)
    if sr!=16000: a=resample_poly(a,16000,sr).astype('float32')
    segs,_=m.transcribe(a,word_timestamps=True,language='en')
    out[f]=[(re.sub(r'[^a-z0-9]','',w.word.lower()),w.start,w.end) for s in segs for w in s.words]
json.dump(out,open('out/linewords.json','w'))
print(len(out))
