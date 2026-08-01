"""Semaine 9 — assainisseurs, attributs, alias.

Politique : ASSAINISSEURS = {"int", "float"} pour le puits eval.
Grain objet : un attribut teinté rend l'objet entier teinté (assumé).
Alias : b = a copie le statut de a au moment de l'affectation.
"""

import pytest

try:
    from teinte import trouver_flux
except ImportError as e:
    pytest.fail(f"teinte.py sans trouver_flux ({e}).", pytrace=False)


def test_int_assainit():
    assert trouver_flux("eval(int(input()))") == []


def test_str_nassainit_pas():
    assert trouver_flux("eval(str(input()))") == [1]


def test_assainisseur_sur_variable():
    src = 'x = input()\ny = int(x)\neval(y)'
    assert trouver_flux(src) == []


def test_attribut_grain_objet():
    src = 'o.champ = input()\neval(o.autre)'
    assert trouver_flux(src) == [2]


def test_alias_garde_le_statut_de_la_copie():
    src = 'a = input()\nb = a\na = "ok"\neval(b)'
    assert trouver_flux(src) == [4]


def test_alias_dune_valeur_propre():
    src = 'a = 1\nb = a\neval(b)'
    assert trouver_flux(src) == []
