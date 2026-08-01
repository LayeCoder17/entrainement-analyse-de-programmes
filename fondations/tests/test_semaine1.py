"""Semaine 1 — la pile et la boucle d'exécution.

Vert = semaine finie. Ces asserts sont ceux du cours, à l'identique.
Interface attendue : voir README.md (vm.py : opcodes, run, printed).
"""

import pytest

try:
    from vm import PUSH, ADD, SUB, MUL, DIV, DUP, SWAP, STORE, LOAD, PRINT, HALT, run, printed
except ImportError as e:
    pytest.fail(
        f"vm.py incomplet ou absent ({e}).\n"
        "Lance depuis ~/entrainement/fondations : python3 -m pytest tests/test_semaine1.py",
        pytrace=False,
    )


def test_add():
    assert run([(PUSH, 2), (PUSH, 3), (ADD,), (HALT,)]) == [5]


def test_ordre_des_operandes():
    assert run([(PUSH, 10), (PUSH, 2), (SUB,), (PUSH, 3), (MUL,)]) == [24]


def test_dup():
    assert run([(PUSH, 7), (DUP,), (MUL,)]) == [49]


def test_swap():
    assert run([(PUSH, 1), (PUSH, 2), (SWAP,), (SUB,)]) == [1]


def test_store_load_print():
    assert printed([(PUSH, 5), (STORE, "x"), (LOAD, "x"), (PRINT,)]) == [5]


def test_division_par_zero_leve_proprement():
    with pytest.raises(ZeroDivisionError):
        run([(PUSH, 5), (PUSH, 0), (DIV,)])
