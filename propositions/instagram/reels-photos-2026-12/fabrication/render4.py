import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=1080,1920,30; A='/home/user/coco-explore/src/assets/'
V='/root/.claude/uploads/2276161d-c6d9-5b15-ac0a-425e3ef60bb1/06485c87-IMG_6205.mp4'
FR=lambda s: ImageFont.truetype('fraunces.ttf',s); KA=lambda s: ImageFont.truetype('karla.ttf',s)
TERRA=(190,91,59); CREAM=(255,253,248); GOLD=(226,182,106); GREEN=(27,47,37)
CL=[(0.3,4.6,'Fin d\'après-midi','Jour de jeu pour Coco'),
    (6.0,4.4,'Son jeu préféré','Le bâton, encore et encore !'),
    (11.0,4.4,'Bonheur','Toute contente'),
    (31.6,5.2,'Mission accomplie','Et elle le rapporte')]
END=4.3; XF=0.4
def readclip(s,d):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(d+XF),'-i',V,'-vf',f'scale={W}:{H},fps={FPS}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    a=np.frombuffer(p.stdout,np.uint8); n=len(a)//(W*H*3); return a[:n*W*H*3].reshape(n,H,W,3)
clips=[readclip(s,d) for s,d,k,t in CL]
g=np.zeros((H,W,4),np.uint8); ys=np.linspace(0,1,H)
alpha=np.clip((ys-0.55)/0.45,0,1)**1.3*230+np.clip((0.12-ys)/0.12,0,1)*120
g[...,:3]=GREEN; g[...,3]=alpha[:,None].astype(np.uint8); GRAD=Image.fromarray(g,'RGBA')
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def wrap(txt,font,maxw,d):
    lines=[];cur=''
    for w in txt.split():
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur);cur=w
    lines.append(cur);return lines
def clip_frame(i,lt):
    fr_arr=clips[i]; k=min(int(lt*FPS),len(fr_arr)-1)
    fr=Image.fromarray(fr_arr[k]).convert('RGBA'); fr.alpha_composite(GRAD); d=ImageDraw.Draw(fr)
    d.text((70,96),'Coco Explore',font=FR(52),fill=CREAM)
    n=len(CL); gw=(W-140-(n-1)*10)/n; dur=CL[i][1]
    for j in range(n):
        x=70+j*(gw+10); d.rounded_rectangle((x,60,x+gw,68),4,fill=(255,253,248,70))
        p=1 if j<i else (min(lt/dur,1) if j==i else 0)
        if p>0: d.rounded_rectangle((x,60,x+gw*p,68),4,fill=GOLD)
    k_,t=CL[i][2],CL[i][3]; e=ease((lt-0.15)/0.5); dy=int((1-e)*60); al=int(255*e)
    kf=KA(38); kw=d.textlength(k_.upper(),font=kf); tf=FR(92); lines=wrap(t,tf,W-150,d); ty=H-260-len(lines)*104
    lay=Image.new('RGBA',(W,H)); ld=ImageDraw.Draw(lay)
    ld.rounded_rectangle((70,ty-96+dy,70+kw+56,ty-30+dy),33,fill=TERRA+(al,)); ld.text((98,ty-88+dy),k_.upper(),font=kf,fill=CREAM+(al,))
    for m,l in enumerate(lines):
        e2=ease((lt-0.3-0.08*m)/0.5); ld.text((70,ty+m*104+int((1-e2)*50)),l,font=tf,fill=CREAM+(int(255*e2),))
    ld.text((70,H-150),'cocoexplore.com',font=KA(40),fill=GOLD+(al,))
    fr.alpha_composite(lay); return fr.convert('RGB')
def cover(im,w,h):
    r=max(w/im.width,h/im.height); im2=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
    x=(im2.width-w)//2;y=(im2.height-h)//2;return im2.crop((x,y,x+w,y+h))
