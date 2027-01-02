# Ruins Wrath

Jeu d'action 3D à la troisième personne, dans le navigateur. Trois combattants masqués affrontent des statues, des soldats pétrifiés, des golems et des ombres dans un monde en ruines.

![Ruins Wrath](img/accueil.jpg)

**[Jouer dans le navigateur](https://keogo811.github.io/Ruins-Wrath/)** : gratuit, sans installation. Il faut un clavier, une souris et une carte graphique ; un casque aide. Le jeu est violent.

| | |
|---|---|
| ![Red Kitsune exécute deux statues](docs/kitsune.webp) | ![Brother ouvre la phalange à coups de parades](docs/phalange.webp) |
| ![Le Champion contre Red Kitsune](docs/champion.webp) | ![Exécution d'un géant](docs/geant.webp) |
| ![Duel entre Red Kitsune et Rogue Cuman](docs/duel.webp) | ![Exécution à deux : Brother tient, Kitsune passe](docs/ensemble.webp) |
| ![La Fileuse relève deux morts, puis Brother lui arrache son lasso](docs/fileuse.webp) | ![Au loin, les phares se rallument, et le ciel ouvre les yeux](docs/phare.webp) |
| ![De l'autre côté de la glace, leurs reflets obéissent, mal](docs/miroir.webp) | ![Red Kitsune court sur une main géante et la fend](docs/mains.webp) |
| ![La Porcelaine éclate, son coeur reste en l'air](docs/porcelaine.webp) | ![Un, deux, trois : l'oeil s'ouvre](docs/un-deux-trois.webp) |
| ![La Voilée : douze épées se referment en cercle, puis elle passe au travers](docs/voilee.webp) | ![Les mains d'ombre de Saturne, puis sa faux tourne](docs/saturne.webp) |
| ![Le Temple passe par-dessus Brother, puis sort de terre](docs/temple.webp) | ![Red Kitsune, trois ennemis, un seul trait](docs/groupe.webp) |
| ![Stone Brother relève la tête](docs/stone-brother.webp) | ![Le matin, puis l'éclat de verre : dedans, il est seul](docs/matin.webp) |
| ![Brother monte sur le Taureau en pleine charge](docs/escalade.webp) | ![Le Temple déroule son tapis](docs/evolution/61-le-temple-invite.jpg) |

**Start** lance l'ouverture, puis la campagne ; elle reprend à la dernière étape atteinte (**Continue**), et **Chapters** ouvre n'importe lequel des huit chapitres. **The Crossing** (la Traversée) se joue avec une seule vie : un pacte à signer toutes les deux vagues, un score, un bilan. **Arena** propose trente-cinq vagues d'ennemis avec les trois combattants, sans enjeu. **Duel** oppose deux combattants, l'adversaire mené par l'ordinateur, ou un combattant et l'un des sept maîtres du jeu. **Feats** liste les exploits et les couleurs qu'ils ouvrent. **Trailer** montre le jeu en une minute et demie, filmée avec le moteur du jeu. Le jeu est en anglais ; un bouton du menu le passe en français.

La bande-annonce est filmée dans le moteur du jeu, avec un extrait de partie, interface comprise. Le jeu en vidéo : [bande-annonce, première partie](video/vitrine-1.mp4), [seconde partie](video/vitrine-2.mp4), [un combat maîtrisé](video/maitrise-en.mp4).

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
| Les deux clics | Exécution d'un ennemi à genoux ou en panique, sinon attaque spéciale (un cran de fureur) |
| E | À deux, dans la campagne : changer de héros |
| V | Montage vidéo des meilleurs moments |
| Échap, M | Pause, couper le son |

## Parade, esquive parfaite et contre

1. Une statue qui attaque porte un cercle qui se referme sur elle. Quand il devient jaune, il reste une demi-seconde.
2. De près : clic droit, ou élan vers elle. La parade est parfaite et le contre part aussitôt.
3. Sinon : double-tape une autre direction, ou saute. Le temps ralentit, puis un clic droit lance le contre.

L'écran de pause propose un entraînement sans dégâts : parades, enchaînements et exécutions à volonté, avec le nom de chaque mouvement. Une case permet d'afficher ces noms aussi dans l'arène.

Chaque combattant possède une quinzaine d'enchaînements, autant de contres et une vingtaine d'exécutions, tirés au sort sans répétition.

## Exécutions brutales

Sept de ces exécutions ont leur caméra et leurs ralentis réglés à la main ; les quatre premières démembrent.

| Brother | Red Kitsune | Rogue Cuman |
|---|---|---|
| Tir au pigeon | Trois pétales | But ! |
| Coup de main | Au bout de la lame | Arrête de te frapper |
| Échine | Sans un regard | À bout de bras |
| Semelle | Kaishaku | Les yeux dans les yeux |
| Le sculpteur | Le bruit du fourreau | Prenez place |
| Par la grande porte | Piqué du faucon | Soir de fête |
| Fin de contrat | Mille aiguilles | Derviche |

![Le sculpteur](docs/sculpteur.webp) ![Le bruit du fourreau](docs/fourreau.webp)

- Une tête bottée ou un bouclier lancé frappe les ennemis sur sa trajectoire. Les murs l'arrêtent.
- Un porteur de bouclier peut finir par le sien ; Kitsune, elle, rend la lance.
- **À plusieurs** : quand deux ou trois ennemis ordinaires sont serrés, l'exécution les prend ensemble, jamais plus de trois. Deux scènes par combattant : Boule de quilles et Présentations, Trois pour un trait et La ronde, Fléau et Embrassade.
- Quand il ne reste plus assez d'ombres, la Marée se fond en une Ombre-mère qui se bat debout. L'achever les emporte toutes. (En Facile, elle est déjà à genoux.)
- La Grappe à genoux se fait arracher le cœur.
- Une statue tuée sans exécution perd parfois sa tête ou un bras.

Un clic net pendant le jaune pare. Marteler le bouton ne pare jamais, et un coup reçu coupe l'enchaînement. La parade renvoie les balles au tireur et fend les blocs lancés par les golems.

## L'ouverture

Suite de la bonne fin de Low Ruins. L'ouverture commence sans un mot : Brother traverse son monde changé en pierre, derrière le fantôme de sa soeur, et ne s'arrête que pour les ombres et l'oeil. L'oeil s'enfuit, il s'y accroche. La ville où il arrive est encore en vie, ses habitants aussi ; ils se figent derrière lui. Un seul chemin, huit étapes.

Chaque étape demande une seule chose nouvelle. Une consigne courte donne la touche, le geste et sa raison ; elle devient dorée quand c'est réussi.

| Étape | Situation | Consignes |
|---|---|---|
| La cour | Une ombre penchée sur lui, puis une statue hors de portée | Frappe, avance, fonce |
| La rue | La pierre avance plus vite qu'un marcheur et prend de la vie, deux ombres en hauteur | Cours, tire |
| Le passage | Cinq duels, un seul adversaire à la fois | Pare deux fois, esquive et contre deux fois, puis esquive un coup rouge, que rien ne pare |
| Le souvenir | Le film d'un combat maîtrisé | Aucune : on regarde ce que Brother sait faire |
| La place | Une onde de pierre lui prend la moitié de sa vie, puis la foule se réveille | Achève pour reprendre de la vie, dirige tes coups, renvoie une balle, alterne esquive et coup, attaque spéciale, enchaîne les exécutions, ne les lâche pas |
| Le vide | La rue s'est effondrée | Saute, cours sur le mur, rebondis, grimpe |
| La terrasse | L'oeil se lève au-dessus de la ville | Aucune : on regarde |
| Le parvis | Un colosse cuirassé, sauf à la nuque | Saute sur lui, frappe sa nuque, saute quand il se secoue |

- La première fois, le temps s'arrête jusqu'au bon geste. La deuxième, il ralentit. Ensuite, plus d'aide.
- Deux coups reçus de suite : l'aide revient pour l'attaque suivante. Deux morts à la même étape : les ennemis passent en facile jusqu'à la suivante.
- Des lycoris rouges poussent devant le joueur, sur le chemin et sur les murs qui portent, puis tombent en poussière derrière lui. Une touffe marque la nuque du colosse.
- Entrée passe une scène.

## La campagne

Après l'ouverture, une cité antique : port, marché, agora, voie sacrée, temple. Puis le ciel, et ce qui regarde derrière. « Continuer » reprend à la dernière étape atteinte ; l'écran des chapitres montre leur difficulté et la meilleure note obtenue.

La campagne se durcit d'un chapitre à l'autre : coups plus rapides, fenêtres de parade plus courtes, plus d'attaquants à la fois, moins de soins, des ennemis qu'on effraie moins et qui tiennent leurs attaques sous les coups. À partir du chapitre VI, la vague suivante n'attend plus la fin de la précédente. Mourir dans la seconde moitié d'un combat ne fait pas refaire les premières vagues.

| Chapitre | On joue | Ce qui s'y passe |
|---|---|---|
| II. La bête | Brother, trois combats | La cité se change en pierre et Brother y est lâché. Statues, ombres, gardes, civils : il ne fait aucune différence |
| III. La voyageuse | Personne, tout se regarde | Quelques heures plus tôt, Kitsune débarque un jour de fête. L'oeil s'ouvre, la pierre remonte du large, un rocher tombe. Elle y trouve des soldats figés, un pistolet, et s'équipe |
| III. Protège-les | Red Kitsune, trois combats | L'agora, le marché, le port. Les statues poursuivent les civils : une flèche rouge désigne celui qui va être rattrapé. S'ils tombent tous, le combat reprend au début. À la fin, elle voit Brother, et elle charge |

| IV. Le malentendu | Brother ou Red Kitsune, au choix | On prend un côté, au bouton gauche ou droit. Le duel ne se termine pas : quelqu'un, que seul Brother voit, est assis entre les lames. Puis la rue se réveille, et il faut se battre dos à dos |
| V. Un, deux, trois | Les deux, touche E | La chaussée du phare, sur une mer de pierre. L'oeil ferme les paupières, compte, les rouvre : ce qui bouge est frappé, et tout le monde se fige, ennemis compris. Au bout, le Champion |
| VI. Le ciel cassé | Les deux | La petite soeur marche dans le vide, et des éclats de ciel montent sous ses pas. Là-haut, des yeux balaient les plateformes de lumière : s'y attarder blesse, y attirer un ennemi le pétrifie. L'un d'eux ne balaie pas, il suit |
| VII. Le miroir | Red Kitsune, puis Brother | Une glace, et leurs reflets qui n'imitent pas très bien. Chacun affronte le sien, quatre vies |
| VIII. Les Mains | Les deux | Ils sautent dans la pupille. Quatre vagues sur l'iris, puis les mains de l'oeil : poing, paume, balayage, pichenette, doigts, claque. Ensemble, elles prient, claquent des doigts, tirent les fils de pantins et dirigent une roue de mains noires. Paré, un poing s'ouvre ; à terre, une main s'exécute. Il en repousse |

À deux, celui qu'on ne joue pas se bat seul et récupère ; si le joueur tombe, l'autre prend sa place. Achever un ennemi quand le partenaire est proche peut déclencher une exécution à deux.

![Cible levée](docs/cible-levee.webp) ![La charge](docs/charge.webp)

Chaque chapitre joué d'un bout à l'autre reçoit une note, affichée dans l'écran des chapitres. Les scènes se comprennent sans dialogue : Brother respire, les civils ne parlent pas, Kitsune dit un mot. Les combats qu'elle livre avant de trouver le pistolet se jouent seuls, avec les vraies exécutions du jeu. Entrée passe une scène.

![Une proue, des cheveux et du vent](docs/cheveux.webp) ![Le garde rend son salut](docs/salut.webp) ![Chaque étal a quelque chose pour elle](docs/offrandes.webp)

## Parcours

Tout s'enclenche seul, sans touche dédiée.

- Sauter contre un mur en gardant la direction : course sur le mur. Espace repart du mur et rend le double saut.
- Depuis un mur, ou juste après l'avoir quitté : clic droit, élan vers l'avant ou les deux clics fondent sur l'ennemi visé.
- Courir droit dans un mur ou une colonne : montée, puis rétablissement au sommet.
- Courir vers un obstacle bas : franchissement.
- Sauter vers un golem ou un colosse : escalade jusqu'aux épaules. Clic droit plante l'arme, clic gauche tire, Espace repart. Le géant finit par s'ébrouer : le cercle jaune prévient.

## Cadence

Alterner esquives et coups sans temps mort fait monter la cadence, jusqu'à six. Chaque palier ajoute 10 % de dégâts et accélère les exécutions. Un coup part avant la fin de l'esquive. La direction tenue choisit la cible : on passe d'un ennemi à l'autre sans s'arrêter. Être touché remet la cadence à zéro.

## Style

Une lettre, de D à W, monte quand on varie : parades, esquives, contres, enchaînements différents, exécutions. Répéter la même chose rapporte de moins en moins, être touché fait tomber le rang. À partir de S, les coups portent plus fort. Le rang tenu en moyenne, les dégâts reçus et les morts donnent la note du chapitre ou de la traversée.

## La Traversée

Une vie. Toutes les deux vagues, trois pactes au hasard, il faut en signer un : un don, un prix. Seize en tout (Verre, Dernière balle, Lame nue, Dominos, Danse rouge, Invitation…), et ils se cumulent. Les cinq meilleurs scores de chaque combattant sont gardés.

## Exploits et couleurs

Vingt-quatre exploits, dont un sur le jardinage. Ils ouvrent cinq jeux de couleurs par combattant, à choisir sur l'écran de sélection. Tout reste dans le navigateur, rien n'est envoyé.

## Géants

- Élan vers un géant : appui sur sa jambe, coups à hauteur du ventre, salto arrière.
- Parade ou contre : son bras planté au sol devient un chemin jusqu'à son visage, puis jusqu'à ses épaules.
- Sur ses épaules : quatre séries de coups à la suite. Les deux clics avec un cran de fureur ouvrent son dos de haut en bas.
- À genoux : dix exécutions par combattant, tirées sans répétition, avec leurs propres plans de caméra. Le décor y participe : pilier arraché, bras retourné contre son géant, tête enfoncée dans le sol.
- Les trois dernières font travailler le géant lui-même : il attrape Brother et le regrette, il applaudit Kitsune, qui n'est plus entre ses mains, il cogne du poing contre celui du Cuman.
- Six contres par le bras, sept assauts, sept séries sur la nuque et deux descentes par combattant.

## Projectiles

Un mur ou une plateforme arrête tout. Une balle ou une pierre abîme une colonne, une caisse ou un pan de mur ; un bloc de golem les fait éclater. Seul le projectile suivant peut passer.

## Fureur et peur

La **fureur** appartient au joueur. Trois crans, remplis en frappant, en parant, en esquivant au jaune et en exécutant. Un cran plein paie une attaque spéciale.

La **peur** appartient aux ennemis. Chaque exécution et chaque contre la fait monter, plus vite s'ils s'enchaînent en moins de huit secondes. Les ennemis hésitent, puis paniquent un par un, selon leur courage. Un ennemi en panique peut être exécuté sans être à genoux. Être touché fait baisser la peur. Les géants ne fuient pas.

La **terreur** est un palier au-dessus, dans l'arène seulement. Quand la peur est au plus haut, il faut encore enchaîner les mises à mort sans être touché : une barre rouge se remplit. Pleine, tout fuit pendant huit secondes. Les géants se jettent à quatre pattes, la phalange se brise, la marée s'écarte. Un géant déjà entamé peut être exécuté. Ensuite ils se ressaisissent, plus courageux, et la terreur suivante coûte plus cher. Tant qu'elle dure, le joueur a la présence d'un adversaire de duel : ombre géante étirée devant lui, lumière qui baisse, caméra au ras du sol, regard qui laisse un trait, et la signature de son personnage. Le combattant court et s'élance aussi plus vite.

## Ennemis

| Ennemi | Façon de se battre |
|---|---|
| Statue | Écrase, balaie, bondit pour fermer la distance |
| Danseuse | Tourne autour du joueur, coups de pied, toupies, grands sauts |
| Soldat | Garde ses distances, vise d'un trait rouge, tire vite ; crosse et baïonnette de près. Les colonnes protègent des balles |
| Ombre | Reprise de Low Ruins. Esquive, se cache derrière les colonnes, s'accroche aux murs, fond dans le sol et ressort dans le dos |
| Golem | Arrache une colonne ou un bloc du sol et le lance |
| Colosse | Géant, frappe tout ce qui l'entoure |
| Porcelaine | Une duelliste, deux lames, tailles, croix, fentes et vrilles. De loin, son bras se défait en tessons et claque comme un fouet. Trop frappée, elle file en éclats autour du joueur et se recolle dans son dos : une balle ou un coup sur le coeur qui passe la met à genoux. Usée ou contrée, elle éclate, et son coeur d'or reste en l'air : un clic droit net bondit le lui arracher, et les tessons partent sur tous les autres ; une balle suffit aussi. Sinon elle se recolle, dorée et plus vive. Seule une exécution l'achève du premier coup |
| Fileuse | Perchée sur deux aiguilles, comme une danseuse sur ses pointes. Elle relève les morts au bout de ses fils : trancher le fil les fait retomber, la tuer les fait tomber tous. Sans mort à portée, son fil renforce un allié. Son lasso attrape le joueur et le tire vers sa jambe ; paré, c'est elle qui vole jusqu'à lui, à genoux. Volées d'aiguilles, et une chute pointes en avant qui la laisse plantée |
| | *Élites : la Porcelaine et la Fileuse portent leur nom et leur vie en haut de l'écran.* La Porcelaine se brise deux fois. La troisième, elle revient avec **six bras** : enchaînements plus longs, et le lotus, où elle jette ses lames une à une ; chaque lame parée lui coûte un bras. La Fileuse, à bout de vie, se lève sur six aiguilles : c'est **la Veuve**. Ses pattes piquent en rythme, une toile rouge couvre le sol ; trois pattes cassées la font tomber |
| Phalange | Un mur de boucliers qui avance en cadence. Chaque rang pique à son tour : il faut dévier toutes les volées pour ouvrir la ligne. Au-dessus d'elle les lances se dressent, au loin les javelots partent, et prise de flanc elle fait face d'un bloc. Brisée, elle fuit puis reforme les rangs |
| Marée | Des centaines de petites ombres, et d'autres qui sortent au bord. Elles mordent par meutes de plusieurs côtés, s'agrippent à qui s'arrête (un élan les arrache) et se dressent en une vague qui ne se pare pas |
| Grappe | Un géant fait de corps fusionnés. Chaque blessure en arrache, elle en lance, et les détachés reviennent s'agripper si on ne les achève pas |
| Champion | Le duel, vagues 14 et 33, et la fin du chapitre V. Trois vies (deux en Facile, quatre en Impitoyable). Il faut dévier chaque coup de ses enchaînements : le dernier seulement l'ébranle. Marteler sa garde le fait riposter. Chaque vie prise le rend plus rapide, allonge ses enchaînements et ajoute des vagues d'épée, à trancher, sauter ou esquiver. Il change de garde, frappe du pommeau et du pied, salue et provoque ; quatre attaques rouges, dont la faux, qui se saute. Entre deux vies, une scène parmi trois : le poids (passer sous l'épée et lui grimper dans le dos), le marchepied (courir sur la lame plantée), l'estoc |

## Stone Brother

Le dernier adversaire de [Low Ruins Remastered](https://github.com/Keogo811/low-ruins-remastered), dans les duels et aux vagues 16 et 34 de l'arène. Le même uniforme que Brother, en pierre, et rien de sa façon de se battre : il ne se met pas en garde, il chasse. Trois vies en duel, une dans l'arène.

| | |
|---|---|
| Poursuite | Il change sans cesse d'allure. Quand il ralentit, il va se jeter. Hors de vue, il court plus vite. Aux deux dernières vies, il galope à quatre pattes |
| Murs et colonnes | Il passe au travers, en courant ou en chargeant |
| Surprises | Il fait la statue, yeux éteints ; il plonge dans le sol et ressort dessous, par un mur ou par le ciel ; quatre statues de lui entourent le joueur, une seule respire |
| Coups | Lame à la place du couteau, poing de roche, épaule, talon, fauchage au ras du sol, martèlement, bloc arraché du sol |
| Prises | Trois : fracassé contre le sol, jeté à travers un mur, coups de tête. Cinq clics pour se dégager |
| Ouvertures | L'esquiver dans une charge, le laisser s'assommer, ou briser sa garde à coups de parades |
| Dernière vie | Il casse sa propre lame et continue à mains nues. Brother a pour lui une fin à part, sans arme |

## Les cinq grands

Dans l'arène (vagues 15, 19, 24, 27 et 32) et en duel, dans un cirque sans mur, devant un public de pierre. Une marque au sol dit où le coup tombe : dorée, il se pare ; rouge, il s'esquive ou se saute. Parer use leur garde. À genoux, le combattant leur grimpe dessus et frappe là où ça compte.

- **Grimper** : sauter contre eux suffit, même en plein combat. La montée se fait seule, de prise en prise. Là-haut, les coups font presque deux fois plus mal, et les deux clics avec un cran de fureur ouvrent le géant jusqu'en bas. Au bout de trois secondes, il se secoue : sauter avant, ou être jeté au sol.
- **Remonter** : parer de face un coup final, et le combattant lui monte dessus dans la foulée. Un élan vers lui lance une passe courte, jamais deux fois la même.
- **Caméra** : elle reste collée au joueur, descend et lève les yeux. Elle ne recule plus devant ce qui est grand.
- **Plans** : chacun a son entrée, et sa scène quand il perd une vie ou patience. Une touche les passe.

| | Vies | Façon de se battre |
|---|---|---|
| Le Taureau d'airain | 1 | Un four sur pattes. Charge, coups de cornes, souffle, ruade, volte qui balaie tout, bond de six tonnes, sillons ouverts du front. S'il charge une colonne, il s'assomme. Blessé, il brûle plus fort et enchaîne les charges |
| La Victoire | 1 | Une statue sans tête sur une proue. Éperon, plumes qui tombent en cadence, bourrasque, coups de rames, toupie. Elle s'envole et retombe coque la première. Quatre archers courent d'un bord à l'autre : tirs à renvoyer, volées en cloche, trait qui traverse tout, puis ils sautent à terre. Une balle les abat, et le pont vide la fait chanceler |
| La Voilée | 3 | Douze épées en auréole. Elles tombent une à une, encerclent, frappent à tour de rôle. La robe s'ouvre, ce qui est dedans se jette dehors. Elle se défait en encre et ses bras se referment dans le dos, ou elle passe au travers, trois à cinq fois. Des mains d'ombre percent le sol. Aux noces, les douze lames se resserrent autour de toi |
| Saturne | 3 | Un dieu de pierre pâle, fendu de lave, entouré d'anneaux de ruines et de gens. Il court à quatre pattes. Faux, moulin, poings, bonds enchaînés, côtes qui mordent, anneau qui roule et revient, mains de son ombre. Il mange pour se soigner, sauf si on l'interrompt. Son horloge couvre l'arène de deux aiguilles à sauter |
| Le Temple | 3 | Un temple qui marche comme un mille-pattes. Il mord avec ses portes, déroule son tapis, se dresse et retombe, tourne en anneau et fait pleuvoir ses braseros. Il bondit comme un dragon de fête, tout le corps derrière lui, ou s'enfonce et ressort sous les pieds |

La marée et la grappe n'apparaissent pas dans l'ouverture ; la Grappe reste dans l'arène.

## Civils (prototype)

Vagues 1, 5, 7, 10, 13 et 29. Ils fuient, se cachent, se figent. Les statues les chassent et les changent en pierre. Quand la phalange est là, elle se place entre eux et le danger. Ce sont alors les Gardiens, des hommes et non des statues : capes bleues, plumets blancs, boucliers clairs au soleil bleu.

- **Brother** et **Rogue Cuman** peuvent les abattre : la fureur et la peur montent, mais ceux qui les gardent chargent.
- **Red Kitsune** ne les blesse jamais. La phalange se bat alors à ses côtés.
- Au corps à corps, Brother et Cuman visent aussi les civils quand ils sont plus près qu'un ennemi. Un vivant saigne et tombe ; celui que la pierre a déjà pris éclate. Red Kitsune ne peut pas les blesser.

## Duels

Dix adversaires : les trois combattants, puis sept maîtres, le Champion, la Voilée, Saturne, le Temple, les Mains, le Taureau d'airain et la Victoire. Le tableau décrit les trois premiers.

| Adversaire | Tempérament |
|---|---|
| Brother | Colle, encaisse, tire à bout portant et en avançant |
| Red Kitsune | Glisse autour du joueur ou par-dessus, frappe de flanc et dans le dos, repart |
| Rogue Cuman | Pare presque tout, feinte, sème des grenades à mèche (une balle les fait sauter), se moque, fait semblant de fléchir. Le frapper pendant qu'il nargue déclenche une riposte rouge |

Tous parent une partie des balles ; Red Kitsune et le Cuman en renvoient. Chaque combattant a ses attaques imparables, les mêmes pour le joueur (les deux clics, un cran de fureur) et pour l'ordinateur. Celles du joueur durent de 0,3 à 0,65 s et s'enchaînent ou s'annulent à tout moment.

- **Entrée** : trois plans en contre-plongée. Une touche les passe.
- **Murs** : l'adversaire y court pour fuir, tirer ou bondir sur le joueur, Red Kitsune surtout. Le frapper en pleine course le fait tomber.
- **Présence** : la caméra s'abaisse et la focale s'allonge, il paraît plus grand sans changer de taille. Son ombre s'étire jusqu'au joueur et la lumière baisse autour de lui.
- **Poids** : ses coups lourds repoussent le joueur, entaillent le sol, marquent les murs et brisent les colonnes.
- **Signatures** : Red Kitsune laisse un sillage rouge quand elle file, les coups de Brother fendent la réalité comme un miroir, chaque pas et chaque coup du Cuman creusent le sol et les murs. Pour le joueur comme pour l'adversaire.
- **Scènes** : quand l'adversaire perd une vie, les deux combattants se jettent l'un sur l'autre. Trois formes, tirées sans répétition : lames verrouillées, échange où il place sa signature, et mêlée. Une mêlée enchaîne trois ou quatre phrases de coups, de parades et de reprises jusqu'au coup qui projette ; elles sont tirées au sort dans le répertoire des deux combattants. Une parade parfaite en ouvre parfois une courte, que le joueur gagne. Entrée les passe.
- **Brother** sort les armes de son dos : fusil d'assaut et fusil à pompe, dans deux attaques imparables (la rafale, la chevrotine), dans les contres, les exécutions et les scènes.
- **Red Kitsune** tire son second sabre : attaques à deux lames, empalements, déplacements éclair autour de l'ennemi. Deux attaques imparables de plus (la toile rouge, jusqu'à la garde), et une scène à elle, l'éclair : huit traversées, puis toutes les coupures s'ouvrent quand la lame rentre au fourreau.
- **Rogue Cuman** a sa grenade dans les scènes et les mises à mort. Le joueur ne peut pas la lancer lui-même.
- **Sang** : entre combattants, chaque coup qui porte fait jaillir des filets fins qui se brisent en gouttelettes, et laisse des éclaboussures orientées au sol et aux murs. Le liquide est simulé d'avance par `atelier/sang/`. Les statues n'en ont pas.
- **Fin** : l'adversaire vient achever le joueur vaincu ; sa propre chute a aussi sa scène.
- **Attitudes** : quatre gestes par combattant, faits en marchant. Ce ne sont pas des ouvertures : il pare et reprend aussitôt.

## Défaite

Chaque combattant a trois chutes, selon le coup reçu. Le reste du monde s'éteint autour de lui. Elles servent dans tous les modes, et aux adversaires des duels. Un clic abrège.

## Cratères et secousses

Les coups lourds creusent la pierre, au sol et sur les murs : héros, Champion, golems, colosses. Ceux du Cuman labourent le sol : grand trou, répliques autour, fentes et blocs projetés. Les marques restent jusqu'au changement de décor, ou jusqu'à ce que de nouvelles les remplacent. La caméra tremble selon la force du coup et sa distance ; la pause permet de régler ou de couper ces tremblements.

## Enregistreur

Pendant qu'on joue, le jeu garde l'état de la scène trente fois par seconde autour des moments forts : scènes, exécutions, parades parfaites, attaques spéciales, chutes, terreur, géants. **V**, ou « Montage du combat » dans la pause, les rejoue en 3D sous de nouvelles caméras et en fait une vidéo d'environ 45 secondes : dix-sept sortes de plans, choisis selon ce qu'on y voit, coupes sur le tempo du thème, ralenti sur le coup le plus fort, mise au point, sons du combat, une seule musique, titre à la fin.

- **Afficher l'interface** refait le même montage avec les jauges, en plein cadre. Sans elle, l'image est en format large.
- **Télécharger le mp4** est la seule façon de garder la vidéo. Rien n'est écrit ni envoyé : fermer la page efface tout.
- **Autre montage** choisit d'autres moments et d'autres plans.
- 1080p, ou 720p en qualité légère, 30 images par seconde. Il faut Chrome ou Edge ; « Filmer les meilleurs moments », dans la pause, coupe l'enregistreur. Il est coupé d'office en qualité légère, et s'arrête seul si le jeu ralentit.

## Décors de l'arène

Le champ de lycoris, le rempart sous la neige, la nef, la mer de sang, les ruines, le Colisée. Le décor change toutes les trois vagues, ou reste celui choisi dans la pause. Chacun a son plan : plateformes, colonnes, murs à courir, bancs à briser.

Quatre difficultés dans la pause (Facile, Normale, Brutale, Impitoyable) : elles changent la vitesse, les ruses, le nombre d'attaquants et la durée du jaune.

Dans l'arène, sauf en Facile, le jeu monte avec le joueur :

- **Maîtrise**, de 0 à 3 : parer et esquiver sans être touché la fait monter, un coup reçu ou une mort la font baisser. Les ennemis deviennent plus vifs, plus nombreux et plus rusés, et le jaune plus court.
- **Cercle rouge** : attaque impossible à parer, il faut l'esquiver ou passer hors de portée.
- **Feinte** : le cercle hésite juste avant le jaune.
- **Dorés** : ils se relèvent une fois.

Les combattants redescendent en planant : la chute se stabilise à 4,6 m/s. Le plongeon (clic droit en l'air) reste immédiat. Réglages : `DIFFICULTE` et `monter` dans `src/jeu.js`, `PLANE` dans `src/heros.js`.

## Organisation

| Fichier | Rôle |
|---|---|
| `src/jeu.js` | Boucle, règles de combat, vagues, caméra |
| `src/heros.js` | Combattant du joueur, réglages par personnage (`REGLAGES`) |
| `src/parcours.js` | Course sur les murs, montée, rétablissement, escalade des géants |
| `src/ennemi.js` | Base commune des ennemis, peur et fuite, statues et colosse |
| `src/mobs.js` | Danseuse, soldat, golem |
| `src/champion.js` | Le Champion : garde, enchaînements, vies |
| `src/gestes.js` | Écrire un coup par le poids, les appuis et la lame ; poignets, regard et pieds posés se déduisent |
| `src/champion-gestes.js` | Les coups du Champion |
| `src/roi.js` | Les trois scènes du Champion |
| `src/imparables.js` | Les attaques imparables de chaque combattant |
| `src/morgue.js`, `src/pieges.js` | Les provocations et les grenades du Cuman |
| `src/civils.js` | Les civils, et les statues qui les chassent |
| `src/rival.js` | L'adversaire des duels : un combattant jouable mené par l'ordinateur, avec ses propres enchaînements, tirs, esquives et parades. Son tempérament se règle dans `CARAC` |
| `src/amples.js` | Les grands enchaînements du Cuman |
| `src/attitudes.js` | Gestes de caractère, entrées et triomphes des trois combattants |
| `src/entree.js` | Les trois plans qui ouvrent un duel |
| `src/presence.js` | Ombre géante, regard, lumière, marques sur le sol et les murs |
| `src/mural.js` | L'adversaire sur les murs |
| `src/assaut.js` | L'attaque du joueur lancée depuis un mur |
| `src/scenes.js` | Scènes à deux des duels, mise à mort du joueur, chutes : distances, coups et caméra |
| `src/partitions.js` | Poses et enchaînements des scènes : verrou, échange, mêlées |
| `src/sang.js`, `modeles/gerbe.webp`, `modeles/tache.webp` | Le sang : gerbes, gouttelettes, éclaboussures |
| `src/bande.js` | Mémoire de la scène et rejeu en 3D |
| `src/realisateur.js` | Choix et notation des plans du montage |
| `src/langue.js` | Textes anglais et français, choix de la langue |
| `src/figurants.js` | Personnages de cinématique : la petite soeur, Kitsune et Cuman autrefois ; poses, marche, arme en main ou au fourreau |
| `src/habillage.js` | L'interface redessinée sur la vidéo |
| `src/enregistreur.js`, `src/lib/mp4-muxer.js` | Montage des meilleurs moments et écriture du mp4 (mp4-muxer 5.2.1, licence MIT) |
| `src/defaites.js` | Les neuf chutes |
| `src/crateres.js` | Cratères au sol et sur les murs |
| `src/secousse.js` | Tremblements de la caméra |
| `src/sillage.js` | Le sillage rouge de Red Kitsune |
| `src/percer.js` | Ce que la caméra traverse, ou qui cache le combattant, s'efface en trame |
| `src/ombre.js` | Les ombres : ruses, cachettes, dessin gribouillé |
| `src/projectiles.js` | Balles et blocs lancés |
| `src/particules.js` | Étincelles, encre, fumée, douilles, fissures, cendres |
| `src/mouvements.js` | Toutes les animations, écrites sous forme de partitions |
| `src/duels.js` | Élans, charges, contres à deux et appuis en l'air de chaque combattant |
| `src/arts.js` | Techniques de chaque combattant, et ses 30 chorégraphies |
| `src/choregraphe.js` | Assemble les techniques : appuis, distances, réactions de la statue |
| `src/justesse.js` | Corrections mesurées pour que chaque coup touche (générées par `atelier/essais/juste.py`) |
| `src/corps.js` | Squelette, cinématique inverse, inertie des tissus et des armes |
| `src/poses.js` | Fondus, visée, saut, esquive |
| `src/suite.js` | Chapitres IV et V, et le regard de l'oeil |
| `src/phare.js` | La chaussée, la mer de pierre, la baleine et le phare |
| `src/ascension.js` | Chapitres VI à VIII |
| `src/voute.js`, `src/yeux.js` | Le ciel cassé : plateformes, glace, iris ; les yeux et leurs faisceaux |
| `src/paume.js`, `src/mains.js` | Les Mains : chacune ses coups, et ce qu'elles font à deux avec la roue de mains noires |
| `src/titan.js`, `src/titans.js` | Les cinq grands : la base commune (marques au sol, garde, vies, mise à mort), puis le corps et les coups de chacun |
| `src/epopee.js`, `src/epopee-trajets.js` | L'escalade en plein combat, les suites de coups sur les géants, le poids des impacts, les mains d'ombre et les plans |
| `src/rig.js` | Squelettes qui ne sont pas humains, avec leur cinématique inverse |
| `src/halo.js` | L'aura de flamme noire et les lambeaux du Champion, des maîtres et des élites |
| `src/stone.js` | Stone Brother : corps, poursuite, coups, prises, statues, fin |
| `src/sursaut.js` | Encore un souffle : la pierre monte sur le combattant, puis éclate |
| `src/matin.js` | Le matin d'avant la chute, et l'éclat de verre |
| `src/groupe.js` | Les exécutions à deux ou trois ennemis |
| `src/elites.js` | Les dernières formes de la Porcelaine et de la Fileuse |
| `src/accueil.js` | L'accueil : boucles filmées, pan d'encre, particules |
| `src/duo.js`, `src/deux.js` | Le partenaire, l'échange, les exécutions à deux |
| `src/brises.js` | La Porcelaine et la Fileuse |
| `src/coeur.js` | Le coeur de la Porcelaine, arraché en plein vol |
| `src/neufs.js` | Gestes ajoutés au répertoire de chacun |
| `src/style.js` | Rang de style, notes, pactes |
| `src/progres.js` | Exploits, couleurs, records, et leurs écrans |
| `src/chapitre.js` | L'ouverture : étapes, mise en scène, gestes affichés, points de reprise |
| `src/campagne.js` | Chapitres II et III : scènes, combats, enchaînements |
| `src/plateau.js` | Mouvements de caméra, fondus et filés, communs à toutes les scènes |
| `src/cite.js` | La cité antique, le navire, le rocher et sa grotte, l'onde de pierre |
| `src/vie.js` | Les habitants : passants, marchands, danseurs, gardes, et ce qu'il en reste quand l'onde passe |
| `src/ville.js` | La ville du chapitre I et sa pétrification |
| `src/geants.js` | Scènes sur les géants : exécutions, contre par le bras, assauts, descente |
| `video/vitrine-1.mp4`, `video/vitrine-2.mp4` | Bande-annonce du menu, en deux parties enchaînées sur une coupe de la musique ; plans, tournage et montage dans `atelier/film/` |
| `video/accueil-*.mp4` | Les quatre boucles de l'accueil, filmées dans le jeu par `atelier/essais/av.py` et montées par `avm.py` |
| `video/maitrise-en.mp4`, `video/maitrise.mp4` | Film d'un combat, tourné dans le jeu par `atelier/essais/fm.py`, en anglais et en français |
| `src/lycoris.js` | Fleurs qui montrent le chemin |
| `src/spectres.js` | Fantôme de la soeur, foule de pierre, oiseaux, oeil et éclats de la scène d'ouverture |
| `src/terrain.js` | Règles communes aux décors : sols, vides, murs, trajets des ennemis, caméra |
| `src/decors.js` | Les cinq décors de l'arène : plan, lumière, ciel, lointain |
| `src/monde.js` | Gabarit commun à ces décors |
| `src/foule.js` | Corps dessinés par lots et ennemis légers ; poses cuites dans `modeles/foule.json` |
| `src/phalange.js`, `src/maree.js`, `src/grappe.js` | Les trois ennemis de masse |
| `src/rendu3d.js`, `src/rendu.js` | Rendu dessin animé, contours, encre |
| `src/effets.js`, `src/sons.js`, `src/entrees.js` | Impacts, lecture des sons, clavier et souris |
| `src/musique.js`, `musiques/` | Thèmes et fondus enchaînés ; dix-sept morceaux sans paroles, le moins récemment entendu passe d'abord ; `lycoris` est le thème de l'ouverture, en trois couches réglées par l'action |
| `sons/`, `outils/montage.py` | Banque de sons, ses sources et son montage |
| `outils/voix.py`, `outils/voix_kitsune.py` | Voix des combattants : masque à gaz, heaume, souffle |
| `outils/campagne.py` | Foule, mer et musique de fête de la campagne |
| `outils/en-ligne.sh` | Met la version actuelle en ligne |
| `outils/recit.py` | Ambiances et bruits de l'ouverture |
| `atelier/` | Scripts Blender (Python) qui fabriquent les modèles, et leur optimisation |
| `atelier/geants/` | Les modèles des géants proposés |
| `atelier/foule/` | Cuisson et allègement des poses de la foule |
| `atelier/essais/` | Essais automatiques et mesure des contacts (Playwright), à lancer depuis un dossier qui contient le jeu sous `jeu/` |
| `atelier/musique/` | Partitions et orchestre qui génèrent les musiques ; `couches.py` pour le thème de l'ouverture |

## L'évolution du jeu

Tout ce qui suit vient du développement, versions refusées comprises.

### 23 décembre : trois styles, un choix

<img src="docs/evolution/01-style-anime-90s.jpg" alt="Style 1, anime des années 90" width="32%"> <img src="docs/evolution/02-style-encre.jpg" alt="Style 2, encre" width="32%"> <img src="docs/evolution/03-style-fresque.jpg" alt="Style 3, fresque" width="32%">

Le premier est devenu le rendu du jeu. Le deuxième n'apparaît plus que le temps d'un éclair, sur les coups les plus forts.

### 24 décembre : les personnages, puis le premier prototype

| Première version | Version retenue |
|---|---|
| <img src="docs/evolution/04-brother-v1.jpg" alt="Brother, première version" width="420"> | <img src="docs/evolution/07-brother-valide.jpg" alt="Brother, version retenue" width="420"> |
| <img src="docs/evolution/05-kitsune-v1.jpg" alt="Red Kitsune, première version" width="420"> | <img src="docs/evolution/08-kitsune-valide.jpg" alt="Red Kitsune, version retenue" width="420"> |
| <img src="docs/evolution/06-cuman-v1.jpg" alt="Rogue Cuman, première version" width="420"> | <img src="docs/evolution/09-cuman-valide.jpg" alt="Rogue Cuman, version retenue" width="420"> |

<img src="docs/evolution/10-banc-animation.jpg" alt="Le banc d'essai des animations" width="32%"> <img src="docs/evolution/11-premier-prototype.jpg" alt="Le premier prototype jouable" width="30%"> <img src="docs/evolution/12-premier-geant.jpg" alt="Le premier géant" width="30%">

Le soir même, l'arène laisse place à une histoire : l'oeil, la ville encore en vie, le didacticiel.

<img src="docs/evolution/14-ouverture-oeil.jpg" alt="L'oeil au-dessus de la cathédrale" width="32%"> <img src="docs/evolution/15-ouverture-titre.jpg" alt="Le titre de l'ouverture" width="32%"> <img src="docs/evolution/16-ouverture-parade.jpg" alt="La première leçon de parade" width="32%">

### 25 décembre : de nouveaux ennemis

Approuvés : la Grappe, la Phalange, la Marée.

<img src="docs/evolution/17-prop-grappe.jpg" alt="La Grappe" width="32%"> <img src="docs/evolution/18-prop-phalange.jpg" alt="La Phalange" width="32%"> <img src="docs/evolution/19-prop-maree.jpg" alt="La Marée" width="32%">

Refusés ou gardés pour plus tard : l'Équestre, le Porte-ruines, le Héraut.

<img src="docs/evolution/20-prop-equestre-refuse.jpg" alt="L'Équestre" width="32%"> <img src="docs/evolution/21-prop-porte-ruines-refuse.jpg" alt="Le Porte-ruines" width="32%"> <img src="docs/evolution/22-prop-heraut-refuse.jpg" alt="Le Héraut" width="32%">

Le Champion a demandé trois versions, puis un heaume.

<img src="docs/evolution/23-champion-v1-refuse.jpg" alt="Champion, version 1, refusée" width="24%"> <img src="docs/evolution/24-champion-v2-refuse.jpg" alt="Champion, version 2, refusée" width="24%"> <img src="docs/evolution/25-champion-v3.jpg" alt="Champion, version 3" width="24%"> <img src="docs/evolution/26-champion-heaume.jpg" alt="Champion, le heaume" width="24%">

Les mêmes ennemis en jeu, dans de nouveaux décors, et la Terreur.

<img src="docs/evolution/27-arene-rempart.jpg" alt="Le rempart" width="24%"> <img src="docs/evolution/28-arene-lycoris.jpg" alt="Le champ de lycoris" width="24%"> <img src="docs/evolution/29-arene-nef.jpg" alt="La nef" width="24%"> <img src="docs/evolution/30-terreur.jpg" alt="La Terreur" width="24%">

### 26 décembre : la campagne

<img src="docs/evolution/36-campagne-navire.jpg" alt="Le navire" width="32%"> <img src="docs/evolution/37-campagne-garde.jpg" alt="Le salut du garde" width="32%"> <img src="docs/evolution/38-campagne-etals.jpg" alt="Les étals" width="32%">
<img src="docs/evolution/39-campagne-oeil.jpg" alt="L'oeil s'ouvre sur la cité" width="48%"> <img src="docs/evolution/40-campagne-tir.jpg" alt="Le premier tir" width="48%">

La petite soeur, avant et après :

<img src="docs/evolution/31-soeur-avant.jpg" alt="La petite soeur, première version" width="48%"> <img src="docs/evolution/32-soeur-apres.jpg" alt="La petite soeur, version retenue" width="48%">

Kitsune et Cuman d'autrefois, pour les cinématiques, et Kitsune qui gagne enfin un cou :

<img src="docs/evolution/33-kitsune-autrefois.jpg" alt="Red Kitsune d'autrefois" width="32%"> <img src="docs/evolution/34-cuman-autrefois.jpg" alt="Rogue Cuman d'autrefois" width="32%"> <img src="docs/evolution/35-kitsune-cou-avant-apres.jpg" alt="Red Kitsune, le cou avant et après" width="32%">

### 26 décembre, la suite : à deux contre l'oeil

La Porcelaine et la Fileuse, à la taille d'un homme.

<img src="docs/evolution/41-porcelaine.jpg" alt="La Porcelaine" width="48%"> <img src="docs/evolution/42-fileuse.jpg" alt="La Fileuse" width="48%">

La chaussée du phare, les pactes de la Traversée, les couleurs à débloquer.

<img src="docs/evolution/45-chaussee.jpg" alt="La chaussée du phare" width="48%"> <img src="docs/evolution/44-pactes.jpg" alt="Le choix d'un pacte" width="48%">

<img src="docs/evolution/43-teintes.jpg" alt="Red Kitsune dans ses six couleurs" width="98%">

### 26 décembre, l'après-midi : un accueil, des jambes, une autre fin

La Fileuse perd son fuseau et gagne deux jambes. Elle et la Porcelaine ont chacune leur mécanique. Les scènes de duel se jouent aussi dans la campagne, l'adversaire y a une vie de plus, et le chapitre V se termine autrement. L'accueil change de tableau selon le mode choisi.

<img src="docs/evolution/46-accueil.jpg" alt="Le nouvel accueil" width="98%">

### 26 décembre, le soir : derrière le ciel

Trois chapitres de plus, un boss qui n'est qu'une paire de mains, une difficulté qui monte pour de bon. L'accueil bouge : chaque mode est une boucle filmée dans le jeu, l'encre frémit, et l'écran des chapitres s'ouvre en huit planches.

<img src="docs/evolution/47-accueil-anime.jpg" alt="L'accueil animé" width="48%"> <img src="docs/evolution/48-accueil-arene.jpg" alt="Le tableau de l'arène" width="48%">
<img src="docs/evolution/49-chapitres.jpg" alt="Le choix du chapitre" width="98%">

### 26 décembre, la nuit : plus grand qu'un géant

Cinq propositions pour deux géants bien plus hauts que les autres. Aucune n'est encore dans le jeu.

<img src="docs/evolution/50-prop-victoire.jpg" alt="La Victoire" width="32%"> <img src="docs/evolution/51-prop-voilee.jpg" alt="La Voilée" width="32%"> <img src="docs/evolution/52-prop-temple.jpg" alt="Le Temple" width="32%">
<img src="docs/evolution/53-prop-taureau.jpg" alt="Le Taureau d'airain" width="48%"> <img src="docs/evolution/54-prop-saturne.jpg" alt="Saturne" width="48%">

Neuf exécutions de plus sur les géants, et une nouvelle bande-annonce.

<img src="docs/evolution/55-bande-annonce.jpg" alt="La nouvelle bande-annonce en six images" width="98%">

Les cinq propositions ont toutes été retenues. Elles ont été remodelées avec un squelette, puis mises en jeu, avec leur arène, leur entrée et leur portrait.

<img src="docs/evolution/56-grands-en-jeu.jpg" alt="Les entrées des cinq grands, dans le jeu" width="98%">
<img src="docs/evolution/57-duels-maitres.jpg" alt="L'écran de duel et ses dix adversaires" width="48%"> <img src="docs/evolution/58-mains-roue.jpg" alt="Les Mains et leur roue noire" width="48%">
<img src="docs/evolution/59-six-bras.jpg" alt="La Porcelaine à six bras" width="48%"> <img src="docs/evolution/60-veuve.jpg" alt="La Fileuse devenue la Veuve" width="48%">

### 27 décembre : tout petit

Les cinq grands ne donnaient pas l'impression d'être grands : la caméra reculait. Elle reste maintenant au ras du sol. Ils ont grandi, ils bougent deux fois plus, on leur grimpe dessus en plein combat, et chacun a son entrée.

<img src="docs/evolution/61-le-temple-invite.jpg" alt="Le Temple déroule son tapis, puis ouvre la bouche" width="98%">
<img src="docs/evolution/62-petit-devant.jpg" alt="Brother devant la Voilée, Saturne, le Temple et le Taureau" width="98%">
<img src="docs/evolution/63-une-vie-prise.jpg" alt="Les plans quand un maître perd une vie" width="98%">


### 2 janvier : l'autre Brother

Low Ruins Remastered se termine dans le désert, la petite soeur sur les épaules de Brother. Ruins Wrath commence maintenant là : le même matin, un éclat de verre dans le sable, et dans l'éclat personne sur ses épaules. Une paupière s'ouvre derrière lui, puis l'ouverture reprend, inchangée.

Stone Brother arrive en duel et dans l'arène, avec ses propres attaques.

Dans la Traversée, « Encore un souffle » se voit enfin : la pierre monte sur le combattant comme sur tous les autres, puis éclate, et il repart en Terreur.

![La pierre monte, puis éclate](docs/encore-un-souffle.webp)

Les ombres portent la moitié d'un visage de statue, qui casse quand on les achève.

![Les ombres et leur demi-masque](docs/masques.webp)

Si la carte graphique décroche, le jeu le dit, garde la progression et repart en qualité légère.

## Auteurs

Hugo Kingkeomanivong (Keogo811) et Claude.

La morphologie de base des personnages vient de MakeHuman (CC0). Les armes, l'oeil géant et le personnage de la petite soeur viennent de Low Ruins. Les enregistrements sont tous en CC0 et les répliques de Red Kitsune viennent d'une voix de synthèse libre, voir `sons/SOURCES.md`. Instruments des musiques : voir `musiques/SOURCES.md`. Police : Saira Condensed, licence libre OFL, voir `polices/OFL.txt`.
