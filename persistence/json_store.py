"""Persistance locale JSON des profils de joueurs."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from config import STATS_FILE
from core.joueur import Joueur
from .base import AbstractPersistance


class JsonStore(AbstractPersistance):
    """Stocke et recharge les joueurs depuis un fichier JSON local."""

    def __init__(self) -> None:
        self._path = Path(__file__).resolve().parents[1] / STATS_FILE

    def _charger_fichier(self) -> Dict[str, Any]:
        if not self._path.exists():
            return {}
        try:
            with open(self._path, "r", encoding="utf-8") as f:
                return json.load(f) or {}
        except Exception:
            return {}

    def _sauvegarder_fichier(self, data: Dict[str, Any]) -> None:
        try:
            with open(self._path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception:
            # On ignore les erreurs de disque pour ne pas bloquer le jeu.
            pass

    def charger(self, name_user: str) -> Joueur:
        """Charge un joueur depuis le fichier JSON local."""
        data = self._charger_fichier()
        raw = data.get(name_user)
        if not raw:
            return Joueur(name_user=name_user)

        joueur = Joueur.from_dict(raw)
        joueur.premiere_visite = False
        return joueur

    def sauvegarder(self, joueur: Joueur) -> None:
        """Sauvegarde un joueur dans le fichier JSON local."""
        data = self._charger_fichier()
        data[joueur.name_user] = joueur.to_dict()
        self._sauvegarder_fichier(data)
