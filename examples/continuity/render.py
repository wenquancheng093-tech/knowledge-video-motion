"""Offline editable motion studies. Python 3 + Pillow + FFmpeg and a Chinese font.
python3 render.py TH-046 my-cut.mp4 --gif my-cut.gif
Choose a fresh output path. Timings in seconds on a 960 x 540 design grid.
"""
import math, os, argparse, subprocess, tempfile, wave
from array import array
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageColor
FPS, SECONDS, S = 25, 4, 2
W,H = 960,540
INK='#191c26'
PAPER='#f5f1e8'
RED='#c54425'
NAVY='#132138'
GOLD='#ffd18a'
fontfile=next((s for s in [os.environ.get('MOTION_FONT'),'/System/Library/Fonts/Hiragino Sans GB.ttc','C:/Windows/Fonts/msyh.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'] if s and Path(s).exists()),'NotoSansCJK-Regular.ttc')
@lru_cache(None)
def fnt(n,bold):
    return ImageFont.truetype(fontfile,n*S,index=2 if bold and fontfile.endswith('Hiragino Sans GB.ttc') else 0)
def mix(a,b,p):return a+(b-a)*p
def col(a,b,p):
    return tuple(round(mix(x,y,p)) for x,y in zip(ImageColor.getrgb(a),ImageColor.getrgb(b)))
def raw(t,start,dt):return min(1,max(0,(t-start)/dt))
def phase(t,start,dt):
    u=raw(t,start,dt)
    return u*u*(3-2*u)
def pts(*values):return tuple(round(x*S) for x in values)
def paint(color):
    global im,d
    im=Image.new('RGB',(W*S,H*S),color)
    d=ImageDraw.Draw(im)
def box(x,y,w,h,r,color,edge=None,weight=1):
    d.rounded_rectangle(pts(x,y,x+w,y+h),radius=round(r*S),fill=color,outline=edge,width=round(weight*S))
def dot(x,y,r,color,edge=None,weight=1):
    d.ellipse(pts(x-r,y-r,x+r,y+r),fill=color,outline=edge,width=round(weight*S))
def line(points,color,w=2):
    d.line([pts(*p) for p in points],fill=color,width=max(1,round(w*S)),joint='curve')
def poly(points,color):
    d.polygon([pts(*p) for p in points],fill=color)
def txt(x,y,s,n,color=INK,anchor='mm',b=True):
    d.text(pts(x,y),s,font=fnt(max(1,round(n)),b),fill=color,anchor=anchor)
def wash(y,h,c1,c2):
    for j in range(round(h)):
        line([(0,y+j),(W,y+j)],col(c1,c2,j/h),1.2)
def ridge(y,freq,amp,off,color):
    poly([(x,y+amp*math.sin(x/freq+off)+.3*amp*math.cos(x/34)) for x in range(-3,970,3)]+[(W,H),(0,H)],color)
# Three original subjects share one contour. Only the inner texture moves.
def match(t):
    i=0 if t<1.28 else (1 if t<2.52 else 2)
    x,y,r=665,270,182
    if i==0:
        paint('#e5b663')
        dot(x+7,y+10,r,'#bf904d');dot(x,y,r,'#242024')
        for j in range(62,180,5):dot(x,y,j,None,'#49423e',.8)
        for j in (0,180):
            a=30+t*44+j
            d.arc(pts(x-147,y-147,x+147,y+147),a,a+32,fill='#393438',width=S*52)
        dot(x,y,58,'#d6472a');dot(x,y,7,'#f5dfbd')
        line([(x,y),(x+33*math.cos(t*3),y+33*math.sin(t*3))],PAPER,2)
        ink=INK
    elif i==1:
        paint('#ad482e')
        dot(x+10,y+13,r,'#903825')
        box(x+144,y-37,108,79,37,'#f9e7c9')
        box(x+159,y-16,72,37,18,'#ad482e')
        dot(x,y,r,'#fff2de');dot(x,y,166,'#dbb690')
        dot(x,y,161,'#67351e');dot(x,y,144,'#462214')
        for j in range(1,8):
            a=80+j*16+30*math.sin(t*2)
            d.arc(pts(x-j*17,y-j*17,x+j*17,y+j*17),a,a+140,fill='#a76740',width=5*S)
        for j in range(23):
            a=math.pi*2*j/23
            dot(x+153*math.cos(a),y+153*math.sin(a),1+j%4,'#daad77')
        ink=PAPER
    else:
        paint('#f3b172');wash(0,450,'#a53a3d','#ffc56f')
        dot(x,y,r,'#ffebad')
        ridge(463,98,16,t*.06,'#ad4a44')
        ridge(495,80,23,1+t*.13,'#51283a')
        for j in range(3):
            u=510+j*48+(t-2.52)*26;v=260-j*25+7*math.sin(4*t+j)
            line([(u-9,v-6),(u,v),(u+10,v-5)],'#57222e',2.4)
        ink='#3d2128'
    txt(82,207,('08:00','13:00','18:00')[i],26,ink,'lm',False)
    txt(78,277,('听张唱片','喝杯咖啡','等场日落')[i],61,ink,'lm')
    line([(82,345),(315,345)],ink,1)
    for j in range(3):dot(90+26*j,379,6,ink if i==j else None,ink,1)
