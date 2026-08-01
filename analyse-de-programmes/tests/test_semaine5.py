"""Semaine 5 — AST et propagation naïve.

Contrat : teinte.py expose trouver_flux(source: str) -> liste des numéros
de ligne des appels de puits (eval) atteints par une valeur d'input().
Liste vide = rien à signaler.
"""

import pytest

try:
    from teinte import trouver_flux
except ImportError as e:
    pytest.fail(
        f"teinte.py sans trouver_flux ({e}).\n"
        "Lance depuis ~/entrainement/analyse-de-programmes.",
        pytrace=False,
    )


def test_cas1_direct():
    assert trouver_flux("eval(input())") == [1]


def test_cas2_variable():
    assert trouver_flux("x = input()\neval(x)") == [2]


def test_cas3_chaine():
    src = "x = input()\ny = x\nz = y\neval(z)"
    assert trouver_flux(src) == [4]


def test_cas5_constante_sure():
    assert trouver_flux('x = "constante sure"\neval(x)') == []


def test_reaffectation_propre_tue_la_teinte():
    src = 'x = input()\nx = "ok"\neval(x)'
    assert trouver_flux(src) == []


def test_reaffectation_qui_teinte():
    src = 'x = "ok"\nx = input()\neval(x)'
    assert trouver_flux(src) == [3]


def test_chaine_dans_eval_nest_pas_la_variable():
    # eval("x") évalue la CHAÎNE "x", pas la variable teintée x.
    src = 'x = input()\neval("x")'
    assert trouver_flux(src) == []
