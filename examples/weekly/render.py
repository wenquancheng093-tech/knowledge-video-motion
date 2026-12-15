"""Editable 16:9 examples. python3 render.py TH-034 out.mp4 [--gif out.gif]
Requires Pillow and ffmpeg. Set MOTION_FONT and MOTION_BOLD for custom CJK fonts.
All times are in seconds. Illustration and synthetic waveform are stand-ins.
"""
import argparse, math, os, subprocess
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageColor

FPS, SEC = 25, 4
W,H = 960,540
INK, PAPER, BLUE, CORAL = '#17223a','#fffdf8','#3057e8','#ea5037'
import os
def default_font():
    candidates=[os.environ.get("MOTION_FONT"), "/System/Library/Fonts/Hiragino Sans GB.ttc",
                "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
                "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc", "C:/Windows/Fonts/msyh.ttc"]
    return next((f for f in candidates if f and Path(f).is_file()), "NotoSansCJK-Regular.ttc")
FONT = default_font()
BOLD = os.getenv('MOTION_BOLD',FONT)
TAGS = ['录音','转写','分段','粗剪','降噪','校对','配图','花字','配乐','调色','审片','导出']
LINES = ['先保留原声，听完一整句。','根据语义，标出句子的停顿。','删掉口头禅，保留自然换气。','合并片段，再听一遍衔接。']
# Each tuple holds a transcript fragment, a relative width and a removal flag.
WORDS = [('今天',126,False),('嗯',72,True),('我们',110,False),('就是',104,True),('来讲',112,False),('自动剪辑',198,False)]

def clamp(x): return min(1,max(0,x))
def ease(t,a,b):
    p=clamp((t-a)/(b-a))
    return p*p*(3-2*p)
def mix(a,b,k):return a+(b-a)*k
def color(a,b,p):return tuple(round(mix(x,y,p)) for x,y in zip(ImageColor.getrgb(a),ImageColor.getrgb(b)))
def size(w,h):return max(1,round(w)),max(1,round(h))
def new(bg):return Image.new('RGB',(W,H),bg)
def box(im,coords,fill,r=12,line=None,w=1):
    ImageDraw.Draw(im).rounded_rectangle(tuple(round(x) for x in coords),r,fill,outline=line,width=w)
def line(im,pts,ink,width=2):ImageDraw.Draw(im).line(pts,ink,width,joint='curve')
@lru_cache(None)
def font(n,bold):
    return ImageFont.truetype(BOLD if bold else FONT,n,index=2 if bold and BOLD.endswith('Hiragino Sans GB.ttc') else 0)
def txt(im,x,y,s,n=28,ink=INK,anchor='mm',b=True):
    ImageDraw.Draw(im).text((round(x),round(y)),s,fill=ink,font=font(round(n),b),anchor=anchor)
def paste(im,obj,x,y,w,h):
    obj=obj.resize(size(w,h),Image.Resampling.LANCZOS)
    im.paste(obj,(round(x-obj.width/2),round(y-obj.height/2)))
def dot(im,x,y,r,c):ImageDraw.Draw(im).ellipse((x-r,y-r,x+r,y+r),fill=c)

@lru_cache(None)
def poster(i):
    sky,sun,rock,sea,land=[('#f6b296','#ffe596','#5463b4','#334f9c','#192959'),
        ('#d8e9fb','#f47843','#809fd6','#5577a5','#132343'),
        ('#f6ce69','#fff8db','#bf6448','#9e423a','#542333'),
        ('#dfd5f8','#f8efe4','#9288ca','#67518e','#30244a')][i%4]
    im=new(sky)
    d=ImageDraw.Draw(im)
    X=640 if i%2==0 else 310
    dot(im,X,207,107,sun)
    d.polygon([(0,230),(140,125),(220,184),(270,162),(500,289),(655,238),(744,245),(960,133),(960,360),(0,360)],rock)
    d.rectangle((0,310,960,540),sea)
    for j in range(20):
        x=X+33*math.sin(j*3.1)
        a=64-(j%5)*7
        d.line([(x-a,320+j*7),(x+a,320+j*7)],sun,3)
    d.polygon([(0,296),(140,350),(270,378),(403,450),(565,484),(780,415),(960,324),(960,540),(0,540)],land)
    txt(im,62,66,['日落之前','北方来信','风的方向','山间来客'][i%4],46,land,'lm')
    return im

