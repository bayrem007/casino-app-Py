"""Interfaces de persistance pour le casino."""

from __future__ import annotations

from abc import ABC, abstractmethod

from core.joueur import Joueur


class AbstractPersistance(ABC):
    """Interface abstraite pour les mécanismes de persistance."""

    @abstractmethod
    def charger(self, name_user: str) -> Joueur:
        """Charge un joueur depuis le stockage."""

    @abstractmethod
    def sauvegarder(self, joueur: Joueur) -> None:
        """Sauvegarde un joueur dans le stockage."""
