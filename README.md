# CINECLUB

Application web de gestion d'un cinéma, réalisée avec Streamlit et PostgreSQL.

**Auteurs :** BIKIKRE Meryem et BOUHLAL Ouiame

**Application en ligne :** https://ouiamebouhlal.streamlit.app

## Fonctionnalités

- **Client :** inscription, consultation des films, réservation, paiement, tickets et profil.
- **Administrateur :** tableau de bord, films, séances, tarifs, salles, clients, réservations, paiements et remboursements.

## Installation locale

Prérequis : Python 3.10+ et PostgreSQL 11+.

Les fichiers `app.py` et `database.py` sont à la racine du projet ; toutes les pages (`login.py`, `films.py`, `gestion_*.py`, etc.) sont dans le dossier `pages/`.

1. Créez une base `cinema` et exécutez `cinema_database.sql` (ce script supprime les tables existantes).
2. Créez le compte administrateur :

```sql
INSERT INTO client (nom, prenom, email, mot_de_passe_hash, role)
VALUES ('Admin', 'Cineclub', 'admin@cineclub.ma',
        encode(sha256('admin123'::bytea), 'hex'), 'admin')
ON CONFLICT (email) DO NOTHING;
```

3. Créez le fichier `.streamlit/secrets.toml` :

```toml
[connections.postgresql]
host = "localhost"
port = 5432
database = "cinema"
username = "postgres"
password = "VOTRE_MOT_DE_PASSE"

# Pour les affiches (bucket public "movie-posters")
[supabase]
url = "VOTRE_URL"
key = "VOTRE_CLE"
```

4. Installez et lancez :

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Compte de test (installation locale)

`admin@cineclub.ma` / `admin123`