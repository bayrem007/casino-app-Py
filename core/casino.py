"""Orchestrateur principal du jeu de casino."""

from __future__ import annotations

from config import DOTATION, TIMEOUT
from .console import Console
from .joueur import Joueur
from .level import Level
from persistence.json_store import JsonStore
from persistence.mongo_store import MongoStore


class Casino:
    """Classe principale qui orchestre les parties et la persistance."""

    def __init__(self) -> None:
        self.json_store = JsonStore()
        self.mongo_store = MongoStore()
        self.joueur: Joueur | None = None
        self.solde: float = 0.0

    def _charger_joueur(self, name_user: str) -> Joueur:
        """Charge un joueur depuis MongoDB (priorité) puis JSON local."""
        joueur = self.mongo_store.charger(name_user)
        if joueur.premiere_visite:
            joueur = self.json_store.charger(name_user)
        return joueur

    def _sauvegarder_joueur(self) -> None:
        """Sauvegarde le joueur dans tous les stockages disponibles."""
        if not self.joueur:
            return
        self.json_store.sauvegarder(self.joueur)
        self.mongo_store.sauvegarder(self.joueur)

    def _choisir_level_depart(self) -> int:
        """Propose au joueur récurrent de reprendre à son niveau max."""
        assert self.joueur is not None
        if self.joueur.premiere_visite or self.joueur.level_max <= 1:
            return 1

        Console.info(f"Vous avez déjà atteint le niveau {self.joueur.level_max}.")
        reprendre = Console.saisir_oui_non(
            f"Voulez-vous reprendre au niveau {self.joueur.level_max} ?", timeout=TIMEOUT
        )
        if reprendre:
            return self.joueur.level_max
        return 1

    def _accueillir(self) -> int:
        """Accueil du joueur et choix du niveau de départ."""
        Console.titre("Bienvenue au Casino Python !")
        pseudo = Console.input_timer("Entrez votre pseudo > ", timeout=TIMEOUT)
        if pseudo is None or not pseudo.strip():
            Console.warn("Aucun pseudo fourni. Fin du programme.")
            raise SystemExit(0)

        self.solde = DOTATION
        self.joueur = self._charger_joueur(pseudo.strip())

        if self.joueur.premiere_visite:
            Console.ok(f"Bienvenue, {self.joueur.name_user} !")
            self.joueur.premiere_visite = False
        else:
            Console.ok(f"Bienvenue de retour, {self.joueur.name_user} !")
            self.joueur.afficher_stats_globales()

        return self._choisir_level_depart()

    def _jouer_partie(self, level_depart: int) -> None:
        """Boucle de jeu à partir d'un niveau donné."""
        assert self.joueur is not None

        level = level_depart
        while True:
            if self.solde <= 0:
                Console.err("Vous n'avez plus d'argent. Fin de la partie.")
                break

            lvl = Level(level)
            victoire, nouveau_solde = lvl.jouer(self.solde, self.joueur)
            self.solde = nouveau_solde

            if victoire:
                Console.ok(f"Solde actuel : {self.solde:.2f} €")
                self.joueur.afficher_stats_level(level)
                if level < 3:
                    level += 1
                    Console.info(f"Vous passez au niveau {level} !")
                else:
                    Console.ok("Vous avez fini le dernier niveau !")
                    break
            else:
                self.solde = max(0.0, self.solde)
                if level > 1:
                    level -= 1
                    Console.warn(f"Vous redescendez au niveau {level}.")
                else:
                    Console.warn("Restez au niveau 1 pour retenter votre chance.")

            if self.solde <= 0:
                break

            continuer = Console.saisir_oui_non(
                "Souhaitez-vous continuer à jouer ?", timeout=TIMEOUT
            )
            if not continuer:
                break

    def lancer(self) -> None:
        """Lance le jeu et gère la boucle globale des sessions."""
        try:
            niveau_depart = self._accueillir()
        except SystemExit:
            return

        Console.afficher_regles()

        while True:
            self.solde = DOTATION
            self._jouer_partie(niveau_depart)
            self._sauvegarder_joueur()

            rejouer = Console.saisir_oui_non("Voulez-vous rejouer une session ?", timeout=TIMEOUT)
            if not rejouer:
                break

            niveau_depart = self._choisir_level_depart()

        Console.ok("Merci d'avoir joué. À bientôt !")
