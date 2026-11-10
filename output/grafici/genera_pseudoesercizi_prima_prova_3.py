# -*- coding: utf-8 -*-
"""
Genera output/pseudoesercizi-prima-prova-3.html (file HTML autonomo, serie 3).

Il testo viene letto da wiki/esame/pseudoesercizi-prima-prova-3.md e convertito
con il mini convertitore Markdown -> HTML del generatore della serie 2.
Le figure sono SVG inline create qui sotto con le primitive della serie 1
(🧩 figure e dati inventati sul modello della prima prova intercorso).

Uso:  python genera_pseudoesercizi_prima_prova_3.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import genera_pseudoesercizi_prima_prova as g1  # noqa: E402
import genera_pseudoesercizi_prima_prova_2 as g2  # noqa: E402
from genera_pseudoesercizi_prima_prova import (  # noqa: E402
    T, line, poly, dot, rect, arrow, zig, ground, cap_down, svg, mos, blocks, plot,
    rails_label,
)

def ov(c):
    """Lettera con la sbarra (segnale negato) dentro un testo SVG."""
    return f'<tspan text-decoration="overline">{c}</tspan>'


ROOT = HERE.parents[1]
MD = ROOT / "wiki" / "esame" / "pseudoesercizi-prima-prova-3.md"
OUT = ROOT / "output" / "pseudoesercizi-prima-prova-3.html"


# --------------------------------------------------------------------------
# Es. 1: porte (PMOS di riferimento 3Wo)
# --------------------------------------------------------------------------
def fig_y1():
    """y1 = !(A1 + B1 C1 D1): pull-up A1 serie (B1||C1||D1); pull-down A1 || (B1-C1-D1 in serie)."""
    xs = (100, 220, 340)
    b = []
    b.append(line(150, 15, 290, 15)); b.append(rails_label(146, 19, "V_{DD}", "end"))
    b.append(line(220, 15, 220, 30)); b.append(mos(220, 30, "p", "A_1", "6W_o"))
    b.append(line(220, 90, 220, 100)); b.append(line(100, 100, 340, 100)); b.append(dot(220, 100))
    for x, g in zip(xs, ("B_1", "C_1", "D_1")):
        b.append(line(x, 100, x, 110)); b.append(mos(x, 110, "p", g, "6W_o"))
        b.append(line(x, 170, x, 180))
    b.append(line(100, 180, 340, 180)); b.append(dot(220, 180))
    b.append(arrow(340, 180, 420, 180)); b.append(T(426, 184, "y_1", "t tb"))
    # pull-down: B1-C1-D1 in serie a sinistra, A1 a destra
    b.append(line(100, 180, 100, 195))
    b.append(mos(100, 195, "n", "B_1", "3W_o")); b.append(mos(100, 255, "n", "C_1", "3W_o")); b.append(mos(100, 315, "n", "D_1", "3W_o"))
    b.append(line(340, 180, 340, 210)); b.append(mos(340, 210, "n", "A_1", "W_o"))
    b.append(line(100, 375, 100, 390)); b.append(line(340, 270, 340, 390))
    b.append(line(100, 390, 340, 390)); b.append(dot(220, 390))
    b.append(line(220, 390, 220, 398)); b.append(ground(220, 398))
    b.append(T(396, 100, "pull-up", "tm")); b.append(T(396, 300, "pull-down", "tm"))
    return svg(480, 430, "".join(b), "Schema a transistor di y1 = NOT(A1 + B1 C1 D1) con le larghezze")


def fig_y2():
    """y2 = !((A2+B2+C2) D2): pull-up (A2-B2-C2 in serie) || D2; pull-down (A2||B2||C2) serie D2."""
    b = []
    b.append(line(60, 15, 400, 15)); b.append(rails_label(56, 19, "V_{DD}", "end"))
    b.append(line(100, 15, 100, 30))
    b.append(mos(100, 30, "p", "A_2", "9W_o")); b.append(mos(100, 90, "p", "B_2", "9W_o")); b.append(mos(100, 150, "p", "C_2", "9W_o"))
    b.append(line(340, 15, 340, 90)); b.append(mos(340, 90, "p", "D_2", "3W_o"))
    b.append(line(100, 210, 100, 225)); b.append(line(340, 150, 340, 225))
    b.append(line(100, 225, 340, 225)); b.append(dot(220, 225))
    b.append(arrow(340, 225, 420, 225)); b.append(T(426, 229, "y_2", "t tb"))
    # pull-down
    b.append(line(220, 225, 220, 240)); b.append(line(100, 240, 340, 240)); b.append(dot(220, 240))
    for x, g in zip((100, 220, 340), ("A_2", "B_2", "C_2")):
        b.append(line(x, 240, x, 250)); b.append(mos(x, 250, "n", g, "2W_o")); b.append(line(x, 310, x, 320))
    b.append(line(100, 320, 340, 320)); b.append(dot(220, 320))
    b.append(line(220, 320, 220, 332)); b.append(mos(220, 332, "n", "D_2", "2W_o"))
    b.append(line(220, 392, 220, 404)); b.append(ground(220, 404))
    b.append(T(396, 120, "pull-up", "tm")); b.append(T(396, 330, "pull-down", "tm"))
    return svg(480, 440, "".join(b), "Schema a transistor di y2 = NOT((A2+B2+C2) D2) con le larghezze")


def fig_y3_espansa():
    """y3 = !(A3 + B3 C3 + B3 D3): pull-up A3 serie (B3||C3) serie (B3||D3); pull-down A3 || (B3-C3) || (B3-D3)."""
    b = []
    b.append(line(110, 15, 250, 15)); b.append(rails_label(106, 19, "V_{DD}", "end"))
    b.append(line(180, 15, 180, 30)); b.append(mos(180, 30, "p", "A_3", "9W_o"))
    b.append(line(180, 90, 180, 100)); b.append(line(100, 100, 260, 100)); b.append(dot(180, 100))
    b.append(line(100, 100, 100, 110)); b.append(mos(100, 110, "p", "B_3", "9W_o"))
    b.append(line(260, 100, 260, 110)); b.append(mos(260, 110, "p", "C_3", "9W_o"))
    b.append(line(100, 170, 100, 190)); b.append(line(260, 170, 260, 190)); b.append(line(100, 190, 260, 190)); b.append(dot(180, 190))
    b.append(line(100, 190, 100, 200)); b.append(mos(100, 200, "p", "B_3", "9W_o"))
    b.append(line(260, 190, 260, 200)); b.append(mos(260, 200, "p", "D_3", "9W_o"))
    b.append(line(100, 260, 100, 275)); b.append(line(260, 260, 260, 275))
    b.append(line(100, 275, 340, 275)); b.append(dot(180, 275))
    b.append(arrow(340, 275, 420, 275)); b.append(T(426, 279, "y_3", "t tb"))
    # pull-down
    b.append(line(100, 275, 100, 290)); b.append(mos(100, 290, "n", "B_3", "2W_o")); b.append(mos(100, 350, "n", "C_3", "2W_o"))
    b.append(line(220, 275, 220, 290)); b.append(mos(220, 290, "n", "B_3", "2W_o")); b.append(mos(220, 350, "n", "D_3", "2W_o"))
    b.append(line(340, 275, 340, 320)); b.append(mos(340, 320, "n", "A_3", "W_o"))
    b.append(line(100, 410, 100, 425)); b.append(line(220, 410, 220, 425)); b.append(line(340, 380, 340, 425))
    b.append(line(100, 425, 340, 425)); b.append(dot(220, 425))
    b.append(line(220, 425, 220, 433)); b.append(ground(220, 433))
    b.append(T(240, 462, "forma data: 10 MOS, B_3 compare 2 volte, g_{B3} = 11/2", "tw", "middle"))
    return svg(480, 470, "".join(b), "Schema a transistor di y3 nella forma espansa (10 MOS)")


def fig_y3_fatt():
    """y3 = !(A3 + B3 (C3 + D3)): pull-up A3 serie (B3 || (C3 serie D3)); pull-down A3 || (B3 serie (C3||D3))."""
    b = []
    b.append(line(130, 15, 250, 15)); b.append(rails_label(126, 19, "V_{DD}", "end"))
    b.append(line(190, 15, 190, 30)); b.append(mos(190, 30, "p", "A_3", "9W_o"))
    b.append(line(190, 90, 190, 100)); b.append(line(100, 100, 280, 100)); b.append(dot(190, 100))
    b.append(line(100, 100, 100, 110)); b.append(mos(100, 110, "p", "B_3", "6W_o"))
    b.append(line(280, 100, 280, 110)); b.append(mos(280, 110, "p", "C_3", "9W_o")); b.append(mos(280, 170, "p", "D_3", "9W_o"))
    b.append(line(100, 170, 100, 240)); b.append(line(280, 230, 280, 240))
    b.append(line(100, 240, 280, 240)); b.append(dot(190, 240))
    b.append(arrow(280, 240, 360, 240)); b.append(T(366, 244, "y_3", "t tb"))
    # pull-down: A3 a sinistra (x=100), B3 serie (C3||D3) a destra
    b.append(line(100, 240, 100, 255)); b.append(mos(100, 255, "n", "A_3", "W_o"))
    b.append(line(280, 240, 280, 255)); b.append(mos(280, 255, "n", "B_3", "2W_o"))
    b.append(line(280, 315, 280, 325)); b.append(line(220, 325, 340, 325)); b.append(dot(280, 325))
    b.append(line(220, 325, 220, 335)); b.append(mos(220, 335, "n", "C_3", "2W_o"))
    b.append(line(340, 325, 340, 335)); b.append(mos(340, 335, "n", "D_3", "2W_o"))
    b.append(line(100, 315, 100, 420)); b.append(line(220, 395, 220, 420)); b.append(line(340, 395, 340, 420))
    b.append(line(100, 420, 340, 420)); b.append(dot(220, 420))
    b.append(line(220, 420, 220, 428)); b.append(ground(220, 428))
    b.append(T(240, 462, "forma fattorizzata: 8 MOS, g_{B3} = 2", "tw", "middle"))
    return svg(480, 480, "".join(b), "Schema a transistor di y3 nella forma fattorizzata (8 MOS)")


# --------------------------------------------------------------------------
# Es. 2
# --------------------------------------------------------------------------
def fig_path2():
    b = []
    y, h = 55, 50
    items = [
        (10, 46, "X", "", None),
        (92, 100, "Inv 6×", "", "C_{in} = 6"),
        (252, 112, "y_2 · 2×  (D_2)", "g = 5/4", "C_{in} = 5/2"),
        (412, 112, "y_1 · 4×  (A_1)", "g = 7/4", "C_{in} = 7"),
        (572, 112, "y_3 · 3×  (B_3)", "g = 11/2", "C_{in} = 33/2"),
        (740, 150, "C_L = 20·C_{go}", "", None),
    ]
    for x, w, a, a2, c in items:
        cls = "bx gr" if a == "X" else "bx"
        b.append(rect(x, y, w, h, cls))
        if a2:
            b.append(T(x + w / 2, y + 22, a, "t tb", "middle")); b.append(T(x + w / 2, y + 40, a2, "tm", "middle"))
        else:
            b.append(T(x + w / 2, y + 30, a, "t tb", "middle"))
        if c:
            b.append(T(x + w / 2, y + h + 18, c, "ta", "middle"))
    for x1, x2 in [(56, 92), (192, 252), (364, 412), (524, 572), (684, 740)]:
        b.append(arrow(x1, y + 25, x2, y + 25))
    # punto 3: invertitore 3x sul nodo y1 -> y3
    b.append(dot(548, y + 25)); b.append(poly([(548, y + 25), (548, 165)], "ln dash amb"))
    b.append(rect(508, 165, 80, 36, "bx am")); b.append(T(548, 188, "Inv 3×", "t tb", "middle"))
    b.append(T(548, 222, "punto 3: carico in più 3·C_{go}", "tw", "middle"))
    # punto 4
    b.append(T(628, y + h + 40, "punto 4: forma fattorizzata", "tw", "middle"))
    b.append(T(628, y + h + 58, "g = 2,  C_{in} = 6", "tw", "middle"))
    return svg(920, 240, "".join(b), "Cammino X, inverter 6x, y2, y1, y3, carico CL")


def fig_bars2():
    stages = [("Inv 6×", 1.15, 1.15), ("y_2 (D_2)", 9.66, 9.66), ("y_1 (A_1)", 11.39, 4.14), ("y_3 (B_3)", 18.40, 18.40)]
    b = []
    x0, bw, scale = 120, 16, 18
    for i, (lab, v1, v2) in enumerate(stages):
        y = 14 + i * (2 * bw + 18)
        b.append(T(x0 - 10, y + 24, lab, "t", "end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{v1*scale:.1f}" height="{bw}" rx="3" class="bar"/>')
        b.append(T(x0 + v1 * scale + 8, y + 13, f"{v1:.1f} ps", "tm"))
        b.append(f'<rect x="{x0}" y="{y+bw+2}" width="{v2*scale:.1f}" height="{bw}" rx="3" class="bar hi"/>')
        b.append(T(x0 + v2 * scale + 8, y + bw + 15, f"{v2:.1f} ps", "tm"))
    yy = 14 + 4 * (2 * bw + 18) + 4
    b.append(T(x0, yy + 6, "Blu: caso base, somma 40.6 ps.   Arancione: y_3 fattorizzata, somma 33.4 ps  (−7.2 ps).", "ta tb"))
    return svg(640, yy + 22, "".join(b), "Ritardo di ciascuno stadio, caso base e y3 fattorizzata")


# --------------------------------------------------------------------------
# Es. 3
# --------------------------------------------------------------------------
def fig_net3():
    b = []
    b.append(rect(10, 120, 100, 50, "bx"))
    b.append(T(60, 142, "y_1  10×", "t tb", "middle")); b.append(T(60, 160, "R_{DR} = 1 kΩ", "tm", "middle"))
    b.append(line(110, 145, 270, 145, "ln acc thick")); b.append(T(190, 134, "L_1 = 80 µm", "ta", "middle"))
    b.append(dot(270, 145, 4))
    b.append(poly([(270, 145), (270, 70), (570, 70)], "ln acc thick")); b.append(T(420, 60, "L_2 = 150 µm", "ta", "middle"))
    b.append(poly([(270, 145), (270, 230), (570, 230)], "ln acc thick")); b.append(T(420, 250, "L_3 = 90 µm", "ta", "middle"))
    b.append(rect(570, 45, 160, 50, "bx"))
    b.append(T(650, 67, "A: y_2 6×  (D_2)", "t tb", "middle")); b.append(T(650, 85, "C_A = ?", "tm", "middle"))
    b.append(rect(570, 205, 160, 50, "bx"))
    b.append(T(650, 227, "B: y_3 2×  (A_3, fatt.)", "t tb", "middle")); b.append(T(650, 245, "C_B = ?", "tm", "middle"))
    b.append(T(285, 142, "giunto J", "tm"))
    b.append(T(10, 285, "r = 2 Ω/µm,   c = 0.2 fF/µm,   W = 50 nm,   C_{go} = 0.4 fF", "tm"))
    return svg(750, 300, "".join(b), "Rete ramificata: driver, filo L1, due rami L2 e L3")


def fig_pi3():
    b = []
    b.append('<circle cx="30" cy="100" r="14" class="bx"/>'); b.append(T(30, 104, "V_{in}", "t", "middle"))
    b.append(line(44, 100, 70, 100)); b.append(zig(70, 150, 100)); b.append(line(150, 100, 250, 100))
    b.append(T(110, 82, "R_{DR} = 1 kΩ", "ta", "middle"))
    b.append(dot(250, 100, 4)); b.append(T(238, 118, "X ≡ J ≡ B", "t tb", "end"))
    b.append(cap_down(215, 100, 140, 200)); b.append(T(205, 168, "C_X = 51 fF", "tm", "end"))
    b.append(poly([(250, 100), (250, 45), (300, 45)])); b.append(zig(300, 380, 45)); b.append(line(380, 45, 560, 45))
    b.append(T(340, 28, "R_2 = 300 Ω", "ta", "middle"))
    b.append(dot(560, 45, 4)); b.append(T(572, 40, "A", "t tb"))
    b.append(cap_down(560, 45, 110, 200)); b.append(T(572, 134, "18 fF", "tm"))
    b.append(T(10, 232, "R_1 = 160 Ω (16 %) e R_3 = 180 Ω (18 %) sono trascurate: driver, giunto J e ingresso B coincidono.", "tm"))
    return svg(640, 245, "".join(b), "Circuito equivalente a pi della rete ramificata")


def fig_plot3():
    f = lambda L: 0.69 * (0.2 * L * L + 206 * L + 39000) / 1000.0
    return plot(f, 0, 260, 20, 80, "lunghezza L₂ (µm)", "t_p,A (ps)",
                [(60.0, "vincolo t_p ≤ 60 ps", "amb")],
                [(195.6, 60.0, "196")],
                [(150, f(150), "L₂ = 150 µm: 51.3 ps", "l")],
                [0, 50, 100, 150, 200, 250], [20, 40, 51.3, 60, 80])


# --------------------------------------------------------------------------
# Es. 4
# --------------------------------------------------------------------------
ARR4 = [(110, 160), (280, 320), (440, 480), (590, 640)]


def fig_chain4():
    b = []
    y = 40
    b += blocks([
        (10, 100, "Inv 5×", "g = 1", "C_{in} = 5·C_{go}", "bx"),
        (160, 120, "NAND2  ?×", "g = 4/3", "C_{in} = ?", "bx am"),
        (320, 120, "NOR2  ?×", "g = 5/3", "C_{in} = ?", "bx am"),
        (480, 110, "Inv  ?×", "g = 1", "C_{in} = ?", "bx am"),
        (640, 130, "C_L", "", "= 576·C_{go}", "bx gr"),
    ], y)
    for (x1, x2) in ARR4:
        b.append(arrow(x1, y + 26, x2, y + 26))
        b.append(T((x1 + x2) / 2, y - 6, "h = ?", "tw", "middle"))
    b.append(T(10, 150, "Incognite: F, n, f_{opt}, le tre taglie e il ritardo.  t_{p0} = 2.76 ps.", "tm"))
    return svg(790, 170, "".join(b), "Catena invertitore 5x, NAND2, NOR2, invertitore, carico 576 Cgo")


def fig_chain4_sol():
    b = []

    def row(y, title, specs, hs, wire=False):
        b.append(T(10, y - 30, title, "ta tb"))
        b.extend(blocks(specs, y))
        for (x1, x2), lab in zip(ARR4, hs):
            b.append(arrow(x1, y + 26, x2, y + 26))
            b.append(T((x1 + x2) / 2, y - 6, lab, "tw", "middle"))
        if wire:
            xw = 460
            b.append(dot(xw, y + 26)); b.append(poly([(xw, y + 26), (xw, y + 62)], "ln dash amb"))
            b.append(line(xw - 10, y + 62, xw + 10, y + 62, "ln amb")); b.append(line(xw - 10, y + 69, xw + 10, y + 69, "ln amb"))
            b.append(line(xw, y + 69, xw, y + 78, "ln dash amb")); b.append(ground(xw, y + 78))
            b.append(T(xw + 14, y + 98, "C_w = 40", "tw"))

    row(60, "Punto 1 — caso libero: f = 4 in ogni stadio, T_p = 16·t_{p0} = 44.2 ps",
        [(10, 100, "Inv 5×", "f = 4", "C_{in} = 5", "bx"),
         (160, 120, "NAND2  15×", "f = 4", "C_{in} = 20", "bx"),
         (320, 120, "NOR2  36×", "f = 4", "C_{in} = 60", "bx"),
         (480, 110, "Inv  144×", "f = 4", "C_{in} = 144", "bx"),
         (640, 130, "C_L", "", "= 576", "bx gr")],
        ["h = 4", "h = 3", "h = 2.4", "h = 4"])
    row(190, "Punto 2 — inv finale bloccato a 100×: T_p = 16.39·t_{p0} = 45.2 ps",
        [(10, 100, "Inv 5×", "f ≈ 3.54", "C_{in} = 5", "bx"),
         (160, 120, "NAND2  ≈13.3×", "f ≈ 3.54", "C_{in} ≈ 17.7", "bx"),
         (320, 120, "NOR2  ≈28.2×", "f ≈ 3.54", "C_{in} ≈ 47.1", "bx"),
         (480, 110, "Inv  100×", "f = 5.76", "C_{in} = 100", "bx am"),
         (640, 130, "C_L", "", "= 576", "bx gr")],
        ["h ≈ 3.54", "h ≈ 2.66", "h ≈ 2.12", "h = 5.76"])
    row(320, "Punto 3 — filo C_w = 40·C_{go} fra NOR2 e inv, taglie ottime: 16.99·t_{p0} = 46.9 ps",
        [(10, 100, "Inv 5×", "f ≈ 4.47", "C_{in} = 5", "bx"),
         (160, 120, "NAND2  ≈16.8×", "f ≈ 4.47", "C_{in} ≈ 22.3", "bx"),
         (320, 120, "NOR2  ≈44.9×", "f ≈ 4.47", "C_{in} ≈ 74.9", "bx"),
         (480, 110, "Inv  ≈161×", "f ≈ 3.58", "C_{in} ≈ 161", "bx"),
         (640, 130, "C_L", "", "= 576", "bx gr")],
        ["h ≈ 4.47", "h ≈ 3.35", "h ≈ 2.68", "h ≈ 3.58"], wire=True)
    return svg(790, 450, "".join(b), "Dimensionamento: caso libero, inverter bloccato, filo")


def fig_bars4():
    data = [("caso libero (pt. 1)", 44.16, ""), ("inv bloccato 100× (pt. 2)", 45.23, ""),
            ("filo, taglie pt. 1 (pt. 3)", 47.23, ""), ("filo, taglie ottime (pt. 3)", 46.89, ""),
            ("+ NAND2 8× in ramo (pt. 4)", 44.98, "hi")]
    b = []
    x0, bw, scale = 220, 22, 9.5
    for i, (lab, v, c) in enumerate(data):
        y = 12 + i * (bw + 10)
        b.append(T(x0 - 10, y + 16, lab, "t", "end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{v*scale:.1f}" height="{bw}" rx="4" class="bar {c}"/>')
        b.append(T(x0 + v * scale + 8, y + 16, f"{v:.1f} ps", "tm"))
    b.append(T(x0, 12 + 5 * (bw + 10) + 8, "Differenze piccole rispetto al caso libero (2–7 %): il ritardo cresce con la radice quarta di F.", "ta tb"))
    return svg(720, 12 + 5 * (bw + 10) + 24, "".join(b), "Confronto dei ritardi dell'Es. 4")


# --------------------------------------------------------------------------
# Es. 5
# --------------------------------------------------------------------------
def fig_wire5():
    b = []
    y = 70
    b.append(rect(10, y, 110, 50, "bx")); b.append(T(65, y + 22, "Inv 16×", "t tb", "middle"))
    b.append(T(65, y + 40, "R_{DR} = 625 Ω", "tm", "middle"))
    b.append(rect(560, y, 110, 50, "bx")); b.append(T(615, y + 22, "Inv 16×", "t tb", "middle"))
    b.append(T(615, y + 40, "C_L = 6.4 fF", "tm", "middle"))
    b.append(line(120, y + 25, 560, y + 25, "ln acc thick"))
    b.append(T(340, y + 14, "filo L  (R_T = r·L,  C_T = c·L)", "ta", "middle"))
    b.append(T(340, y + 80, "ripetitori: Inv 16× uguali al driver", "tw", "middle"))
    b.append(T(10, y - 30, "r = 2 Ω/µm,  c = 0.2 fF/µm,  C_{go} = 0.4 fF   (punto 4: r' = 0.5 Ω/µm, c' = 0.25 fF/µm)", "tm"))
    return svg(750, 190, "".join(b), "Invertitore 16x, filo L, invertitore 16x")


def fig_plot_tau5():
    f = lambda K: 82.68 + 4 * K + 72 / K
    return plot(f, 1, 7, 112, 162, "numero di tratti K", "τ (ps)",
                [],
                [(4.2426, f(4.2426), "K*")],
                [(1, 158.68, "K = 1: 158.7", "r"), (2, 126.68, "126.7", "r"), (3, 118.68, "118.7", "r"),
                 (4, 116.68, "116.7", "l"), (5, 117.08, "117.1", "r")],
                [1, 2, 3, 4, 5, 6, 7], [115, 120, 130, 140, 150, 160])


def fig_plot5():
    f = lambda L: L * L / 20000.0
    return plot(f, 0, 700, 0, 26, "lunghezza del filo L (µm)", "a = ½·R_T·C_T / (R_{DR}·C_L)",
                [(2.0, "a = 2: 1 ripetitore", "mut"), (6.0, "a = 6: 2 ripetitori", "mut"),
                 (12.0, "a = 12: 3 ripetitori", "mut"), (20.0, "a = 20: 4 ripetitori", "mut")],
                [(200.0, 2.0, "200"), (346.4, 6.0, "346"), (489.9, 12.0, "490"), (632.5, 20.0, "632")],
                [(220, f(220), "220 µm: a = 2.4", "r"), (600, f(600), "600 µm: a = 18", "l")],
                [0, 100, 200, 300, 400, 500, 600, 700], [0, 2, 6, 12, 20])


# --------------------------------------------------------------------------
# Es. 6: registro sense-amplifier
# --------------------------------------------------------------------------
def fig_sa():
    b = []
    # stadi
    b.append(rect(120, 40, 190, 110, "bx"))
    b.append(T(215, 70, "Stadio 1", "t tb", "middle")); b.append(T(215, 92, "sense-amplifier", "t tb", "middle"))
    b.append(T(215, 114, "(due PMOS di precarica)", "tm", "middle")); b.append(T(215, 134, "non è un latch", "tw", "middle"))
    b.append(rect(440, 40, 190, 110, "bx am"))
    b.append(T(535, 70, "Stadio 2", "t tb", "middle")); b.append(T(535, 92, "latch SR a 2 NAND", "t tb", "middle"))
    b.append(T(535, 114, f"{ov('S')}, {ov('R')} attivi bassi", "tm", "middle")); b.append(T(535, 134, "memorizza", "tw", "middle"))
    # ingressi e uscite
    b.append(arrow(30, 75, 120, 75)); b.append(T(24, 79, "D", "t tb", "end"))
    b.append(arrow(30, 115, 120, 115)); b.append(T(24, 119, "clk", "t tb", "end"))
    b.append(arrow(310, 75, 440, 75)); b.append(T(375, 66, ov("S"), "t tb", "middle"))
    b.append(arrow(310, 115, 440, 115)); b.append(T(375, 106, ov("R"), "t tb", "middle"))
    b.append(arrow(630, 95, 720, 95)); b.append(T(726, 99, "Q", "t tb"))
    # fasi
    phases = [(40, "clk = 0 · precarica", f"{ov('S')} = {ov('R')} = 1", "il latch memorizza"),
              (285, "fronte 0 → 1 · valutazione (D = 1)", f"{ov('S')} → 0, {ov('R')} resta 1", "il latch scrive Q = 1"),
              (530, "dopo il fronte", f"l'NMOS di {ov('S')} si spegne", "D non conta più")]
    for x, a, a2, a3 in phases:
        b.append(rect(x, 190, 215, 78, "bx gr"))
        b.append(T(x + 107, 212, a, "t tb", "middle"))
        b.append(T(x + 107, 235, a2, "tm", "middle")); b.append(T(x + 107, 255, a3, "tm", "middle"))
    b.append(arrow(255, 229, 285, 229)); b.append(arrow(500, 229, 530, 229))
    return svg(790, 290, "".join(b), "Registro sense-amplifier: i due stadi e le tre fasi")


def wave(x0, y, steps, w_unit=1.0, h=24):
    """steps: lista (t, livello 0/1) ordinata; la forma d'onda parte dal primo punto."""
    pts = []
    prev = None
    for t, lv in steps:
        yy = y if lv else y + h
        if prev is not None:
            pts.append((x0 + t * w_unit, prev))
        pts.append((x0 + t * w_unit, yy))
        prev = yy
    return pts


