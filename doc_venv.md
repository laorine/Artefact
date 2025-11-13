Voici les instructions essentielles pour gérer un environnement virtuel (venv) Python efficacement.

### Création d’un environnement virtuel

- Placez-vous dans le dossier de votre projet avec le terminal.[2]
- Tapez la commande :
  ```
  python3 -m venv artefact_env
  ```

### Activation de l’environnement virtuel

- Sur **Linux ou MacOS** :
  ```
  source artefact_env/bin/activate
  ```
- Sur **Windows** :
  ```
  artefact_env\Scripts\activate
  ```
  Dès l’activation, vous verrez le nom de votre venv entre parenthèses au début de la ligne de commande.[4][1][2]

### Utilisation de l’environnement

- Toutes les commandes Python ou pip seront alors limitées à cet environnement, ce qui évite les conflits entre projets.[3][6][2]
- Installez vos modules comme d’habitude :
  ```
  pip install nom_du_module
  ```

### Désactivation de l’environnement virtuel

- Pour revenir à l’interpréteur Python global :
  ```
  deactivate
  ```
  Cela désactive le venv et rétablit l’environnement par défaut de votre système.[9][4]


### Fichier requirement.txt
permet de savoir quelles versions utiliser

```bash
pip freeze > requirements.txt
```

### Conseils et bonnes pratiques

- Créez un environnement virtuel dédié à chaque projet pour mieux isoler vos dépendances.
- Ne partagez jamais le même environnement entre deux projets distincts.
- Ajoutez le dossier de venv à votre .gitignore si vous utilisez Git.
- Si besoin, supprimez simplement le dossier du venv pour le réinitialiser.[1][2][3]

[1](https://laconsole.dev/formations/python/environnements-virtuels)
[2](https://blog.crea-troyes.fr/6175/env-et-venv-gestion-des-environnements-depuis-le-terminal/)
[3](https://docs.python.org/fr/3.8/library/venv.html)
[4](https://learn.microsoft.com/fr-fr/windows/python/web-frameworks)
[5](https://kaizen-solutions.net/kaizen-insights/articles-et-conseils-de-nos-experts/gerer-ses-environnements-virtuels-python/)
[6](https://www.stat4decision.com/fr/comprendre-les-environnements-python/)
[7](http://python-guide-pt-br.readthedocs.io/fr/latest/dev/virtualenvs.html)
[8](https://raspberrytips.fr/python-environnements-virtuels/)
[9](https://serverspace.io/fr/support/help/python-3-virtual-environment-on-ubuntu-22-04/)
[10](https://www.youtube.com/watch?v=YRXiUcSyBVk)