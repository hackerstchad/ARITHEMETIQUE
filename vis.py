#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VIS — Univers des Nombres en 3D (Typographie & Vie Quotidienne)
Auteur: hackers_tchad

Script unique, avancé, exécutable depuis le terminal:
- Affichage terminal stylisé (Rich) des conventions typographiques
- Visualisation 3D (Matplotlib) des ensembles de nombres
- Export animation/video (MP4 via ffmpeg ou GIF via Pillow)

Usage:
    python vis.py --mode terminal
    python vis.py --mode 3d --scene all
    python vis.py --mode video --scene all --output nombres.mp4
"""

from __future__ import annotations

import argparse
import math
import sys
from dataclasses import dataclass
from typing import Callable, Dict, List, Tuple

import numpy as np

# --- Optional/soft imports for nicer errors ---
try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.text import Text
    from rich.columns import Columns
    from rich.theme import Theme
    from rich import box
    from rich.align import Align
    from rich.rule import Rule
except Exception as e:  # pragma: no cover
    print("Erreur: la dépendance 'rich' est requise. Installez avec: pip install -r requirements.txt")
    raise

import matplotlib

# Backend selection: use interactive when showing, Agg when only exporting headless may be needed.
# We'll set default but allow matplotlib to manage; for export we can switch.
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401 (needed for 3D projection)


AUTHOR = "hackers_tchad"
APP_NAME = "VIS — Univers des Nombres en 3D"


@dataclass
class NumberSet:
    symbol: str
    name: str
    notation: str
    examples: str
    daily_life: str
    typography: str
    color: str


NUMBER_SETS: List[NumberSet] = [
    NumberSet(
        symbol="ℕ",
        name="Entiers naturels",
        notation="ℕ = {0, 1, 2, 3, …} (convention : 0 inclus)",
        examples="0, 1, 2, 10, 42",
        daily_life="Compter des objets, nombre de personnes, étages, scores, quantités.",
        typography="Écriture en chiffres ; pas de signe pour les positifs ; espace pour milliers : 12 345.",
        color="#4FC3F7",
    ),
    NumberSet(
        symbol="ℤ",
        name="Entiers relatifs",
        notation="ℤ = {…, −2, −1, 0, 1, 2, …}",
        examples="−5, −1, 0, 7",
        daily_life="Températures (−5 °C), dettes/gains, ascenseur (sous-sol), fuseaux horaires.",
        typography="Utiliser le signe moins typographique « − » (U+2212) plutôt que le trait d’union.",
        color="#81C784",
    ),
    NumberSet(
        symbol="𝔻",
        name="Nombres décimaux",
        notation="𝔻 = { n / 10^k | n ∈ ℤ, k ∈ ℕ }",
        examples="0,5 ; 12,99 ; −3,14 (écriture décimale finie)",
        daily_life="Prix (12,99 €), mesures (1,75 m), notes, volumes, distances courtes.",
        typography="Séparateur décimal cohérent (virgule en français, point en anglais) ; aligner les décimales.",
        color="#FFD54F",
    ),
    NumberSet(
        symbol="ℚ",
        name="Nombres rationnels",
        notation="ℚ = { p/q | p ∈ ℤ, q ∈ ℤ*, pgcd(p,q)=1 }",
        examples="1/2, −3/4, 5, 0,125",
        daily_life="Recettes (1/2 tasse), partages, proportions, remises, probabilités simples.",
        typography="Fraction avec barre oblique ou horizontale ; simplifier (p/q) ; q ≠ 0.",
        color="#FFB74D",
    ),
    NumberSet(
        symbol="ℝ",
        name="Nombres réels",
        notation="ℝ = ℚ ∪ 𝕀 (droite réelle continue)",
        examples="−1, 0, 2,5, √2, π",
        daily_life="Mesures continues : temps, distance, vitesse, masse, énergie, GPS.",
        typography="Intervalles : [a,b], ]a,b[, [0,+∞[ ; valeur absolue |x| ; approximation ≈.",
        color="#BA68C8",
    ),
    NumberSet(
        symbol="ℂ",
        name="Nombres complexes",
        notation="ℂ = { a + ib | a,b ∈ ℝ, i² = −1 }",
        examples="2 + 3i, −i, 4",
        daily_life="Électricité (impédance), signaux audio/radio, traitement d’images, contrôle.",
        typography="Écrire i (ou j en électricité) ; partie réelle Re(z), imaginaire Im(z) ; module |z|.",
        color="#F06292",
    ),
    NumberSet(
        symbol="ℍ",
        name="Quaternions",
        notation="ℍ = { a + bi + cj + dk | a,b,c,d ∈ ℝ }",
        examples="1 + 2i − j + 0,5k",
        daily_life="Rotations 3D en jeux vidéo, robotique, aéronautique, réalité virtuelle.",
        typography="i² = j² = k² = ijk = −1 ; noter le scalaire et le vecteur (w, (x,y,z)).",
        color="#4DB6AC",
    ),
    NumberSet(
        symbol="ℙ",
        name="Nombres premiers",
        notation="ℙ = { p ∈ ℕ | p ≥ 2 et ses seuls diviseurs sont 1 et p }",
        examples="2, 3, 5, 7, 11, 13",
        daily_life="Cryptographie (clés), hachage, sécurité des paiements et communications.",
        typography="Distinguer p (premier) de ℙ (ensemble) ; utiliser la notation de divisibilité a | b.",
        color="#FF8A65",
    ),
]


EXTRA_SYMBOLS = [
    ("∈ / ∉", "Appartenance / non-appartenance", "Ex: 3 ∈ ℕ, −1 ∉ ℕ"),
    ("⊂ / ⊆", "Inclusion stricte / large", "Ex: ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ"),
    ("ℕ*, ℝ*", "Privé de zéro", "Ex: ℕ* = {1,2,3,…}"),
    ("ℝ+, ℝ−", "Réels positifs / négatifs", "Ex: x ∈ ℝ+"),
    ("|x|", "Valeur absolue / module", "Distance à 0 ; |3−5| = 2"),
    ("≈, ≠, ≤, ≥", "Comparaison / approximation", "π ≈ 3,14159"),
    ("∞", "Infini (symbole, pas un réel)", "Intervalles : [0, +∞["),
    ("∅", "Ensemble vide", "Aucun élément"),
    ("∧, ∨, ⇒", "Logique (et, ou, implique)", "Utilisé dans les définitions"),
]


def make_console(style: str = "dark") -> Console:
    if style == "light":
        theme = Theme(
            {
                "title": "bold #0d47a1",
                "accent": "#1565c0",
                "muted": "#37474f",
                "ok": "bold #2e7d32",
            }
        )
    else:
        theme = Theme(
            {
                "title": "bold #80d8ff",
                "accent": "#00e5ff",
                "muted": "#b0bec5",
                "ok": "bold #69f0ae",
            }
        )
    return Console(theme=theme)


def banner(console: Console) -> None:
    title = Text()
    title.append("VIS", style="bold magenta")
    title.append("  •  Univers des Nombres en 3D\n", style="bold cyan")
    title.append("Conventions typographiques • Vie quotidienne • Visualisation 3D\n", style="muted")
    title.append(f"Auteur : {AUTHOR}", style="bold green")
    console.print(Panel(Align.center(title), border_style="cyan", box=box.DOUBLE, padding=(1, 2)))
    console.print(Rule(style="cyan"))


def table_number_sets(console: Console) -> None:
    table = Table(
        title="Conventions typographiques des ensembles de nombres",
        box=box.ROUNDED,
        header_style="bold white on dark_blue",
        show_lines=True,
        expand=True,
    )
    table.add_column("Symbole", style="bold cyan", justify="center", no_wrap=True)
    table.add_column("Nom", style="bold")
    table.add_column("Notation / Définition", style="white")
    table.add_column("Exemples", style="green")
    table.add_column("Usage quotidien", style="yellow")
    table.add_column("Convention typographique", style="magenta")

    for ns in NUMBER_SETS:
        table.add_row(ns.symbol, ns.name, ns.notation, ns.examples, ns.daily_life, ns.typography)
    console.print(table)


def table_extra_symbols(console: Console) -> None:
    table = Table(
        title="Symboles & conventions associés",
        box=box.SIMPLE_HEAVY,
        header_style="bold black on bright_cyan",
        expand=True,
    )
    table.add_column("Symbole", style="bold cyan", no_wrap=True)
    table.add_column("Signification", style="white")
    table.add_column("Exemple / Remarque", style="green")
    for s, meaning, ex in EXTRA_SYMBOLS:
        table.add_row(s, meaning, ex)
    console.print(table)


def daily_life_panels(console: Console) -> None:
    panels = []
    mapping = [
        ("🛒 Courses", "ℕ pour compter les articles, 𝔻/ℚ pour les prix (12,99 €), ℝ pour le poids (1,235 kg)."),
        ("🌡️ Météo", "ℤ pour les températures négatives (−5 °C), ℝ pour les mesures continues."),
        ("📍 GPS", "ℝ pour les coordonnées, 𝕀 (π) dans les calculs de distance sur sphère."),
        ("🎵 Audio/Signal", "ℂ pour représenter phase et amplitude (transformée de Fourier)."),
        ("🎮 Jeux / Robotique", "ℍ (quaternions) pour les rotations 3D sans blocage de cardan."),
        ("🔐 Sécurité", "ℙ (nombres premiers) pour RSA, signatures et chiffrement."),
    ]
    for title, body in mapping:
        panels.append(Panel(body, title=title, border_style="bright_blue", box=box.ROUNDED))
    console.print(Panel(Columns(panels, equal=True, expand=True), title="Les nombres dans la vie quotidienne", border_style="magenta"))


def show_terminal(console: Console) -> None:
    banner(console)
    table_number_sets(console)
    console.print()
    table_extra_symbols(console)
    console.print()
    daily_life_panels(console)
    console.print()
    console.print(
        Panel(
            "[bold]Rappel typographique :[/bold] utiliser le signe moins « − », des espaces pour les milliers (12 345), "
            "un séparateur décimal cohérent, et des symboles d’ensembles en double frappe (ℕ, ℤ, ℚ, ℝ, ℂ).",
            border_style="green",
            title="Bonne pratique",
        )
    )


# ------------------------- 3D SCENE BUILDERS -------------------------

def _style_axes(ax, title: str, style: str) -> None:
    bg = "#0f111a" if style == "dark" else "#fbfbfb"
    fg = "#eaeaea" if style == "dark" else "#1a1a1a"
    ax.set_facecolor(bg)
    ax.figure.set_facecolor(bg)
    ax.set_title(title, color=fg, fontsize=12, pad=12, fontweight="bold")
    ax.set_xlabel("X", color=fg)
    ax.set_ylabel("Y", color=fg)
    ax.set_zlabel("Z", color=fg)
    ax.tick_params(colors=fg, labelsize=8)
    for spine in [ax.xaxis, ax.yaxis, ax.zaxis]:
        try:
            spine.label.set_color(fg)
        except Exception:
            pass
    # pane colors
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        try:
            axis.pane.set_facecolor((0, 0, 0, 0.05) if style == "dark" else (1, 1, 1, 0.8))
            axis.pane.set_edgecolor((1, 1, 1, 0.1) if style == "dark" else (0, 0, 0, 0.1))
        except Exception:
            pass
    ax.grid(True, alpha=0.25)


def scene_N(ax, style: str, t: float = 0.0) -> None:
    _style_axes(ax, "ℕ — Entiers naturels (compter)", style)
    n = np.arange(0, 21)
    x = n
    y = 0.2 * np.sin(n * 0.5 + t)
    z = 0.2 * np.cos(n * 0.5 + t)
    ax.scatter(x, y, z, c=n, cmap="turbo", s=50, depthshade=True)
    for i in range(0, 21, 2):
        ax.text(i, y[i], z[i] + 0.15, str(i), color="#B3E5FC", fontsize=8)
    ax.plot(x, y, z, color="#4FC3F7", alpha=0.6)
    ax.text2D(0.02, 0.02, "Vie quotidienne : compter des objets, des personnes, des marches d’escalier.", transform=ax.transAxes, color="#ddd" if style=="dark" else "#333", fontsize=9)
    ax.set_xlim(0, 20)
    ax.set_ylim(-1, 1)
    ax.set_zlim(-1, 1)


def scene_Z(ax, style: str, t: float = 0.0) -> None:
    _style_axes(ax, "ℤ — Entiers relatifs (gains/pertes, températures)", style)
    n = np.arange(-10, 11)
    x = n
    y = np.zeros_like(n, dtype=float)
    z = 0.15 * np.sin(n * 0.4 + t)
    colors = ["#EF5350" if v < 0 else "#66BB6A" if v > 0 else "#FFD54F" for v in n]
    ax.scatter(x, y, z, c=colors, s=45)
    ax.plot(x, y, z, color="#90CAF9", alpha=0.6)
    ax.scatter([0], [0], [0.3], color="#FFD54F", s=80)
    ax.text(0, 0, 0.45, "0 (référence)", color="#FFD54F", ha="center")
    ax.text2D(0.02, 0.02, "Vie quotidienne : −5 °C, dettes (−20 €), étages (−1 sous-sol).", transform=ax.transAxes, color="#ddd" if style=="dark" else "#333", fontsize=9)
    ax.set_xlim(-10, 10)
    ax.set_ylim(-1, 1)
    ax.set_zlim(-1, 1)


def scene_D(ax, style: str, t: float = 0.0) -> None:
    _style_axes(ax, "𝔻 — Décimaux (prix, mesures précises)", style)
    # decimal grid (finite decimals)
    xs = np.arange(-2, 2.1, 0.5)
    ys = np.arange(-2, 2.1, 0.5)
    X, Y = np.meshgrid(xs, ys)
    Z = 0.2 * np.sin((X + Y) * 1.2 + t)
    ax.plot_wireframe(X, Y, Z, color="#FFD54F", alpha=0.35)
    ax.scatter(X.ravel(), Y.ravel(), Z.ravel(), c="#FFEE58", s=10, alpha=0.8)
    # highlight a "price" point
    ax.scatter([1.5], [1.0], [0.2*np.sin((2.5)*1.2+t)], color="#FF7043", s=60)
    ax.text(1.5, 1.0, 0.35, "12,99 € → 12.99", color="#FFAB91", fontsize=8)
    ax.text2D(0.02, 0.02, "Vie quotidienne : prix, taille (1,75 m), quantité (0,5 L).", transform=ax.transAxes, color="#ddd" if style=="dark" else "#333", fontsize=9)
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_zlim(-1, 1)


def scene_Q(ax, style: str, t: float = 0.0) -> None:
    _style_axes(ax, "ℚ — Rationnels (fractions, partages)", style)
    # rational points p/q in a range
    pts = []
    for q in range(1, 7):
        for p in range(-6, 7):
            val = p / q
            if -2.5 <= val <= 2.5:
                pts.append((val, q, (p % 5) * 0.05))
    if pts:
        P = np.array(pts)
        x, y, z = P[:, 0], P[:, 1], P[:, 2] + 0.05 * np.sin(P[:, 0] + t)
        ax.scatter(x, y, z, c=y, cmap="Oranges", s=12, alpha=0.85)
    # show some notable fractions
    samples = [(-1, 2, "-1/2"), (1, 3, "1/3"), (3, 4, "3/4"), (5, 2, "5/2")]
    for p, q, label in samples:
        z = 0.05 * (p % 5) + 0.05 * math.sin((p / q) + t) + 0.15
        ax.scatter([p / q], [q], [z], color="#FF7043", s=50)
        ax.text(p / q, q, z + 0.05, label, color="#FFCCBC", fontsize=9)
    ax.text2D(0.02, 0.02, "Vie quotidienne : recette (1/2), partage (3/4), remise (−20%).", transform=ax.transAxes, color="#ddd" if style=="dark" else "#333", fontsize=9)
    ax.set_xlim(-2.5, 2.5)
    ax.set_ylim(1, 6)
    ax.set_zlim(-0.2, 0.8)


def scene_R(ax, style: str, t: float = 0.0) -> None:
    _style_axes(ax, "ℝ — Réels (continu : temps, distance, mouvement)", style)
    x = np.linspace(-4, 4, 400)
    y = np.sin(x + t)
    z = np.cos(x * 0.7 + t * 0.6)
    ax.plot(x, y, z, color="#BA68C8", linewidth=2)
    # highlight irrational points
    irr = [(math.sqrt(2), "√2"), (math.pi - 1, "π−1"), (-math.e + 1, "−e+1")]
    for val, label in irr:
        yy = math.sin(val + t)
        zz = math.cos(val * 0.7 + t * 0.6)
        ax.scatter([val], [yy], [zz], color="#FFD54F", s=40)
        ax.text(val, yy, zz + 0.15, label, color="#FFF59D", fontsize=8)
    # dense "continuum" surface hint
    X = np.linspace(-4, 4, 40)
    Y = np.linspace(-1, 1, 10)
    XX, YY = np.meshgrid(X, Y)
    ZZ = 0.15 * np.sin(XX * 1.2 + t) + YY * 0.2
    ax.plot_surface(XX, ZZ, YY * 0.8, alpha=0.08, color="#CE93D8", linewidth=0)
    ax.text2D(0.02, 0.02, "Vie quotidienne : mesurer le temps/distance, toute valeur continue sur un axe.", transform=ax.transAxes, color="#ddd" if style=="dark" else "#333", fontsize=9)
    ax.set_xlim(-4, 4)
    ax.set_ylim(-1.5, 1.5)
    ax.set_zlim(-1.5, 1.5)


def scene_C(ax, style: str, t: float = 0.0) -> None:
    _style_axes(ax, "ℂ — Complexes (signal, phase, rotation)", style)
    # represent complex numbers as (Re, Im, phase-related height)
    re = np.linspace(-2, 2, 20)
    im = np.linspace(-2, 2, 20)
    RE, IM = np.meshgrid(re, im)
    Zmag = np.sqrt(RE**2 + IM**2)
    Zphase = np.arctan2(IM, RE)
    H = 0.5 * np.sin(Zmag * 2 - t) * np.cos(Zphase + t / 2)
    ax.plot_surface(RE, IM, H, cmap="magma", alpha=0.55, linewidth=0, antialiased=True)
    # unit circle / helix trace
    theta = np.linspace(0, 2 * math.pi, 200)
    ax.plot(np.cos(theta), np.sin(theta), 0.2 * np.sin(3 * theta + t), color="#80DEEA", linewidth=2)
    # sample points
    samples = [(1, 1, "1+i"), (-1, 0.5, "-1+0.5i"), (0, -1, "-i"), (1.5, -1, "1.5-i")]
    for a, b, label in samples:
        mag = math.sqrt(a * a + b * b)
        phase = math.atan2(b, a)
        h = 0.5 * math.sin(mag * 2 - t) * math.cos(phase + t / 2)
        ax.scatter([a], [b], [h], color="#FFEB3B", s=35)
        ax.text(a, b, h + 0.1, label, color="#FFF9C4", fontsize=8)
    ax.text2D(0.02, 0.02, "Vie quotidienne : signaux (audio/radio), électricité (impédance), ondes.", transform=ax.transAxes, color="#ddd" if style=="dark" else "#333", fontsize=9)
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_zlim(-1, 1)


def scene_H(ax, style: str, t: float = 0.0) -> None:
    _style_axes(ax, "ℍ — Quaternions (rotations 3D)", style)
    # Draw a sphere and rotated basis vectors representing quaternion rotation
    u = np.linspace(0, 2 * np.pi, 40)
    v = np.linspace(0, np.pi, 20)
    xs = np.outer(np.cos(u), np.sin(v))
    ys = np.outer(np.sin(u), np.sin(v))
    zs = np.outer(np.ones_like(u), np.cos(v))
    ax.plot_wireframe(xs, ys, zs, color="#4DB6AC", alpha=0.15, linewidth=0.5)

    # quaternion-inspired rotation around axis (1,1,1)
    axis = np.array([1.0, 1.0, 1.0])
    axis = axis / np.linalg.norm(axis)
    angle = t * 0.8
    # Rodrigues rotation for visualization
    def rot(vv: np.ndarray) -> np.ndarray:
        ca, sa = math.cos(angle), math.sin(angle)
        return vv * ca + np.cross(axis, vv) * sa + axis * np.dot(axis, vv) * (1 - ca)

    basis = np.eye(3)
    colors = ["#FF5252", "#69F0AE", "#448AFF"]
    labels = ["i", "j", "k"]
    for i in range(3):
        v0 = basis[i]
        v1 = rot(v0)
        ax.quiver(0, 0, 0, v1[0], v1[1], v1[2], color=colors[i], linewidth=2, arrow_length_ratio=0.1)
        ax.text(v1[0] * 1.1, v1[1] * 1.1, v1[2] * 1.1, labels[i], color=colors[i], fontsize=12, fontweight="bold")
    # axis
    ax.quiver(0, 0, 0, axis[0], axis[1], axis[2], color="#FFD54F", linewidth=1.5, arrow_length_ratio=0.1)
    ax.text(axis[0] * 1.15, axis[1] * 1.15, axis[2] * 1.15, "axe", color="#FFD54F")
    ax.text2D(0.02, 0.02, "Vie quotidienne : rotations 3D fluides en jeux vidéo, drones, VR, robotique.", transform=ax.transAxes, color="#ddd" if style=="dark" else "#333", fontsize=9)
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.set_zlim(-1.2, 1.2)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    r = int(math.isqrt(n))
    for i in range(3, r + 1, 2):
        if n % i == 0:
            return False
    return True


def scene_P(ax, style: str, t: float = 0.0) -> None:
    _style_axes(ax, "ℙ — Nombres premiers (cryptographie, sécurité)", style)
    nmax = 120
    ns = np.arange(2, nmax + 1)
    primes = np.array([n for n in ns if is_prime(int(n))])
    comps = np.array([n for n in ns if not is_prime(int(n))])

    # 3D prime spiral
    def spiral(vals: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        a = vals.astype(float)
        r = np.sqrt(a)
        theta = a * 0.35 + t * 0.1
        return r * np.cos(theta), r * np.sin(theta), a / 25.0

    if len(comps):
        x, y, z = spiral(comps)
        ax.scatter(x, y, z, c="#546E7A", s=8, alpha=0.35, label="Composés")
    if len(primes):
        x, y, z = spiral(primes)
        ax.scatter(x, y, z, c="#FF7043", s=30, alpha=0.95, label="Premiers")
        for val in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]:
            if val <= nmax:
                xx, yy, zz = spiral(np.array([val]))
                ax.text(xx[0], yy[0], zz[0] + 0.1, str(val), color="#FFCCBC", fontsize=8)

    ax.text2D(0.02, 0.02, "Vie quotidienne : sécuriser les paiements, messages et mots de passe (RSA, ECC).", transform=ax.transAxes, color="#ddd" if style=="dark" else "#333", fontsize=9)
    ax.legend(loc="upper right", fontsize=8)
    ax.set_xlim(-12, 12)
    ax.set_ylim(-12, 12)
    ax.set_zlim(0, 5)


SCENE_BUILDERS: Dict[str, Callable] = {
    "N": scene_N,
    "Z": scene_Z,
    "D": scene_D,
    "Q": scene_Q,
    "R": scene_R,
    "C": scene_C,
    "H": scene_H,
    "P": scene_P,
}


SCENE_ORDER = ["N", "Z", "D", "Q", "R", "C", "H", "P"]


def scene_title(key: str) -> str:
    names = {
        "N": "ℕ Entiers naturels",
        "Z": "ℤ Entiers relatifs",
        "D": "𝔻 Décimaux",
        "Q": "ℚ Rationnels",
        "R": "ℝ Réels",
        "C": "ℂ Complexes",
        "H": "ℍ Quaternions",
        "P": "ℙ Premiers",
    }
    return names.get(key, key)


# ------------------------- RENDER / EXPORT -------------------------

def render_static_3d(scene: str, style: str) -> None:
    if scene == "all":
        fig = plt.figure(figsize=(16, 9))
        fig.suptitle(f"{APP_NAME} — Auteur: {AUTHOR}", color="#eee" if style == "dark" else "#111", fontsize=14, fontweight="bold")
        for i, key in enumerate(SCENE_ORDER, start=1):
            ax = fig.add_subplot(2, 4, i, projection="3d")
            SCENE_BUILDERS[key](ax, style, t=0.6)
        fig.tight_layout(rect=[0, 0, 1, 0.95])
    else:
        fig = plt.figure(figsize=(10, 7))
        ax = fig.add_subplot(111, projection="3d")
        SCENE_BUILDERS[scene](ax, style, t=0.8)
        fig.suptitle(f"{APP_NAME} — Auteur: {AUTHOR}", color="#eee" if style == "dark" else "#111", fontsize=13, fontweight="bold")
        fig.tight_layout(rect=[0, 0, 1, 0.95])
    plt.show()


def build_animation(scene: str, style: str, seconds: float, fps: int):
    total_frames = max(2, int(seconds * fps))

    if scene == "all":
        fig = plt.figure(figsize=(16, 9))
        fig.suptitle(f"{APP_NAME} — {AUTHOR}", color="#eee" if style == "dark" else "#111", fontsize=14, fontweight="bold")
        axes = []
        for i, key in enumerate(SCENE_ORDER, start=1):
            ax = fig.add_subplot(2, 4, i, projection="3d")
            axes.append((key, ax))
        fig.tight_layout(rect=[0, 0, 1, 0.95])

        def update(frame: int):
            t = frame / fps
            for key, ax in axes:
                ax.cla()
                SCENE_BUILDERS[key](ax, style, t=t)
                ax.view_init(elev=22, azim=25 + frame * (100 / total_frames) + (SCENE_ORDER.index(key) * 7))
            return []

    else:
        fig = plt.figure(figsize=(10, 7))
        ax = fig.add_subplot(111, projection="3d")
        fig.suptitle(f"{APP_NAME} — {scene_title(scene)} — {AUTHOR}", color="#eee" if style == "dark" else "#111", fontsize=13, fontweight="bold")
        fig.tight_layout(rect=[0, 0, 1, 0.95])

        def update(frame: int):
            t = frame / fps
            ax.cla()
            SCENE_BUILDERS[scene](ax, style, t=t)
            ax.view_init(elev=20 + 8 * math.sin(t * 0.5), azim=20 + frame * (360 / total_frames))
            return []

    anim = FuncAnimation(fig, update, frames=total_frames, interval=1000 / fps, blit=False)
    return fig, anim


def save_animation(anim: FuncAnimation, output: str, fps: int, dpi: int, console: Console) -> None:
    out_lower = output.lower()
    if out_lower.endswith(".gif"):
        console.print(f"[accent]Export GIF vers[/accent] {output} ...")
        writer = PillowWriter(fps=fps)
        anim.save(output, writer=writer, dpi=dpi)
        console.print(f"[ok]GIF exporté :[/ok] {output}")
        return

    # Default: try mp4 with ffmpeg
    if not out_lower.endswith(".mp4"):
        output = output + ".mp4"
    console.print(f"[accent]Export MP4 vers[/accent] {output} ...")
    try:
        # FFMpegWriter is default if available; matplotlib will pick it up
        anim.save(output, writer="ffmpeg", fps=fps, dpi=dpi)
        console.print(f"[ok]Vidéo exportée :[/ok] {output}")
    except Exception as e:
        # Fallback to GIF
        fallback = output.rsplit(".", 1)[0] + ".gif"
        console.print(f"[yellow]Échec export MP4 (ffmpeg manquant ?) : {e}[/yellow]")
        console.print(f"[accent]Fallback export GIF vers[/accent] {fallback} ...")
        writer = PillowWriter(fps=fps)
        anim.save(fallback, writer=writer, dpi=dpi)
        console.print(f"[ok]GIF exporté :[/ok] {fallback}")


def parse_args(argv: List[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="vis.py",
        description="Visualisation 3D et conventions typographiques des ensembles de nombres (ℕ, ℤ, 𝔻, ℚ, ℝ, ℂ, ℍ, ℙ). Auteur: hackers_tchad",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--mode", choices=["terminal", "3d", "video"], default="terminal", help="Mode d'exécution")
    parser.add_argument("--scene", choices=["N", "Z", "D", "Q", "R", "C", "H", "P", "all"], default="all", help="Scène/ensemble à afficher")
    parser.add_argument("--output", default="nombres.mp4", help="Fichier de sortie pour le mode video (.mp4 ou .gif)")
    parser.add_argument("--fps", type=int, default=30, help="Images par seconde (mode video)")
    parser.add_argument("--seconds", type=float, default=12.0, help="Durée de l'animation en secondes (mode video)")
    parser.add_argument("--style", choices=["dark", "light"], default="dark", help="Thème visuel")
    parser.add_argument("--dpi", type=int, default=150, help="DPI pour l'export vidéo/gif")
    parser.add_argument("--no-terminal", action="store_true", help="Ne pas afficher le résumé terminal avant 3D/vidéo")
    return parser.parse_args(argv)


def validate_args(args: argparse.Namespace) -> None:
    if args.fps < 1 or args.fps > 120:
        raise ValueError("--fps doit être entre 1 et 120")
    if args.seconds <= 0 or args.seconds > 300:
        raise ValueError("--seconds doit être > 0 et <= 300")
    if args.dpi < 72 or args.dpi > 400:
        raise ValueError("--dpi doit être entre 72 et 400")


def main(argv: List[str]) -> int:
    args = parse_args(argv)
    try:
        validate_args(args)
    except ValueError as e:
        print(f"Erreur: {e}", file=sys.stderr)
        return 2

    console = make_console(args.style)

    if args.mode == "terminal":
        show_terminal(console)
        console.print("[ok]Astuce:[/ok] lancez `python vis.py --mode 3d --scene all` pour la vue 3D, ou `--mode video` pour exporter.")
        return 0

    if not args.no_terminal:
        show_terminal(console)

    if args.mode == "3d":
        console.print(f"[accent]Ouverture de la visualisation 3D (scène: {args.scene})...[/accent]")
        render_static_3d(args.scene, args.style)
        return 0

    if args.mode == "video":
        console.print(f"[accent]Préparation de l'animation (scène: {args.scene}, {args.seconds}s @ {args.fps}fps)...[/accent]")
        # Use Agg backend for safer export
        try:
            matplotlib.use("Agg")
        except Exception:
            pass
        fig, anim = build_animation(args.scene, args.style, args.seconds, args.fps)
        save_animation(anim, args.output, args.fps, args.dpi, console)
        plt.close(fig)
        return 0

    console.print("[red]Mode inconnu.[/red]")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
