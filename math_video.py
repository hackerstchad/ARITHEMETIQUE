#!/usr/bin/env python3
"""
math_video.py — simulateur mathématique animé en terminal
=========================================================

Un « film » mathématique en direct dans le terminal :
les nombres se déplacent, le cercle trigonométrique tourne,
les ondes sin/cos se dessinent, les fonctions se tracent,
les nombres complexes tournent, le modulo Tourne, le crible
élimine les composés, les matrices déforment une grille,
la dérivée devient une tangente, et un fractal apparaît point par point.

Auteur : hackerstchad
Version : 1.0.0
Licence : CC BY-SA 4.0

Aucune dépendance externe : uniquement la bibliothèque standard Python.

Utilisation
-----------
    python math_video.py --list
    python math_video.py                      # menu interactif
    python math_video.py --scene trig
    python math_video.py --scene trig --frames 120 --fps 30
    python math_video.py --tour --tour-seconds 6

Touches pendant l'animation
---------------------------
    ESPACE   pause / reprise
    N / P    scène suivante / précédente
    1..9     aller à la scène n
    + / -    vitesse
    R        remettre la scène à zéro
    H        afficher/masquer l'aide
    Q        quitter
"""

from __future__ import annotations

import argparse
import math
import os
import platform
import random
import shutil
import sys
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Callable, Optional

# ===========================================================================
# 0. constantes et couleurs ANSI
# ===========================================================================

APP_NAME = "math_video"
APP_VERSION = "1.0.0"
APP_AUTHOR = "hackerstchad"

ESC = "\033["
RESET = ESC + "0m"
BOLD = ESC + "1m"
DIM = ESC + "2m"
UNDER = ESC + "4m"

FG_BLACK = ESC + "30m"
FG_RED = ESC + "31m"
FG_GREEN = ESC + "32m"
FG_YELLOW = ESC + "33m"
FG_BLUE = ESC + "34m"
FG_MAGENTA = ESC + "35m"
FG_CYAN = ESC + "36m"
FG_WHITE = ESC + "37m"
FG_GRAY = ESC + "90m"
BG_BLACK = ESC + "40m"

CLEAR_SCREEN = ESC + "2J"
MOVE_HOME = ESC + "H"
HIDE_CURSOR = ESC + "?25l"
SHOW_CURSOR = ESC + "?25h"
ALT_ON = ESC + "?1049h"
ALT_OFF = ESC + "?1049l"
ERASE_LINE = ESC + "2K"

COLORS = {
    "black": FG_BLACK,
    "red": FG_RED,
    "green": FG_GREEN,
    "yellow": FG_YELLOW,
    "blue": FG_BLUE,
    "magenta": FG_MAGENTA,
    "cyan": FG_CYAN,
    "white": FG_WHITE,
    "gray": FG_GRAY,
    "bold": BOLD,
    "dim": DIM,
}

# ===========================================================================
# 1. Canvas : buffer de caractères + couleurs
# ===========================================================================


@dataclass
class Cell:
    ch: str = " "
    color: str = ""


