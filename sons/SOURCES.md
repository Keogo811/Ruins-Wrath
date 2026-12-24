# Sources des sons

Tous les enregistrements de départ sont en CC0 (domaine public). `banque.ogg` est monté par `outils/montage.py`, qui les découpe, les superpose et les traite. `banque.json` donne la position de chaque extrait.

## Armes à feu, chargeur, culasse

Free Firearms SFX Library, Ben Jaszczak (Still North Media), CC0. Copie utilisée : https://github.com/buddingmonkey/FreeFirearmsSFXLibrary

Chaque coup de feu superpose un M1911 ou un Walther PPQ pris de près, l'écho d'un M1911 pris à distance et le corps grave d'un Winchester Model 12. Le rechargement vient du M1911 : chargeur retiré, chargeur inséré, culasse.

## Pierre, métal, pas

Impact Sounds, Kenney (kenney.nl), CC0. Copie utilisée : https://github.com/Boyquotes/kenney-impact-sounds-for-godot

## Lames, coups, éclats

Extraits découpés par le projet Conquest (https://github.com/hoffspot/conquest, code sous licence Apache 2.0) à partir de ces enregistrements :

| Titre | Auteur | Page | Licence |
|---|---|---|---|
| Sabre Swing | Ben Jaszczak & Brian Nelson (Still North Media) | https://opengameart.org/content/medieval-sound-effects-weapon-textures | CC0 |
| Hits & Fight - Dodge | Vrymaa | https://freesound.org/people/Vrymaa/sounds/753428/ | CC0 |
| Sabre Norse Sword Blade on Blade | Ben Jaszczak & Brian Nelson (Still North Media) | https://opengameart.org/content/medieval-sound-effects-weapon-impacts | CC0 |
| Power Kick, Body Impact, 7x | Kinoton | https://freesound.org/people/Kinoton/sounds/586841/ | CC0 |
| Face Punch, Body Impact, 4x | Kinoton | https://freesound.org/people/Kinoton/sounds/503277/ | CC0 |
| Magic Fire Spell Movement | TheLittleCrow | https://freesound.org/people/TheLittleCrow/sounds/761330/ | CC0 |
| Rocks - hits | JoseDu | https://freesound.org/people/JoseDu/sounds/328926/ | CC0 |
| 50 CC0 Sci-Fi SFX (explosion_02) | rubberduck | https://opengameart.org/content/50-cc0-sci-fi-sfx | CC0 |
| 80 CC0 creture SFX #2 (stomp_01) | rubberduck | https://opengameart.org/content/80-cc0-creture-sfx-2 | CC0 |
| Electricity Game Sound Pack (deathboom) | faxcorp | https://opengameart.org/content/electricity-game-sound-pack | CC0 |
| Bag of chainmail chunks | kermite607 | https://freesound.org/people/kermite607/sounds/361798/ | CC0 |

## Ombres et golems

Repris de la banque de Low Ruins (https://github.com/Keogo811/Low-Ruins, `sons/SOURCES.md`), toute en CC0 : Fresh Meat (Paul Wortmann), Zomby sfx pack (saturn91), Insect sounds, SkeletonSFXShortPack, RPG Audio (Kenney). Le fusil des soldats vient du Mosin-Nagant de la Free Firearms SFX Library.

## Voix

`voix.ogg` est monté par `outils/voix.py`. Les enregistrements de départ sont en CC0, publiés sur OpenGameArt et repris de ces copies : https://github.com/zuujis-cc0/opengameart-sound-effect-8, `-10` et `-11`.

| Combattant | Source | Auteur | Page |
|---|---|---|---|
| Brother | Aucune voix. Bruits de masque à gaz synthétisés, avec le souffle de Breathing Tired | mikeask | https://opengameart.org/content/breathing-tired |
| Rogue Cuman | Orc Voice, Demon Voice, passées dans un heaume | Tim Rockk | https://opengameart.org/content/orc-voice, https://opengameart.org/content/demon-voice |
| Red Kitsune, efforts et blessures | Female RPG Voice Starter Pack, Voice Clip Packs for Visual Novels and RPGs | cicifyre | https://opengameart.org/content/female-rpg-voice-starter-pack |
| Red Kitsune, répliques | Voix de synthèse Kokoro-82M, voix `bf_emma` (`outils/voix_kitsune.py`) | hexgrad, licence Apache 2.0 | https://github.com/thewh1teagle/kokoro-onnx |

Le souffle dans les masques est synthétisé par `outils/voix.py`.

## Ouverture

`recit.ogg` est monté par `outils/recit.py`, à partir d'enregistrements en CC0 : Ambient Bird Sounds (isaiah658), Park Ambiences (Thimras), Heartbeat et Ghost breath (qubodup) (OpenGameArt, copies `-8`, `-10` et `-12` de https://github.com/zuujis-cc0), et Impact Sounds de Kenney pour le verre et la pierre. Les grondements, la chute et le timbre du fantôme sont synthétisés.

## Refaire la banque

```
git clone https://github.com/buddingmonkey/FreeFirearmsSFXLibrary
git clone https://github.com/Boyquotes/kenney-impact-sounds-for-godot
git clone https://github.com/hoffspot/conquest
git clone https://github.com/Keogo811/Low-Ruins
python outils/montage.py DOSSIER_DES_COPIES
```

Il faut Python avec numpy et scipy, et ffmpeg.
