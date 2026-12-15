"""Editable 4-second examples. Run: python3 render.py TH-028 result.mp4"""
import argparse
from functools import lru_cache
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DURATION = 960, 540, 25, 4
BG, PANEL, INK, MUTED, ACCENT = "#191b21", "#292c34", "#f7f3ec", "#abaeb5", "#ffae75"
KEYWORDS = [(0.64, "提纲"), (2.16, "成片")]
import os
def default_font():
    candidates=[os.environ.get("MOTION_FONT"), "/System/Library/Fonts/Hiragino Sans GB.ttc",
                "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
                "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc", "C:/Windows/Fonts/msyh.ttc"]
    return next((f for f in candidates if f and Path(f).is_file()), "NotoSansCJK-Regular.ttc")
DEFAULT_FONT = default_font()


def progress(t, start, duration):
    return min(1, max(0, (t-start)/duration))


def ease(x):
    return 1-(1-x)**3


def strike(d, t, font):
    for i, word in enumerate(("手动抄写", "逐条录入")):
        x, y = 92, 145 + 120*i
        if t < 1.6*i:
            continue
        d.text((x,y), word, font=font(74), fill=INK, anchor="lm")
        p = ease(progress(t, .68 + 1.6*i, .32))
        if p:
            d.line((x-3,y+4,x+p*(d.textlength(word,font=font(74))+8),y+4),fill=ACCENT,width=8)


@lru_cache(None)
def landscape(i, width, height):
    colors = [("#d4c1b7","#997770","#3f393c"),("#b1bbca","#76829c","#373a50"),
              ("#c9c5b4","#8f937d","#494d44"),("#d8c0aa","#b18a6b","#695346")]
    sky,hills,front = colors[i%4]
    im = Image.new("RGB",(width,height),sky)
    d = ImageDraw.Draw(im)
    x,y = int(width*(.18+.17*(i%4))),int(height*.23)
    r = int(height*.08)
    d.ellipse((x-r,y-r,x+r,y+r),fill="#f3e9d5")
    d.polygon([(0,height*.68),(width*.27,height*(.35+.05*(i%3))),
               (width*.55,height*.65),(width*.78,height*.38),(width,height*.56),(width,height),(0,height)],fill=hills)
    d.polygon([(0,height*.84),(width*.35,height*.62),(width*.63,height*.78),
               (width,height*.50),(width,height),(0,height)],fill=front)
    return im


def wall(im,t):
    full = landscape(0,W,H)
    im.paste(full)
    for i in range(12):
        p = ease(progress(t, .43+.07*i,.34))
        if p:
            x,y = (i%4)*240, (i//4)*180
            tile = landscape(i,234,174)
            # Every cell reveals its image in place so the grid remains aligned.
            edge = max(1,round(174*p))
            im.paste(tile.crop((0,174-edge,234,174)),(x+3,y+177-edge))
    if t>=2.65:
        p = ease(progress(t,2.65,.36))
        im.paste(Image.blend(im,landscape(3,W,H),p))


def read_waveform():
    # Silent demo. For a real edit use the project's voice track and keyword times.
    return [.2 + ((i * 37) % 71) / 100 for i in range(160)]

def cues(d,t,font,peaks):
    left,right = 80,880
    d.line((left,384,right,384),fill=MUTED,width=1)
    for i, peak in enumerate(peaks):
        x = left+5*i
        a = max(1,round(peak*44))
        d.line((x,384-a,x,384+a),fill=MUTED,width=3)
    for when, word in KEYWORDS:
        x = left+(right-left)*when/DURATION
        d.polygon([(x,318),(x+6,324),(x,330),(x-6,324)],fill=ACCENT)
    playhead = left+(right-left)*t/DURATION
    d.line((playhead,314,playhead,434),fill=ACCENT,width=3)
    for i,(when,word) in enumerate(KEYWORDS):
        active = t>=when
        y = 112+i*82
        d.text((left,y), f"{when:.2f}",font=font(24),anchor="lm",fill=MUTED)
        current = active and (i==len(KEYWORDS)-1 or t<KEYWORDS[i+1][0])
        d.text((185,y),word,font=font(45),anchor="lm",fill=ACCENT if current else INK)
        if current:
            x = round(555+45*(1-ease(progress(t,when,.32))))
            d.rounded_rectangle((x,88,x+270,235),radius=14,fill=PANEL)
            d.text((x+135,160), word,font=font(66),anchor="mm",fill=INK)


def template(d,t,font):
    # Each instance inherits the same layout, spacing, unit and accent.
    for i,(name,count) in enumerate((("草稿",12),("配图",24),("成片",6))):
        start=.84*i
        if t<start:
            continue
        shift = ease(progress(t,.68,.50))
        x = round((368-278*shift) if i==0 else 368+278*(i-1))
        y = round(152+38*(1-ease(progress(t,start,.4))))
        d.rounded_rectangle((x,y,x+224,y+234),radius=18,fill=PANEL)
        d.text((x+22,y+26),name,font=font(28),fill=MUTED)
        d.text((x+22,y+73),str(count),font=font(71),fill=INK)
        d.text((x+134,y+124),"份",font=font(22),fill=MUTED)
        d.line((x+22,y+192,x+202,y+192),fill="#42454d",width=7)
        d.line((x+22,y+192,x+22+180*count/24,y+192),fill=ACCENT,width=7)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("effect",choices=["TH-026","TH-027","TH-028","TH-029"])
    parser.add_argument("output",type=Path)
    parser.add_argument("--font",default=DEFAULT_FONT)
    args=parser.parse_args()
    font=lru_cache(None)(lambda size: ImageFont.truetype(args.font,size))
    audio=["-an"]
    peaks=[]
    if args.effect=="TH-028":
        peaks=read_waveform()
    cmd=["ffmpeg","-loglevel","error","-n","-f","rawvideo","-pix_fmt","rgb24","-s","960x540",
         "-r",str(FPS),"-i","-",*audio,"-c:v","libx264","-pix_fmt","yuv420p","-crf","18",
         "-movflags","+faststart",str(args.output)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for n in range(FPS*DURATION):
            t=n/FPS
            im=Image.new("RGB",(W,H),BG)
            d=ImageDraw.Draw(im)
            if args.effect=="TH-026":
                strike(d,t,font)
            elif args.effect=="TH-027":
                wall(im,t)
            elif args.effect=="TH-028":
                cues(d,t,font,peaks)
            else:
                template(d,t,font)
            proc.stdin.write(im.tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("FFmpeg export failed")


if __name__=="__main__":
    main()
