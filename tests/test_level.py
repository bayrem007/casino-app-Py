"""Tests unitaires pour la classe Level."""

from unittest.mock import patch

from core.joueur import Joueur
from core.level import Level


class DummyConsole:
    """Console de substitution pour piloter les saisies et ignorer l'affichage."""

    def __init__(self, mises, nombres):
        self._mises = list(mises)
        self._nombres = list(nombres)

    @staticmethod
    def titre(_msg: str) -> None:
        return None

    @staticmethod
    def info(_msg: str) -> None:
        return None

    @staticmethod
    def warn(_msg: str) -> None:
        return None

    @staticmethod
    def ok(_msg: str) -> None:
        return None

    @staticmethod
    def err(_msg: str) -> None:
        return None

    def saisir_mise(self, solde):
        return self._mises.pop(0)

    def saisir_nombre(self, max_val):
        return self._nombres.pop(0)


def test_victoire_premier_coup_double_solde(monkeypatch):
    joueur = Joueur(name_user="test")
    dummy = DummyConsole(mises=[2.0], nombres=[5])

    monkeypatch.setattr("core.level.Console", dummy)

    with patch("core.level.random.randint", return_value=5):
        level = Level(1)
        victoire, solde = level.jouer(10.0, joueur)

    assert victoire is True
    assert solde == 12.0
    assert joueur.nb_victoires == 1
    assert joueur.gain_max == 2.0


def test_victoire_second_coup_solde_inchange(monkeypatch):
    joueur = Joueur(name_user="test")
    dummy = DummyConsole(mises=[3.0], nombres=[1, 2])

    monkeypatch.setattr("core.level.Console", dummy)

    with patch("core.level.random.randint", return_value=2):
        level = Level(1)
        victoire, solde = level.jouer(10.0, joueur)

    assert victoire is True
    assert solde == 10.0
    assert joueur.nb_victoires == 1


def test_victoire_troisieme_coup_solde_moins_mise_div2(monkeypatch):
    joueur = Joueur(name_user="test")
    dummy = DummyConsole(mises=[4.0], nombres=[1, 2, 3])

    monkeypatch.setattr("core.level.Console", dummy)

    with patch("core.level.random.randint", return_value=3):
        level = Level(1)
        victoire, solde = level.jouer(10.0, joueur)

    assert victoire is True
    assert solde == 8.0  # 10 - 4/2
    assert joueur.nb_victoires == 1


def test_perte_apres_essais_epuises(monkeypatch):
    joueur = Joueur(name_user="test")
    dummy = DummyConsole(mises=[5.0], nombres=[1, 1, 1])

    monkeypatch.setattr("core.level.Console", dummy)

    with patch("core.level.random.randint", return_value=3):
        level = Level(1)
        victoire, solde = level.jouer(10.0, joueur)

    assert victoire is False
    assert solde == 5.0
    assert joueur.nb_victoires == 0
