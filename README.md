# Ruins Wrath

Jeu d'action 3D à la troisième personne, dans le navigateur. Trois combattants masqués affrontent des statues et des géants de pierre dans un monde en ruines.

Prototype. Clavier et souris.

## Jouer en local

Le jeu utilise des modules : il lui faut un petit serveur local.

```
python -m http.server 8000
```

Puis ouvrir `http://localhost:8000`. Three.js 0.170 est chargé depuis jsDelivr.

## Commandes

| Touche | Action |
|---|---|
| Z Q S D ou flèches | Marcher |
| Maj, maintenu | Courir |
| Souris | Regarder, viser |
| Espace | Saut, double saut |
| Même direction, deux fois | Esquive |
| R | Recharger (automatique quand le chargeur de dix balles est vide) |
| Clic gauche | Tir |
| Clic droit | Enchaînement, plongeon en l'air |
| Les deux clics | Exécution d'une statue à genoux, sinon attaque spéciale |
| Échap, M | Pause, couper le son |

## Esquive parfaite et contre

1. Une statue qui attaque porte un cercle qui se referme sur elle.
2. Quand il devient jaune, il reste une demi-seconde : double-tape une direction, ou saute.
3. Le temps ralentit. Un clic droit lance la contre-attaque.

L'écran de pause propose un entraînement sans dégâts.

## Organisation

| Fichier | Rôle |
|---|---|
| `src/jeu.js` | Boucle, règles de combat, vagues, caméra |
| `src/heros.js` | Combattant du joueur, réglages par personnage (`REGLAGES`) |
| `src/ennemi.js` | Statues et géants |
| `src/mouvements.js` | Toutes les animations, écrites sous forme de partitions |
| `src/corps.js` | Squelette, cinématique inverse, inertie des tissus et des armes |
| `src/poses.js` | Fondus, visée, saut, esquive |
| `src/monde.js` | Arène, colonnes destructibles |
| `src/rendu3d.js`, `src/rendu.js` | Rendu dessin animé, contours, encre |
| `src/effets.js`, `src/sons.js`, `src/entrees.js` | Impacts, lecture des sons, clavier et souris |
| `sons/`, `outils/montage.py` | Banque de sons, ses sources et son montage |
| `atelier/` | Scripts Blender (Python) qui fabriquent les modèles, et leur optimisation |

## Auteurs

Hugo Kingkeomanivong (Keogo811) et Claude.

La morphologie de base des personnages vient de MakeHuman (CC0). Les armes viennent de Low Ruins. Les sons sont tous en CC0, voir `sons/SOURCES.md`.
