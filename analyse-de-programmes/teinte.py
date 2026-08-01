"""Analyseur de teinte — exercice 1.

But : signaler toute valeur issue de input() qui atteint eval().

Usage :
    python3 teinte.py exemples/cas2_variable.py

Sortie attendue : une ligne par flux trouvé, avec le numéro de ligne du eval fautif.
Le fichier cas5_sur.py ne doit RIEN produire.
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
