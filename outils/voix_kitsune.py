"""Répliques de Red Kitsune, dites par Kokoro-82M (Apache 2.0). pip install kokoro-onnx soundfile
Usage : python outils/voix_kitsune.py DOSSIER_DU_MODELE DOSSIER_DE_SORTIE"""
import sys,os,soundfile as sf
from kokoro_onnx import Kokoro
M,S=sys.argv[1:3];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');os.makedirs(S,exist_ok=True)
for n,t in dict(suivant='Next.',lent='Too slow.',previsible='Predictable.',net='A clean cut.',fini='It is done.',attendu='As expected.',jamais='You were never a match.',cours='Run, then.',precis='Precision. Nothing more.',insuffisant='Insufficient.',peur='Is that fear?').items():
    x,sr=k.create(t,voice='bf_emma',speed=.96,lang='en-gb');sf.write(f'{S}/{n}.wav',x,sr)
