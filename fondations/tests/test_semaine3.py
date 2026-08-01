"""Semaine 3 — les fonctions : la pile d'appels.

call_run(nom, args) exécute une fonction nommée et renvoie sa valeur de
retour. Les fonctions (carre, fact, fib, est_pair, boucle_infinie) sont
écrites en bytecode dans programmes.py — la manière de les enregistrer
auprès de call_run est TON choix de conception.
"""

import pytest

try:
    from vm import call_run, StackOverflow
    import programmes  # noqa: F401 — enregistre les fonctions
except ImportError as e:
    pytest.fail(f"vm.py ou programmes.py incomplet ({e}). Voir README.md.", pytrace=False)


def test_carre():
    assert call_run("carre", [6]) == 36


def test_factorielle():
    assert call_run("fact", [5]) == 120


def test_factorielle_cas_de_base():
    assert call_run("fact", [0]) == 1


def test_fibonacci():
    assert call_run("fib", [10]) == 55


def test_est_pair():
    assert call_run("est_pair", [10]) == True  # noqa: E712
    assert call_run("est_pair", [7]) == False  # noqa: E712


def test_recursion_sans_cas_de_base_deborde():
    with pytest.raises(StackOverflow):
        call_run("boucle_infinie", [])
