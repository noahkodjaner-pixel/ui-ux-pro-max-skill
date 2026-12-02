# Génère la voix off (une piste par phrase) avec Piper, voix française « siwis » (licence CC-BY 4.0)
# Usage : python3 voix.py <dossier_du_modele> <dossier_de_sortie>
import json, sys, wave
from piper import PiperVoice
from piper.config import SynthesisConfig
LIGNES = [
  ("hook",  "Tu galères à trouver un job… ou à gagner un peu d'argent en plus ?"),
  ("brand", "Découvre Le Filon : trois guides concrets, étape par étape."),
  ("cv",    "Un : le CV qui décroche des entretiens. Deux modèles prêts à remplir, et ta lettre de motivation."),
  ("vinted","Deux : l'achat-revente sur Vinntède. Où acheter, comment calculer ta marge, et des annonces qui vendent."),
  ("pro",   "Trois : passer en Vinntède Pro, pour en faire un vrai business, en règle."),
  ("cta",   "Téléchargement immédiat. Le lien est dans ma bio !"),
]
modele, sortie = sys.argv[1], sys.argv[2]
v = PiperVoice.load(f"{modele}/fr-siwis-medium.onnx")
cfg = SynthesisConfig(length_scale=0.9, noise_scale=0.6, noise_w_scale=0.8)
durees = {}
for nom, texte in LIGNES:
    with wave.open(f"{sortie}/{nom}.wav", "wb") as w:
        v.synthesize_wav(texte, w, syn_config=cfg)
    with wave.open(f"{sortie}/{nom}.wav") as w:
        durees[nom] = round(w.getnframes() / w.getframerate(), 3)
json.dump(durees, open(f"{sortie}/durees.json", "w"), indent=1)
print(durees, sum(durees.values()))
