from PIL import Image, ImageDraw
import numpy as np, os, sys
S=sys.argv[1]
N=1080; k=10
yy,xx=np.mgrid[0:N,0:N]; d=np.clip(np.sqrt((xx-N/2)**2+(yy-N/2)**2)/760,0,1)[...,None]
c0=np.array([0x12,0x26,0x4A]); c1=np.array([0x06,0x0E,0x24])
bg=Image.fromarray((c0*(1-d)+c1*d).astype(np.uint8)).convert('RGBA')
dr=ImageDraw.Draw(bg)
dr.ellipse([(54-31)*k,(54-31)*k,(54+31)*k,(54+31)*k],outline=(0xD4,0xA6,0x3A,255),width=18)
for a0,a1 in ((270,360),(90,180)):
    dr.arc([(54-27)*k,(54-27)*k,(54+27)*k,(54+27)*k],a0,a1,fill=(0x2E,0xC4,0xC6,255),width=14)
fg=Image.open('drawable-nodpi/kreyolia_bird_foreground.png').resize((N,N),Image.LANCZOS)
full=bg.copy(); full.alpha_composite(fg)
crop=full.crop((18*k,18*k,90*k,90*k))
for dpi,s in {'mdpi':48,'hdpi':72,'xhdpi':96,'xxhdpi':144,'xxxhdpi':192}.items():
    os.makedirs(f'mipmap-{dpi}',exist_ok=True)
    ic=crop.resize((s,s),Image.LANCZOS)
    for name,shape in (('ic_launcher','rr'),('ic_launcher_round','el')):
        m=Image.new('L',(s*4,s*4),0); dd=ImageDraw.Draw(m)
        (dd.rounded_rectangle([0,0,s*4-1,s*4-1],radius=s*4*0.18,fill=255) if shape=='rr' else dd.ellipse([0,0,s*4-1,s*4-1],fill=255))
        o=ic.copy(); o.putalpha(m.resize((s,s),Image.LANCZOS)); o.save(f'mipmap-{dpi}/{name}.png',optimize=True)
crop.resize((512,512),Image.LANCZOS).convert('RGB').save('/home/hic/Documents/ARMSX2-master/kreyol-ia/icone-play-512.png')
mono=Image.open('drawable-nodpi/kreyolia_bird_monochrome.png').resize((N,N))
prev=Image.new('RGB',(4*220,220),(235,235,235))
for i,f in enumerate(['mipmap-xxxhdpi/ic_launcher_round.png','mipmap-xxxhdpi/ic_launcher.png','mipmap-mdpi/ic_launcher_round.png']):
    im=Image.open(f); prev.paste(im,(i*220+14,14),im)
mb=Image.new('RGBA',(192,192),(60,70,90,255)); mm=mono.crop((18*k,18*k,90*k,90*k)).resize((192,192),Image.LANCZOS)
mb.paste(Image.new('RGBA',(192,192),(200,220,255,255)),(0,0),mm.split()[3]); prev.paste(mb,(3*220+14,14))
prev.save(S+'/icon_preview.png')
