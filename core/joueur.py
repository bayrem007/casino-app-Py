"""Modèle du joueur et statistiques cumulées."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict

from .console import Console


@dataclass
class Joueur:
    """Représente un joueur et ses statistiques cumulées."""

    name_user: str
    premiere_visite: bool = True
    nb_parties: int = 0
    level_max: int = 1
    gain_max: float = 0.0
    mise_max: float = 0.0
    mise_total: float = 0.0
    nb_mises: int = 0
    nb_victoires: int = 0
    nb_premier_coup: int = 0
    coups_total_victoire: int = 0

    def enregistrer_mise(self, mise: float) -> None:
        """Met à jour les statistiques liées aux mises."""
        self.nb_mises += 1
        self.mise_total += mise
        if mise > self.mise_max:
            self.mise_max = mise

    def enregistrer_victoire(self, nb_coup: int, gain_net: float) -> None:
        """Met à jour les statistiques liées aux victoires."""
        self.nb_victoires += 1
        self.coups_total_victoire += nb_coup
        if nb_coup == 1:
            self.nb_premier_coup += 1
        if gain_net > self.gain_max:
            self.gain_max = gain_net

    def mettre_a_jour_level(self, level: int) -> None:
        """Met à jour le level max atteint."""
        if level > self.level_max:
            self.level_max = level

    @property
    def mise_moyenne(self) -> float:
        """Retourne la mise moyenne des parties jouées."""
        if self.nb_mises == 0:
            return 0.0
        return self.mise_total / self.nb_mises

    @property
    def coups_moyens_victoire(self) -> float:
        """Retourne le nombre moyen de coups lors des victoires."""
        if self.nb_victoires == 0:
            return 0.0
        return self.coups_total_victoire / self.nb_victoires

    @property
    def pourcentage_reussite(self) -> float:
        """Retourne le pourcentage de parties remportées."""
        if self.nb_parties == 0:
            return 0.0
        return (self.nb_victoires / self.nb_parties) * 100.0

    def to_dict(self) -> Dict[str, Any]:
        """Sérialise l'objet pour stockage JSON/Mongo."""
        return {
            "name_user": self.name_user,
            "premiere_visite": self.premiere_visite,
            "nb_parties": self.nb_parties,
            "level_max": self.level_max,
            "gain_max": self.gain_max,
            "mise_max": self.mise_max,
            "mise_total": self.mise_total,
            "nb_mises": self.nb_mises,
            "nb_victoires": self.nb_victoires,
            "nb_premier_coup": self.nb_premier_coup,
            "coups_total_victoire": self.coups_total_victoire,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Joueur":
        """Construit un Joueur à partir d'un dict (JSON/Mongo)."""
        return cls(
            name_user=data.get("name_user", ""),
            premiere_visite=data.get("premiere_visite", True),
            nb_parties=data.get("nb_parties", 0),
            level_max=data.get("level_max", 1),
            gain_max=data.get("gain_max", 0.0),
            mise_max=data.get("mise_max", 0.0),
            mise_total=data.get("mise_total", 0.0),
            nb_mises=data.get("nb_mises", 0),
            nb_victoires=data.get("nb_victoires", 0),
            nb_premier_coup=data.get("nb_premier_coup", 0),
            coups_total_victoire=data.get("coups_total_victoire", 0),
        )

    def afficher_stats_globales(self) -> None:
        """Affiche les statistiques globales du joueur."""
        Console.titre(f"Statistiques de {self.name_user}")
        Console.info(f"Première visite : {self.premiere_visite}")
        Console.info(f"Parties jouées : {self.nb_parties}")
        Console.info(f"Niveau max atteint : {self.level_max}")
        Console.info(f"Gains max : {self.gain_max:.2f} €")
        Console.info(f"Mise max : {self.mise_max:.2f} €")
        Console.info(f"Mise moyenne : {self.mise_moyenne:.2f} €")
        Console.info(f"Taux de réussite : {self.pourcentage_reussite:.2f} %")
        Console.info(f"Victoires : {self.nb_victoires}")
        Console.info(f"Premiers coups : {self.nb_premier_coup}")
        Console.info(f"Coups moyens par victoire : {self.coups_moyens_victoire:.2f}")

    def afficher_stats_level(self, level: int) -> None:
        """Affiche un résumé après un niveau."""
        Console.titre(f"Résumé du niveau {level}")
        Console.info(f"Niveau max atteint : {self.level_max}")
        Console.info(f"Parties jouées : {self.nb_parties}")
        Console.info(f"Victoires totales : {self.nb_victoires}")
        Console.info(f"Taux de réussite : {self.pourcentage_reussite:.2f} %")
