"""Logique d'un round (niveau) du jeu."""

from __future__ import annotations

import random
from typing import Tuple

from config import LEVELS_CONFIG
from .console import Console
from .joueur import Joueur


class Level:
    """Représente un niveau du jeu et la logique d'une partie à ce niveau."""

    def __init__(self, numero: int):
        cfg = LEVELS_CONFIG.get(numero)
        if cfg is None:
            raise ValueError(f"Niveau inconnu : {numero}")
        self.numero = numero
        self.max_val = cfg["max"]
        self.max_ess = cfg["essais"]

    def _calculer_nouveau_solde(self, solde: float, mise: float, nb_coup: int) -> float:
        """Retourne le nouveau solde après la résolution du niveau."""
        if nb_coup == 1:
            # Gain net +mise (doublement)
            return solde + mise
        if nb_coup == 2:
            # Remboursement (gain net 0)
            return solde
        # 3e coup ou plus
        return solde - (mise / 2)

    def jouer(self, solde: float, joueur: Joueur) -> Tuple[bool, float]:
        """Joue une partie pour le niveau et retourne (victoire, nouveau_solde)."""
        Console.titre(f"Niveau {self.numero} (1-{self.max_val}, {self.max_ess} essais)")
        mise = Console.saisir_mise(solde)
        joueur.enregistrer_mise(mise)

        nombre_a_trouver = random.randint(1, self.max_val)

        for essai in range(1, self.max_ess + 1):
            Console.info(f"Essai {essai}/{self.max_ess}")
            proposition = Console.saisir_nombre(self.max_val)

            if proposition is None:
                Console.err("Essai perdu (timeout).")
                continue

            if proposition == nombre_a_trouver:
                Console.ok("Bingo !")
                gain_net = 0.0
                if essai == 1:
                    gain_net = mise
                elif essai == 2:
                    gain_net = 0.0
                else:
                    gain_net = -mise / 2

                nouveau_solde = self._calculer_nouveau_solde(solde, mise, essai)
                joueur.enregistrer_victoire(essai, gain_net)
                joueur.nb_parties += 1
                joueur.mettre_a_jour_level(self.numero)
                return True, nouveau_solde

            if proposition < nombre_a_trouver:
                Console.warn("Trop petit !")
            else:
                Console.warn("Trop grand !")

        Console.err("Vous avez épuisé vos essais.")
        joueur.nb_parties += 1
        return False, solde - mise
