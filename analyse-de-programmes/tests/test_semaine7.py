"""Semaine 7 — liste de travail et point fixe : les boucles.

Une teinte née dans un tour de boucle doit être vue aux tours suivants —
un seul passage d'analyse ne suffit pas, il faut itérer jusqu'au point fixe.
"""

import pytest

try:
    from teinte import trouver_flux
except ImportError as e:
    pytest.fail(f"teinte.py sans trouver_flux ({e}).", pytrace=False)


def test_la_teinte_du_tour_precedent():
    # Au 1er tour x est propre ; au 2e, il est teinté par la fin du corps.
    src = 'x = 1\nwhile c:\n    eval(x)\n    x = input()'
    assert trouver_flux(src) == [3]


def test_boucle_entierement_propre():
    src = 'x = 1\nwhile c:\n    eval(x)\n    x = 2'
    assert trouver_flux(src) == []


def test_teinte_qui_survit_apres_la_boucle():
    src = 'x = 1\nwhile c:\n    x = input()\neval(x)'
    assert trouver_flux(src) == [4]


def test_boucles_imbriquees():
    src = (
        'x = 1\n'
        'while a:\n'
        '    while b:\n'
        '        x = input()\n'
        '    eval(x)'
    )
    assert trouver_flux(src) == [5]
