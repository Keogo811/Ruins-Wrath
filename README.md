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
| Même direction, deux fois | Élan propre au combattant ; vers l'avant, face à un ennemi : charge |
| R | Recharger (automatique quand le chargeur de dix balles est vide) |
| Clic gauche | Tir |
| Clic droit | Enchaînement, parade au bon moment, plongeon en l'air |
| Les deux clics | Exécution d'une statue à genoux, sinon attaque spéciale |
| Échap, M | Pause, couper le son |

## Parade, esquive parfaite et contre

1. Une statue qui attaque porte un cercle qui se referme sur elle. Quand il devient jaune, il reste une demi-seconde.
2. De près : clic droit, ou élan vers elle. La parade est parfaite et le contre part aussitôt.
3. Sinon : double-tape une autre direction, ou saute. Le temps ralentit, puis un clic droit lance le contre.

L'écran de pause propose un entraînement sans dégâts : parades, enchaînements et exécutions à volonté, avec le nom de chaque mouvement. Une case permet d'afficher ces noms aussi dans l'arène.

Chaque combattant possède dix enchaînements, dix contres et dix exécutions, tirés au sort sans répétition.

## Organisation

| Fichier | Rôle |
|---|---|
| `src/jeu.js` | Boucle, règles de combat, vagues, caméra |
| `src/heros.js` | Combattant du joueur, réglages par personnage (`REGLAGES`) |
| `src/ennemi.js` | Statues et géants |
| `src/mouvements.js` | Toutes les animations, écrites sous forme de partitions |
| `src/duels.js` | Élans, charges, contres à deux et appuis en l'air de chaque combattant |
| `src/arts.js` | Techniques de chaque combattant, et ses 30 chorégraphies |
| `src/choregraphe.js` | Assemble les techniques : appuis, distances, réactions de la statue |
| `src/justesse.js` | Corrections mesurées pour que chaque coup touche (générées par `atelier/essais/juste.py`) |
| `src/corps.js` | Squelette, cinématique inverse, inertie des tissus et des armes |
| `src/poses.js` | Fondus, visée, saut, esquive |
| `src/monde.js` | Arène, colonnes destructibles |
| `src/rendu3d.js`, `src/rendu.js` | Rendu dessin animé, contours, encre |
| `src/effets.js`, `src/sons.js`, `src/entrees.js` | Impacts, lecture des sons, clavier et souris |
| `src/musique.js`, `musiques/` | Thèmes et fondus enchaînés |
| `sons/`, `outils/montage.py` | Banque de sons, ses sources et son montage |
| `atelier/` | Scripts Blender (Python) qui fabriquent les modèles, et leur optimisation |
| `atelier/essais/` | Essais automatiques et mesure des contacts (Playwright), à lancer depuis un dossier qui contient le jeu sous `jeu/` |
| `atelier/musique/` | Partitions et orchestre qui génèrent les musiques |

## Auteurs

Hugo Kingkeomanivong (Keogo811) et Claude.

La morphologie de base des personnages vient de MakeHuman (CC0). Les armes viennent de Low Ruins. Les sons sont tous en CC0, voir `sons/SOURCES.md`. Instruments des musiques : voir `musiques/SOURCES.md`.
