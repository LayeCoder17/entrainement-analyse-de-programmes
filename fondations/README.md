# Pilier 01 — Fondations (VM + compilateur)

Le cours : `~/entrainement/cap/main.pdf` (seconde partie — le manuel).

## Ce que TU écris (les tests l'importent — respecte ces noms)

| Fichier | Contenu | Semaines |
|---|---|---|
| `vm.py` | les opcodes (`PUSH`, `ADD`, …), la classe `VM`, et les aides `run(prog)` (renvoie la pile finale), `printed(prog)` (renvoie la liste des sorties de `PRINT`), `call_run(nom, args)` (S3). Les erreurs : `InfiniteLoopError` (S2), `StackOverflow` (S3), `TaintError` (pont). | S1 → S3 |
| `programmes.py` | tes programmes en bytecode : `prog_compteur`, `prog_fact_5`, `prog_fact_0`, `prog_fizzbuzz`, `prog_boucle_infinie` (S2) ; tes fonctions `carre`, `fact`, `fib`, `est_pair`, `boucle_infinie` enregistrées pour `call_run` (S3). | S2, S3 |
| `compilateur.py` | `tokenize(src)`, `compile_eval(src)`, `compile_run(src)`. | S4 |

## La règle

Une semaine n'est finie que quand son test est **vert** :

```
~/entrainement/.venv/bin/python -m pytest tests/test_semaine1.py
```

Rien d'autre ne compte — ni la case cochée, ni l'impression d'avoir compris.

## La suite

Pilier 02 — Analyse de programmes : `~/entrainement/analyse-de-programmes/teinte.py`
(le flux de l'exercice pont w4e9, deviné sans exécuter).
