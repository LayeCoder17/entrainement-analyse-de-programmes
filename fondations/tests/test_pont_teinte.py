"""Exercice pont (w4e9) — la teinte dans TA machine.

READ empile une valeur venue de l'extérieur (teintée).
EVAL consomme le sommet ; si la valeur est teintée -> TaintError.
La teinte se propage par les calculs et survit à STORE/LOAD.

Vert ici = tu as écrit du suivi de teinte dynamique. Le Pilier 02
fait la même chose SANS exécuter le programme.
"""

import pytest

try:
    from vm import PUSH, ADD, STORE, LOAD, READ, EVAL, run, TaintError
except ImportError as e:
    pytest.fail(f"vm.py sans READ/EVAL/TaintError ({e}). Voir l'exercice w4e9.", pytrace=False)


def test_eval_dune_valeur_propre_passe():
    run([(PUSH, 2), (EVAL,)])  # ne doit pas lever


def test_eval_dune_valeur_lue_est_refuse():
    with pytest.raises(TaintError):
        run([(READ,), (EVAL,)])


def test_la_teinte_se_propage_par_le_calcul():
    with pytest.raises(TaintError):
        run([(READ,), (PUSH, 1), (ADD,), (EVAL,)])


def test_la_teinte_survit_a_store_load():
    with pytest.raises(TaintError):
        run([(READ,), (STORE, "x"), (LOAD, "x"), (EVAL,)])


def test_une_variable_propre_reste_propre():
    run([(PUSH, 5), (STORE, "y"), (LOAD, "y"), (EVAL,)])  # ne doit pas lever
