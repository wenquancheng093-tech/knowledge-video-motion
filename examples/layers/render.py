"""Render an editable 16:9 example. Requires Pillow, FFmpeg and a CJK font."""
import argparse
from functools import lru_cache
from math import cos, sin, pi
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont, ImageFilter

SIZE = (960, 540)
FPS = 25
PAPER, INK, ACCENT = "#f8ede0", "#302a35", "#ff9c95"
TITLES = ("拆解流程", "逐步演示")
LABELS = ("素材", "脚本", "剪辑", "成片")
import os
def default_font():
    candidates=[os.environ.get("MOTION_FONT"), "/System/Library/Fonts/Hiragino Sans GB.ttc",
                "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
                "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc", "C:/Windows/Fonts/msyh.ttc"]
    return next((f for f in candidates if f and Path(f).is_file()), "NotoSansCJK-Regular.ttc")
FONT = default_font()


@lru_cache(None)
def font(size):
    return ImageFont.truetype(FONT, size)


def studio():
    image = Image.new("RGB", SIZE)
    d = ImageDraw.Draw(image)
    for y in range(SIZE[1]):
        mix = y / SIZE[1]
        d.line((0, y, 960, y), fill=tuple(round(a+(b-a)*mix) for a,b in zip((58,48,62),(35,33,43))))
    return image.convert("RGBA")


def presenter():
    layer = Image.new("RGBA", SIZE)
    d = ImageDraw.Draw(layer)
    # An original editorial illustration. Replace this layer with an aligned cutout.
    d.polygon([(294,540),(321,396),(349,352),(437,315),(525,314),(608,349),(638,397),(673,540)],fill="#837283")
    d.polygon([(430,318),(455,289),(505,289),(533,319),(491,366),(467,366)],fill="#cd917e")
    d.polygon([(433,313),(480,357),(449,378),(418,323)],fill="#b39aa6")
    d.polygon([(525,313),(480,357),(508,377),(542,324)],fill="#b39aa6")
    d.line([(480,357),(481,540)],fill="#625665",width=3)
    for y in (392,439,486):
        d.ellipse((485,y,489,y+4),fill=PAPER)
    d.rounded_rectangle((415,145,546,307),radius=56,fill="#e8b39b")
    d.ellipse((405,218,426,248),fill="#dca58e")
    d.ellipse((537,217,557,249),fill="#dca58e")
    d.ellipse((411,122,550,214),fill="#27242c")
    d.polygon([(410,177),(419,224),(429,211),(434,184),(463,173),(479,181),(501,166),(538,190),(543,223),(552,180),(542,152),(432,151)],fill="#27242c")
    d.arc((439,212,464,229),195,330,fill=INK,width=3)
    d.arc((497,212,522,229),200,335,fill=INK,width=3)
    d.ellipse((450,225,456,230),fill=INK)
    d.ellipse((505,225,511,230),fill=INK)
    d.line([(480,229),(476,247),(483,248)],fill="#af7465",width=2)
    d.arc((463,250,502,273),24,148,fill="#874f4b",width=3)
    return layer


def card(index):
    panel = Image.new("RGBA",(184,108))
    d = ImageDraw.Draw(panel)
    d.rounded_rectangle((1,1,182,106),radius=13,fill="#463b49",outline="#b5a7af",width=2)
    d.text((14,9), LABELS[index],font=font(20),fill=PAPER)
    if index == 0:
        for x,h in enumerate((12,23,18,31,42,34,46)):
            d.rectangle((17+x*22,90-h,29+x*22,90),fill=ACCENT)
    elif index == 1:
        for i,length in enumerate((138,106,122)):
            d.rounded_rectangle((17,49+15*i,length,54+15*i),radius=2,fill=(ACCENT if i==0 else PAPER))
    elif index == 2:
        d.line([(17,88),(42,76),(62,82),(88,54),(118,65),(143,49),(165,52)],fill=ACCENT,width=4)
    else:
        d.arc((17,48,58,89),0,360,fill=PAPER,width=4)
        d.line([(26,68),(34,76),(49,59)], fill=ACCENT,width=3)
        d.line([(74,68),(151,68)],fill=PAPER,width=3)
    return panel


def orbit(background, person, cards, phase):
    image = background.copy()
    d = ImageDraw.Draw(image)
    track = (161,300,799,416)
    d.arc(track,180,360,fill="#776675",width=2)
    items = []
    for i, tile in enumerate(cards):
        angle = 2*pi*(phase+i/len(cards)) + 0.60
        depth = sin(angle)
        scale = .84 + .23*depth
        width = round(tile.width * scale * (.28 + .72*abs(depth)))
        height = round(tile.height * scale)
        x = round(480 + 319*cos(angle) - width/2)
        y = round(358 + 58*depth - height/2)
        items.append((depth, tile.resize((width,height),Image.Resampling.LANCZOS), (x,y)))
    for depth, tile, pos in sorted(items,key=lambda item:item[0]):
        if depth<0:
            image.alpha_composite(tile,pos)
    image.alpha_composite(person)
    ImageDraw.Draw(image).arc(track,0,180,fill="#d5acac",width=2)
    for depth, tile, pos in sorted(items,key=lambda item:item[0]):
        if depth>=0:
            image.alpha_composite(tile,pos)
    return image


def rear_title(background, person, seconds, duration):
    image = background.copy()
    # Centre the title as one line. The head overlaps only the inner strokes.
    for page, title in enumerate(TITLES):
        age = seconds - page*duration/2 - .10
        fade = min(1,max(0,(duration/2-age-.10)/.20))
        for i, char in enumerate(title):
            p = min(1,max(0,(age-i*.09)/.32))
            if not p or not fade:
                continue
            eased = 1-(1-p)**3
            glyph = Image.new("RGBA",(210,220))
            ImageDraw.Draw(glyph).text((105,108),char,font=font(160),anchor="mm",
                                       fill=(248,237,224,round(255*eased*fade)),stroke_width=2,
                                       stroke_fill=(248,237,224,round(255*eased*fade)))
            if p<1:
                glyph = glyph.filter(ImageFilter.GaussianBlur(4*(1-eased)))
            x = round(480+(i-(len(title)-1)/2)*162-105)
            image.alpha_composite(glyph,(x,round(62+17*(1-eased))))
    image.alpha_composite(person)
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("effect",choices=("TH-024","TH-025"))
    parser.add_argument("output",type=Path)
    parser.add_argument("--font",default=FONT)
    parser.add_argument("--duration",type=float,default=4)
    args = parser.parse_args()
    if args.duration < 2:
        parser.error("Use at least 2 seconds so the titles can settle.")
    globals()["FONT"] = args.font
    base, person = studio(), presenter()
    cards = [card(i) for i in range(len(LABELS))]
    frames = round(args.duration*FPS)
    command = ["ffmpeg","-hide_banner","-loglevel","error","-n","-f","rawvideo","-pixel_format","rgb24",
               "-video_size","960x540","-framerate",str(FPS),"-i","-","-an","-c:v","libx264",
               "-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",str(args.output)]
    with subprocess.Popen(command,stdin=subprocess.PIPE) as proc:
        for n in range(frames):
            if args.effect == "TH-024":
                image = orbit(base,person,cards,n/frames)
            else:
                image = rear_title(base,person,n/FPS,args.duration)
            proc.stdin.write(image.convert("RGB").tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("FFmpeg export failed")


if __name__ == "__main__":
    main()