def fig_timing():
    b = []
    x0, W = 90, 660
    rows = [("clk", 40), ("D", 100), ("S", 160), ("R", 220), ("Q", 280)]
    lab = {"S": ov("S"), "R": ov("R")}
    for name, y in rows:
        b.append(T(x0 - 12, y + 18, lab.get(name, name), "t tb", "end"))
        b.append(line(x0, y + 24, x0 + W, y + 24, "grid"))
    end = 600
    sig = {
        "clk": [(0, 0), (150, 1), (400, 0), (end, 0)],
        "D": [(0, 0), (100, 1), (260, 0), (330, 1), (end, 1)],
        "S": [(0, 1), (156, 0), (400, 1), (end, 1)],
        "R": [(0, 1), (end, 1)],
        "Q": [(0, 0), (172, 1), (end, 1)],
    }
    for name, y in rows:
        pts = wave(x0, y, sig[name])
        pts.append((x0 + end, pts[-1][1]))
        b.append(poly(pts, "ln acc thick"))
    # fronte e annotazioni
    b.append(line(x0 + 150, 30, x0 + 150, 310, "ln dash amb"))
    b.append(T(x0 + 150, 26, "fronte di salita", "tw", "middle"))
    b.append(T(x0 + 75, 332, f"precarica: {ov('S')} = {ov('R')} = 1", "ta", "middle"))
    b.append(T(x0 + 275, 332, f"valutazione: {ov('S')} cade, poi si blocca", "ta", "middle"))
    b.append(T(x0 + 500, 332, "precarica", "ta", "middle"))
    b.append(T(x0 + 265, 140, "D cambia dopo il fronte:", "tw", "start"))
    b.append(T(x0 + 265, 154, f"nessun effetto su {ov('S')}, {ov('R')}, Q", "tw", "start"))
    b.append(T(x0 + 182, 292, "Q = 1 (scritto dal latch)", "tm", "start"))
    return svg(790, 350, "".join(b), "Diagramma temporale del registro sense-amplifier con D = 1 al fronte")


