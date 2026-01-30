# Suivi de projet

## Descriptif

- Groupe 9 Équipe 3
- Nom d'équipe: (optionnel)

### Membres:

- Laorine Lagarde
- Baptiste Gimenez
- Mohamed Louay Boufaden
- Jeanne Loiseau
- Clément Pinard

### Forces et faiblesses:

| Noms | Formation initiale | Forces | Faiblesses | 
| ---- | ---- | ---- | ---- |  
Laorine, Clément | Double Maths Info | connaissance de Git et GitLab, Projets déjà réalisés | Peu d'experiences en hardware
Baptiste, Jeanne | prépa PC | Gros bagage théorique pour les méthodes de tests empiriques | Jamais fait d'info
Louay | prépa MP | Bagage mathématiques | Jamais fait d'info

## Répartition des tâches et Planning initial

Indiquez le responsable de la tâche et **les dates** estimées pour les versions suivantes:

- **V0**: premiers exemples pour tester et expérimenter, sans structure bien définie
- **V1**: code fonctionnel, structuré mais indépendant des autres tâches
- **V2**: code fonctionnel intégré à l'ensemble

Le responsable de tâche doit s'assurer que les dates sont respectées. Il n'est pas nécessairement le seul à travailler sur cette tâche.

**Attention**:
- Il faut un unique responsable par tâche
- La complétion de chaque tâche à la date indiquée sera vérifiée (tuteur / jury)
- Si vous **ajoutez une tâche** supplémentaire, pensez à **valider avec votre tuteur**

| Tâche                 | Responsable   | V0 (prévu) | V0 (réalisé) | V1 (prévu) | V1 (réalisé) | V2 (prévu) | V2 (réalisé) |
| -------               | ------------- | ----       | ----         | ----       | ----         | ---        | ---          |
| Conception robot      | Groupe        | 14/10       | 6/11         |  10/11      | 12/11         | 18/11        | 19/11          |
| Config. Rasberry      | Clément           | 26/09       | 24/09      | 30/10       | 27/10         | 14/11        | 17/11   |
| Contrôle déplacements | Laorine           | 14/10      | 8/10         | 30/10       | 11/11         | 14/11       | 18/11         |
| Logique ctrl et suivi | Baptiste           | 14/10       | 20/10    | 05/11    |   10/11    | 14/11       | 18/11     |
| Interface. Web ctrl   | Louay           | 20/10       | 18/10     | 01/11       | 09/11    | 14/11     | 17/11     |
| Détection balises     | Jeanne           | 30/09       | 02/10   |   15/11     | 17/11         | 19/11       | 19/11      |

**Attention**:
Pour la conception du robot, vous devrez:

- avoir votre plan au format **SVG** sur votre dépôt Git, en racine sous le nom **`plan_decoupe_GR_EQ.svg`** avec `GR` votre numéro de groupe et `EQ` votre numéro d'équipe;
- faire **valider** votre plan par votre **tuteur** (en séance ou hors séance);
- après validation, envoyer un mail à [**M. Bouhier**](mailto:mickael.bouhier@telecom-paris.fr) pour faire votre demande de découpe.

Ce plan devra être en ligne **au plus tard le 24/10/2025, sachant que le délai avant découpe est d'environ une semaine**.

*Note pour tuteur*: vérifier que le fichier est bien sur le Git.


## Planning final

**À compléter après l'évaluation intermédiaire**

Donnez par tâche les prochaines étapes et **tests** envisagés pour l'épreuve collaborative.
Ces tests ne sont pas nécessairement les mêmes que ceux des autres équipes du groupe.
Vous pouvez ajouter plusieurs entrées par tâche.

Les responsables des tâches définies dans le planning initial sont responsables des tests correspondants. Tout changement **doit être discuté et validé avec le tuteur**.


| Tâche                 | Responsable | Détails                                           | Date (prévu)   | Date (réalisé)      |
| ---------             | ---------   | ---------                                         | --------       | --------  |
| Contrôle déplacements | Laorine     | Lien avec camera et serveur                       | 30/11          | 01/12     |
| Contrôle déplacements | Clément   | Continuer a perfectionner precision               | 15/12          | 13/12 |
| Serveur Web           | Clément     | Simplification et amélioration du mode manuel     | 03/12          | 26/11     |
| Détection balises     | Jeanne      | Mise en place **tests positionnement**            | 19/12          | 06/11 |
| Logique de groupe     | Baptiste    | Mise en place de la stratégie à serveur central   | 19/12          | 15/01 |


