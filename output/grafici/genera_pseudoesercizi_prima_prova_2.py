# -*- coding: utf-8 -*-
"""
Genera output/pseudoesercizi-prima-prova-2.html (file HTML autonomo, serie 2).

Il testo viene letto da wiki/esame/pseudoesercizi-prima-prova-2.md e convertito
con un piccolo convertitore Markdown -> HTML (sottoinsieme usato dalla pagina).
Le figure sono SVG inline create qui sotto con le primitive del generatore della
serie 1 (🧩 figure e dati inventati sul modello della prima prova intercorso).

Uso:  python genera_pseudoesercizi_prima_prova_2.py
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import genera_pseudoesercizi_prima_prova as g1  # noqa: E402
from genera_pseudoesercizi_prima_prova import (  # noqa: E402
    T, line, poly, dot, rect, arrow, zig, ground, cap_down, svg, mos, blocks, plot,
    rails_label,
)

ROOT = HERE.parents[1]
MD = ROOT / "wiki" / "esame" / "pseudoesercizi-prima-prova-2.md"
OUT = ROOT / "output" / "pseudoesercizi-prima-prova-2.html"


# --------------------------------------------------------------------------
# Figure: porte
# --------------------------------------------------------------------------
def fig_y1():
    """y1 = !(A1 + B1 C1): pull-up (B1||C1) serie A1; pull-down (B1 serie C1) || A1."""
    xl, xr, xc = 110, 230, 170
    b = []
    b.append(line(70, 15, 280, 15)); b.append(rails_label(66, 19, "V_{DD}", "end"))
    b.append(line(xl, 15, xl, 30)); b.append(mos(xl, 30, "p", "B_1", "4W_o"))
    b.append(line(xr, 15, xr, 30)); b.append(mos(xr, 30, "p", "C_1", "4W_o"))
    b.append(line(xl, 90, xl, 100)); b.append(line(xr, 90, xr, 100))
    b.append(line(xl, 100, xr, 100)); b.append(dot(xc, 100))
    b.append(line(xc, 100, xc, 110)); b.append(mos(xc, 110, "p", "A_1", "4W_o"))
    b.append(line(xc, 170, xc, 180)); b.append(dot(xc, 180))
    b.append(line(xl, 180, xr, 180))
    b.append(arrow(xr, 180, 320, 180)); b.append(T(326, 184, "y_1", "t tb"))
    b.append(line(xl, 180, xl, 195)); b.append(mos(xl, 195, "n", "B_1", "2W_o"))
    b.append(mos(xl, 255, "n", "C_1", "2W_o"))
    b.append(line(xr, 180, xr, 210)); b.append(mos(xr, 210, "n", "A_1", "W_o"))
    b.append(line(xl, 315, xl, 330)); b.append(line(xr, 270, xr, 330))
    b.append(line(xl, 330, xr, 330)); b.append(dot(xc, 330))
    b.append(line(xc, 330, xc, 338)); b.append(ground(xc, 338))
    b.append(T(318, 100, "pull-up", "tm")); b.append(T(318, 265, "pull-down", "tm"))
    return svg(410, 370, "".join(b), "Schema a transistor di y1 = NOT(A1 + B1 C1) con le larghezze")


def fig_y2():
    """y2 = !((A2+B2) C2 D2): pull-up (A2 serie B2)||C2||D2; pull-down (A2||B2) serie C2 serie D2."""
    b = []
    b.append(line(60, 15, 400, 15)); b.append(rails_label(56, 19, "V_{DD}", "end"))
    # pull-up
    b.append(line(110, 15, 110, 30)); b.append(mos(110, 30, "p", "A_2", "4W_o")); b.append(mos(110, 90, "p", "B_2", "4W_o"))
    b.append(line(230, 15, 230, 60)); b.append(mos(230, 60, "p", "C_2", "2W_o"))
    b.append(line(350, 15, 350, 60)); b.append(mos(350, 60, "p", "D_2", "2W_o"))
    b.append(line(110, 150, 110, 175)); b.append(line(230, 120, 230, 175)); b.append(line(350, 120, 350, 175))
    b.append(line(110, 175, 350, 175)); b.append(dot(230, 175)); b.append(dot(350, 175))
    b.append(arrow(350, 175, 410, 175)); b.append(T(416, 179, "y_2", "t tb"))
    # pull-down: (A2||B2) serie C2 serie D2
    b.append(line(230, 175, 230, 188)); b.append(line(150, 188, 270, 188)); b.append(dot(230, 188))
    b.append(line(150, 188, 150, 198)); b.append(mos(150, 198, "n", "A_2", "3W_o"))
    b.append(line(270, 188, 270, 198)); b.append(mos(270, 198, "n", "B_2", "3W_o"))
    b.append(line(150, 258, 150, 270)); b.append(line(270, 258, 270, 270)); b.append(line(150, 270, 270, 270))
    b.append(dot(210, 270)); b.append(line(210, 270, 210, 282)); b.append(mos(210, 282, "n", "C_2", "3W_o"))
    b.append(line(210, 342, 210, 354)); b.append(mos(210, 354, "n", "D_2", "3W_o"))
    b.append(line(210, 414, 210, 426)); b.append(ground(210, 426))
    b.append(T(456, 100, "pull-up", "tm", "end")); b.append(T(456, 300, "pull-down", "tm", "end"))
    return svg(460, 450, "".join(b), "Schema a transistor di y2 = NOT((A2+B2) C2 D2) con le larghezze")


def fig_y3_espansa():
    """y3 = !(A3 B3 + C3 B3): pull-up (A3||B3) serie (C3||B3); pull-down (A3 serie B3)||(C3 serie B3)."""
    b = []
    b.append(line(70, 15, 280, 15)); b.append(rails_label(66, 19, "V_{DD}", "end"))
    b.append(line(110, 15, 110, 30)); b.append(mos(110, 30, "p", "A_3", "4W_o"))
    b.append(line(230, 15, 230, 30)); b.append(mos(230, 30, "p", "B_3", "4W_o"))
    b.append(line(110, 90, 110, 100)); b.append(line(230, 90, 230, 100)); b.append(line(110, 100, 230, 100))
    b.append(line(110, 100, 110, 110)); b.append(line(230, 100, 230, 110))
    b.append(mos(110, 110, "p", "C_3", "4W_o")); b.append(mos(230, 110, "p", "B_3", "4W_o"))
    b.append(line(110, 170, 110, 185)); b.append(line(230, 170, 230, 185)); b.append(line(110, 185, 230, 185))
    b.append(dot(170, 185)); b.append(arrow(230, 185, 320, 185)); b.append(T(326, 189, "y_3", "t tb"))
    b.append(line(170, 185, 170, 197)); b.append(line(110, 197, 230, 197)); b.append(dot(170, 197))
    b.append(line(110, 197, 110, 205)); b.append(mos(110, 205, "n", "A_3", "2W_o")); b.append(mos(110, 265, "n", "B_3", "2W_o"))
    b.append(line(230, 197, 230, 205)); b.append(mos(230, 205, "n", "C_3", "2W_o")); b.append(mos(230, 265, "n", "B_3", "2W_o"))
    b.append(line(110, 325, 110, 337)); b.append(line(230, 325, 230, 337)); b.append(line(110, 337, 230, 337))
    b.append(dot(170, 337)); b.append(line(170, 337, 170, 345)); b.append(ground(170, 345))
    b.append(T(205, 372, "forma data: 8 MOS, B_3 compare 2 volte, g_{B3} = 4", "tw", "middle"))
    return svg(410, 385, "".join(b), "Schema a transistor di y3 nella forma espansa (8 MOS)")


def fig_y3_fatt():
    """y3 = !(B3 (A3 + C3)): pull-up B3 || (A3 serie C3); pull-down B3 serie (A3||C3)."""
    b = []
    b.append(line(70, 15, 280, 15)); b.append(rails_label(66, 19, "V_{DD}", "end"))
    b.append(line(110, 15, 110, 30)); b.append(mos(110, 30, "p", "A_3", "4W_o")); b.append(mos(110, 90, "p", "C_3", "4W_o"))
    b.append(line(230, 15, 230, 60)); b.append(mos(230, 60, "p", "B_3", "2W_o"))
    b.append(line(110, 150, 110, 165)); b.append(line(230, 120, 230, 165)); b.append(line(110, 165, 230, 165))
    b.append(dot(170, 165)); b.append(arrow(230, 165, 320, 165)); b.append(T(326, 169, "y_3", "t tb"))
    b.append(line(170, 165, 170, 175)); b.append(mos(170, 175, "n", "B_3", "2W_o"))
    b.append(line(170, 235, 170, 247)); b.append(line(110, 247, 230, 247)); b.append(dot(170, 247))
    b.append(line(110, 247, 110, 257)); b.append(mos(110, 257, "n", "A_3", "2W_o"))
    b.append(line(230, 247, 230, 257)); b.append(mos(230, 257, "n", "C_3", "2W_o"))
    b.append(line(110, 317, 110, 329)); b.append(line(230, 317, 230, 329)); b.append(line(110, 329, 230, 329))
    b.append(dot(170, 329)); b.append(line(170, 329, 170, 337)); b.append(ground(170, 337))
    b.append(T(205, 372, "forma fattorizzata: 6 MOS, g_{B3} = 4/3", "tw", "middle"))
    return svg(410, 385, "".join(b), "Schema a transistor di y3 nella forma fattorizzata (6 MOS)")


# --------------------------------------------------------------------------
# Figure: Es. 2
# --------------------------------------------------------------------------
def fig_path2():
    b = []
    y, h = 55, 50
    items = [
        (10, 46, "X", "", None),
        (92, 100, "Inv 8×", "", "C_{in} = 8"),
        (252, 112, "y_2 · 4×  (C_2)", "g = 5/3", "C_{in} = 20/3"),
        (412, 112, "y_1 · 2×  (B_1)", "g = 2", "C_{in} = 4"),
        (572, 112, "y_3 · 3×  (B_3)", "g = 4", "C_{in} = 12"),
        (740, 150, "C_L = 12·C_{go}", "", None),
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
    # punto 3: invertitore 2x sul nodo y2 -> y1
    b.append(dot(388, y + 25)); b.append(poly([(388, y + 25), (388, 165)], "ln dash amb"))
    b.append(rect(348, 165, 80, 36, "bx am")); b.append(T(388, 188, "Inv 2×", "t tb", "middle"))
    b.append(T(388, 222, "punto 3: carico in più 2·C_{go}", "tw", "middle"))
    # punto 4: forma fattorizzata
    b.append(T(628, y + h + 40, "punto 4: forma fattorizzata", "tw", "middle"))
    b.append(T(628, y + h + 58, "g = 4/3,  C_{in} = 4", "tw", "middle"))
    return svg(920, 240, "".join(b), "Cammino X, inverter 8x, y2, y1, y3, carico CL")


def fig_bars2():
    stages = [("Inv 8×", 2.08, 2.08), ("y_2 (C_2)", 2.5, 2.5), ("y_1 (B_1)", 15.0, 5.0), ("y_3 (B_3)", 10.0, 10.0)]
    b = []
    x0, bw, scale = 120, 16, 26
    for i, (lab, v1, v2) in enumerate(stages):
        y = 14 + i * (2 * bw + 18)
        b.append(T(x0 - 10, y + 24, lab, "t", "end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{v1*scale:.1f}" height="{bw}" rx="3" class="bar"/>')
        b.append(T(x0 + v1 * scale + 8, y + 13, f"{v1:.1f} ps", "tm"))
        b.append(f'<rect x="{x0}" y="{y+bw+2}" width="{v2*scale:.1f}" height="{bw}" rx="3" class="bar hi"/>')
        b.append(T(x0 + v2 * scale + 8, y + bw + 15, f"{v2:.1f} ps", "tm"))
    yy = 14 + 4 * (2 * bw + 18) + 4
    b.append(T(x0, yy + 6, "Blu: caso base, somma 29.6 ps.   Arancione: y_3 fattorizzata, somma 19.6 ps  (−10 ps).", "ta tb"))
    return svg(640, yy + 22, "".join(b), "Ritardo di ciascuno stadio, caso base e y3 fattorizzata")


# --------------------------------------------------------------------------
# Figure: Es. 3
# --------------------------------------------------------------------------
def fig_net3():
    b = []
    b.append(rect(10, 120, 100, 50, "bx"))
    b.append(T(60, 142, "y_1  8×", "t tb", "middle")); b.append(T(60, 160, "R_{DR} = 1.25 kΩ", "tm", "middle"))
    b.append(line(110, 145, 270, 145, "ln acc thick")); b.append(T(190, 134, "L_1 = 30 µm", "ta", "middle"))
    b.append(dot(270, 145, 4))
    b.append(poly([(270, 145), (270, 70), (570, 70)], "ln acc thick")); b.append(T(420, 60, "L_2 = 150 µm", "ta", "middle"))
    b.append(poly([(270, 145), (270, 230), (570, 230)], "ln acc thick")); b.append(T(420, 250, "L_3 = 250 µm", "ta", "middle"))
    b.append(rect(570, 45, 160, 50, "bx"))
    b.append(T(650, 67, "A: y_3 3×  (A_3)", "t tb", "middle")); b.append(T(650, 85, "C_A = ?", "tm", "middle"))
    b.append(rect(570, 205, 160, 50, "bx"))
    b.append(T(650, 227, "B: Inv 4×", "t tb", "middle")); b.append(T(650, 245, "C_B = ?", "tm", "middle"))
    b.append(T(285, 142, "giunto J", "tm"))
    b.append(T(10, 285, "r = 2 Ω/µm,   c = 0.15 fF/µm,   W = 40 nm,   C_{go} = 0.36 fF", "tm"))
    return svg(750, 300, "".join(b), "Rete ramificata: driver, filo L1, due rami L2 e L3")


def fig_pi3():
    b = []
    b.append('<circle cx="30" cy="100" r="14" class="bx"/>'); b.append(T(30, 104, "V_{in}", "t", "middle"))
    b.append(line(44, 100, 70, 100)); b.append(zig(70, 150, 100)); b.append(line(150, 100, 250, 100))
    b.append(T(110, 82, "R_{DR} = 1.25 kΩ", "ta", "middle"))
    b.append(dot(250, 100, 4)); b.append(T(238, 118, "J", "t tb", "end"))
    b.append(cap_down(215, 100, 140, 200)); b.append(T(205, 168, "C_J = 34.5 fF", "tm", "end"))
    b.append(poly([(250, 100), (250, 45), (300, 45)])); b.append(zig(300, 380, 45)); b.append(line(380, 45, 560, 45))
    b.append(T(340, 28, "R_2 = 300 Ω", "ta", "middle"))
    b.append(dot(560, 45, 4)); b.append(T(572, 40, "A", "t tb"))
    b.append(cap_down(560, 45, 110, 200)); b.append(T(572, 134, "13.41 fF", "tm"))
    b.append(poly([(250, 100), (250, 155), (300, 155)])); b.append(zig(300, 380, 155)); b.append(line(380, 155, 450, 155))
    b.append(T(340, 176, "R_3 = 500 Ω", "ta", "middle"))
    b.append(dot(450, 155, 4)); b.append(T(462, 150, "B", "t tb"))
    b.append(cap_down(450, 155, 170, 200)); b.append(T(462, 186, "20.19 fF", "tm"))
    b.append(T(10, 232, "R_1 = 60 Ω è trascurata (4.8 % di R_{DR}):  il giunto J coincide con l'uscita del driver.", "tm"))
    return svg(640, 245, "".join(b), "Circuito equivalente a pi della rete ramificata")


def fig_plot3():
    f = lambda L: 0.69 * (0.15 * L * L + 190.38 * L + 38250) / 1000.0
    return plot(f, 0, 320, 40, 90, "lunghezza L₃ (µm)", "t_p,B (ps)",
                [(70.0, "vincolo t_p ≤ 70 ps", "amb")],
                [(273.2, 70.0, "273")],
                [(250, f(250), "L₃ = 250 µm: 65.7 ps", "l")],
                [0, 50, 100, 150, 200, 250, 300], [40, 50, 60, 65.7, 70, 80, 90])


# --------------------------------------------------------------------------
# Figure: Es. 4
# --------------------------------------------------------------------------
def fig_chain4():
    b = []
    y = 40
    b += blocks([
        (10, 110, "Inv 4×", "g = 1", "C_{in} = 4·C_{go}", "bx"),
        (200, 130, "NAND2  ?×", "g = 4/3", "C_{in} = ?", "bx am"),
        (410, 130, "NOR2  ?×", "g = 5/3", "C_{in} = ?", "bx am"),
        (620, 130, "C_L", "", "= 225·C_{go}", "bx gr"),
    ], y)
    for x1, x2 in [(120, 200), (330, 410), (540, 620)]:
        b.append(arrow(x1, y + 26, x2, y + 26))
    for x in (160, 370, 580):
        b.append(T(x, y - 6, "h = ?", "tw", "middle"))
    b.append(T(10, 150, "Incognite: F, n, f_{opt}, le due taglie e il ritardo.  t_{p0} = 2.5 ps.", "tm"))
    return svg(770, 170, "".join(b), "Catena invertitore 4x, NAND2, NOR2, carico 225 Cgo")


def fig_chain4_sol():
    b = []

    def row(y, title, specs, hs):
        b.append(T(10, y - 30, title, "ta tb"))
        b.extend(blocks(specs, y))
        for (x1, x2), lab in zip([(120, 200), (330, 410), (540, 620)], hs):
            b.append(arrow(x1, y + 26, x2, y + 26))
            b.append(T((x1 + x2) / 2, y - 6, lab, "tw", "middle"))

    row(60, "Punto 1 — caso libero: f = 5 in ogni stadio, T_p = 15·t_{p0} = 37.5 ps",
        [(10, 110, "Inv 4×", "f = 5", "C_{in} = 4", "bx"),
         (200, 130, "NAND2  15×", "f = 5", "C_{in} = 20", "bx"),
         (410, 130, "NOR2  45×", "f = 5", "C_{in} = 75", "bx"),
         (620, 130, "C_L", "", "= 225", "bx gr")],
        ["h = 5", "h = 3.75", "h = 3"])
    row(190, "Punto 2 — NOR2 bloccata a 30×: T_p = 15.66·t_{p0} = 39.2 ps",
        [(10, 110, "Inv 4×", "f ≈ 4.08", "C_{in} = 4", "bx"),
         (200, 130, "NAND2  ≈12.2×", "f ≈ 4.08", "C_{in} ≈ 16.3", "bx"),
         (410, 130, "NOR2  30×", "f = 7.5", "C_{in} = 50", "bx am"),
         (620, 130, "C_L", "", "= 225", "bx gr")],
        ["h ≈ 4.08", "h ≈ 3.06", "h = 4.5"])
    row(320, "Punto 3 — filo C_w = 20·C_{go} fra NAND2 e NOR2, taglie ottime: 16.23·t_{p0} = 40.6 ps",
        [(10, 110, "Inv 4×", "f ≈ 5.79", "C_{in} = 4", "bx"),
         (200, 130, "NAND2  ≈17.4×", "f ≈ 5.79", "C_{in} ≈ 23.2", "bx"),
         (410, 130, "NOR2  ≈48.4×", "f ≈ 4.64", "C_{in} ≈ 80.7", "bx"),
         (620, 130, "C_L", "", "= 225", "bx gr")],
        ["h ≈ 5.79", "h ≈ 4.35", "h ≈ 2.79"])
    # capacità del filo
    b.append(dot(370, 346)); b.append(poly([(370, 346), (370, 380)], "ln dash amb"))
    b.append(line(360, 380, 380, 380, "ln amb")); b.append(line(360, 387, 380, 387, "ln amb"))
    b.append(line(370, 387, 370, 398, "ln dash amb")); b.append(ground(370, 398))
    b.append(T(388, 390, "C_w = 20", "tw"))
    return svg(770, 430, "".join(b), "Dimensionamento: caso libero, NOR2 bloccata, filo")


def fig_bars4():
    data = [("caso libero (pt. 1)", 37.5, ""), ("NOR2 bloccata 30× (pt. 2)", 39.16, ""),
            ("filo, taglie pt. 1 (pt. 3)", 40.83, ""), ("filo, taglie ottime (pt. 3)", 40.58, ""),
            ("+ inv 12× in ramo (pt. 4)", 39.5, "hi")]
    b = []
    x0, bw, scale = 210, 22, 11
    for i, (lab, v, c) in enumerate(data):
        y = 12 + i * (bw + 10)
        b.append(T(x0 - 10, y + 16, lab, "t", "end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{v*scale:.1f}" height="{bw}" rx="4" class="bar {c}"/>')
        b.append(T(x0 + v * scale + 8, y + 16, f"{v:.1f} ps", "tm"))
    b.append(T(x0, 12 + 5 * (bw + 10) + 8, "Differenze piccole rispetto al caso libero (4–9 %): il ritardo cresce con la radice cubica di F.", "ta tb"))
    return svg(700, 12 + 5 * (bw + 10) + 24, "".join(b), "Confronto dei ritardi dell'Es. 4")


# --------------------------------------------------------------------------
# Figure: Es. 5
# --------------------------------------------------------------------------
def fig_wire5():
    b = []
    y = 70
    b.append(rect(10, y, 110, 50, "bx")); b.append(T(65, y + 22, "Inv 20×", "t tb", "middle"))
    b.append(T(65, y + 40, "R_{DR} = 500 Ω", "tm", "middle"))
    b.append(rect(560, y, 110, 50, "bx")); b.append(T(615, y + 22, "Inv 20×", "t tb", "middle"))
    b.append(T(615, y + 40, "C_L = 6 fF", "tm", "middle"))
    b.append(line(120, y + 25, 560, y + 25, "ln acc thick"))
    b.append(T(340, y + 14, "filo L  (R_T = r·L,  C_T = c·L)", "ta", "middle"))
    b.append(dot(540, y + 25, 3)); b.append(poly([(540, y + 25), (540, y + 85), (660, y + 85)], "ln dash amb thick"))
    b.append(T(600, y + 76, "L_2 = 20 µm", "tw", "middle"))
    b.append(rect(660, y + 66, 80, 38, "bx am")); b.append(T(700, y + 90, "Inv 4×", "t tb", "middle"))
    b.append(T(340, y + 112, "punto 3: diramazione corta (solo capacità aggiuntiva)", "tw", "middle"))
    b.append(T(10, y - 30, "r = 2.5 Ω/µm,  c = 0.15 fF/µm,  C_{go} = 0.3 fF", "tm"))
    return svg(750, 215, "".join(b), "Invertitore 20x, filo L, invertitore 20x e diramazione L2 su invertitore 4x")


def fig_plot_tau5():
    f = lambda K: 36 + 3 * K + 30 / K
    return plot(f, 1, 6, 52, 72, "numero di tratti K", "τ (ps)",
                [],
                [(3.1623, f(3.1623), "K*")],
                [(1, 69.0, "K = 1: 69.0", "r"), (2, 57.0, "57.0", "r"), (3, 55.0, "55.0", "l"),
                 (4, 55.5, "55.5", "r"), (5, 57.0, "57.0", "r")],
                [1, 2, 3, 4, 5, 6], [52, 55, 60, 65, 70])


def fig_plot5():
    # guadagno di un ripetitore, tau(1)-tau(2), con la diramazione in fondo (C_b = 4.2 fF)
    f = lambda L: (0.09375 * L * L + 5.25 * L - 3000) / 1000.0
    return plot(f, 0, 420, -4, 17, "lunghezza del filo L (µm)", "τ(1) − τ(2) (ps)",
                [(0.0, "pareggio: sopra lo zero il ripetitore conviene", "mut")],
                [(153.1, 0.0, "153")],
                [(200, f(200), "200 µm: +1.8 ps", "l"), (400, f(400), "400 µm: +14.1 ps", "l")],
                [0, 100, 200, 300, 400], [-3, 0, 5, 10, 15])


FIGS = {
    "Y1": (fig_y1(), "y₁: pull-up in alto ($B_1\\parallel C_1$ in serie ad $A_1$), pull-down in basso ($B_1$,$C_1$ in serie, in parallelo ad $A_1$)."),
    "Y2": (fig_y2(), "y₂: pull-up in alto ($A_2$,$B_2$ in serie; $C_2$ e $D_2$ in parallelo), pull-down in basso ($A_2\\parallel B_2$, poi $C_2$, poi $D_2$ in serie: 3 NMOS in serie)."),
    "Y3A": (fig_y3_espansa(), "y₃ come scritta: $B_3$ compare due volte, quindi ci sono due NMOS e due PMOS pilotati da $B_3$."),
    "Y3B": (fig_y3_fatt(), "y₃ fattorizzata: un solo NMOS e un solo PMOS per $B_3$ (PMOS $2W_o$)."),
    "PATH2": (fig_path2(), "Il cammino con le capacità d'ingresso (in unità di $C_{go}$). In arancione le due modifiche dei punti 3 e 4."),
    "BARS2": (fig_bars2(), "Ritardo di ciascuno stadio nel caso base e con $y_3$ fattorizzata: cambia solo lo stadio $y_1$."),
    "NET3": (fig_net3(), "La rete: il driver pilota il filo $L_1$, che al giunto $J$ si divide nei rami $L_2$ (verso $A$) e $L_3$ (verso $B$)."),
    "PI3": (fig_pi3(), "Circuito equivalente: $R_{DR}$ tra sorgente e $J$, $R_2$ tra $J$ e $A$, $R_3$ tra $J$ e $B$."),
    "PLOT3": (fig_plot3(), "$t_{p,B}$ in funzione di $L_3$: parabola che incontra il vincolo di 70 ps a circa 273 µm."),
    "CHAIN4": (fig_chain4(), "Il cammino dell'Es. 4 con le incognite."),
    "CHAIN4S": (fig_chain4_sol(), "Taglie ed effort nei tre casi: libero, NOR2 bloccata, capacità di filo."),
    "BARS4": (fig_bars4(), "Confronto dei ritardi nei vari punti."),
    "WIRE5": (fig_wire5(), "Il filo da ripetere e la diramazione corta del punto 3."),
    "TAU5": (fig_plot_tau5(), "$\\tau(K)$ per $L=400\\ \\mu\\text{m}$: minimo piatto attorno a $K^*\\approx3.16$, quindi $K=3$ e $K=4$ quasi equivalenti."),
    "PLOT5": (fig_plot5(), "Guadagno di un ripetitore $\\tau(1)-\\tau(2)$ con la diramazione in fondo: i ripetitori convengono sopra lo zero, cioè oltre 153 µm. Senza diramazione la soglia è a 179 µm (la diramazione la abbassa)."),
}

# Dove inserire le figure
# trace: prima della prima lista numerata della traccia
TRACE_FIGS = {1: [], 2: ["PATH2"], 3: ["NET3"], 4: ["CHAIN4"], 5: ["WIRE5"]}
# soluzioni: alla fine della sezione "###" il cui titolo inizia con la chiave
SOL_FIGS = {
    1: {"$y_1": ["Y1"], "$y_2": ["Y2"], "$y_3": ["Y3A"], "Punto 4": ["Y3B"]},
    2: {"Punto 4": ["BARS2"]},
    3: {"Punto 3": ["PI3"], "Punto 6": ["PLOT3"]},
    4: {"Punto 3": ["CHAIN4S"], "Punto 4": ["BARS4"]},
    5: {"Punto 1": ["TAU5"], "Punto 4": ["PLOT5"]},
}


# --------------------------------------------------------------------------
# Mini convertitore Markdown -> HTML (sottoinsieme)
# --------------------------------------------------------------------------
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Conv:
    def __init__(self):
        self.math = []

    def protect(self, text):
        def d(m):
            self.math.append(("D", m.group(1)))
            return f"@@M{len(self.math)-1}@@"

        def i(m):
            self.math.append(("I", m.group(1)))
            return f"@@M{len(self.math)-1}@@"
        text = re.sub(r"\$\$(.+?)\$\$", d, text, flags=re.S)
        text = re.sub(r"\$([^$\n]+?)\$", i, text)
        return text

    def restore(self, html):
        def r(m):
            kind, body = self.math[int(m.group(1))]
            body = body.replace("<", "&lt;").replace(">", "&gt;")
            return f"$${body}$$" if kind == "D" else f"${body}$"
        return re.sub(r"@@M(\d+)@@", r, html)

    def link(self, m):
        inner = m.group(1)
        pm = re.match(r"(.+?)\.pdf#page=(\d+)$", inner)
        if pm:
            name = re.match(r"(Lez\d+)", pm.group(1))
            return f"{name.group(1) if name else pm.group(1)} p. {pm.group(2)}"
        if inner == "pseudoesercizi-prima-prova":
            return '<a href="pseudoesercizi-prima-prova.html">serie 1</a>'
        return inner.replace("-", " ")

    def inline(self, s):
        s = esc(s)
        s = re.sub(r"\[\[([^\]]+)\]\]", self.link, s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?![\*\w])", r"<em>\1</em>", s)
        return s

    # restituisce una lista di blocchi (tipo, html)
    def blocks(self, text):
        text = self.protect(text)
        lines = text.split("\n")
        out, para, i = [], [], 0

        def flush():
            nonlocal para
            if para:
                t = " ".join(p.strip() for p in para)
                cls = ""
                if re.match(r"\*\*(Sanity check|Ipotesi|Controllo|Verifica)", t):
                    cls = ' class="chk"'
                if re.fullmatch(r"@@M\d+@@", t) and self.math[int(t[3:-2])][0] == "D":
                    out.append(("eq", f'<div class="eq">{t}</div>'))
                else:
                    out.append(("p", f"<p{cls}>{self.inline(t)}</p>"))
                para = []

        while i < len(lines):
            ln = lines[i]
            if not ln.strip():
                flush(); i += 1; continue
            m = re.match(r"(#{1,3}) (.*)", ln)
            if m:
                flush(); out.append(("h" + str(len(m.group(1))), self.inline(m.group(2)))); i += 1; continue
            if ln.strip() == "---":
                flush(); i += 1; continue
            if ln.startswith(">"):
                flush(); q = []
                while i < len(lines) and lines[i].startswith(">"):
                    q.append(lines[i][1:].strip()); i += 1
                out.append(("quote", self.inline(" ".join(q)))); continue
            if ln.startswith("|"):
                flush(); rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    rows.append(lines[i]); i += 1
                html = ["<table>"]
                for k, r in enumerate(rows):
                    if re.fullmatch(r"\|[\s\-:|]+\|", r):
                        continue
                    cells = [c.strip() for c in r.strip().strip("|").split("|")]
                    tag = "th" if k == 0 else "td"
                    html.append("<tr>" + "".join(f"<{tag}>{self.inline(c)}</{tag}>" for c in cells) + "</tr>")
                html.append("</table>")
                out.append(("table", "\n".join(html))); continue
            if re.match(r"- ", ln):
                flush(); items = []
                while i < len(lines) and re.match(r"- ", lines[i]):
                    items.append(lines[i][2:]); i += 1
                out.append(("ul", "<ul>" + "".join(f"<li>{self.inline(t)}</li>" for t in items) + "</ul>")); continue
            if re.match(r"\d+\. ", ln):
                flush(); items = []
                while i < len(lines) and re.match(r"\d+\. ", lines[i]):
                    items.append(re.sub(r"^\d+\. ", "", lines[i])); i += 1
                out.append(("ol", '<ol class="q">' + "".join(f"<li>{self.inline(t)}</li>" for t in items) + "</ol>")); continue
            para.append(ln); i += 1
        flush()
        return out


def fig_html(key):
    svgcode, cap = FIGS[key]
    return f"<figure>{svgcode}<figcaption>{cap}</figcaption></figure>"


def render_blocks(conv, blocks, figs_by_heading=None, figs_before_list=None):
    """Converte i blocchi in HTML; figure inserite a fine sezione o prima della prima lista."""
    html, pending, key = [], [], None
    inserted_list = False

    def end_section():
        nonlocal pending
        for f in pending:
            html.append(fig_html(f))
        pending = []

    for t, h in blocks:
        if t == "h3":
            end_section()
            html.append(f"<h4>{h}</h4>")
            pending = []
            if figs_by_heading:
                for k, v in figs_by_heading.items():
                    if conv.restore(h).startswith(k):
                        pending = list(v)
            continue
        if t in ("h1", "h2"):
            end_section(); html.append(f"<h3>{h}</h3>"); continue
        if t == "ol" and figs_before_list and not inserted_list:
            for f in figs_before_list:
                html.append(fig_html(f))
            inserted_list = True
        if t == "quote":
            html.append(f'<div class="src">{h}</div>'); continue
        html.append(h)
    end_section()
    return "\n".join(html)


def build():
    raw = MD.read_text(encoding="utf-8")
    raw = re.sub(r"\A---\n.*?\n---\n", "", raw, flags=re.S)
    raw = re.sub(r"\n_Aggiornato:.*\Z", "\n", raw, flags=re.S)
    parts = re.split(r"^# Parte 1 — Tracce\s*$", raw, flags=re.M)
    intro, rest = parts[0], parts[1]
    parts2 = re.split(r"^# Parte 2 — Soluzioni\s*$", rest, flags=re.M)
    tracce, soluzioni = parts2[0], parts2[1]
    sol_main, ricordare = re.split(r"^## Cosa ricordare\s*$", soluzioni, flags=re.M)

    conv = Conv()

    # intro: titolo, paragrafo, note, convenzioni
    ib = conv.blocks(intro)
    head_p = next(h for t, h in ib if t == "p")
    note = next(h for t, h in ib if t == "quote")
    conv_blocks = [(t, h) for t, h in ib if t not in ("h1",)]
    # il primo paragrafo e la nota non entrano nella card
    skip = {head_p, note}
    card = "\n".join(h if t != "quote" else "" for t, h in conv_blocks if h not in skip and t != "quote")

    def sections(text, prefix):
        pieces = re.split(rf"^## ({prefix}.*)$", text, flags=re.M)
        res = []
        for k in range(1, len(pieces), 2):
            res.append((pieces[k].strip(), pieces[k + 1]))
        return res

    tr = sections(tracce, "Esercizio")
    so = sections(sol_main, "Soluzione")

    body = []
    for n, ((tt, tb), (st, sb)) in enumerate(zip(tr, so), start=1):
        m = re.match(r"Esercizio \d+ — (.*) \(tipologia ([A-E])\)", tt)
        title, tip = m.group(1), m.group(2)
        body.append(f'<h2 id="es{n}">Esercizio {n} — {title} <span class="badge">Tipologia {tip}</span></h2>')
        trace_html = render_blocks(conv, conv.blocks(tb), figs_before_list=TRACE_FIGS[n])
        body.append(f'<div class="card">{trace_html}</div>')
        sol_html = render_blocks(conv, conv.blocks(sb), figs_by_heading=SOL_FIGS[n])
        body.append(f'<details class="sol"><summary>Soluzione dell\'Esercizio {n}</summary>'
                    f'<div class="body">{sol_html}</div></details>')

    rb = conv.blocks(ricordare)
    ric = "\n".join(h for t, h in rb)
    body.append(f'<div class="card"><h3 style="margin-top:0">Cosa ricordare</h3>{ric}</div>')

    head = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pseudoesercizi prima prova, serie 2</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>{g1.CSS}</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <h1>Pseudoesercizi sul modello della prima prova intercorso — serie 2</h1>
  <p>Architettura dei Sistemi Integrati — LM Ingegneria Informatica, UNINA</p>
  <p>{head_p[3:-4]}</p>
</header>
<nav class="toc">
  <a href="#es1">Es. 1 · porte</a>
  <a href="#es2">Es. 2 · cammino</a>
  <a href="#es3">Es. 3 · Elmore</a>
  <a href="#es4">Es. 4 · ottimo</a>
  <a href="#es5">Es. 5 · ripetitori</a>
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
