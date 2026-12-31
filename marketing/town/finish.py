# sound + frames -> out/film.mp4 (python with numpy: /opt/bpy5/bin/python)
import subprocess, numpy as np, json, os
SR=48000; TL=json.load(open('timeline.json')); C=TL['cuts']; END=TL['end']; ten=next(w[1] for w in TL['words'] if w[0]=='ten' and w[1]>C['ten'])+.12; n=int(END*SR); db=lambda x:10**(x/20); K='../blender/three-shops/audio/sfx/'; S='../blender/somewhere/audio/sfx/'
def load(p,q=1.): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-af',f'asetrate=44100*{q},aresample={SR}' if q!=1 else f'aresample={SR}','-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:(lambda m:np.sqrt((m[m>m.max()*.08]**2).mean()))(np.sqrt((x.mean(1)[:len(x)//2400*2400].reshape(-1,2400)**2).mean(1)))
v=load('audio/voice.mp3')[:n]; v*=db(-16)/rms(v); vo=np.zeros((n,2),np.float32); vo[:len(v)]=v
m=load('audio/music.mp3'); m*=db(-24)/rms(m); out=np.zeros((n,2),np.float32)
def put(a,b,q,f=.03):
    a,b,q=int(a*SR),int(b*SR),int(q*SR); s=m[q:q+b-a].copy(); k=int(f*SR); s[:k]*=np.linspace(0,1,k)[:,None]; s[-k:]*=np.linspace(1,0,k)[:,None]; out[a:a+len(s)]+=s
put(0,C['ten'],0); put(C['free'],END,24.0,.02)            # silence before the tenth stamp
fx=np.zeros((n,2),np.float32)
A='audio/sfx/'; D=lambda k:C[k]
L=[(K+'whoosh.mp3',D('lost')-.08,-16,.4,1.1),(A+'washer.mp3',D('dave')+.4,-14,1.2,1.3),(A+'dog.mp3',D('gran')+.35,-10,.75,1),(A+'truck.mp3',D('mayor')+.3,-13,1.1,1),(S+'sigh.mp3',D('board')+.8,-14,.5,1),(K+'whoosh.mp3',D('me')-.05,-9,.45,1.2),(A+'pop.mp3',D('me')+.25,-9,.35,.7),(A+'steps.mp3',D('run'),-14,1.4,1.2),(A+'laugh.mp3',D('laugh')+.02,-13,1.5,1.05),(K+'whoosh.mp3',D('phone')-.05,-12,.4,1.2),(K+'chime.mp3',D('phone')+.25,-12,.6,1.3),(K+'clock.mp3',D('ten'),-14,ten-D('ten'),1.1),(K+'stamp.mp3',ten,-2,.7,.75),(A+'win.mp3',D('free'),-7,1.6,1),(S+'cheer.mp3',D('free')+.05,-9,1.3,1),(S+'cheer.mp3',D('all')+.1,-14,1.2,1.1),(K+'steam.mp3',D('bar'),-16,1.1,1),(K+'cup.mp3',D('bar')+.4,-12,.4,1),(K+'cup.mp3',D('bar')+1,-12,.4,1.2),(K+'bell.mp3',D('bar'),-16,.8,1.2)]
L+=[(K+'stamp.mp3',D(s)+h,-6,.45,1.1) for s,h in (('s1',.22),('s5',.22),('s9',.24))]
for p,t,lv,sec,q in L:
    x=load(p,q); o=np.argmax(np.abs(x).max(1)>np.abs(x).max()*.06); x=x[max(0,o-200):][:int(sec*SR)]; x*=db(lv)/np.abs(x).max(); f=min(len(x),int(.08*SR)); x[-f:]*=np.linspace(1,0,f)[:,None]; i=int(t*SR); x=x[:n-i]; fx[i:i+len(x)]+=x
k=480; e=np.abs(vo).max(1)[:n//k*k].reshape(-1,k).max(1); s=np.zeros_like(e); q=0
for i,w in enumerate(e>.02): q+=(w-q)*(.35 if w else .04); s[i]=q
g=np.interp(np.arange(n),np.arange(len(s))*k,s); out*=db(-3*g)[:,None]; fx*=db(-3*g)[:,None]
on=(e>.02).repeat(k); print('voice over the rest: %.1f dB'%(20*np.log10(np.sqrt((vo[:len(on)][on]**2).mean()/((out+fx)[:len(on)][on]**2).mean()))))
a=(vo+out+fx); f=int(.12*SR); a[-f:]*=np.linspace(1,0,f)[:,None]
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.8:LRA=11','-ar',str(SR),'out/mix.wav'],input=a.astype(np.float32).tobytes(),check=True)
if len([x for x in os.listdir('frames') if x.endswith('.jpg')])==round(END*30):
    subprocess.run(('ffmpeg -y -v error -framerate 30 -i frames/%04d.jpg -i out/mix.wav -t '+str(END)+' -c:v libx264 -preset medium -crf 19 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -color_range tv -vf scale=out_range=tv -c:a aac -b:a 192k -movflags +faststart out/film.mp4').split(),check=True)
