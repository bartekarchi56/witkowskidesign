# The voice track. audio/raw.mp3 (ElevenLabs "Adam", eleven_multilingual_v2) is cut into short lines, made higher and faster and laid out with the huss.
# -> audio/voice.wav + timeline.json (words, shots, huss beats): film.js and finish.py follow it.       /opt/bpy5/bin/python voice.py
import json,subprocess,numpy as np,re
SR=44100; PITCH,TEMPO=1.15,1.17; HP=1.2
def ff(x,af): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-ar',str(SR),'-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy()
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
raw=load('audio/raw.mp3'); a=json.load(open('audio/raw.json'))['alignment']; W=[]; cur=None
for c,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
    if c==' ': cur=None; continue
    if cur is None: cur=['',s,e]; W.append(cur)
    cur[0]+=c; cur[2]=e
rm=lambda x:np.sqrt((x**2).mean()+1e-12); peak=max(rm(raw[i:i+2048]) for i in range(0,len(raw)-2048,2048))
# the huss: one short high "huh" (0.11 s) + a soft s, three times, 0.2 s apart. Checked with speech to text: it must read "hush, hush, hush", not barking
h=load('audio/huss-raw.mp3')[int(1.95*SR):int(2.6*SR)]; v=ff(h[int(.015*SR):int(.205*SR)],f'asetrate={int(SR*HP)},aresample={SR}')[:int(.115*SR)]; c=h[int(.232*SR):int(.342*SR)][:int(.085*SR)]
v*=.29/max(rm(v[i:i+1500]) for i in range(0,len(v)-1500,300)); v*=np.interp(np.arange(len(v))/len(v),[0,.08,.72,1],[0,1,.8,.12]); c*=.07/rm(c); c*=np.interp(np.arange(len(c))/len(c),[0,.15,.7,1],[0,1,.9,0]); ov=int(.02*SR); y=np.zeros(len(v)+len(c)-ov,np.float32); y[:len(v)]+=v; y[len(v)-ov:]+=c
def huss(n=3): return [(i*.2,ff(y,f'asetrate={int(SR*[1,1.05,1.07][i%3])},aresample={SR}')) for i in range(n)]
# the script: lines by number of words, the pause after each, shots that start with a line
L=[(8,.1,'town'),('H',.12,'lost'),(1,.13,'dave'),(6,.14,None),(1,.13,'gran'),(4,.14,None),(2,.13,'mayor'),(6,.16,None),(2,.13,'board'),(1,.16,None),(2,.2,'me'),(7,.08,'run'),('H',.1,'huss1'),(2,.2,'s1'),('H',.1,'huss2'),(2,.2,'s5'),('H',.1,'huss3'),(2,.25,'s9'),(3,.12,'laugh'),(4,.16,'dave2'),(4,.35,'phone'),(1,.32,'ten'),(1,.5,None),(2,.4,'free'),(6,.16,'all'),(3,.14,'bar'),(4,.14,None),('H',.16,'huss4'),('H',.3,None)]
t=.06; out=np.zeros(SR*60,np.float32); words=[]; cuts={}; beats=[]; wi=0
for n,gap,shot in L:
    if shot: cuts[shot]=round(max(0,t-.04),3)
    if n=='H':
        for d,z in huss(): i=int((t+d)*SR); out[i:i+len(z)]+=z; beats.append(round(t+d,3)); words.append(['huss',round(t+d,3),round(t+d+.17,3),True])
        t+=.6+gap; continue
    ws=W[wi:wi+n]; nxt=W[wi+n][1] if wi+n<len(W) else ws[-1][2]+.3; wi+=n; s,e=ws[0][1]-.03,min(ws[-1][2]+.12,nxt-.01); x=raw[max(0,int(s*SR)):int(e*SR)].copy(); s=max(0,s)
    # silences inside a line go down to 0.05 s
    k=441; ev=np.array([rm(x[i:i+k]) for i in range(0,len(x)-k+1,k)]); q=ev>peak*.05; keep=np.ones(len(ev),bool); i=0
    while i<len(q):
        if q[i]: i+=1; continue
        j=i
        while j<len(q) and not q[j]: j+=1
        if i==0: keep[:max(0,j-2)]=False
        elif j==len(q): keep[i+3:]=False
        elif j-i>6: keep[i+3:j-2]=False
        i=j
    m=np.cumsum(keep)*k/SR/(PITCH*TEMPO); at=lambda v:m[min(len(m)-1,max(0,int((v-s)*SR/k)))]
    z=ff(x[:len(ev)*k].reshape(-1,k)[keep].ravel(),f'asetrate={int(SR*PITCH)},aresample={SR},atempo={TEMPO}'); z*=.3/max(rm(z[i:i+2048]) for i in range(0,max(1,len(z)-2048),512)); f=100; z[:f]*=np.linspace(0,1,f); z[-f:]*=np.linspace(1,0,f); i=int(t*SR); out[i:i+len(z)]+=z
    for r,(w,b,c) in enumerate(ws): words.append([w.strip('.,!'),round(t+at(b),3),round(t+at(c),3),w[-1] in '.,!?' ])
    t+=len(z)/SR+gap
END=round(np.ceil(t*30)/30,4); assert wi==len(W),(wi,len(W)); json.dump(dict(words=words,cuts=cuts,beats=beats,end=END),open('timeline.json','w')); out=out[:int(END*SR)]
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','audio/voice.mp3'],input=out.tobytes(),check=True)
print('end',END,cuts); print([(w[0],w[1]) for w in words])
