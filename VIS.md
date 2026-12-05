# VIS — Univers des Nombres en 3D (Typographie & Vie Quotidienne)

**Auteur :** hackers_tchad  
**Script principal :** `vis.py` (script unique)

## Description

`vis.py` est un script Python avancé, exécuté depuis le terminal, qui présente de façon visuelle et stylisée :

- Les conventions typographiques des ensembles de nombres : **ℕ, ℤ, 𝔻, ℚ, ℝ, ℂ, ℍ, ℙ** (et symboles associés).
- La construction progressive des nombres (de ℕ à ℂ) avec visualisation **3D**.
- L’usage des nombres dans la **vie quotidienne** (compter, mesurer, payer, localiser, modéliser des signaux, etc.).
- Un mode **animation/vidéo** exportable (`.mp4` ou `.gif`).

L’interface terminal est stylisée avec **Rich** (panneaux, tableaux, couleurs, typographie Unicode).

## Fonctionnalités

- **Terminal stylisé** : bannière, tableaux de conventions typographiques, cartes “vie quotidienne”.
- **Visualisation 3D** : scènes matplotlib 3D pour chaque ensemble/symbolique.
- **Animation vidéo** : génération d’une animation rotative 3D et export.
- **CLI avancée** : choix de scène, export, qualité, thème, affichage terminal.
- **Script unique** : toute la logique est dans `vis.py`.

## Symboles couverts

| Symbole | Nom | Idée |
|---|---|---|
| ℕ | Entiers naturels | Comptage (0, 1, 2, …) |
| ℤ | Entiers relatifs | Gains/pertes, températures (…, -1, 0, 1, …) |
| 𝔻 | Décimaux | Prix, mesures décimales |
| ℚ | Rationnels | Fractions, recettes, partages (p/q) |
| ℝ | Réels | Mesures continues, distances, temps |
| 𝕀 | Irrationnels | √2, π, e (non fractionnaires) |
| ℂ | Complexes | Signaux, électricité, 2D/rotation (a + ib) |
| ℍ | Quaternions | Rotations 3D (jeux, robotique) |
| ℙ | Nombres premiers | Cryptographie, sécurité |

Conventions typographiques affichées : notation d’ensemble, appartenance (`∈`, `∉`), inclusion (`⊂`, `⊆`), ensembles usuels (`ℕ*`, `ℝ+`, `ℝ*`), cardinalité, intervalles, et écriture des nombres (espace fine, séparateur décimal, signe moins).

## Installation

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
# source .venv/bin/activate

pip install -r requirements.txt
```

> Pour exporter en **MP4**, installez [FFmpeg](https://ffmpeg.org/) et assurez-vous que `ffmpeg` est disponible dans le `PATH`.
> Sans FFmpeg, le script peut exporter en **GIF** (via Pillow).

## Utilisation

Afficher l’aide :

```bash
python vis.py --help
```

Mode terminal stylisé (tableaux + conventions) :

```bash
python vis.py --mode terminal
```

Visualisation 3D interactive (fenêtre matplotlib) :

```bash
python vis.py --mode 3d --scene all
```

Scène spécifique :

```bash
python vis.py --mode 3d --scene C
```

Exporter une vidéo/animation :

```bash
python vis.py --mode video --scene all --output nombres.mp4 --fps 30 --seconds 12
```

Exporter en GIF (sans ffmpeg) :

```bash
python vis.py --mode video --scene all --output nombres.gif --fps 15 --seconds 10
```

Options utiles :

- `--scene` : `N`, `Z`, `D`, `Q`, `R`, `C`, `H`, `P`, `all`
- `--style` : `dark` ou `light`
- `--no-terminal` : n’affiche pas les panneaux terminal avant la 3D/vidéo
- `--dpi` : qualité d’export (ex. 150, 200)

## Exemples de conventions typographiques (résumé)

- Ensembles : `ℕ = {0, 1, 2, …}` (convention choisie affichée dans le script)
- Appartenance : `-3 ∈ ℤ`, `-3 ∉ ℕ`
- Inclusion : `ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ`
- Intervalles : `[a, b]`, `]a, b[`, `[0, +∞[`
- Écriture : utiliser un espace pour les milliers (`12 345`), signe moins typographique `−`, et un séparateur décimal cohérent.

## Structure

```text
.
├── vis.py           # Script unique (terminal + 3D + export vidéo)
├── requirements.txt
└── README.md
```

## Notes

- Le script est conçu pour être pédagogique et visuel ; les représentations 3D sont des métaphores géométriques.
- Auteur : **hackers_tchad**.

## Licence

Usage éducatif / démonstration. Vous pouvez adapter le script en conservant la mention d’auteur.