class Canvas:
    """
    Buffer 2D de caractères. On dessine dans le buffer, puis on envoie
    une seule frame au terminal avec des codes ANSI.
    """

    def __init__(self, width: int, height: int) -> None:
        self.w = max(20, int(width))
        self.h = max(8, int(height))
        self.buf: list[list[Cell]] = [[Cell() for _ in range(self.w)] for _ in range(self.h)]

    # ------------------------------------------------------------------
    # primitives
    # ------------------------------------------------------------------

    def clear(self) -> None:
        for row in self.buf:
            for cell in row:
                cell.ch = " "
                cell.color = ""

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.w and 0 <= y < self.h

    def put(self, x: int, y: int, ch: str, color: str = "") -> None:
        x, y = int(x), int(y)
        if not self.in_bounds(x, y):
            return
        self.buf[y][x] = Cell(ch[0] if ch else " ", COLORS.get(color, color or ""))

    def text(self, x: int, y: int, s: str, color: str = "") -> None:
        for i, ch in enumerate(str(s)):
            if ch == "\n":
                y += 1
                continue
            self.put(x + i, y, ch, color)

    def text_center(self, y: int, s: str, color: str = "") -> None:
        s = str(s)
        self.text(max(0, (self.w - len(s)) // 2), y, s, color)

    def hline(self, x0: int, x1: int, y: int, ch: str = "-", color: str = "") -> None:
        if x0 > x1:
            x0, x1 = x1, x0
        for x in range(x0, x1 + 1):
            self.put(x, y, ch, color)

    def vline(self, x: int, y0: int, y1: int, ch: str = "|", color: str = "") -> None:
        if y0 > y1:
            y0, y1 = y1, y0
        for y in range(y0, y1 + 1):
            self.put(x, y, ch, color)

    def rect(self, x0: int, y0: int, x1: int, y1: int, color: str = "", fill: str = " ") -> None:
        if x0 > x1:
            x0, x1 = x1, x0
        if y0 > y1:
            y0, y1 = y1, y0
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if y in (y0, y1) or x in (x0, x1):
                    self.put(x, y, "+", color)
                else:
                    self.put(x, y, fill, color)

    def line(self, x0: int, y0: int, x1: int, y1: int, ch: str = "*", color: str = "") -> None:
        """Algorithme de Bresenham."""
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.put(x0, y0, ch, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def dashed_line(self, x0: int, y0: int, x1: int, y1: int, color: str = "") -> None:
        """Ligne pointillée grossière."""
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        dx = x1 - x0
        dy = y1 - y0
        steps = max(abs(dx), abs(dy), 1)
        for i in range(0, steps + 1, 2):
            x = round(x0 + dx * i / steps)
            y = round(y0 + dy * i / steps)
            self.put(x, y, ".", color)

    def circle(self, cx: int, cy: int, r: int, ch: str = "o", color: str = "") -> None:
        if r <= 0:
            return
        steps = max(24, int(2 * math.pi * r))
        for i in range(steps):
            a = 2 * math.pi * i / steps
            x = round(cx + r * math.cos(a))
            y = round(cy + r * math.sin(a))
            self.put(x, y, ch, color)

    def disc(self, cx: int, cy: int, r: int, ch: str = "#", color: str = "") -> None:
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                    self.put(x, y, ch, color)

    def axes(self, origin_x: int, origin_y: int, color: str = "gray", arrow: bool = True) -> None:
        self.hline(2, self.w - 3, origin_y, "-", color)
        self.vline(origin_x, 2, self.h - 3, "|", color)
        if arrow:
            self.put(self.w - 3, origin_y, ">", color)
            self.put(origin_x, 2, "^", color)
        self.put(origin_x, origin_y, "+", "white")

    def param_curve(
        self,
        fn: Callable[[float], tuple[float, float]],
        t0: float,
        t1: float,
        steps: int,
        map_point: Callable[[float, float], tuple[int, int]],
        ch: str = "*",
        color: str = "",
    ) -> None:
        for i in range(steps + 1):
            t = t0 + (t1 - t0) * i / steps
            try:
                x, y = fn(t)
                px, py = map_point(x, y)
                self.put(px, py, ch, color)
            except Exception:
                continue

    # ------------------------------------------------------------------
    # rendu
    # ------------------------------------------------------------------

    def render(self) -> None:
        out: list[str] = []
        current = ""
        for row in self.buf:
            parts: list[str] = []
            for cell in row:
                if cell.color != current:
                    parts.append(cell.color or RESET)
                    current = cell.color
                parts.append(cell.ch)
            parts.append(RESET)
            current = ""
            out.append("".join(parts))
        sys.stdout.write(MOVE_HOME + "\r\n".join(out))
        sys.stdout.flush()

    def overlay(self, title: str, status: str, help_text: str) -> None:
        """Barre supérieure et inférieure, dessinées par-dessus la scène."""
        top = f" {APP_NAME} v{APP_VERSION} | {title}"
        self.text(0, 0, top[: self.w], "bold")
        self.text(0, 1, "-" * min(self.w, len(top)), "gray")
        bottom = status if status else help_text
        self.text(0, self.h - 1, bottom[: self.w], "cyan")


# ===========================================================================
# 2. entrée clavier non bloquante
# ===========================================================================


class KeyReader:
    """Lecture clavier non bloquante, Windows et POSIX."""

    def __init__(self) -> None:
        self.os = platform.system().lower()
        self._posix_old = None
        self._fd = None
        self._msvcrt = None
        self._termios = None
        self._tty = None
        self._select = None

        if "windows" in self.os:
            try:
                import msvcrt  # type: ignore

                self._msvcrt = msvcrt
            except Exception:
                self._msvcrt = None
        else:
            try:
                import select  # type: ignore
                import termios  # type: ignore
                import tty  # type: ignore

                self._select = select
                self._termios = termios
                self._tty = tty
                self._fd = sys.stdin.fileno()
                self._posix_old = termios.tcgetattr(self._fd)
                tty.setcbreak(self._fd)
            except Exception:
                self._posix_old = None

    def read(self) -> Optional[str]:
        if self._msvcrt is not None:
            try:
                if self._msvcrt.kbhit():
                    ch = self._msvcrt.getwch()
                    if ch in ("\x00", "\xe0"):
                        nxt = self._msvcrt.getwch() if self._msvcrt.kbhit() else ""
                        return {
                            "H": "UP",
                            "P": "UP",
                            "K": "LEFT",
                            "M": "RIGHT",
                            "G": "DOWN",
                            "Q": "DOWN",
                        }.get(nxt.upper(), "")
                    return ch
            except Exception:
                return None
            return None

        if self._select is not None and self._fd is not None:
            try:
                if self._select.select([sys.stdin], [], [], 0)[0]:
                    ch = sys.stdin.read(1)
                    if ch == "\x1b":
                        # séquence flèche approximative
                        if self._select.select([sys.stdin], [], [], 0.01)[0]:
                            nxt = sys.stdin.read(1)
                            if nxt == "[":
                                code = sys.stdin.read(1) if self._select.select([sys.stdin], [], [], 0.01)[0] else ""
                                return {"A": "UP", "B": "DOWN", "C": "RIGHT", "D": "LEFT"}.get(code, "")
                    return ch
            except Exception:
                return None
        return None

    def read_all(self) -> list[str]:
        keys: list[str] = []
        for _ in range(16):
            k = self.read()
            if k is None:
                break
            keys.append(k)
        return keys

    def close(self) -> None:
        if self._posix_old is not None and self._fd is not None and self._termios is not None:
            try:
                self._termios.tcsetattr(self._fd, self._termios.TCSADRAIN, self._posix_old)
            except Exception:
                pass


# ===========================================================================
# 3. classe de base Scene
# ===========================================================================


class Scene(ABC):
    name: str = "scene"
    title: str = "Scène"
    help_line: str = "ESPACE pause | N/P scène | +/- vitesse | Q quitter"

    def __init__(self) -> None:
        self.elapsed = 0.0

    def reset(self) -> None:
        self.elapsed = 0.0
        self.on_reset()

    def on_reset(self) -> None:
        pass

    def update(self, dt: float, speed: float) -> None:
        self.elapsed += dt

    def on_key(self, key: str) -> bool:
        """Retourne True si la touche a été consommée par la scène."""
        return False

    @abstractmethod
    def draw(self, c: Canvas) -> None:
        pass

    @abstractmethod
    def status(self) -> str:
        pass


# ===========================================================================
# 4. scène 1 — droite des nombres (le nombre se déplace)
# ===========================================================================


class NumberLineScene(Scene):
    name = "number"
    title = "1. La droite des nombres — le nombre se déplace"

    OPERATIONS = [
        ("+", 3, "ajouter 3 : saut vers la droite"),
        ("-", 2, "soustraire 2 : saut vers la gauche"),
        ("*", 2, "multiplier par 2 : étirement depuis 0"),
        ("/", 2, "diviser par 2 : compression vers 0"),
    ]

    def on_reset(self) -> None:
        self.value = 0.0
        self.prev = 0.0
        self.op_index = 0
        self.trail: list[tuple[float, int]] = []
        self.phase = 0.0
        self.cycle = 0.0

    def update(self, dt: float, speed: float) -> None:
        super().update(dt, speed)
        self.cycle += dt
        if self.cycle >= 4.0:
            self.cycle -= 4.0
            self.op_index = (self.op_index + 1) % len(self.OPERATIONS)
            self.prev = self.value
            self.trail.clear()

        op, amount, _ = self.OPERATIONS[self.op_index]
        p = min(1.0, self.cycle / 2.6)
        eased = p * p * (3 - 2 * p)  # smoothstep
        start = self.prev

        if op == "+":
            target = start + amount
        elif op == "-":
            target = start - amount
        elif op == "*":
            target = start * amount
        else:
            target = start / amount if amount else start

        self.value = start + (target - start) * eased

        if len(self.trail) == 0 or abs(self.trail[-1][0] - self.value) > 0.05:
            self.trail.append((self.value, self.op_index))
            if len(self.trail) > 90:
                self.trail.pop(0)

    def draw(self, c: Canvas) -> None:
        y0 = c.h // 2
        unit = max(4, min(10, c.w // 24))
        ox = c.w // 2

        c.axes(ox, y0, "gray")

        # graduations
        left = int((-ox + 4) / unit)
        right = int((c.w - 4 - ox) / unit)
        for i in range(left, right + 1):
            x = ox + i * unit
            c.put(x, y0 - 1, "|", "gray")
            c.put(x, y0 + 1, "|", "gray")
            if i % 2 == 0 or unit >= 8:
                label = str(i)
                c.text(x - len(label) // 2, y0 + 2, label, "gray")

        # traînée
        for k, (val, opi) in enumerate(self.trail):
            x = ox + int(val * unit)
            shade = "green" if k > len(self.trail) * 0.6 else "gray"
            c.put(x, y0 - 2, ".", shade)

        # flèche de l'opération
        op, amount, desc = self.OPERATIONS[self.op_index]
        px = ox + int(self.prev * unit)
        vx = ox + int(self.value * unit)
        if op in ("+", "-"):
            arc_y = y0 - 5
            c.dashed_line(px, arc_y, vx, arc_y, "yellow")
            c.put(px, arc_y, "(", "yellow")
            c.put(vx, arc_y, ")", "yellow")
            c.line(vx, arc_y, vx, y0 - 2, ":", "yellow")
        else:
            c.dashed_line(ox, y0 - 6, vx, y0 - 6, "magenta")
            c.text(ox + 1, y0 - 7, "x0", "magenta")
            c.line(vx, y0 - 6, vx, y0 - 2, ":", "magenta")

        # voyageur
        c.disc(vx, y0, 1, "@", "bright_green" if "bright_green" in COLORS else "green")
        c.put(vx, y0, "O", "green")
        c.line(vx, y0 - 1, vx, y0 + 1, "|", "green")

        c.text(2, 3, f"x = {self.value:+.2f}", "green")
        c.text(2, 4, f"{desc}", "yellow")
        c.text(2, 5, f"operation : {op} {amount}", "cyan")
        c.text(c.w - 24, 3, "0 = origine", "gray")

    def status(self) -> str:
        op, amount, desc = self.OPERATIONS[self.op_index]
        return f"x={self.value:+.2f} | {op}{amount} | {desc} | {self.help_line}"


# ===========================================================================
# 5. scène 2 — cercle trigonométrique et ondes sin/cos
# ===========================================================================


class TrigScene(Scene):
    name = "trig"
    title = "2. Cercle trigonométrique — sin, cos, tan en direct"

    def on_reset(self) -> None:
        self.theta = 0.0
        self.history: list[tuple[float, float, float]] = []

    def update(self, dt: float, speed: float) -> None:
        super().update(dt, speed)
        self.theta += dt * 0.9
        if self.theta > 1000:
            self.theta -= 1000
        s = math.sin(self.theta)
        co = math.cos(self.theta)
        self.history.append((self.theta, s, co))
        if len(self.history) > 260:
            self.history.pop(0)

    def draw(self, c: Canvas) -> None:
        h, w = c.h, c.w
        radius = max(6, min(h // 2 - 5, w // 6))
        cx = max(radius + 4, w // 5)
        cy = h // 2 + 1
        wave_x0 = cx + radius + 6
        wave_w = w - wave_x0 - 2

        # cercle
        c.circle(cx, cy, radius, ".", "cyan")
        c.axes(cx, cy, "gray", arrow=False)
        c.text(cx + 2, cy + 1, "1", "gray")
        c.text(cx - 1, cy - radius - 1, "1", "gray")

        theta = self.theta % (2 * math.pi)
        px = cx + int(radius * math.cos(theta))
        py = cy - int(radius * math.sin(theta))

        # rayon + projections
        c.line(cx, cy, px, py, "*", "yellow")
        c.line(px, py, px, cy, ":", "green")
        c.line(px, py, cx, py, ":", "cyan")
        c.disc(px, py, 1, "O", "white")

        # arc d'angle
        steps = max(8, int(theta * 12))
        for i in range(steps + 1):
            a = theta * i / steps
            x = cx + int((radius - 2) * math.cos(a))
            y = cy - int((radius - 2) * math.sin(a))
            c.put(x, y, "'", "magenta")

        # axes des ondes
        mid = cy
        c.vline(wave_x0, 3, h - 3, "|", "gray")
        c.hline(wave_x0, w - 2, mid, "-", "gray")
        c.text(wave_x0 + 2, mid + 1, "temps ->", "gray")

        amp = max(3, radius - 1)

        # courbes historiques
        n = len(self.history)
        for i, (t, s, co) in enumerate(self.history):
            x = wave_x0 + 1 + int(wave_w * i / max(1, 260))
            ys = mid - int(s * amp)
            yc = mid - int(co * amp)
            c.put(x, ys, "s", "green")
            c.put(x, yc, "c", "cyan")

        # curseur courant relié au cercle
        cur_x = wave_x0 + 1 + int(wave_w * (n - 1) / max(1, 260))
        ys = mid - int(math.sin(theta) * amp)
        yc = mid - int(math.cos(theta) * amp)
        c.dashed_line(px, py, cur_x, ys, "green")
        c.dashed_line(px, py, cur_x, yc, "cyan")
        c.put(cur_x, ys, "S", "green")
        c.put(cur_x, yc, "C", "cyan")

        deg = math.degrees(theta)
        tan = math.tan(theta) if abs(math.cos(theta)) > 1e-6 else float("inf")
        c.text(2, 3, f"theta = {theta:6.2f} rad = {deg:7.1f} deg", "yellow")
        c.text(2, 4, f"sin = {math.sin(theta):+.3f}", "green")
        c.text(2, 5, f"cos = {math.cos(theta):+.3f}", "cyan")
        c.text(2, 6, f"tan = {tan:+.3f}" if math.isfinite(tan) else "tan = inf", "magenta")

        identity = math.sin(theta) ** 2 + math.cos(theta) ** 2
        c.text(2, 8, f"sin^2 + cos^2 = {identity:.6f}", "gray")
        c.text(wave_x0 + 2, 3, "S=sin vert | C=cos cyan", "gray")

    def status(self) -> str:
        return (
            f"theta={self.theta % (2 * math.pi):.2f} rad | "
            f"sin={math.sin(self.theta):+.3f} cos={math.cos(self.theta):+.3f} | {self.help_line}"
        )


# ===========================================================================
# 6. scène 3 — traceur de fonctions
# ===========================================================================


class FunctionScene(Scene):
    name = "functions"
    title = "3. Fonctions — la courbe se dessine point par point"

    FUNC_DEFS: list[tuple[str, Callable[[float], float], str]] = [
        ("sin(x)", math.sin, "periode 2*pi"),
        ("cos(x)", math.cos, "decalee de sin"),
        ("tan(x)", math.tan, "asymptotes"),
        ("x^2 / 20", lambda x: x * x / 20, "parabole"),
        ("sqrt(|x|)", lambda x: math.sqrt(abs(x)), "racine"),
        ("exp(x/3)-2", lambda x: math.exp(x / 3) - 2, "exponentielle"),
        ("log(|x|+1)", lambda x: math.log(abs(x) + 1), "logarithme"),
        ("|x|", lambda x: abs(x), "valeur absolue"),
        ("sin(3x)/3", lambda x: math.sin(3 * x) / 3, "harmonique"),
    ]

    def on_reset(self) -> None:
        self.index = 0
        self.progress = 0.0
        self.hold = 0.0
        self.points: list[tuple[float, float]] = []

    def update(self, dt: float, speed: float) -> None:
        super().update(dt, speed)
        if self.progress >= 1.0:
            self.hold += dt
            if self.hold > 2.0:
                self.hold = 0.0
                self.index = (self.index + 1) % len(self.FUNC_DEFS)
                self.progress = 0.0
                self.points.clear()
            return
        self.progress = min(1.0, self.progress + dt * 0.22)

    def draw(self, c: Canvas) -> None:
        label, fn, note = self.FUNC_DEFS[self.index]
        ox, oy = c.w // 2, c.h // 2 + 1
        c.axes(ox, oy, "gray")
        c.text(ox + 2, oy + 1, "x", "gray")
        c.text(ox - 1, 2, "y", "gray")

        xmin, xmax = -10.0, 10.0
        yscale = max(2.0, (c.h - 8) / 8)

        def map_point(x: float, y: float) -> tuple[int, int]:
            px = round(ox + (x - xmin) / (xmax - xmin) * (c.w - 6))
            py = round(oy - y * yscale)
            return px, py

        samples = max(60, c.w * 2)
        visible = int(samples * self.progress)
        prev: Optional[tuple[int, int]] = None

        for i in range(visible + 1):
            x = xmin + (xmax - xmin) * i / samples
            try:
                y = fn(x)
                if not math.isfinite(y):
                    prev = None
                    continue
                px, py = map_point(x, y)
                if prev:
                    c.line(prev[0], prev[1], px, py, "*", "green")
                else:
                    c.put(px, py, "*", "green")
                prev = (px, py)
                self.points.append((x, y)) if i == visible else None
            except Exception:
                prev = None

        if prev:
            px, py = prev
            c.disc(px, py, 1, "O", "white")
            c.text(min(px + 2, c.w - 16), max(2, py - 2), f"({self._last_x():.1f})", "yellow")

        c.text(2, 3, "f(x) = " + label, "bold")
        c.text(2, 4, note, "gray")
        c.text(2, 5, f"trace : {int(self.progress * 100)}%", "cyan")
        c.text(c.w - 30, 3, "1/9 fonctions", "gray")

    def _last_x(self) -> float:
        if self.points:
            return self.points[-1][0]
        return -10.0

    def on_key(self, key: str) -> bool:
        if key.isdigit() and 1 <= int(key) <= len(self.FUNC_DEFS):
            self.index = int(key) - 1
            self.progress = 0.0
            self.points.clear()
            return True
        return False

    def status(self) -> str:
        label, _, note = self.FUNC_DEFS[self.index]
        return f"f(x)={label} | {note} | trace={int(self.progress * 100)}% | {self.help_line}"


# ===========================================================================
# 7. scène 4 — nombres complexes et Euler
# ===========================================================================


class ComplexScene(Scene):
    name = "complex"
    title = "4. Nombres complexes — z = r*e^(i*theta)"

    def on_reset(self) -> None:
        self.theta = 0.0
        self.r = 0.85
        self.spiral: list[tuple[float, float]] = []

    def update(self, dt: float, speed: float) -> None:
        super().update(dt, speed)
        self.theta += dt * 1.1
        z = self.r * complex(math.cos(self.theta), math.sin(self.theta))
        power = z ** 6
        self.spiral.append((power.real, power.imag))
        if len(self.spiral) > 300:
            self.spiral.pop(0)

    def draw(self, c: Canvas) -> None:
        ox, oy = c.w // 2, c.h // 2
        scale = min(c.w // 4, c.h // 2 - 3)
        c.axes(ox, oy, "gray")

        # cercle unité
        c.circle(ox, oy, scale, ".", "cyan")
        c.text(ox + 2, oy + 1, "Re", "gray")
        c.text(ox + 1, 2, "Im", "gray")

        # spirale des puissances
        for i, (re, im) in enumerate(self.spiral):
            x = ox + int(re * scale)
            y = oy - int(im * scale)
            c.put(x, y, ".", "magenta" if i % 2 else "blue")

        theta = self.theta % (2 * math.pi)
        x = ox + int(self.r * scale * math.cos(theta))
        y = oy - int(self.r * scale * math.sin(theta))

        c.line(ox, oy, x, y, "*", "yellow")
        c.disc(x, y, 1, "O", "white")
        c.line(x, y, x, oy, ":", "green")
        c.line(x, y, ox, y, ":", "cyan")

        arc_steps = max(6, int(theta * 14))
        for i in range(arc_steps + 1):
            a = theta * i / arc_steps
            c.put(ox + int(scale * 0.55 * math.cos(a)), oy - int(scale * 0.55 * math.sin(a)), "'", "magenta")

        z_re = self.r * math.cos(theta)
        z_im = self.r * math.sin(theta)
        c.text(2, 3, f"z = {z_re:+.3f} {z_im:+.3f}i", "green")
        c.text(2, 4, f"|z| = {self.r:.3f} | arg = {math.degrees(theta):.1f} deg", "yellow")
        c.text(2, 6, "Euler : e^(i*pi) + 1 = 0", "cyan")
        c.text(2, 7, "z^n tourne et s'eloigne du cercle", "gray")

    def on_key(self, key: str) -> bool:
        if key == "UP":
            self.r = min(1.6, self.r + 0.05)
            return True
        if key == "DOWN":
            self.r = max(0.2, self.r - 0.05)
            return True
        return False

    def status(self) -> str:
        return f"r={self.r:.2f} | arg={math.degrees(self.theta % (2 * math.pi)):.0f} deg | UP/DOWN rayon | {self.help_line}"


# ===========================================================================
# 8. scène 5 — horloge modulo
# ===========================================================================


class ModuloScene(Scene):
    name = "modulo"
    title = "5. Arithmétique modulaire — l'horloge des restes"

    MODULI = [5, 7, 12, 9]

    def on_reset(self) -> None:
        self.x = 0.0
        self.mi = 0
        self.last_int = -1

    def update(self, dt: float, speed: float) -> None:
        super().update(dt, speed)
        self.x += dt * 2.4
        m = self.MODULI[self.mi]
        current = int(self.x) % m
        if int(self.x) != self.last_int and int(self.x) > 0 and int(self.x) % 17 == 0:
            self.mi = (self.mi + 1) % len(self.MODULI)
        self.last_int = int(self.x)

    def draw(self, c: Canvas) -> None:
        m = self.MODULI[self.mi]
        cx, cy = c.w // 2, c.h // 2
        r = max(7, min(c.h // 2 - 5, c.w // 5))

        c.circle(cx, cy, r, ".", "cyan")
        for i in range(m):
            a = 2 * math.pi * i / m - math.pi / 2
            x = cx + int((r + 2) * math.cos(a))
            y = cy + int((r + 2) * math.sin(a))
            c.put(x, y, str(i % 10), "yellow" if i == int(self.x) % m else "gray")

        a = 2 * math.pi * (self.x % m) / m - math.pi / 2
        hx, hy = cx + int(r * math.cos(a)), cy + int(r * math.sin(a))
        c.line(cx, cy, hx, hy, "*", "green")
        c.disc(hx, hy, 1, "O", "white")

        q = int(self.x) // m
        rem = int(self.x) % m
        c.text(2, 3, f"module n = {m}", "bold")
        c.text(2, 4, f"x = {int(self.x)}", "green")
        c.text(2, 5, f"x = {m}*{q} + {rem}", "cyan")
        c.text(2, 6, f"x mod {m} = {rem}", "yellow")
        c.text(2, 8, "tour complet = congruence 0", "gray")

    def on_key(self, key: str) -> bool:
        if key in ("RIGHT", "+"):
            self.mi = (self.mi + 1) % len(self.MODULI)
            return True
        if key in ("LEFT", "-"):
            self.mi = (self.mi - 1) % len(self.MODULI)
            return True
        return False

    def status(self) -> str:
        m = self.MODULI[self.mi]
        return f"mod {m} | x={int(self.x)} reste={int(self.x) % m} | <-/-> module | {self.help_line}"


# ===========================================================================
# 9. scène 6 — crible d'Ératosthène
# ===========================================================================


class PrimeScene(Scene):
    name = "primes"
    title = "6. Crible d'Ératosthène — les composés tombent"

    LIMIT = 120

    def on_reset(self) -> None:
        self.flags = [True] * (self.LIMIT + 1)
        if len(self.flags) > 1:
            self.flags[0] = self.flags[1] = False
        self.current_p = 2
        self.cursor = 0
        self.eliminated = 0

    def update(self, dt: float, speed: float) -> None:
        super().update(dt, speed)
        if self.current_p * self.current_p > self.LIMIT:
            return
        step = max(1, int(dt * 60 * speed))
        for _ in range(step):
            start = self.current_p * self.current_p
            if start > self.LIMIT:
                self.current_p += 1
                while self.current_p <= self.LIMIT and not self.flags[self.current_p]:
                    self.current_p += 1
                self.cursor = 0
                break
            self.cursor += self.current_p
            if self.cursor <= self.LIMIT:
                if self.flags[self.cursor]:
                    self.flags[self.cursor] = False
                    self.eliminated += 1
            else:
                self.current_p += 1
                while self.current_p <= self.LIMIT and not self.flags[self.current_p]:
                    self.current_p += 1
                self.cursor = 0

    def draw(self, c: Canvas) -> None:
        cols = max(6, min(16, c.w // 6))
        rows = math.ceil((self.LIMIT + 1) / cols)
        max_rows = c.h - 8
        rows = min(rows, max_rows)
        limit = min(self.LIMIT, rows * cols - 1)

        start_y = 4
        for n in range(2, limit + 1):
            i = n - 2
            x = 2 + (i % cols) * 5
            y = start_y + (i // cols)
            if n == self.cursor:
                c.text(x, y, f"{n:3d}", "white")
            elif self.flags[n]:
                c.text(x, y, f"{n:3d}", "green")
            else:
                c.text(x, y, " . ", "gray")

        c.text(2, 2, f"crible jusqu'a {limit} | p = {self.current_p} | elimines = {self.eliminated}", "bold")
        c.text(2, 3, "vert = premier candidat | point = compose | blanc = elimination", "gray")

    def status(self) -> str:
        return f"crible p={self.current_p} | elimines={self.eliminated} | {self.help_line}"


# ===========================================================================
# 10. scène 7 — matrices et déformation de grille
# ===========================================================================


class MatrixScene(Scene):
    name = "matrix"
    title = "7. Matrices — une grille qui tourne et s'étire"

    def on_reset(self) -> None:
        self.theta = 0.0
        self.scale = 1.0

    def update(self, dt: float, speed: float) -> None:
        super().update(dt, speed)
        self.theta += dt * 0.7
        self.scale = 1.0 + 0.35 * math.sin(self.theta * 0.6)

    def transform(self, x: float, y: float) -> tuple[float, float]:
        # rotation * homothétie
        co, si = math.cos(self.theta), math.sin(self.theta)
        rx = co * x - si * y
        ry = si * x + co * y
        return rx * self.scale, ry * self.scale

    def draw(self, c: Canvas) -> None:
        ox, oy = c.w // 2, c.h // 2 + 1
        unit = max(3, min(6, c.w // 24))

        def mp(x: float, y: float) -> tuple[int, int]:
            tx, ty = self.transform(x, y)
            return ox + int(tx * unit), oy - int(ty * unit)

        # grille de départ (gris)
        for i in range(-6, 7):
            x0, y0 = ox + i * unit, oy - 6 * unit
            x1, y1 = ox + i * unit, oy + 6 * unit
            c.line(x0, y0, x1, y1, ".", "gray")
            x0, y0 = ox - 6 * unit, oy + i * unit
            x1, y1 = ox + 6 * unit, oy + i * unit
            c.line(x0, y0, x1, y1, ".", "gray")

        # grille transformée (cyan)
        for i in range(-6, 7):
            for j in range(-6, 6):
                ax, ay = mp(i, j)
                bx, by = mp(i, j + 1)
                c.line(ax, ay, bx, by, ":", "cyan")
                ax, ay = mp(i, j)
                bx, by = mp(i + 1, j)
                c.line(ax, ay, bx, by, ":", "cyan")

        # vecteur
        vx0, vy0 = ox, oy
        vx1, vy1 = mp(3, 2)
        c.line(vx0, vy0, vx1, vy1, "*", "yellow")
        tx1, ty1 = mp(3, 2)
        c.disc(tx1, ty1, 1, "O", "white")

        # origine transformée
        px, py = mp(0, 0)
        c.put(px, py, "+", "white")

        co, si = math.cos(self.theta), math.sin(self.theta)
        a = self.scale * co
        b = -self.scale * si
        cc = self.scale * si
        d = self.scale * co
        det = a * d - b * cc

        c.text(2, 2, "M = [ cos* s   -sin*s ]", "bold")
        c.text(2, 3, "    [ sin*s    cos*s ]", "bold")
        c.text(2, 4, f"theta={math.degrees(self.theta % (2 * math.pi)):.1f} deg | s={self.scale:.2f}", "yellow")
        c.text(2, 5, f"det(M) = {det:.3f}", "cyan")
        c.text(2, 6, "gris = avant | cyan = apres | jaune = vecteur", "gray")

    @staticmethod
    def _static(ox: int, oy: int, unit: int, a: int, b: int) -> tuple[int, int, int, int]:
        return ox, oy, ox + a * unit, oy - b * unit

    def on_key(self, key: str) -> bool:
        if key == "UP":
            self.scale += 0.1
            return True
        if key == "DOWN":
            self.scale = max(0.2, self.scale - 0.1)
            return True
        return False

    def status(self) -> str:
        return f"det={self.scale ** 2:.2f} | UP/DOWN échelle | {self.help_line}"


# ===========================================================================
# 11. scène 8 — dérivée, sécante qui devient tangente
# ===========================================================================


class DerivativeScene(Scene):
    name = "derivative"
    title = "8. Dérivée — la sécante devient tangente"

    def on_reset(self) -> None:
        self.x0 = -3.0
        self.h = 4.0

    def f(self, x: float) -> float:
        return math.sin(x) + 0.12 * x * x

    def df(self, x: float) -> float:
        return math.cos(x) + 0.24 * x

    def update(self, dt: float, speed: float) -> None:
        super().update(dt, speed)
        self.h = max(0.03, self.h - dt * 0.45)
        if self.h <= 0.03:
            self.h = 4.0
            self.x0 += 1.5
            if self.x0 > 4:
                self.x0 = -4

    def draw(self, c: Canvas) -> None:
        ox, oy = c.w // 2, c.h // 2 + 1
        sx = (c.w - 8) / 12
        sy = max(2.0, (c.h - 8) / 5)
        c.axes(ox, oy, "gray")

        def mp(x: float, y: float) -> tuple[int, int]:
            return round(ox + x * sx), round(oy - y * sy)

        # courbe
        prev = None
        for i in range(c.w * 2):
            x = -6 + 12 * i / (c.w * 2)
            px, py = mp(x, self.f(x))
            if prev:
                c.line(prev[0], prev[1], px, py, "*", "green")
            prev = (px, py)

        x0, x1 = self.x0, self.x0 + self.h
        y0, y1 = self.f(x0), self.f(x1)
        p0, p1 = mp(x0, y0), mp(x1, y1)

        # sécante
        c.line(p0[0], p0[1], p1[0], p1[1], "*", "yellow")
        c.disc(p0[0], p0[1], 1, "O", "white")
        c.disc(p1[0], p1[1], 1, "O", "cyan")

        # tangente
        slope = (y1 - y0) / self.h
        tangent_slope = self.df(x0)
        for k in (-2, -1, 1, 2):
            xk = x0 + k
            yk = y0 + tangent_slope * k
            pk = mp(xk, yk)
            if k == -2:
                start = pk
            elif k == 2:
                end = pk
        c.line(start[0], start[1], end[0], end[1], ":", "magenta")

        c.text(2, 2, "f(x) = sin(x) + 0,12*x^2", "bold")
        c.text(2, 3, f"x0={x0:.2f} | h={self.h:.3f}", "yellow")
        c.text(2, 4, f"pente secante = {slope:+.3f}", "cyan")
        c.text(2, 5, f"f'(x0)        = {tangent_slope:+.3f}", "magenta")
        c.text(2, 6, "jaune = secante | magenta = tangente", "gray")

    def status(self) -> str:
        return f"h={self.h:.3f} | pente≈{self.df(self.x0):+.3f} | {self.help_line}"


# ===========================================================================
# 12. scène 9 — fractal de Sierpinski
# ===========================================================================


class FractalScene(Scene):
    name = "fractal"
    title = "9. Fractal — triangle de Sierpinski point par point"

    def on_reset(self) -> None:
        self.points: list[tuple[float, float]] = [(0.0, 0.0)]
        self.vertices = [(0.0, 0.0), (1.0, 0.0), (0.5, 1.0)]
        self.current = (0.2, 0.1)
        self.count = 0

    def update(self, dt: float, speed: float) -> None:
        super().update(dt, speed)
        steps = max(1, int(dt * 400 * speed))
        for _ in range(steps):
            v = random.choice(self.vertices)
            self.current = ((self.current[0] + v[0]) / 2, (self.current[1] + v[1]) / 2)
            self.points.append(self.current)
            self.count += 1
        if len(self.points) > 6000:
            self.points = self.points[-6000:]

    def draw(self, c: Canvas) -> None:
        x0, y0 = 4, c.h - 3
        x1, y1 = c.w - 5, c.h - 3
        x2, y2 = c.w // 2, 3

        c.line(x0, y0, x1, y1, ".", "gray")
        c.line(x1, y1, x2, y2, ".", "gray")
        c.line(x2, y2, x0, y0, ".", "gray")

        for i, (px, py) in enumerate(self.points):
            sx = round(x0 + px * (x1 - x0))
            sy = round(y0 - py * (y0 - y2))
            color = "green" if i % 3 == 0 else ("cyan" if i % 3 == 1 else "magenta")
            c.put(sx, sy, ".", color)

        sx = round(x0 + self.current[0] * (x1 - x0))
        sy = round(y0 - self.current[1] * (y0 - y2))
        c.disc(sx, sy, 1, "O", "white")

        c.text(2, 1, f"chaos game | points = {self.count}", "bold")
        c.text(2, 2, "choisir un sommet, avancer de moitie, recommencer", "gray")

    def status(self) -> str:
        return f"points={self.count} | hasard + recurrence | {self.help_line}"


# ===========================================================================
# 13. moteur d'animation
# ===========================================================================


def all_scenes() -> list[Scene]:
    return [
        NumberLineScene(),
        TrigScene(),
        FunctionScene(),
        ComplexScene(),
        ModuloScene(),
        PrimeScene(),
        MatrixScene(),
        DerivativeScene(),
        FractalScene(),
    ]


def setup_terminal(use_alt: bool = True) -> None:
    if use_alt:
        sys.stdout.write(ALT_ON + CLEAR_SCREEN + HIDE_CURSOR)
    else:
        sys.stdout.write(CLEAR_SCREEN + HIDE_CURSOR)
    sys.stdout.flush()


def restore_terminal(use_alt: bool = True) -> None:
    if use_alt:
        sys.stdout.write(SHOW_CURSOR + ALT_OFF)
    else:
        sys.stdout.write(SHOW_CURSOR + RESET)
    sys.stdout.flush()


def interactive_choice(scenes: list[Scene]) -> int:
    print()
    print("=" * 68)
    print(f" {APP_NAME} v{APP_VERSION} — par {APP_AUTHOR}")
    print("=" * 68)
    for i, s in enumerate(scenes, 1):
        print(f"  {i}. {s.title}")
    print("  0. Tour complet (toutes les scènes)")
    print("=" * 68)
    raw = input("Choisis un numero (ENTREE = 1) : ").strip()
    if not raw:
        return 0
    if raw.isdigit():
        n = int(raw)
        if n == 0:
            return -1
        if 1 <= n <= len(scenes):
            return n - 1
    return 0


def run_engine(
    scenes: list[Scene],
    start_index: int = 0,
    frames: Optional[int] = None,
    fps: int = 30,
    speed: float = 1.0,
    use_input: bool = True,
    tour: bool = False,
    tour_seconds: float = 7.0,
    width: Optional[int] = None,
    height: Optional[int] = None,
    use_alt: bool = True,
) -> int:
    size = shutil.get_terminal_size((100, 30))
    w = width or size.columns
    h = height or size.lines

    setup_terminal(use_alt)
    reader = KeyReader() if use_input else None

    index = max(0, min(start_index, len(scenes) - 1))
    scenes[index].reset()
    scene_start = 0.0
    t = 0.0
    paused = False
    show_help = True
    frame = 0
    last = time.perf_counter()

    try:
        while frames is None or frame < frames:
            now = time.perf_counter()
            dt = min(0.1, now - last)
            last = now

            keys = reader.read_all() if reader else []
            for key in keys:
                low = key.lower()
                if low == "q":
                    return 0
                if key == " ":
                    paused = not paused
                elif low == "n" or key == "RIGHT":
                    index = (index + 1) % len(scenes)
                    scenes[index].reset()
                    scene_start = t
                elif low == "p" or key == "LEFT":
                    index = (index - 1) % len(scenes)
                    scenes[index].reset()
                    scene_start = t
                elif key == "+" or key == "=":
                    speed = min(4.0, speed + 0.25)
                elif key == "-" or key == "_":
                    speed = max(0.25, speed - 0.25)
                elif low == "r":
                    scenes[index].reset()
                    scene_start = t
                elif low == "h":
                    show_help = not show_help
                elif key.isdigit() and 1 <= int(key) <= len(scenes):
                    index = int(key) - 1
                    scenes[index].reset()
                    scene_start = t
                else:
                    scenes[index].on_key(key)

            if not paused:
                scenes[index].update(dt * speed, speed)
                t += dt * speed

            if tour and not paused and t - scene_start >= tour_seconds:
                index = (index + 1) % len(scenes)
                scenes[index].reset()
                scene_start = t

            scene = scenes[index]
            c = Canvas(w, h)
            scene.draw(c)

            if show_help:
                status = scene.status()
                if paused:
                    status = "[PAUSE] " + status
                c.overlay(scene.title, status, scene.help_line)
            else:
                c.overlay(scene.title, scene.status(), "")

            c.render()
            frame += 1

            target = 1.0 / max(1, fps)
            spent = time.perf_counter() - now
            if spent < target:
                time.sleep(target - spent)

        return 0
    finally:
        if reader:
            reader.close()
        restore_terminal(use_alt)
        print()


# ===========================================================================
# 14. CLI
# ===========================================================================


def build_parser() -> argparse.ArgumentParser:
    scenes = all_scenes()
    choices = [s.name for s in scenes]

    p = argparse.ArgumentParser(
        prog="math_video",
        description=f"{APP_NAME} v{APP_VERSION} — film mathématique animé en terminal, par {APP_AUTHOR}",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Touches : ESPACE pause | N/P scène | 1..9 scène | +/- vitesse | R reset | H aide | Q quitter
""",
    )
    p.add_argument("--list", action="store_true", help="lister les scènes et quitter")
    p.add_argument("--scene", choices=choices, help="lancer une scène précise")
    p.add_argument("--tour", action="store_true", help="enchaîner toutes les scènes")
    p.add_argument("--tour-seconds", type=float, default=7.0, help="durée par scène en mode tour")
    p.add_argument("--frames", type=int, help="nombre de frames puis quitter (utile pour tester)")
    p.add_argument("--fps", type=int, default=30, help="images par seconde (défaut 30)")
    p.add_argument("--speed", type=float, default=1.0, help="vitesse de simulation (défaut 1.0)")
    p.add_argument("--width", type=int, help="largeur forcée du canvas")
    p.add_argument("--height", type=int, help="hauteur forcée du canvas")
    p.add_argument("--no-input", action="store_true", help="désactiver le clavier")
    p.add_argument("--no-alt", action="store_true", help="ne pas utiliser l'écran alternatif")
    p.add_argument("--version", action="version", version=f"{APP_NAME} {APP_VERSION}")
    p.add_argument("--author", action="store_true", help="afficher l'auteur et quitter")
    return p


def main(argv: Optional[list[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    scenes = all_scenes()

    if args.author:
        print(f"{APP_NAME} v{APP_VERSION} — auteur: {APP_AUTHOR}")
        return 0

    if args.list:
        print(f"Scenes disponibles ({len(scenes)}) :")
        for i, s in enumerate(scenes, 1):
            print(f"  {i:2d}. {s.name:<12} {s.title}")
        return 0

    if args.scene:
        start = next(i for i, s in enumerate(scenes) if s.name == args.scene)
    elif args.tour:
        start = 0
    else:
        start = interactive_choice(scenes)
        if start == -1:
            args.tour = True
            start = 0

    return run_engine(
        scenes=scenes,
        start_index=start,
        frames=args.frames,
        fps=args.fps,
        speed=args.speed,
        use_input=not args.no_input and args.frames is None,
        tour=args.tour,
        tour_seconds=args.tour_seconds,
        width=args.width,
        height=args.height,
        use_alt=not args.no_alt,
    )


if __name__ == "__main__":
    raise SystemExit(main())
