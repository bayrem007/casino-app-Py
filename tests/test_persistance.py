"""Tests unitaires pour la persistance JSON."""

from core.joueur import Joueur
from persistence.json_store import JsonStore


def test_json_store_sauvegarde_et_charge(tmp_path):
    store = JsonStore()
    store._path = tmp_path / "casino_stats.json"

    joueur = Joueur(name_user="test")
    joueur.nb_parties = 2
    store.sauvegarder(joueur)

    reloaded = store.charger("test")
    assert reloaded.name_user == "test"
    assert reloaded.nb_parties == 2
    assert reloaded.premiere_visite is False


def test_json_store_joueur_inconnu(tmp_path):
    store = JsonStore()
    store._path = tmp_path / "casino_stats.json"

    reloaded = store.charger("inconnu")
    assert reloaded.name_user == "inconnu"
    assert reloaded.premiere_visite is True
