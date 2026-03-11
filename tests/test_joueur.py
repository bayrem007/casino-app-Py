"""Tests unitaires pour la classe Joueur."""

import pytest

from core.joueur import Joueur


def test_joueur_initialisation():
    joueur = Joueur(name_user="alice")
    assert joueur.name_user == "alice"
    assert joueur.premiere_visite is True
    assert joueur.nb_parties == 0
    assert joueur.level_max == 1


def test_enregistrer_mise_met_a_jour_statistiques():
    joueur = Joueur(name_user="bob")
    joueur.enregistrer_mise(5.0)
    assert joueur.nb_mises == 1
    assert joueur.mise_total == 5.0
    assert joueur.mise_max == 5.0

    joueur.enregistrer_mise(3.0)
    assert joueur.nb_mises == 2
    assert joueur.mise_total == 8.0
    assert joueur.mise_max == 5.0


def test_enregistrer_victoire_met_a_jour_statistiques():
    joueur = Joueur(name_user="carol")
    joueur.enregistrer_victoire(nb_coup=1, gain_net=10.0)
    assert joueur.nb_victoires == 1
    assert joueur.nb_premier_coup == 1
    assert joueur.coups_total_victoire == 1
    assert joueur.gain_max == 10.0

    joueur.enregistrer_victoire(nb_coup=3, gain_net=-2.5)
    assert joueur.nb_victoires == 2
    assert joueur.nb_premier_coup == 1
    assert joueur.coups_total_victoire == 4
    assert joueur.gain_max == 10.0


def test_proprietes_calculées():
    joueur = Joueur(name_user="dan")
    assert joueur.mise_moyenne == 0.0
    assert joueur.coups_moyens_victoire == 0.0
    assert joueur.pourcentage_reussite == 0.0

    joueur.enregistrer_mise(5.0)
    joueur.enregistrer_mise(15.0)
    joueur.nb_parties = 4
    joueur.nb_victoires = 2
    joueur.coups_total_victoire = 5

    assert joueur.mise_moyenne == 10.0
    assert joueur.coups_moyens_victoire == 2.5
    assert joueur.pourcentage_reussite == 50.0


def test_serialisation_round_trip():
    joueur = Joueur(name_user="eve")
    joueur.nb_parties = 3
    joueur.mise_total = 20.0
    joueur.nb_victoires = 1

    data = joueur.to_dict()
    roundtrip = Joueur.from_dict(data)

    assert roundtrip.name_user == joueur.name_user
    assert roundtrip.nb_parties == joueur.nb_parties
    assert roundtrip.mise_total == joueur.mise_total
    assert roundtrip.nb_victoires == joueur.nb_victoires
