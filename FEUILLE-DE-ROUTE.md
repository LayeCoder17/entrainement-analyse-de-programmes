# Feuille de route — 3 mois (1er août → 31 octobre 2026)

Tu es mon poulain. Voici le contrat sur 3 mois. Il est exigeant, mesurable,
et tout ce qu'il faut pour le tenir est déjà sur ta machine. Personne ne te
corrigera à la fin — **les tests et le banc te corrigent**, c'est voulu :
c'est comme ça que travaillent les meilleurs.

**L'objectif des 3 mois, en une phrase :**
> Le 31 octobre, tu as construit une machine virtuelle, son compilateur,
> puis un moteur d'analyse statique de teinte — et ce moteur est **mesuré
> sur le banc OWASP** (2 740 cas), chiffres à l'appui, prêt à corroborer
> Semgrep dans ta propre plateforme.

Un développeur qui a fait ça n'est plus un intégrateur : il comprend la
couche d'en dessous et il l'a prouvé. C'est la fondation du niveau mondial —
pas le niveau mondial lui-même : ça, c'est 2-3 ans de ce régime. Tiens la
distance.

---

## Les 5 règles (non négociables)

1. **3 h/jour, 6 j/7** : 2 h à construire · 45 min à lire ce qui te bloque
   ce jour-là · 15 min de note. Le 7e jour : relire sa semaine, zéro code.
2. **Commit et push chaque jour.** Un travail non poussé n'existe pas.
3. **Une seule chose à la fois.** Le pilier en cours, rien d'autre.
   (La plateforme vit sur des créneaux séparés, jamais sur les 3 h.)
4. **Vert ou rien.** Une semaine est finie quand son test passe :
   `~/entrainement/.venv/bin/python -m pytest tests/test_semaineN.py`
   — jamais quand tu la « sens » finie.
5. **Bloqué > 30 min ?** Relis la section du cours concernée, pas internet
   en vrac. Toujours bloqué après 30 min de relecture ? Note précisément où
   ça casse (entrée → attendu → obtenu) et passe à l'exercice suivant ;
   reviens-y le lendemain à froid. Un blocage écrit est à moitié résolu.

---

## MOIS 1 — Août · Pilier 01 : Fondations (VM + compilateur)

