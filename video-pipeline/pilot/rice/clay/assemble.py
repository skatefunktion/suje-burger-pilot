"""Caption the clay exposures and package the film and its exact review frames."""
import argparse
from functools import cache
from pathlib import Path
import subprocess
from zipfile import ZIP_STORED, ZipFile

from PIL import Image, ImageDraw, ImageFont
from timing import EXPOSURES_PER_SECOND as RATE, FPS, LENGTHS, RESOLUTION as SIZE, SHOTS, STARTS, TOTAL, stamp

ROOT=Path(__file__).resolve().parent
OUT=ROOT/"out"
FONT=ROOT/"GowunDodum-Regular.ttf"
INK="#49382d"
SEPIA="#6a4f39"
PAPER=(248,236,213)
FADE="#f8ecd5"

@cache
def font(size):
    return ImageFont.truetype(str(FONT),size)

def legend(d,title,x,y,pt=29):
    f=font(pt)
    width=int(d.textlength(title,font=f)) + 36
    d.rounded_rectangle((x-width//2,y-23,x+width//2,y+23),radius=17,fill=(250,238,217,225),
                        outline=(144,111,82,108),width=1)
    d.text((x,y-1),title,font=f,fill=INK,anchor="mm",stroke_width=1,stroke_fill=INK)

def labels(d,shot,t):
    match shot:
        case 2:
            if t<round(2.82*RATE)/RATE:
                for text,x in (("벼",206),("쌀",535),("밥",870)):
                    legend(d,text,x,788)
        case 3:
            if t<round(.51*RATE)/RATE:
                legend(d,"볍씨",540,866)
            else:
                legend(d,"경기 남부",185,828)
                legend(d,"어린 모" if t>=3 else "볍씨",658,840)
        case 4: legend(d,"모내기",540,895)
        case 5: legend(d,"논에 물 대기",846,875)
        case 6: legend(d,"벼 이삭",541,906)
        case 7: legend(d,"벼 베기",516,895)
        case 8: legend(d,"낟알 말리기",680,889)
        case 9:
            if t<round(5.15*RATE)/RATE:
                words=(("껍질 붙은 낟알",265,.0),("현미",540,round(1.2*RATE)/RATE),("흰쌀",817,round(2.75*RATE)/RATE))
                for text,x,when in words:
                    if t>=when:
                        legend(d,text,x,800,27)
                for x,(_,_,when) in zip((417,670),words[1:]):
                    if t>=when:
                        d.line((x-14,800,x+14,800),fill=SEPIA,width=2)
                        d.line((x+5,791,x+14,800,x+5,809),fill=SEPIA,width=2)
        case 10:
            if round(.92*RATE)/RATE<=t<round(3.41*RATE)/RATE: legend(d,"동네 쌀가게",544,891)
        case 11:
            if t>=round(1.48*RATE)/RATE: legend(d,"전기밥솥",710,844)

def label_phases(shot):
    return {
        2:(0,round(2.82*RATE)),
        3:(0,round(.51*RATE),round(2.95*RATE)),
        9:(0,round(1.2*RATE),round(2.75*RATE),round(5.15*RATE)),
        10:(0,round(.92*RATE),round(3.41*RATE)),
        11:(0,round(1.48*RATE)),
    }.get(shot,(0,))

@cache
def overlay(shot,phase):
    im=Image.new("RGBA",(SIZE,SIZE))
    d=ImageDraw.Draw(im)
    if shot not in (1,13):
        for y in range(345):
            alpha=round(247*(1-y/345)**.85)
            d.line((0,y,SIZE,y),fill=(*PAPER,alpha))
    when,caption,_=SHOTS[shot-1]
    if when:
        f=font(32)
        d.text((540,88),when,font=f,fill=SEPIA,anchor="mm",stroke_width=1,stroke_fill=SEPIA)
        width=d.textlength(when,font=f)
        d.line((540-width/2+1,113,540+width/2-1,113),fill=SEPIA,width=2)
    if shot==1:
        d.text((540,198),caption,font=font(95),fill=INK,anchor="mm",stroke_width=1,stroke_fill=INK)
    elif shot==13:
        line1,line2=caption.splitlines()
        d.text((540,161),line1,font=font(57),fill=INK,anchor="mm",stroke_width=1,stroke_fill=INK)
        d.text((540,239),line2,font=font(49),fill=INK,anchor="mm",stroke_width=1,stroke_fill=INK)
    else:
        for i,line in enumerate(caption.splitlines()):
            d.text((540,(157 if when else 174)+62*i),line,font=font(50 if when else 52),
                   fill=INK,anchor="mt",stroke_width=1,stroke_fill=INK)
    labels(d,shot,phase/RATE)
    return im

def source(shot,frame,folders):
    if shot==13:
        frame=1
    # Match cut back to the opening camera and its moving steam before the still ending.
    if shot==12 and frame>round(4.16*RATE):
        return source(1,frame-round(4.16*RATE)+5,folders)
    for folder in folders:
        p=folder/f"{shot:02}-{frame:04}.png"
        if p.is_file():
            return p
    raise FileNotFoundError(f"No exposure {shot:02}-{frame:04}.png in {folders}")

def composite(path,shot,phase):
    with Image.open(path) as raw:
        art=raw.convert("RGBA")
    if art.size!=(SIZE,SIZE):
        art=art.resize((SIZE,SIZE),Image.Resampling.LANCZOS)
    state=max(f for f in label_phases(shot) if f<=phase)
    return Image.alpha_composite(art,overlay(shot,state)).convert("RGB")

def storyboard_preview(folders,destination):
    rendered=[]
    for shot,(_,_,t) in enumerate(SHOTS,1):
        filename=f"{shot:02}.png"
        path=next((folder/filename for folder in folders if (folder/filename).is_file()),None)
        if path is not None:
            composite(path,shot,round(t*RATE)).save(destination/filename)
            rendered.append(shot)
    if not rendered:
        raise FileNotFoundError(f"No preview frames in {folders}")
    sheet(destination,destination/"preview-sheet.jpg",rendered)

def render(folders,output):
    paths=[(shot,i,source(shot,i+1,folders))
           for shot,seconds in enumerate(LENGTHS,1) for i in range(seconds*RATE)]
    out_args=[
        "ffmpeg","-nostdin","-hide_banner","-loglevel","error","-y",
        "-f","rawvideo","-pixel_format","rgb24","-video_size",f"{SIZE}x{SIZE}",
        "-framerate",str(RATE),"-i","pipe:0","-i",str(OUT/"rice-piano-foley.wav"),
        "-map","0:v:0","-map","1:a:0",
        "-vf",f"fps={FPS},fade=out:st={TOTAL-1}:d=1:color={FADE}",
        "-af","volume=6.5dB",
        "-c:v","libx264","-preset","fast","-threads","4","-profile:v","high","-crf","17","-pix_fmt","yuv420p",
        "-c:a","aac","-b:a","192k","-movflags","+faststart","-t",str(TOTAL),
        "-metadata","title=밥 한 공기",
        "-metadata","comment=Original clay miniatures, score and Foley; piano instrument: VSCO 2 CE Upright No. 1 (CC0).",
        str(output),
    ]
    p=subprocess.Popen(out_args,stdin=subprocess.PIPE)
    try:
        last=None
        for shot,i,path in paths:
            if path!=last or shot!=13:
                data=composite(path,shot,i).tobytes()
                last=path
            p.stdin.write(data)
    finally:
        p.stdin.close()
        rc=p.wait()
    if rc:
        raise subprocess.CalledProcessError(rc,out_args)

def sheet(dest,output,shots=range(1,len(SHOTS)+1)):
    card=356
    pad=28
    rows=(len(shots)+3)//4
    page=Image.new("RGB",(pad+4*(card+pad),140+rows*(card+42)),PAPER)
    d=ImageDraw.Draw(page)
    d.text((pad,27),"밥 한 공기",font=font(56),fill=INK)
    d.text((pad+3,95),"장면 확인용  ·  볍씨에서 밥상까지",font=font(30),fill=SEPIA)
    for i,shot in enumerate(shots):
        when=SHOTS[shot-1][0]
        with Image.open(dest/f"{shot:02}.png") as raw:
            thumb=raw.convert("RGB").resize((card,card),Image.Resampling.LANCZOS)
        x=pad+(i%4)*(card+pad)
        y=147+(i//4)*(card+42)
        page.paste(thumb,(x,y))
        note=f"{shot:02}  ·  {stamp(STARTS[shot-1])}"
        if when: note+=f"  ·  {when}"
        d.text((x+2,y+card+7),note,font=font(24),fill=INK)
    page.save(output,quality=94,optimize=True)

def evidence(output,dest):
    indexes=[round((start+shot[2])*FPS) for start,shot in zip(STARTS,SHOTS)]
    selection="+".join(f"eq(n\\,{frame})" for frame in indexes)
    subprocess.run([
        "ffmpeg","-nostdin","-hide_banner","-loglevel","error","-y","-i",str(output),
        "-an","-vf",f"select='{selection}'","-vsync","vfr","-threads","2",str(dest/"%02d.png")
    ],check=True)
    for i in range(1,len(SHOTS)+1):
        with Image.open(dest/f"{i:02d}.png") as im:
            assert im.size==(SIZE,SIZE), (i,im.size)
    sheet(dest,OUT/"rice-13-shots.jpg")
    with ZipFile(OUT/"rice-13-frames.zip","w",ZIP_STORED) as z:
        for i,t in enumerate(STARTS,1):
            z.write(dest/f"{i:02d}.png",f"{i:02d}-{stamp(t).replace(':','m')}s.png")

def main():
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument("--frames",type=Path,action="append",help="Frame directory. Repeat to specify fallbacks.")
    args.add_argument("--preview",action="store_true",help="Compose review pngs without encoding a film.")
    conf=args.parse_args()
    OUT.mkdir(exist_ok=True)
    dest=OUT/("preview" if conf.preview else "evidence")
    dest.mkdir(exist_ok=True)
    folders=conf.frames or [ROOT/("preview" if conf.preview else "frames")]
    if conf.preview:
        storyboard_preview(folders,dest)
    else:
        output=OUT/"bap-han-gonggi.mp4"
        render(folders,output)
        evidence(output,dest)

if __name__=="__main__":
    main()
