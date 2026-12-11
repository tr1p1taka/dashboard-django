# NOM_DU_PROJET

Application web Django de gestion de statistiques, utilisant **MariaDB** comme base de données.

## Fonctionnalités

- Gestion des statistiques (modèle `Stat`, table `stats_stat`)
- Interface d'administration Django (`/admin`)
- Authentification par compte administrateur
- Base de données MariaDB (migrée depuis SQLite)

## Prérequis

- Python 3.10 ou supérieur
- MariaDB installé et démarré
- `pip` et `venv`
- Sous macOS : `brew install pkg-config mariadb-connector-c`

## Installation

```bash
# 1. Cloner le projet
git clone https://github.com/TON_COMPTE/NOM_DU_PROJET.git
cd NOM_DU_PROJET

# 2. Créer et activer l'environnement virtuel
python3 -m venv venv
source venv/bin/activate

# 3. Installer les dépendances
pip install django mysqlclient
```

## Configuration de la base de données

1. Créer la base dans MariaDB :

```sql
CREATE DATABASE nom_de_ta_base CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. Le mot de passe de la base n'est jamais écrit dans le code. Il est lu depuis une variable d'environnement :

```bash
export DB_PASSWORD='votre_mot_de_passe'
```

3. Configuration dans `settings.py` :

```python
import os

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'nom_de_ta_base',
        'USER': 'root',
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}
```

> Ne jamais versionner le vrai mot de passe. Le fichier `.env` éventuel doit figurer dans `.gitignore`.

## Lancement

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 8001
```

- Site : http://127.0.0.1:8001
- Administration : http://127.0.0.1:8001/admin

## Vérifier que le site utilise MariaDB

```bash
python manage.py shell
```

```python
from django.db import connection
cursor = connection.cursor()
cursor.execute("SELECT VERSION()")
print(cursor.fetchone())
```

La version affichée doit contenir `MariaDB`.

## Migration depuis SQLite (optionnel)

```bash
# Avec la configuration SQLite
python manage.py dumpdata --exclude contenttypes --exclude auth.permission --indent 2 > data.json

# Après passage à MariaDB
python manage.py migrate
python manage.py loaddata data.json
```

## Sauvegarde

```bash
mysqldump -u root -p nom_de_ta_base > sauvegarde.sql
```

## Structure du projet

```
NOM_DU_PROJET/
├── manage.py
├── NOM_DU_PROJET/
│   ├── settings.py
│   └── urls.py
├── stats/
│   ├── models.py
│   ├── admin.py
│   └── views.py
└── .gitignore
```

## Sécurité

- Mot de passe de la base fourni uniquement par variable d'environnement
- `db.sqlite3`, `.env` et `venv/` exclus du dépôt via `.gitignore`
- Compte administrateur créé avec `createsuperuser`