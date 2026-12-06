# Bande son : voix off + rythmique synthétique + bruitages, mixés en audio/mix.wav (44,1 kHz stéréo)
import json, os, subprocess, wave, numpy as np
SANS_VOIX = os.environ.get('SANSVOIX') == '1'  # SANSVOIX=1 : même musique et bruitages, sans voix off -> mix-sans-voix.wav
SR, DUR = 44100, 30.0
N = int(SR * DUR)
VOIX = {"hook": 0.25, "brand": 3.75, "cv": 7.85, "vinted": 13.95, "pro": 20.15, "cta": 25.25}
WIPES = [3.6, 7.6, 13.7, 19.9, 25.0]
IMPACTS = [0.62, 2.02, 8.65, 17.12, 20.85, 25.6, 25.72, 25.84]
rng = np.random.default_rng(7)

def load(path):  # voix traitée par ffmpeg (passe-haut, présence, compression) → float 44,1 kHz mono
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-af",
        "highpass=f=90,equalizer=f=3200:t=q:w=1.2:g=4,equalizer=f=250:t=q:w=1:g=-2,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=2.2",
        "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()

voice = np.zeros(N, np.float32); active = np.zeros(N, np.float32)
for k, t in VOIX.items():
    v = load(f"audio/{k}.wav"); i = int(t * SR)
    voice[i:i + len(v)] += v[:N - i]; active[i:i + len(v)] = 1
if SANS_VOIX: voice[:] = 0; active[:] = 0

def env_exp(n, tau): return np.exp(-np.arange(n) / (tau * SR))
def add(buf, t, sig, gain=1.0):
    i = int(t * SR)
    if i >= N: return
    buf[i:i + len(sig)] += gain * sig[:N - i]

music = np.zeros(N, np.float32); sfx = np.zeros(N, np.float32)
BPM = 118; beat = 60 / BPM
# kick
kn = int(.4 * SR); tt = np.arange(kn) / SR
kick = np.sin(2 * np.pi * np.cumsum(48 + 110 * np.exp(-tt / .03)) / SR) * env_exp(kn, .13)
# charleston
hn = int(.06 * SR); hat = np.diff(rng.standard_normal(hn + 1)).astype(np.float32) * env_exp(hn, .015) * .25
# basse et nappe : Am – F – C – G (une mesure = 4 temps)
roots = [55.0, 43.65, 65.41, 49.0]
chords = [[220, 261.63, 329.63], [174.61, 220, 261.63], [196, 261.63, 329.63], [196, 246.94, 293.66]]
t_all = np.arange(N) / SR
bar = (t_all / (4 * beat)).astype(int) % 4
root = np.array(roots)[bar]
eighth = (t_all % (beat / 2)) / (beat / 2)
bass = np.sin(2 * np.pi * np.cumsum(root) / SR) * np.exp(-eighth * 3.5) * .35
pad = np.zeros(N)
for j in range(3):
    f = np.array([c[j] for c in chords])[bar]
    pad += np.sin(2 * np.pi * np.cumsum(f) / SR) + .5 * np.sin(2 * np.pi * np.cumsum(f * 2.003) / SR)
pad *= .05 * (0.75 + .25 * np.sin(2 * np.pi * t_all * .5))
music += (bass + pad).astype(np.float32)
t = 0.0
while t < DUR - .2:
    if not (3.35 < t < 3.75 or 24.3 < t < 25.0):  # petites pauses avant la marque et le final
        add(music, t, kick, .9)
    add(music, t + beat / 2, hat, 1.0)
    t += beat
# montée avant le final
rn = int(1.4 * SR); rt = np.arange(rn) / rn
riser = rng.standard_normal(rn) * rt ** 2 * .35
riser = np.convolve(riser, np.ones(8) / 8, "same") + np.sin(2 * np.pi * np.cumsum(200 + 900 * rt ** 2) / SR) * rt ** 2 * .12
add(sfx, 23.6, riser.astype(np.float32))
# whoosh sur les volets
wn = int(.75 * SR); wt = np.linspace(0, 1, wn)
for tw in WIPES:
    noise = rng.standard_normal(wn)
    k = np.maximum(2, (40 - 34 * np.sin(np.pi * wt)).astype(int))  # filtre qui s'ouvre puis se referme
    cs = np.cumsum(np.concatenate([[0], noise]))
    idx = np.arange(wn); lo = np.maximum(0, idx - k)
    sm = (cs[idx + 1] - cs[lo + 1 - 1 + 0]) / k
    w = sm * np.sin(np.pi * wt) ** 2 * 1.4
    add(sfx, tw - .4, w.astype(np.float32))
# impacts
im = int(.5 * SR); it = np.arange(im) / SR
boom = (np.sin(2 * np.pi * np.cumsum(40 + 80 * np.exp(-it / .02)) / SR) * env_exp(im, .16)
        + rng.standard_normal(im) * env_exp(im, .012) * .3)
for ti in IMPACTS: add(sfx, ti - .02, boom.astype(np.float32), .7)

# mixage : la musique baisse quand la voix parle (ducking lissé)
duck = np.convolve(active, np.ones(int(.15 * SR)) / int(.15 * SR), "same")
mus_gain = (0.42 - 0.24 * duck)
fade = np.clip(np.minimum(t_all / .15, (DUR - t_all) / 1.2), 0, 1)
mix = (voice * 1.0 + music * mus_gain + sfx * .55) * fade
mix = np.tanh(mix * 1.1) * .89
st = np.stack([mix, mix], 1)
st[:, 0] += (music * mus_gain * .08 * np.sin(t_all * 1.3)).astype(np.float32) * fade  # léger élargissement stéréo
pcm = (np.clip(st, -1, 1) * 32767).astype(np.int16)
with wave.open("audio/mix-sans-voix.wav" if SANS_VOIX else "audio/mix.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("ok, crête", float(np.abs(mix).max()))