## Architecture

Détaillez ici l'architecture logicielle de votre programme **aux deux étapes d'évaluations**.
Vous pouvez vous appuyer sur un schéma.

Notez en particulier:

- les différentes phases algorithmiques (capture image, calibration, commandes moteurs, requêtes HTTP)
- le séquencement de ces phases (utilisation de _threads_, de _process_ indépendants, de tâches discrètes)
- le cas échéant, comment vos différents modules échangent-ils les données (via fichiers, sockets, objets partagés) et comment la concurrence entre threads/process est-elle gérée.

### Architecture évaluation intermédiaire

**À compléter le moment venu**

![SCHEMA D'ARCHITECTURE INTER](/doc/architecture/architecture_inter.png)

### Architecture évaluation finale

![SCHEMA D'ARCHITECTURE FINAL](/doc/architecture/architecture_finale.svg)

## Tests

**A compléter après l'évaluation intermédiaire**

Détaillez dans cette section tous les tests mis en place pour valider votre code.
La forme est libre, mais vous devez documenter:

- ce que fait le test
- comment exécuter le test (ou une série de test) depuis la racine de votre dépôt Git.

Ces tests doivent vous permettre de valider rapidement qu'un bloc logiciel dans votre programme fonctionne comme prévu.
Il est donc **impératif** que le test utilise directement le code tel qu'utilisé dans votre programme, et non une copie de ce code.

Chaque tâche identifiée dans le planning initial **doit avoir** des tests associés. Pour la Raspberry, pensez à faire des scripts de réinstallation.

**Attention**, ces tests doivent:

- être exécutable de manière automatisée (si possible), c'est-à-dire sans intervention humaine autre que l'exécution de la ligne de commande initiale,
- pouvoir tourner sur n'importe quelle carte Raspberry, ne mettez aucun chemin de fichier en absolu dans votre code ou dans vos tests,
- si l'installation de dépendances particulières (par pip ou apt) pensez à l'indiquer ou ajouter un script de configuration initiale.

**Nous avons reproduit les tests d'exemple (voir dossier conserné)**
### Tests déplacement

On teste ici la capacité à avancer de `N` cm et à tourner de `K` degrés.

Lancement du test:

```bash
python3 src/temp/test_deplacement.py N K
```

### Tests camera

On teste ici la capacité à calculer la position du robot à partir de deux id `A` et `B`, pour un résultat attendu `X`, `Y` avec une précision de `N` cm.
Il faut placer 2eux balises A et B autour du robot a leur position désignée.
Lancement du test:

```bash
python3 src/temp/test_camera.py A B X Y N
```

Le script retourne la valeur **0** si succès ou **1** si échec.

### Tests serveur suivi

On teste ici la capacité à envoyer une requête de mise à jour de la position `X`, `Y` ainsi que de l'orientation `alpha` au serveur de suivi.

Lancement du test:

```bash
python3 src/temp/test_pos.py X Y alpha
```

Le script retourne la valeur 0 si succès ou 1 si échec.


### Tests client-serveur web

On teste ici la capacité à envoyer une requête "avance" de 30cm et récupérer la consommation de la carte.

Lancement du test:

```bash
python3 test_web.py "avance" 30
```

Le script retourne la valeur 0 si échec ou la consommation de la carte sinon.


## Performances

*À compléter après l'évaluation intermédiaire, au plus tard pour l'évaluation finale*

**Par exemple:**

- Temps de traitement Caméra+Aruco en images par secondes
- Latence traitement Caméra+Aruco + action moteur
- Latence moyenne des communications réseau (requêtes client/serveur, en local, en wifi, vers le serveur d'évaluation)
- Latence traitement Caméra+Aruco + réponse serveur
- Vitesse maximale de déplacement du robot en ligne droite, m/s
- Vitesse minimale de déplacement du robot en ligne droite, m/s >0
- Charge CPU moyenne en pilotage manuel
- Charge CPU moyenne en pilotage automatique
- Consommation estimée en pilotage manuel
- Consommation estimée en pilotage automatique

## Bilans

### Bilan évaluation intermédiaire

Nous sommes plutôt contents de notre évaluation intermédiaire. Nous avions perdu espoir lorsque nous avons vu que notre architecture ne permettait pas de maintenir le bon niveau de précision que nous avions durant les tests moteurs. Le robot était incontrôlable, que ce soit en mode manuel ou en mode automatique. Nous avons dû repenser notre façon de faire pour produire un rendu raisonnable. Nous avons donc lancé deux programmes : l’un pour la partie manuelle et l’autre pour l’épreuve automatique. La balise centrale a bien été capturée et notre robot a bien fait sa danse. Cependant, il n’arrivait pas à faire de requêtes au serveur de suivi et est donc resté sur place en attendant une réponse.

Mais il restes des problèmes à résoudre:
- Le control manuel n'est pas très fluide
- On ne mesure pas l'énergie consommé
- La communication avec le serveur principal n'a pas bien marché

Récap des réussites: 
- Caméra qui détecte les balises
- Interface web qui envoie les commandes d'utilisateur
- Robot qui avance
- Architecture qui permet la commande du robot

### Bilan évaluation finale

#### Bilan Robot seul

#### Bilan Coopération

## Détail des Tâches

Notez pour chaque tâche les expertises externes que vous avez sollicitées (autres élèves du groupe, 1A, 2A, enseignants),
les ressources bibliographiques utilisées et toutes autres remarques sur son fonctionnement.

Notez en particulier les différentes pistes techniques envisagées,
leurs avantages et inconvénients et les raisons de vos choix techniques (simplicité, qualité de la documentation, tutos, expérience passée, ...).

--------------------

### Tâche: Conception du robot

#### Expertises

- Prise en main du logiciel Inkscape
- Découpeuse laser
- conception sous contreintes spatial et de ressources.

#### Bibliographie

- [tuto youtube](https://www.google.com/url?sa=t&source=web&rct=j&opi=89978449&url=https://www.youtube.com/watch%3Fv%3DGSGaY0-4iik&ved=2ahUKEwjPlu_Vla6SAxW0VqQEHb9VJGkQwqsBegQIHhAB&usg=AOvVaw1CMTcEar4W4IhqoBV-ErNO): tuto sur l'utilisation de _Inkscape_
- https://inkscape.org/fr/apprendre/
- https://www.youtube.com/watch?v=GSGaY0-4iik

#### Remarques & Fonctionnement

- Des difficultés dans la définition de la forme du robot, qui évite d'avoir batterie et carte Rasberry à-coté
- Design marrant à réaliser

--------------------

### Tâche: Raspberry Pi, installation, configuration de la carte et l'environnement

#### Expertises

- Environement RasberyPi os Lite
- Connection ssh
- Gestion Git et GitLab
- connexion wifi privée

#### Bibliographie

- https://www.raspberrypi.com/documentation/computers/os.html
- https://www.raspberrypi.com/documentation/computers/remote-access.html
- https://git-scm.com/docs
- https://docs.gitlab.com
- https://www.raspberrypi.com/documentation/computers/configuration.html#wireless-networking

#### Remarques & Fonctionnement

- Mise en place fluide et efficace
--------------------

### Tâche: Contrôle des déplacements

#### Expertises

- prise en main d'un materiel nouveau et fragile
- comprehension de déplacement par répétition de tests
- programmation en lien direct avec le hardware

#### Bibliographie

- https://discourse.r2.enst.fr

#### Remarques & Fonctionnement

- Des difficultés dans la calibration des moteurs 
- Des "tourné" et "avancé" précis après un ajustement long des constantes

--------------------

### Tâche: Logique de suivi et contrôle

#### Expertises

- Utilisation de threads 
- Design pattern (Observer Pattern)
- algorithmie de bot par états

#### Bibliographie

- https://discourse.r2.enst.fr
- https://docs.python.org/3/library/threading.html
- https://docs.python.org/3/library/socket.html

#### Remarques & Fonctionnement

--------------------

### Tâche: Interface Web de contrôle à distance

#### Expertises
Des autres élèves 1A , ressources sur le web
- conception de page web (html/css/js)
- serveur de communication (python Flask)
- programmation par events (requêtes)

#### Bibliographie
https://www.w3schools.com/html/ (html)
https://www.youtube.com/playlist?list=PLzMcBGfZo4-n4vJJybUVV3Un_NFS5EOgX (Flask)
https://flask.palletsprojects.com/en/stable/

#### Remarques & Fonctionnement
Interface graphique final fonctionelle en terme du contrôle du robot

- Des problèmes liés à des threads bloquants qui empéchaient le robot de communiquer les captures de drapeau
--------------------

### Tâche: Détection des balises

#### Expertises

- Utilisation de bibliothèque externe (cv2)
- calcul géométrique
- gestion de flux (flux vidéo)

#### Bibliographie

- https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html
- https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html


#### Remarques & Fonctionnement

- Détection précise des angles difficile
- Mise en place d'un algo de détection de la position des balises infructueux avant de nombreux essaies, et de test de nombreuses méthodes

--------------------

### Tâche de groupe: Architecture logicielle

#### Expertises

- Algorithme de minimisation des distances et collisions
- Création d'un serveur capable de communiquer avec les 5 robots individuellement

#### Bibliographie

- https://docs.python.org/3/library/socket.html
- https://fr.wikipedia.org/wiki/Client-serveur

#### Remarques & Fonctionnement

- Méfiance sur les multi-threads



## Suivi des séances

*Pour le suivi de vos séances, notez ce qui a été fait pendant la séance, et ce qui doit être préparé pour avant la prochaine séance.
La forme est libre, conservez juste le titre des séances (_TH X-Y_).*
On part du principe que seance 1 = th 1 et 2
### TH 1-2

#### Pendant la séance

- Présents: Tout le groupe 
- Tâches: 
    - Jeanne : Image 
    - Laorine : Contrôl déplacement (moteur)
    - Louay : Interface web  
    - Baptiste : Liaison réseau 
    - Clément : configuration RasberyPi
- Réfléchir à compléter notre organisation. réfléchir ensemble à la forme/ conception du robot 

#### À prévoir pour la prochaine séance

### TH 3-4

#### Pendant la séance
Jeanne: familiarisation avec les bibliothèques pour ouvrir la caméra
Baptiste, Jeanne : Design du robot, prise de mesure et premiers plans
Clément, Laorine : Mise en place de l'OS PI Lite 64 et configuration Git pour chacun des membres
Louay : Documention et essaies pour l'interface web

#### À prévoir pour la prochaine séance
Avoir un RasberyPi fonctionnel
Finir schéma + mesures + poids
Documentaions réseau + web

### TH 5-6

#### Pendant la séance
Tout le monde : mise en place de Git sur tous les ordinateurs
Jeanne :ouverture de la caméra
Baptiste : Débuts code API + Schéma svg
Laorine : branchements
Louay : développement web
Clément : connexion de la rasberyPi au wifi

#### À prévoir pour la prochaine séance


### TH 7-8

#### Pendant la séance
Jeanne : modification des paramètres de la caméra + premiers tests détection balises
Baptiste : fin schémas découpe
Laorine : tests moteurs
Louay : Manipulation des boutons et commandes
Clément : reflexion sur l'architecture

#### À prévoir pour la prochaine séance



### TH 9-10

#### Pendant la séance
Jeanne : detection balise ok + début de la détermination de la distance (estimation de la focale)
Baptiste : remédiation des problèmes de découpes
Laorine : premiers tests de moteurs avec la carte
Louay : Premiers essaies de communication avec Flask et interface login
Clément : aide sur la logistic 


#### À prévoir pour la prochaine séance


### TH 11-12

#### Pendant la séance
Jeanne : détermination de la distance ok + détermination de l'angle entre l'axe optique de la caméra et la position du marqueur/balise (angle 1) ok
Baptiste : reflexion logique
Laorine : Je calibre bcp. (commit '.' dans git puis tests avec interraction humain machine car plus intelligent)
Louay : Mise en place baterrie et schéma de cercle
Clément : mise en place architechture


#### À prévoir pour la prochaine séance

### TH 12-13

#### Pendant la séance
Jeanne : détermination de l'angle entre la normale au marqueur et la position de la caméra (angle 2) ok + tests pour vérifier que toutes les mesures sont ok
Baptiste : mise en place algo
Laorine : On réalise que l'architecture n'est pas compatible avec moteurs. On adapte pour évaluation intermédiare.
Louay : Essaies de finalisation de communication de l'interface avec le serveur
Clément : Aide pour faire fonctionner les codes ensembles


#### À prévoir pour la prochaine séance

### TH 14-15

#### Pendant la séance

Jeanne + Baptiste + Clément + Laorine = Mise en place d'un dialogue fonctionnel entre les différents modules du robot
Louay: ajout des drapeaux dans cercle
#### À prévoir pour la prochaine séance

Travil sur l'algorithme de l'épreuve finale

### TH 16-17

#### Pendant la séance

Jeanne + Baptiste + Clément + Laorine = Mise en place d'un algorithme pour l'épreuve finale

#### À prévoir pour la prochaine séance

Finaliser le travail , corriger les bugs , faire les derniers essaies

### TH 17-18

#### Pendant la séance

Séance de tests finaux pour la séance finale. 