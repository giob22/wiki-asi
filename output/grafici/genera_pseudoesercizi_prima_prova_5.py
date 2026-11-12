# -*- coding: utf-8 -*-
"""
Genera output/pseudoesercizi-prima-prova-5.html (file HTML autonomo, serie 5).

Il testo viene letto da wiki/esame/pseudoesercizi-prima-prova-5.md e convertito
con il mini convertitore Markdown -> HTML del generatore della serie 2.
Le figure sono SVG inline create qui sotto con le primitive della serie 1
(🧩 figure e dati inventati sul modello della prima prova intercorso).

Uso:  python genera_pseudoesercizi_prima_prova_5.py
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
MD = ROOT / "wiki" / "esame" / "pseudoesercizi-prima-prova-5.md"
OUT = ROOT / "output" / "pseudoesercizi-prima-prova-5.html"


# --------------------------------------------------------------------------
# Es. 1: porte
# --------------------------------------------------------------------------
def fig_y1():
    """y1 = !(A B + C D + E): pull-up (A||B)-(C||D)-E in serie; pull-down (A-B)||(C-D)||E."""
    b = []
    b.append(line(90, 15, 410, 15)); b.append(rails_label(86, 19, "V_{DD}", "end"))
    b.append(line(250, 15, 250, 28)); b.append(line(170, 28, 330, 28)); b.append(dot(250, 28))
    for x, g in ((170, "A_1"), (330, "B_1")):
        b.append(line(x, 28, x, 40)); b.append(mos(x, 40, "p", g, "6W_o")); b.append(line(x, 100, x, 115))
    b.append(line(170, 115, 330, 115)); b.append(dot(250, 115)); b.append(line(250, 115, 250, 128))
    b.append(line(170, 128, 330, 128)); b.append(dot(250, 128))
    for x, g in ((170, "C_1"), (330, "D_1")):
        b.append(line(x, 128, x, 138)); b.append(mos(x, 138, "p", g, "6W_o")); b.append(line(x, 198, x, 213))
    b.append(line(170, 213, 330, 213)); b.append(dot(250, 213)); b.append(line(250, 213, 250, 228))
    b.append(mos(250, 228, "p", "E_1", "6W_o")); b.append(line(250, 288, 250, 303))
    # nodo di uscita e pull-down
    b.append(line(150, 303, 450, 303)); b.append(dot(250, 303)); b.append(dot(300, 303))
    b.append(arrow(450, 303, 530, 303)); b.append(T(536, 307, "y_1", "t tb"))
    for x, g1_, g2_ in ((150, "A_1", "B_1"), (300, "C_1", "D_1")):
        b.append(line(x, 303, x, 318)); b.append(mos(x, 318, "n", g1_, "2W_o"))
        b.append(line(x, 378, x, 393)); b.append(mos(x, 393, "n", g2_, "2W_o")); b.append(line(x, 453, x, 468))
    b.append(line(450, 303, 450, 318)); b.append(mos(450, 318, "n", "E_1", "W_o")); b.append(line(450, 378, 450, 468))
    b.append(line(150, 468, 450, 468)); b.append(dot(300, 468)); b.append(line(300, 468, 300, 476)); b.append(ground(300, 476))
    b.append(T(420, 110, "pull-up", "tm")); b.append(T(520, 360, "pull-down", "tm"))
    return svg(600, 515, "".join(b), "Schema a transistor di y1 = NOT(A1B1 + C1D1 + E1) con le larghezze")


def fig_y2():
    """y2 = !((A+B)(C+D)E): pull-up (A-B)||(C-D)||E; pull-down (A||B)-(C||D)-E in serie."""
    b = []
    b.append(line(90, 15, 510, 15)); b.append(rails_label(86, 19, "V_{DD}", "end"))
    for x in (150, 300, 450):
        b.append(line(x, 15, x, 30))
    b.append(mos(150, 30, "p", "A_2", "4W_o")); b.append(line(150, 90, 150, 105)); b.append(mos(150, 105, "p", "B_2", "4W_o"))
    b.append(line(150, 165, 150, 180))
    b.append(mos(300, 30, "p", "C_2", "4W_o")); b.append(line(300, 90, 300, 105)); b.append(mos(300, 105, "p", "D_2", "4W_o"))
    b.append(line(300, 165, 300, 180))
    b.append(mos(450, 30, "p", "E_2", "2W_o")); b.append(line(450, 90, 450, 180))
    b.append(line(150, 180, 450, 180)); b.append(dot(300, 180)); b.append(dot(450, 180))
    b.append(arrow(450, 180, 530, 180)); b.append(T(536, 184, "y_2", "t tb"))
    # pull-down
    b.append(line(300, 180, 300, 195)); b.append(line(220, 195, 380, 195)); b.append(dot(300, 195))
    for x, g in ((220, "A_2"), (380, "B_2")):
        b.append(line(x, 195, x, 205)); b.append(mos(x, 205, "n", g, "3W_o")); b.append(line(x, 265, x, 280))
    b.append(line(220, 280, 380, 280)); b.append(dot(300, 280)); b.append(line(300, 280, 300, 293))
    b.append(line(220, 293, 380, 293)); b.append(dot(300, 293))
    for x, g in ((220, "C_2"), (380, "D_2")):
        b.append(line(x, 293, x, 303)); b.append(mos(x, 303, "n", g, "3W_o")); b.append(line(x, 363, x, 378))
    b.append(line(220, 378, 380, 378)); b.append(dot(300, 378)); b.append(line(300, 378, 300, 391))
    b.append(mos(300, 391, "n", "E_2", "3W_o")); b.append(line(300, 451, 300, 466)); b.append(ground(300, 466))
    b.append(T(500, 110, "pull-up", "tm")); b.append(T(480, 330, "pull-down", "tm"))
    return svg(600, 500, "".join(b), "Schema a transistor di y2 = NOT((A2+B2)(C2+D2)E2) con le larghezze")


# --------------------------------------------------------------------------
# Es. 2: cammino
# --------------------------------------------------------------------------
def fig_path2():
    b = []
    y, h = 55, 50
    items = [
        (10, 46, "X", "", None),
        (92, 100, "Inv 6×", "", "C_{in} = 6"),
        (252, 112, "y_1 · 3×  (E_1)", "g = 7/3", "C_{in} = 7"),
        (412, 112, "y_2 · 2×  (A_2)", "g = 7/3", "C_{in} = 14/3"),
        (572, 112, "y_3 · 4×  (C_3)", "g = 2", "C_{in} = 8"),
        (740, 150, "C_L = 40·C_{go}", "", None),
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
    b.append(dot(388, y + 25)); b.append(poly([(388, y + 25), (388, 165)], "ln dash amb"))
    b.append(rect(348, 165, 80, 36, "bx am")); b.append(T(388, 188, "Inv 3×", "t tb", "middle"))
    b.append(T(388, 222, "punto 4a: + 3·C_{go}", "tw", "middle"))
    b.append(dot(548, y + 25)); b.append(poly([(548, y + 25), (548, 150)], "ln dash amb"))
    b.append(line(538, 150, 558, 150, "ln amb")); b.append(line(538, 157, 558, 157, "ln amb"))
    b.append(line(548, 157, 548, 166, "ln dash amb")); b.append(ground(548, 166))
    b.append(T(548, 205, "punto 4b: filo 4.5 fF = 15·C_{go}", "tw", "middle"))
    return svg(920, 240, "".join(b), "Cammino X, inverter 6x, y1, y2, y3, carico CL")


def fig_plot2():
    f = lambda x: 7 * x / 9 + 8 / x
    return plot(f, 1, 8, 4.5, 8, "taglia di y₂ (×)", "f(y₁) + f(y₂)  (in t_{p0})",
                [], [(3.207, f(3.207), "x = 3.21")],
                [(2, f(2), "x = 2: 5.56", "r"), (6, f(6), "x = 6: 6.00", "l")],
                [1, 2, 3, 4, 5, 6, 7, 8], [4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8])


def fig_bars2():
    data = [("caso base", 34.61, ""), ("(a) inv 3× su y₁", 36.68, ""), ("(b) filo 4.5 fF su y₂", 50.14, "hi"),
            ("(a) + (b)", 52.21, "hi"), ("y₃ nella forma data", 53.94, "hi")]
    b = []
    x0, bw, scale = 210, 24, 10
    for i, (lab, v, c) in enumerate(data):
        y = 12 + i * (bw + 10)
        b.append(T(x0 - 10, y + 17, lab, "t", "end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{v*scale:.1f}" height="{bw}" rx="4" class="bar {c}"/>')
        b.append(T(x0 + v * scale + 8, y + 17, f"{v:.1f} ps", "tm"))
    yy = 12 + 5 * (bw + 10) + 8
    b.append(T(10, yy, "Filo e forma espansa pesano molto più dell'invertitore:", "ta tb"))
    b.append(T(10, yy + 18, "cadono su stadi con C_{in} piccolo (y₂ pilota 23·C_{go} con C_{in} = 14/3·C_{go}).", "ta tb"))
    return svg(840, yy + 34, "".join(b), "Ritardo del cammino nei vari casi")


# --------------------------------------------------------------------------
# Es. 3: rete
# --------------------------------------------------------------------------
def fig_net3():
    b = []
    b.append(rect(10, 150, 110, 50, "bx"))
    b.append(T(65, 172, "y_2  8×", "t tb", "middle")); b.append(T(65, 190, "R_{DR} = 1.25 kΩ", "tm", "middle"))
    b.append(line(120, 175, 230, 175, "ln acc thick")); b.append(T(175, 164, "L_1 = 90 µm", "ta", "middle"))
    b.append(dot(230, 175, 4)); b.append(T(222, 196, "J_1", "t tb", "end"))
    b.append(poly([(230, 175), (230, 70), (600, 70)], "ln acc thick")); b.append(T(415, 60, "L_2 = 120 µm", "ta", "middle"))
    b.append(line(230, 175, 400, 175, "ln acc thick")); b.append(T(315, 164, "L_3 = 80 µm", "ta", "middle"))
    b.append(dot(400, 175, 4)); b.append(T(392, 196, "J_2", "t tb", "end"))
    b.append(line(400, 175, 600, 175, "ln acc thick")); b.append(T(500, 164, "L_4 = 150 µm", "ta", "middle"))
    b.append(poly([(400, 175), (400, 280), (600, 280)], "ln acc thick")); b.append(T(500, 300, "L_5 = 60 µm", "ta", "middle"))
    b.append(rect(600, 45, 200, 50, "bx"))
    b.append(T(700, 67, "A: Inv 4×", "t tb", "middle")); b.append(T(700, 85, "C_A = ?", "tm", "middle"))
    b.append(rect(600, 150, 200, 50, "bx"))
    b.append(T(700, 172, "B: y_1 2× (ingresso E_1)", "t tb", "middle")); b.append(T(700, 190, "C_B = ?", "tm", "middle"))
    b.append(rect(600, 255, 200, 50, "bx"))
    b.append(T(700, 277, "C: Inv 2×", "t tb", "middle")); b.append(T(700, 295, "C_C = ?", "tm", "middle"))
    b.append(T(10, 340, "r = 2 Ω/µm,   c = 0.2 fF/µm,   W = 50 nm,   C_{go} = 0.3 fF", "tm"))
    return svg(820, 355, "".join(b), "Rete ramificata con due giunti: driver, L1, L2 verso A, L3 verso J2, L4 verso B, L5 verso C")


def fig_pi3():
    b = []
    b.append('<circle cx="30" cy="100" r="14" class="bx"/>'); b.append(T(30, 104, "V_{in}", "t", "middle"))
    b.append(line(44, 100, 70, 100)); b.append(zig(70, 150, 100)); b.append(line(150, 100, 250, 100))
    b.append(T(110, 82, "R_{DR} = 1.25 kΩ", "ta", "middle"))
    b.append(dot(250, 100, 4)); b.append(T(262, 56, "X ≡ J_1 ≡ A ≡ J_2 ≡ C", "t tb", "end"))
    b.append(cap_down(215, 100, 140, 200)); b.append(T(205, 168, "C_X = 86.8 fF", "tm", "end"))
    b.append(line(250, 100, 280, 100)); b.append(zig(280, 400, 100)); b.append(line(400, 100, 520, 100))
    b.append(T(340, 82, "R_4 = 300 Ω", "ta", "middle"))
    b.append(dot(520, 100, 4)); b.append(T(532, 94, "B", "t tb"))
    b.append(cap_down(520, 100, 140, 200)); b.append(T(532, 168, "16.4 fF", "tm"))
    b.append(T(10, 232, "R_1 (14.4 %), R_2 (19.2 %), R_3 (12.8 %), R_5 (9.6 %) sono trascurate; si mantiene solo R_4 (24 %).", "tm"))
    return svg(640, 245, "".join(b), "Circuito equivalente a pi della rete a due giunti")


def fig_plot3():
    f = lambda L: 0.69 * (0.2 * L * L + 252.8 * L + 91500) / 1000.0
    return plot(f, 0, 300, 60, 130, "lunghezza L₄ (µm)", "t_p,B (ps)",
                [(100.0, "vincolo t_p ≤ 100 ps", "amb")],
                [(184.4, 100.0, "184")],
                [(150, f(150), "L₄ = 150 µm: 92.4 ps", "l")],
                [0, 50, 100, 150, 200, 250, 300], [60, 80, 100, 120])


# --------------------------------------------------------------------------
# Es. 4: ottimo
# --------------------------------------------------------------------------
ARR4 = [(110, 160), (280, 320), (440, 480), (590, 640)]


def fig_chain4():
    b = []
    y = 40
    b += blocks([
        (10, 100, "Inv 7×", "g = 1", "C_{in} = 7·C_{go}", "bx"),
        (160, 120, "NOR3  ?×", "g = 7/3", "C_{in} = ?", "bx am"),
        (320, 120, "NAND2  ?×", "g = 4/3", "C_{in} = ?", "bx am"),
        (480, 110, "Inv  ?×", "g = 1", "C_{in} = ?", "bx am"),
        (640, 140, "C_L", "", "= 2916·C_{go}", "bx gr"),
    ], y)
    for (x1, x2) in ARR4:
        b.append(arrow(x1, y + 26, x2, y + 26))
        b.append(T((x1 + x2) / 2, y - 6, "h = ?", "tw", "middle"))
    b.append(T(10, 150, "Incognite: F, n, f_{opt}, le tre taglie e il ritardo.  t_{p0} = 2.07 ps.", "tm"))
    return svg(800, 170, "".join(b), "Catena invertitore 7x, NOR3, NAND2, invertitore, carico 2916 Cgo")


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
            b.append(T(xw + 14, y + 98, "C_w = 60", "tw"))

    row(60, "Punto 1 — caso libero: f = 6 in ogni stadio, T_p = 24·t_{p0} = 49.7 ps",
        [(10, 100, "Inv 7×", "f = 6", "C_{in} = 7", "bx"),
         (160, 120, "NOR3  18×", "f = 6", "C_{in} = 42", "bx"),
         (320, 120, "NAND2  81×", "f = 6", "C_{in} = 108", "bx"),
         (480, 110, "Inv  486×", "f = 6", "C_{in} = 486", "bx"),
         (640, 140, "C_L", "", "= 2916", "bx gr")],
        ["h = 6", "h = 18/7", "h = 4.5", "h = 6"])
    row(190, "Punto 2 — NAND2 bloccata a 60×: T_p = 24.27·t_{p0} = 50.2 ps",
        [(10, 100, "Inv 7×", "f ≈ 5.16", "C_{in} = 7", "bx"),
         (160, 120, "NOR3  ≈15.5×", "f ≈ 5.16", "C_{in} ≈ 36.1", "bx"),
         (320, 120, "NAND2  60×", "f ≈ 6.97", "C_{in} = 80", "bx am"),
         (480, 110, "Inv  ≈418×", "f ≈ 6.97", "C_{in} ≈ 418", "bx"),
         (640, 140, "C_L", "", "= 2916", "bx gr")],
        ["h ≈ 5.16", "h ≈ 2.21", "h ≈ 5.23", "h ≈ 6.97"])
    row(320, "Punto 4 — filo C_w = 60·C_{go} fra NAND2 e inv, taglie ottime: 24.72·t_{p0} = 51.2 ps",
        [(10, 100, "Inv 7×", "f ≈ 6.36", "C_{in} = 7", "bx"),
         (160, 120, "NOR3  ≈19.1×", "f ≈ 6.00", "C_{in} ≈ 44.5", "bx"),
         (320, 120, "NAND2  ≈85.9×", "f ≈ 6.70", "C_{in} ≈ 114.5", "bx"),
         (480, 110, "Inv  ≈515×", "f ≈ 5.66", "C_{in} ≈ 515", "bx"),
         (640, 140, "C_L", "", "= 2916", "bx gr")],
        ["h ≈ 6.36", "h ≈ 2.57", "h ≈ 5.02", "h ≈ 5.66"], wire=True)
    return svg(800, 450, "".join(b), "Dimensionamento: caso libero, NAND2 bloccata, filo")


def fig_bars4():
    data = [("caso libero (pt. 1)", 49.68, ""), ("NAND2 bloccata 60× (pt. 2)", 50.24, ""),
            ("+ NAND2 12× su NOR3 (pt. 3)", 51.52, "hi"), ("filo, taglie pt. 1 (pt. 4)", 51.21, ""),
            ("filo, taglie ottime (pt. 4)", 51.17, "")]
    b = []
    x0, bw, scale = 220, 22, 8
    for i, (lab, v, c) in enumerate(data):
        y = 12 + i * (bw + 10)
        b.append(T(x0 - 10, y + 16, lab, "t", "end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{v*scale:.1f}" height="{bw}" rx="4" class="bar {c}"/>')
        b.append(T(x0 + v * scale + 8, y + 16, f"{v:.1f} ps", "tm"))
    yy = 12 + 5 * (bw + 10) + 8
    b.append(T(10, yy, "Tutte le varianti costano 1–4 % rispetto al caso libero:", "ta tb"))
    b.append(T(10, yy + 18, "il ritardo cresce come F^(1/4), quindi molto lentamente.", "ta tb"))
    return svg(720, yy + 34, "".join(b), "Confronto dei ritardi dell'Es. 4")


# --------------------------------------------------------------------------
# Es. 5: ripetitori
# --------------------------------------------------------------------------
def fig_wire5():
    b = []
    y = 70
    b.append(rect(10, y, 110, 50, "bx")); b.append(T(65, y + 22, "Inv 16×", "t tb", "middle"))
    b.append(T(65, y + 40, "R_{DR} = 625 Ω", "tm", "middle"))
    b.append(rect(560, y, 110, 50, "bx")); b.append(T(615, y + 22, "Inv 16×", "t tb", "middle"))
    b.append(T(615, y + 40, "C_L = 4.8 fF", "tm", "middle"))
    b.append(line(120, y + 25, 560, y + 25, "ln acc thick"))
    b.append(T(340, y + 14, "filo L  (R_T = r·L,  C_T = c·L)", "ta", "middle"))
    b.append(dot(560, y + 25)); b.append(poly([(560, y + 25), (560, y + 100)], "ln dash amb"))
    b.append(rect(520, y + 100, 80, 34, "bx am")); b.append(T(560, y + 122, "Inv 2×", "t tb", "middle"))
    b.append(T(560, y + 156, "punto 3: 12 µm + inv 2×", "tw", "middle"))
    b.append(T(340, y + 80, "ripetitori: Inv 16× uguali al driver", "tw", "middle"))
    b.append(T(10, y - 30, "r = 3 Ω/µm,  c = 0.25 fF/µm,  C_{go} = 0.3 fF  →  R_{DR}C_L = 3 ps", "tm"))
    return svg(750, 250, "".join(b), "Invertitore 16x, filo L, invertitore 16x, diramazione")


def fig_tau5():
    f = lambda K: 76.7925 + 3 * K + 75.9375 / K
    return plot(f, 1, 7, 100, 160, "numero di tratti K", "τ (ps)",
                [],
                [(5.031, f(5.031), "K*")],
                [(1, 155.73, "K = 1: 155.7", "r"), (2, 120.76, "120.8", "r"), (3, 111.11, "111.1", "r"),
                 (4, 107.78, "107.8", "l"), (5, 106.98, "107.0", "r")],
                [1, 2, 3, 4, 5, 6, 7], [100, 110, 120, 130, 140, 150, 160])


def fig_plot5():
    f = lambda L: L * L / 8000.0
    return plot(f, 0, 600, 0, 40, "lunghezza del filo L (µm)", "a = ½·R_T·C_T / (R_{DR}·C_L)",
                [(2.0, "a = 2: 1 ripetitore", "mut"), (6.0, "a = 6: 2 ripetitori", "mut"),
                 (12.0, "a = 12: 3 ripetitori", "mut"), (20.0, "a = 20: 4 ripetitori", "mut")],
                [(126.5, 2.0, "126"), (219.1, 6.0, "219"), (309.8, 12.0, "310"), (400.0, 20.0, "400")],
                [(450, f(450), "450 µm: a = 25.3", "l")],
                [0, 100, 200, 300, 400, 500, 600], [0, 2, 6, 12, 20, 30, 40])


# --------------------------------------------------------------------------
# Es. 6: sottosoglia, planare contro pendenza migliore
# --------------------------------------------------------------------------
def fig_sub6():
    ml, mt, pw, ph = 70, 20, 540, 270
    xmax, ymin, ymax = 0.40, -4.0, 0.5
    sx = lambda v: ml + v / xmax * pw
    sy = lambda y: mt + (ymax - y) / (ymax - ymin) * ph
    b = []
    for yv in (-4, -3, -2, -1, 0):
        b.append(line(ml, f"{sy(yv):.1f}", ml + pw, f"{sy(yv):.1f}", "grid"))
        b.append(T(ml - 8, f"{sy(yv)+4:.1f}", f"{yv}", "tm", "end"))
    for xv in (0, 0.1, 0.2, 0.3, 0.4):
        b.append(line(f"{sx(xv):.1f}", mt, f"{sx(xv):.1f}", mt + ph, "grid"))
        b.append(T(f"{sx(xv):.1f}", mt + ph + 18, f"{xv:g}", "tm", "middle"))
    b.append(line(ml, mt + ph, ml + pw, mt + ph, "ax")); b.append(line(ml, mt, ml, mt + ph, "ax"))
    b.append(T(ml + pw / 2, mt + ph + 40, "V_{GS} (V)", "t", "middle"))
    b.append(T(16, mt + ph / 2, "log₁₀(I_D / I_{D0})", "t", "middle", f'transform="rotate(-90 16 {mt+ph/2})"'))
    VT = 0.25
    for S, cls, lab, ypos in ((0.100, "curve", "S = 100 mV/dec  (I_{D0}/I_{OFF} = 316)", 0.0),
                              (0.070, "ln amb thick", "S = 70 mV/dec  (I_{D0}/I_{OFF} = 3700)", 0.0)):
        y0 = -VT / S
        b.append(line(f"{sx(0):.1f}", f"{sy(y0):.1f}", f"{sx(VT):.1f}", f"{sy(0):.1f}", cls))
        b.append(f'<circle cx="{sx(0):.1f}" cy="{sy(y0):.1f}" r="4.5" class="mk"/>')
    b.append(f'<circle cx="{sx(VT):.1f}" cy="{sy(0):.1f}" r="4.5" class="pt"/>')
    b.append(T(sx(VT) + 8, sy(0) + 4, "V_{GS} = V_T: corrente I_{D0}", "ta"))
    b.append(T(sx(0) + 8, sy(-2.5) - 6, "I_{OFF}: 10^{-2.5}·I_{D0}", "tm"))
    b.append(T(sx(0) + 8, sy(-3.571) - 6, "I_{OFF}: 10^{-3.57}·I_{D0}", "tw"))
    b.append(T(ml + 20, mt + 34, "S = 100 mV/dec (planare)", "ta tb"))
    b.append(T(ml + 20, mt + 54, "S = 70 mV/dec (FinFET)", "tw tb"))
    return svg(640, 330, "".join(b), "Corrente di sottosoglia in scala logaritmica per due valori della subthreshold slope")


# --------------------------------------------------------------------------
FIGS = {
    "Y1": (fig_y1(), "y₁ (AOI221): pull-up in alto ($A_1\\parallel B_1$, $C_1\\parallel D_1$ e $E_1$ in serie, tutti $6W_o$); pull-down in basso (rami $A_1B_1$ e $C_1D_1$ da $2W_o$ e $E_1$ da $W_o$ in parallelo)."),
    "Y2": (fig_y2(), "y₂ (OAI221): pull-up (rami $A_2B_2$ e $C_2D_2$ da $4W_o$ in parallelo a $E_2$ da $2W_o$); pull-down ($A_2\\parallel B_2$, $C_2\\parallel D_2$ e $E_2$ in serie, tutti $3W_o$)."),
    "PATH2": (fig_path2(), "Il cammino con le capacità d'ingresso (in unità di $C_{go}$). In arancione le due modifiche del punto 4."),
    "PLOT2": (fig_plot2(), "Somma degli effort di $y_1$ e $y_2$ in funzione della taglia di $y_2$: minimo piatto a $x=\\sqrt{72/7}=3.21$, dove i due termini sono uguali."),
    "BARS2": (fig_bars2(), "Ritardo del cammino nel caso base, con l'invertitore (a), il filo (b), entrambi, e con $y_3$ nella forma data."),
    "NET3": (fig_net3(), "La rete: il driver pilota $L_1$ fino al giunto $J_1$; $L_2$ va a $A$, $L_3$ al giunto $J_2$, da cui $L_4$ va a $B$ e $L_5$ a $C$."),
    "PI3": (fig_pi3(), "Circuito equivalente con la sola $R_4$ mantenuta: $R_{DR}$ tra sorgente e nodo $X$ (che raccoglie driver, $J_1$, $A$, $J_2$, $C$) e $R_4$ tra $X$ e $B$."),
    "PLOT3": (fig_plot3(), "$t_{p,B}$ in funzione di $L_4$ (con $R_1,R_2,R_3,R_5$ trascurate): parabola che incontra il vincolo di 100 ps a circa 184 µm."),
    "CHAIN4": (fig_chain4(), "Il cammino dell'Es. 4 con le incognite."),
    "CHAIN4S": (fig_chain4_sol(), "Taglie ed effort nei tre casi: libero, NAND2 bloccata, capacità di filo."),
    "BARS4": (fig_bars4(), "Confronto dei ritardi nei vari punti."),
    "WIRE5": (fig_wire5(), "Il filo da ripetere (ripetitori uguali al driver) e la diramazione del punto 3."),
    "TAU5": (fig_tau5(), "$\\tau(K)$ per $L=450\\ \\mu\\text{m}$: minimo piatto vicino a $K^*=5.03$, quindi $K=5$ (4 ripetitori)."),
    "PLOT5": (fig_plot5(), "Il rapporto $a=\\tfrac12R_TC_T/(R_{DR}C_L)$ cresce con $L^2$: quando supera $K(K+1)$ conviene passare a $K+1$ tratti. Soglie in lunghezza: 126, 219, 310 e 400 µm."),
    "SUB6": (fig_sub6(), "Corrente di sottosoglia in scala logaritmica con $V_T=250\\ \\text{mV}$ (esempio di Lez003 p.46): più la pendenza è ripida, più $I_{OFF}$ scende rispetto a $I_{D0}$."),
}

TRACE_FIGS = {1: [], 2: ["PATH2"], 3: ["NET3"], 4: ["CHAIN4"], 5: ["WIRE5"], 6: ["SUB6"]}
SOL_FIGS = {
    1: {"$y_1": ["Y1"], "$y_2": ["Y2"]},
    2: {"Punto 3": ["PLOT2"], "Punto 4": ["BARS2"]},
    3: {"Punto 3": ["PI3"], "Punto 6": ["PLOT3"]},
    4: {"Punto 4": ["CHAIN4S"], "Punto 5": ["BARS4"]},
    5: {"Punto 1": ["TAU5"], "Punto 2": ["PLOT5"]},
    6: {},
}

g2.FIGS.clear()
g2.FIGS.update(FIGS)


class Conv5(g2.Conv):
    def link(self, m):
        inner = m.group(1)
        series = {"pseudoesercizi-prima-prova": "serie 1", "pseudoesercizi-prima-prova-2": "serie 2",
                  "pseudoesercizi-prima-prova-3": "serie 3", "pseudoesercizi-prima-prova-4": "serie 4"}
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

    conv = Conv5()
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
    assert len(tr) == len(so) == 6, (len(tr), len(so))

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
<title>Pseudoesercizi prima prova, serie 5</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>{g1.CSS}</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <h1>Pseudoesercizi sul modello della prima prova intercorso — serie 5</h1>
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
    OUT.write_text(html, encoding="utf-8")
    print("scritto", OUT, len(html) // 1024, "KiB")


if __name__ == "__main__":
    build()
