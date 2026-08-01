"""Semaine 6 — le graphe de flot de contrôle : les branches.

Règle de jonction : une variable est teintée après un if/else si AU MOINS
UNE branche la teinte (union — la sur-approximation sûre).
"""

import pytest

try:
    from teinte import trouver_flux
except ImportError as e:
    pytest.fail(f"teinte.py sans trouver_flux ({e}).", pytrace=False)


def test_teinte_dans_une_branche_suffit():
    src = 'if c:\n    x = input()\nelse:\n    x = 1\neval(x)'
    assert trouver_flux(src) == [5]


def test_nettoyage_dans_une_seule_branche_ne_suffit_pas():
    src = 'x = input()\nif c:\n    x = "ok"\neval(x)'
    assert trouver_flux(src) == [4]


def test_nettoyage_dans_les_deux_branches_suffit():
    src = 'x = input()\nif c:\n    x = "ok"\nelse:\n    x = "aussi ok"\neval(x)'
    assert trouver_flux(src) == []


def test_branches_toutes_propres():
    src = 'if c:\n    x = 1\nelse:\n    x = 2\neval(x)'
    assert trouver_flux(src) == []
