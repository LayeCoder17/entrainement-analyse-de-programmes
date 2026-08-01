"""Analyseur de teinte — Pilier 02 (manuel du mois 2 : cap/main.pdf).

But : signaler toute valeur issue de input() qui atteint eval().

Contrat d'interface (les tests officiels s'appuient dessus) :
    trouver_flux(source: str) -> list[int]
        reçoit du code Python en chaîne, renvoie la liste TRIÉE des numéros
        de ligne des eval atteints par une valeur d'input(). Vide = rien.

Usage en ligne de commande :
    python3 teinte.py exemples/cas2_variable.py

Les tests, semaine par semaine :
    ~/entrainement/.venv/bin/python -m pytest tests/test_semaine5.py
"""

import ast
import sys


def analyser(code_source, nom_fichier):
    arbre = ast.parse(code_source)

    # ========================================================================
    # À TOI DE JOUER.
    #
    # Tout ce qui suit est à écrire. Trois questions à te poser, dans l'ordre :
    #
    #   1. Comment je représente « ce que je crois dangereux » à un instant
    #      donné du programme ?
    #   2. Que se passe-t-il dans cette représentation quand je rencontre
    #      une affectation ?
    #   3. Comment je parcours l'arbre — et est-ce que l'ordre dans lequel
    #      je le parcours ressemble à l'ordre dans lequel le programme
    #      s'exécute ?
    #
    # Pour voir à quoi ressemble un arbre :
    #     python3 -c "import ast; print(ast.dump(ast.parse(open('exemples/cas2_variable.py').read()), indent=2))"
    #
    # Outils du module ast que tu vas probablement croiser :
    #     ast.parse, ast.dump, ast.walk, ast.NodeVisitor,
    #     et les types de nœuds : Assign, Name, Call, FunctionDef, Return.
    # ========================================================================

    raise NotImplementedError("écris ton analyse ici")


def main():
    if len(sys.argv) != 2:
        print("usage : python3 teinte.py <fichier.py>")
        return 1
    chemin = sys.argv[1]
    with open(chemin) as f:
        analyser(f.read(), chemin)
    return 0


if __name__ == "__main__":
    sys.exit(main())
