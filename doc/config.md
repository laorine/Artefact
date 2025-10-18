# Initialisatioon du RasberyPi

## OS
### Installation de l'OS
Installer l'outil dédier pour l'installation des OS disponible pour les RasberyPi.

```bash
sudo apt install rpi-imager
```
Brancher la clé USB où sera installé l'OS et choisir **Raspberry Pi OS Lite en version 64-bits**.
Une fois la configuration faite (cf section suivante), il reste à débrancher la clé et la mettre sur le RasberyPi. Branchez le cable d'alimentation et connectez vous au RasberyPi à l'aide du réseaux local (cf section réseaux).


### Configuration de l'OS
Il faut renseigner certains parametre de le logiciel d'installation:
- activer le ssh
- renseigner un mot de passe
- donner un nom d'utilisateur
- renseigner un wifi local
- activation du ssh


Nous avons renseigner les paramètres suivant : 
![photo conf1](./doc_assets/rasbconf1.png)
![photo conf1](./doc_assets/rasbconf2.png)


## Réseaux

### Réseau local


Au démarage, le RasberyPi se connecte au réseau qu'il connait, c'est à dire le réseau local du routeur `belkin` mis à disposition pour le groupe et qui à été renseigné lors de la configuration de l'os.

On peut à présent ce connecter avec un ordinateur sur le même réseau avec la commande

```bash
ssh [user]@[server].local
```
Puis en renseignant le mot de passe.


### Réseau Télécom

Le réseau de Télécom Paris est une réseau privé avec une configuration personnalisée. Pour s'y connecté il faut utilisé l'outil <mettre nom outil> pour renseigner les information de connections :

```
ssid : Campus-Telecom

Security: WPA2 Entreprise
Aunthentification: TTLS
Anonymous Identity: robotpi-XY.enst.fr

2nd phase authentification: PAP
Username : robotpi-XY.enst.fr
Password: <mettre le mot passe>
CA Certificat: <chemin>/tp-2021.pem
```


Le mots de passe est fournis par le service informatoque de Télécom et est spécifique à chaque carte RasberyPi via son adresse Mac.

Une fois connecté il est possible d'accéder au RasberyPi à n'importe quel endroit de l'école à condition d'être connecté sur le réseau `Campus Telecom`.


### SSH
Pour ce connecter plus facilement au RasberyPi, snas passer par un mot de passe, il est intéressant d'utiliser des clés SSH 

Pour cela il faut générer une clé SSH sur son ordinateur.
```bash
ssh-keygen -a 100 -t ed25519 -C "nom de la clé"
```
Puis récupérer la chaîne de caractère correspondant à la clé public pour l'enregistrer dans le RasberyPi.

```bash
cat ./id_ed25519.pub
```

utiliser la connection ssh classique (avec le mot de passe défini lors de la configuration initiale) pour renseigner la clé public dans le fichier `authorizedkey`

```bash
echo "cla ssh"  >> ~/.ssh/authorized_keys
```

## Git 
Pour que le RasberyPi puisse accéder au code du dépot GitLab, il faut qu'il puisse `pull`. On crée donc une clé ssh au RasberyPi et on la renseigne dans le dépot GitLab dans la section `Settings/Repositor/Deploy keys`. Cela permet d'autoriser seulement la commande `pull` donc de ne pas `push` du code sur le GitLab depuis le RasberyPi.


## Protocol NTP

Pour que le RasberyPi puisse se connecter aux différents services de gestionnaire de paquets. Il est important qu'il soit synchronisé. Pour cela on utilise le protocole NTP (Network Time Protocol). 
Il faut utiliser le NTP interne fournit par l’école et modifier le service systemd-timesynd. 

Modifiez `/etc/systemd/timesyncd.conf` pour ajouter le serveur de l’école ainsi que des serveurs publics de backup.
```bash 
[Time]
NTP=ntp.enst.fr
FallbackNTP=0.debian.pool.ntp.org 1.debian.pool.ntp.org 2.debian.pool.ntp.org 3.debian.pool.ntp.org
```


## Automatisation

Nous voulons automatiser les `pull` de notre RasberyPi pour être sûr qu'il soit bien à jour à chaque démarage. 
 


----
> A FAIRE DANS LA SEMAINE!! 
Voici la démarche complète recommandée.

***

### Étape 1 : créer le script « auto-pull »

Crée un fichier bash (par exemple `/home/pi/git-auto-pull.sh`) :

```bash
#!/bin/bash
cd /home/pi/ton_projet || exit
/usr/bin/git pull origin main
```

- Remplace `/home/pi/ton_projet` par le chemin réel de ton dépôt ;
- Assure-toi que `git` se trouve à `/usr/bin/git` (`which git` te le confirmera)  ;[2]
- Rends le fichier exécutable :
  ```bash
  chmod +x /home/pi/git-auto-pull.sh
  ```

***

### Étape 2 : exécuter le script au démarrage

#### via cron (simple et fiable)
Ouvre la crontab de l’utilisateur `pi` :

```bash
crontab -e
```

Ajoute la ligne suivante tout en bas :
```bash
@reboot /home/pi/git-auto-pull.sh >> /home/pi/git-auto-pull.log 2>&1
```

Ainsi, chaque redémarrage du Raspberry Pi lancera le `git pull`, et les logs seront enregistrés dans un fichier.[1][2]


### Étape 3 : gestion des identifiants Git
Pour éviter d’avoir à saisir ton mot de passe GitHub ou GitLab à chaque démarrage :

- Configure le **Git Credential Manager** :
  ```bash
  git config --global credential.helper store
  git pull
  ```
  (cela stockera ton token après la première authentification)
- Ou mieux : utilise un **déploiement via clé SSH** (plus sécurisé pour un device Raspberry Pi).[3]

***

En résumé, la méthode la plus pratique est :
1. Écrire un petit script Bash qui fait `git pull`.
2. Le déclencher au boot avec `@reboot` dans le `crontab` 
3. Configurer l’accès Git par clé SSH pour éviter les interruptions.
