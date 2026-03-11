"""Configuration du jeu de casino.

Toutes les constantes configurables sont définies ici.
"""

MONGO_URI = "YOUR_MONGODB_ATLAS_URI"
DB_NAME = "casino_db"
COL_NAME = "joueurs"
STATS_FILE = "casino_stats.json"

DOTATION = 10  # € de départ par session
TIMEOUT = 10  # secondes max par saisie

LEVELS_CONFIG = {
    1: {"max": 10, "essais": 3},
    2: {"max": 20, "essais": 5},
    3: {"max": 30, "essais": 7},
}
