from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
W,H=1200,630
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def font(p,s):
    try: return ImageFont.truetype(p,s)
    except Exception: return ImageFont.load_default()
img=Image.new('RGB',(W,H),(8,1,29))
glow=Image.new('RGB',(W,H),(0,0,0)); gd=ImageDraw.Draw(glow)
def orb(cx,cy,r,col):
    for i in range(r,0,-4):
        a=(r-i)/r; gd.ellipse([cx-i,cy-i,cx+i,cy+i],fill=tuple(int(v*(1-a*0.85)) for v in col))
orb(150,-40,430,(124,58,237)); orb(1080,180,400,(236,72,153)); orb(700,700,420,(14,165,233))
glow=glow.filter(ImageFilter.GaussianBlur(70)); img=Image.blend(img,glow,0.85)
d=ImageDraw.Draw(img)
f_logo=font(B,86); f_tag=font(B,54); f_sub=font(R,30); f_chip=font(B,26); f_badge=font(B,34)
d.text((80,92),'Digi',font=f_logo,fill=(251,191,36))
d.text((80+d.textlength('Digi',font=f_logo),92),'Das',font=f_logo,fill=(34,211,238))
d.text((80,220),'34 digital products',font=f_tag,fill=(243,240,255))
d.text((80,286),'6 free video courses',font=f_tag,fill=(163,230,53))
d.text((80,372),'AI - Creator - Money - Mind  |  ebooks in Hinglish',font=f_sub,fill=(200,190,235))
x=80
for text,col in [('from Rs 49',(251,191,36)),('UPI checkout',(34,211,238)),('Instant download',(163,230,53))]:
    tw=d.textlength(text,font=f_chip)
    d.rounded_rectangle([x,455,x+tw+44,510],radius=27,outline=col,width=3)
    d.text((x+22,468),text,font=f_chip,fill=col); x+=tw+66
d.rounded_rectangle([930,88,1120,214],radius=26,fill=(124,58,237))
d.text((965,108),'MEGA',font=f_badge,fill=(255,255,255))
d.text((958,148),'BUNDLE',font=f_badge,fill=(255,255,255))
d.text((1006,176),'Rs 499',font=font(B,24),fill=(251,191,36))
d.text((80,556),'aakashpro50.github.io/digidas',font=font(R,26),fill=(160,150,200))
img.save('og-image.png',optimize=True)
for size,name in ((512,'favicon-512.png'),(64,'favicon.png'),(180,'apple-touch-icon.png')):
    ic=Image.new('RGBA',(size,size),(0,0,0,0)); dd=ImageDraw.Draw(ic)
    dd.rounded_rectangle([0,0,size-1,size-1],radius=int(size*0.22),fill=(8,1,29))
    fb=font(B,int(size*0.62)); t='D'; tw=dd.textlength(t,font=fb); asc,desc=fb.getmetrics()
    dd.text(((size-tw)/2,(size-(asc+desc))/2+size*0.02),t,font=fb,fill=(163,230,53)); ic.save(name)
print('done', os.path.getsize('og-image.png'))
