# contact sheet of the finished look: look.py OUT.jpg [pictures]
import sys; OUT=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 32; sys.argv=['x']
import finish, reel; from cut import *; from PIL import Image
o=Image.new('RGB',(8*240,((N+7)//8)*427))
for i in range(N):
    t=round((i+.6)*END/N*FPS)/FPS; o.paste(reel.words(finish.C,reel.picture(finish.C,t),t).resize((240,427)),(i%8*240,i//8*427))
o.save(OUT,quality=90)
