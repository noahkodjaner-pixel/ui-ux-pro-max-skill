# Voix off (Piper, voix « siwis », CC-BY 4.0) : python3 voix.py <dossier_modele> [vidéos…]
import json, sys, wave, os
from piper import PiperVoice
from piper.config import SynthesisConfig
v = PiperVoice.load(os.path.join(sys.argv[1], "fr-siwis-medium.onnx"))
cfg = SynthesisConfig(length_scale=0.9, noise_scale=0.6, noise_w_scale=0.8)
textes = json.load(open("textes.json")); seul = sys.argv[2:]
durees = json.load(open("audio/durees.json")) if os.path.exists("audio/durees.json") else {}
for vid, lignes in textes.items():
    if seul and vid not in seul: continue
    os.makedirs(f"audio/{vid}", exist_ok=True); durees[vid] = {}
    for nom, t in lignes:
        p = f"audio/{vid}/{nom}.wav"
        with wave.open(p, "wb") as w: v.synthesize_wav(t, w, syn_config=cfg)
        with wave.open(p) as w: durees[vid][nom] = round(w.getnframes() / w.getframerate(), 3)
json.dump(durees, open("audio/durees.json", "w"), indent=1); print(json.dumps(durees))
