# the words on the test pictures: out/w.jpg
/opt/bpy5/bin/python - <<'P'
import sys; sys.argv=['x']
import finish, reel, glob, re
from cut import *
best={}
for d in ('a','b','d','g'):
    for f in glob.glob(f'out/{d}/*.jpg'):
        m=re.match(r'.*/(\w+)-([\d.]+)\.jpg',f)
        if m: best[m[1]]=f
ts=[('open',1.7),('once',1),('once',1.8),('stamp',1.4),('phone',1.6),('phone',2.3),('free',.8),('free',1.4),('tue',1.1),('double',2),('weeks',1.7),('writes',1.3),('writes',2.9),('friend',1.1),('friend',2.2),('bday',1.3),('bday',2.5),('onlyonce',1.9),('week',1.6),('end',1.4),('end',3)]
for i,(n,t) in enumerate(ts):
    T=round((CUT[n][0]+min(t,dur(n)-.05))*FPS)/FPS; reel.words(finish.C,reel.picture(finish.C,T,best[n]),T).resize((270,480)).save(f'out/w/{i:02d}.jpg',quality=92)
P
montage out/w/*.jpg -tile 7x -geometry +3+3 out/w.jpg
