# voice + music + noises + out/silent.mp4 -> out/film.mp4   (/opt/bpy5/bin/python finish.py)
import json,subprocess,numpy as np
SR=48000; J=json.load(open('timeline.json')); W=J['words']; END=J['end']; n=int(END*SR); w=lambda i:W[i][1]; db=lambda x:10**(x/20)
def load(p,q=1.): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-af',(f'asetrate=44100*{q},' if q!=1 else '')+f'aresample={SR}','-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:(lambda m:np.sqrt((m[m>m.max()*.08]**2).mean()))(np.sqrt((x.mean(1)[:len(x)//2400*2400].reshape(-1,2400)**2).mean(1)))
v=load('audio/line.wav')[:n]; v*=db(-16)/rms(v); vo=np.zeros((n,2),np.float32); vo[:len(v)]=v
m=load('audio/music.mp3'); m*=db(-24.5)/rms(m); mu=m[:n].copy(); hit=w(50)+.04; a,b=int((hit-.34)*SR),int(hit*SR); g=np.ones(n); g[a:b]=.12; g=np.convolve(g,np.ones(960)/960,'same'); mu*=g[:,None]      # a held breath before the tenth stamp
fx=np.zeros((n,2),np.float32); K='../blender/three-shops/audio/sfx/'; S='../blender/somewhere/audio/sfx/'; T='../town/audio/sfx/'
cut=[w(i)-.2 for i in (13,17,26,32,49,53,61)]; days=[w(11)+.1+i*.075 for i in range(7)]; L=[(K+'whoosh.mp3',t,-15,.4,1.25) for t in cut]
L+=[(K+'whoosh.mp3',.25,-17,.5,.9),(K+'whoosh.mp3',1.5,-20,.5,1.1),(K+'whoosh.mp3',2.85,-12,.45,1.2),(K+'chime.mp3',w(10)+.05,-13,.7,1.3)]+[(T+'pop.mp3',t,-15,.2,1+i*.07) for i,t in enumerate(days)]
L+=[(K+'cup.mp3',w(14)-.02,-8,.5,.8),(K+'steam.mp3',w(14)+.1,-22,.6,1),(K+'stamp.mp3',w(16)+.06,-5,.5,1),(S+'card.mp3',w(17)-.05,-12,.5,1),(S+'rummage.mp3',w(21)-.1,-19,.9,1),(S+'card.mp3',w(23)+.1,-11,.4,1.1),(K+'stamp.mp3',w(25)+.2,-5,.5,.62)]
L+=[(K+'whoosh.mp3',w(28),-14,.5,1),(K+'chime.mp3',w(31)+.04,-11,.7,1.2),(T+'steps.mp3',w(32)-.1,-19,1.0,1.1),(K+'beep.mp3',w(35)-.02,-15,.5,1.1),(T+'pop.mp3',w(38)-.06,-12,.3,1.2)]
L+=[(K+'bell.mp3',w(i)+d,-13,.55,q) for i,d,q in ((45,-.05,1),(46,.28,1.08),(48,.12,1.16))]
L+=[(T+'pop.mp3',w(49)-.15+i*.1,-15,.2,1.2+i*.08) for i in range(3)]+[(K+'stamp.mp3',hit,-2,.7,.8),(K+'chime.mp3',hit+.02,-11,.8,1.4),(K+'whoosh.mp3',w(51)-.08,-12,.4,1.3),(T+'win.mp3',w(51)+.1,-12,1.2,1),(S+'cheer.mp3',w(51)+.1,-15,1.1,1.1)]
L+=[(K+'whoosh.mp3',w(57)-.1,-14,.6,.95),(K+'stamp.mp3',w(60)-.02,-6,.5,1.05)]+[(T+'pop.mp3',w(62)+i*.42,-13,.25,1+.1*i) for i in (1,2,3)]+[(T+'pop.mp3',w(67)-.05,-8,.4,.7),(K+'whoosh.mp3',w(70)-.12,-14,.4,1.2)]
L+=[(T+'pop.mp3',w(71)-.12+(i+1)*.07,-20,.1,1.6) for i in range(6)]+[(K+'chime.mp3',w(71)+.55,-11,1,1.25)]
for f,t,lv,sec,q in L:
    x=load(f,q); o=np.argmax(np.abs(x).max(1)>np.abs(x).max()*.06); x=x[max(0,o-200):][:int(sec*SR)]; x*=db(lv)/np.abs(x).max(); k=min(len(x),int(.08*SR)); x[-k:]*=np.linspace(1,0,k)[:,None]; i=int(max(0,t)*SR); x=x[:n-i]; fx[i:i+len(x)]+=x
k=480; e=np.abs(vo).max(1)[:n//k*k].reshape(-1,k).max(1); s=np.zeros_like(e); q=0
for i,o in enumerate(e>.02): q+=(o-q)*(.35 if o else .04); s[i]=q
g=np.interp(np.arange(n),np.arange(len(s))*k,s); mu*=db(-3*g)[:,None]; fx*=db(-3*g)[:,None]; on=(e>.02).repeat(k)
print('voice over the rest: %.1f dB'%(20*np.log10(np.sqrt((vo[:len(on)][on]**2).mean()/((mu+fx)[:len(on)][on]**2).mean()))))
a=vo+mu+fx; k=int(.35*SR); a[-k:]*=np.linspace(1,0,k)[:,None]
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.8:LRA=11','-ar',str(SR),'out/mix.wav'],input=a.astype(np.float32).tobytes(),check=True)
subprocess.run(f'ffmpeg -y -v error -i out/silent.mp4 -i out/mix.wav -t {END} -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -color_range tv -c:a aac -b:a 192k -movflags +faststart out/film.mp4'.split(),check=True)