FIGS = {
    "Y1": (fig_y1(), "y₁ (AOI31): pull-up in alto ($A_1$ in serie al parallelo $B_1\\parallel C_1\\parallel D_1$, tutti $6W_o$); pull-down in basso ($A_1$ da solo $W_o$ in parallelo alla serie $B_1,C_1,D_1$, $3W_o$)."),
    "Y2": (fig_y2(), "y₂ (OAI31): pull-up in alto ($A_2,B_2,C_2$ in serie, $9W_o$; $D_2$ in parallelo, $3W_o$); pull-down in basso ($A_2\\parallel B_2\\parallel C_2$ in serie a $D_2$, tutti $2W_o$)."),
    "Y3A": (fig_y3_espansa(), "y₃ come scritta: $B_3$ compare due volte, quindi due NMOS e due PMOS pilotati da $B_3$; ogni cammino del pull-up ha 3 PMOS in serie ($9W_o$)."),
    "Y3B": (fig_y3_fatt(), "y₃ fattorizzata: un solo NMOS e un solo PMOS per $B_3$. $B_3$ sta solo nel cammino $A_3B_3$ da 2 PMOS, quindi $6W_o$ e non $9W_o$."),
    "PATH2": (fig_path2(), "Il cammino con le capacità d'ingresso (in unità di $C_{go}$). In arancione le due modifiche dei punti 3 e 4."),
    "BARS2": (fig_bars2(), "Ritardo di ciascuno stadio nel caso base e con $y_3$ fattorizzata: cambia solo lo stadio $y_1$."),
    "NET3": (fig_net3(), "La rete: il driver pilota il filo $L_1$, che al giunto $J$ si divide nei rami $L_2$ (verso $A$) e $L_3$ (verso $B$)."),
    "PI3": (fig_pi3(), "Circuito equivalente con le sole resistenze non trascurate: $R_{DR}$ tra sorgente e il nodo $X$ (che comprende driver, $J$ e $B$) e $R_2$ tra $X$ e $A$."),
    "PLOT3": (fig_plot3(), "$t_{p,A}$ in funzione di $L_2$ (con $R_1,R_3$ trascurate): parabola che incontra il vincolo di 60 ps a circa 196 µm."),
    "CHAIN4": (fig_chain4(), "Il cammino dell'Es. 4 con le incognite."),
    "CHAIN4S": (fig_chain4_sol(), "Taglie ed effort nei tre casi: libero, invertitore finale bloccato, capacità di filo."),
    "BARS4": (fig_bars4(), "Confronto dei ritardi nei vari punti."),
    "WIRE5": (fig_wire5(), "Il filo da ripetere (ripetitori uguali al driver)."),
    "TAU5": (fig_plot_tau5(), "$\\tau(K)$ per $L=600\\ \\mu\\text{m}$: minimo piatto attorno a $K^*\\approx4.24$, quindi $K=4$ e $K=5$ quasi equivalenti."),
    "PLOT5": (fig_plot5(), "Il rapporto $a=\\tfrac12R_TC_T/(R_{DR}C_L)$ cresce con $L^2$: quando supera $K(K+1)$ conviene passare a $K+1$ tratti. Le soglie in lunghezza sono 200, 346, 490 e 632 µm."),
    "SA2": (fig_sa(), "I due stadi del registro e le tre fasi di funzionamento (caso $D=1$)."),
    "TIM6": (fig_timing(), "Diagramma temporale con $D=1$ al fronte: $\bar S$ cade subito dopo il fronte e poi si blocca, quindi la successiva commutazione di $D$ non ha effetto; $Q$ viene scritto una volta sola."),
}

