"""Verify the released episode, review-frame archive, and timing against the storyboard."""
import argparse
import hashlib
import io
import json
import re
import subprocess
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from PIL import Image

from timing import FPS, LENGTHS, RESOLUTION, SHOTS, STARTS, TOTAL, stamp

def verify_storyboard(path):
    rows=re.findall(r"^\| (\d{2}) \| (.*) \|$",path.read_text(),flags=re.MULTILINE)
    assert len(rows)==len(SHOTS)
    for shot,(row,(_,caption,_),start,seconds) in enumerate(zip(rows,SHOTS,STARTS,LENGTHS),1):
        number, cells=row
        period,_,when,_,text=cells.split(" | ")
        assert number==f"{shot:02}" and period==f"{stamp(start)}–{stamp(start+seconds)}", (shot,period)
        assert when== (SHOTS[shot-1][0] or "—"), (shot,when)
        assert text.replace("<br>","\n")==caption, (shot,text)

def verify_video(path):
    data=json.loads(subprocess.check_output([
        "ffprobe","-v","error","-count_frames","-show_streams","-of","json",str(path)
    ]))
    assert [s["codec_type"] for s in data["streams"]]==["video","audio"]
    video,audio=data["streams"]
    assert video["codec_name"]=="h264" and video["pix_fmt"]=="yuv420p"
    assert (video["width"],video["height"])==(RESOLUTION,RESOLUTION)
    assert video["avg_frame_rate"]==f"{FPS}/1" and int(video["nb_read_frames"])==FPS*TOTAL
    assert audio["codec_name"]=="aac" and (int(audio["sample_rate"]),audio["channels"])==(48000,2)
    for stream in video,audio:
        assert abs(float(stream["duration"])-TOTAL)<1/FPS, stream
        assert abs(float(stream["start_time"]))<1/FPS, stream
    log=subprocess.check_output([
        "ffmpeg","-nostdin","-hide_banner","-nostats","-i",str(path),"-vn",
        "-af","ebur128=peak=true:framelog=verbose","-f","null","-"
    ],stderr=subprocess.STDOUT,text=True)
    integrated,peak=(float(re.search(p,log).group(1)) for p in [r"I:\s+(-?[\d.]+) LUFS",r"Peak:\s+(-?[\d.]+) dBFS"])
    assert -24<integrated<-13 and peak<-1, (integrated,peak)
    print(f"{TOTAL:g}s, {RESOLUTION}x{RESOLUTION}, {FPS} fps, {FPS*TOTAL} decoded frames; stereo audio {integrated} LUFS, {peak} dBTP.")

def verify_frames(path):
    ids=set()
    with ZipFile(path) as z:
        assert len(z.namelist())==len(SHOTS)
        for i,t in enumerate(STARTS,1):
            name=f"{i:02d}-{stamp(t).replace(':','m')}s.png"
            data=z.read(name)
            ids.add(hashlib.sha256(data).hexdigest())
            with Image.open(io.BytesIO(data)) as im:
                assert im.size==(RESOLUTION,RESOLUTION)
                assert np.asarray(im.convert("L")).std()>10, name
        assert len(ids)==len(SHOTS)
    print(f"{len(ids)} unique full-size review frames covering the full shot list.")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=Path(__file__).resolve().parent/"out")
    parser.add_argument("--storyboard",type=Path)
    args=parser.parse_args()
    if args.storyboard:
        verify_storyboard(args.storyboard)
    verify_video(args.out/"bap-han-gonggi.mp4")
    verify_frames(args.out/"rice-13-frames.zip")

if __name__=="__main__":
    main()
