import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30; A='/home/user/coco-explore/src/assets/'
FR=lambda s: ImageFont.truetype('fraunces.ttf',s); KA=lambda s: ImageFont.truetype('karla.ttf',s)
TERRA=(190,91,59); CREAM=(255,253,248); GOLD=(226,182,106); GREEN=(27,47,37)
SL=[('coco-cavalaire-washme-regard','Cavalaire-sur-Mer','Jour de bain pour Coco',2.9),
    ('coco-cavalaire-washme-programme','Dogwash','Station Wash.ME en libre-service',2.7),
    ('coco-cavalaire-washme-assise','Et voilà','Toute propre, prête à repartir !',2.7),
    ('coco-dramont-sentier','Saint-Raphaël','Direction le Cap Dramont',2.6),
    ('dramont-vue-baie-agay','Vue du sentier','La baie d\'Agay et l\'Estérel',2.5),
    ('dramont-ile-d-or-sentier','Au large','L\'île d\'Or et sa tour',2.4),
    ('coco-dramont-pattes-dans-l-eau','Plage du Débarquement','Les pattes dans l\'eau',2.6),
    ('coco-dramont-belvedere','Fin de journée','Coucher de soleil au belvédère',2.9)]
END=4.2; XF=0.45
def cover(im,w,h,z):
    r=max(w/im.width,h/im.height)*z; im2=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=(im2.width-w)//2; y=(im2.height-h)//2; return im2.crop((x,y,x+w,y+h))
imgs=[]
for f,k,t,d in SL:
    im=Image.open(A+f+'.jpg').convert('RGB')
    if im.width>im.height:  # paysage : fond flouté + image en largeur
        bg=cover(im,W,H,1).filter(ImageFilter.GaussianBlur(40)); bg=Image.blend(bg,Image.new('RGB',(W,H),GREEN),.35)
        fg=im.resize((W,int(im.height*W/im.width)),Image.LANCZOS); imgs.append(('L',bg,fg))
    else: imgs.append(('P',im,None))
# gradient overlay
g=np.zeros((H,W,4),np.uint8); ys=np.linspace(0,1,H)
alpha=np.clip((ys-0.55)/0.45,0,1)**1.3*235; alpha+=np.clip((0.12-ys)/0.12,0,1)*120
g[...,:3]=GREEN; g[...,3]=alpha[:,None].astype(np.uint8); GRAD=Image.fromarray(g,'RGBA')
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def wrap(txt,font,maxw,d):
    words=txt.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def slide_frame(i,lt):
    kind,a,b=imgs[i]; dur=SL[i][3]; z=1.04+0.07*(lt/(dur+XF))
    if kind=='P': fr=cover(a,W,H,z)
    else:
        fr=a.copy(); fg=b.resize((int(b.width*z),int(b.height*z)),Image.LANCZOS)
        fr.paste(fg,((W-fg.width)//2,(H-fg.height)//2-120))
    fr=fr.convert('RGBA'); fr.alpha_composite(GRAD); d=ImageDraw.Draw(fr)
    # brand
    d.text((70,96),'Coco Explore',font=FR(52),fill=CREAM)
    # progress
    n=len(SL); gw=(W-140-(n-1)*10)/n
    for j in range(n):
        x=70+j*(gw+10); d.rounded_rectangle((x,60,x+gw,68),4,fill=(255,253,248,70))
        p=1 if j<i else (min(lt/dur,1) if j==i else 0)
        if p>0: d.rounded_rectangle((x,60,x+gw*p,68),4,fill=GOLD)
    k,t=SL[i][1],SL[i][2]; e=ease((lt-0.15)/0.5); dy=int((1-e)*60); al=int(255*e)
    kf=KA(38); kw=d.textlength(k.upper(),font=kf)
    tf=FR(92); lines=wrap(t,tf,W-150,d); ty=H-260-len(lines)*104
    lay=Image.new('RGBA',(W,H)); ld=ImageDraw.Draw(lay)
    ld.rounded_rectangle((70,ty-96+dy,70+kw+56,ty-30+dy),33,fill=TERRA+(al,))
    ld.text((98,ty-88+dy),k.upper(),font=kf,fill=CREAM+(al,))
    for m,l in enumerate(lines):
        e2=ease((lt-0.3-0.08*m)/0.5); ld.text((70,ty+m*104+int((1-e2)*50)),l,font=tf,fill=CREAM+(int(255*e2),))
    ld.text((70,H-150),'cocoexplore.com',font=KA(40),fill=GOLD+(al,))
    fr.alpha_composite(lay); return fr.convert('RGB')
COCO=Image.open(A+'coco-dramont-galets-voilier.jpg').convert('RGB')
def end_frame(lt):
    fr=Image.new('RGB',(W,H),GREEN); d=ImageDraw.Draw(fr,'RGBA')
    for cx,cy,r,c in ((250,420,520,TERRA),(880,1500,560,(60,89,67)),(700,300,380,(201,154,74))):
        pass
    s=int(560*(0.85+0.15*ease(lt/0.7))); c=cover(COCO,s,s,1.0)
    m=Image.new('L',(s,s),0); ImageDraw.Draw(m).ellipse((0,0,s,s),fill=255)
    cx=(W-s)//2; cy=360+(560-s)//2
    d.ellipse((cx-16,cy-16,cx+s+16,cy+s+16),fill=TERRA); fr.paste(c,(cx,cy),m)
    items=[('Coco Explore',FR(118),CREAM,1020,0.3),('cocoexplore.com',KA(64),GOLD,1170,0.5),
           ('Plages, balades, hébergements, dogwash…',KA(44),CREAM,1290,0.7),('Gratuit, partout en France',KA(44),CREAM,1350,0.8)]
    for txt,f,col,y,st in items:
        e=ease((lt-st)/0.5); w=d.textlength(txt,font=f); d.text(((W-w)/2,y+int((1-e)*40)),txt,font=f,fill=col+(int(255*e),))
    e=ease((lt-1.1)/0.5); f=KA(52); t='Lien en bio'; w=d.textlength(t,font=f); bw=w+120
    d.rounded_rectangle(((W-bw)/2,1490,(W+bw)/2,1490+100),50,fill=TERRA+(int(255*e),))
    d.text(((W-w)/2,1510),t,font=f,fill=CREAM+(int(255*e),))
    return fr
starts=[]; t=0
for f,k,ti,dd in SL: starts.append(t); t+=dd
endstart=t; TOT=t+END
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','groove.wav',
 '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','coco-bain-dramont.mp4'],stdin=subprocess.PIPE)
for fi in range(int(TOT*FPS)):
    tt=fi/FPS
    if tt>=endstart:
        lt=tt-endstart; fr=end_frame(lt)
        if lt<XF: fr=Image.blend(slide_frame(len(SL)-1,tt-starts[-1]),fr,lt/XF)
    else:
        i=max(j for j,s in enumerate(starts) if s<=tt); lt=tt-starts[i]; fr=slide_frame(i,lt)
        if i>0 and lt<XF: fr=Image.blend(slide_frame(i-1,tt-starts[i-1]),fr,lt/XF)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('TOT',TOT)
