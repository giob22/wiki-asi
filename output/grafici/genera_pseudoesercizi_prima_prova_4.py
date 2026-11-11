# -*- coding: utf-8 -*-
"""
Genera output/pseudoesercizi-prima-prova-4.html (file HTML autonomo, serie 4).

Il testo viene letto da wiki/esame/pseudoesercizi-prima-prova-4.md e convertito
con il mini convertitore Markdown -> HTML del generatore della serie 2.
Le figure sono SVG inline create qui sotto con le primitive della serie 1
(🧩 figure e dati inventati sul modello della prima prova intercorso).

Uso:  python genera_pseudoesercizi_prima_prova_4.py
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

ROOT = HERE.parents[1]
MD = ROOT / "wiki" / "esame" / "pseudoesercizi-prima-prova-4.md"
OUT = ROOT / "output" / "pseudoesercizi-prima-prova-4.html"


# --------------------------------------------------------------------------
# Es. 1: porte
# --------------------------------------------------------------------------
def fig_y1():
    """y1 = !((A+B)(C+D+E)): pull-up (A-B serie) || (C-D-E serie); pull-down (A||B) serie (C||D||E)."""
    b = []
    b.append(line(110, 15, 430, 15)); b.append(rails_label(106, 19, "V_{DD}", "end"))
    b.append(line(170, 15, 170, 30)); b.append(mos(170, 30, "p", "A_1", "4W_o")); b.append(mos(170, 90, "p", "B_1", "4W_o"))
    b.append(line(370, 15, 370, 30))
    b.append(mos(370, 30, "p", "C_1", "6W_o")); b.append(mos(370, 90, "p", "D_1", "6W_o")); b.append(mos(370, 150, "p", "E_1", "6W_o"))
    b.append(line(170, 150, 170, 225)); b.append(line(370, 210, 370, 225)); b.append(line(170, 225, 370, 225)); b.append(dot(270, 225))
    b.append(arrow(370, 225, 460, 225)); b.append(T(466, 229, "y_1", "t tb"))
    # pull-down: (A||B) in serie a (C||D||E)
    b.append(line(270, 225, 270, 240)); b.append(line(210, 240, 330, 240)); b.append(dot(270, 240))
    for x, g in ((210, "A_1"), (330, "B_1")):
        b.append(line(x, 240, x, 250)); b.append(mos(x, 250, "n", g, "2W_o")); b.append(line(x, 310, x, 320))
    b.append(line(210, 320, 330, 320)); b.append(dot(270, 320))
    b.append(line(270, 320, 270, 335)); b.append(line(150, 335, 390, 335)); b.append(dot(270, 335))
    for x, g in ((150, "C_1"), (270, "D_1"), (390, "E_1")):
        b.append(line(x, 335, x, 345)); b.append(mos(x, 345, "n", g, "2W_o")); b.append(line(x, 405, x, 415))
    b.append(line(150, 415, 390, 415)); b.append(dot(270, 415)); b.append(line(270, 415, 270, 423)); b.append(ground(270, 423))
    b.append(T(430, 110, "pull-up", "tm")); b.append(T(430, 300, "pull-down", "tm"))
    return svg(520, 450, "".join(b), "Schema a transistor di y1 = NOT((A1+B1)(C1+D1+E1)) con le larghezze")


def fig_y2():
    """y2 = !(A B + C): pull-up (A||B) serie C; pull-down (A-B serie) || C."""
    b = []
    b.append(line(140, 15, 380, 15)); b.append(rails_label(136, 19, "V_{DD}", "end"))
    b.append(line(260, 15, 260, 30)); b.append(line(180, 30, 340, 30)); b.append(dot(260, 30))
    for x, g in ((180, "A_2"), (340, "B_2")):
        b.append(line(x, 30, x, 40)); b.append(mos(x, 40, "p", g, "4W_o")); b.append(line(x, 100, x, 115))
    b.append(line(180, 115, 340, 115)); b.append(dot(260, 115))
    b.append(line(260, 115, 260, 125)); b.append(mos(260, 125, "p", "C_2", "4W_o")); b.append(line(260, 185, 260, 200)); b.append(dot(260, 200))
    b.append(line(180, 200, 340, 200)); b.append(arrow(340, 200, 440, 200)); b.append(T(446, 204, "y_2", "t tb"))
    b.append(line(180, 200, 180, 215)); b.append(mos(180, 215, "n", "A_2", "2W_o")); b.append(mos(180, 275, "n", "B_2", "2W_o"))
    b.append(line(340, 200, 340, 215)); b.append(mos(340, 215, "n", "C_2", "W_o"))
    b.append(line(180, 335, 180, 350)); b.append(line(340, 275, 340, 350)); b.append(line(180, 350, 340, 350)); b.append(dot(260, 350))
    b.append(line(260, 350, 260, 358)); b.append(ground(260, 358))
    b.append(T(400, 100, "pull-up", "tm")); b.append(T(400, 300, "pull-down", "tm"))
    return svg(500, 385, "".join(b), "Schema a transistor di y2 = NOT(A2 B2 + C2) con le larghezze")


def fig_y3_espansa():
    """y3 = !(A B + A C D): pull-up (A||B) serie (A||C||D); pull-down (A-B) || (A-C-D)."""
    b = []
    b.append(line(150, 15, 390, 15)); b.append(rails_label(146, 19, "V_{DD}", "end"))
    b.append(line(270, 15, 270, 28)); b.append(line(210, 28, 330, 28)); b.append(dot(270, 28))
    for x, g in ((210, "A_3"), (330, "B_3")):
        b.append(line(x, 28, x, 40)); b.append(mos(x, 40, "p", g, "4W_o")); b.append(line(x, 100, x, 115))
    b.append(line(210, 115, 330, 115)); b.append(dot(270, 115))
    b.append(line(270, 115, 270, 128)); b.append(line(150, 128, 390, 128)); b.append(dot(270, 128))
    for x, g in ((150, "A_3"), (270, "C_3"), (390, "D_3")):
        b.append(line(x, 128, x, 138)); b.append(mos(x, 138, "p", g, "4W_o")); b.append(line(x, 198, x, 213))
    b.append(line(150, 213, 390, 213)); b.append(dot(270, 213)); b.append(line(270, 213, 270, 228)); b.append(dot(270, 228))
    # pull-down
    b.append(line(190, 228, 350, 228)); b.append(arrow(350, 228, 450, 228)); b.append(T(456, 232, "y_3", "t tb"))
    b.append(line(190, 228, 190, 243)); b.append(mos(190, 243, "n", "A_3", "2W_o")); b.append(mos(190, 303, "n", "B_3", "2W_o"))
    b.append(line(350, 228, 350, 243)); b.append(mos(350, 243, "n", "A_3", "3W_o")); b.append(mos(350, 303, "n", "C_3", "3W_o")); b.append(mos(350, 363, "n", "D_3", "3W_o"))
    b.append(line(190, 363, 190, 438)); b.append(line(350, 423, 350, 438)); b.append(line(190, 438, 350, 438)); b.append(dot(270, 438))
    b.append(line(270, 438, 270, 446)); b.append(ground(270, 446))
    b.append(T(270, 488, "forma data: 10 MOS, A_3 compare 4 volte, g_{A3} = 13/3", "tw", "middle"))
    return svg(540, 500, "".join(b), "Schema a transistor di y3 nella forma espansa (10 MOS)")


def fig_y3_fatt():
    """y3 = !(A (B + C D)): pull-up A || (B serie (C||D)); pull-down A serie (B || (C-D))."""
    b = []
    b.append(line(150, 15, 400, 15)); b.append(rails_label(146, 19, "V_{DD}", "end"))
    b.append(line(170, 15, 170, 30)); b.append(mos(170, 30, "p", "A_3", "2W_o"))
    b.append(line(330, 15, 330, 30)); b.append(mos(330, 30, "p", "B_3", "4W_o")); b.append(line(330, 90, 330, 105))
    b.append(line(270, 105, 390, 105)); b.append(dot(330, 105))
    for x, g in ((270, "C_3"), (390, "D_3")):
        b.append(line(x, 105, x, 115)); b.append(mos(x, 115, "p", g, "4W_o")); b.append(line(x, 175, x, 190))
    b.append(line(270, 190, 390, 190)); b.append(dot(330, 190)); b.append(line(330, 190, 330, 205))
    b.append(line(170, 90, 170, 205)); b.append(line(170, 205, 330, 205)); b.append(dot(250, 205))
    b.append(arrow(330, 205, 440, 205)); b.append(T(446, 209, "y_3", "t tb"))
    b.append(line(250, 205, 250, 220)); b.append(mos(250, 220, "n", "A_3", "3W_o")); b.append(line(250, 280, 250, 295))
    b.append(line(190, 295, 370, 295)); b.append(dot(250, 295))
    b.append(line(190, 295, 190, 305)); b.append(mos(190, 305, "n", "B_3", "2W_o"))
    b.append(line(370, 295, 370, 305)); b.append(mos(370, 305, "n", "C_3", "3W_o")); b.append(mos(370, 365, "n", "D_3", "3W_o"))
    b.append(line(190, 365, 190, 440)); b.append(line(370, 425, 370, 440)); b.append(line(190, 440, 370, 440)); b.append(dot(280, 440))
    b.append(line(280, 440, 280, 448)); b.append(ground(280, 448))
    b.append(T(270, 490, "forma fattorizzata: 8 MOS, g_{A3} = 5/3", "tw", "middle"))
    return svg(520, 500, "".join(b), "Schema a transistor di y3 nella forma fattorizzata (8 MOS)")


# --------------------------------------------------------------------------
# Es. 2: cammino
# --------------------------------------------------------------------------
def fig_path2():
    b = []
    y, h = 55, 50
    items = [
        (10, 46, "X", "", None),
        (92, 100, "Inv 8×", "", "C_{in} = 8"),
        (252, 112, "y_2 · 3×  (C_2)", "g = 5/3", "C_{in} = 5"),
        (412, 112, "y_1 · 2×  (A_1)", "g = 2", "C_{in} = 4"),
        (572, 112, "y_3 · 4×  (C_3)", "g = 7/3", "C_{in} = 28/3"),
        (740, 150, "C_L = 30·C_{go}", "", None),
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
    # (a) invertitore 2x sul nodo y2 -> y1
    b.append(dot(388, y + 25)); b.append(poly([(388, y + 25), (388, 165)], "ln dash amb"))
    b.append(rect(348, 165, 80, 36, "bx am")); b.append(T(388, 188, "Inv 2×", "t tb", "middle"))
    b.append(T(388, 222, "punto 4a: + 2·C_{go}", "tw", "middle"))
    # (b) filo fra y1 e y3
    b.append(dot(548, y + 25)); b.append(poly([(548, y + 25), (548, 150)], "ln dash amb"))
    b.append(line(538, 150, 558, 150, "ln amb")); b.append(line(538, 157, 558, 157, "ln amb"))
    b.append(line(548, 157, 548, 166, "ln dash amb")); b.append(ground(548, 166))
    b.append(T(548, 205, "punto 4b: filo 3 fF = 10·C_{go}", "tw", "middle"))
    return svg(920, 240, "".join(b), "Cammino X, inverter 8x, y2, y1, y3, carico CL")


def fig_plot2():
    f = lambda x: 2 * x / 3 + 28 / (3 * x)
    return plot(f, 1, 8, 4.5, 8, "taglia di y₁ (×)", "f(y₂) + f(y₁)  (in t_{p0})",
                [], [(3.742, f(3.742), "x = 3.74")],
                [(2, f(2), "x = 2: 6.00", "r"), (6, f(6), "x = 6: 5.78", "l")],
                [1, 2, 3, 4, 5, 6, 7, 8], [4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8])


def fig_bars2():
    data = [("caso base", 29.24, ""), ("(a) inv 2× su y₂", 30.63, ""), ("(b) filo 3 fF su y₁", 39.59, "hi"), ("(a) + (b)", 40.97, "hi")]
    b = []
    x0, bw, scale = 200, 24, 10
    for i, (lab, v, c) in enumerate(data):
        y = 12 + i * (bw + 10)
        b.append(T(x0 - 10, y + 17, lab, "t", "end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{v*scale:.1f}" height="{bw}" rx="4" class="bar {c}"/>')
        b.append(T(x0 + v * scale + 8, y + 17, f"{v:.1f} ps", "tm"))
    b.append(T(x0, 12 + 4 * (bw + 10) + 8, "Il filo da 10 C_{go} pesa molto più dell'invertitore 2× perché cade su uno stadio con C_{in} piccolo (4 C_{go}).", "ta tb"))
    return svg(840, 12 + 4 * (bw + 10) + 24, "".join(b), "Ritardo del cammino nei vari casi")


# --------------------------------------------------------------------------
# Es. 3: rete
# --------------------------------------------------------------------------
def fig_net3():
    b = []
    b.append(rect(10, 120, 100, 50, "bx"))
    b.append(T(60, 142, "y_1  8×", "t tb", "middle")); b.append(T(60, 160, "R_{DR} = 1.25 kΩ", "tm", "middle"))
    b.append(line(110, 145, 270, 145, "ln acc thick")); b.append(T(190, 134, "L_1 = 60 µm", "ta", "middle"))
    b.append(dot(270, 145, 4))
    b.append(poly([(270, 145), (270, 70), (570, 70)], "ln acc thick")); b.append(T(420, 60, "L_2 = 180 µm", "ta", "middle"))
    b.append(poly([(270, 145), (270, 230), (570, 230)], "ln acc thick")); b.append(T(420, 250, "L_3 = 50 µm", "ta", "middle"))
    b.append(rect(570, 45, 170, 50, "bx"))
    b.append(T(655, 67, "A: y_3 3×  (C_3)", "t tb", "middle")); b.append(T(655, 85, "C_A = ?", "tm", "middle"))
    b.append(rect(570, 205, 170, 50, "bx"))
    b.append(T(655, 227, "B: Inv 2×", "t tb", "middle")); b.append(T(655, 245, "C_B = ?", "tm", "middle"))
    b.append(T(285, 142, "giunto J", "tm"))
    b.append(T(10, 285, "r = 2 Ω/µm,   c = 0.2 fF/µm,   W = 50 nm,   C_{go} = 0.3 fF", "tm"))
    return svg(760, 300, "".join(b), "Rete ramificata: driver, filo L1, due rami L2 e L3")


def fig_pi3():
    b = []
    b.append('<circle cx="30" cy="100" r="14" class="bx"/>'); b.append(T(30, 104, "V_{in}", "t", "middle"))
    b.append(line(44, 100, 70, 100)); b.append(zig(70, 150, 100)); b.append(line(150, 100, 250, 100))
    b.append(T(110, 82, "R_{DR} = 1.25 kΩ", "ta", "middle"))
    b.append(dot(250, 100, 4)); b.append(T(238, 118, "X ≡ J ≡ B", "t tb", "end"))
    b.append(cap_down(215, 100, 140, 200)); b.append(T(205, 168, "C_X = 40.6 fF", "tm", "end"))
    b.append(poly([(250, 100), (250, 45), (300, 45)])); b.append(zig(300, 380, 45)); b.append(line(380, 45, 560, 45))
    b.append(T(340, 28, "R_2 = 360 Ω", "ta", "middle"))
    b.append(dot(560, 45, 4)); b.append(T(572, 40, "A", "t tb"))
    b.append(cap_down(560, 45, 110, 200)); b.append(T(572, 134, "20.1 fF", "tm"))
    b.append(T(10, 232, "R_1 = 120 Ω (9.6 %) e R_3 = 100 Ω (8 %) sono trascurate: driver, giunto J e ingresso B coincidono.", "tm"))
    return svg(640, 245, "".join(b), "Circuito equivalente a pi della rete ramificata")


def fig_plot3():
    f = lambda L: 0.69 * (0.2 * L * L + 254.2 * L + 30875) / 1000.0
    return plot(f, 0, 260, 20, 90, "lunghezza L₂ (µm)", "t_p,A (ps)",
                [(60.0, "vincolo t_p ≤ 60 ps", "amb")],
                [(191.7, 60.0, "192")],
                [(180, f(180), "L₂ = 180 µm: 57.3 ps", "l")],
                [0, 50, 100, 150, 200, 250], [20, 40, 60, 80])


# --------------------------------------------------------------------------
# Es. 4: ottimo
# --------------------------------------------------------------------------
ARR4 = [(110, 160), (280, 320), (440, 480), (590, 640)]


def fig_chain4():
    b = []
    y = 40
    b += blocks([
        (10, 100, "Inv 4×", "g = 1", "C_{in} = 4·C_{go}", "bx"),
        (160, 120, "NAND3  ?×", "g = 5/3", "C_{in} = ?", "bx am"),
        (320, 120, "NOR2  ?×", "g = 5/3", "C_{in} = ?", "bx am"),
        (480, 110, "Inv  ?×", "g = 1", "C_{in} = ?", "bx am"),
        (640, 130, "C_L", "", "= 900·C_{go}", "bx gr"),
    ], y)
    for (x1, x2) in ARR4:
        b.append(arrow(x1, y + 26, x2, y + 26))
        b.append(T((x1 + x2) / 2, y - 6, "h = ?", "tw", "middle"))
    b.append(T(10, 150, "Incognite: F, n, f_{opt}, le tre taglie e il ritardo.  t_{p0} = 2.07 ps.", "tm"))
    return svg(790, 170, "".join(b), "Catena invertitore 4x, NAND3, NOR2, invertitore, carico 900 Cgo")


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
            b.append(T(xw + 14, y + 98, "C_w = 30", "tw"))

    row(60, "Punto 1 — caso libero: f = 5 in ogni stadio, T_p = 20·t_{p0} = 41.4 ps",
        [(10, 100, "Inv 4×", "f = 5", "C_{in} = 4", "bx"),
         (160, 120, "NAND3  12×", "f = 5", "C_{in} = 20", "bx"),
         (320, 120, "NOR2  36×", "f = 5", "C_{in} = 60", "bx"),
         (480, 110, "Inv  180×", "f = 5", "C_{in} = 180", "bx"),
         (640, 130, "C_L", "", "= 900", "bx gr")],
        ["h = 5", "h = 3", "h = 3", "h = 5"])
    row(190, "Punto 2 — NOR2 bloccata a 24×: T_p = 20.41·t_{p0} = 42.3 ps",
        [(10, 100, "Inv 4×", "f ≈ 4.08", "C_{in} = 4", "bx"),
         (160, 120, "NAND3  ≈9.8×", "f ≈ 4.08", "C_{in} ≈ 16.3", "bx"),
         (320, 120, "NOR2  24×", "f ≈ 6.12", "C_{in} = 40", "bx am"),
         (480, 110, "Inv  ≈147×", "f ≈ 6.12", "C_{in} ≈ 147", "bx"),
         (640, 130, "C_L", "", "= 900", "bx gr")],
        ["h ≈ 4.08", "h ≈ 2.45", "h ≈ 3.67", "h ≈ 6.12"])
    row(320, "Punto 4 — filo C_w = 30·C_{go} fra NOR2 e inv, taglie ottime: 20.77·t_{p0} = 43.0 ps",
        [(10, 100, "Inv 4×", "f ≈ 5.37", "C_{in} = 4", "bx"),
         (160, 120, "NAND3  ≈12.9×", "f ≈ 5.37", "C_{in} ≈ 21.5", "bx"),
         (320, 120, "NOR2  ≈41.6×", "f ≈ 5.37", "C_{in} ≈ 69.3", "bx"),
         (480, 110, "Inv  ≈193×", "f ≈ 4.65", "C_{in} ≈ 193", "bx"),
         (640, 130, "C_L", "", "= 900", "bx gr")],
        ["h ≈ 5.37", "h ≈ 3.22", "h ≈ 3.22", "h ≈ 4.65"], wire=True)
    return svg(790, 450, "".join(b), "Dimensionamento: caso libero, NOR2 bloccata, filo")


def fig_bars4():
    data = [("caso libero (pt. 1)", 41.40, ""), ("NOR2 bloccata 24× (pt. 2)", 42.25, ""),
            ("+ inv 6× su NAND3 (pt. 3)", 42.44, "hi"), ("filo, taglie pt. 1 (pt. 4)", 43.12, ""),
            ("filo, taglie ottime (pt. 4)", 43.00, "")]
    b = []
    x0, bw, scale = 220, 22, 9.5
    for i, (lab, v, c) in enumerate(data):
        y = 12 + i * (bw + 10)
        b.append(T(x0 - 10, y + 16, lab, "t", "end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{v*scale:.1f}" height="{bw}" rx="4" class="bar {c}"/>')
        b.append(T(x0 + v * scale + 8, y + 16, f"{v:.1f} ps", "tm"))
    b.append(T(x0, 12 + 5 * (bw + 10) + 8, "Tutte le varianti costano 1–4 % rispetto al caso libero: il ritardo cresce come F^(1/4).", "ta tb"))
    return svg(720, 12 + 5 * (bw + 10) + 24, "".join(b), "Confronto dei ritardi dell'Es. 4")


# --------------------------------------------------------------------------
# Es. 5: ripetitori
# --------------------------------------------------------------------------
def fig_wire5():
    b = []
    y = 70
    b.append(rect(10, y, 110, 50, "bx")); b.append(T(65, y + 22, "Inv 10×", "t tb", "middle"))
    b.append(T(65, y + 40, "R_{DR} = 1 kΩ", "tm", "middle"))
    b.append(rect(560, y, 110, 50, "bx")); b.append(T(615, y + 22, "Inv 10×", "t tb", "middle"))
    b.append(T(615, y + 40, "C_L = 3 fF", "tm", "middle"))
    b.append(line(120, y + 25, 560, y + 25, "ln acc thick"))
    b.append(T(340, y + 14, "filo L  (R_T = r·L,  C_T = c·L)", "ta", "middle"))
    # diramazione (punto 3)
    b.append(dot(560, y + 25)); b.append(poly([(560, y + 25), (560, y + 100)], "ln dash amb"))
    b.append(rect(520, y + 100, 80, 34, "bx am")); b.append(T(560, y + 122, "Inv 1×", "t tb", "middle"))
    b.append(T(560, y + 156, "punto 3: 10 µm + inv 1×", "tw", "middle"))
    b.append(T(340, y + 80, "ripetitori: Inv 10× uguali al driver", "tw", "middle"))
    b.append(T(10, y - 30, "r = 2.5 Ω/µm,  c = 0.2 fF/µm,  C_{go} = 0.3 fF  →  R_{DR}C_L = 3 ps", "tm"))
    return svg(750, 250, "".join(b), "Invertitore 10x, filo L, invertitore 10x, diramazione")


def fig_tau5():
    f = lambda K: 103.75 + 3 * K + 62.5 / K
    return plot(f, 1, 7, 126, 174, "numero di tratti K", "τ (ps)",
                [],
                [(4.564, f(4.564), "K*")],
                [(1, 169.25, "K = 1: 169.3", "r"), (2, 141.0, "141.0", "r"), (3, 133.58, "133.6", "r"),
                 (4, 131.38, "131.4", "l"), (5, 131.25, "131.3", "r")],
                [1, 2, 3, 4, 5, 6, 7], [130, 140, 150, 160, 170])


def fig_plot5():
    f = lambda L: L * L / 12000.0
    return plot(f, 0, 600, 0, 30, "lunghezza del filo L (µm)", "a = ½·R_T·C_T / (R_{DR}·C_L)",
                [(2.0, "a = 2: 1 ripetitore", "mut"), (6.0, "a = 6: 2 ripetitori", "mut"),
                 (12.0, "a = 12: 3 ripetitori", "mut"), (20.0, "a = 20: 4 ripetitori", "mut")],
                [(154.9, 2.0, "155"), (268.3, 6.0, "268"), (379.5, 12.0, "379"), (489.9, 20.0, "490")],
                [(500, f(500), "500 µm: a = 20.8", "l")],
                [0, 100, 200, 300, 400, 500, 600], [0, 2, 6, 12, 20, 30])


# --------------------------------------------------------------------------
FIGS = {
    "Y1": (fig_y1(), "y₁ (OAI32): pull-up in alto ($A_1,B_1$ in serie a $4W_o$ in parallelo a $C_1,D_1,E_1$ in serie a $6W_o$); pull-down in basso ($A_1\\parallel B_1$ in serie a $C_1\\parallel D_1\\parallel E_1$, tutti $2W_o$)."),
    "Y2": (fig_y2(), "y₂ (AOI21): pull-up ($A_2\\parallel B_2$ in serie a $C_2$, tutti $4W_o$); pull-down ($A_2,B_2$ in serie, $2W_o$, in parallelo a $C_2$, $W_o$)."),
    "Y3A": (fig_y3_espansa(), "y₃ come scritta: $A_3$ compare due volte, quindi due NMOS e due PMOS pilotati da $A_3$ (10 MOS in tutto, $g_{A_3}=13/3$)."),
    "Y3B": (fig_y3_fatt(), "y₃ fattorizzata: $A_3$ pilota un solo NMOS ($3W_o$) e un solo PMOS ($2W_o$); 8 MOS, $g_{A_3}=5/3$."),
    "PATH2": (fig_path2(), "Il cammino con le capacità d'ingresso (in unità di $C_{go}$). In arancione le due modifiche del punto 4."),
    "PLOT2": (fig_plot2(), "Somma degli effort di $y_2$ e $y_1$ in funzione della taglia di $y_1$: minimo a $x=\\sqrt{14}=3.74$, dove i due termini sono uguali."),
    "BARS2": (fig_bars2(), "Ritardo del cammino con l'invertitore 2× (a), il filo (b) e entrambi."),
    "NET3": (fig_net3(), "La rete: il driver pilota il filo $L_1$, che al giunto $J$ si divide nei rami $L_2$ (verso $A$) e $L_3$ (verso $B$)."),
    "PI3": (fig_pi3(), "Circuito equivalente con le sole resistenze non trascurate: $R_{DR}$ tra sorgente e nodo $X$ (driver, $J$ e $B$) e $R_2$ tra $X$ e $A$."),
    "PLOT3": (fig_plot3(), "$t_{p,A}$ in funzione di $L_2$ (con $R_1,R_3$ trascurate): parabola che incontra il vincolo di 60 ps a circa 192 µm."),
    "CHAIN4": (fig_chain4(), "Il cammino dell'Es. 4 con le incognite."),
    "CHAIN4S": (fig_chain4_sol(), "Taglie ed effort nei tre casi: libero, NOR2 bloccata, capacità di filo."),
    "BARS4": (fig_bars4(), "Confronto dei ritardi nei vari punti."),
    "WIRE5": (fig_wire5(), "Il filo da ripetere (ripetitori uguali al driver) e la diramazione del punto 3."),
    "TAU5": (fig_tau5(), "$\\tau(K)$ per $L=500\\ \\mu\\text{m}$: minimo piatto vicino a $K^*=4.56$, quindi $K=5$ (4 ripetitori)."),
    "PLOT5": (fig_plot5(), "Il rapporto $a=\\tfrac12R_TC_T/(R_{DR}C_L)$ cresce con $L^2$: quando supera $K(K+1)$ conviene passare a $K+1$ tratti. Soglie in lunghezza: 155, 268, 379 e 490 µm."),
}

TRACE_FIGS = {1: [], 2: ["PATH2"], 3: ["NET3"], 4: ["CHAIN4"], 5: ["WIRE5"], 6: [], 7: [], 8: []}
SOL_FIGS = {
    1: {"$y_1": ["Y1"], "$y_2": ["Y2"], "$y_3": ["Y3A"], "Punto 3": ["Y3B"]},
    2: {"Punto 3": ["PLOT2"], "Punto 4": ["BARS2"]},
    3: {"Punto 3": ["PI3"], "Punto 6": ["PLOT3"]},
    4: {"Punto 4": ["CHAIN4S"], "Punto 5": ["BARS4"]},
    5: {"Punto 1": ["TAU5"], "Punto 2": ["PLOT5"]},
    6: {}, 7: {}, 8: {},
}

g2.FIGS.clear()
g2.FIGS.update(FIGS)


class Conv4(g2.Conv):
    def link(self, m):
        inner = m.group(1)
        series = {"pseudoesercizi-prima-prova": "serie 1", "pseudoesercizi-prima-prova-2": "serie 2",
                  "pseudoesercizi-prima-prova-3": "serie 3"}
        if inner in series:
            return f'<a href="{inner}.html">{series[inner]}</a>'
        if inner == "prima-prova-intercorso":
            return "prima prova intercorso"
        return super().link(m)


def build():
    raw = MD.read_text(encoding="utf-8")
    raw = re.sub(r"\A---\n.*?\n---\n", "", raw, flags=re.S)
    raw = re.sub(r"\n_Aggiornato:.*\Z", "\n", raw, flags=re.S)
    parts = re.split(r"^# Parte 1 — Tracce\s*$", raw, flags=re.M)
    intro, rest = parts[0], parts[1]
    parts2 = re.split(r"^# Parte 2 — Soluzioni\s*$", rest, flags=re.M)
    tracce, soluzioni = parts2[0], parts2[1]
    sol_main, ricordare = re.split(r"^## Cosa ricordare\s*$", soluzioni, flags=re.M)

    conv = Conv4()
    ib = conv.blocks(intro)
    head_p = next(h for t, h in ib if t == "p")
    note = next(h for t, h in ib if t == "quote")
    skip = {head_p, note}
    card = "\n".join(h for t, h in ib if t not in ("h1", "quote") and h not in skip)

    def sections(text, prefix):
        pieces = re.split(rf"^## ({prefix}.*)$", text, flags=re.M)
        return [(pieces[k].strip(), pieces[k + 1]) for k in range(1, len(pieces), 2)]

    tr = sections(tracce, "Esercizio")
    so = sections(sol_main, "Soluzione")
    assert len(tr) == len(so) == 8, (len(tr), len(so))

    body = []
    for n, ((tt, tb), (st, sb)) in enumerate(zip(tr, so), start=1):
        m = re.match(r"Esercizio \d+ — (.*?)(?: \(tipologia ([A-E])\))?$", tt)
        title, tip = m.group(1), m.group(2)
        badge = f'<span class="badge">Tipologia {tip}</span>' if tip else '<span class="badge">Teoria</span>'
        body.append(f'<h2 id="es{n}">Esercizio {n} — {title} {badge}</h2>')
        trace_html = g2.render_blocks(conv, conv.blocks(tb), figs_before_list=TRACE_FIGS[n])
        body.append(f'<div class="card">{trace_html}</div>')
        sol_html = g2.render_blocks(conv, conv.blocks(sb), figs_by_heading=SOL_FIGS[n])
        body.append(f'<details class="sol"><summary>Soluzione dell\'Esercizio {n}</summary>'
                    f'<div class="body">{sol_html}</div></details>')

    ric = "\n".join(h for t, h in conv.blocks(ricordare))
    body.append(f'<div class="card"><h3 style="margin-top:0">Cosa ricordare</h3>{ric}</div>')

    head = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pseudoesercizi prima prova, serie 4</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>{g1.CSS}</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <h1>Pseudoesercizi sul modello della prima prova intercorso — serie 4</h1>
  <p>Architettura dei Sistemi Integrati — LM Ingegneria Informatica, UNINA</p>
  <p>{head_p[3:-4]}</p>
</header>
<nav class="toc">
  <a href="#es1">Es. 1 · porte</a>
  <a href="#es2">Es. 2 · cammino</a>
  <a href="#es3">Es. 3 · Elmore</a>
  <a href="#es4">Es. 4 · ottimo</a>
  <a href="#es5">Es. 5 · ripetitori</a>
  <a href="#es6">Es. 6 · teoria effort</a>
  <a href="#es7">Es. 7 · teoria fili</a>
  <a href="#es8">Es. 8 · teoria registri</a>
  <button type="button" id="toggle" class="noprint">Apri tutte le soluzioni</button>
</nav>
<div class="note">{note}</div>
<div class="card">{card}</div>
"""
    html = head + "\n".join(body) + g1.TAIL
    html = conv.restore(html)
    OUT.write_text(html, encoding="utf-8")
    print("scritto", OUT, len(html) // 1024, "KiB")


if __name__ == "__main__":
    build()
