 
# Projet Robot (Groupe 9 - Équipe 3)

- **Laorine Lagarde** – Contrôle des déplacements
- **Baptiste Gimenez** – Logique de contrôle et suivi 
- **Mohamed Louay Boufaden** – Interface web de contrôle
- **Jeanne Loiseau** – Détection des balises
- **Clément Pinard** – Configuration Raspberry Pi

Projet de robot autonome réalisé par l'équipe 3 du Groupe 9 à Télécom Paris, avec contrôle via Raspberry Pi, détection de balises ArUco, interface web et déplacements.




## Fonctionnalités

- Interface web avec mode manuel (Flask + HTML/CSS/JS, mode manuel/autonome)
- Mode autonome avec connection serveur
- détection de balises ArUco + calcul position/angle/distance 
- Communication WebSocket/serveur central 
- Tests automatisés

## Installation

Clonez le dépot et ouvrez le dossier `src`
```bash
git clone <dépot de l'équipe>
```


## Utilisation

```bash 
python3 src/main.py 
```

Récupérer le lien qui s'affiche dans le terminal et l'ouvrir dans un navigateur.


![alt text](/doc/doc_assets/interface_web.png)

Utilisation des flèches du clavier pour se diriger.


Une fois le serveur commun lancé, appuyez sur `ON`


## Architecture

![SCHEMA D'ARCHITECTURE FINAL](/doc/architecture/architecture_finale.svg)

## Rappel du sujet 

Un cercle de 150 cm de rayon sera matérialisé au sol. Le cercle intérieur a un rayon de 20 cm.

![SCHEMA D'ARCHITECTURE FINAL](/doc/doc_assets/plan_piste.svg)


Les zones de départ autorisées sont indiquées en vert sur la figure mais ne seront pas matérialisées au sol: le robot peut être « environ » dans la zone à condition d’être à l’extérieur du cercle.

Les marqueurs « repères » et les drapeaux sont au même format que pour l’évaluation intermédiaire avec les mêmes contraintes:

la normale au marqueur passe par le centre du cercle,
le marqueur est orienté vers la zone bleue entre les deux cercles,
le centre du marqueur est à la verticale du cercle (intérieur ou extérieur)

Les identifiants Aruco seront utilisés comme suit:

les valeurs 1,2,3 et 4 sont utilisées par les marqueurs de repères situés à π/2 (ID=1), 0 (ID=2), 3*π/2 (ID=3) et π (ID=4).
les valeurs 5 à 14 (inclues) sont utilisées par les drapeaux
Les valeurs strictement supérieures à 14 sont libres.

Les marqueurs libres peuvent être utilisés par les groupes. Ils peuvent être fixés sur les robots, mais ne peuvent pas être ajoutés dans ou autour de la zone de l’épreuve pour servir de repères fixes supplémentaires.

Les robots peuvent entrer et sortir du cercle à leur convenance sans renverser de marqueur.
Une zone carrée de 4m de côté centrée sur le cercle sera dégagée.

Le cercle est divisé en 8 secteurs égaux tous les π/4 et les drapeaux sont toujours placés sur une bissectrice d’un secteur.

Les drapeaux sont localisés par les coordonnées suivantes:

secteur: de A à H comme indiqué sur la figure
cercle: 1 pour cercle intérieur, 0 pour cercle extérieur

Dans la figure ci-dessus, le drapeau 5 a donc comme coordonnée B,1 et le drapeau 12 D,0.
Déroulement

Le jury positionne 10 drapeaux aléatoirement sur le parcours.
Les robots sont positionnés manuellement dans les zones de départ, une fois les drapeaux positionnés. Le placement des robots est libre.
L’instruction de départ est donnée par le jury.
Les robots demandent au serveur de suivi la liste des drapeaux à capturer (5 par vague)
Les robots doivent capturer les 5 drapeaux en un minimum de temps.
Le jury valide via l’interface web du serveur chaque drapeau.
Une fois les drapeaux capturés, les robots redemandent une liste de drapeaux et les capturent.
L’épreuve se termine à la fin du temps imparti ou à la demande des élèves
Durant toute l’épreuve, chaque robot envoie sa position estimée au serveur de suivi, une fois par seconde.
Le serveur de suivi est détaillé ici.

**Pour capturer un drapeau, le robot doit:**

se placer devant le drapeau
envoyer une requête de capture de drapeau au serveur de suivi
faire un tour (360°) sur lui-même une fois la requête envoyée

Les drapeaux capturés restent sur le terrain. Ils ne peuvent plus être capturés jusqu’au début de la prochaine vague de capture (liste de 5 drapeaux). Un drapeau peut être présent dans deux vagues successives, par exemple [5, 7, 9, 11, 13] puis [6, 7, 10, 12, 14].

**Remarques:**

Les robots peuvent entrer et sortir du cercle à n’importe quel moment.
Il n’est pas autorisé de redémarrer ou d’enlever manuellement un robot.
L’épreuve peut être redémarrée à n’importe quel moment à la demande des élèves. La disposition des drapeaux reste inchangée dans ce cas.

