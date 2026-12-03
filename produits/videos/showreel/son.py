# Bande son du showreel (synthèse numpy, 128 BPM, calée sur les 8 scènes) : python3 son.py -> mix.wav
import numpy as np, wave, subprocess, os
SR = 44100; DUR = 15.0; N = int(SR * DUR); BPM = 128; B = 60 / BPM; BAR = 4 * B
rng = np.random.default_rng(7); T = np.arange(N) / SR
HERE = os.path.dirname(os.path.abspath(__file__))


def env(n, a=.002, d=.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)


def add(buf, t, sig, g=1.0):
    i = int(round(t * SR))
    if i < 0:
        sig = sig[-i:]; i = 0
    if i < N:
        m = min(len(sig), N - i); buf[i:i + m] += g * sig[:m]


def lp(sig, fc, order=2):
    F = np.fft.rfft(sig); f = np.fft.rfftfreq(len(sig), 1 / SR)
    return np.fft.irfft(F / (1 + (f / fc) ** (2 * order)) ** .5, len(sig))


def hp(sig, fc, order=2):
    F = np.fft.rfft(sig); f = np.fft.rfftfreq(len(sig), 1 / SR) + 1e-9
    return np.fft.irfft(F / (1 + (fc / f) ** (2 * order)) ** .5, len(sig))


def saw(freq, n, ph=0.0):
    p = (ph + np.cumsum(np.full(n, freq) if np.isscalar(freq) else freq) / SR) % 1
    return 2 * p - 1


def note(m):
    return 440 * 2 ** ((m - 69) / 12)


drums = np.zeros(N); bass = np.zeros(N); synth = np.zeros(N); fx = np.zeros(N); send = np.zeros(N); side = np.ones(N)

# --- kick + sidechain
kn = int(.45 * SR); kt = np.arange(kn) / SR
KICK = np.sin(2 * np.pi * np.cumsum(45 + 140 * np.exp(-kt / .025)) / SR) * np.exp(-kt / .18) + .3 * np.exp(-kt / .004) * rng.standard_normal(kn) * .3
KICK = np.tanh(KICK * 1.6)
kicks = [k * B for k in range(28)] + [28 * B]
for t0 in kicks:
    add(drums, t0, KICK, .95)
    i = int(t0 * SR); m = min(int(.3 * SR), N - i)
    side[i:i + m] = np.minimum(side[i:i + m], 1 - .75 * np.exp(-np.arange(m) / SR / .09))

# --- clap
cn = int(.35 * SR)
cl = hp(rng.standard_normal(cn), 900) * env(cn, .001, .09)
CLAP = np.zeros(cn + 800); [CLAP.__setitem__(slice(o, o + cn), CLAP[o:o + cn] + cl * g) for o, g in [(0, .6), (260, .7), (560, 1)]]
for k in range(4, 28):
    if k % 2 == 1:
        add(drums, k * B, CLAP, .55); add(send, k * B, CLAP, .25)

# --- charleston
hn = int(.06 * SR); HAT = hp(rng.standard_normal(hn), 7000, 3) * env(hn, .0005, .018)
OHAT = hp(rng.standard_normal(int(.25 * SR)), 6000, 3) * env(int(.25 * SR), .001, .08)
for s in range(0, 112):
    t0 = s * B / 4; bar = int(t0 / BAR)
    if bar == 0 and s % 2 == 0 and s % 4 == 2:
        add(drums, t0, OHAT, .25)
    elif 1 <= bar <= 6:
        if s % 4 == 2: add(drums, t0, OHAT, .3)
        else: add(drums, t0, HAT, .22 if s % 2 else .12)

# --- basse (La m – Fa – Do – Sol) en croches, sidechainée
roots = [45, 41, 48, 43, 45, 41, 48, 43]
for s in range(8, 56):
    t0 = s * B / 2; bar = int(t0 / BAR)
    r = roots[bar] + (12 if s % 4 == 3 else 0)
    n = int(B / 2 * SR * .95); f = note(r)
    sig = .6 * saw(f, n) + .5 * np.sin(2 * np.pi * f * np.arange(n) / SR)
    add(bass, t0, sig * env(n, .003, .16))
bass = lp(bass, 900) * side

# --- accords « supersaw » en stabs sur chaque mesure (+ pad final)
chords = [[57, 60, 64, 69], [53, 57, 60, 65], [55, 60, 64, 67], [55, 59, 62, 67], [57, 60, 64, 69], [53, 57, 60, 65], [55, 60, 64, 67], [57, 60, 64, 69, 72]]
for b in range(1, 8):
    t0 = b * BAR; n = int((BAR if b < 7 else DUR - t0) * SR)
    sig = np.zeros(n)
    for m in chords[b]:
        for d in (-.12, 0, .11):
            sig += saw(note(m + d), n, rng.random())
    e = env(n, .004, .35 if b < 7 else 1.4)
    if b < 7:  # stabs rythmiques : temps 1 et contre-temps du 3
        for off in (1.5 * B, 2.5 * B):
            i = int(off * SR); m2 = n - i; e[i:] += env(m2, .003, .12) * .7
    add(synth, t0, sig * e / 9)
synth = lp(synth, 2600) * (.35 + .65 * side)
add(send, 0, synth, .35)

# --- scène 1 : coups sur chaque lettre (montée de hauteur)
for i in range(6):
    t0 = .47 + i * .17; n = int(.3 * SR); tt = np.arange(n) / SR
    tone = np.sin(2 * np.pi * np.cumsum(note(57 + i * 2) * (1 + .8 * np.exp(-tt / .02))) / SR)
    hit = tone * env(n, .001, .08) + hp(rng.standard_normal(n), 2000) * env(n, .001, .03) * .5
    add(fx, t0, hit, .55); add(send, t0, hit, .3)
