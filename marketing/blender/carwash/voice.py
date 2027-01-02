# audio/voice.mp3 + raw-words.json -> audio/line.wav (shorter pauses, a little faster) + timeline.json
import json,subprocess,numpy as np
SR=48000; TEMPO=.98; W=json.load(open('raw-words.json')); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','audio/voice.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
k=240; e=np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1)); quiet=e<.008
cuts=[];i=0                                    # quiet stretches: keep a short breath of each
while i<len(quiet):
    if quiet[i]:
        j=i
        while j<len(quiet) and quiet[j]: j+=1
        a,b=i*k/SR,j*k/SR; keep=.34 if any(abs(w[2]-a)<.25 and w[0] in('once.','go!','Free!','once...','me.','week.','card.') for w in W) else .25
        if b-a>keep: cuts.append((a+keep*.6,b-keep*.4))
        i=j
    else: i+=1
def m(t): return (t-sum(max(0,min(t,b)-a) for a,b in cuts if t>a))/TEMPO
out=[];p=0
for a,b in cuts: out.append(x[int(p*SR):int(a*SR)]); p=b
out.append(x[int(p*SR):]); y=np.concatenate(out); LEAD=.12
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={TEMPO},adelay={int(LEAD*1000)}','audio/line.wav'],input=y.astype(np.float32).tobytes(),check=True)
T=[[w,round(m(a)+LEAD,3),round(m(b)+LEAD,3)] for w,a,b in W]; end=round((T[-1][2]+1.5)*30)/30
json.dump(dict(words=T,end=end),open('timeline.json','w')); print(end,' '.join(f'{i}:{w}@{a}' for i,(w,a,b) in enumerate(T)))
# Roger's small "uh" after "car wash" becomes a clean pause
y=np.frombuffer(subprocess.run('ffmpeg -v error -i audio/line.wav -f f32le -'.split(),capture_output=True).stdout,np.float32).copy(); g=np.interp(np.arange(len(y))/SR,[1.60,1.635,1.80,1.825],[1,0,0,1]); subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','audio/line.wav'],input=(y*g).astype(np.float32).tobytes(),check=True)
