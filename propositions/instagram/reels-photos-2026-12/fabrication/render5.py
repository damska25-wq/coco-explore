# Reel « 5 balades d'hiver dans le Var » v2 (30/12/2026) : plus court, Coco et le titre dès la 1re image
import subprocess, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30; A='/home/user/coco-explore/src/assets/'
FD=sys.argv[1] if len(sys.argv)>1 else '.'
FR=lambda s: ImageFont.truetype(FD+'/fraunces.ttf',s); KA=lambda s: ImageFont.truetype(FD+'/karla.ttf',s)
TERRA=(190,91,59); CREAM=(255,253,248); GOLD=(226,182,106); GREEN=(27,47,37)
SL=[('coco-lavandou-chemin','1','Le Lavandou','Un chemin à l\'ombre',2.6),
    ('coco-escalet-rochers','2','Ramatuelle','Les rochers de l\'Escalet',1.8),
    ('coco-bonporteau-passerelle','3','Cavalaire','La passerelle de Bonporteau',1.8),
    ('coco-collobrieres-maures','4','Collobrières','La forêt des Maures',1.8),
    ('coco-dramont-rochers-sommet','5','Saint-Raphaël','Le cap Dramont',1.8)]
END=2.8; XF=0.3
def cover(im,w,h,z):
    r=max(w/im.width,h/im.height)*z; im2=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=(im2.width-w)//2; y=(im2.height-h)//2; return im2.crop((x,y,x+w,y+h))
IM=[Image.open(A+f+'.jpg').convert('RGB') for f,*_ in SL]
g=np.zeros((H,W,4),np.uint8); ys=np.linspace(0,1,H)
al=np.clip((ys-0.6)/0.4,0,1)**1.3*230+np.clip((0.34-ys)/0.34,0,1)**1.2*200
g[...,:3]=GREEN; g[...,3]=np.clip(al,0,255)[:,None].astype(np.uint8); GRAD=Image.fromarray(g,'RGBA')
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def ctext(d,y,t,f,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
def slide(i,lt):
    f,n,k,t,dur=SL[i]; z=1.02+0.08*(lt/(dur+XF))
    fr=cover(IM[i],W,H,z).convert('RGBA'); fr.alpha_composite(GRAD); d=ImageDraw.Draw(fr)
    # titre fixe en haut, visible dès la 1re image
    ctext(d,110,'5 balades d\'hiver',FR(104),CREAM)
    ctext(d,232,'avec ton chien dans le Var',FR(70),CREAM)
    # compteur
    for j in range(5):
        x=W/2-5*36/2+j*36; d.ellipse((x+6,350,x+24,368),fill=GOLD if j<=i else (255,253,248,90))
    e=1 if i==0 else ease(lt/0.3)
    lay=Image.new('RGBA',(W,H)); ld=ImageDraw.Draw(lay); a=int(255*e); dy=int((1-e)*40)
    nf=FR(150); ld.text((70,H-470+dy),n,font=nf,fill=GOLD+(a,))
    kf=KA(40); kw=ld.textlength(k.upper(),font=kf)
    ld.rounded_rectangle((190,H-430+dy,190+kw+56,H-362+dy),34,fill=TERRA+(a,)); ld.text((218,H-422+dy),k.upper(),font=kf,fill=CREAM+(a,))
    ld.text((190,H-330+dy),t,font=FR(72),fill=CREAM+(a,))
    ld.text((70,H-170),'cocoexplore.com',font=KA(42),fill=GOLD+(230,))
    fr.alpha_composite(lay); return fr.convert('RGB')
COCO=Image.open(A+'coco-hero.jpg').convert('RGB')
def endf(lt):
    fr=Image.new('RGB',(W,H),GREEN); d=ImageDraw.Draw(fr,'RGBA')
    s=int(520*(0.88+0.12*ease(lt/0.5))); c=cover(COCO,s,s,1.0)
    m=Image.new('L',(s,s),0); ImageDraw.Draw(m).ellipse((0,0,s,s),fill=255)
    cx=(W-s)//2; cy=330+(520-s)//2; d.ellipse((cx-14,cy-14,cx+s+14,cy+s+14),fill=TERRA); fr.paste(c,(cx,cy),m)
    for txt,f,col,y,st in (('Toutes ces balades',FR(96),CREAM,960,.15),('sont sur le site',FR(96),CREAM,1070,.25),
                           ('cocoexplore.com',KA(66),GOLD,1220,.4),('Gratuit, partout en France',KA(44),CREAM,1320,.5)):
        e=ease((lt-st)/0.4); w=d.textlength(txt,font=f); d.text(((W-w)/2,y+int((1-e)*30)),txt,font=f,fill=col+(int(255*e),))
    e=ease((lt-0.7)/0.4); f=KA(52); t='Lien en bio'; w=d.textlength(t,font=f); bw=w+120
    d.rounded_rectangle(((W-bw)/2,1470,(W+bw)/2,1570),50,fill=TERRA+(int(255*e),)); d.text(((W-w)/2,1490),t,font=f,fill=CREAM+(int(255*e),))
    return fr
starts=[]; t=0
for s in SL: starts.append(t); t+=s[4]
ES=t; TOT=t+END
out=sys.argv[2] if len(sys.argv)>2 else 'coco-balades-var-court.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',FD+'/groove.wav',
 '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
for fi in range(int(TOT*FPS)):
    tt=fi/FPS
    if tt>=ES:
        lt=tt-ES; fr=endf(lt)
        if lt<XF: fr=Image.blend(slide(len(SL)-1,tt-starts[-1]),fr,lt/XF)
    else:
        i=max(j for j,s in enumerate(starts) if s<=tt); lt=tt-starts[i]; fr=slide(i,lt)
        if i>0 and lt<XF: fr=Image.blend(slide(i-1,tt-starts[i-1]),fr,lt/XF)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('TOT',TOT)