TRACE_FIGS = {1: [], 2: ["PATH2"], 3: ["NET3"], 4: ["CHAIN4"], 5: ["WIRE5"], 6: []}  # Es. 6: le figure sono nella soluzione
SOL_FIGS = {
    1: {"$y_1": ["Y1"], "$y_2": ["Y2"], "$y_3": ["Y3A"], "Punto 4": ["Y3B"]},
    2: {"Punto 4": ["BARS2"]},
    3: {"Punto 3": ["PI3"], "Punto 6": ["PLOT3"]},
    4: {"Punto 3": ["CHAIN4S"], "Punto 4": ["BARS4"]},
    5: {"Punto 1": ["TAU5"], "Punto 3": ["PLOT5"]},
    6: {},
}

# le funzioni di g2 leggono g2.FIGS
g2.FIGS.clear()
g2.FIGS.update(FIGS)


class Conv3(g2.Conv):
    def link(self, m):
        inner = m.group(1)
        if inner == "pseudoesercizi-prima-prova-2":
            return '<a href="pseudoesercizi-prima-prova-2.html">serie 2</a>'
        return super().link(m)


def build():
    raw = MD.read_text(encoding="utf-8")
    raw = re.sub(r"\A---\n.*?\n---\n", "", raw, flags=re.S)
    raw = re.sub(r"\n_Aggiornato:.*\Z", "\n", raw, flags=re.S)
    parts = re.split(r"^# Parte 1 — Tracce\s*$", raw, flags=re.M)
    intro, rest = parts[0], parts[1]
    parts2 = re.split(r"^# Parte 2 — Soluzioni\s*$", rest, flags=re.M)
    tracce, soluzioni = parts2[0], parts2[1]

    conv = Conv3()
    ib = conv.blocks(intro)
    head_p = next(h for t, h in ib if t == "p")
    note = next(h for t, h in ib if t == "quote")
    skip = {head_p, note}
    card = "\n".join(h for t, h in ib if t not in ("h1", "quote") and h not in skip)

    def sections(text, prefix):
        pieces = re.split(rf"^## ({prefix}.*)$", text, flags=re.M)
        return [(pieces[k].strip(), pieces[k + 1]) for k in range(1, len(pieces), 2)]

    tr = sections(tracce, "Esercizio")
    so = sections(soluzioni, "Soluzione")

    body = []
    for n, ((tt, tb), (st, sb)) in enumerate(zip(tr, so), start=1):
        m = re.match(r"Esercizio \d+ — (.*?)(?: \(tipologia ([A-E])\))?$", tt)
        title, tip = m.group(1), m.group(2)
        badge = f'<span class="badge">Tipologia {tip}</span>' if tip else '<span class="badge">Teoria</span>'
        body.append(f'<h2 id="es{n}">Esercizio {n} — {title} {badge}</h2>')
        trace_html = g2.render_blocks(conv, conv.blocks(tb), figs_before_list=TRACE_FIGS[n])
        body.append(f'<div class="card">{trace_html}</div>')
        sol_html = g2.render_blocks(conv, conv.blocks(sb), figs_by_heading=SOL_FIGS[n])
        if n == 6:  # soluzione senza sottosezioni: figure in fondo
            sol_html += "\n" + g2.fig_html("SA2") + "\n" + g2.fig_html("TIM6")
        body.append(f'<details class="sol"><summary>Soluzione dell\'Esercizio {n}</summary>'
                    f'<div class="body">{sol_html}</div></details>')

    head = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pseudoesercizi prima prova, serie 3</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>{g1.CSS}</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <h1>Pseudoesercizi sul modello della prima prova intercorso — serie 3</h1>
  <p>Architettura dei Sistemi Integrati — LM Ingegneria Informatica, UNINA</p>
  <p>{head_p[3:-4]}</p>
</header>
<nav class="toc">
  <a href="#es1">Es. 1 · porte</a>
  <a href="#es2">Es. 2 · cammino</a>
  <a href="#es3">Es. 3 · Elmore</a>
  <a href="#es4">Es. 4 · ottimo</a>
  <a href="#es5">Es. 5 · ripetitori</a>
  <a href="#es6">Es. 6 · teoria</a>
  <button type="button" id="toggle" class="noprint">Apri tutte le soluzioni</button>
</nav>
<div class="note">{note}</div>
<div class="card">{card}</div>
"""
    html = head + "\n".join(body) + g1.TAIL
    html = conv.restore(html)
    html = html.replace("<code>output/registro-sense-amplifier.html</code>",
                        '<a href="registro-sense-amplifier.html">registro-sense-amplifier.html</a>')
    OUT.write_text(html, encoding="utf-8")
    print("scritto", OUT, len(html) // 1024, "KiB")


if __name__ == "__main__":
    build()
