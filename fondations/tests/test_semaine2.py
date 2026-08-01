"""Semaine 2 — le contrôle de flux : les sauts.

Les programmes (prog_compteur, prog_fact_5, ...) sont à écrire dans
programmes.py — c'est l'exercice : penser en bytecode, sauts compris.
"""

import pytest

try:
    from vm import PUSH, LT, run, printed, InfiniteLoopError
    from programmes import (
        prog_compteur,
        prog_fact_5,
        prog_fact_0,
        prog_fizzbuzz,
        prog_boucle_infinie,
    )
except ImportError as e:
    pytest.fail(f"vm.py ou programmes.py incomplet ({e}). Voir README.md.", pytrace=False)


def test_comparaison_vrai():
    assert run([(PUSH, 5), (PUSH, 10), (LT,)]) == [1]


def test_comparaison_faux():
    assert run([(PUSH, 10), (PUSH, 5), (LT,)]) == [0]


def test_compteur_1_a_10():
    assert printed(prog_compteur) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def test_factorielle_5():
    assert printed(prog_fact_5) == [120]


def test_factorielle_0():
    assert printed(prog_fact_0) == [1]


def test_fizzbuzz_debut():
    assert printed(prog_fizzbuzz)[:6] == [1, 2, "Fizz", 4, "Buzz", "Fizz"]


def test_garde_fou_boucle_infinie():
    with pytest.raises(InfiniteLoopError):
        run(prog_boucle_infinie)
