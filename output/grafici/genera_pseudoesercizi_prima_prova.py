# -*- coding: utf-8 -*-
"""
Genera output/pseudoesercizi-prima-prova.html (file HTML autonomo).

Le figure sono SVG inline create qui sotto con funzioni di disegno minime
(🧩 figure e dati inventati sul modello della prima prova intercorso).
Contenuto: stesso testo di wiki/esame/pseudoesercizi-prima-prova.md.

Uso:  python genera_pseudoesercizi_prima_prova.py
"""
import math
import re
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "pseudoesercizi-prima-prova.html"


# --------------------------------------------------------------------------
# Primitive SVG
# --------------------------------------------------------------------------
def T(x, y, s, cls="t", anchor="start", extra=""):
    """Testo con pedici: 'C_{go}' o 'W_o' diventano tspan abbassati."""
    parts = re.split(r"(_\{[^}]*\}|_[A-Za-z0-9])", s)
    out, lowered = [], False
    for p in parts:
        if not p:
            continue
        if p.startswith("_"):
            sub = p[2:-1] if p.startswith("_{") else p[1:]
            out.append(f'<tspan dy="3" font-size="75%">{sub}</tspan>')
            lowered = True
        else:
            if lowered:
                out.append(f'<tspan dy="-3">{p}</tspan>')
                lowered = False
            else:
                out.append(p)
    return (f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}" {extra}>'
            + "".join(out) + "</text>")


def line(x1, y1, x2, y2, cls="ln"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}"/>'


def poly(pts, cls="ln"):
    return f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" class="{cls}"/>'


def dot(x, y, r=3):
    return f'<circle cx="{x}" cy="{y}" r="{r}" class="dot"/>'


def rect(x, y, w, h, cls="bx", rx=7):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>'