def scene(x,y,w,h,u):
    # A stylized dawn. Every frame corresponds to one position of the sun.
    box(x,y,w,h,0,'#ffcea4')
    dot(x+w*.58,y+h*(.76-.52*u),h*.164,'#fb5e34')
    for j in range(2):
        a=y+h*(.66+j*.16)
        poly([(x+w*i/40,a+h*(.068*math.sin(i*.18+j+u*.15)+.029*math.cos(i*.35)) )for i in range(41)]+[(x+w,y+h),(x,y+h)],['#946482','#393157'][j])
    line([(x+w*.16,y+h*.3),(x+w*.29,y+h*.3)],'#ffefce',max(1,h*.013))
    line([(x+w*.20,y+h*.25),(x+w*.25,y+h*.25)],'#ffefce',max(1,h*.009))
def morph(t):
    paint('#f1f0eb')
    a=phase(t,.62,.45);b=phase(t,1.98,.54)
    w=178+a*366;h=76+262*b;y=(540-h)/2;x=(960-w)/2
    box(x+3,y+8,w,h,38-16*b,'#dddcd5')
    box(x,y,w,h,38-16*b,col(RED,'#ffffff',a))
    if a<.5:txt(480,270,'查找',29,'#ffffff')
    elif b<.55:
        dot(x+45,y+34,12,None,RED,3)
        line([(x+54,y+43),(x+64,y+53)],RED,3)
        text='山间日出'[:int(raw(t,1.1,.44)*4)]
        txt(x+90,y+36,text,27,INK,'lm')
        if t<1.7:line([(x+92+len(text)*27,y+22),(x+92+len(text)*27,y+52)],RED,2)
    else:
        scene(x+14,y+14,w-28,h-95,phase(t,2.44,1))
        txt(x+26,y+h-42,'山间日出',30,INK,'lm')
        txt(x+w-30,y+h-42,'收藏',21,RED,'rm')
        dot(x+w-97,y+h-41,8,RED)
def flipbook(t):
    paint('#202535')
    u=phase(t,.34,1.05);v=phase(t,1.91,.83)
    w=368+232*v;h=w*9/16
    spread=u*(1-v)
    x=480-w/2-149*spread;y=270-h/2+39*spread
    last=round(8*u)
    for i in range(last,-1,-1):
        a=x+i*37.25*spread;b=y-i*9.75*spread
        box(a-7,b-7,w+14,h+14,6,'#fff8ed','#202535',1.5)
        scene(a,b,w,h,(u*(1-v)*.88+round(8*phase(t,2.69,1.0))/8) if i==0 else i/8)
    if v<.5:
        txt(480,54,str(1+last)+' 帧',29,'#f1d8ac')
    else:
        for i in range(9):
            box(307+i*39,484,31,6,3,GOLD if i<=round(8*phase(t,2.69,1.0)) else '#42485c')
SOUNDS=(.18,1.02)
def instrument(j,t):
    if t<0 or t>=.76:return 0.
    a=2*math.pi*t
    ring=math.sin(a*622)+.32*math.sin(a*1244)+.10*math.sin(a*1702)
    bed=.3*math.sin(a*182)+.15*math.sin(a*241) if j==0 else 0
    env=min(1,t/.012,(.76-t)/.052)
    return env*(ring*math.exp(-4.9*t)+bed)
def make_audio(out):
    sr=48000
    values=array('h',(round(11800*sum(instrument(j,k/sr-s) for j,s in enumerate(SOUNDS))) for k in range(SECONDS*sr)))
    with wave.open(str(out),'wb') as wf:
        wf.setparams((1,2,sr,0,'NONE','not compressed'))
        wf.writeframes(values.tobytes())
