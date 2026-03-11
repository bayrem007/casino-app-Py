# Casino Python (jeu en ligne de commande)

Un jeu de casino en ligne de commande écrit en **Python 3.11+**, organisé en **orienté objet** et structuré en plusieurs fichiers selon les bonnes pratiques (package, séparation des responsabilités, testabilité).

## 🚀 Installation

1. Créez un environnement virtuel (recommandé) :

```bash
python -m venv .venv
source .venv/bin/activate  # macOS / Linux
.venv\Scripts\activate     # Windows PowerShell
```

2. Installez les dépendances :

```bash
pip install -r requirements.txt
```

## 🔧 Configuration MongoDB

Si vous souhaitez utiliser MongoDB Atlas pour la persistance des profils :

1. Créez un cluster MongoDB Atlas.
2. Copiez votre URI de connexion.
3. Modifiez `config.py` et remplacez `MONGO_URI` par votre URI :

```python
MONGO_URI = "mongodb+srv://..."
```

Si `MONGO_URI` n'est pas configuré ou si `pymongo` n'est pas installé, le jeu fonctionne toujours via persistance JSON locale.

## ▶️ Lancement du jeu

```bash
python main.py
```

## 🧪 Lancer les tests

```bash
pytest tests/
```

## 🏗️ Architecture

| Module | Classe | Responsable |
|--------|--------|-------------|
| `core/console.py` | `Console` | I/O console (couleurs, saisies avec timeout) |
| `core/joueur.py` | `Joueur` | Modèle de joueur et statistiques cumulées |
| `core/level.py` | `Level` | Logique d'un round (niveau) |
| `core/casino.py` | `Casino` | Orchestration globale du jeu |
| `persistence/json_store.py` | `JsonStore` | Sauvegarde/chargement local JSON |
| `persistence/mongo_store.py` | `MongoStore` | Sauvegarde/chargement MongoDB Atlas |

## 🎯 Règles du jeu (résumé)

- Chaque joueur commence avec **10 €**.
- Le jeu comporte 3 niveaux :
  - Niveau 1 : nombre entre 1 et 10, 3 essais
  - Niveau 2 : nombre entre 1 et 20, 5 essais
  - Niveau 3 : nombre entre 1 et 30, 7 essais
- Gains selon le coup gagné :
  - 1er coup : solde + mise (x2)
  - 2e coup : solde inchangé (remboursement)
  - 3e coup et plus : solde - (mise / 2)
  - Perte : solde - mise
- Chaque saisie (nombre ou O/N) est chronométrée (10s). Sans réponse, l'essai est perdu.
- En cas de perte d'un niveau, on redescend d'un niveau (minimum 1).
- Si le joueur est déjà connu, ses stats sont affichées au démarrage et il peut reprendre au niveau max atteint.

---

Bonne chance et amusez-vous bien ! 🎲
