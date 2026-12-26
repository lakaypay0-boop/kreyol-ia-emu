import sys, numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB')
f = 4094/1200
x0,y0,x1,y1 = int(430*f),int(160*f),int(800*f),int(500*f)
c = np.asarray(im.crop((x0,y0,x1,y1))).astype(np.float32)
H,W,_ = c.shape
r,g,b = c[...,0],c[...,1],c[...,2]
# background estimate: dark navy/teal of the inner disc
bg = np.array([14,38,52],np.float32)
dist = np.sqrt(((c-bg)**2).sum(-1))
blue = (b - r)            # bird is cyan/blue/purple: b > r ; gold is r > b
a = np.clip((dist-45)/90,0,1) * np.clip((blue+10)/50,0,1)
# exclude IA badge region (bottom-right of crop) and keep only within a disc around the bird
sx = W/900
yy,xx = np.mgrid[0:H,0:W]
a[(xx>590*sx)&(yy>600*sx)] = 0
cx,cy,R = 440*sx,410*sx,395*sx
a[((xx-cx)**2+(yy-cy)**2) > R*R] = 0
alpha = Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5))
# drop tiny specks: keep alpha only where a blurred version is significant
al = np.asarray(alpha).astype(np.float32)
blur = np.asarray(alpha.filter(ImageFilter.GaussianBlur(12))).astype(np.float32)
al[blur<25]=0
rgba = np.dstack([c, al]).astype(np.uint8)
o = Image.fromarray(rgba,'RGBA')
o = o.crop(o.getbbox())
# square canvas, bird centred
s = max(o.size); sq = Image.new('RGBA',(s,s),(0,0,0,0)); sq.paste(o,((s-o.size[0])//2,(s-o.size[1])//2)); sq.save(out)
print(o.size)
