from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random, pathlib
W,H=1000,226
root=pathlib.Path(__file__).parent
font=ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf",17)
title=ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf",43)
small=ImageFont.truetype(r"C:\Windows\Fonts\consola.ttf",12)
random.seed(19)
stars=[(random.randrange(525,W),random.randrange(14,H-14),random.uniform(.17,1.0)) for _ in range(145)]
base=Image.new("RGB",(W,H),(13,15,18)); db=ImageDraw.Draw(base)
for x in range(0,W,25): db.line((x,0,x,H), fill=(20,23,27))
for y in range(0,H,25): db.line((0,y,W,y), fill=(20,23,27))
frames=[]
for k in range(48):
 t=2*math.pi*k/48
 im=base.copy(); d=ImageDraw.Draw(im)
 d.text((35,33),"LazyWheelDev",font=title,fill=(242,244,244))
 d.text((37,110),"Some people want to change the future.",font=font,fill=(178,185,188))
 d.text((37,137),"I prefer to build it.",font=font,fill=(240,242,244))
 d.text((37,188),"SOFTWARE  /  ACCESSIBILITY  /  EXPERIMENTS",font=small,fill=(116,128,133))
 glow=Image.new("RGB",(W,H)); g=ImageDraw.Draw(glow)
 cx,cy=775,112
 for i in range(7):
  pts=[]
  for j in range(220):
   a=j*2*math.pi/219
   r=(97+i*5)*(1+.045*math.sin(3*a+t+i*.5))
   px=r*math.cos(a); py=r*.63*math.sin(a)
   theta=-.45+i*.13+.08*math.sin(t+i*.6)
   pts.append((cx+px*math.cos(theta)-py*math.sin(theta),cy+px*math.sin(theta)+py*math.cos(theta)))
  hue=(58+i*10,93+i*12,100+i*11)
  g.line(pts,fill=hue,width=3)
  d.line(pts,fill=tuple(min(255,int(c*1.35)) for c in hue),width=1)
  for j in range(2):
   a=(t*(1 if i%2 else -1)+i*.84+j*math.pi)
   r=(97+i*5)*(1+.045*math.sin(3*a+t+i*.5))
   px=r*math.cos(a);py=r*.63*math.sin(a)
   q=(cx+px*math.cos(theta)-py*math.sin(theta),cy+px*math.sin(theta)+py*math.cos(theta))
   g.ellipse((q[0]-4,q[1]-4,q[0]+4,q[1]+4),fill=(136,220,230))
   d.ellipse((q[0]-1.8,q[1]-1.8,q[0]+1.8,q[1]+1.8),fill=(225,250,248))
 for n,(x,y,b) in enumerate(stars):
  v=int(22+32*b*(.55+.45*math.sin(t+n)))
  d.point((x,y),fill=(v,v+5,v+7))
 d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=(215,240,245))
 from PIL import ImageChops
 im=ImageChops.add(im,glow.filter(ImageFilter.GaussianBlur(7)),scale=1)
 frames.append(im.quantize(colors=128))
frames[0].save(root/"assets"/"signature.gif",save_all=True,append_images=frames[1:],duration=85,loop=0,optimize=True,disposal=2)
frames[0].convert("RGB").save(root/"assets"/"signature-preview.png")
