# Atelier

Les personnages et les statues sont fabriqués par des scripts Python avec Blender en module (`bpy`).

1. Installer `bpy`, `numpy`, `scipy`, `scikit-image`, et récupérer les données de MakeHuman (CC0, dossier `makehuman/data`).
2. Dans ce dossier : `mkdir -p out`, puis `MAKEHUMAN=chemin/vers/makehuman/data python brother.py` (ou `kitsune.py`, `cuman.py`, `statue.py`).
3. `npm install`, puis `node opt.mjs brother` : le modèle optimisé arrive dans `out/`, à copier dans `../modeles/`.

`armes/` contient les armes de Low Ruins, exportées en OBJ.
