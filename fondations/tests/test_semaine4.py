"""Semaine 4 — du texte au bytecode : ton compilateur.

tokenize(src)     -> liste de tokens, format "NUM:1", "PLUS", ...
compile_eval(src) -> compile une expression, l'exécute, renvoie le sommet.
compile_run(src)  -> compile un programme (x = ...; print ...;), renvoie
                     la liste des sorties de print.
"""

import pytest

try:
    from compilateur import tokenize, compile_eval, compile_run
except ImportError as e:
    pytest.fail(f"compilateur.py incomplet ({e}). Voir README.md.", pytrace=False)


def test_tokenizer():
    assert tokenize("1+2") == ["NUM:1", "PLUS", "NUM:2"]


def test_priorite():
    assert compile_eval("2 + 3 * 4") == 14


def test_parentheses():
    assert compile_eval("(2 + 3) * 4") == 20


def test_associativite_a_gauche():
    assert compile_eval("10 - 2 - 3") == 5


def test_variables_et_print():
    assert compile_run("x = 5; print x * 2;") == [10]


def test_programme_complet():
    assert compile_run("a = 3; b = 4; print a*a+b*b;") == [25]
