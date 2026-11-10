# Entraînement — analyse de programmes

Programme personnel sur 18 mois, trois heures par jour. Le but est de comprendre comment un programme s'exécute, puis comment on l'analyse sans l'exécuter, jusqu'à construire un **analyseur de teinte** : un outil qui suit les données dangereuses (une saisie utilisateur, par exemple) jusqu'aux endroits où elles peuvent faire du mal (`eval`, une requête SQL…).

Ce travail prolonge ma [plateforme DevSecOps](https://github.com/LayeCoder17). Son moteur détecte 95,6 % des failles de l'OWASP Benchmark, mais donne trop de fausses alertes sur les injections, parce que les outils gratuits qu'elle utilise ne suivent pas les données d'une fonction à l'autre. Comprendre l'analyse de teinte de l'intérieur, c'est la première étape pour réduire ces fausses alertes.

Tout est écrit en Python pur, sans bibliothèque d'analyse.

## Organisation

| Dossier | Contenu |
|---|---|
| `cap/` | Le programme : la feuille de route sur trois mois et le manuel, semaine par semaine (`main.pdf`, source LaTeX). |
| `fondations/` | Pilier 1 : une machine virtuelle à pile (`vm.py`), puis un compilateur pour un petit langage. |
| `analyse-de-programmes/` | Pilier 2 : l'analyseur de teinte (`teinte.py`), construit sur l'arbre syntaxique de Python (`ast`). |

## La règle : une semaine est finie quand son test est vert

Chaque semaine a un fichier de tests écrit **avant** le code. Il sert de correcteur : tant qu'il n'est pas entièrement vert, la semaine n'est pas finie.

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

cd fondations
../.venv/bin/python -m pytest tests/test_semaine1.py
```

## Avancement

Mesuré avec les tests, pas estimé.

| Semaine | Objectif | État |
|---|---|---|
| 1 | Calculette à pile : opcodes, variables, affichage | 5 tests sur 6 |
| 2 | Sauts et boucles (`JMP`, `JZ`), détection des boucles infinies | à faire |
| 3 | Appels de fonctions, pile d'appels | à faire |
| 4 | Compilateur : du texte au bytecode | à faire |
| 5 → 9 | Analyse statique : arbre syntaxique, graphe de flot de contrôle, point fixe, analyse entre fonctions, assainisseurs | à faire |

Les tests des semaines suivantes sont déjà dans le dépôt : ils échouent tant que le code correspondant n'existe pas. C'est normal, c'est la méthode.
