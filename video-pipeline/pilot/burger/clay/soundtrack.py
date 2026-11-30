"""CC0 piano/cow recording and deterministic, originally synthesized scene Foley.

The review soundtrack replaces the source audio in full. Music provenance and
its verified hash live in audio/provenance.json; no network access is needed.
"""
import hashlib
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import subprocess
import wave

import numpy as np

HERE = Path(__file__).resolve().parent
RATE = 48000
FPS = 24
SECONDS = 72


def cues():
    # Keep impacts tied to the actual rendered state changes, not guessed times.
    spec = importlib.util.spec_from_file_location('process_audio', HERE/'process-scenes.py')
    process = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(process)
    spec = importlib.util.spec_from_file_location('rigid_audio', HERE/'rigid-scenes.py')
    rigid = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rigid)
    events = []

    def add(kind, start, duration, gain, pan=0):
        events.append(dict(kind=kind, frame=start, duration=duration, gain=gain, pan=pan))

    add('split', 65, 40/FPS, .16)
    add('wind', 134, 7.4, .055)
    add('cow', 136, 4.0, .25, -.15)
    add('motor', 324, 2.35, .10, -.25)
    # No milk-pouring noise: the owner found its synthetic rattle distracting.
    add('bee', 463, 66/FPS, .10, .9)
    events[-1]['pan_keys']=[(463,.9),(476,.15),(504,.2),(516,.6),(529,1)]
    add('motor', 578, 2.5, .10, .25)
    add('grinder', 640, 2.65, .085, -.3)
    prior = {}
    for frame in range(640, 704):
        for kind, index, _, _ in process.press_items(frame):
            if kind == 'ball' and prior.get(index) == 'falling':
                add('plop', frame, .15, .27, -.25)
            if kind == 'flat' and prior.get(index) == 'ball':
                add('press', frame, .20, .25, .25)
            prior[index] = kind
    for n in (717, 740):
        add('rustle', n, .38, .15)
    for n in (778, 790, 802):
        add('tick', n, .08, .13)
    add('bell', 809, .7, .105)
    add('motor', 846, 7.1, .08)
    for n in (1038, 1048, 1058, 1069):
        add('chop', n, .11, .26, .1)
    add('sizzle', 1089, 5.15, .18)
    for _,landing,_ in rigid.ASSEMBLY:
        add('stack', landing, .18, .23)
    add('motor', 1284, 1.7, .09, -.25)
    add('bell', 1325, .65, .085)
    add('crunch', 1498, .22, .15)
    add('bell', 1545, 1.2, .065)
    return sorted(events, key=lambda cue: cue['frame'])


@lru_cache(maxsize=1)
def cow_recording():
    evidence=json.loads((HERE/'audio/effects-provenance.json').read_text())
    source=HERE/'audio'/evidence['file']
    assert evidence['license']=='CC0-1.0'
    assert hashlib.sha256(source.read_bytes()).hexdigest()==evidence['sha256'], 'Cow asset changed'
    with wave.open(str(source),'rb') as clip:
        assert (clip.getframerate(),clip.getnchannels(),clip.getsampwidth())==(RATE,1,2)
        assert clip.getnframes()==round(evidence['duration_seconds']*RATE), 'Cow duration changed'
        return np.frombuffer(clip.readframes(clip.getnframes()),np.int16).astype(np.float32)/32768


def sound(kind, duration, seed):
    """Band-shaped noise/oscillators, or the separately verified CC0 cow clip."""
    n = round(duration*RATE)
    t = np.arange(n)/RATE
    rng = np.random.default_rng(seed)

    def noise(low, high):
        bins = np.fft.rfftfreq(n, 1/RATE)
        shape = (1-np.exp(-(bins/max(low, 1))**4))*np.exp(-(bins/high)**4)
        data = np.fft.irfft(np.fft.rfft(rng.normal(size=n))*shape, n)
        return data/(np.std(data)+1e-9)

    def tone(frequency):
        return np.sin(2*np.pi*np.cumsum(np.broadcast_to(frequency, n))/RATE)

    if kind=='cow':
        data=np.zeros(n)
        clip=cow_recording()
        data[:min(n,len(clip))]=clip[:n]
    elif kind in ('motor', 'grinder'):
        f = (83 if kind == 'motor' else 128)*(1+.025*np.sin(2*np.pi*t*3))
        data = (tone(f)+.35*tone(f*2)+.15*tone(f*4)+.15*noise(300, 2500))
        data *= .8+.2*np.sin(2*np.pi*t*(7 if kind == 'motor' else 23))
    elif kind in ('wind', 'rustle', 'sizzle', 'pour', 'crunch'):
        low, high = {'wind':(100, 1400), 'rustle':(700, 6500),
            'sizzle':(900, 10000), 'pour':(400, 4800), 'crunch':(600, 6500)}[kind]
        data = noise(low, high)
        if kind == 'sizzle':
            # Irregular crackles over a soft frying bed, not a steady static hiss.
            data *= .35+.65*np.abs(np.sin(2*np.pi*t*1.7)*np.sin(2*np.pi*t*3.13))
            for onset in rng.uniform(0, max(.01, duration-.02), round(duration*23)):
                data += 1.4*noise(1800, 11000)*np.exp(-np.maximum(0,t-onset)*300)*(t>=onset)
        elif kind == 'pour':
            data *= .5+.5*np.sin(2*np.pi*t*6)**2
            data += .3*tone(260+90*np.sin(2*np.pi*t*2.7))
        else:
            data *= .45+.55*np.sin(2*np.pi*t*11)**2
    elif kind == 'bee':
        f=205+13*np.sin(2*np.pi*t*4.3)
        data=tone(f)+.32*tone(f*2)+.12*tone(f*3)+.05*noise(600,2200)
        # The bee approaches, hovers by the flower, then recedes off screen.
        data*=np.interp(t,[0,.54,1.7,duration],[.15,1,.85,.08])
    elif kind == 'split':
        data=noise(180,2400)*np.sin(np.pi*t/duration)**1.5
    elif kind == 'bell':
        data = sum(amp*tone(hz)*np.exp(-t*decay) for hz,amp,decay in
            ((1318.5, 1, 5), (2637, .24, 9), (3920, .1, 12)))
    elif kind in ('plop','stack'):
        data = tone(100+240*np.exp(-t*35))*np.exp(-t*30)+.17*noise(500, 4000)*np.exp(-t*70)
    elif kind == 'press':
        data = tone(95)*np.exp(-t*30)+.4*noise(600, 5000)*np.exp(-t*22)
    elif kind in ('tick', 'chop'):
        data = (noise(600, 6000)+.7*tone(170))*np.exp(-t*(100 if kind=='tick' else 60))
    else:
        raise ValueError(kind)
    data /= max(float(np.max(np.abs(data))), 1e-9)
    # Every edge is zero: no clicks even on abrupt machine/scene boundaries.
    attack = min(.035, duration*.12)
    release = min(.22, duration*.3)
    envelope = np.minimum(1, t/attack)*np.minimum(1, (duration-1/RATE-t)/release)
    return np.float32(data*np.clip(envelope, 0, 1))


