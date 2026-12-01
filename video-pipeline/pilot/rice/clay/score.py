"""Original piano composition and synthesized scene Foley."""
from pathlib import Path
from functools import cache
import os
from urllib.request import urlopen
import wave
from warnings import catch_warnings, simplefilter
import numpy as np
from scipy import signal
from scipy.io import wavfile
from timing import TOTAL as END

ROOT=Path(__file__).parent
SR=48000

OUT=ROOT/"out"
OUT.mkdir(exist_ok=True)
SAMPLES=Path(os.environ.get("PIANO_SAMPLE_DIR",OUT/"piano-samples"))
SAMPLES.mkdir(parents=True,exist_ok=True)
PIANO_URL=("https://raw.githubusercontent.com/sgossner/VSCO-2-CE/"
           "6dd651d55dde97fd4028699be9d4481f26917891/Keys/Upright%20Nr1/")
ROOT_NOTES={36:"C2",43:"G2",48:"C3",55:"G3",60:"C4",67:"G4",72:"C5",79:"G5"}
rng=np.random.default_rng(1071)
piano=np.zeros((END*SR,2),dtype=np.float32)
effects=np.zeros_like(piano)

def time(length):
    return np.arange(round(SR*length),dtype=np.float64)/SR

def pan(p):
    return np.array([np.sqrt(1-p),np.sqrt(p)],dtype=np.float32)

def mix(buf,start,y,position=.5):
    i=round(start*SR)
    n=min(len(y),len(buf)-i)
    if n>0:
        buf[i:i+n,:]+=y[:n,None]*pan(position)[None,:]

@cache
def piano_note(root):
    name=f"UR1_{ROOT_NOTES[root]}_pp_RR1.wav"
    path=SAMPLES/name
    if not path.is_file():
        with urlopen(PIANO_URL+name,timeout=25) as reply:
            data=reply.read()
        path.write_bytes(data)
    with catch_warnings():
        simplefilter("ignore",wavfile.WavFileWarning)
        rate,data=wavfile.read(path)
    info=np.iinfo(data.dtype)
    y=data.astype(np.float64)/max(-info.min,info.max)
    if y.ndim==1:
        y=np.repeat(y[:,None],2,axis=1)
    onset=np.argmax(np.max(np.abs(y),axis=1)>.017*np.max(np.abs(y)))
    y=y[max(0,onset-round(rate*.006)):]
    y=signal.sosfilt(signal.butter(2,3400,fs=rate,output="sos"),y,axis=0)
    rms=max(.0001,np.sqrt(np.mean(y[:round(rate*.36)]**2)))
    return rate,y*(.205/rms)

def key(note,t0,gain=.16,duration=2.8):
    root=min(ROOT_NOTES,key=lambda n:abs(n-note))
    rate,source=piano_note(root)
    t=time(duration)
    x=t*rate*2**((note-root)/12)
    locations=np.arange(len(source))
    y=np.column_stack([np.interp(x,locations,source[:,j],right=0) for j in range(2)])
    e=np.minimum(1,t*650)*np.minimum(1,(duration-t)/.42)*np.exp(-.24*t)
    begin=round(t0*SR)
    n=min(len(t),len(piano)-begin)
    piano[begin:begin+n]+=y[:n]*e[:n,None]*gain

# A quiet four-beat original melody, with lightly broken chords at 64 beats per minute.
# Numbers are MIDI notes, a beat offset, and a relative touch.
bars=[
    ((48,55,62,64),[(.52,67,.62),(1.7,72,.78),(2.78,71,.54)]),
    ((45,52,59,60),[(.08,69,.66),(1.48,64,.54),(2.71,67,.60)]),
    ((41,48,55,57),[(.43,65,.63),(1.50,69,.62),(2.86,72,.69)]),
    ((43,50,55,59),[(.12,71,.67),(1.44,67,.57),(2.78,62,.48)]),
    ((48,55,60,64),[(.24,64,.67),(1.25,67,.57),(2.3,76,.75),(3.3,74,.49)]),
    ((40,47,55,60),[(.02,72,.74),(1.35,71,.48),(2.62,67,.51)]),
    ((41,48,57,60),[(.43,69,.67),(1.73,65,.6),(2.72,64,.5)]),
    ((43,50,55,59),[(.32,62,.63),(1.66,67,.6),(3.03,71,.54)]),
    ((45,52,60,64),[(.09,72,.63),(1.35,74,.61),(2.60,76,.66)]),
    ((41,48,57,60),[(.24,77,.63),(1.68,72,.61),(3.0,69,.50)]),
    ((48,55,60,64),[(.16,76,.74),(1.44,74,.59),(2.56,72,.62)]),
    ((43,50,55,59),[(.34,71,.57),(1.67,67,.57),(2.87,62,.49)]),
    ((45,52,57,60),[(.32,64,.54),(1.37,69,.62),(2.72,72,.67)]),
    ((41,48,57,60),[(.38,69,.55),(1.71,65,.60),(2.82,62,.48)]),
    ((48,55,62,64),[(.12,64,.60),(1.37,67,.51),(2.84,72,.67)]),
    ((43,50,55,59),[(.02,71,.56),(1.55,67,.52),(3.01,62,.43)]),
    ((41,48,55,57),[(.18,65,.62),(1.60,64,.48),(2.91,60,.57)]),
    ((43,50,57,62),[(.33,62,.57),(1.72,67,.51),(2.81,71,.48)]),
    ((48,55,60,64),[(.25,72,.61),(2.25,67,.42)]),
]

