"""Package de persistance pour le jeu de casino."""

from .json_store import JsonStore
from .mongo_store import MongoStore

__all__ = ["JsonStore", "MongoStore"]
