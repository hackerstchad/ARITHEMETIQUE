<div align="center">

# arithmentique

<img width="1919" height="1006" alt="Capture d’écran 2026-12-05 033503" src="https://github.com/user-attachments/assets/91e3d733-a79a-4e97-8833-eb50575c3a94" />



### Guide complet de l’arithmétique — de A à Z

**Auteur :** [hackerstchad](https://github.com/hackerstchad)  
**Version :** 1.0.0  
**Date :** 3 décembre 2026  
**Licence :** CC BY-SA 4.0 — libre d’utilisation, merci de créditer l’auteur.

![badge: arithmetic](https://img.shields.io/badge/topic-arithmetic-brightgreen?style=for-the-badge)
![badge: A-Z](https://img.shields.io/badge/coverage-A%20%E2%86%92%20Z-blue?style=for-the-badge)
![badge: lines](https://img.shields.io/badge/lines-1000%2B-orange?style=for-the-badge)
![badge: author](https://img.shields.io/badge/author-hackerstchad-purple?style=for-the-badge)

> « L’arithmétique est la reine des sciences ; elle est la mère de toutes les autres. »  
> — attribué à Carl Friedrich Gauss

</div>

---

## Sommaire général

1. [Présentation](#1-présentation)
2. [Architecture de ce document et du projet](#2-architecture-de-ce-document-et-du-projet)
3. [Bases fondamentales](#3-bases-fondamentales)
4. [Guide A → Z](#4-guide-a--z)
   - [A — Addition](#a--addition)
   - [B — Bases de numération](#b--bases-de-numération)
   - [C — Calcul, commutativité, conversion](#c--calcul-commutativité-conversion)
   - [D — Division, décimaux, différence](#d--division-décimaux-différence)
   - [E — Exposants, équations, estimation](#e--exposants-équations-estimation)
   - [F — Fractions, factorisation](#f--fractions-factorisation)
   - [G — Grand commun diviseur (PGCD)](#g--grand-commun-diviseur-pgcd)
   - [H — Hexadécimal et histoire](#h--hexadécimal-et-histoire)
   - [I — Inverses, identité, irrationnels](#i--inverses-identité-irrationnels)
   - [J — Justesse, précision, arrondis](#j--justesse-précision-arrondis)
   - [K — Constantes et préfixes SI](#k--constantes-et-préfixes-si)
   - [L — Logarithmes](#l--logarithmes)
   - [M — Multiplication, modulo, moyenne](#m--multiplication-modulo-moyenne)
   - [N — Nombres et ensembles](#n--nombres-et-ensembles)
   - [O — Opérations et ordre de priorité](#o--opérations-et-ordre-de-priorité)
   - [P — Pourcentages, puissances, PPCM](#p--pourcentages-puissances-ppcm)
   - [Q — Quotient et quadratique](#q--quotient-et-quadratique)
   - [R — Racines, rapports, reste](#r--racines-rapports-reste)
   - [S — Soustraction, séries, signes](#s--soustraction-séries-signes)
   - [T — Taux, tables, théorème fondamental](#t--taux-tables-théorème-fondamental)
   - [U — Unités et unicité](#u--unités-et-unicité)
   - [V — Valeur absolue, vitesse, vérification](#v--valeur-absolue-vitesse-vérification)
   - [W — Whole numbers et problèmes mots](#w--whole-numbers-et-problèmes-mots)
   - [X — Inconnue et équations](#x--inconnue-et-équations)
   - [Y — Yield / rendement](#y--yield--rendement)
   - [Z — Zéro et ensemble ℤ](#z--zéro-et-ensemble-ℤ)
5. [Algorithmes et implémentations](#5-algorithmes-et-implémentations)
6. [Ressources, livres et liens](#6-ressources-livres-et-liens)
7. [Exercices complets corrigés](#7-exercices-complets-corrigés)
8. [Annexes](#8-annexes)
9. [À propos de l’auteur](#9-à-propos-de-lauteur)

---

## 1. Présentation

### 1.1 Qu’est-ce que l’arithmétique ?

L’**arithmétique** est la branche des mathématiques qui étudie les **nombres** et les **opérations** que l’on peut effectuer sur eux : addition, soustraction, multiplication, division, élévation à une puissance, extraction de racines, calcul modulo, etc.

Elle se distingue :

- de l’**algèbre**, qui introduit des symboles et des structures plus abstraites ;
- de la **géométrie**, qui étudie les formes et l’espace ;
- de l’**analyse**, qui étudie les limites, la continuité et les fonctions.

Mais en pratique, l’arithmétique est le **socle** de toutes ces disciplines. On la retrouve dans :

- la physique (mesures, unités, conversions) ;
- l’informatique (calcul binaire, virgule flottante, cryptographie) ;
- la finance (intérêts, pourcentages, amortissement) ;
- la statistique (moyennes, taux, probabilités) ;
- la vie quotidienne (prix, temps, distances, recettes).

### 1.2 Objectif de ce README

Ce document est un **référentiel unique** qui couvre :

1. les **bases** (ensembles de nombres, opérations, propriétés) ;
2. un **guide A → Z** où chaque lettre correspond à un concept clé ;
3. des **algorithmes** avec du pseudo-code et du Python ;
4. une **architecture** de projet suggérée pour créer ta propre bibliothèque d’arithmétique ;
5. des **ressources** (livres, sites, cours) pour aller plus loin ;
6. des **exercices corrigés** pour pratiquer ;
7. des **annexes** (tables, constantes, glossaire, FAQ).

> ⚠️ Ce guide est volontairement dense. Prends-le comme un manuel : lis une lettre à la fois, fais les exercices, puis passe à la suivante.

### 1.3 Convention typographique

| Symbole | Signification |
|---|---|
| `ℕ` | Entiers naturels (0, 1, 2, 3, …) |
| `ℤ` | Entiers relatifs (…, -2, -1, 0, 1, 2, …) |
| `ℚ` | Nombres rationnels (fractions) |
| `ℝ` | Nombres réels |
| `ℂ` | Nombres complexes |
| `≡` | Équivalence / congruence |
| `⇒` | Implication logique |
| `⇔` | Équivalence logique |
| `∀` | Pour tout |
| `∃` | Il existe |
| `∈` | Appartient à |
| `⊂` | Sous-ensemble de |
| `Σ` | Somme |
| `Π` | Produit |
| `√` | Racine carrée |
| `∣` | Divise (ex. `3 ∣ 12`) |
| `∤` | Ne divise pas |

### 1.4 Parcours recommandé

```mermaid
graph LR
    A[Débutant] --> B[Bases §3]
    B --> C[Lettres A→M]
    C --> D[Lettres N→Z]
    D --> E[Algorithmes §5]
    E --> F[Exercices §7]
    F --> G[Expert]
    G -.-> H[Ressources §6]
```

| Niveau | Lettres conseillées | Temps estimé |
|---|---|---|
| Débutant | A, C, D, M, N, O, S, Z | 2–3 h |
| Intermédiaire | B, E, F, G, I, P, Q, R, T, U, V | 4–6 h |
| Avancé | H, J, K, L, W, X, Y + §5 | 6–10 h |

---

## 2. Architecture de ce document et du projet

### 2.1 Architecture du README

Le fichier est organisé en **9 blocs** :

```
README.md
├── 1. Présentation          → contexte, objectifs, conventions
├── 2. Architecture          → structure du doc + structure du projet
├── 3. Bases fondamentales   → ensembles, opérations, propriétés
├── 4. Guide A → Z           → 26 sections thématiques
├── 5. Algorithmes           → pseudo-code + Python + complexité
├── 6. Ressources            → livres, sites, cours, outils
├── 7. Exercices corrigés    → 60 exercices avec solutions
├── 8. Annexes               → tables, constantes, glossaire, FAQ
└── 9. Auteur                → hackerstchad, licence, contact
```

### 2.2 Architecture du projet suggéré

Si tu veux transformer ce guide en **bibliothèque Python** (`arithmentique`), voici l’arborescence recommandée :

```
arithmentique/
├── README.md                 ← ce fichier
├── LICENSE                   ← CC BY-SA 4.0
├── pyproject.toml            ← métadonnées, dépendances, entrypoints
├── requirements.txt          ← dépendances minimales
├── src/
│   └── arithmentique/
│       ├── __init__.py       ← exports publics, version
│       ├── core.py           ← addition, soustraction, multiplication, division
│       ├── bases.py          ← conversion de bases (2, 8, 10, 16)
│       ├── fractions.py      ← classe Fraction, simplification, PPCM
│       ├── modular.py        ← modulo, inverse modulaire, CRT, exponentiation rapide
│       ├── primes.py          ← crible, test de primalité, factorisation
│       ├── powers.py         ← puissances, racines, logarithmes
│       ├── stats.py          ← moyenne, médiane, variance,Pourcentages
│       ├── precision.py      ← arrondis, virgule fixe, Decimal
│       ├── utils.py          ← validation, parsing, formatage
│       ├── cli.py            ← interface en ligne de commande (argparse/rich)
│       └── errors.py         ← exceptions personnalisées
├── tests/
│   ├── test_core.py
│   ├── test_bases.py
│   ├── test_fractions.py
│   ├── test_modular.py
│   ├── test_primes.py
│   └── test_precision.py
├── examples/
│   ├── calculatrice.py
│   ├── convertisseur_bases.py
│   └── generateur_tables.py
├── docs/
│   ├── guide_a_z.md         ← extrait du §4
│   └── api.md               ← documentation des fonctions
├── data/
│   └── constantes.json      ← π, e, φ, unités SI
└── .github/
    └── workflows/
        └── ci.yml           ← tests automatiques
```

### 2.3 Rôle de chaque module

| Module | Responsabilité | Fonctions clés |
|---|---|---|
| `core.py` | Opérations élémentaires | `add`, `sub`, `mul`, `divmod_safe`, `check_order` |
| `bases.py` | Changement de base | `to_base`, `from_base`, `is_valid_digits` |
| `fractions.py` | Arithmétique rationnelle | `Fraction`, `gcd`, `lcm`, `simplify` |
| `modular.py` | Arithmétique modulaire | `mod`, `mod_inverse`, `pow_mod`, `crt` |
| `primes.py` | Nombres premiers | `sieve`, `is_prime`, `factorize`, `next_prime` |
| `powers.py` | Puissances et racines | `pow_int`, `isqrt`, `ilog`, `logb` |
| `stats.py` | Statistiques de base | `mean`, `median`, `percent`, `variance` |
| `precision.py` | Contrôle des arrondis | `round_half_up`, `fixed`, `decimal_add` |
| `utils.py` | Utilitaires transverses | `parse_number`, `format_e164_like` (exemple générique) |
| `cli.py` | Interface utilisateur | `main`, `cmd`, `interactive` |

### 2.4 Flux de données (data flow)

```
Utilisateur
   │
   ▼
cli.py  ──parse──▶ utils.py
   │                  │
   ▼                  ▼
core.py / fractions.py / modular.py / primes.py
   │
   ▼
precision.py (formatage final)
   │
   ▼
Console / JSON / CSV
```

### 2.5 Choix de design

1. **Local-first** : aucun appel réseau nécessaire pour les calculs.
2. **Typage strict** : `from __future__ import annotations` + annotations partout.
3. **Tests unitaires** : chaque fonction publique a au moins 3 tests (cas nominal, cas limite, cas d’erreur).
4. **Décimal vs flottant** : utiliser `decimal.Decimal` pour l’argent, `float` pour les sciences.
5. **Explicite > implicite** : lever une exception plutôt que deviner une conversion hasardeuse.

---

## 3. Bases fondamentales

### 3.1 Les ensembles de nombres

| Ensemble | Notation | Exemples | Remarque |
|---|---|---|---|
| Naturels | ℕ | 0, 1, 2, 3, … | Parfois ℕ\* exclut 0 |
| Relatifs | ℤ | -3, -2, -1, 0, 1, … | ℕ ⊂ ℤ |
| Rationnels | ℚ | 1/2, -3/4, 5 (=5/1) | ℤ ⊂ ℚ |
| Réels | ℝ | √2, π, -0,125 | ℚ ⊂ ℝ |
| Complexes | ℂ | 2+3i, i² = -1 | ℝ ⊂ ℂ |

Chaîne d’inclusion :

```
ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ
```

### 3.2 Les quatre opérations

| Opération | Symbole | Terminologie | Exemple |
|---|---|---|---|
| Addition | `+` | somme | 7 + 5 = 12 |
| Soustraction | `−` | différence | 7 − 5 = 2 |
| Multiplication | `×` ou `·` | produit | 7 × 5 = 35 |
| Division | `÷` ou `/` | quotient | 35 ÷ 5 = 7 |

### 3.3 Propriétés fondamentales

Soient `a`, `b`, `c` des nombres réels.

| Propriété | Addition | Multiplication |
|---|---|---|
| Commutativité | `a + b = b + a` | `a × b = b × a` |
| Associativité | `(a + b) + c = a + (b + c)` | `(a × b) × c = a × (b × c)` |
| Élément neutre | `a + 0 = a` | `a × 1 = a` |
| Élément inverse | `a + (−a) = 0` | `a × (1/a) = 1` (si `a ≠ 0`) |
| Distributivité | `a × (b + c) = a×b + a×c` | — |

⚠️ La soustraction et la division **ne sont ni commutatives ni associatives** :

- `7 − 5 ≠ 5 − 7`
- `20 ÷ 4 ≠ 4 ÷ 20`
- `(20 ÷ 4) ÷ 2 = 2,5` alors que `20 ÷ (4 ÷ 2) = 10`

### 3.4 Ordre des opérations (PEMDAS / BODMAS)

Priorité, de la plus haute à la plus basse :

1. **P**arenthèses / **B**rackets — `( … )`, `[ … ]`, `{ … }`
2. **E**xponents / **O**rders — puissances, racines
3. **M**ultiplication et **D**ivision (de gauche à droite)
4. **A**ddition et **S**oustraction (de gauche à droite)

Exemple :

```
8 + 2 × (3² − 1) ÷ 4
= 8 + 2 × (9 − 1) ÷ 4
= 8 + 2 × 8 ÷ 4
= 8 + 16 ÷ 4
= 8 + 4
= 12
```

### 3.5 Signes et nombres relatifs

| Expression | Règle | Exemple |
|---|---|---|
| `+ × +` | `+` | `3 × 2 = 6` |
| `+ × −` | `−` | `3 × (−2) = −6` |
| `− × −` | `+` | `(−3) × (−2) = 6` |
| `− ÷ −` | `+` | `(−12) ÷ (−3) = 4` |

### 3.6 Vocabulaire essentiel

| Mot | Définition courte |
|---|---|
| Somme | Résultat d’une addition |
| Différence | Résultat d’une soustraction |
| Produit | Résultat d’une multiplication |
| Quotient | Résultat d’une division |
| Reste | Ce qui reste après division euclidienne |
| Diviseur | Nombre qui divise exactement un autre |
| Multiple | Résultat de la multiplication par un entier |
| Facteur | Nombremultiplié dans un produit |
| Exposant | Nombre de fois où la base est répétée |
| Base | Nombre élevé à une puissance |
| Arrondi | Valeur approchée à une précision donnée |

---

## 4. Guide A → Z

> Chaque lettre est autonome. Tu peux la lire seule ou suivre l’ordre complet.

---

### A — Addition {#a--addition}

> **Mot-clé :** somme · **Symbole :** `+` · **Réciprocité :** soustraction

#### Définition

L’addition est l’opération qui combine deux nombres, appelés **termes**, pour en produire un troisième appelé **somme**.

```
a + b = c
a, b = termes ; c = somme
```

#### Notation et lecture

- `12 + 7` se lit « douze plus sept ».
- `Σ` (sigma majuscule) représente une somme de plusieurs termes :

```
Σ(i=1→4) i = 1 + 2 + 3 + 4 = 10
```

#### Propriétés

1. Commutative : `a + b = b + a`
2. Associative : `(a + b) + c = a + (b + c)`
3. Neutre : `a + 0 = a`
4. Inverse : `a + (−a) = 0`
5. Croissance : si `b > 0`, alors `a + b > a`

#### Exemples

```text
  347
+ 128
-----
  475
```

Détail : 7+8 = 15 → on pose 5, on retient 1 ; 4+2+1 = 7 ; 3+1 = 4.

####Addition mentale (astuce)

Pour `58 + 27` : `58 + 20 = 78`, puis `78 + 7 = 85`.

#### Erreurs fréquentes

- Oublier la retenue.
- Additionner les dizaines avant les unités sans report.
- Confondre `+` et `−` dans une expression avec parenthèses.

#### Exercices corrigés

**Ex. A1.** Calcule `1 + 2 + 3 + … + 100`.

<details>
<summary>Correction</summary>

Formule de Gauss : `n(n+1)/2 = 100×101/2 = 5050`.
</details>

**Ex. A2.** Calcule `(−15) + 8 + (−3)`.

<details>
<summary>Correction</summary>

`(−15) + 8 = −7`, puis `−7 + (−3) = −10`.
</details>

#### Outils

- [Khan Academy — Addition](https://www.khanacademy.org/math/arithmetic/add-subtract)
- [Wikipedia — Addition](https://fr.wikipedia.org/wiki/Addition)

---

### B — Bases de numération {#b--bases-de-numération}

> **Mot-clé :** base, radical · **Bases courantes :** 2, 8, 10, 16

#### Définition

Une **base** `b` est le nombre de symboles distincts utilisés pour représenter les nombres. En base `b`, les chiffres vont de `0` à `b−1`.

| Base | Nom | Chiffres | Exemple |
|---|---|---|---|
| 2 | Binaire | 0,1 | `1011₂` |
| 8 | Octal | 0..7 | `17₈` |
| 10 | Décimal | 0..9 | `123₁₀` |
| 16 | Hexadécimal | 0..9,A..F | `FF₁₆` |

#### Écriture positionnelle

Un nombre `dₙ…d₁d₀` en base `b` vaut :

```
Σ(dᵢ × bⁱ) = dₙ×bⁿ + … + d₁×b¹ + d₀×b⁰
```

Exemple : `1011₂ = 1×2³ + 0×2² + 1×2¹ + 1×2⁰ = 8 + 0 + 2 + 1 = 11₁₀`.

#### Conversion décimal → base b

Algorithme : divisions successives par `b`, on lit les restes **de bas en haut**.

```
Convertir 45 en binaire :
45 ÷ 2 = 22 reste 1
22 ÷ 2 = 11 reste 0
11 ÷ 2 = 5  reste 1
5  ÷ 2 = 2  reste 1
2  ÷ 2 = 1  reste 0
1  ÷ 2 = 0  reste 1
→ 101101₂
```

#### Erreurs fréquentes

- Lire les restes dans le mauvais ordre.
- Utiliser un chiffre ≥ base (ex. `2` en binaire).
- Oublier le suffixe de base quand plusieurs bases coexistent.

#### Exercices corrigés

**Ex. B1.** Convertis `0b1101` en décimal.

<details>
<summary>Correction</summary>

`1×8 + 1×4 + 0×2 + 1×1 = 13`.
</details>

**Ex. B2.** Convertis `255₁₀` en hexadécimal.

<details>
<summary>Correction</summary>

`255 ÷ 16 = 15 reste 15 (F)` ; `15 → F` ; donc `FF₁₆`.
</details>

#### Outils

- [Wikipedia — Base (mathématiques)](https://fr.wikipedia.org/wiki/Base_(math%C3%A9matiques))
- [RapidTables — Convertisseur de bases](https://www.rapidtables.com/convert/number/base-converter.html)

---

### C — Calcul, commutativité, conversion {#c--calcul-commutativité-conversion}

> **Mot-clé :** calcul mental · **Notion clé :** commutativité

#### Définition

Le **calcul** désigne l’ensemble des techniques permettant d’obtenir un résultat numérique. Le **calcul mental** privilégie les astuces et la décomposition.

#### Commutativité

Une opération `∗` est commutative si `a ∗ b = b ∗ a`.

| Opération | Commutative ? |
|---|---|
| Addition | ✅ oui |
| Multiplication | ✅ oui |
| Soustraction | ❌ non |
| Division | ❌ non |
| Exponentiation | ❌ non (`2³ ≠ 3²`) |

#### Techniques de calcul mental

1. **Décomposition** : `47 + 28 = 47 + 30 − 2 = 75`.
2. **Arrondi compensé** : `199 × 3 = 200×3 − 3 = 597`.
3. **Facteur commun** : `7×13 + 7×7 = 7×(13+7) = 140`.
4. **Doublage / moitié** : `25×16 = (100/4)×16 = 100×4 = 400`.

#### Conversion d’unités (aperçu)

| Grandeur | Unités | Facteur |
|---|---|---|
| Longueur | km → m | ×1000 |
| Masse | kg → g | ×1000 |
| Temps | h → min | ×60 |
| Mémoire | Go → Mo | ×1024 (informatique) ou ×1000 (SI) |

#### Exercices corrigés

**Ex. C1.** Calcule mentalement `99 × 47`.

<details>
<summary>Correction</summary>

`100×47 − 47 = 4700 − 47 = 4653`.
</details>

**Ex. C2.** `a×b = b×a` est-il toujours vrai dans ℝ ?

<details>
<summary>Correction</summary>

Oui pour la multiplication réelle. Ce n’est pas vrai pour les matrices, ni pour la division.
</details>

#### Outils

- [Wikipedia — Commutativité](https://fr.wikipedia.org/wiki/Commutativit%C3%A9)
- [Khan Academy — Astuces de calcul mental](https://www.khanacademy.org/math/arithmetic)

---

### D — Division, décimaux, différence {#d--division-décimaux-différence}

> **Mot-clé :** quotient, reste · **Symbole :** `÷` ou `/`

#### Définition : division euclidienne

Pour `a` (dividende) et `b ≠ 0` (diviseur), il existe un unique couple `(q, r)` tel que :

```
a = b×q + r      avec 0 ≤ r < |b|
q = quotient ; r = reste
```

Exemple : `29 = 5×5 + 4` → `q = 5`, `r = 4`.

#### Division exacte

Si `r = 0`, on dit que `b` divise `a` : `b ∣ a`.

```
36 ÷ 6 = 6, reste 0 → 6 ∣ 36
```

#### Nombres décimaux

Un nombre décimal s’écrit avec une virgule (ou un point en anglais) :

```
3,14 = 3 + 1/10 + 4/100 = 314/100
```

#### Différence

La différence entre `a` et `b` est `a − b`. Si `a ≥ b`, elle est positive ; sinon négative.

#### Erreurs fréquentes

- Diviser par zéro (interdit).
- Croire que `a ÷ b = b ÷ a`.
- Mal placer la virgule lors d’une multiplication de décimaux.

#### Exercices corrigés

**Ex. D1.** Donne le quotient et le reste de `100 ÷ 7`.

<details>
<summary>Correction</summary>

`100 = 7×14 + 2` → `q = 14`, `r = 2`.
</details>

**Ex. D2.** Calcule `0,25 × 0,4`.

<details>
<summary>Correction</summary>

`25×4 = 100` avec 4 décimales au total → `0,100 = 0,1`.
</details>

#### Outils

- [Wikipedia — Division euclidienne](https://fr.wikipedia.org/wiki/Division_euclidienne)
- [WolframAlpha — division](https://www.wolframalpha.com/)

---

### E — Exposants, équations, estimation {#e--exposants-équations-estimation}

> **Mot-clé :** puissance · **Symbole :** `aⁿ`

#### Définition

`aⁿ` signifie que `a` (la **base**) est multiplié `n` fois par lui-même (`n` = **exposant**).

```
aⁿ = a × a × … × a   (n facteurs)
a⁰ = 1 (si a ≠ 0)
a⁻ⁿ = 1/aⁿ
```

#### Règles des exposants

| Règle | Formule | Exemple |
|---|---|---|
| Produit | `aᵐ × aⁿ = aᵐ⁺ⁿ` | `2³×2² = 2⁵ = 32` |
| Quotient | `aᵐ ÷ aⁿ = aᵐ⁻ⁿ` | `2⁵÷2² = 2³ = 8` |
| Puissance de puissance | `(aᵐ)ⁿ = aᵐⁿ` | `(2³)² = 2⁶ = 64` |
| Produit de bases | `(ab)ⁿ = aⁿbⁿ` | `(2×3)² = 36` |
| Quotient de bases | `(a/b)ⁿ = aⁿ/bⁿ` | `(4/2)³ = 8` |

#### Équation simple

Une équation du premier degré `ax + b = 0` se résout par :

```
x = −b/a   (a ≠ 0)
```

#### Estimation

Estimer consiste à donner une valeur approchée rapidement.

```
Estimation de 198 × 51 ≈ 200 × 50 = 10 000
(Valeur exacte : 10 098)
```

#### Exercices corrigés

**Ex. E1.** Calcule `2¹⁰`.

<details>
<summary>Correction</summary>

`1024`.
</details>

**Ex. E2.** Résous `3x − 7 = 11`.

<details>
<summary>Correction</summary>

`3x = 18` → `x = 6`.
</details>

#### Outils

- [Wikipedia — Exposant](https://fr.wikipedia.org/wiki/Exposant)
- [Khan Academy — Exponents](https://www.khanacademy.org/math/cc-eighth-grade-math/cc-8th-numbers-operations)

---

### F — Fractions, factorisation {#f--fractions-factorisation}

> **Mot-clé :** rapport · **Notation :** `a/b`

#### Définition

Une fraction `a/b` représente `a` parts sur `b`, avec `b ≠ 0`.

- `a` = numérateur
- `b` = dénominateur

#### Fractions équivalentes

`a/b = (a×k)/(b×k)` pour tout `k ≠ 0`.

```
1/2 = 2/4 = 3/6 = 50/100
```

#### Simplification

Diviser numérateur et dénominateur par leur PGCD.

```
18/24 → PGCD(18,24)=6 → 3/4
```

#### Opérations sur fractions

| Opération | Formule |
|---|---|
| Addition | `a/b + c/d = (ad+bc)/(bd)` |
| Soustraction | `a/b − c/d = (ad−bc)/(bd)` |
| Multiplication | `(a/b)×(c/d) = ac/bd` |
| Division | `(a/b)÷(c/d) = ad/bc` (c≠0) |

#### Factorisation

Écrire un nombre comme produit de facteurs premiers.

```
360 = 2³ × 3² × 5
```

#### Exercices corrigés

**Ex. F1.** Simplifie `42/56`.

<details>
<summary>Correction</summary>

PGCD = 14 → `3/4`.
</details>

**Ex. F2.** Calcule `2/3 + 1/4`.

<details>
<summary>Correction</summary>

`(8+3)/12 = 11/12`.
</details>

#### Outils

- [Wikipedia — Fraction](https://fr.wikipedia.org/wiki/Fraction)
- [OpenStax — Fractions](https://openstax.org/details/books/prealgebra-2e)

---

### G — Grand commun diviseur (PGCD) {#g--grand-commun-diviseur-pgcd}

> **Mot-clé :** PGCD · **Notation :** `pgcd(a,b)` ou `gcd(a,b)`

#### Définition

Le PGCD de deux entiers est le plus grand entier positif qui divise les deux.

```
pgcd(12, 18) = 6
```

#### Euclidienne

```
pgcd(a,b) = pgcd(b, a mod b)
pgcd(a,0) = |a|
```

Exemple :

```
pgcd(48,18)
= pgcd(18,12)
= pgcd(12,6)
= pgcd(6,0)
= 6
```

#### Lien avec le PPCM

```
ppcm(a,b) = |a×b| / pgcd(a,b)
```

#### Exercices corrigés

**Ex. G1.** Calcule `pgcd(84, 36)`.

<details>
<summary>Correction</summary>

`84 mod 36 = 12`, `36 mod 12 = 0` → `12`.
</details>

#### Outils

- [Wikipedia — PGCD](https://fr.wikipedia.org/wiki/Plus_grand_commun_diviseur)
- [Interactive Python — Euclid](https://interactivepython.org/runestone/static/pythonds/Recursion/pythondsIntro.html)

---

### H — Hexadécimal et histoire {#h--hexadécimal-et-histoire}

> **Mot-clé :** base 16 · **Chiffres :** 0-9 A-F

#### Hexadécimal

La base 16 utilise 16 symboles : `0,1,2,3,4,5,6,7,8,9,A,B,C,D,E,F`.

| Hex | Décimal | Binaire |
|---|---|---|
| `A` | 10 | `1010` |
| `F` | 15 | `1111` |
| `FF` | 255 | `11111111` |
| `1A` | 26 | `00011010` |

Astuce : 1 chiffre hex = 4 bits exactement.

#### Histoire courte

- **Égypte antique** : fractions unitaires, papyrus Rhind (~1650 av. J.-C.).
- **Babylone** : base 60, tables de multiplication.
- **Grèce** : Euclide, *Éléments* (~300 av. J.-C.).
- **Inde** : chiffres 0-9, concept de zéro (~Ve siècle).
- **Monde arabe** : transmission et perfectionnement (Al-Khwarizmi, ~IXe siècle).
- **Europe** : Fibonacci, *Liber Abaci* (1202).
- **XVIIe–XIXe** : Descartes, Fermat, Euler, Gauss.
- **XXe** : naissance de l’informatique et de l’arithmétique modulaire appliquée (RSA, 1977).

#### Exercices corrigés

**Ex. H1.** Convertis `2F₁₆` en décimal.

<details>
<summary>Correction</summary>

`2×16 + 15 = 47`.
</details>

#### Outils

- [Wikipedia — Hexadécimal](https://fr.wikipedia.org/wiki/Hexad%C3%A9cimal)
- [MacTutor — History of Mathematics](https://mathshistory.st-andrews.ac.uk/)

---

### I — Inverses, identité, irrationnels {#i--inverses-identité-irrationnels}

> **Mot-clé :** réciproque · **Notation :** `a⁻¹`

#### Élément neutre (identité)

- Addition : `0`
- Multiplication : `1`

#### Inverse additif

`a + (−a) = 0`. L’inverse additif de `a` est `−a`.

#### Inverse multiplicatif

`a × a⁻¹ = 1`, avec `a⁻¹ = 1/a` et `a ≠ 0`.

#### Nombres irrationnels

Un irrationnel ne peut pas s’écrire `p/q` avec `p,q ∈ ℤ`, `q ≠ 0`.

Exemples : `√2`, `π`, `e`, `φ` (nombre d’or).

#### Démonstration classique (√2 irrationnel)

Par l’absurde : supposons `√2 = p/q` irréductible. Alors `p² = 2q²`, donc `p` est pair, `p = 2k`. Alors `4k² = 2q²` → `q² = 2k²`, donc `q` est pair aussi. Contradiction avec l’irréductibilité. Donc `√2 ∉ ℚ`.

#### Exercices corrigés

**Ex. I1.** Quel est l’inverse multiplicatif de `3/5` ?

<details>
<summary>Correction</summary>

`5/3`, car `(3/5)×(5/3) = 1`.
</details>

**Ex. I2.** `0` a-t-il un inverse multiplicatif ?

<details>
<summary>Correction</summary>

Non. Aucun nombre multiplié par 0 ne donne 1.
</details>

#### Outils

- [Wikipedia — Nombre irrationnel](https://fr.wikipedia.org/wiki/Nombre_irrationnel)
- [Khan Academy — Irrational numbers](https://www.khanacademy.org/math/cc-eighth-grade-math/cc-8th-numbers-operations/cc-8th-irrational-numbers)

---

### J — Justesse, précision, arrondis {#j--justesse-précision-arrondis}

> **Mot-clé :** approximation · **Notion clé :** erreur

#### Justesse vs précision

- **Justesse** : proximité avec la vraie valeur.
- **Précision** : finesse de la mesure (nombre de décimales).

Un résultat peut être précis mais faux (biais systématique).

#### Types d’arrondi

| Méthode | Règle | Exemple (2 déc.) |
|---|---|---|
| Arrondi au plus proche | < 5 → bas, ≥ 5 → haut | `2,345 → 2,35` |
| Plancher (floor) | toujours vers le bas | `2,349 → 2,34` |
| Plafond (ceil) | toujours vers le haut | `2,341 → 2,35` |
| Troncature | coupe sec | `2,349 → 2,34` |

#### Erreur absolue et relative

```
Erreur absolue = |approché − exact|
Erreur relative = |approché − exact| / |exact|
```

#### Virgule flottante (informatique)

Les `float` stockent en binaire : `0,1 + 0,2 ≠ 0,3` exactement.

```python
>>> 0.1 + 0.2
0.30000000000000004
```

➡️ Pour l’argent, utiliser `decimal.Decimal`.

#### Exercices corrigés

**Ex. J1.** Arrondis `3,14159` à 3 décimales.

<details>
<summary>Correction</summary>

`3,142`.
</details>

**Ex. J2.** Erreur relative de `3,14` pour `π ≈ 3,14159265`.

<details>
<summary>Correction</summary>

`|3,14 − 3,14159| / 3,14159 ≈ 0,000506 ≈ 0,05 %`.
</details>

#### Outils

- [Wikipedia — Arrondi](https://fr.wikipedia.org/wiki/Arrondi)
- [Python — Decimal](https://docs.python.org/3/library/decimal.html)

---

### K — Constantes et préfixes SI {#k--constantes-et-préfixes-si}

> **Mot-clé :** constante · **Exemples :** π, e, φ

#### Constantes mathématiques

| Constante | Valeur approchée | Définition rapide |
|---|---|---|
| π (pi) | 3,1415926535… | Rapport circonférence/diamètre |
| e | 2,7182818284… | Base du logarithme naturel |
| φ (nombre d’or) | 1,6180339887… | `(1+√5)/2` |
| √2 | 1,4142135623… | Diagonale d’un carré unité |
| τ (tau) | 6,2831853071… | `2π` |

#### Préfixes du Système international (SI)

| Préfixe | Symbole | Facteur |
|---|---|---|
| yocto | y | 10⁻²⁴ |
| nano | n | 10⁻⁹ |
| micro | µ | 10⁻⁶ |
| milli | m | 10⁻³ |
| centi | c | 10⁻² |
| déci | d | 10⁻¹ |
| déca | da | 10¹ |
| hecto | h | 10² |
| kilo | k | 10³ |
| mega | M | 10⁶ |
| giga | G | 10⁹ |
| tera | T | 10¹² |

⚠️ En informatique, `1 Mo` = 1 048 576 octets (2²⁰), tandis que `1 MB` (SI) = 1 000 000 octets.

#### Exercices corrigés

**Ex. K1.** Combien de millimètres dans 3,5 km ?

<details>
<summary>Correction</summary>

`3,5 km = 3500 m = 3 500 000 mm`.
</details>

#### Outils

- [BIPM — SI prefixes](https://www.bipm.org/en/measurement-units/si-prefixes)
- [Wikipedia — Nombre d’or](https://fr.wikipedia.org/wiki/Nombre_d%27or)

---

### L — Logarithmes {#l--logarithmes}

> **Mot-clé :** inverse de l’exponentielle · **Notation :** `log_b(x)`

#### Définition

`log_b(x) = y` signifie `bʸ = x`, avec `b > 0`, `b ≠ 1`, `x > 0`.

```
log₂(8) = 3   car 2³ = 8
log₁₀(100) = 2
ln(e) = 1     (ln = log_e)
```

#### Propriétés

| Propriété | Formule |
|---|---|
| Produit | `log_b(xy) = log_b(x) + log_b(y)` |
| Quotient | `log_b(x/y) = log_b(x) − log_b(y)` |
| Puissance | `log_b(xⁿ) = n·log_b(x)` |
| Changement de base | `log_b(x) = ln(x)/ln(b)` |

#### Exemple de calcul

`log₂(32) = log₂(2⁵) = 5`.

#### Erreurs fréquentes

- `log(x+y) ≠ log(x) + log(y)`.
- `log_b(x)` n’existe pas pour `x ≤ 0`.

#### Exercices corrigés

**Ex. L1.** Calcule `log₃(81)`.

<details>
<summary>Correction</summary>

`81 = 3⁴` → `4`.
</details>

**Ex. L2.** Calcule `ln(e³)`.

<details>
<summary>Correction</summary>

`3`.
</details>

#### Outils

- [Wikipedia — Logarithme](https://fr.wikipedia.org/wiki/Logarithme)
- [Khan Academy — Logarithms](https://www.khanacademy.org/math/algebra2/x2ec2f6f830c9fb89:logs)

---

### M — Multiplication, modulo, moyenne {#m--multiplication-modulo-moyenne}

> **Mot-clé :** produit · **Symbole :** `×` · **Modulo :** `%`

#### Multiplication

`a × b` est une addition répétée : `a` ajouté `b` fois.

```
4 × 3 = 4 + 4 + 4 = 12
```

Propriétés : commutative, associative, distributive, neutre = 1.

#### Modulo

`a mod n` est le reste de la division euclidienne de `a` par `n`.

```
17 mod 5 = 2      car 17 = 5×3 + 2
−1 mod 5 = 4      (reste positif)
```

Congruence : `a ≡ b [n]` si `n ∣ (a − b)`.

```
23 ≡ 3 [10]
```

#### Moyenne

`moyenne = Σxᵢ / n`

Exemple : moyenne de `2, 4, 6` = `12/3 = 4`.

#### Exercices corrigés

**Ex. M1.** Calcule `123 mod 11`.

<details>
<summary>Correction</summary>

`123 = 11×11 + 2` → `2`.
</details>

**Ex. M2.** Moyenne de `10, 12, 14, 16`.

<details>
<summary>Correction</summary>

`52/4 = 13`.
</details>

#### Outils

- [Wikipedia — Modulo](https://fr.wikipedia.org/wiki/Modulo_(math%C3%A9matiques))
- [Khan Academy — Mean](https://www.khanacademy.org/math/statistics-probability/summarizing-quantitative-data)

---

### N — Nombres et ensembles {#n--nombres-et-ensembles}

> **Mot-clé :** ℕ, ℤ, ℚ, ℝ, ℂ

#### Classification

```
┌──────────────────────────────────────┐
│ ℂ  complexes                         │
│ ┌──────────────────────────────────┐ │
│ │ ℝ réels                          │ │
│ │ ┌──────────────────────────────┐ │ │
│ │ │ ℚ rationnels                │ │ │
│ │ │ ┌────────────────────────┐  │ │ │
│ │ │ │ ℤ entiers             │  │ │ │
│ │ │ │ ┌──────────────────┐  │  │ │ │
│ │ │ │ │ ℕ naturels      │  │  │ │ │
│ │ │ │ └──────────────────┘  │  │ │ │
│ │ │ └────────────────────────┘  │ │ │
│ │ └──────────────────────────────┘ │ │
│ └──────────────────────────────────┘ │
└──────────────────────────────────────┘
```

#### Propriétés des ensembles

| Ensemble | Fermé pour + | Fermé pour × | Fermé pour ÷ |
|---|---|---|---|
| ℕ | ✅ | ✅ | ❌ |
| ℤ | ✅ | ✅ | ❌ |
| ℚ | ✅ | ✅ | ✅ (sauf /0) |
| ℝ | ✅ | ✅ | ✅ (sauf /0) |
| ℂ | ✅ | ✅ | ✅ (sauf /0) |

#### Cardinalité (aperçu)

- ℕ, ℤ, ℚ sont **dénombrables**.
- ℝ et ℂ sont **non dénombrables** (Cantor).

#### Exercices corrigés

**Ex. N1.** `−5 ∈ ℕ` ?

<details>
<summary>Correction</summary>

Non. `−5 ∈ ℤ` mais pas dans ℕ.
</details>

**Ex. N2.** `0,5 ∈ ℚ` ?

<details>
<summary>Correction</summary>

Oui : `0,5 = 1/2`.
</details>

#### Outils

- [Wikipedia — Nombre](https://fr.wikipedia.org/wiki/Nombre)
- [Khan Academy — Number sets](https://www.khanacademy.org/math/pre-algebra/pre-algebra-review)

---

### O — Opérations et ordre de priorité {#o--opérations-et-ordre-de-priorité}

> **Mot-clé :** PEMDAS / BODMAS

#### Rappel de la priorité

1. Parenthèses
2. Puissances / racines
3. Multiplication & division (gauche → droite)
4. Addition & soustraction (gauche → droite)

#### Exemple complet

```
((2 + 3) × 4² − 10) ÷ 6
= (5 × 16 − 10) ÷ 6
= (80 − 10) ÷ 6
= 70 ÷ 6
= 35/3 ≈ 11,666…
```

#### Opérations binaires

Une opération binaire sur `E` est une application `E × E → E`.

Exemples : `+` sur ℤ, `×` sur ℝ, `∪` sur les ensembles.

#### Exercices corrigés

**Ex. O1.** Calcule `6 ÷ 2(1 + 2)` (attention aux ambiguïtés).

<details>
<summary>Correction</summary>

Écriture ambiguë. Avec la convention standard : `6 ÷ 2 × 3 = 3 × 3 = 9`. Pour éviter le doute, écrire `6/(2(1+2))` ou `(6/2)(1+2)`.
</details>

#### Outils

- [Wikipedia — Ordre des opérations](https://fr.wikipedia.org/wiki/Priorit%C3%A9_des_op%C3%A9rations)

---

### P — Pourcentages, puissances, PPCM {#p--pourcentages-puissances-ppcm}

> **Mot-clé :** `%` · **Lien :** fractions

#### Pourcentage

`p % = p/100`.

```
25 % de 200 = 0,25 × 200 = 50
```

Augmentation de `x` de `p %` : `x × (1 + p/100)`.  
Diminution : `x × (1 − p/100)`.

#### Puissances (rappel)

Voir lettre E. Cas particuliers :

```
a¹ = a ; a⁰ = 1 ; 0⁰ = indéfini (convention variable)
```

#### PPCM

Le plus petit multiple commun positif.

```
ppcm(4,6) = 12
ppcm(12,18) = 36
```

Formule : `ppcm(a,b) = |ab| / pgcd(a,b)`.

#### Exercices corrigés

**Ex. P1.** Un article à 80 € prend 15 % de hausse. Nouveau prix ?

<details>
<summary>Correction</summary>

`80 × 1,15 = 92 €`.
</details>

**Ex. P2.** Calcule `ppcm(9,12)`.

<details>
<summary>Correction</summary>

`pgcd = 3` → `9×12/3 = 36`.
</details>

#### Outils

- [Wikipedia — Pourcentage](https://fr.wikipedia.org/wiki/Pourcentage)

---

### Q — Quotient et quadratique {#q--quotient-et-quadratique}

> **Mot-clé :** quotient · **Équation :** `ax²+bx+c=0`

#### Quotient

Résultat de la division. Dans `a = bq + r`, `q` est le quotient.

#### Équation quadratique

`ax² + bx + c = 0`, `a ≠ 0`.

Discriminant : `Δ = b² − 4ac`.

| Δ | Racines réelles |
|---|---|
| `Δ > 0` | deux racines distinctes |
| `Δ = 0` | une racine double |
| `Δ < 0` | aucune racine réelle (deux complexes) |

Formule : `x = (−b ± √Δ) / (2a)`.

#### Exemple

`x² − 5x + 6 = 0` → `Δ = 25 − 24 = 1` → `x = (5 ± 1)/2` → `x = 3` ou `x = 2`.

#### Exercices corrigés

**Ex. Q1.** Résous `2x² − 8 = 0`.

<details>
<summary>Correction</summary>

`x² = 4` → `x = ±2`.
</details>

#### Outils

- [Wikipedia — Équation du second degré](https://fr.wikipedia.org/wiki/%C3%89quation_du_second_degr%C3%A9)

---

### R — Racines, rapports, reste {#r--racines-rapports-reste}

> **Mot-clé :** racine · **Symbole :** `√`

#### Racine carrée

`√x = y` si `y² = x` et `y ≥ 0`.

```
√9 = 3 ; √2 ≈ 1,414 ; √(−1) = i (complexe)
```

#### Racine n-ième

`ⁿ√x = y` si `yⁿ = x`.

#### Propriétés

| Propriété | Formule | Condition |
|---|---|---|
| Produit | `√(ab) = √a × √b` | `a,b ≥ 0` |
| Quotient | `√(a/b) = √a/√b` | `a ≥ 0, b > 0` |
| Carré | `(√a)² = a` | `a ≥ 0` |

#### Rapport

Un rapport compare deux grandeurs : `a:b` ou `a/b`.  
Une proportion est l’égalité de deux rapports : `a/b = c/d`.

#### Reste

Voir lettre D (division euclidienne).

#### Exercices corrigés

**Ex. R1.** Simplifie `√50`.

<details>
<summary>Correction</summary>

`√(25×2) = 5√2`.
</details>

**Ex. R2.** Si `2/3 = x/12`, trouver `x`.

<details>
<summary>Correction</summary>

`x = 12×2/3 = 8`.
</details>

#### Outils

- [Wikipedia — Racine carrée](https://fr.wikipedia.org/wiki/Racine_carr%C3%A9e)

---

### S — Soustraction, séries, signes {#s--soustraction-séries-signes}

> **Mot-clé :** différence · **Symbole :** `−`

#### Soustraction

`a − b = a + (−b)`. Non commutative, non associative.

```
10 − 3 = 7 ; 3 − 10 = −7
```

#### Séries et suites

Une suite est une liste ordonnée `(uₙ)`. Une série est une somme de suite :

```
Σ(n=1→∞) 1/2ⁿ = 1
```

Suite arithmétique : `uₙ = u₀ + nr`.  
Suite géométrique : `uₙ = u₀ × qⁿ`.

Somme des `n` premiers termes arithmétiques :

```
Sₙ = n(u₀ + uₙ)/2
```

#### Règles de signes

`−(−a) = a` ; `−(a+b) = −a − b` ; `−(a−b) = −a + b`.

#### Exercices corrigés

**Ex. S1.** Calcule `−(−7) + (−3)`.

<details>
<summary>Correction</summary>

`7 − 3 = 4`.
</details>

**Ex. S2.** Somme de `1 + 2 + … + 50`.

<details>
<summary>Correction</summary>

`50×51/2 = 1275`.
</details>

#### Outils

- [Wikipedia — Suite (mathématiques)](https://fr.wikipedia.org/wiki/Suite_(math%C3%A9matiques))

---

### T — Taux, tables, théorème fondamental {#t--taux-tables-théorème-fondamental}

> **Mot-clé :** taux · **Théorème :** factorisation unique

#### Taux

Un taux est un rapport entre deux grandeurs de natures différentes.

```
Vitesse = distance / temps
Densité = masse / volume
Taux d’intérêt = intérêts / capital
```

#### Tables de multiplication

Indispensables pour le calcul mental. Voir annexe §8.1.

#### Théorème fondamental de l’arithmétique

> Tout entier naturel `n ≥ 2` admet une décomposition **unique** en produit de nombres premiers, à l’ordre des facteurs près.

```
360 = 2³ × 3² × 5
```

Applications : PGCD, PPCM, simplification de fractions, cryptographie RSA.

#### Exercices corrigés

**Ex. T1.** Décompose `144` en facteurs premiers.

<details>
<summary>Correction</summary>

`144 = 12² = (2²×3)² = 2⁴ × 3²`.
</details>

**Ex. T2.** Une voiture parcourt 150 km en 2 h. Vitesse moyenne ?

<details>
<summary>Correction</summary>

`75 km/h`.
</details>

#### Outils

- [Wikipedia — Théorème fondamental de l’arithmétique](https://fr.wikipedia.org/wiki/Th%C3%A9or%C3%A8me_fondamental_de_l%27arithm%C3%A9tique)

---

### U — Unités et unicité {#u--unités-et-unicité}

> **Mot-clé :** mesure · **Notion :** unicité de la décomposition

#### Unités

Une grandeur = un nombre + une unité.

| Grandeur | Unité SI | Symbole |
|---|---|---|
| Longueur | mètre | m |
| Masse | kilogramme | kg |
| Temps | seconde | s |
| Courant | ampère | A |
| Température | kelvin | K |
| Quantité | mole | mol |
| Luminosité | candela | cd |

#### conversions

```
1 h = 60 min = 3600 s
1 km = 1000 m
1 tonne = 1000 kg
```

#### Unicité

Voir théorème fondamental (lettre T) : la factorisation première est unique.  
L’unicité garantit aussi l’unicité du quotient et du reste (lettre D).

#### Exercices corrigés

**Ex. U1.** Convertis 2,5 h en secondes.

<details>
<summary>Correction</summary>

`2,5 × 3600 = 9000 s`.
</details>

#### Outils

- [BIPM — Unités SI](https://www.bipm.org/en/measurement-units)

---

### V — Valeur absolue, vitesse, vérification {#v--valeur-absolue-vitesse-vérification}

> **Mot-clé :** distance à zéro · **Notation :** `|x|`

#### Valeur absolue

```
|x| =  x  si x ≥ 0
|x| = −x  si x < 0
```

`|−5| = 5` ; `|3| = 3`.

Propriétés : `|xy| = |x||y|`, `|x+y| ≤ |x|+|y|` (inégalité triangulaire).

#### Vitesse

`v = d/t` (moyenne). `v = ∆d/∆t` (instantanée, en analyse).

#### Vérification

Toujours vérifier un calcul :

- par estimation grossière ;
- par substitution dans l’équation ;
- par calcul inverse (ex. : après une division, multiplier).

#### Exercices corrigés

**Ex. V1.** `|−8| + |3|`.

<details>
<summary>Correction</summary>

`8 + 3 = 11`.
</details>

**Ex. V2.** Vérifie que `x=6` est solution de `3x−7=11`.

<details>
<summary>Correction</summary>

`3×6−7 = 18−7 = 11` ✅.
</details>

#### Outils

- [Wikipedia — Valeur absolue](https://fr.wikipedia.org/wiki/Valeur_absolue)

---

### W — Whole numbers et problèmes mots {#w--whole-numbers-et-problèmes-mots}

> **Mot-clé :** nombres entiers · **Application :** résolution de problèmes

#### Whole numbers

En anglais, *whole numbers* désigne souvent `ℕ = {0,1,2,…}`.  
En français : **entiers naturels**.

⚠️ Certains auteurs excluent 0 (`ℕ*`). Précise toujours ta convention.

#### Problèmes mots (mots → maths)

Méthode en 5 étapes :

1. **Lire** et identifier l’inconnue.
2. **Traduire** les phrases en opérations.
3. **Poser** l’équation.
4. **Résoudre**.
5. **Vérifier** et reformuler la réponse.

Mots indicateurs :

| Mot | Opération |
|---|---|
| somme, total, plus | `+` |
| différence, reste, moins | `−` |
| produit, fois, multiplié | `×` |
| partagé, divisé, ratio | `÷` |
| pourcentage de | `× %` |

#### Exemple

> « Un fermier a 3 fois plus de poules que de vaches. Il a 12 vaches. Combien d’animaux ? »

`poules = 3×12 = 36` ; total `= 36 + 12 = 48`.

#### Exercices corrigés

**Ex. W1.** « Après avoir dépensé 15 €, il lui reste 40 €. Combien avait-il ? »

<details>
<summary>Correction</summary>

`x − 15 = 40` → `x = 55 €`.
</details>

#### Outils

- [Khan Academy — Word problems](https://www.khanacademy.org/math/arithmetic/arith-word-problems)

---

### X — Inconnue et équations {#x--inconnue-et-équations}

> **Mot-clé :** variable · **Symbole :** `x`

#### Histoire

Le `x` comme inconnue vient de l’arabe *šayʾ* (« chose »), transcrit `x` par les traducteurs européens. Descartes popularise `x, y, z` pour les inconnues et `a, b, c` pour les constantes.

#### Types d’équations

| Type | Forme | Méthode |
|---|---|---|
| Linéaire | `ax+b=0` | isolation |
| Quadratique | `ax²+bx+c=0` | discriminant |
| Système 2×2 | `ax+by=c` | substitution / élimination |
| Exponentielle | `aˣ=b` | logarithmes |

#### Méthode d’isolation

```
3x + 4 = 19
3x = 15
x = 5
```

Toujours effectuer la **même** opération des deux côtés.

#### Exercices corrigés

**Ex. X1.** Résous `5x − 2 = 3x + 8`.

<details>
<summary>Correction</summary>

`2x = 10` → `x = 5`.
</details>

**Ex. X2.** Résous `2ˣ = 64`.

<details>
<summary>Correction</summary>

`64 = 2⁶` → `x = 6`.
</details>

#### Outils

- [Wikipedia — Équation](https://fr.wikipedia.org/wiki/%C3%89quation)
- [Symbolab](https://www.symbolab.com/)

---

### Y — Yield / rendement {#y--yield--rendement}

> **Mot-clé :** rendement · **Domaine :** finance

#### Définition

Le *yield* (rendement) mesure le gain produit par un investissement, souvent exprimé en pourcentage par an.

```
rendement = gain / capital initial
```

#### Intérêts simples

`I = C × r × t`

- `C` = capital
- `r` = taux annuel (décimal)
- `t` = durée en années

```
C = 1000 €, r = 5 %, t = 3 ans
I = 1000 × 0,05 × 3 = 150 €
```

#### Intérêts composés

`A = C × (1 + r)ᵗ`

```
A = 1000 × 1,05³ ≈ 1157,63 €
```

#### Taux effectif annuel (APR / APY)

APY tient compte de la capitalisation :

```
APY = (1 + r/n)ⁿ − 1
```

#### Exercices corrigés

**Ex. Y1.** 500 € à 4 % pendant 2 ans, intérêts simples.

<details>
<summary>Correction</summary>

`I = 500×0,04×2 = 40 €` → total `540 €`.
</details>

**Ex. Y2.** Même capital, intérêts composés.

<details>
<summary>Correction</summary>

`500×1,04² = 500×1,0816 = 540,80 €`.
</details>

#### Outils

- [Investopedia — Yield](https://www.investopedia.com/terms/y/yield.asp)
- [Wikipedia — Intérêt composé](https://fr.wikipedia.org/wiki/Int%C3%A9r%C3%AAt_compos%C3%A9)

---

### Z — Zéro et ensemble ℤ {#z--zéro-et-ensemble-ℤ}

> **Mot-clé :** origine · **Symbole :** `0`, `ℤ`

#### Le zéro

Le zéro est :

- l’**élément neutre** de l’addition ;
- un **nombre** (ni positif ni négatif) ;
- un **chiffre** (symbole positionnel) ;
- une **limite** en analyse.

Historique : apparition en Inde (Brahmagupta, VIIe siècle), transmission par le monde arabe, adoption en Europe au XIIIe siècle.

⚠️ La division par zéro est **interdite** : `a/0` n’a pas de sens dans ℝ.

#### L’ensemble ℤ

`ℤ = {…, −3, −2, −1, 0, 1, 2, 3, …}`

- Fermé pour `+`, `−`, `×`.
- Pas fermé pour `÷`.
- Groupe abélien pour l’addition.
- Anneau commutatif unitaire pour `+` et `×`.

#### Structures (aperçu)

| Structure | Opérations | Exemple |
|---|---|---|
| Groupe | 1 opération, inverse, neutre | `(ℤ, +)` |
| Anneau | + et ×, distributivité | `(ℤ, +, ×)` |
| Corps | + et ×, inverses sauf 0 | `(ℚ, +, ×)` |
| Champ fini | modulo un premier | `ℤ/pℤ` |

L’arithmétique modulaire `ℤ/nℤ` est à la base de la cryptographie moderne (RSA, ECC).

#### Exercices corrigés

**Ex. Z1.** Pourquoi `0⁻¹` n’existe pas ?

<details>
<summary>Correction</summary>

Parce qu’aucun `y` ne satisfait `0×y = 1` : `0×y = 0` toujours.
</details>

**Ex. Z2.** Dans `ℤ/5ℤ`, calcule `3 + 4`.

<details>
<summary>Correction</summary>

`7 mod 5 = 2`.
</details>

#### Outils

- [Wikipedia — Zéro](https://fr.wikipedia.org/wiki/Z%C3%A9ro)
- [Wikipedia — Anneau (mathématiques)](https://fr.wikipedia.org/wiki/Anneau_(math%C3%A9matiques))

---

## 5. Algorithmes et implémentations

### 5.1 PGCD euclidien (itératif)

**Pseudo-code :**

```
FONCTION pgcd(a, b) :
    a ← |a| ; b ← |b|
    TANT QUE b ≠ 0 :
        (a, b) ← (b, a MOD b)
    RETOURNER a
```

**Python :**

```python
def pgcd(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a
```

Complexité : `O(log(min(a,b)))`.

### 5.2 PPCM

```python
def ppcm(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // pgcd(a, b)
```

### 5.3 Exponentiation rapide (puissance modulaire)

Indispensable en cryptographie.

```
FONCTION pow_mod(base, exp, mod) :
    résultat ← 1
    base ← base MOD mod
    TANT QUE exp > 0 :
        SI exp IMPAIR : résultat ← (résultat × base) MOD mod
        base ← (base × base) MOD mod
        exp ← exp // 2
    RETOURNER résultat
```

```python
def pow_mod(base: int, exp: int, mod: int) -> int:
    if mod == 1:
        return 0
    result = 1
    base %= mod
    while exp:
        if exp & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1
    return result
```

Complexité : `O(log exp)`.

### 5.4 Test de primalité (naïf optimisé)

```python
def est_premier(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True
```

Complexité : `O(√n)`. Pour de grands nombres, utiliser Miller–Rabin.

### 5.5 Crible d’Ératosthène

```python
def crible(n: int) -> list[int]:
    if n < 2:
        return []
    primes = [True] * (n + 1)
    primes[0] = primes[1] = False
    for i in range(2, int(n**0.5) + 1):
        if primes[i]:
            for j in range(i*i, n + 1, i):
                primes[j] = False
    return [i for i, p in enumerate(primes) if p]
```

Complexité : `O(n log log n)`, mémoire `O(n)`.

### 5.6 Inverse modulaire (algorithme étendu d’Euclide)

```python
def egcd(a: int, b: int) -> tuple[int, int, int]:
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def inverse_mod(a: int, m: int) -> int:
    g, x, _ = egcd(a, m)
    if g != 1:
        raise ValueError("inverse modulaire inexistant")
    return x % m
```

Exemple : `inverse_mod(3, 11) = 4` car `3×4 = 12 ≡ 1 [11]`.

### 5.7 Théorème des restes chinois (CRT)

```python
def crt(residus: list[int], modules: list[int]) -> int:
    from math import prod
    M = prod(modules)
    total = 0
    for r, m in zip(residus, modules):
        Mi = M // m
        total += r * Mi * inverse_mod(Mi, m)
    return total % M
```

Exemple : `x ≡ 2 [3]`, `x ≡ 3 [5]` → `x = 8`.

### 5.8 Conversion de base

```python
DIGITS = "0123456789ABCDEF"

def to_base(n: int, base: int) -> str:
    if base < 2 or base > 16:
        raise ValueError("base entre 2 et 16")
    if n == 0:
        return "0"
    sign = "-" if n < 0 else ""
    n = abs(n)
    out = ""
    while n:
        out = DIGITS[n % base] + out
        n //= base
    return sign + out


def from_base(s: str, base: int) -> int:
    s = s.strip().upper()
    sign = -1 if s.startswith("-") else 1
    s = s.lstrip("+-")
    n = 0
    for ch in s:
        if ch not in DIGITS[:base]:
            raise ValueError(f"chiffre invalide: {ch}")
        n = n * base + DIGITS.index(ch)
    return sign * n
```

### 5.9 Classe Fraction (simplifiée)

```python
from dataclasses import dataclass

@dataclass(frozen=True, order=True)
class Fraction:
    num: int
    den: int

    def __post_init__(self) -> None:
        if self.den == 0:
            raise ZeroDivisionError("dénominateur nul")
        g = pgcd(self.num, self.den)
        n, d = self.num // g, self.den // g
        if d < 0:
            n, d = -n, -d
        object.__setattr__(self, "num", n)
        object.__setattr__(self, "den", d)

    def __add__(self, other: "Fraction") -> "Fraction":
        return Fraction(
            self.num * other.den + other.num * self.den,
            self.den * other.den,
        )

    def __mul__(self, other: "Fraction") -> "Fraction":
        return Fraction(self.num * other.num, self.den * other.den)

    def __str__(self) -> str:
        return f"{self.num}/{self.den}" if self.den != 1 else str(self.num)
```

### 5.10 Arrondi « half up » avec Decimal

```python
from decimal import Decimal, ROUND_HALF_UP

def round_half_up(value: str, places: int = 2) -> Decimal:
    quantum = Decimal(1).scaleb(-places)
    return Decimal(value).quantize(quantum, rounding=ROUND_HALF_UP)

# round_half_up("2.345", 2) → Decimal('2.35')
```

### 5.11 Racine carrée entière (isqrt sans math)

```python
def isqrt(n: int) -> int:
    if n < 0:
        raise ValueError
    if n < 2:
        return n
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x
```

### 5.12 Factorisation complète

```python
def factorize(n: int) -> dict[int, int]:
    if n < 1:
        raise ValueError("n ≥ 1 attendu")
    factors: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors

# factorize(360) → {2: 3, 3: 2, 5: 1}
```

### 5.13 Tableau récapitulatif des complexités

| Algorithme | Temps | Mémoire |
|---|---|---|
| Addition de `n` chiffres | `O(n)` | `O(n)` |
| Multiplication naïve | `O(n²)` | `O(n)` |
| PGCD euclidien | `O(log n)` | `O(1)` |
| Exponentiation rapide | `O(log n)` | `O(1)` |
| Crible Ératosthène | `O(n log log n)` | `O(n)` |
| Test primalité naïf | `O(√n)` | `O(1)` |
| Factorisation naïve | `O(√n)` | `O(log n)` |
| Conversion de base | `O(log_b n)` | `O(log_b n)` |

---

## 6. Ressources, livres et liens

### 6.1 Cours en ligne gratuits

| Ressource | Langue | Niveau | Lien |
|---|---|---|---|
| Khan Academy — Arithmetic | EN/FR | Débutant → intermédiaire | https://www.khanacademy.org/math/arithmetic |
| Khan Academy — French | FR | Tous | https://www.khanacademy.org/math/fr |
| OpenStax — Prealgebra | EN | Débutant | https://openstax.org/details/books/prealgebra-2e |
| MIT OpenCourseWare — Number Theory | EN | Avancé | https://ocw.mit.edu/courses/18-781-theory-of-numbers-fall-2012/ |
| Coursera — Introduction to Mathematical Thinking | EN | Intermédiaire | https://www.coursera.org/learn/math-thinking |
| edX — Math for Computer Science | EN | Intermédiaire | https://www.edx.org/learn/mathematics |

### 6.2 Encyclopédies et références

| Ressource | Lien |
|---|---|
| Wikipedia — Arithmétique | https://fr.wikipedia.org/wiki/Arithm%C3%A9tique |
| Wikipedia — Arithmétique modulaire | https://fr.wikipedia.org/wiki/Arithm%C3%A9tique_modulaire |
| MathWorld (Wolfram) | https://mathworld.wolfram.com/ |
| WolframAlpha | https://www.wolframalpha.com/ |
| Numdam (documents mathématiques) | https://www.numdam.org/ |
| MacTutor History of Mathematics | https://mathshistory.st-andrews.ac.uk/ |
| OEIS (suites de nombres) | https://oeis.org/ |
| BIPM (unités SI) | https://www.bipm.org/ |

### 6.3 Livres recommandés

| Titre | Auteur | Niveau | Pourquoi |
|---|---|---|---|
| *Éléments* | Euclide | Fondamental | Base de la géométrie et de l’arithmétique |
| *Liber Abaci* | Fibonacci | Historique | Introduction des chiffres indo-arabes en Europe |
| *L’Arithmétique* | Pierre de Fermat | Avancé | Fondations de la théorie des nombres |
| *Disquisitiones Arithmeticae* | Carl Friedrich Gauss | Avancé | Naissance de l’arithmétique moderne |
| *An Introduction to the Theory of Numbers* | Hardy & Wright | Avancé | Référence classique |
| *Elementary Number Theory* | David M. Burton | Intermédiaire | Très pédagogique |
| *Concrete Mathematics* | Graham, Knuth, Patashnik | Avancé | Maths pour l’informatique |
| *Number Theory: A Lively Introduction* | Pommersheim, Marks, Flahive | Intermédiaire | Approche ludique |
| *Maths : Tout le programme en fiches* | Collectif | Débutant | Révision rapide (FR) |
| *Le calcul mental* | Bernard D. | Débutant | Techniques pratiques (FR) |

Rechercher ces livres :

- Open Library : https://openlibrary.org/subjects/arithmetic
- WorldCat : https://search.worldcat.org/search?q=arithmetic
- Google Books : https://books.google.com/

### 6.4 Outils et logiciels

| Outil | Usage | Lien |
|---|---|---|
| Python + `decimal` | Calcul précis | https://docs.python.org/3/library/decimal.html |
| SymPy | Algèbre symbolique | https://www.sympy.org/ |
| SageMath | Mathématiques avancées | https://www.sagemath.org/ |
| GeoGebra | Visualisation | https://www.geogebra.org/ |
| WolframAlpha | Calcul moteur | https://www.wolframalpha.com/ |
| Symbolab | Résolution d’équations | https://www.symbolab.com/ |
| GnuCash / Python `decimal` | Comptabilité | https://www.gnucash.org/ |

### 6.5 Chaînes et communautés

| Communauté | Lien |
|---|---|
| Math StackExchange | https://math.stackexchange.com/ |
| r/math (Reddit) | https://www.reddit.com/r/math/ |
| MathOverflow (recherche) | https://mathoverflow.net/ |
| ZdM — Sciences mathématiques | https://www.zdm.de/ |

---

## 7. Exercices complets corrigés

> 60 exercices rapides. Les corrections sont repliées pour te laisser chercher.

### 7.1 Opérations de base (1–12)

**1.** `48 + 27` — <details><summary>≈</summary>`75`</details>  
**2.** `91 − 38` — <details><summary>≈</summary>`53`</details>  
**3.** `7 × 8` — <details><summary>≈</summary>`56`</details>  
**4.** `144 ÷ 12` — <details><summary>≈</summary>`12`</details>  
**5.** `1+2+3+4+5` — <details><summary>≈</summary>`15`</details>  
**6.** `−12 + 20` — <details><summary>≈</summary>`8`</details>  
**7.** `−6 × −7` — <details><summary>≈</summary>`42`</details>  
**8.** `100 ÷ 8` — <details><summary>≈</summary>`12,5`</details>  
**9.** `250 × 4` — <details><summary>≈</summary>`1000`</details>  
**10.** `999 + 1` — <details><summary>≈</summary>`1000`</details>  
**11.** `3² + 4²` — <details><summary>≈</summary>`25`</details>  
**12.** `2⁵ − 1` — <details><summary>≈</summary>`31`</details>

### 7.2 Ordre des opérations (13–18)

**13.** `2 + 3 × 4` — <details><summary>≈</summary>`14`</details>  
**14.** `(2+3)×4` — <details><summary>≈</summary>`20`</details>  
**15.** `18 ÷ 3 × 2` — <details><summary>≈</summary>`12`</details>  
**16.** `10 − 2 × 3` — <details><summary>≈</summary>`4`</details>  
**17.** `(10−2)×3` — <details><summary>≈</summary>`24`</details>  
**18.** `2³ × 3²` — <details><summary>≈</summary>`72`</details>

### 7.3 Fractions (19–28)

**19.** `1/2 + 1/2` — <details><summary>≈</summary>`1`</details>  
**20.** `3/4 − 1/4` — <details><summary>≈</summary>`1/2`</details>  
**21.** `2/3 × 3/4` — <details><summary>≈</summary>`1/2`</details>  
**22.** `3/5 ÷ 2/7` — <details><summary>≈</summary>`21/10`</details>  
**23.** Simplifie `16/24` — <details><summary>≈</summary>`2/3`</details>  
**24.** `0,75` en fraction — <details><summary>≈</summary>`3/4`</details>  
**25.** `1/3 + 1/6` — <details><summary>≈</summary>`1/2`</details>  
**26.** `5/8 − 1/4` — <details><summary>≈</summary>`3/8`</details>  
**27.** `7/10 × 100` — <details><summary>≈</summary>`70`</details>  
**28.** `2/9 ÷ 4/3` — <details><summary>≈</summary>`1/6`</details>

### 7.4 PGCD / PPCM / premiers (29–36)

**29.** `pgcd(24,36)` — <details><summary>≈</summary>`12`</details>  
**30.** `ppcm(6,8)` — <details><summary>≈</summary>`24`</details>  
**31.** `pgcd(17,19)` — <details><summary>≈</summary>`1`</details>  
**32.** 97 premier ? — <details><summary>≈</summary>`oui`</details>  
**33.** Factorise `72` — <details><summary>≈</summary>`2³×3²`</details>  
**34.** Factorise `1001` — <details><summary>≈</summary>`7×11×13`</details>  
**35.** `ppcm(10,15,20)` — <details><summary>≈</summary>`60`</details>  
**36.** `pgcd(0,42)` — <details><summary>≈</summary>`42`</details>

### 7.5 Puissances, racines, logs (37–44)

**37.** `3³` — <details><summary>≈</summary>`27`</details>  
**38.** `2⁰` — <details><summary>≈</summary>`1`</details>  
**39.** `10⁻²` — <details><summary>≈</summary>`0,01`</details>  
**40.** `√81` — <details><summary>≈</summary>`9`</details>  
**41.** `√12` simplifié — <details><summary>≈</summary>`2√3`</details>  
**42.** `log₂(16)` — <details><summary>≈</summary>`4`</details>  
**43.** `ln(1)` — <details><summary>≈</summary>`0`</details>  
**44.** `(2³)²` — <details><summary>≈</summary>`64`</details>

### 7.6 Modulo et bases (45–52)

**45.** `29 mod 6` — <details><summary>≈</summary>`5`</details>  
**46.** `−3 mod 7` — <details><summary>≈</summary>`4`</details>  
**47.** `1010₂` en décimal — <details><summary>≈</summary>`10`</details>  
**48.** `31₁₀` en binaire — <details><summary>≈</summary>`11111`</details>  
**49.** `FF₁₆` en décimal — <details><summary>≈</summary>`255`</details>  
**50.** `1A₁₆` en décimal — <details><summary>≈</summary>`26`</details>  
**51.** `7 ≡ ? [3]` — <details><summary>≈</summary>`1`</details>  
**52.** `2¹⁰ mod 13` — <details><summary>≈</summary>`10`</details>

### 7.7 Pourcentages et équations (53–60)

**53.** 20 % de 150 — <details><summary>≈</summary>`30`</details>  
**54.** 80 → 100, hausse de ? % — <details><summary>≈</summary>`25 %`</details>  
**55.** `2x = 14` — <details><summary>≈</summary>`x=7`</details>  
**56.** `x/3 = 9` — <details><summary>≈</summary>`x=27`</details>  
**57.** `x² = 49` — <details><summary>≈</summary>`x=±7`</details>  
**58.** `log₃(x)=2` — <details><summary>≈</summary>`x=9`</details>  
**59.** 1000 € à 5 % 1 an (simple) — <details><summary>≈</summary>`50 €`</details>  
**60.** `−|−4|` — <details><summary>≈</summary>`−4`</details>

---

## 8. Annexes

### 8.1 Table de multiplication (1–10)

| × | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1** | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| **2** | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
| **3** | 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 |
| **4** | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 |
| **5** | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 |
| **6** | 6 | 12 | 18 | 24 | 30 | 36 | 42 | 48 | 54 | 60 |
| **7** | 7 | 14 | 21 | 28 | 35 | 42 | 49 | 56 | 63 | 70 |
| **8** | 8 | 16 | 24 | 32 | 40 | 48 | 56 | 64 | 72 | 80 |
| **9** | 9 | 18 | 27 | 36 | 45 | 54 | 63 | 72 | 81 | 90 |
| **10** | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 |

### 8.2 Carrés et cubes (1–15)

| n | n² | n³ |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 4 | 8 |
| 3 | 9 | 27 |
| 4 | 16 | 64 |
| 5 | 25 | 125 |
| 6 | 36 | 216 |
| 7 | 49 | 343 |
| 8 | 64 | 512 |
| 9 | 81 | 729 |
| 10 | 100 | 1000 |
| 11 | 121 | 1331 |
| 12 | 144 | 1728 |
| 13 | 169 | 2197 |
| 14 | 196 | 2744 |
| 15 | 225 | 3375 |

### 8.3 Puissances de 2

| 2ⁿ | Valeur |
|---|---|
| 2⁰ | 1 |
| 2¹ | 2 |
| 2² | 4 |
| 2³ | 8 |
| 2⁴ | 16 |
| 2⁵ | 32 |
| 2⁶ | 64 |
| 2⁷ | 128 |
| 2⁸ | 256 |
| 2⁹ | 512 |
| 2¹⁰ | 1024 |
| 2¹⁶ | 65 536 |
| 2²⁰ | 1 048 576 |
| 2³⁰ | 1 073 741 824 |

### 8.4 Fractions décimales courantes

| Fraction | Décimal | Pourcentage |
|---|---|---|
| 1/2 | 0,5 | 50 % |
| 1/3 | 0,333… | 33,33 % |
| 2/3 | 0,666… | 66,67 % |
| 1/4 | 0,25 | 25 % |
| 3/4 | 0,75 | 75 % |
| 1/5 | 0,2 | 20 % |
| 1/8 | 0,125 | 12,5 % |
| 1/10 | 0,1 | 10 % |
| 1/100 | 0,01 | 1 % |

### 8.5 Nombres premiers (< 200)

```
2, 3, 5, 7, 11, 13, 17, 19, 23, 29,
31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
73, 79, 83, 89, 97, 101, 103, 107, 109, 113,
127, 131, 137, 139, 149, 151, 157, 163, 167, 173,
179, 181, 191, 193, 197, 199
```

### 8.6 Constantes (précision étendue)

| Constante | Valeur (15 décimales) |
|---|---|
| π | 3,141592653589793 |
| e | 2,718281828459045 |
| √2 | 1,414213562373095 |
| φ | 1,618033988749895 |
| ln(2) | 0,693147180559945 |
| log₁₀(2) | 0,301029995663981 |
| γ (Euler–Mascheroni) | 0,577215664901532 |

### 8.7 Glossaire A → Z (résumé)

| Lettre | Notion |
|---|---|
| A | Addition, somme |
| B | Base, binaire |
| C | Commutativité, calcul |
| D | Division, décimal |
| E | Exposant, équation, estimation |
| F | Fraction, factorisation |
| G | PGCD |
| H | Hexadécimal, Histoire |
| I | Inverse, irrationnel, identité |
| J | Justesse, arrondi |
| K | Constantes, kilo |
| L | Logarithme |
| M | Multiplication, modulo, moyenne |
| N | Nombres, ℕ |
| O | Opérations, ordre |
| P | Pourcentage, puissance, PPCM |
| Q | Quotient, quadratique |
| R | Racine, rapport, reste |
| S | Soustraction, série, signe |
| T | Taux, table, théorème fondamental |
| U | Unité, unicité |
| V | Valeur absolue, vitesse, vérification |
| W | Whole numbers, problème mot |
| X | Inconnue, équation |
| Y | Yield, rendement |
| Z | Zéro, ℤ |

### 8.8 FAQ

**Q : Pourquoi `0/0` est-il indéfini ?**  
R : `0/0 = x` demanderait `0×x = 0`, vrai pour tout `x` → pas d’unicité.

**Q : `0⁰ = 1` ?**  
R : Convention souvent adoptée en combinatoire et en programmation, mais le sujet est délicat en analyse. Précise le contexte.

**Q : Faut-il utiliser `float` ou `Decimal` ?**  
R : `Decimal` pour l’argent et les valeurs exactes ; `float` pour les calculs scientifiques rapides.

**Q : Comment vérifier une division ?**  
R : Multiplier le quotient par le diviseur et ajouter le reste : doit redonner le dividende.

**Q : Quelle différence entre PGCD et PPCM ?**  
R : PGCD = plus grand diviseur commun ; PPCM = plus petit multiple commun.

**Q : Pourquoi les nombres premiers sont importants ?**  
R : Ils sont les « briques » de tous les entiers (théorème fondamental) et la base du RSA.

### 8.9 Feuille de route d’apprentissage (30 jours)

| Jour | Sujet | Exercices |
|---|---|---|
| 1–2 | Bases, ℕ, ℤ | §7.1 |
| 3–4 | Addition, soustraction | §7.1 |
| 5–6 | Multiplication, division | §7.1 |
| 7 | Ordre des opérations | §7.2 |
| 8–10 | Fractions, décimaux | §7.3 |
| 11–12 | PGCD, PPCM, premiers | §7.4 |
| 13–14 | Puissances, racines | §7.5 |
| 15 | Logarithmes | §7.5 |
| 16–17 | Modulo, bases | §7.6 |
| 18–19 | Pourcentages | §7.7 |
| 20–21 | Équations | §7.7 |
| 22 | Intérêts | §7.7 |
| 23–24 | Algorithmes §5 | Implémenter en Python |
| 25–26 | Tests unitaires | Écrire 20 tests |
| 27–28 | Projet §2.2 | Créer la structure |
| 29 | Révision globale | 60 exercices |
| 30 | Évaluation | Timer 30 min |

---

## 9. À propos de l’auteur

<div align="center">

### hackerstchad

<h3><span style="color:green">arithmentique</span> — guide A → Z</h3>

> Conçu avec soin pour rendre l’arithmétique **claire , complète  et stylée **.

**Auteur :** [hackerstchad](https://github.com/hackerstchad)  
**Contact :** via le profil GitHub ci-dessus  
**Licence :** CC BY-SA 4.0 — partage avec attribution, mêmes conditions.

</div>

### 9.1 Licence (résumé)

- ✅ Tu peux **utiliser**, **modifier**, **redistribuer** ce guide.
- ✅ Tu dois **créditer `hackerstchad`**.
- ✅ Si tu modifies, redistribue sous **CC BY-SA 4.0**.
- ❌ Pas d’usage commercial sans attribution conforme.

Lien complet : https://creativecommons.org/licenses/by-sa/4.0/

### 9.2 Contribuer

1. Fork le dépôt.
2. Crée une branche : `git checkout -b feature/ma-section`.
3. Ajoute du contenu clair et des exercices corrigés.
4. Lance les tests s’ils existent.
5. Ouvre une Pull Request en décrivant la modification.

### 9.3 Remerciements

- À tous les mathématiciens qui ont construit l’édifice : Euclide, Al-Khwarizmi, Fibonacci, Fermat, Gauss, Hardy, Wright, Knuth…
- À la communauté open source pour les outils (Python, SymPy, Khan Academy, Wikipedia).
- À toi, lecteur, qui prends le temps d’apprendre.

---

<div align="center">

**FIN DU DOCUMENT — `arithmentique` par hackerstchad**  
*« Compter, c’est déjà comprendre. »*

</div>
