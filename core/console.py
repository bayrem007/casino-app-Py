"""Gestion des interactions console (affichage et saisies chronométrées)."""

from __future__ import annotations

import threading
import sys
from typing import Optional


class Console:
    """Utility class for console I/O (colors, prints, timed inputs)."""

    RESET = "\033[0m"
    BOLD = "\033[1m"
    GREEN = "\033[32m"
    RED = "\033[31m"
    YELLOW = "\033[33m"
    CYAN = "\033[36m"
    MAGENTA = "\033[35m"

    @staticmethod
    def _color(text: str, color: str, bold: bool = False) -> str:
        prefix = color
        if bold:
            prefix = Console.BOLD + prefix
        return f"{prefix}{text}{Console.RESET}"

    @staticmethod
    def ok(msg: str) -> None:
        """Affiche un message de succès en vert gras."""
        print(Console._color(msg, Console.GREEN, bold=True))

    @staticmethod
    def err(msg: str) -> None:
        """Affiche un message d'erreur en rouge gras."""
        print(Console._color(msg, Console.RED, bold=True))

    @staticmethod
    def info(msg: str) -> None:
        """Affiche un message informatif en cyan."""
        print(Console._color(msg, Console.CYAN))

    @staticmethod
    def warn(msg: str) -> None:
        """Affiche un message d'avertissement en jaune."""
        print(Console._color(msg, Console.YELLOW))

    @staticmethod
    def titre(msg: str) -> None:
        """Affiche un titre de section en magenta gras."""
        print(Console._color(msg, Console.MAGENTA, bold=True))

    @staticmethod
    def afficher_regles() -> None:
        """Affiche les règles complètes du jeu."""
        Console.titre("Bienvenue au Casino Python !")
        print(
            """
Règles du jeu :
- Le but est de deviner un nombre aléatoire entre 1 et la borne définie par le niveau.
- Vous avez un nombre limité d'essais selon le niveau.
- Chaque saisie se fait avec un timer (10 secondes) : au-delà, l'essai est perdu.
- Si vous gagnez, votre gain dépend du nombre de coups nécessaires.
- Si vous perdez un niveau, vous redescendez d'un niveau (minimum 1).
- Vous pouvez quitter à tout moment ; une confirmation est demandée avec timer.
"""
        )

    @staticmethod
    def input_timer(prompt: str, timeout: int) -> Optional[str]:
        """Demande une saisie avec un timeout. Retourne None si dépassé."""

        result: dict[str, Optional[str]] = {"value": None}
        done_event = threading.Event()

        def _reader() -> None:
            try:
                result["value"] = input(prompt)
            except Exception:
                result["value"] = None
            finally:
                done_event.set()

        thread = threading.Thread(target=_reader, daemon=True)
        thread.start()
        finished = done_event.wait(timeout=timeout)
        if not finished:
            # Tentative de nettoyer l'entrée restée dans stdin (peut varier selon terminal)
            try:
                import msvcrt  # type: ignore

                while msvcrt.kbhit():
                    msvcrt.getche()
            except Exception:
                pass
            return None

        return result["value"]

    @staticmethod
    def saisir_mise(solde: float) -> float:
        """Demande une mise valide entre 1 et le solde.

        Si le timer expire, une mise de 1 est utilisée par défaut.
        """
        while True:
            saisie = Console.input_timer(
                f"Mise (1 - {solde:.2f} €) > ", timeout=10
            )
            if saisie is None:
                Console.warn("Temps écoulé : mise par défaut de 1 € appliquée.")
                return 1.0

            try:
                mise = float(saisie.replace(",", "."))
            except ValueError:
                Console.err("Saisie invalide. Entrez un nombre.")
                continue

            if mise < 1:
                Console.err("La mise doit être au moins 1 €.")
                continue

            if mise > solde:
                Console.err("La mise ne peut pas dépasser votre solde.")
                continue

            return mise

    @staticmethod
    def saisir_nombre(max_val: int) -> Optional[int]:
        """Demande un nombre entre 1 et max_val.

        Retourne None si le timer expire.
        """
        while True:
            saisie = Console.input_timer(
                f"Entrez un nombre (1 - {max_val}) > ", timeout=10
            )
            if saisie is None:
                Console.warn("Temps écoulé : essai perdu.")
                return None

            try:
                valeur = int(saisie)
            except ValueError:
                Console.err("Saisie invalide. Entrez un nombre entier.")
                continue

            if valeur < 1 or valeur > max_val:
                Console.err(f"Le nombre doit être entre 1 et {max_val}.")
                continue

            return valeur

    @staticmethod
    def saisir_oui_non(question: str, timeout: int) -> Optional[bool]:
        """Demande une réponse O/N avec timer.

        Retourne True pour O, False pour N, et None si le timer expire.
        """
        while True:
            saisie = Console.input_timer(f"{question} (O/N) > ", timeout=timeout)
            if saisie is None:
                Console.warn("Temps écoulé : réponse considérée comme Non.")
                return None

            rep = saisie.strip().lower()
            if rep in ("o", "oui"):
                return True
            if rep in ("n", "non"):
                return False

            Console.err("Réponse invalide. Répondez par O ou N.")
