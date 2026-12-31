# Raw voice -> tight, a little faster and higher (audio/voice.mp3), with real word times (words.json)
import subprocess, json, numpy as np
SR=44100
r=np.frombuffer(subprocess.run('ffmpeg -v error -i audio/raw.mp3 -ac 1 -ar 44100 -f f32le -'.split(),capture_output=True).stdout,np.float32)
k=441; e=np.sqrt((r[:len(r)//k*k].reshape(-1,k)**2).mean(1)); on=e>e.max()*.035
keep=np.ones(len(on),bool); i=0
while i<len(on):
    if on[i]: i+=1; continue
    j=i
    while j<len(on) and not on[j]: j+=1
    if j-i>12: keep[i+7:j-4]=False          # silences are cut to 0.11 s
    i=j
parts=[];i=0;f=np.linspace(0,1,120)
while i<len(keep):
    if not keep[i]: i+=1; continue
    j=i
    while j<len(keep) and keep[j]: j+=1
    p=r[i*k:j*k].copy(); p[:120]*=f; p[-120:]*=f[::-1]; parts.append(p); i=j
x=np.concatenate(parts); print(len(r)/SR,len(x)/SR)
subprocess.run('ffmpeg -y -v error -f f32le -ar 44100 -ac 1 -i - -af asetrate=48600,aresample=44100,atempo=1.08 -b:a 192k audio/voice.mp3'.split(),input=x.astype(np.float32).tobytes(),check=True)
o=subprocess.run(['curl','-sS','-m','100','-X','POST','https://api.elevenlabs.io/v1/speech-to-text','-H','xi-api-key: proxy','-F','model_id=scribe_v1','-F','timestamps_granularity=word','-F','language_code=en','-F','file=@audio/voice.mp3'],capture_output=True,text=True).stdout
d=json.loads(o); w=[(q['text'],round(q['start'],2),round(q['end'],2)) for q in d['words'] if q['type']!='spacing']; json.dump(w,open('words-raw.json','w')); print(d['text']); print(w)