def blind(t):
    paint('#171724')
    u=phase(t,1.82,.48);v=phase(t,2.42,.54)
    txt(480,83,'哪一段有背景声？',39,'#faf6ed')
    for j,(x,c) in enumerate(((273,'#ffbd72'),(687,'#a4b7fb'))):
        pulse=phase(t,SOUNDS[j],.76)
        box(x-190,152,380,249,24,'#232333',c if 0<pulse<1 else '#434056',1.6)
        txt(x,212,'AB'[j],31,c)
        for i in range(54):
            h=1.5+26*max(abs(instrument(j,(i+r/30)*.76/54)) for r in range(30))
            xx=x-159+i*6
            line([(xx,282-h),(xx,282+h)],c if i/54<pulse else '#4b4b62',3)
        txt(x,354,('有背景声','只有铃声')[j] if v>.5 else '？',26,col('#ffffff','#232333',1-abs(2*v-1)))
        if j==0 and v>.5:
            box(x-190,152,380,249,24,None,col('#434056',c,u),2.5)
    if v==1:txt(480,464,'再听一遍铃声的尾音',26,'#ebe6d8')
def slides(t):
    paint('#101625')
    a=phase(t,.49,.59);b=phase(t,1.56,.78);p=raw(t,2.46,1.32)
    txt(74,69,'山里的一天',37,PAPER,'lm')
    txt(887,69,('日出','山风','暮色')[min(2,int(p*3))] if b==1 else '风光短片',22,GOLD,'rm')
    for i in (2,0,1):
        k=phase(t,1.47+i*.14,.54)
        w=mix(390,250,a);h=w*9/16
        x=480+(i-1)*276*a-w/2;y=228-h/2
        box(x-6,y-6,w+12,h+12,9,'#fcf6ea')
        if i==0:scene(x,y,w,h,.84)
        if i==1:
            box(x,y,w,h,0,'#a4cfd1')
            for j in range(4):
                base=y+h;lo=x+w*j*.25
                poly([(lo,base),(lo+w*.125,y+h*(.12+.26*(j%2))),(lo+w*.25,base)],'#254357')
            dot(x+w*.74,y+h*.2,h*.12,'#fff6cb')
        if i==2:
            box(x,y,w,h,0,'#555185')
            dot(x+w*.69,y+h*.36,h*.21,'#fdd184')
            box(x,y+h*.56,w,h*.44,0,'#30344e')
            for j in range(5):line([(x+w*.63+j%2*9,y+h*.59+j*9),(x+w*.76-j*2,y+h*.59+j*9)],'#edb477',2)
        if a==1:txt(480+(i-1)*276,337,['日出','山风','暮色'][i],21,'#eeeae3')
        left=74+i*274
        box(left,391,264,58,8,'#202c3d','#43556a')
        if k>0:
            top=391-32*(1-k)
            box(left,top,264,58,8,['#ffbe86','#a6d6cc','#aea7ec'][i])
            for z in range(4):line([(left+22+z*10,top+18),(left+22+z*10,top+40)],NAVY,3)
            txt(left+232,top+27,'0'+str(i+1),21,NAVY,'rm')
    if t>2.45:
        x=74+p*811;line([(x,369),(x,468)],'#f9f7f2',3);poly([(x-8,366),(x+8,366),(x,376)],PAPER)
    for z in range(121):
        x=75+z*6.75
        line([(x,485),(x,485+abs(math.sin(z*1.2)*math.sin(z/6))*18)],'#93a5ba',3)

def carousel(t):
    paint('#f4eee4')
    txt(480,72,'周末去哪里',36,'#29263e')
    p=phase(t,.88,.49)+phase(t,2.17,.49)
    def place(i):
        q=(i-p+1.5)%3-1.5
        return (480+math.sin(q*2*math.pi/3)*343, (1+math.cos(q*2*math.pi/3))/2)
    for i in sorted(range(3),key=lambda i:place(i)[1]):
        mid,h=place(i);sc=.66+.34*h
        w=294*sc;y=300-169*sc
        x=mid-w*.5;bg=['#f8b68a','#93bfdb','#454272'][i]
        box(x+5,y+7,w,338*sc,15,'#ddd5cb')
        box(x,y,w,338*sc,15,bg)
        ink=INK if i<2 else PAPER
        txt(mid,y+66*sc,['看日出','去听海','等星星'][i],39*sc,ink)
        dot(mid,300,51*sc,['#ee4f2d','#ffebaf','#faf1a3'][i])
        if i==2:dot(mid+22*sc,287,41*sc,bg)
        for j in range(3):
            base=300+(29+j*15)*sc
            line([(mid+(k-40)*sc*2.7,base+sc*9*math.sin(k/9+t*3+j*.6)) for k in range(81)],ink,2.3)
        txt(mid,300+125*sc,['05:40','14:00','20:30'][i],18*sc,ink)
    for i in range(3):dot(456+24*i,506,5,'#c84630' if round(p)==i else '#c8beb0')