# souffle aspiré vers l'écrasement en ligne
n = int(.45 * SR); add(fx, 1.45, hp(rng.standard_normal(n), 3000) * np.linspace(0, 1, n) ** 3 * .35)

# --- crash + boom à chaque changement de scène
cn2 = int(1.6 * SR); CRASH = hp(rng.standard_normal(cn2), 5000, 2) * env(cn2, .001, .45)
bn = int(1.2 * SR); bt = np.arange(bn) / SR; BOOM = np.sin(2 * np.pi * np.cumsum(32 + 90 * np.exp(-bt / .05)) / SR) * np.exp(-bt / .45)
for b in range(1, 8):
    add(fx, b * BAR, CRASH, .22); add(send, b * BAR, CRASH, .1)
    if b in (1, 3, 4, 7): add(fx, b * BAR, BOOM, .7 if b < 7 else 1.0)

# --- scène 3 (tunnel) : vrombissement qui monte + flash blanc
t0 = 2 * BAR; n = int(BAR * SR); tt = np.arange(n) / n
sw = lp(rng.standard_normal(n), 400) * 0 + hp(rng.standard_normal(n), 300) * tt ** 2 * .25
sw += saw(80 + 900 * tt ** 2, n) * .05 * tt
add(fx, t0, lp(sw, 6000))
n = int(.5 * SR); add(fx, 3 * BAR, hp(rng.standard_normal(n), 1500) * env(n, .001, .12), .5)

# --- scène 4 (particules) : arpège scintillant + explosion
arp = [69, 72, 76, 81, 84, 81, 76, 72]
for s in range(16):
    t0 = 3 * BAR + s * B / 4; n = int(.35 * SR); f = note(arp[s % 8] + (12 if s >= 8 else 0))
    bell = (np.sin(2 * np.pi * f * np.arange(n) / SR) + .3 * np.sin(2 * np.pi * f * 2.76 * np.arange(n) / SR)) * env(n, .001, .1)
    add(synth, t0, bell, .12); add(send, t0, bell, .12)
n = int(.9 * SR); add(fx, 3 * BAR + 1.42, hp(rng.standard_normal(n), 400) * env(n, .002, .25), .5); add(fx, 3 * BAR + 1.42, BOOM, .5)

# --- scène 5 (rythme) : toms sur chaque rotation
for k in range(4):
    t0 = 4 * BAR + k * B; n = int(.4 * SR); tt = np.arange(n) / SR
    tom = np.sin(2 * np.pi * np.cumsum(note(50 - k * 3) * (1 + 1.2 * np.exp(-tt / .015))) / SR) * env(n, .001, .14)
    add(drums, t0 + B / 2, tom, .5)

# --- scène 6 (data) : petits « pings » d'interface
for i, dt in enumerate([.05, .13, .21, .29, .4, .6, .9, 1.2]):
    n = int(.18 * SR); f = note(84 + (i % 4) * 3)
    ping = np.sin(2 * np.pi * f * np.arange(n) / SR) * env(n, .001, .045)
    add(fx, 5 * BAR + dt, ping, .25); add(send, 5 * BAR + dt, ping, .15)

# --- scène 7 (montage) : glitch à chaque demi-temps + montée vers le logo
for c in range(8):
    t0 = 6 * BAR + c * B / 2; n = int(.07 * SR)
    sq = np.sign(np.sin(2 * np.pi * (200 + rng.random() * 1800) * np.arange(n) / SR)) * env(n, .001, .03)
    crush = np.repeat(rng.standard_normal(n // 30 + 1), 30)[:n] * env(n, .001, .04)
    add(fx, t0, (sq * .5 + crush * .6), .45)
n = int(1.6 * SR); tt = np.arange(n) / n
riser = hp(rng.standard_normal(n), 800) * tt ** 2.5 * .4 + np.sin(2 * np.pi * np.cumsum(200 + 1600 * tt ** 2) / SR) * tt ** 2 * .1
add(fx, 7 * BAR - 1.6, riser)

# --- scène 8 : impact, étincelles, pad
for i in range(10):
    t0 = 7 * BAR + .9 + i * .05; n = int(.6 * SR); f = note(84 + [0, 4, 7, 12, 16, 19, 24, 19, 16, 12][i])
    ch = np.sin(2 * np.pi * f * np.arange(n) / SR) * env(n, .001, .25)
    add(synth, t0, ch, .06); add(send, t0, ch, .12)

# --- réverb (convolution, queue de 1,8 s)
irn = int(1.8 * SR); IR = rng.standard_normal(irn) * np.exp(-np.arange(irn) / SR / .45); IR = lp(IR, 5000); IR /= np.abs(IR).sum() / 25
L2 = 1 << int(np.ceil(np.log2(N + irn)))
rev = np.fft.irfft(np.fft.rfft(send, L2) * np.fft.rfft(IR, L2), L2)[:N]

mix = drums * .9 + bass * .8 + synth * .9 + fx * .9 + rev * .35
fade = np.clip((DUR - T) / .35, 0, 1); mix *= fade
mix = np.tanh(mix * 1.2) * .95
st = np.stack([mix, np.concatenate([rev[200:], np.zeros(200)]) * .12 + mix], 1)
st /= np.abs(st).max() / .98
raw = os.path.join(HERE, 'raw.wav')
with wave.open(raw, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'loudnorm=I=-12:TP=-1:LRA=9', '-ar', str(SR), os.path.join(HERE, 'mix.wav')], check=True)
os.remove(raw)
print('OK mix.wav')