def arrow(x1, y1, x2, y2, cls="ln"):
    ang = math.atan2(y2 - y1, x2 - x1)
    a = 7
    p1 = (x2 - a * math.cos(ang - 0.45), y2 - a * math.sin(ang - 0.45))
    p2 = (x2 - a * math.cos(ang + 0.45), y2 - a * math.sin(ang + 0.45))
    return (line(x1, y1, x2, y2, cls)
            + f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" class="arw"/>')


def zig(x1, x2, y, cls="ln"):
    n, amp = 6, 6
    step = (x2 - x1 - 20) / n
    pts = [(x1, y), (x1 + 10, y)]
    for i in range(n):
        pts.append((x1 + 10 + step * (i + 0.5), y + (-amp if i % 2 == 0 else amp)))
    pts.append((x1 + 10 + step * n, y))
    pts.append((x2, y))
    return poly(pts, cls)


def ground(x, y):
    return (line(x, y, x, y + 4)
            + line(x - 9, y + 4, x + 9, y + 4)
            + line(x - 6, y + 8, x + 6, y + 8)
            + line(x - 3, y + 12, x + 3, y + 12))


def cap_down(x, y_top, y_plate, y_gnd):
    return (line(x, y_top, x, y_plate)
            + line(x - 10, y_plate, x + 10, y_plate)
            + line(x - 10, y_plate + 6, x + 10, y_plate + 6)
            + line(x, y_plate + 6, x, y_gnd)
            + ground(x, y_gnd))


def svg(w, h, body, label):
    return (f'<svg class="fig" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')


# MOS: xt = x dei terminali drain/source; y = estremo superiore; altezza 60
def mos(xt, y, kind, gate, wlab, gate_side="left"):
    cx = xt - 14
    g = []
    g.append(line(cx, y + 10, cx, y + 50, "ln"))                 # canale
    g.append(poly([(cx, y + 10), (xt, y + 10), (xt, y)], "ln"))   # terminale alto
    g.append(poly([(cx, y + 50), (xt, y + 50), (xt, y + 60)], "ln"))  # terminale basso
    g.append(line(cx - 7, y + 14, cx - 7, y + 46, "ln"))         # piastra di gate
    if kind == "p":
        g.append(f'<circle cx="{cx-11}" cy="{y+30}" r="3.5" class="gt"/>')
        g.append(line(cx - 14.5, y + 30, cx - 36, y + 30, "ln"))
    else:
        g.append(line(cx - 7, y + 30, cx - 36, y + 30, "ln"))
    g.append(T(cx - 42, y + 34, gate, "t tb", "end"))
    g.append(T(xt + 9, y + 34, wlab, "ta tb"))
    return "".join(g)


def rails_label(x, y, s, anchor="start"):
    return T(x, y, s, "tm", anchor)


# --------------------------------------------------------------------------
# Figure
# --------------------------------------------------------------------------
def fig_oai21():
    xl, xr, xc = 110, 230, 170
    b = []
    b.append(line(70, 15, 280, 15, "ln"))
    b.append(rails_label(66, 19, "V_{DD}", "end"))
    # pull-up: A,B in serie a sinistra, C a destra
    b.append(line(xl, 15, xl, 30)); b.append(mos(xl, 30, "p", "A", "4W_o"))
    b.append(mos(xl, 90, "p", "B", "4W_o"))
    b.append(line(xr, 15, xr, 60)); b.append(mos(xr, 60, "p", "C", "2W_o"))
    b.append(line(xl, 150, xl, 175)); b.append(line(xr, 120, xr, 175))
    b.append(line(xl, 175, xr, 175)); b.append(dot(xc, 175))
    b.append(arrow(xc, 175, 320, 175)); b.append(T(326, 179, "Y", "t tb"))
    # pull-down: A||B poi C in serie
    b.append(line(xl, 175, xl, 190)); b.append(mos(xl, 190, "n", "A", "2W_o"))
    b.append(line(xr, 175, xr, 190)); b.append(mos(xr, 190, "n", "B", "2W_o"))
    b.append(line(xl, 250, xl, 262)); b.append(line(xr, 250, xr, 262))
    b.append(line(xl, 262, xr, 262)); b.append(dot(xc, 262))
    b.append(line(xc, 262, xc, 275)); b.append(mos(xc, 275, "n", "C", "2W_o"))
    b.append(line(xc, 335, xc, 345)); b.append(ground(xc, 345))
    b.append(T(318, 100, "pull-up", "tm"))
    b.append(T(318, 235, "pull-down", "tm"))
    return svg(410, 375, "".join(b), "Schema a transistor dell'OAI21 con le larghezze dei MOS")


def fig_aoi21():
    xl, xr, xc = 110, 230, 170
    b = []
    b.append(line(70, 15, 280, 15, "ln"))
    b.append(rails_label(66, 19, "V_{DD}", "end"))
    # pull-up: A||B poi C
    b.append(line(xl, 15, xl, 30)); b.append(mos(xl, 30, "p", "A", "4W_o"))
    b.append(line(xr, 15, xr, 30)); b.append(mos(xr, 30, "p", "B", "4W_o"))
    b.append(line(xl, 90, xl, 100)); b.append(line(xr, 90, xr, 100))
    b.append(line(xl, 100, xr, 100)); b.append(dot(xc, 100))
    b.append(line(xc, 100, xc, 110)); b.append(mos(xc, 110, "p", "C", "4W_o"))
    b.append(line(xc, 170, xc, 180)); b.append(dot(xc, 180))
    b.append(line(xl, 180, xr, 180))
    b.append(arrow(xc, 180, 320, 180)); b.append(T(326, 184, "Y", "t tb"))
    # pull-down: A,B serie a sinistra, C a destra
    b.append(line(xl, 180, xl, 195)); b.append(mos(xl, 195, "n", "A", "2W_o"))
    b.append(mos(xl, 255, "n", "B", "2W_o"))
    b.append(line(xr, 180, xr, 210)); b.append(mos(xr, 210, "n", "C", "W_o"))
    b.append(line(xl, 315, xl, 330)); b.append(line(xr, 270, xr, 330))
    b.append(line(xl, 330, xr, 330)); b.append(dot(xc, 330))
    b.append(line(xc, 330, xc, 338)); b.append(ground(xc, 338))
    b.append(T(318, 100, "pull-up", "tm"))
    b.append(T(318, 265, "pull-down", "tm"))
    return svg(410, 370, "".join(b), "Schema a transistor dell'AOI21 con le larghezze dei MOS")


def fig_path_es2():
    b = []
    y, h = 55, 50
    items = [  # x, w, riga1, riga2, cin
        (10, 46, "X", "", None),
        (92, 100, "Inv 8×", "", "C_{in} = 8"),
        (252, 112, "Y_1  NAND2 4×", "g = 4/3", "C_{in} = 16/3"),
        (412, 112, "Y_2  NOR2 4×", "g = 5/3", "C_{in} = 20/3"),
        (572, 112, "Y_3  NAND2 6×", "g = 4/3", "C_{in} = 8"),
        (740, 150, "C_L = 24·C_{go}", "", None),
    ]
    for x, w, a, a2, c in items:
        cls = "bx gr" if a == "X" else "bx"
        b.append(rect(x, y, w, h, cls))
        if a2:
            b.append(T(x + w / 2, y + 22, a, "t tb", "middle"))
            b.append(T(x + w / 2, y + 40, a2, "tm", "middle"))
        else:
            b.append(T(x + w / 2, y + 30, a, "t tb", "middle"))
        if c:
            b.append(T(x + w / 2, y + h + 18, c, "ta", "middle"))
    xs = [(56, 92), (192, 252), (364, 412), (524, 572), (684, 740)]
    for x1, x2 in xs:
        b.append(arrow(x1, y + 25, x2, y + 25))
    # punto 3: inverter 1x in diramazione
    b.append(dot(388, y + 25))
    b.append(poly([(388, y + 25), (388, 165)], "ln dash amb"))
    b.append(rect(348, 165, 80, 36, "bx am"))
    b.append(T(388, 188, "Inv 1×", "t tb", "middle"))
    b.append(T(388, 222, "punto 3: carico in più C_{go}", "tw", "middle"))
    # punto 4: capacità del filo
    b.append(dot(222, y + 25))
    b.append(poly([(222, y + 25), (222, 130)], "ln dash amb"))
    b.append(f'<g class="amb">{line(212,130,232,130,"ln amb")}{line(212,137,232,137,"ln amb")}</g>')
    b.append(line(222, 137, 222, 150, "ln dash amb")); b.append(ground(222, 150))
    b.append(T(222, 192, "punto 4: C_w = 3·C_{go}", "tw", "middle"))
    return svg(920, 235, "".join(b), "Cammino X, inverter 8x, NAND2, NOR2, NAND2, carico CL")


def fig_bars_es2():
    data = [("Inv 8×", 1.6, ""), ("Y_1 NAND2", 4.0, ""), ("Y_2 NOR2", 4.8, ""),
            ("Y_3 NAND2", 9.6, "hi")]
    b = []
    x0, bw, scale = 120, 22, 36
    for i, (lab, v, c) in enumerate(data):
        y = 14 + i * (bw + 10)
        b.append(T(x0 - 10, y + 16, lab, "t", "end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{v*scale:.1f}" height="{bw}" rx="4" class="bar {c}"/>')
        b.append(T(x0 + v * scale + 8, y + 16, f"{v:.1f} ps  (f = {v/2.4:.2f})", "tm"))
    b.append(T(x0, 14 + 4 * (bw + 10) + 8, "Somma = 20.0 ps  (Σf = 25/3 ≈ 8.33,  t_{p0} = 2.4 ps)", "ta tb"))
    return svg(640, 190, "".join(b), "Ritardo di ciascuno stadio del cammino")


def fig_net_es3():
    b = []
    # driver
    b.append(rect(10, 120, 100, 50, "bx"))
    b.append(T(60, 142, "Y_1  10×", "t tb", "middle")); b.append(T(60, 160, "R_{DR} = 1 kΩ", "tm", "middle"))
    b.append(line(110, 145, 270, 145, "ln acc thick"))
    b.append(T(190, 134, "L_1 = 20 µm", "ta", "middle"))
    b.append(dot(270, 145, 4))
    b.append(poly([(270, 145), (270, 70), (570, 70)], "ln acc thick"))
    b.append(T(420, 60, "L_2 = 200 µm", "ta", "middle"))
    b.append(poly([(270, 145), (270, 230), (570, 230)], "ln acc thick"))
    b.append(T(420, 250, "L_3 = 150 µm", "ta", "middle"))
    b.append(rect(570, 45, 150, 50, "bx"))
    b.append(T(645, 67, "A: NAND2 4×", "t tb", "middle")); b.append(T(645, 85, "C_A = 1.6 fF", "tm", "middle"))
    b.append(rect(570, 205, 150, 50, "bx"))
    b.append(T(645, 227, "B: Inv 6×", "t tb", "middle")); b.append(T(645, 245, "C_B = 1.8 fF", "tm", "middle"))
    b.append(T(285, 142, "giunto J", "tm"))
    b.append(T(10, 285, "r = 2 Ω/µm,   c = 0.2 fF/µm,   W = 50 nm", "tm"))
    return svg(740, 300, "".join(b), "Rete ramificata: driver, filo L1, due rami L2 e L3")


def fig_pi_es3():
    b = []
    b.append(f'<circle cx="30" cy="100" r="14" class="bx"/>')
    b.append(T(30, 104, "V_{in}", "t", "middle"))
    b.append(line(44, 100, 70, 100)); b.append(zig(70, 150, 100)); b.append(line(150, 100, 250, 100))
    b.append(T(110, 82, "R_{DR} = 1 kΩ", "ta", "middle"))
    b.append(dot(250, 100, 4)); b.append(T(238, 118, "J", "t tb", "end"))
    b.append(cap_down(215, 100, 140, 200)); b.append(T(205, 168, "C_J = 39 fF", "tm", "end"))
    # ramo A
    b.append(poly([(250, 100), (250, 45), (300, 45)])); b.append(zig(300, 380, 45)); b.append(line(380, 45, 560, 45))
    b.append(T(340, 28, "R_2 = 400 Ω", "ta", "middle"))
    b.append(dot(560, 45, 4)); b.append(T(572, 40, "A", "t tb"))
    b.append(cap_down(560, 45, 110, 200)); b.append(T(572, 134, "21.6 fF", "tm"))
    # ramo B
    b.append(poly([(250, 100), (250, 155), (300, 155)])); b.append(zig(300, 380, 155)); b.append(line(380, 155, 450, 155))
    b.append(T(340, 176, "R_3 = 300 Ω", "ta", "middle"))
    b.append(dot(450, 155, 4)); b.append(T(462, 150, "B", "t tb"))
    b.append(cap_down(450, 155, 170, 200)); b.append(T(462, 186, "16.8 fF", "tm"))
    b.append(T(10, 232, "R_1 = 40 Ω è trascurata (4 % di R_{DR}):  il giunto J coincide con l'uscita del driver.", "tm"))
    return svg(640, 245, "".join(b), "Circuito equivalente a pi della rete ramificata")


def blocks(items, y, h=52):
    """Catena di blocchi; items: (x, w, titolo, riga2, sotto, classe)."""
    b = []
    for x, w, a, a2, c, cls in items:
        b.append(rect(x, y, w, h, cls))
        if a2:
            b.append(T(x + w / 2, y + 22, a, "t tb", "middle"))
            b.append(T(x + w / 2, y + 40, a2, "tm", "middle"))
        else:
            b.append(T(x + w / 2, y + 31, a, "t tb", "middle"))
        if c:
            b.append(T(x + w / 2, y + h + 18, c, "ta", "middle"))
    return b


def fig_chain_es4_traccia():
    b = []
    y = 40
    b += blocks([
        (10, 110, "Inv 3×", "g = 1", "C_{in} = 3·C_{go}", "bx"),
        (200, 130, "FA₁  ?×", "g = 2", "C_{in} = ?", "bx am"),
        (410, 130, "FA₂  ?×", "g = 2", "C_{in} = ?", "bx am"),
        (620, 130, "C_L", "", "= 48·C_{go}", "bx gr"),
    ], y)
    for x1, x2 in [(120, 200), (330, 410), (540, 620)]:
        b.append(arrow(x1, y + 26, x2, y + 26))
    b.append(T(160, y - 6, "h = ?", "tw", "middle"))
    b.append(T(370, y - 6, "h = ?", "tw", "middle"))
    b.append(T(580, y - 6, "h = ?", "tw", "middle"))
    b.append(T(10, 150, "Incognite: F, n, f_{opt}, le due taglie e il ritardo.  C_{in} del FA 1× = 2·C_{go}.", "tm"))
    return svg(770, 170, "".join(b), "Catena invertitore 3x, due full-adder, carico 48 Cgo")


def fig_chain_es4_sol():
    b = []
    # riga 1: caso libero
    y = 36
    b.append(T(10, 24, "Caso libero (punto 1):  f = 4 in ogni stadio,  T_p = 12·t_{p0} = 28.8 ps", "ta tb"))
    b += blocks([
        (10, 110, "Inv 3×", "f = 4", "C_{in} = 3", "bx"),
        (200, 130, "FA₁  6×", "f = 4", "C_{in} = 12", "bx"),
        (410, 130, "FA₂  12×", "f = 4", "C_{in} = 24", "bx"),
        (620, 130, "C_L", "", "= 48", "bx gr"),
    ], y + 12)
    for x1, x2, lab in [(120, 200, "h = 4"), (330, 410, "h = 2"), (540, 620, "h = 2")]:
        b.append(arrow(x1, y + 38, x2, y + 38))
        b.append(T((x1 + x2) / 2, y + 6, lab, "tw", "middle"))
    # riga 2: bloccato
    y2 = 170
    b.append(T(10, y2 - 32, "FA₂ bloccato a 8×  (C_{in} = 16):  sotto-percorsi,  T_p ≈ 12.53·t_{p0} = 30.1 ps", "ta tb"))
    b += blocks([
        (10, 110, "Inv 3×", "f ≈ 3.27", "C_{in} = 3", "bx"),
        (200, 130, "FA₁  ≈4.9×", "f ≈ 3.27", "C_{in} ≈ 9.8", "bx"),
        (410, 130, "FA₂  8×", "f = 6", "C_{in} = 16", "bx am"),
        (620, 130, "C_L", "", "= 48", "bx gr"),
    ], y2)
    for x1, x2, lab in [(120, 200, "h ≈ 3.27"), (330, 410, "h ≈ 1.63"), (540, 620, "h = 3")]:
        b.append(arrow(x1, y2 + 26, x2, y2 + 26))
        b.append(T((x1 + x2) / 2, y2 - 6 + 0, lab, "tw", "middle"))
    return svg(770, 270, "".join(b), "Dimensionamento dei full-adder: caso libero e caso bloccato")


def fig_wire_es5():
    b = []
    y = 70
    b.append(rect(10, y, 110, 50, "bx")); b.append(T(65, y + 22, "Inv 10×", "t tb", "middle"))
    b.append(T(65, y + 40, "R_{DR} = 1 kΩ", "tm", "middle"))
    b.append(rect(560, y, 110, 50, "bx")); b.append(T(615, y + 22, "Inv 8×", "t tb", "middle"))
    b.append(T(615, y + 40, "C_L = 2 fF", "tm", "middle"))
    b.append(line(120, y + 25, 560, y + 25, "ln acc thick"))
    b.append(T(340, y + 14, "filo L_1  (R_T = r·L_1,  C_T = c·L_1)", "ta", "middle"))
    # diramazione al punto 3
    b.append(dot(540, y + 25, 3))
    b.append(poly([(540, y + 25), (540, y + 85), (660, y + 85)], "ln dash amb thick"))
    b.append(T(600, y + 76, "L_2 = 10 µm", "tw", "middle"))
    b.append(rect(660, y + 66, 80, 38, "bx am")); b.append(T(700, y + 90, "Inv 1×", "t tb", "middle"))
    b.append(T(340, y + 112, "punto 3: diramazione corta (solo capacità aggiuntiva)", "tw", "middle"))
    b.append(T(10, y - 30, "r = 2 Ω/µm,  c = 0.2 fF/µm,  C_{go} = 0.25 fF", "tm"))
    return svg(750, 215, "".join(b), "Invertitore 10x, filo L1, invertitore 8x e diramazione L2 su invertitore 1x")


# --------------------------------------------------------------------------
# Grafici di funzione
# --------------------------------------------------------------------------
def plot(f, xmin, xmax, ymin, ymax, xlabel, ylabel, hlines, marks, points,
         xt, yt, W=640, H=330):
    ml, mr, mt, mb = 62, 24, 16, 52
    pw, ph = W - ml - mr, H - mt - mb
    sx = lambda x: ml + (x - xmin) / (xmax - xmin) * pw
    sy = lambda y: mt + ph - (y - ymin) / (ymax - ymin) * ph
    b = []
    for v in yt:
        b.append(line(ml, f"{sy(v):.1f}", ml + pw, f"{sy(v):.1f}", "grid"))
        b.append(T(ml - 8, f"{sy(v)+4:.1f}", f"{v:g}", "tm", "end"))
    for v in xt:
        b.append(line(f"{sx(v):.1f}", mt, f"{sx(v):.1f}", mt + ph, "grid"))
        b.append(T(f"{sx(v):.1f}", mt + ph + 18, f"{v:g}", "tm", "middle"))
    b.append(line(ml, mt + ph, ml + pw, mt + ph, "ax"))
    b.append(line(ml, mt, ml, mt + ph, "ax"))
    b.append(T(ml + pw / 2, H - 8, xlabel, "t", "middle"))
    b.append(T(14, mt + ph / 2, ylabel, "t", "middle", f'transform="rotate(-90 14 {mt+ph/2})"'))
    n = 160
    pts = [(sx(xmin + (xmax - xmin) * i / n), sy(f(xmin + (xmax - xmin) * i / n))) for i in range(n + 1)]
    pts = [(round(x, 1), round(y, 1)) for x, y in pts if mt - 1 <= y <= mt + ph + 1]
    b.append(poly(pts, "curve"))
    for yv, lab, cls in hlines:
        b.append(line(ml, f"{sy(yv):.1f}", ml + pw, f"{sy(yv):.1f}", f"ln thin dash {cls}"))
        b.append(T(ml + 6, f"{sy(yv)-6:.1f}", lab, "tw" if cls == "amb" else "ta"))
    for xv, yv, lab in marks:
        b.append(line(f"{sx(xv):.1f}", f"{sy(yv):.1f}", f"{sx(xv):.1f}", mt + ph, "ln thin dash mut"))
        b.append(f'<circle cx="{sx(xv):.1f}" cy="{sy(yv):.1f}" r="4.5" class="mk"/>')
        b.append(T(f"{sx(xv):.1f}", mt + ph - 6, lab, "t tb", "middle"))
    for xv, yv, lab, pos in points:
        b.append(f'<circle cx="{sx(xv):.1f}" cy="{sy(yv):.1f}" r="4" class="pt"/>')
        dx, anchor = (8, "start") if pos == "r" else (-8, "end")
        b.append(T(f"{sx(xv)+dx:.1f}", f"{sy(yv)-8:.1f}", lab, "tm", anchor))
    return svg(W, H, "".join(b), ylabel + " in funzione di " + xlabel)


def fig_plot_es5():
    # guadagno di un ripetitore, tau(1)-tau(2), con la diramazione in fondo (C_b = 2.25 fF)
    f = lambda L: (0.1 * L * L + 2.25 * L - 2000) / 1000.0
    return plot(f, 0, 320, -3, 10, "lunghezza del filo L (µm)", "τ(1) − τ(2) (ps)",
                [(0.0, "pareggio: sopra lo zero il ripetitore conviene", "mut")],
                [(130.6, 0.0, "131")],
                [(150, f(150), "150 µm: +0.59 ps", "l"), (300, f(300), "300 µm: +7.7 ps", "l")],
                [0, 50, 100, 150, 200, 250, 300], [-2, 0, 2, 4, 6, 8])


def fig_plot_es3():
    f = lambda L: 0.69 * (0.2 * L * L + 203.2 * L + 37400) / 1000.0
    return plot(f, 0, 300, 20, 90, "lunghezza L₂ (µm)", "t_p,A (ps)",
                [(70.0, "vincolo t_p ≤ 70 ps", "amb")],
                [(252.5, 70.0, "252")],
                [(200, f(200), "L₂ = 200 µm: 59.4 ps", "l")],
                [0, 50, 100, 150, 200, 250, 300], [20, 40, 59.4, 70, 90])


# --------------------------------------------------------------------------
# Contenuto
# --------------------------------------------------------------------------
FIG = {
    "OAI21": fig_oai21(), "AOI21": fig_aoi21(),
    "PATH2": fig_path_es2(), "BARS2": fig_bars_es2(),
    "NET3": fig_net_es3(), "PI3": fig_pi_es3(), "PLOT3": fig_plot_es3(),
    "CHAIN4": fig_chain_es4_traccia(), "CHAIN4S": fig_chain_es4_sol(),
    "WIRE5": fig_wire_es5(), "PLOT5": fig_plot_es5(),
}

CSS = r"""
:root{
  --bg:#f5f6f8; --card:#ffffff; --ink:#1b1f24; --muted:#5b6470; --line:#d7dce3;
  --accent:#0b6bcb; --accent2:#b45309; --soft:#eaf2fc; --softamb:#fdf1e1; --ok:#0f7b45;
  --code:#eef0f3;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --bg:#12151a; --card:#1a1f26; --ink:#e8ebef; --muted:#9aa4b2; --line:#2b333d;
    --accent:#6cb2ff; --accent2:#f2b45b; --soft:#1b2a3a; --softamb:#33281a; --ok:#5fd49a;
    --code:#222a33;
  }
}
:root[data-theme="dark"]{
  --bg:#12151a; --card:#1a1f26; --ink:#e8ebef; --muted:#9aa4b2; --line:#2b333d;
  --accent:#6cb2ff; --accent2:#f2b45b; --soft:#1b2a3a; --softamb:#33281a; --ok:#5fd49a;
  --code:#222a33;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);
  font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:980px;margin:0 auto;padding:0 16px 64px}
header.top{padding:36px 0 12px}
header.top h1{font-size:clamp(1.6rem,4vw,2.2rem);line-height:1.2;margin:0 0 8px}
header.top p{margin:4px 0;color:var(--muted)}
nav.toc{position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 0;
  display:flex;flex-wrap:wrap;gap:8px;align-items:center;border-bottom:1px solid var(--line)}
nav.toc a{padding:5px 12px;border:1px solid var(--line);border-radius:999px;color:var(--ink);
  text-decoration:none;font-size:.9rem;background:var(--card)}
nav.toc a:hover{border-color:var(--accent);color:var(--accent)}
nav.toc button{margin-left:auto}
button{font:inherit;font-size:.88rem;padding:5px 12px;border-radius:8px;border:1px solid var(--line);
  background:var(--card);color:var(--ink);cursor:pointer}
button:hover{border-color:var(--accent);color:var(--accent)}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:16px 0}
.note{border-left:4px solid var(--accent2);background:var(--softamb);padding:10px 14px;border-radius:0 10px 10px 0;margin:14px 0;font-size:.95rem}
.info{border-left:4px solid var(--accent);background:var(--soft);padding:10px 14px;border-radius:0 10px 10px 0;margin:14px 0;font-size:.95rem}
h2{font-size:1.45rem;margin:40px 0 4px;scroll-margin-top:70px}
h3{font-size:1.1rem;margin:22px 0 6px}
h4{font-size:1rem;margin:16px 0 4px;color:var(--accent)}
.badge{display:inline-block;font-size:.78rem;font-weight:600;padding:2px 10px;border-radius:999px;
  background:var(--soft);color:var(--accent);border:1px solid var(--accent);vertical-align:middle;margin-left:8px}
ol.q{padding-left:1.3rem}
ol.q li{margin:6px 0}
table{border-collapse:collapse;width:100%;font-size:.93rem;margin:10px 0}
th,td{border:1px solid var(--line);padding:6px 10px;text-align:left;vertical-align:top}
th{background:var(--soft)}
figure{margin:16px 0;text-align:center}
figcaption{font-size:.88rem;color:var(--muted);margin-top:4px}
svg.fig{width:100%;height:auto;max-width:760px;display:block;margin:0 auto}
.two{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media (max-width:700px){.two{grid-template-columns:1fr}}
details.sol{border:1px solid var(--line);border-radius:12px;background:var(--card);margin:14px 0}
details.sol>summary{cursor:pointer;padding:12px 16px;font-weight:600;color:var(--ok);list-style:none}
details.sol>summary::-webkit-details-marker{display:none}
details.sol>summary::before{content:"▸ ";}
details.sol[open]>summary::before{content:"▾ ";}
details.sol .body{padding:2px 20px 14px;border-top:1px solid var(--line)}
.eq{overflow-x:auto;margin:6px 0}
.src{font-size:.88rem;color:var(--muted);border-left:3px solid var(--line);padding-left:10px;margin:8px 0}
.chk{font-size:.93rem;color:var(--muted)}
code{background:var(--code);padding:1px 5px;border-radius:5px;font-size:.9em}
.katex{font-size:1.04em}
.katex-display{margin:.7em 0}
/* SVG */
svg.fig .ln{stroke:var(--ink);stroke-width:1.6;fill:none;stroke-linecap:round;stroke-linejoin:round}
svg.fig .ln.thin{stroke-width:1.1}
svg.fig .ln.thick{stroke-width:3}
svg.fig .ln.dash{stroke-dasharray:6 4}
svg.fig .ln.acc{stroke:var(--accent)}
svg.fig .ln.amb{stroke:var(--accent2)}
svg.fig .ln.mut{stroke:var(--muted)}
svg.fig .arw{fill:var(--ink)}
svg.fig .bx{fill:var(--soft);stroke:var(--accent);stroke-width:1.4}
svg.fig .bx.gr{fill:var(--card);stroke:var(--muted);stroke-dasharray:5 4}
svg.fig .bx.am{fill:var(--softamb);stroke:var(--accent2)}
svg.fig .dot{fill:var(--ink)}
svg.fig .gt{fill:var(--card);stroke:var(--ink);stroke-width:1.4}
svg.fig .t,svg.fig .tm,svg.fig .ta,svg.fig .tw{font:13px system-ui,-apple-system,"Segoe UI",sans-serif}
svg.fig .t{fill:var(--ink)} svg.fig .tm{fill:var(--muted);font-size:12px}
svg.fig .ta{fill:var(--accent)} svg.fig .tw{fill:var(--accent2)}
svg.fig .tb{font-weight:600}
svg.fig .bar{fill:var(--accent)} svg.fig .bar.hi{fill:var(--accent2)}
svg.fig .grid{stroke:var(--line);stroke-width:1}
svg.fig .ax{stroke:var(--muted);stroke-width:1.4}
svg.fig .curve{stroke:var(--accent);stroke-width:2.4;fill:none}
svg.fig .mk{fill:var(--accent2);stroke:var(--card);stroke-width:1.5}
svg.fig .pt{fill:var(--accent);stroke:var(--card);stroke-width:1.5}
@media print{
  nav.toc,.noprint{display:none}
  details.sol{break-inside:avoid}
  body{background:#fff}
}
"""

HEAD = r"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pseudoesercizi prima prova</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>@@CSS@@</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <h1>Pseudoesercizi sul modello della prima prova intercorso</h1>
  <p>Architettura dei Sistemi Integrati — LM Ingegneria Informatica, UNINA</p>
  <p>Cinque esercizi nuovi, uno per ciascuna tipologia A–E, con figure e soluzioni passo-passo.</p>
</header>
<nav class="toc">
  <a href="#es1">Es. 1 · porta complessa</a>
  <a href="#es2">Es. 2 · cammino</a>
  <a href="#es3">Es. 3 · Elmore</a>
  <a href="#es4">Es. 4 · ottimo</a>
  <a href="#es5">Es. 5 · ripetitori</a>
  <button type="button" id="toggle" class="noprint">Apri tutte le soluzioni</button>
</nav>

<div class="note">
  🧩 Esercizi e dati numerici <strong>inventati</strong> sul modello della prova (non vengono dai PDF del corso);
  le formule sono quelle del corso (Lez004, Lez005, Lez008). Prova a svolgere ogni esercizio
  <em>prima</em> di aprire la soluzione.
</div>

<div class="card">
  <h3 style="margin-top:0">Convenzioni comuni</h3>
  <ul>
    <li>Invertitore di riferimento: NMOS $W_o$, PMOS $2W_o$, resistenza $R_o$, capacità d'ingresso $C_{go}=3\,C'_{ox}W_oL$.</li>
    <li>Una cella «$k\times$» ha $C_{in}=k\,g\,C_{go}$ e resistenza di uscita $R_o/k$.</li>
    <li>Logical effort: invertitore $g=1$, NAND2 $g=4/3$, NOR2 $g=5/3$; full-adder (ingresso di riporto) $g_{C_{in}}=2$ con $C_{in}=2\,C_{go}$ per la cella 1×. Ritardo di uno stadio $t_p=t_{p0}\,g\,h$, con $t_{p0}=0.69\,R_oC_{go}$.</li>
    <li>Fili: $R=R_\square L/W$, $C=c\,L$, modello a π; una resistenza si trascura se $\lesssim 20\,\%$ di $R_{driver}$. Elmore: $\tau_i=\sum_k C_kR_{k,i}$, $t_p\approx0.69\,\tau_i$.</li>
    <li>Unità utili: $1\ \Omega\cdot1\ \text{fF}=1\ \text{fs}$, quindi $1\ \text{k}\Omega\cdot1\ \text{fF}=1\ \text{ps}$.</li>
  </ul>
  <table>
    <tr><th>#</th><th>Tipologia</th><th>Cosa si chiede</th></tr>
    <tr><td>1</td><td>A — porta complessa</td><td>larghezze dei MOS, $g$ degli ingressi, capacità d'ingresso</td></tr>
    <tr><td>2</td><td>B — ritardo di un cammino</td><td>$t_p$ con $t_p=t_{p0}\,g\,h$, carichi aggiuntivi</td></tr>
    <tr><td>3</td><td>C — rete ramificata</td><td>$R_i$, $C_i$, circuito a π, Elmore, domanda inversa</td></tr>
    <tr><td>4</td><td>D — dimensionamento ottimo</td><td>$F$, $f_{opt}$, taglie; cella bloccata, buffer, percorso multiplo</td></tr>
    <tr><td>5</td><td>E — ripetitori</td><td>$\tfrac12R_TC_T>2R_{driver}C_L$, $K^*$, lunghezza critica</td></tr>
  </table>
</div>
"""

ES1 = r"""
<h2 id="es1">Esercizio 1 — Porta complessa <span class="badge">Tipologia A</span></h2>
<div class="card">
  <p>Si considera la porta
  $$Y=\overline{(A+B)\cdot C}$$
  (un OAI21), realizzata in CMOS completo. I MOS sono dimensionati in modo che, <strong>nel caso peggiore</strong>,
  la porta abbia la stessa resistenza equivalente dell'invertitore di riferimento (NMOS $W_o$, PMOS $2W_o$).
  Si sa che $C_{go}=0.3\ \text{fF}$.</p>
  <ol class="q">
    <li>Disegna la rete di pull-down e quella di pull-up e indica la larghezza di ogni MOS in funzione di $W_o$.</li>
    <li>Calcola il logical effort $g$ dei tre ingressi $A$, $B$, $C$.</li>
    <li>Calcola la capacità d'ingresso di ciascun ingresso in fF.</li>
    <li>Quale ingresso carica meno lo stadio precedente? Dove colleghi il segnale che arriva per ultimo?</li>
    <li><em>Variante:</em> ripeti i punti 1–3 per $Y=\overline{A\cdot B+C}$ (AOI21).</li>
  </ol>
</div>
<details class="sol"><summary>Soluzione dell'Esercizio 1</summary><div class="body">
  <div class="src">📄 Metodo: dimensionamento nel caso peggiore (Lez004 pp. 25–28); $g=C_{in}/C_{go}$ (Lez005 p. 7).</div>
  <h4>Punto 1 — reti e larghezze</h4>
  <ul>
    <li><strong>Pull-down:</strong> l'uscita è 0 quando $(A+B)\,C=1$: il parallelo $A\parallel B$ è in <strong>serie</strong> a $C$.</li>
    <li><strong>Pull-up (duale):</strong> $A$ e $B$ in <strong>serie</strong>, e questa serie in <strong>parallelo</strong> a $C$.</li>
  </ul>
  <div class="eq">$$
  \begin{aligned}
  \text{NMOS (tutti):}\quad & \text{cammino peggiore} = 2\text{ NMOS in serie} \Rightarrow W_N = 2\,W_o && R\propto 1/W,\ 2\text{ in serie}\to W\text{ doppia}\\
  \text{PMOS } A,B:\quad & \text{cammino } A\text{–}B = 2\text{ PMOS in serie} \Rightarrow W_P = 2\cdot 2W_o = 4\,W_o && \text{il PMOS di riferimento e' }2W_o\\
  \text{PMOS } C:\quad & \text{cammino da solo (1 PMOS)} \Rightarrow W_P = 2\,W_o && \text{in parallelo si considera il caso peggiore } k=1
  \end{aligned}
  $$</div>
  <figure>@@OAI21@@<figcaption>OAI21: pull-up in alto ($A$,$B$ in serie, $C$ in parallelo), pull-down in basso ($A\parallel B$ in serie a $C$), con le larghezze trovate.</figcaption></figure>
  <h4>Punto 2 — logical effort</h4>
  <div class="eq">$$
  \begin{aligned}
  C_{in,A} = C_{in,B} &= C'_{ox}L\,(2W_o + 4W_o) = 6\,C'_{ox}W_oL && \text{un NMOS e un PMOS per ingresso}\\
  g_A = g_B &= \frac{6\,C'_{ox}W_oL}{3\,C'_{ox}W_oL} = 2 && \text{divido per } C_{go}=3C'_{ox}W_oL\\
  C_{in,C} &= C'_{ox}L\,(2W_o + 2W_o) = 4\,C'_{ox}W_oL\\
  g_C &= \frac{4}{3}
  \end{aligned}
  $$</div>
  <p class="chk"><strong>Sanity check:</strong> $g_C=4/3$ è quello della NAND2; $g_A=g_B=2$ è maggiore perché hanno due MOS in serie sia sopra sia sotto. Corrisponde ai valori tabulati dell'OAI21.</p>
  <h4>Punto 3 — capacità in fF</h4>
  <p>Da $C_{go}=3\,C'_{ox}W_oL=0.3\ \text{fF}$ si ottiene $C'_{ox}W_oL=0.1\ \text{fF}$.</p>
  <div class="eq">$$C_{in,A}=C_{in,B}=6\cdot0.1\ \text{fF}=0.6\ \text{fF}\;(=2\,C_{go}),\qquad C_{in,C}=4\cdot0.1\ \text{fF}=0.4\ \text{fF}\;(=\tfrac43 C_{go})$$</div>
  <h4>Punto 4 — ragionamento</h4>
  <ul>
    <li>L'ingresso $C$ ha il $g$ più basso ($4/3$), quindi <strong>carica meno lo stadio precedente</strong>.</li>
    <li>🧩 ❓ Il segnale che arriva per ultimo si collega al MOS <strong>più vicino all'uscita</strong> della pila: quando commuta, i nodi interni sono già nello stato giusto e si carica solo la capacità d'uscita. È la stessa ipotesi dell'Es. 1 della prova, non ancora confermata col docente.</li>
  </ul>
  <h4>Punto 5 — variante AOI21</h4>
  <p>$Y=\overline{A\,B+C}$: pull-down $(A\text{ serie }B)\parallel C$; pull-up $(A\parallel B)$ in serie a $C$.</p>
  <div class="eq">$$
  \begin{aligned}
  &\text{NMOS } A,B:\ 2W_o\ (\text{2 in serie}),\qquad \text{NMOS } C:\ W_o\ (\text{da solo})\\
  &\text{PMOS } A,B,C:\ 4W_o\ (\text{cammino } A\text{ o }B \text{ in serie con } C)\\
  &C_{in,A}=C_{in,B}=(2+4)\cdot0.1=0.6\ \text{fF}\ \Rightarrow\ g_A=g_B=2\\
  &C_{in,C}=(1+4)\cdot0.1=0.5\ \text{fF}\ \Rightarrow\ g_C=\tfrac53
  \end{aligned}
  $$</div>
  <figure>@@AOI21@@<figcaption>AOI21: la rete duale, con $A$,$B$ in parallelo in serie a $C$ nel pull-up.</figcaption></figure>
  <p class="chk"><strong>Sanity check:</strong> $g_C=5/3$ è quello della NOR2, coerente con il fatto che $C$ vede una serie di due PMOS larghi.</p>
  <p class="chk"><strong>Ipotesi:</strong> $L$ minima per tutti, mobilità del PMOS pari a metà di quella dell'NMOS.</p>
</div></details>
"""

ES2 = r"""
<h2 id="es2">Esercizio 2 — Ritardo di un cammino <span class="badge">Tipologia B</span></h2>
<div class="card">
  <p>Il segnale parte da $X$ e attraversa, nell'ordine: un invertitore <strong>8×</strong>, una <strong>NAND2 4×</strong> ($Y_1$),
  una <strong>NOR2 4×</strong> ($Y_2$), una <strong>NAND2 6×</strong> ($Y_3$), e carica $C_L=24\,C_{go}$.
  Dati: $t_{p0}=2.4\ \text{ps}$, $C_{go}=0.35\ \text{fF}$.</p>
  <figure>@@PATH2@@<figcaption>Il cammino con le capacità d'ingresso (in unità di $C_{go}$). Tratteggiate in arancione le due modifiche dei punti 3 e 4.</figcaption></figure>
  <ol class="q">
    <li>Calcola il ritardo $t_{p,X\to C_L}$ e indica quale stadio è il più lento.</li>
    <li>Ricava la resistenza $R_o$ dell'invertitore di riferimento e quella dell'invertitore 8×.</li>
    <li>All'uscita di $Y_1$ (ingresso di $Y_2$) è collegato anche un invertitore <strong>1×</strong>. Come cambia il ritardo del cammino? <em>(Solo questa modifica.)</em></li>
    <li>Tra l'invertitore 8× e $Y_1$ c'è un filo corto di capacità $C_w=3\,C_{go}$. Come cambia il ritardo rispetto al caso base? <em>(Solo questa modifica.)</em> Fino a quale resistenza il filo si può trattare come «solo capacità»?</li>
    <li>Ripeti il calcolo con <strong>entrambe</strong> le modifiche dei punti 3 e 4.</li>
  </ol>
</div>
<details class="sol"><summary>Soluzione dell'Esercizio 2</summary><div class="body">
  <div class="src">📄 $t_p=t_{p0}\,g\,h$ (Lez005 p. 7); somma dei ritardi degli stadi (Lez005 p. 15); $t_{p0}=0.69\,R_oC_{go}$ (Lez005 p. 4).</div>
  <h4>Capacità d'ingresso degli stadi (in unità di $C_{go}$)</h4>
  <div class="eq">$$
  \begin{aligned}
  C_{in,inv} &= 8\\
  C_{in,Y_1} &= 4\cdot\tfrac43 = \tfrac{16}{3}\approx 5.33 && k\,g\\
  C_{in,Y_2} &= 4\cdot\tfrac53 = \tfrac{20}{3}\approx 6.67\\
  C_{in,Y_3} &= 6\cdot\tfrac43 = 8\\
  C_L &= 24
  \end{aligned}
  $$</div>
  <h4>Punto 1 — ritardo del cammino</h4>
  <div class="eq">$$
  \begin{aligned}
  f_{inv} &= g\,h = 1\cdot\frac{16/3}{8} = \tfrac23 \approx 0.667 && \text{carico} = C_{in,Y_1}\\
  f_{Y_1} &= \tfrac43\cdot\frac{20/3}{16/3} = \tfrac43\cdot\tfrac54=\tfrac53\approx 1.667 && \text{carico} = C_{in,Y_2}\\
  f_{Y_2} &= \tfrac53\cdot\frac{8}{20/3} = \tfrac53\cdot\tfrac65=2 && \text{carico} = C_{in,Y_3}\\
  f_{Y_3} &= \tfrac43\cdot\frac{24}{8}=4 && \text{carico} = C_L\\[4pt]
  \sum f &= \tfrac23+\tfrac53+2+4=\tfrac{25}{3}\approx 8.33 \\
  t_p &= t_{p0}\sum f = 2.4\ \text{ps}\cdot\tfrac{25}{3} = 20.0\ \text{ps} && t_p=t_{p0}\sum_i g_ih_i
  \end{aligned}
  $$</div>
  <figure>@@BARS2@@<figcaption>Contributo di ogni stadio al ritardo totale. Lo stadio più lento è $Y_3$ ($f=4$): vede un carico 3 volte la propria capacità d'ingresso.</figcaption></figure>
  <h4>Punto 2 — resistenze</h4>
  <div class="eq">$$
  \begin{aligned}
  R_o &= \frac{t_{p0}}{0.69\,C_{go}} && \text{da } t_{p0}=0.69\,R_oC_{go}\\
  &= \frac{2.4\cdot10^{-12}\ \text{s}}{0.69\cdot0.35\cdot10^{-15}\ \text{F}} = \frac{2.4\cdot10^{-12}}{2.415\cdot10^{-16}}\ \Omega \approx 9.9\ \text{k}\Omega\\
  R_{inv\,8\times} &= \frac{R_o}{8}\approx 1.24\ \text{k}\Omega && R\propto 1/W
  \end{aligned}
  $$</div>
  <p class="chk"><strong>Sanity check:</strong> $R_o\approx10\ \text{k}\Omega$ è il valore usato negli esempi del corso.</p>
  <h4>Punto 3 — invertitore 1× su $Y_2$</h4>
  <p>Il carico di $Y_1$ aumenta di $C_{in,1\times}=C_{go}$ (cioè di $1$ nell'unità scelta):</p>
  <div class="eq">$$
  \begin{aligned}
  f_{Y_1}' &= \tfrac43\cdot\frac{20/3+1}{16/3}=\tfrac43\cdot\tfrac{23}{16}=\tfrac{23}{12}\approx1.917\\
  \Delta f &= \tfrac{23}{12}-\tfrac{20}{12}=\tfrac14 \;\Rightarrow\; \Delta t_p = 0.25\cdot 2.4\ \text{ps}=0.6\ \text{ps}\\
  t_p' &= 20.0+0.6=20.6\ \text{ps}
  \end{aligned}
  $$</div>
  <p>Si crea anche un secondo cammino (quello dell'invertitore 1×): il ritardo del circuito è quello del <strong>cammino più lento</strong>; la traccia non dà il carico dell'invertitore, quindi si confronta solo il cammino principale.</p>
  <h4>Punto 4 — filo corto sull'uscita dell'invertitore</h4>
  <p>Il filo è corto: la sua capacità si somma al carico.</p>
  <div class="eq">$$
  \begin{aligned}
  h_{inv}' &= \frac{16/3+3}{8}=\frac{25/3}{8}=\tfrac{25}{24}\approx1.042 && C_{in,Y_1}+C_w\\
  \Delta f &= \tfrac{25}{24}-\tfrac23=\tfrac{9}{24}=0.375 && g_{inv}=1\\
  t_p'' &= 20.0+0.375\cdot2.4=20.9\ \text{ps}
  \end{aligned}
  $$</div>
  <p>Con $C_w=3\,C_{go}=1.05\ \text{fF}$. Il filo si tratta come «solo capacità» finché $R_w\lesssim 20\,\%$ di $R_{driver}=1.24\ \text{k}\Omega$, cioè $R_w\lesssim 250\ \Omega$; oltre si passa a Elmore (Lez008 p. 28).</p>
  <h4>Punto 5 — entrambe le modifiche</h4>
  <div class="eq">$$\sum f=\tfrac{25}{3}+\tfrac14+\tfrac38=\tfrac{200+6+9}{24}=\tfrac{215}{24}\approx8.96\ \Rightarrow\ t_p=8.96\cdot2.4\ \text{ps}=21.5\ \text{ps}$$</div>
  <p>Gli effetti si sommano perché agiscono su stadi diversi.</p>
  <p class="chk"><strong>Ipotesi:</strong> ingressi con commutazione istantanea, parassiti interni alle porte trascurati, $g$ come da tabella.</p>
</div></details>
"""

ES3 = r"""
<h2 id="es3">Esercizio 3 — Rete di interconnessioni con diramazioni <span class="badge">Tipologia C</span></h2>
<div class="card">
  <p>La porta $Y_1$ (<strong>10×</strong>, $R_o=10\ \text{k}\Omega$) pilota un filo $L_1$ che si divide in due rami:
  $L_2$ verso la porta $A$ (una <strong>NAND2 4×</strong>) e $L_3$ verso l'invertitore $B$ (<strong>6×</strong>).
  Dati: $R_\square=0.1\ \Omega/\square$, $W=50\ \text{nm}$, $c=0.2\ \text{fF/}\mu\text{m}$, $C_{go}=0.3\ \text{fF}$,
  $L_1=20\ \mu\text{m}$, $L_2=200\ \mu\text{m}$, $L_3=150\ \mu\text{m}$.</p>
  <figure>@@NET3@@<figcaption>La rete: il driver pilota il filo $L_1$, che al giunto $J$ si divide nei rami $L_2$ (verso $A$) e $L_3$ (verso $B$).</figcaption></figure>
  <ol class="q">
    <li>Calcola $R_i$ e $C_i$ di ogni segmento.</li>
    <li>Quali resistenze si possono trascurare rispetto a quella del driver? (soglia 20 %)</li>
    <li>Disegna il circuito equivalente con i modelli a π.</li>
    <li>Calcola con Elmore $\tau$ e $t_p$ fino all'ingresso di $A$ e fino all'ingresso di $B$. Quale uscita è più lenta?</li>
    <li>Verifica quanto sbagli trascurando $R_1$.</li>
    <li><em>Domanda inversa:</em> qual è la <strong>massima lunghezza $L_2$</strong> per cui $t_{p,A}\le 70\ \text{ps}$?</li>
  </ol>
</div>
<details class="sol"><summary>Soluzione dell'Esercizio 3</summary><div class="body">
  <div class="src">📄 Elmore $\tau_i=\sum_k C_kR_{k,i}$ e $t_p\approx0.69\,\tau_i$ (Lez008 p. 28); esempio con più uscite (Lez008 p. 30); modello a π (Lez008 p. 33).</div>
  <h4>Punto 1 — $R_i$ e $C_i$</h4>
  <p>Resistenza per unità di lunghezza: $r=R_\square/W=0.1\ \Omega/0.05\ \mu\text{m}=2\ \Omega/\mu\text{m}$.</p>
  <div class="eq">$$
  \begin{aligned}
  R_1&=2\cdot20=40\ \Omega, & C_1&=0.2\cdot20=4\ \text{fF}\\
  R_2&=2\cdot200=400\ \Omega, & C_2&=0.2\cdot200=40\ \text{fF}\\
  R_3&=2\cdot150=300\ \Omega, & C_3&=0.2\cdot150=30\ \text{fF}
  \end{aligned}
  $$</div>
  <p class="chk">Controllo: $L_1/W=20\ \mu\text{m}/50\ \text{nm}=400$ quadrati → $0.1\cdot400=40\ \Omega$ ✓. Carichi: $C_A=\tfrac{16}{3}\cdot0.3=1.6\ \text{fF}$ (NAND2 4×: $4\cdot\tfrac43\,C_{go}$), $C_B=6\cdot0.3=1.8\ \text{fF}$ (invertitore 6×). Driver: $R_{DR}=R_o/10=1\ \text{k}\Omega$.</p>
  <h4>Punto 2 — resistenze trascurabili</h4>
  <div class="eq">$$\frac{R_1}{R_{DR}}=\frac{40}{1000}=4\,\%\ll20\,\% \;\Rightarrow\; R_1 \text{ trascurata};\qquad \frac{R_2}{R_{DR}}=40\,\%,\ \ \frac{R_3}{R_{DR}}=30\,\% \;\Rightarrow\; \text{si mantengono}$$</div>
  <h4>Punto 3 — circuito equivalente</h4>
  <p>Ogni segmento è un π ($R_i$ al centro, $C_i/2$ ai due estremi). Con $R_1$ trascurata, il giunto $J$ coincide con l'uscita del driver.</p>
  <table>
    <tr><th>Nodo</th><th>Capacità</th><th>Valore</th></tr>
    <tr><td>$J$ (giunto)</td><td>$C_1/2+C_1/2+C_2/2+C_3/2$</td><td>$4+20+15=39\ \text{fF}$</td></tr>
    <tr><td>$A$ (fine ramo 2)</td><td>$C_2/2+C_A$</td><td>$20+1.6=21.6\ \text{fF}$</td></tr>
    <tr><td>$B$ (fine ramo 3)</td><td>$C_3/2+C_B$</td><td>$15+1.8=16.8\ \text{fF}$</td></tr>
  </table>
  <figure>@@PI3@@<figcaption>Circuito equivalente: $R_{DR}$ tra sorgente e $J$, $R_2$ tra $J$ e $A$, $R_3$ tra $J$ e $B$.</figcaption></figure>
  <h4>Punto 4 — Elmore</h4>
  <div class="eq">$$
  \begin{aligned}
  \tau_A&=R_{DR}\,C_J+(R_{DR}+R_2)\,C_A^{tot}+R_{DR}\,C_B^{tot} && \text{resistenza in comune con } A\text{ per ogni nodo}\\
  &=R_{DR}\,(C_1+C_2+C_3+C_A+C_B)+R_2\Bigl(\tfrac{C_2}{2}+C_A\Bigr) && \text{raccolgo } R_{DR}\\
  &=1000\,\Omega\cdot77.4\ \text{fF}+400\,\Omega\cdot21.6\ \text{fF} && 4+40+30+1.6+1.8=77.4\\
  &=77.40\ \text{ps}+8.64\ \text{ps}=86.04\ \text{ps}\\
  t_{p,A}&\approx0.69\cdot86.04\ \text{ps}=59.4\ \text{ps}\\[6pt]
  \tau_B&=R_{DR}\,(C_1+C_2+C_3+C_A+C_B)+R_3\Bigl(\tfrac{C_3}{2}+C_B\Bigr)=77.40+300\cdot16.8\cdot10^{-3}\ \text{ps}\\
  &=77.40+5.04=82.44\ \text{ps}\\
  t_{p,B}&\approx0.69\cdot82.44\ \text{ps}=56.9\ \text{ps}
  \end{aligned}
  $$</div>
  <p>(uso $1\ \Omega\cdot1\ \text{fF}=1\ \text{fs}$). L'uscita <strong>$A$ è la più lenta</strong> (59.4 ps contro 56.9 ps): ha il ramo più lungo e resistivo, $R_2C^{tot}_A$ è il termine in più.</p>
  <p class="chk"><strong>Sanity check:</strong> il termine $R_{DR}\cdot C_{tot}$ ($77.4\ \text{ps}$) domina: il ritardo è determinato soprattutto dalla capacità totale vista dal driver, come negli esempi della Lezione 8.</p>
  <h4>Punto 5 — errore trascurando $R_1$</h4>
  <p>Se si tiene $R_1$, tutte le capacità a valle di $R_1$ lo vedono in serie al driver:</p>
  <div class="eq">$$\Delta\tau_A=R_1\Bigl(\tfrac{C_1}{2}+\tfrac{C_2}{2}+\tfrac{C_3}{2}+\tfrac{C_2}{2}+C_A+\tfrac{C_3}{2}+C_B\Bigr)=40\,\Omega\cdot75.4\ \text{fF}=3.0\ \text{ps}$$</div>
  <p>cioè $3.0/86.0\approx3.5\,\%$ di $\tau_A$: coerente con il rapporto $R_1/R_{DR}=4\,\%$, quindi trascurare $R_1$ è lecito.</p>
  <h4>Punto 6 — domanda inversa su $L_2$</h4>
  <p>$R_2=2L_2$ [Ω], $C_2=0.2L_2$ [fF] con $L_2$ in µm; le grandezze che non dipendono da $L_2$ sommano $C_1+C_3+C_A+C_B=37.4\ \text{fF}$.</p>
  <div class="eq">$$
  \begin{aligned}
  \tau_A(L_2)&=R_{DR}\,(37.4+0.2L_2)+2L_2\,(0.1L_2+1.6) && \text{in fs, con } R_{DR}=1000\,\Omega\\
  &=0.2\,L_2^2+203.2\,L_2+37\,400\ \text{fs} && \text{raccolgo: } 200+3.2=203.2
  \end{aligned}
  $$</div>
  <p class="chk">Controllo con $L_2=200\ \mu\text{m}$: $0.2\cdot40000+203.2\cdot200+37400=86\,040\ \text{fs}=86.04\ \text{ps}$ ✓.</p>
  <p>Vincolo: $t_p\le70\ \text{ps}\Rightarrow\tau\le70/0.69=101.45\ \text{ps}=101\,449\ \text{fs}$.</p>
  <div class="eq">$$
  \begin{aligned}
  0.2L_2^2+203.2L_2-64\,049&=0 && 101\,449-37\,400\\
  L_2&=\frac{-203.2+\sqrt{203.2^2+4\cdot0.2\cdot64\,049}}{2\cdot0.2}=\frac{-203.2+304.19}{0.4} && \text{radice positiva}\\
  &\approx252\ \mu\text{m}
  \end{aligned}
  $$</div>
  <figure>@@PLOT3@@<figcaption>$t_{p,A}$ in funzione di $L_2$: la curva è una parabola ($\tau$ è un polinomio di secondo grado in $L_2$) e incontra il vincolo di 70 ps a circa 252 µm.</figcaption></figure>
  <p class="chk"><strong>Sanity check:</strong> a $L_2=200\ \mu\text{m}$ si ha 59.4 ps, a 252 µm si arriva a 70 ps: servono circa $15.4\ \text{ps}$ di $\tau$ in più, e la derivata $d\tau/dL_2\approx203+0.4L_2\approx285\ \text{fs}/\mu\text{m}$ dà $15400/285\approx54\ \mu\text{m}$ ✓. Per $L_2=252\ \mu\text{m}$, $R_2=504\ \Omega\approx50\,\%$ di $R_{DR}$: la scelta di mantenere $R_2$ resta valida.</p>
  <p class="chk"><strong>Ipotesi:</strong> Elmore a un polo, $R_1$ trascurata, nessun accoppiamento tra le linee.</p>
</div></details>
"""

ES4 = r"""
<h2 id="es4">Esercizio 4 — Dimensionamento ottimo <span class="badge">Tipologia D</span></h2>
<div class="card">
  <p>Il segnale attraversa un invertitore <strong>3×</strong> (taglia fissa), poi <strong>2 full-adder</strong> in cascata lungo il percorso del riporto,
  e carica $C_L=48\,C_{go}$. Dati: $g_{C_{in}}=2$ (full-adder), $C_{in}$ del full-adder 1× $=2\,C_{go}$, $t_{p0}=2.4\ \text{ps}$.</p>
  <figure>@@CHAIN4@@<figcaption>La catena da dimensionare: le taglie dei due full-adder sono le incognite.</figcaption></figure>
  <ol class="q">
    <li>Calcola $F$, il numero di stadi $n$, l'effort ottimo $f_{opt}$, le taglie dei due full-adder e il ritardo del cammino.</li>
    <li><em>Dimensionamento bloccato:</em> il secondo full-adder ha taglia fissata a <strong>8×</strong>. Spezza il cammino in sotto-percorsi, ricalcola le taglie e il ritardo. Di quanto peggiora rispetto al punto 1?</li>
    <li><em>Interconnessione + buffer:</em> tra i due full-adder c'è un filo lungo che termina su un buffer. Come imposti il problema?</li>
    <li><em>Percorsi multipli:</em> all'uscita del primo full-adder si collega anche un invertitore <strong>1×</strong>. Mantenendo le taglie del punto 1, di quanto cambia il ritardo? Vale ancora la formula con la produttoria?</li>
  </ol>
</div>
<details class="sol"><summary>Soluzione dell'Esercizio 4</summary><div class="body">
  <div class="src">📄 $F=G\,H$ (Lez005 p. 22); $f_{opt}=F^{1/n}$ (Lez005 p. 24); $g_{C_{in}}=2$ del full-adder (Lez005 p. 13); cammini con diramazioni (Lez005 p. 33).</div>
  <h4>Punto 1 — caso base</h4>
  <div class="eq">$$
  \begin{aligned}
  G&=g_{inv}\cdot g_{FA}^2=1\cdot2^2=4 && \text{due FA con } g_{C_{in}}=2\\
  H&=\frac{C_L}{C_{in,inv}}=\frac{48\,C_{go}}{3\,C_{go}}=16 && \text{carico finale su capacità iniziale}\\
  F&=G\,H=64\\
  n&=3 && \text{invertitore + 2 FA; il carico } C_L \text{ non si conta}\\
  f_{opt}&=F^{1/3}=\sqrt[3]{64}=4
  \end{aligned}
  $$</div>
  <p><strong>Taglie</strong> (da $h=f/g$ e $C_{in}$ dello stadio successivo $=h\cdot C_{in}$ dello stadio):</p>
  <div class="eq">$$
  \begin{aligned}
  h_{inv}&=\tfrac{4}{1}=4 &&\Rightarrow C_{in,FA_1}=4\cdot3\,C_{go}=12\,C_{go}\ \Rightarrow\ \text{size}=12/2=6\times\\
  h_{FA_1}&=\tfrac{4}{2}=2 &&\Rightarrow C_{in,FA_2}=2\cdot12\,C_{go}=24\,C_{go}\ \Rightarrow\ \text{size}=24/2=12\times\\
  h_{FA_2}&=\tfrac{4}{2}=2 &&\Rightarrow C_L=2\cdot24\,C_{go}=48\,C_{go}\ \checkmark
  \end{aligned}
  $$</div>
  <p><strong>Ritardo:</strong> $T_p=t_{p0}\sum f=3\cdot4\,t_{p0}=12\cdot2.4\ \text{ps}=28.8\ \text{ps}$ (senza parassiti). Qui le taglie <strong>crescono</strong> (3×, 6×, 12×), a differenza dell'Es. 4 della prova, dove $h=1$ e i full-adder erano tutti uguali.</p>
  <h4>Punto 2 — FA<sub>2</sub> bloccato a 8×</h4>
  <p>$C_{in,FA_2}=8\cdot2\,C_{go}=16\,C_{go}$ è ora un dato: il cammino si spezza.</p>
  <ul>
    <li><em>Sotto-percorso 1</em> (invertitore 3× → FA<sub>1</sub>, carico $=C_{in,FA_2}$):
    $$G_1=1\cdot2=2,\quad H_1=\frac{16}{3},\quad F_1=\frac{32}{3}\approx10.67,\quad n_1=2,\quad f_1=\sqrt{F_1}\approx3.266$$</li>
    <li><em>Sotto-percorso 2</em> (solo FA<sub>2</sub>, taglia fissa): $f_2=g\,h=2\cdot\dfrac{48}{16}=6$.</li>
  </ul>
  <div class="eq">$$
  \begin{aligned}
  C_{in,FA_1}&=f_1/g_{inv}\cdot3\,C_{go}=3.266\cdot3\,C_{go}\approx9.80\,C_{go} \Rightarrow \text{size}\approx4.9\times\\
  \text{controllo: } f_{FA_1}&=2\cdot\frac{16}{9.80}=3.266\ \checkmark\\
  T_p&=t_{p0}\,(2\cdot3.266+6)=12.53\,t_{p0}=30.1\ \text{ps}
  \end{aligned}
  $$</div>
  <figure>@@CHAIN4S@@<figcaption>In alto il caso libero (effort uguale in ogni stadio), in basso il caso con FA<sub>2</sub> bloccato: l'effort è uguale solo dentro ciascun sotto-percorso.</figcaption></figure>
  <p>Rispetto ai $28.8\ \text{ps}$ del caso libero: $+1.3\ \text{ps}$ ($+4.4\,\%$). Il vincolo non può far migliorare il ritardo, perché toglie un grado di libertà all'ottimizzazione.</p>
  <h4>Punto 3 — filo + buffer</h4>
  <p>Il <strong>buffer è una catena di due inverter</strong> (non invertente): non è un blocco unico, ciascun inverter è uno <strong>stadio con $g=1$</strong>. Il percorso è</p>
  <div class="eq">$$\text{inv }3\times\ \to\ \text{FA}_1\ \to\ \text{filo}\ \to\ \underbrace{\text{INV}_a\to\text{INV}_b}_{\text{buffer}}\ \to\ \text{FA}_2\ \to\ C_L$$</div>
  <p>Il filo (resistivo) interrompe la continuità elettrica, quindi il cammino si <strong>spezza in due</strong> e si ottimizza ciascuna parte con i propri $G_k$, $H_k$, $n_k$:</p>
  <ol>
    <li><strong>primo tratto</strong> (inv 3× → FA<sub>1</sub>): il carico di FA<sub>1</sub> è la capacità del filo più quella d'ingresso del buffer, cioè del suo <strong>primo inverter</strong>, $C_w+C_{in,a}$. Il ritardo dell'ultimo stadio si calcola con Elmore (modello a π, $R_{driver}=R$ di FA<sub>1</sub>): il termine $R_{driver}\,(C_w+C_{in,a})$ è il solito $g\,h\,t_{p0}$, a cui si aggiunge quello del filo, $R_w\,(C_w/2+C_{in,a})$, come nell'Es. 3;</li>
    <li><strong>secondo tratto</strong> (INV<sub>a</sub> → INV<sub>b</sub> → FA<sub>2</sub> → $C_L$): <strong>i due inverter del buffer contano come stadi</strong>, quindi
      <div class="eq">$$n_2=3,\qquad G_2=1\cdot1\cdot2=2,\qquad H_2=\frac{C_L}{C_{in,a}},\qquad f_2=(G_2H_2)^{1/3}$$</div></li>
  </ol>
  <p>Il legame fra i due tratti è $C_{in,a}$, la capacità d'ingresso del buffer. Se il buffer è una <strong>cella data</strong>, $C_{in,a}$ è noto e i due tratti si disaccoppiano. Se la taglia è libera, un $C_{in,a}$ maggiore velocizza il secondo tratto ma carica di più il filo e FA<sub>1</sub>: si minimizza il ritardo totale rispetto a $C_{in,a}$.</p>
  <p><em>Esempio numerico 🧩 (la traccia non dà $C_{in,a}$; si assume $C_{in,a}=12\,C_{go}$):</em> $H_2=48/12=4$, $F_2=2\cdot4=8$, $f_2=\sqrt[3]{8}=2$, $T_2=3\cdot2\cdot2.4\ \text{ps}=14.4\ \text{ps}$.</p>
  <p>🧩 Gli effort per stadio sono uguali solo <strong>dentro</strong> ciascun sotto-percorso; il ritardo totale è la somma del primo tratto (con il filo) e del secondo.</p>
  <h4>Punto 4 — percorso multiplo</h4>
  <p>Con le taglie del punto 1, l'invertitore 1× aggiunge $C_{go}$ al carico di FA<sub>1</sub> (che ha $C_{in,FA_2}=24\,C_{go}$ come carico):</p>
  <div class="eq">$$\Delta f_{FA_1}=g\,\frac{C_{go}}{C_{in,FA_1}}=2\cdot\frac{1}{12}=\tfrac16\ \Rightarrow\ \Delta T_p=\tfrac16\cdot2.4\ \text{ps}=0.4\ \text{ps}\ \Rightarrow\ T_p=29.2\ \text{ps}$$</div>
  <p><strong>Non vale più la produttoria</strong>: $H$ non è più $C_L/C_{in}$ del solo cammino principale, perché parte della corrente di FA<sub>1</sub> va nel ramo; per riottimizzare si ragiona sul <strong>percorso critico</strong> (Lez005, sezione sulle diramazioni, p. 33). Il ritardo del cammino secondario va confrontato con quello della rete di full-adder: se lo supera, il percorso critico è lui.</p>
  <p class="chk"><strong>Ipotesi:</strong> $g_{C_{in}}=2$ costante, fili trascurabili salvo dove indicato, taglie libere salvo il punto 2.</p>
</div></details>
"""

ES5 = r"""
<h2 id="es5">Esercizio 5 — Convenienza dei ripetitori <span class="badge">Tipologia E</span></h2>
<div class="card">
  <p>Un invertitore <strong>10×</strong> ($R_o=10\ \text{k}\Omega$) pilota, con un filo di lunghezza $L_1$, un invertitore <strong>8×</strong>.
  Dati: $C_{go}=0.25\ \text{fF}$, $R_\square=0.1\ \Omega/\square$, $W=50\ \text{nm}$, $c=0.2\ \text{fF/}\mu\text{m}$.</p>
  <figure>@@WIRE5@@<figcaption>Driver, filo $L_1$ e ricevitore; tratteggiata in arancione la diramazione del punto 3.</figcaption></figure>
  <ol class="q">
    <li>Per $L_1=300\ \mu\text{m}$ conviene inserire dei ripetitori? Quanti?</li>
    <li>Per $L_1=150\ \mu\text{m}$ conviene?</li>
    <li>Lo stesso filo da $150\ \mu\text{m}$ ha in fondo una diramazione $L_2=10\ \mu\text{m}$ che termina su un invertitore <strong>1×</strong>. La risposta cambia?</li>
    <li>Da quale lunghezza $L^*$ in poi i ripetitori sono convenienti (caso base)?</li>
  </ol>
</div>
<details class="sol"><summary>Soluzione dell'Esercizio 5</summary><div class="body">
  <div class="src">📄 Condizione $\tfrac12R_TC_T>2R_{driver}C_L$ e $K^*=\sqrt{R_TC_T/(2R_dC_L)}$ (Lez008, sezione sui ripetitori; vedi anche il ripasso §22 del wiki).</div>
  <p>Dati comuni:</p>
  <div class="eq">$$
  \begin{aligned}
  r&=\frac{R_\square}{W}=2\ \Omega/\mu\text{m}, & c&=0.2\ \text{fF/}\mu\text{m}\\
  R_{DR}&=\frac{R_o}{10}=1\ \text{k}\Omega, & C_L&=8\,C_{go}=8\cdot0.25=2\ \text{fF}\\
  2\,R_{DR}\,C_L&=2\cdot1\ \text{k}\Omega\cdot2\ \text{fF}=4\ \text{ps}
  \end{aligned}
  $$</div>
  <h4>Punto 1 — $L_1=300\ \mu\text{m}$</h4>
  <div class="eq">$$
  \begin{aligned}
  R_T&=2\cdot300=600\ \Omega, & C_T&=0.2\cdot300=60\ \text{fF}\\
  R_TC_T&=600\ \Omega\cdot60\ \text{fF}=36\ \text{ps} & \tfrac12R_TC_T&=18\ \text{ps}
  \end{aligned}
  $$</div>
  <p>$18\ \text{ps}>4\ \text{ps}\Rightarrow$ <strong>conviene</strong>. Numero ottimo:</p>
  <div class="eq">$$K^*=\sqrt{\frac{R_TC_T}{2R_{DR}C_L}}=\sqrt{\frac{36\ \text{ps}}{4\ \text{ps}}}=\sqrt9=3$$</div>
  <p class="chk"><strong>Sanity check:</strong> il margine (18 ps contro 4 ps) è ampio, in linea con $K^*>1$.</p>
  <h4>Punto 2 — $L_1=150\ \mu\text{m}$ (caso base)</h4>
  <div class="eq">$$R_T=300\ \Omega,\quad C_T=30\ \text{fF},\quad R_TC_T=9\ \text{ps},\quad \tfrac12R_TC_T=4.5\ \text{ps}$$</div>
  <p>$4.5\ \text{ps}>4\ \text{ps}\Rightarrow$ <strong>conviene, ma per poco</strong> (margine $0.5\ \text{ps}$).</p>
  <h4>Punto 3 — con la diramazione</h4>
  <p>La diramazione ha $R_b=2\cdot10=20\ \Omega\ll R_{DR}$ (2 %): resistenza trascurabile. La sua <strong>capacità</strong> è $C_b=c\,L_2+C_{in,1\times}=0.2\cdot10+0.25=2.25\ \text{fF}$ e sta <strong>solo in fondo alla linea</strong>: i ripetitori restano uguali al driver (ingresso $C_L=2\ \text{fF}$), quindi $C_b$ <strong>non</strong> si somma a $C_L$ nel termine $K\,R_{DR}C_L$.</p>
  <p>🧩 Elmore stadio per stadio (carico $C_L$ per ogni stadio, $C_L+C_b$ per l'ultimo; $\sum C_{next}=K\,C_L+C_b$):</p>
  <div class="eq">$$\tau(K)=R_{DR}C_T+R_TC_L+K\,R_{DR}C_L+\frac{R_TC_T}{2K}+R_{DR}C_b+\frac{R_TC_b}{K}=32.85+2K+\frac{5.175}{K}\ \text{ps}$$</div>
  <p>($R_{DR}C_T=30$, $R_TC_L=0.6$, $R_{DR}C_b=2.25$; $\tfrac{R_TC_T}{2}+R_TC_b=4.5+0.675$, in ps.) $\tau(1)=40.0\ \text{ps}$ (era $37.1$), $\tau(2)=39.4\ \text{ps}$. La diramazione <strong>alza il ritardo</strong>, ma il ripetitore conviene <strong>di più</strong>:</p>
  <div class="eq">$$\tau(1)-\tau(2)=\frac{R_TC_T}{4}+\frac{R_TC_b}{2}-R_{DR}C_L=2.25+0.34-2=0.59\ \text{ps}\quad(\text{caso base: }0.25\ \text{ps})$$</div>
  <p>Il termine $R_TC_b/2$ è positivo perché con un ripetitore a metà l'ultimo tratto ha resistenza $R_T/2$ davanti a $C_b$ invece di $R_T$.</p>
  <p class="chk">❓ <strong>Non è nelle slide.</strong> Lez008 pp. 57–59 danno solo il caso con carico finale uguale all'ingresso dei ripetitori; i termini $R_{DR}C_b+R_TC_b/K$ sono una mia derivazione (🧩). Se all'esame si applica il criterio delle slide sostituendo $C_L$ con $C_L+C_b$, si ha $2R_{DR}C_{L,tot}=2\cdot1\ \text{k}\Omega\cdot4.25\ \text{fF}=8.5\ \text{ps}>4.5\ \text{ps}$, cioè «non conviene più» (soglia $L^*=206\ \mu\text{m}$): attribuisce però $C_b$ a <strong>ogni</strong> ripetitore. Da confermare col docente quale ragionamento si aspetta.</p>
  <h4>Punto 4 — lunghezza critica</h4>
  <div class="eq">$$
  \begin{aligned}
  \tfrac12\,(rL^*)(cL^*)&=2R_{DR}C_L && \text{condizione di pareggio}\\
  L^{*2}&=\frac{4R_{DR}C_L}{r\,c}=\frac{8\ \text{ps}}{0.4\ \text{fs/}\mu\text{m}^2}=20\,000\ \mu\text{m}^2 && rc=2\cdot0.2=0.4\ \Omega\,\text{fF/}\mu\text{m}^2\\
  L^*&\approx141\ \mu\text{m}
  \end{aligned}
  $$</div>
  <figure>@@PLOT5@@<figcaption>Guadagno di un ripetitore $\tau(1)-\tau(2)$ con la diramazione in fondo: i ripetitori convengono sopra lo zero, cioè oltre 131 µm. Senza diramazione la soglia è a 141 µm (la diramazione la abbassa); a 150 µm conviene in entrambi i casi.</figcaption></figure>
  <p>Per $L_1>141\ \mu\text{m}$ i ripetitori convengono nel caso base (coerente con il punto 2: 150 µm conviene, di poco). 🧩 Con la diramazione la soglia $\tau(1)=\tau(2)$ è $\tfrac{rc}{4}L^2+\tfrac{rC_b}{2}L=R_{DR}C_L$, cioè $0.1\,L^2+2.25\,L-2000=0$ (in fs) $\Rightarrow L^*=\tfrac{-2.25+\sqrt{2.25^2+800}}{0.2}\approx131\ \mu\text{m}$: la diramazione <strong>abbassa</strong> la soglia, e a 150 µm i ripetitori convengono in entrambi i casi (coerente con il punto 3).</p>
  <p class="chk"><strong>Ipotesi:</strong> linea singola distribuita, ripetitori uguali al driver, $R_T$ confrontabile con $R_{DR}$ ($600\ \Omega$ contro $1000\ \Omega$ al punto 1); la condizione $\tfrac12R_TC_T>2R_{DR}C_L$ è un criterio di convenienza, non dà il ritardo esatto.</p>
</div></details>

<div class="card">
  <h3 style="margin-top:0">Cosa ricordare</h3>
  <ol>
    <li><strong>Porta complessa:</strong> cammino peggiore in serie → larghezza × numero di MOS in serie; in parallelo caso peggiore $k=1$; $g$ = somma delle larghezze dei gate dell'ingresso diviso $3W_o$.</li>
    <li><strong>Cammino:</strong> $t_p=t_{p0}\sum g_ih_i$; cella $k\times$ ha $C_{in}=k\,g\,C_{go}$; un carico aggiuntivo $\Delta C$ su uno stadio aumenta $f$ di $g\,\Delta C/C_{in}$.</li>
    <li><strong>Fili:</strong> $R=rL$, $C=cL$, π, si trascurano le $R\lesssim20\,\%$ di $R_{driver}$; Elmore con resistenza in comune; domanda inversa = equazione di secondo grado in $L$.</li>
    <li><strong>Ottimo:</strong> $F=GH$, $f=F^{1/n}$ con $n$ = stadi senza il carico; cella bloccata o buffer → si spezza il cammino; diramazioni → cammino critico.</li>
    <li><strong>Ripetitori:</strong> $\tfrac12R_TC_T>2R_{driver}C_L$; $K^*=\sqrt{R_TC_T/(2R_dC_L)}$; una capacità in più sul carico può far cambiare la decisione.</li>
  </ol>
</div>
"""

TAIL = r"""
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
<script>
  document.addEventListener("DOMContentLoaded", function () {
    if (window.renderMathInElement) {
      renderMathInElement(document.body, {
        delimiters: [
          {left: "$$", right: "$$", display: true},
          {left: "$", right: "$", display: false}
        ],
        throwOnError: false
      });
    }
    var btn = document.getElementById("toggle");
    var all = function () { return document.querySelectorAll("details.sol"); };
    btn.addEventListener("click", function () {
      var open = btn.dataset.open === "1";
      all().forEach(function (d) { d.open = !open; });
      btn.dataset.open = open ? "0" : "1";
      btn.textContent = open ? "Apri tutte le soluzioni" : "Chiudi tutte le soluzioni";
    });
  });
</script>
</body>
</html>
"""


def build():
    html = HEAD.replace("@@CSS@@", CSS) + ES1 + ES2 + ES3 + ES4 + ES5 + TAIL
    for k, v in FIG.items():
        html = html.replace(f"@@{k}@@", v)
    OUT.write_text(html, encoding="utf-8")
    print("scritto", OUT, len(html) // 1024, "KiB")


if __name__ == "__main__":
    build()