for i,(ch,m) in enumerate(bars):
    b=i*3.75
    key(ch[0],b,.069,3.9)
    for j,o in [(1,.94),(2,1.83),(3,2.36)]:
        key(ch[j], b+o+(i%3)*.015,.046+(j%2)*.009,3.0)
    for beat,n,vel in m:
        key(n,b+beat*.9375+(n%7-3)*.003,.137*vel,3.18 if i<18 else 4.05)

def noise(d,f1,f2):
    t=time(d)
    return t,signal.sosfilt(signal.butter(2,[f1,f2],btype="bandpass",fs=SR,output="sos"),
                          rng.normal(size=len(t)))

def ambience(start,d,gain,lo,hi,position=.5,rate=1):
    t,n=noise(d,lo,hi)
    e=np.minimum(1,t*3)*np.minimum(1,(d-t)*2.8)
    mix(effects,start,n*e*gain*(.83+.16*np.sin(rate*2*np.pi*t)),position)

def tap(start,gain,colour,p=.5,length=.3):
    t,n=noise(length,max(25,colour*.32),min(12000,colour*5.6))
    y=(.65*n+np.sin(t*2*np.pi*colour)*.42+np.sin(t*2*np.pi*colour*1.74)*.22)
    mix(effects,start,y*gain*(1-np.exp(-t*580))*np.exp(-t*22/np.sqrt(length)),p)

def rattle(start,d,gain,hz=12,p=.5,low=900,high=6200):
    ambience(start,d,gain*.32,low,high,p,rate=1.7)
    for t in rng.uniform(start,start+d,round(hz*d)):
        tap(t,gain*rng.uniform(.15,.72),rng.uniform(low,high*.33),rng.uniform(p-.12,p+.12),.10)

def engine(start,d,gain,frequency,p=.5):
    t,w=noise(d,58,880)
    phase=2*np.pi*(frequency*t+3*np.sin(np.pi*t/d))
    env=np.minimum(1,t*2.9)*np.minimum(1,(d-t)*2.8)
    s=(np.sin(phase)+.38*np.sin(phase*2.07)+.28*np.sin(phase*4.10)+.95*w)
    mix(effects,start,s*gain*env*(.76+.24*np.sin(2*np.pi*9.4*t)),p)

def chime(t0,note,gain,p=.5):
    t=time(1.11)
    hz=440*2**((note-69)/12)
    y=(np.sin(2*np.pi*hz*t)+.27*np.sin(2*np.pi*hz*2.73*t))
    mix(effects,t0,y*gain*(1-np.exp(-t*250))*np.exp(-t*4.6),p)

tap(.12,.040,420)
for j in range(3): tap(4.36+j*.39,.045,260+j*60,.29+j*.21)
ambience(8,4.8,.026,260,2100,.47,.46)
rattle(8.58,1.85,.057,17,.43,730,4900)
engine(13.37,5.2,.039,51,.49)
for t in np.linspace(14.44,18.58,9): tap(t,.029,220,.43,.22)
ambience(19.51,4.97,.108,630,4910,.65,2.17)
tap(19.94,.051,180,.66)
ambience(24.4,5.1,.024,260,2440,.56,.87)
engine(30.08,3.08,.064,65,.36)
rattle(30.68,2.1,.042,15,.43,560,4140)
rattle(33.23,2.60,.084,34,.67,1090,6950)
engine(36.30,1.22,.036,55,.35)
rattle(37.20,1.93,.056,26,.40,950,5900)
ambience(38.16,2.76,.052,310,1700,.69,1.48)
engine(41.27,3.59,.034,75,.46)
for t in (41.57,42.92,44.38): tap(t,.043,390,.52,.32)
rattle(44.01,1.85,.067,32,.68,1200,6610)
engine(48.05,2.21,.069,62,.43)
chime(50.67,84,.037,.62)
tap(52.12,.052,218,.44,.36)
ambience(53.08,1.97,.103,880,6750,.34,4.6)
rattle(53.12,1.55,.047,14,.33,950,7450)
tap(55.73,.066,310,.65,.29)
chime(56.91,80,.054,.64); chime(57.12,84,.039,.62)
ambience(57.3,1.4,.034,1150,5350,.62)
tap(59.79,.065,270,.49,.34)
chime(61.56,82,.023,.54)

def softly_room(source):
    wet=source.copy()
    for k,delay in enumerate([.037,.061,.097,.149,.237,.361,.517]):
        n=round(SR*delay); level=.11*np.exp(-2.8*delay)*(.95-.06*k)
        wet[n:] += (source[:-n,::-1] if k%2 else source[:-n])*level
    return wet

master=softly_room(piano)*2.23 + softly_room(effects)*1.45
master*=np.minimum(1,time(END)*6)[:,None]
master*=np.minimum(1,np.maximum(0,(END-time(END))/5.6))[:,None]
master=np.tanh(master*1.16)*.91
with wave.open(str(OUT/"rice-piano-foley.wav"),"wb") as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((master*32760).astype("<i2").tobytes())
print("72-second original piano and scene Foley, 48 kHz stereo.")