def focus(t):
    global im,d
    paint('#dec6a6')
    # Desktop with a speaker, its outline remains fixed while the focal plane changes.
    wash(0,375,'#a2aabc','#ded9d2')
    for j in range(9):
        xx=70+j*105
        poly([(xx,0),(xx+49,0),(xx-95,375),(xx-145,375)],'#b7bbc7')
    box(540,365,334,72,36,'#bc9675')
    box(552,139,298,260,41,'#18283b')
    for j in range(2):
        x=629+143*j
        dot(x,283,67,'#0f141e','#617e97',2)
        dot(x,283,53,'#303849')
        dot(x,283,24,'#c9a16e')
    for j in range(3):dot(673+24*j,174,5,GOLD)
    u=phase(t,.72,.46)-phase(t,3.06,.5)
    if u>0:
        im=Image.blend(im.filter(ImageFilter.GaussianBlur(10*S*u)),Image.new('RGB',im.size,NAVY),.51*u)
        d=ImageDraw.Draw(im)
    txt(75,223,'桌面音箱',66,col(INK,'#ffffff',u),'lm')
    if u>.76:
        for i,s in enumerate(['先量桌面宽度','再看接口位置']):
            p=phase(t,1.12+i*.38,.25)*(1-phase(t,3,.19))
            if p>0:
                box(75,289+i*54,4,32,2,GOLD)
                txt(99+12*(1-p),305+54*i,s,27,col('#878996','#ffffff',p),'lm',False)
def typebar(t):
    paint('#171a26')
    box(82,159,796,217,27,'#22293b','#414962')
    dot(126,201,6,'#ffba80');dot(149,201,6,'#747b92');dot(172,201,6,'#747b92')
    copy='保留停顿，只删重复词'
    n=round(raw(t,.34,1.84)*len(copy))
    txt(142,279,copy[:min(n,5)],52,PAPER,'lm')
    if n>5:txt(402,279,copy[5:n],52,GOLD,'lm')
    if t<2.21 or (t<3.32 and int(4*t)%2):
        box(146+52*n,245,4,68,2,GOLD)
SCENES={'TH-046':match,'TH-047':morph,'TH-048':flipbook,'TH-049':blind,'TH-050':slides,
        'TH-004-center':carousel,'TH-015-focus':focus,'TH-007-type':typebar}
def run():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('id',choices=SCENES)
    parser.add_argument('output',type=Path)
    parser.add_argument('--gif',type=Path)
    a=parser.parse_args()
    for p in (a.output,a.gif):
        if p:
            if p.exists():parser.error('请选择新文件名 '+str(p))
            p.parent.mkdir(exist_ok=True,parents=True)
    cmd=['ffmpeg','-v','error','-n','-f','rawvideo','-s',f'{W*S}x{H*S}','-r',str(FPS),'-pix_fmt','rgb24','-i','-',
         '-vf',f'scale={W}:{H}:flags=lanczos','-an','-c:v','libx264','-threads','3','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(a.output)]
    with tempfile.TemporaryDirectory() as tmp:
        if a.id=='TH-049':
            track=Path(tmp)/'ring.wav'
            make_audio(track)
            cmd[cmd.index('-vf'):cmd.index('-vf')]=['-i',str(track)]
            cmd[cmd.index('-an'):cmd.index('-an')+1]=['-c:a','aac','-b:a','160k']
        render(cmd,a)
def render(cmd,a):
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for i in range(FPS*SECONDS):
            SCENES[a.id](i/FPS)
            proc.stdin.write(im.tobytes())
        proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError('FFmpeg encode failed')
    if a.gif:
        subprocess.run(['ffmpeg','-v','error','-n','-i',str(a.output),'-vf','fps=12,scale=352:198:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer','-loop','0',str(a.gif)],check=True)
if __name__=='__main__':run()
