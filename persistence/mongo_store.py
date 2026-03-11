"""Persistance MongoDB Atlas des profils de joueurs."""

from __future__ import annotations

from typing import Optional

from config import COL_NAME, DB_NAME, MONGO_URI
from core.joueur import Joueur
from .base import AbstractPersistance

try:
    import pymongo  # type: ignore
    from pymongo.errors import PyMongoError  # type: ignore
except ImportError:  # pragma: no cover
    pymongo = None  # type: ignore
    PyMongoError = Exception  # type: ignore


class MongoStore(AbstractPersistance):
    """Sauvegarde/chargement via MongoDB Atlas.

    Si pymongo n'est pas installé ou l'URI n'est pas configuré, les appels
    sont silencieusement ignorés.
    """

    def __init__(self) -> None:
        self._client = None
        self._collection = None
        if not MONGO_URI or MONGO_URI == "YOUR_MONGODB_ATLAS_URI":
            return

        if pymongo is None:
            return

        try:
            self._client = pymongo.MongoClient(
                MONGO_URI, serverSelectionTimeoutMS=3000, connectTimeoutMS=3000
            )
            self._collection = self._client[DB_NAME][COL_NAME]
        except Exception:
            self._client = None
            self._collection = None

    def _is_available(self) -> bool:
        return self._collection is not None

    def charger(self, name_user: str) -> Joueur:
        """Charge un joueur depuis MongoDB."""
        if not self._is_available():
            return Joueur(name_user=name_user)

        try:
            doc = self._collection.find_one({"name_user": name_user})
            if not doc:
                return Joueur(name_user=name_user)
            joueur = Joueur.from_dict(doc)
            joueur.premiere_visite = False
            return joueur
        except Exception:
            return Joueur(name_user=name_user)

    def sauvegarder(self, joueur: Joueur) -> None:
        """Sauvegarde un joueur dans MongoDB (upsert)."""
        if not self._is_available():
            return

        try:
            self._collection.update_one(
                {"name_user": joueur.name_user},
                {"$set": joueur.to_dict()},
                upsert=True,
                bypass_document_validation=True,
            )
        except Exception:
            pass