Le cours : `fondations/atelier-fondations.html` (Module 0 d'abord).
Tu écris `vm.py`, `programmes.py`, `compilateur.py` — interface dans
`fondations/README.md`.

| Semaine | Tu construis | Fini quand |
|---|---|---|
| S1 (1–8 août) | La pile et la boucle fetch/decode/execute | `test_semaine1.py` vert |
| S2 (9–15) | Les sauts : if, boucles, garde-fou | `test_semaine2.py` vert |
| S3 (16–22) | Les fonctions : frames, call stack, récursion | `test_semaine3.py` vert |
| S4 (23–31) | Tokenizer → parser → AST → codegen | `test_semaine4.py` vert |

**Objectif de fin de mois (à vérifier le 31 août) :**
- [ ] Les 4 tests de semaine verts.
- [ ] Une **factorielle écrite dans TON langage**, compilée par TON
      compilateur, exécutée par TA VM.
- [ ] L'exercice pont vert (`test_pont_teinte.py`) : ta VM propage une
      teinte et refuse `EVAL` sur une valeur venue de l'extérieur.
- [ ] ≥ 24 commits dans `~/entrainement`.
- [ ] Tu réponds à voix haute aux questions Q de chaque semaine, sans notes.

**Lecture du mois** : Crafting Interpreters, partie III (craftinginterpreters.com)
— en appui, jamais à la place de coder. Semaine 4 : compare ton bytecode à
celui de CPython avec `import dis`.

---

## MOIS 2 — Septembre · Pilier 02 : Analyse statique de teinte

Le renversement : au pilier 01 ta machine **exécutait** et suivait la teinte
en direct. Maintenant tu dois deviner les mêmes flux **sans exécuter** —
c'est toute la difficulté et toute la valeur. Terrain :
`analyse-de-programmes/teinte.py` (les 5 cas d'épreuve y sont).

| Semaine | Tu construis | Le déclic à conquérir |
|---|---|---|
| S5 (1–7 sept) | Parcours d'AST, propagation naïve source→puits | le programme est une donnée |
| S6 (8–14) | Graphe de flot de contrôle : blocs, branches, boucles | pourquoi la version linéaire ment |
| S7 (15–21) | **Liste de travail + point fixe** | la semaine décisive du trimestre |
| S8 (22–28) | Inter-procédural : graphe d'appels, résumés | le contexte, et pourquoi c'est dur |
| S9 (29 sept–5 oct) | Assainisseurs, champs, alias simples | quand s'arrêter de sur-approximer |

**Objectif de fin de mois :**
- [ ] Les 5 cas d'épreuve corrects (dont le cas 5 : **zéro faux positif**).
- [ ] Ton analyseur survit à : réaffectation, branches if/else, boucle
      while, deux fonctions imbriquées. Écris ces cas en tests toi-même —
      savoir écrire le test qui te piège EST la compétence.
- [ ] Tu sais expliquer à voix haute : pourquoi une boucle force un point
      fixe, et pourquoi l'analyse sur-approxime au lieu de deviner juste.

**Lecture du mois** : *Static Program Analysis* de Møller & Schwartzbach
(cs.au.dk/~amoeller/spa — gratuit, LA référence). Chapitres flot de données
et treillis, au moment des semaines 6-7, pas avant. C'est là que tu croiseras
union-find pour de vrai (analyse de pointeurs de Steensgaard).

---

## MOIS 3 — Octobre · Pilier 03 : La mesure, puis l'arme

Un analyseur non mesuré est une opinion. Tu as déjà l'outil de mesure :
ton banc OWASP (2 740 cas, commande `banc_owasp` dans ta plateforme).

| Semaine | Tu fais | Fini quand |
|---|---|---|
| S10 (6–12 oct) | Porter l'analyseur sur du code réaliste ; corpus d'essai tiré du banc | il tourne sur des fichiers entiers sans planter |
| S11 (13–19) | **Mesure** : TPR/FPR sur les catégories injection du banc | un tableau de chiffres, honnête |
| S12 (20–26) | Améliorer LE pire faux positif récurrent, re-mesurer | le chiffre bouge, tu sais pourquoi |
| S13 (27–31) | Note d'ingénieur : méthode, chiffres, limites (2 pages) + prototype de corroboration dans la plateforme | la note est relisible par un tiers |

**Objectif de fin de trimestre (le 31 octobre) :**
- [ ] Un tableau TPR/FPR de TON moteur face au banc, catégorie par catégorie.
- [ ] Une note de 2 pages qui tiendrait devant un jury ou un client.
- [ ] (Ambitieux, pas obligatoire) Ton moteur branché en **corroboration**
      dans la plateforme : une injection signalée par Semgrep ET confirmée
      par ton flux de teinte = confiance haute ; signalée par Semgrep seul =
      rétrogradée. C'est l'attaque directe de tes 57,8 % de faux positifs.

---

## Le protocole hebdomadaire (chaque dimanche, 30 min)

1. Relis ta note de la semaine. Complète ce qui manque.
2. Relance TOUS les tests des semaines passées (pas seulement la dernière —
   une régression silencieuse est une leçon gratuite).
3. Écris 3 lignes : ce qui a marché · où j'ai perdu du temps · le piège
   de la semaine en une phrase.
4. `git log --oneline` : si la semaine a moins de 6 commits, la règle 2
   n'a pas été tenue. Pas d'excuse, un constat.

## Si tu décroches

Une semaine ratée ne casse pas le trimestre — deux d'affilée, si. La marge
est déjà dans le plan (S13 est compressible). Le seul échec réel serait de
remplacer « construire » par « regarder des tutoriels ». Quand tu doutes,
reviens à la règle 4 : lance les tests. Le vert dit où tu en es, pas ton
humeur.

---

*Établi le 1er août 2026. Prochaine révision : le 31 août, objectifs du
mois 1 en main.*
