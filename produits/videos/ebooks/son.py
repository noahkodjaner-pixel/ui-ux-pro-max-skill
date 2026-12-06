# Bande son de chaque vidéo : voix off + nappe et rythmique discrètes + whoosh sur les coupes + impact sur la carte de fin.
# Usage : python3 son.py   (lit les temps dans scenarios.js via node)
import json, os, subprocess, wave, numpy as np
SANS_VOIX = os.environ.get('SANSVOIX') == '1'  # SANSVOIX=1 : même musique et bruitages, sans voix off -> mix-sans-voix.wav
SR = 44100
cfg = json.loads(subprocess.run(["node", "-e", "const s=require('./scenarios');const o={};for(const k in s)o[k]={d:s[k].duration,v:s[k].voix,c:s[k].cuts,e:s[k].scenes.find(x=>x.type==='end').start};console.log(JSON.stringify(o))"], capture_output=True, text=True, check=True).stdout)
def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-af",
        "highpass=f=90,equalizer=f=3200:t=q:w=1.2:g=4,equalizer=f=250:t=q:w=1:g=-2,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=2.2",
        "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()
import sys
for name, c in cfg.items():
    if sys.argv[1:] and name not in sys.argv[1:]: continue
    rng = np.random.default_rng(11); DUR = c["d"]; N = int(SR * DUR); t_all = np.arange(N) / SR
    def add(buf, t, sig, g=1.0):
        i = int(t * SR)
        if 0 <= i < N: buf[i:i + len(sig)] += g * sig[:N - i]
    voice = np.zeros(N, np.float32); active = np.zeros(N, np.float32)
    for k, t in c["v"].items():
        v = load(f"audio/{name}/{k}.wav"); i = int(t * SR); voice[i:i + len(v)] += v[:N - i]; active[i:i + len(v)] = 1
    if SANS_VOIX: voice[:] = 0; active[:] = 0
    music = np.zeros(N, np.float32); sfx = np.zeros(N, np.float32)
    # nappe douce (accords Ré mineur – Si bémol – Fa – Do) + battement léger, plus présent sur la carte de fin
    beat = 60 / 100; bar = (t_all / (4 * beat)).astype(int) % 4
    chords = [[146.83, 174.61, 220.0], [116.54, 146.83, 174.61], [130.81, 174.61, 220.0], [130.81, 164.81, 196.0]]
    pad = np.zeros(N)
    for j in range(3):
        f = np.array([ch[j] for ch in chords])[bar]
        pad += np.sin(2 * np.pi * np.cumsum(f) / SR) + .35 * np.sin(2 * np.pi * np.cumsum(f * 2.002) / SR)
    pad *= .06 * (.8 + .2 * np.sin(2 * np.pi * t_all * .25))
    root = np.array([73.42, 58.27, 65.41, 65.41])[bar]
    sub = np.sin(2 * np.pi * np.cumsum(root) / SR) * .22 * np.exp(-((t_all % beat) / beat) * 2.5)
    music += (pad + sub).astype(np.float32)
    kn = int(.4 * SR); kt = np.arange(kn) / SR
    kick = (np.sin(2 * np.pi * np.cumsum(46 + 100 * np.exp(-kt / .03)) / SR) * np.exp(-kt / .14)).astype(np.float32)
    hn = int(.05 * SR); hat = (np.diff(rng.standard_normal(hn + 1)) * np.exp(-np.arange(hn) / (.012 * SR)) * .18).astype(np.float32)
    t = 0.0
    while t < DUR - .3:
        add(music, t, kick, .55); add(music, t + beat / 2, hat); t += beat
    # whoosh sur chaque coupe
    wn = int(.6 * SR); wt = np.linspace(0, 1, wn)
    for tc in c["c"]:
        noise = rng.standard_normal(wn); k = np.maximum(2, (30 - 26 * np.sin(np.pi * wt)).astype(int))
        cs = np.cumsum(np.concatenate([[0], noise])); idx = np.arange(wn); lo = np.maximum(0, idx + 1 - k)
        w = (cs[idx + 1] - cs[lo]) / k * np.sin(np.pi * wt) ** 2 * 1.5
        add(sfx, tc - .35, w.astype(np.float32))
    # montée + impact grave sur la carte de fin
    te = c["e"]; rn = int(1.0 * SR); rt = np.arange(rn) / rn
    riser = (np.convolve(rng.standard_normal(rn), np.ones(6) / 6, "same") * rt ** 2 * .3 + np.sin(2 * np.pi * np.cumsum(220 + 700 * rt ** 2) / SR) * rt ** 2 * .08).astype(np.float32)
    add(sfx, te - 1.0, riser)
    im = int(.9 * SR); it = np.arange(im) / SR
    boom = (np.sin(2 * np.pi * np.cumsum(38 + 70 * np.exp(-it / .03)) / SR) * np.exp(-it / .35)).astype(np.float32)
    add(sfx, te + .05, boom, .9)
    duck = np.convolve(active, np.ones(int(.15 * SR)) / int(.15 * SR), "same")
    gain = .42 - .25 * duck
    fade = np.clip(np.minimum(t_all / .1, (DUR - t_all) / .8), 0, 1)
    mix = np.tanh((voice + music * gain + sfx * .5) * 1.1) * .89 * fade
    pcm = (np.clip(np.stack([mix, mix], 1), -1, 1) * 32767).astype(np.int16)
    with wave.open(f"audio/{name}/mix-sans-voix.wav" if SANS_VOIX else f"audio/{name}/mix.wav", "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print(name, "ok", DUR, "s")
