# Entraînement — analyse de programmes

C'est mon programme d'entraînement personnel, sur dix-huit mois, que je mène en
parallèle de mon master. Je veux d'abord comprendre comment un programme s'exécute, puis
comment on l'analyse sans l'exécuter. L'objectif final est d'écrire un analyseur
de teinte, c'est-à-dire un outil qui suit une donnée dangereuse, comme une
saisie utilisateur, jusqu'aux endroits où elle peut faire du mal, comme un
`eval` ou une requête SQL.

Ce travail prolonge ma plateforme DevSecOps. Son moteur détecte 95,6 % des
failles de l'OWASP Benchmark, mais il donne trop de fausses alertes sur les
injections, parce que les outils gratuits qu'il utilise ne suivent pas les
données d'une fonction à l'autre. Comprendre l'analyse de teinte de l'intérieur
est la première étape pour réduire ces fausses alertes.

Tout est écrit en Python pur, sans bibliothèque d'analyse.

## Organisation

Le dossier `cap` contient le programme lui-même : la feuille de route sur trois
mois et le manuel, semaine par semaine, en PDF avec sa source LaTeX.

Le dossier `fondations` contient une machine virtuelle à pile, dans `vm.py`.
Elle sera suivie d'un compilateur pour un petit langage.

Le dossier `analyse-de-programmes` contient l'analyseur de teinte, dans
`teinte.py`, construit sur l'arbre syntaxique de Python.

## Méthode

Chaque semaine a un fichier de tests, écrit avant le code. Ces tests servent de
correcteur : une semaine n'est finie que lorsque tous ses tests passent. Les
tests des semaines suivantes sont déjà dans le dépôt et échouent tant que le
code correspondant n'existe pas. C'est voulu.

Pour lancer les tests de la première semaine :

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cd fondations
../.venv/bin/python -m pytest tests/test_semaine1.py
```

## Avancement

La première semaine est terminée. La machine virtuelle sait calculer, ranger et
relire des variables, et afficher des résultats. Ses six tests passent.

La suite du premier mois ajoute les sauts et les boucles, puis les appels de
fonctions, puis un compilateur qui transforme du texte en instructions pour la
machine. Le deuxième mois passe à l'analyse statique : l'arbre syntaxique, le
graphe de flot de contrôle, l'analyse par point fixe, l'analyse entre fonctions
et la reconnaissance des fonctions qui nettoient les données.