def foley(events):
    mix = np.zeros((SECONDS*RATE, 2), np.float32)
    for index, event in enumerate(events):
        data = sound(event['kind'], event['duration'], seed=2400+index)*event['gain']
        start = round(event['frame']/FPS*RATE)
        stop = min(len(mix), start+len(data))
        pan=event['pan']
        if 'pan_keys' in event:
            keys=np.array(event['pan_keys'])
            pan=np.interp(event['frame']+np.arange(len(data))/RATE*FPS,keys[:,0],keys[:,1])
        angle=(pan+1)*np.pi/4
        gains=np.stack(np.broadcast_arrays(np.cos(angle),np.sin(angle)),axis=-1)
        if gains.ndim==2:gains=gains[:stop-start]
        mix[start:stop] += data[:stop-start,None]*gains
    return mix


def write_wav(path, data):
    assert np.isfinite(data).all() and np.max(np.abs(data))<1, 'Clipped/nonfinite audio'
    with wave.open(str(path), 'wb') as out:
        out.setparams((2, 2, RATE, len(data), 'NONE', 'not compressed'))
        out.writeframes(np.int16(np.round(data*32767)).tobytes())


def build(work):
    provenance = json.loads((HERE/'audio/provenance.json').read_text())
    music = HERE/'audio'/provenance['file']
    assert hashlib.sha256(music.read_bytes()).hexdigest() == provenance['sha256'], 'Music asset changed'
    assert provenance['license'] == 'CC0-1.0'
    events = cues()
    effects = work/'scene-foley.wav'
    write_wav(effects, foley(events))
    unmastered = work/'soundtrack-unmastered.wav'
    graph = (f'[0:a]atrim=end={SECONDS},asetpts=PTS-STARTPTS,'
        'loudnorm=I=-21:TP=-3:LRA=7,aresample=48000,'
        'afade=t=in:d=0.12,afade=t=out:st=65:d=7[m];'
        '[m][1:a]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=0:attack=1:release=30[mix]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(music), '-i', str(effects),
        '-filter_complex', graph, '-map', '[mix]', '-ar', str(RATE), '-ac', '2',
        '-c:a', 'pcm_s16le', str(unmastered)], check=True)
    target = 'loudnorm=I=-17:TP=-1.5:LRA=7'
    analysis = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(unmastered),
        '-af', target+':print_format=json', '-f', 'null', '-'], capture_output=True,
        text=True, check=True).stderr
    stats = json.loads(analysis[analysis.rfind('{'):])
    measured = ':'.join(f'{dest}={stats[src]}' for dest,src in (
        ('measured_I','input_i'), ('measured_TP','input_tp'), ('measured_LRA','input_lra'),
        ('measured_thresh','input_thresh'), ('offset','target_offset')))
    output = work/'lesson-music.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(unmastered), '-af',
        target+':'+measured+':linear=true', '-ar', str(RATE), '-ac', '2',
        '-c:a', 'pcm_s16le', str(output)], check=True)
    report = {'music':provenance,
        'effects':'Original deterministic synthesis plus a verified CC0 cow field recording',
        'cow_recording':json.loads((HERE/'audio/effects-provenance.json').read_text()),
        'cues':events, 'target_lufs':-17, 'true_peak_ceiling_dbtp':-1.5,
        'music_fade_seconds':[65,72], 'source_audio_in_review_export':False}
    (work/'soundtrack-review.json').write_text(json.dumps(report, indent=2)+'\n')
    return output, report
