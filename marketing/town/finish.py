# sound + frames -> out/film.mp4 (python with numpy: /opt/bpy5/bin/python)
import subprocess, numpy as np, json, os
SR=48000; END=33.0; n=int(END*SR); db=lambda x:10**(x/20); K='../blender/three-shops/audio/sfx/'; S='../blender/somewhere/audio/sfx/'
def load(p,q=1.): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-af',f'asetrate=44100*{q},aresample={SR}' if q!=1 else f'aresample={SR}','-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:(lambda m:np.sqrt((m[m>m.max()*.08]**2).mean()))(np.sqrt((x.mean(1)[:len(x)//2400*2400].reshape(-1,2400)**2).mean(1)))
v=load('audio/voice.mp3'); v*=db(-16)/rms(v); c=int(24.74*SR); v=np.concatenate([v[:c],np.zeros((int(.4*SR),2),np.float32),v[c:]])[:n]; vo=np.zeros((n,2),np.float32); vo[:len(v)]=v
m=load('audio/music.mp3'); m*=db(-24)/rms(m); out=np.zeros((n,2),np.float32)
def put(a,b,q,f=.03):
    a,b,q=int(a*SR),int(b*SR),int(q*SR); s=m[q:q+b-a].copy(); k=int(f*SR); s[:k]*=np.linspace(0,1,k)[:,None]; s[-k:]*=np.linspace(1,0,k)[:,None]; out[a:a+len(s)]+=s
put(0,23.0,0); put(25.12,END,25.12-(25.12%1.7143)+1.7143*0,.02)            # silence before the tenth stamp
fx=np.zeros((n,2),np.float32)
L=[('audio/sfx/pop.mp3',.1,-14,.4,1),(K+'whoosh.mp3',2.4,-16,.5,1.1),('audio/sfx/washer.mp3',4.4,-13,1.2,1.3),('audio/sfx/dog.mp3',5.65,-9,1.3,1),('audio/sfx/truck.mp3',7.1,-12,1.6,1),(S+'sigh.mp3',10.2,-13,.9,1),(K+'whoosh.mp3',11.2,-9,.5,1.2),('audio/sfx/pop.mp3',11.5,-9,.4,.7),('audio/sfx/steps.mp3',12.0,-13,3,1.1),(K+'stamp.mp3',15.92,-5,.7,1.1),('audio/sfx/steps.mp3',16.36,-13,1.1,1.2),(K+'rain.mp3',16.36,-14,1.08,1),(K+'stamp.mp3',17.76,-5,.7,1.1),('audio/sfx/steps.mp3',18.3,-13,1.1,1.2),(K+'stamp.mp3',19.78,-5,.7,1.1),('audio/sfx/laugh.mp3',20.36,-12,1.8,1),(K+'whoosh.mp3',22.05,-12,.5,1.2),(K+'chime.mp3',22.4,-12,.7,1.3),(K+'clock.mp3',23.0,-14,1.7,1),(K+'stamp.mp3',24.72,-2,.9,.75),('audio/sfx/win.mp3',25.1,-6,2.4,1),(S+'cheer.mp3',25.15,-8,1.4,1),(S+'cheer.mp3',26.6,-13,1.4,1.1),(K+'steam.mp3',28.9,-15,1.2,1),(K+'cup.mp3',29.3,-12,.4,1),(K+'cup.mp3',29.9,-12,.4,1.2),(K+'bell.mp3',28.9,-15,.8,1.2),('audio/sfx/steps.mp3',30.8,-15,2.1,1.2)]
for p,t,lv,sec,q in L:
    x=load(p,q); o=np.argmax(np.abs(x).max(1)>np.abs(x).max()*.06); x=x[max(0,o-200):][:int(sec*SR)]; x*=db(lv)/np.abs(x).max(); f=min(len(x),int(.08*SR)); x[-f:]*=np.linspace(1,0,f)[:,None]; i=int(t*SR); x=x[:n-i]; fx[i:i+len(x)]+=x
k=480; e=np.abs(vo).max(1)[:n//k*k].reshape(-1,k).max(1); s=np.zeros_like(e); q=0
for i,w in enumerate(e>.02): q+=(w-q)*(.35 if w else .04); s[i]=q
g=np.interp(np.arange(n),np.arange(len(s))*k,s); out*=db(-3*g)[:,None]; fx*=db(-3*g)[:,None]
on=(e>.02).repeat(k); print('voice over the rest: %.1f dB'%(20*np.log10(np.sqrt((vo[:len(on)][on]**2).mean()/((out+fx)[:len(on)][on]**2).mean()))))
a=(vo+out+fx); f=int(.12*SR); a[-f:]*=np.linspace(1,0,f)[:,None]
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.8:LRA=11','-ar',str(SR),'out/mix.wav'],input=a.astype(np.float32).tobytes(),check=True)
if len([x for x in os.listdir('frames') if x.endswith('.jpg')])==int(END*30):
    subprocess.run('ffmpeg -y -v error -framerate 30 -i frames/%04d.jpg -i out/mix.wav -t 33 -c:v libx264 -preset medium -crf 19 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -color_range tv -vf scale=out_range=tv -c:a aac -b:a 192k -movflags +faststart out/film.mp4'.split(),check=True)
