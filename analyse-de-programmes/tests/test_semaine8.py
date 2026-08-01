"""Semaine 8 — l'inter-procédural : résumés de fonctions.

Une fonction a un résumé : « si son argument est teinté, son retour
l'est-il ? ». Le résumé se calcule une fois et s'applique à chaque appel.
"""

import pytest

try:
    from teinte import trouver_flux
except ImportError as e:
    pytest.fail(f"teinte.py sans trouver_flux ({e}).", pytrace=False)


def test_cas4_appel_qui_propage():
    src = (
        'def passe(a):\n'
        '    return a\n'
        'x = input()\n'
        'eval(passe(x))'
    )
    assert trouver_flux(src) == [4]


def test_fonction_assainissante():
    src = (
        'def sur(a):\n'
        '    return 0\n'
        'x = input()\n'
        'eval(sur(x))'
    )
    assert trouver_flux(src) == []


def test_deux_niveaux():
    src = (
        'def g(a):\n'
        '    return a\n'
        'def f(a):\n'
        '    return g(a)\n'
        'x = input()\n'
        'eval(f(x))'
    )
    assert trouver_flux(src) == [6]


def test_argument_propre_ne_declenche_rien():
    src = (
        'def passe(a):\n'
        '    return a\n'
        'eval(passe(42))'
    )
    assert trouver_flux(src) == []