def gallery(t):
    im=new('#101424')
    # A pinhole projection. Each panel keeps its own depth until it exits frame.
    u=clamp((t-.2)/2.95)
    z=5.35*(1-(1-u**1.75)**1.8)
    target=960/(6.35-z)
    paste(im,poster(0),480,270,target,target*9/16)
    for j in reversed(range(5)):
        for side in (-1,1):
            depth=1.04+j*.97-z+side*.064
            if depth<.40:continue
            x=480+side*405/depth
            y=270+(1 if (j+side//2)%2 else -1)*133/depth
            w=368/depth
            if abs(x-480)>490+w/2:continue
            obj=poster(1+(j+(1 if side>0 else 0))%3)
            if depth<.87:obj=obj.filter(ImageFilter.GaussianBlur((.87-depth)*13))
            paste(im,obj,x,y,w,w*9/16)
    return im

def slot(t):
    im=new('#0c1326')
    cyan='#62ebd8'
    for y in range(14,H,32):
        for x in range(16,W,32):dot(im,x,y,1,'#26334a')
    p=ease(t,.38,1.44)
    y=257-190*(1-p)+5*math.sin(math.pi*ease(t,1.44,1.70))
    r=ease(t,1.43,2.38)
    box(im,(244,179,716,341),'#111f39',26,color('#41516e',cyan,r),2)
    for i in range(12):
        x=267+36*i
        c=color('#324464',cyan,ease(t,1.44+.074*i,1.54+.074*i))
        for yy in [198,316]:box(im,(x,yy,x+28,yy+6),c,3)
    box(im,(280,y-45,680,y+45),'#20355b',16,color('#536786',cyan,r),2)
    for j,h in enumerate([14,31,47,21,32,14]):
        x=317+j*9
        box(im,(x,y-h/2,x+5,y+h/2),cyan,2)
    txt(im,401,y,'语音转写',35,'white','lm')
    k=ease(t,2.34,2.72)
    if k>0:
        dot(im,626,y,18*k,cyan)
        if k>.7:line(im,[(617,y),(624,y+7),(636,y-7)],INK,4)
        txt(im,480,399+14*(1-k),'已启用',26,color('#0c1326',cyan,k))
    return im

def excerpt(t):
    im=new('#deded8')
    box(im,(160,38,800,502),PAPER,6)
    txt(im,217,107,'口播精剪清单',37,INK,'lm')
    line(im,[(217,153),(744,153)],'#cfcec6')
    for i,s in enumerate(LINES):
        y=210+i*67
        txt(im,217,y,'%02d'%(i+1),18,'#908b80','lm')
        if i!=2:txt(im,280,y,s,26,INK,'lm',False)
    p=ease(t,.54,1.20)-ease(t,3.25,3.86)
    if p:im=Image.blend(im,new('#0d1427'),.68*p)
    cx,cy=mix(496,480,p),mix(344,255,p)
    n=round(mix(26,43,p))
    w,h=round(mix(461,734,p)),round(mix(54,122,p))
    box(im,(cx-w/2,cy-h/2,cx+w/2,cy+h/2),PAPER,round(6+9*p),color(PAPER,'#f7ab56',p),3)
    x=mix(280,480-len(LINES[2])*43/2,p)
    k=ease(t,1.26,1.91)-ease(t,3.04,3.22)
    if k>0:box(im,(x+6*n,cy+10,x+(6+6*k)*n,cy+23),'#ffd478',2)
    txt(im,x,cy,LINES[2],n,INK,'lm',False)
    return im

def tags(t):
    im=new('#17162b')
    p=ease(t,0,.55)
    n=round(86+45*p)
    txt(im,480,233,str(len(TAGS)),n,'#ffbf7d')
    txt(im,480,335,'个步骤',29,PAPER)
    for i,s in enumerate(TAGS):
        a=2*math.pi*i/len(TAGS)-math.pi/2
        p=ease(t,.4+.105*i,.88+.105*i)-ease(t,3.32+.018*i,3.76+.018*i)
        if p<=0:continue
        x=480+355*math.cos(a)*(.6+.4*p)
        y=270+197*math.sin(a)*(.6+.4*p)
        c=color('#17162b','#ad9efb' if i%3==0 else '#393458',p)
        box(im,(x-56,y-24,x+56,y+24),c,23)
        txt(im,x,y,s,23,color('#17162b',INK if i%3==0 else PAPER,p))
    return im

@lru_cache(None)
def plane(i):
    a=Image.new('RGBA',(560,260),(0,0,0,0))
    d=ImageDraw.Draw(a)
    if i==0:
        box(a,(2,2,557,257),'#2455ce',22,'#8bbaff',3)
        for x in range(42,545,28):
            for y in range(32,249,28):dot(a,x,y,2,'#7699ff')
    if i==1:
        # A lens with an aperture, drawn on an independent transparent layer.
        for r,c in [(96,'#ffcb83'),(74,INK),(61,'#455d86'),(44,'#0b1537')]:dot(a,157,130,r,c)
        dot(a,177,105,11,'#fff1df')
        d.arc((121,94,193,166),80,156,'#7487d8',6)
    if i==2:
        txt(a,391,109,'随身镜头',50,'white')
        line(a,[(293,165),(485,165)],'#ffcb83',8)
    return a

def layers(t):
    im=new('#0e182b').convert('RGBA')
    p=ease(t,.38,1.48)-ease(t,3.03,3.86)
    for i in range(3):
        panel=plane(i).copy()
        c=['#8db5ff','#ffcc83','#fffdf7'][i]
        k=ease(t,.84+.36*i,1.30+.36*i)-ease(t,2.91,3.21)
        if i:
            glass=Image.new('RGBA',panel.size,(0,0,0,0))
            box(glass,(2,2,557,257),(146,189,248,round(32*p)),20,(*ImageColor.getrgb(c),round(216*p)),3)
            glass.alpha_composite(panel)
            panel=glass
        # Project the three real layers about a common centre with parallel axes.
        a,b,c1,d=1-.16*p,.43*p,-.16*p,1-.56*p
        cx,cy=480-115*p,270+146*p*(1-i)
        det=a*d-b*c1
        inv=(d/det,-b/det,280-(d*cx-b*cy)/det,-c1/det,a/det,130+(c1*cx-a*cy)/det)
        im=Image.alpha_composite(im,panel.transform((W,H),Image.Transform.AFFINE,inv,Image.Resampling.BICUBIC))
        if k:
            x,y=cx+278*a+70*b,cy+278*c1+70*d
            col=color('#0e182b',c,k)
            dot(im,x,y,4,col)
            line(im,[(x,y),(mix(x,710,k),y)],col,2)
            if k>.64:txt(im,735,y,['背景底图','商品主体','标题文字'][i],31,color('#0e182b',c,(k-.64)/.36),'lm')
    return im.convert('RGB')

def timeline(t):
    im=new('#0e1019')
    p=ease(t,.4,1.35)-ease(t,2.97,3.86)
    # The monitor and all interface elements share one camera move.
    scale=mix(960/464,1,p)
    cx,cy=480,mix(270,158,p)
    def pt(x,y):return (cx+(x-480)*scale,cy+(y-158)*scale)
    def panel(x,y,w,h,col,r=6):
        box(im,(*pt(x,y),*pt(x+w,y+h)),col,round(r*scale))
    panel(16,16,206,286,'#1d2130')
    panel(738,16,206,286,'#1d2130')
    for i in range(3):
        paste(im,poster(i+1),*pt(119,79+i*82),133*scale,75*scale)
        panel(764,84+i*74,150,5,'#464c64',2)
        panel(764,84+i*74,45+24*i,5,'#869af8',2)
        dot(im,*pt(809+24*i,86+i*74),6*scale,'#c9d2ff')
    panel(16,318,928,205,'#1d2130')
    for x in range(42,922,20):line(im,[pt(x,337),pt(x,345 if x%100==42 else 341)],'#878ca4',2)
    for i in range(3):
        k=ease(t,.78+.16*i,1.4+.16*i)
        if k>.02:panel(45,358+48*i,861*k,39,['#474176','#234d93','#942f57'][i])
    for i in range(3):
        k=ease(t,1.44+.26*i,1.72+.26*i)
        if k:
            x=236+227*i
            ImageDraw.Draw(im).polygon([pt(x+dx*k,377+dy*k) for dx,dy in [(0,-11),(11,0),(0,11),(-11,0)]],'#ffcf81')
    for j in range(133):
        x=54+j*6.4
        a=(4+9*abs(math.sin(j*2.25)*math.cos(j*.23)))*ease(t,1.36+j*.003,1.8+j*.003)
        if a:line(im,[pt(x,473-a),pt(x,473+a)],'#ffb4d8',3)
    x=205+520*ease(t,1.29,2.98)
    line(im,[pt(x,331),pt(x,503)],'white',2)
    dot(im,*pt(x,335),5,'white')
    paste(im,poster(0),cx,cy,464*scale,261*scale)
    return im

def ripple(t):
    im=new('#f2efe9')
    p=ease(t,1.75,2.61)
    k=ease(t,.50,1.03)
    box(im,(52,109,908,431),PAPER,24)
    x=480-sum(w*(1-p if cut else 1) for _,w,cut in WORDS)/2
    line(im,[(96,266),(864,266)],'#e2e1df')
    for i,(s,w,cut) in enumerate(WORDS):
        width=w*(1-p if cut else 1)
        c=color(INK,CORAL,k) if cut else color(INK,BLUE,p)
        center=x+width/2
        if cut and width>2:
            box(im,(x,166,x+width,235),color(PAPER,'#ffe0d5',k*(1-p)),8)
        if not cut or p<.62:
            txt(im,center,201,s,37 if not cut else max(1,37*(1-p)),c)
        for j in range(3,w-2,6):
            q=x+j*(1-p if cut else 1)
            a=(9+32*abs(math.sin(.19*j+i)*math.cos(.064*j-i)))*(1-p if cut else 1)
            if a>1:line(im,[(q,337-a),(q,337+a)],c,3)
        x+=width
    if t>2.66:
        kept=sum(w for _,w,cut in WORDS if not cut)
        a=480+kept*(ease(t,2.66,3.87)-.5)
        line(im,[(a,281),(a,391)],'#ff9f34',3)
        dot(im,a,281,5,'#ff9f34')
    return im

SCENES={'TH-%03d'%i:f for i,f in enumerate([gallery,slot,excerpt,tags,layers,timeline,ripple],30)}

def render(name,out,gif=None):
    out.parent.mkdir(parents=True,exist_ok=True)
    with subprocess.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-vcodec','libx264','-pix_fmt','yuv420p','-crf','16','-threads','3','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as proc:
        for j in range(round(SEC*FPS)):
            proc.stdin.write(SCENES[name](j/FPS).tobytes())
        proc.stdin.close()
        if proc.wait():raise RuntimeError(name)
    if gif:
        gif.parent.mkdir(parents=True,exist_ok=True)
        subprocess.run(['ffmpeg','-v','error','-n','-i',str(out),'-vf','fps=10,scale=352:198:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer','-loop','0',str(gif)],check=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('id',choices=SCENES)
    parser.add_argument('output',type=Path)
    parser.add_argument('--gif',type=Path)
    args=parser.parse_args()
    render(args.id,args.output,args.gif)