COCO=Image.fromarray(clips[2][int(1.6*FPS)])
def end_frame(lt):
    fr=Image.new('RGB',(W,H),GREEN); d=ImageDraw.Draw(fr,'RGBA')
    s=int(560*(0.85+0.15*ease(lt/0.7))); c=cover(COCO.crop((0,300,1080,1380)),s,s)
    m=Image.new('L',(s,s),0); ImageDraw.Draw(m).ellipse((0,0,s,s),fill=255); cx=(W-s)//2; cy=360+(560-s)//2
    d.ellipse((cx-16,cy-16,cx+s+16,cy+s+16),fill=TERRA); fr.paste(c,(cx,cy),m)
    for txt,f,col,y,st in (('Coco Explore',FR(118),CREAM,1020,.3),('cocoexplore.com',KA(64),GOLD,1170,.5),
        ('147 parcs canins et zones de liberté',KA(44),CREAM,1290,.7),('et des balades partout en France',KA(44),CREAM,1350,.8)):
        e=ease((lt-st)/0.5); w=d.textlength(txt,font=f); d.text(((W-w)/2,y+int((1-e)*40)),txt,font=f,fill=col+(int(255*e),))
    e=ease((lt-1.1)/0.5); f=KA(52); t='Lien en bio'; w=d.textlength(t,font=f); bw=w+120
    d.rounded_rectangle(((W-bw)/2,1490,(W+bw)/2,1590),50,fill=TERRA+(int(255*e),)); d.text(((W-w)/2,1510),t,font=f,fill=CREAM+(int(255*e),))
    return fr
SF=[f'site/f{i:04d}.jpg' for i in range(40,140)]
SDUR=6.7
def site_frame(lt):
    fr=Image.new('RGB',(W,H),GREEN).convert('RGBA'); d=ImageDraw.Draw(fr)
    d.text((70,96),'Coco Explore',font=FR(52),fill=CREAM)
    e=ease((lt-0.1)/0.5); al=int(255*e); dy=int((1-e)*50)
    k='Sur Coco Explore'; kf=KA(38); kw=d.textlength(k.upper(),font=kf)
    lay=Image.new('RGBA',(W,H)); ld=ImageDraw.Draw(lay)
    ld.rounded_rectangle((70,190+dy,70+kw+56,256+dy),33,fill=TERRA+(al,)); ld.text((98,198+dy),k.upper(),font=kf,fill=CREAM+(al,))
    for m,l in enumerate(['Trouve où le laisser','courir près de chez toi']):
        e2=ease((lt-0.25-0.08*m)/0.5); ld.text((70,290+m*92+int((1-e2)*40)),l,font=FR(80),fill=CREAM+(int(255*e2),))
    fr.alpha_composite(lay)
    idx=min(int(lt*FPS/2),len(SF)-1); scr=Image.open(SF[idx]).convert('RGB')
    pw=600; ph=int(scr.height*pw/scr.width); ph=min(ph,1240); scr=scr.resize((pw,int(scr.height*pw/scr.width)),Image.LANCZOS).crop((0,0,pw,ph))
    ep=ease((lt-0.2)/0.6); px=(W-pw)//2; py=560+int((1-ep)*120)
    d=ImageDraw.Draw(fr); d.rounded_rectangle((px-18,py-18,px+pw+18,py+ph+18),60,fill=(14,24,19))
    m=Image.new('L',(pw,ph),0); ImageDraw.Draw(m).rounded_rectangle((0,0,pw,ph),46,fill=255); fr.paste(scr,(px,py),m)
    d.text((70,H-110),'Bouton « Me localiser » : les plus proches de toi',font=KA(36),fill=GOLD)
    return fr.convert('RGB')
starts=[];t=0
for c in CL: starts.append(t); t+=c[1]
ss=t; es=t+SDUR; TOT=es+END
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','groove3.wav','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','coco-jour-de-jeu.mp4'],stdin=subprocess.PIPE)
for fi in range(int(TOT*FPS)):
    tt=fi/FPS
    if tt>=es:
        lt=tt-es; fr=end_frame(lt)
        if lt<XF: fr=Image.blend(site_frame(tt-ss),fr,lt/XF)
    elif tt>=ss:
        lt=tt-ss; fr=site_frame(lt)
        if lt<XF: fr=Image.blend(clip_frame(len(CL)-1,tt-starts[-1]),fr,lt/XF)
    else:
        i=max(j for j,s in enumerate(starts) if s<=tt); lt=tt-starts[i]; fr=clip_frame(i,lt)
        if i>0 and lt<XF: fr=Image.blend(clip_frame(i-1,tt-starts[i-1]),fr,lt/XF)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('TOT',TOT)
