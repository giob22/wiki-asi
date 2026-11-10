# -*- coding: utf-8 -*-
"""
Genera output/pseudoesercizio-mix-15-minuti.html (file HTML autonomo).

Il testo viene letto da wiki/esame/pseudoesercizio-mix-15-minuti.md e convertito
con il mini convertitore Markdown -> HTML del generatore della serie 2.
Le figure sono SVG inline create qui sotto con le primitive della serie 1
(🧩 figure e dati inventati sul modello della prima prova intercorso).

Uso:  python genera_pseudoesercizio_mix_15_minuti.py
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
MD = ROOT / "wiki" / "esame" / "pseudoesercizio-mix-15-minuti.md"
OUT = ROOT / "output" / "pseudoesercizio-mix-15-minuti.html"


# --------------------------------------------------------------------------
# Punto 1: y = !(A + B C)
# --------------------------------------------------------------------------
def fig_aoi_bc():
    xl, xr, xc = 110, 230, 170
    b = []
    b.append(line(70, 15, 280, 15)); b.append(rails_label(66, 19, "V_{DD}", "end"))
    # pull-up: A in serie a (B || C), tutti 4Wo
    b.append(line(xc, 15, xc, 30)); b.append(mos(xc, 30, "p", "A", "4W_o"))
    b.append(line(xc, 90, xc, 100)); b.append(dot(xc, 100)); b.append(line(xl, 100, xr, 100))
    b.append(line(xl, 100, xl, 110)); b.append(mos(xl, 110, "p", "B", "4W_o"))
    b.append(line(xr, 100, xr, 110)); b.append(mos(xr, 110, "p", "C", "4W_o"))
    b.append(line(xl, 170, xl, 180)); b.append(line(xr, 170, xr, 180))
    b.append(line(xl, 180, xr, 180)); b.append(dot(xc, 180))
    b.append(arrow(xc, 180, 320, 180)); b.append(T(326, 184, "y", "t tb"))
    # pull-down: B-C in serie a sinistra (2Wo), A a destra (Wo)
    b.append(line(xl, 180, xl, 195)); b.append(mos(xl, 195, "n", "B", "2W_o"))
    b.append(mos(xl, 255, "n", "C", "2W_o"))
    b.append(line(xr, 180, xr, 210)); b.append(mos(xr, 210, "n", "A", "W_o"))
    b.append(line(xl, 315, xl, 330)); b.append(line(xr, 270, xr, 330))
    b.append(line(xl, 330, xr, 330)); b.append(dot(xc, 330))
    b.append(line(xc, 330, xc, 338)); b.append(ground(xc, 338))
    b.append(T(318, 100, "pull-up", "tm")); b.append(T(318, 265, "pull-down", "tm"))
    return svg(410, 370, "".join(b), "Schema a transistor della porta y = NOT(A + B C) con le larghezze dei MOS")


# --------------------------------------------------------------------------
# Punti 2 e 3: il cammino
# --------------------------------------------------------------------------
ARR = [(110, 170), (330, 400), (520, 580)]


def fig_chain_trace():
    b = []
    y = 40
    b += blocks([
        (10, 100, "Inv 1×", "g = 1", "C_{in} = C_{go}", "bx"),
        (170, 160, "y  ?×  (ingresso B)", "g = 2", "C_{in} = ?", "bx am"),
        (400, 120, "Inv  ?×", "g = 1", "C_{in} = ?", "bx am"),
        (580, 160, "C_L", "", "= 32·C_{go}", "bx gr"),
    ], y)
    for (x1, x2) in ARR:
        b.append(arrow(x1, y + 26, x2, y + 26))
        b.append(T((x1 + x2) / 2, y - 6, "h = ?", "tw", "middle"))
    b.append(T(10, 150, "Incognite: F, n, f_{opt}, le due taglie e il ritardo.   Con il filo (punto 3): L = 80 µm fra l'inverter finale e C_L.", "tm"))
    return svg(760, 170, "".join(b), "Catena inverter 1x, porta y, inverter finale, carico 32 Cgo")


def fig_chain_sol():
    b = []

    def row(y, title, specs, hs, wire=False):
        b.append(T(10, y - 30, title, "ta tb"))
        b.extend(blocks(specs, y))
        for (x1, x2), lab in zip(ARR, hs):
            b.append(arrow(x1, y + 26, x2, y + 26))
            b.append(T((x1 + x2) / 2, y - 6, lab, "tw", "middle"))
        if wire:
            b.append(T(550, y + 8, "filo", "tw", "middle"))

    row(60, "Punto 2 — taglie ottime: f = 4 in ogni stadio, T_p = 12·t_{p0} = 24.84 ps",
        [(10, 100, "Inv 1×", "f = 4", "C_{in} = 1", "bx"),
         (170, 160, "y  2×  (B)", "f = 4", "C_{in} = 4", "bx"),
         (400, 120, "Inv  8×", "f = 4", "C_{in} = 8", "bx"),
         (580, 160, "C_L", "", "= 32", "bx gr")],
        ["h = 4", "h = 2", "h = 4"])
    row(190, "Punto 2 — tutte minime (1×): Σf = 2 + 1 + 32 = 35, T_p = 72.45 ps",
        [(10, 100, "Inv 1×", "f = 2", "C_{in} = 1", "bx"),
         (170, 160, "y  1×  (B)", "f = 1", "C_{in} = 2", "bx"),
         (400, 120, "Inv  1×", "f = 32", "C_{in} = 1", "bx"),
         (580, 160, "C_L", "", "= 32", "bx gr")],
        ["h = 2", "h = 1/2", "h = 32"])
    # punto 3: filo tra inverter 8x e C_L
    y = 330
    b.append(T(10, y - 30, "Punto 3 — filo L = 80 µm fra l'inverter 8× e C_L: stadi 1 e 2 invariati (16.56 ps), ultimo 22.08 ps, T_p = 38.64 ps", "ta tb"))
    b.extend(blocks([
        (10, 100, "Inv 1×", "8.28 ps", "", "bx"),
        (170, 160, "y  2×  (B)", "8.28 ps", "", "bx"),
        (400, 120, "Inv  8×", "R_d = 1.25 kΩ", "", "bx am"),
        (580, 160, "C_L = 9.6 fF", "", "", "bx gr"),
    ], y))
    for (x1, x2) in ARR[:2]:
        b.append(arrow(x1, y + 26, x2, y + 26))
    b.append(line(520, y + 26, 580, y + 26, "ln acc thick"))
    b.append(T(550, y + 14, "R_T = 160 Ω", "ta", "middle"))
    b.append(T(550, y + 52, "C_T = 16 fF", "ta", "middle"))
    return svg(760, 440, "".join(b), "Taglie ottime, taglie minime e cammino con filo")


# --------------------------------------------------------------------------
# Punto 3: modello a pi e termini di tau
# --------------------------------------------------------------------------
def fig_pi():
    b = []
    b.append('<circle cx="30" cy="100" r="14" class="bx"/>'); b.append(T(30, 104, "V_{in}", "t", "middle"))
    b.append(line(44, 100, 70, 100)); b.append(zig(70, 150, 100)); b.append(line(150, 100, 230, 100))
    b.append(T(110, 82, "R_{driver} = 1.25 kΩ", "ta", "middle"))
    b.append(dot(230, 100, 4)); b.append(T(222, 80, "X", "t tb", "end"))
    b.append(cap_down(230, 100, 140, 200)); b.append(T(218, 168, "C_T/2 = 8 fF", "tm", "end"))
    b.append(zig(230, 360, 100)); b.append(T(295, 82, "R_T = 160 Ω", "ta tb", "middle"))
    b.append(T(295, 124, "(trascurata: 12.8 %)", "tw", "middle"))
    b.append(line(360, 100, 440, 100)); b.append(dot(440, 100, 4)); b.append(T(452, 80, "Y", "t tb"))
    b.append(cap_down(440, 100, 140, 200)); b.append(T(452, 168, "C_T/2 + C_L = 8 + 9.6 = 17.6 fF", "tm"))
    b.append(T(10, 232, "Con R_T trascurata X ≡ Y: un solo nodo con C = C_T + C_L = 25.6 fF, quindi τ ≈ R_{driver}·25.6 fF = 32.0 ps.", "tm"))
    return svg(720, 248, "".join(b), "Modello a pi del filo tra l'inverter finale e il carico")


def fig_terms():
    data = [("C_L·R_d  (senza filo)", 12.0, ""), ("C_T·R_d  (filo come capacità)", 20.0, ""),
            ("C_L·R_T  (R del filo sul carico)", 1.536, "hi"), ("½·R_T·C_T  (ritardo intrinseco)", 1.28, "hi")]
    b = []
    x0, bw, scale = 260, 24, 14
    for i, (lab, v, c) in enumerate(data):
        y = 12 + i * (bw + 12)
        b.append(T(x0 - 10, y + 17, lab, "t", "end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{v*scale:.1f}" height="{bw}" rx="4" class="bar {c}"/>')
        b.append(T(x0 + v * scale + 8, y + 17, f"{v:.2f} ps", "tm"))
    yy = 12 + 4 * (bw + 12) + 8
    b.append(T(10, yy, "Somma τ_{eq} = 34.82 ps.", "ta tb"))
    b.append(T(10, yy + 18, "In arancione i due termini che dipendono da R_T: 2.8 ps in tutto, cioè 8.1 % di τ.", "ta tb"))
    return svg(740, yy + 34, "".join(b), "I quattro termini di tau equivalente del filo di 80 micrometri")


# --------------------------------------------------------------------------
# Punto 4: ripetitori
# --------------------------------------------------------------------------
def fig_rep():
    b = []
    y = 70
    xs = [10, 160, 310, 460, 610]
    for i, x in enumerate(xs):
        cls = "bx"
        b.append(rect(x, y, 80, 46, cls))
        b.append(T(x + 40, y + 20, "Inv 8×", "t tb", "middle"))
        b.append(T(x + 40, y + 37, "driver" if i == 0 else f"rip. {i}", "tm", "middle"))
        b.append(line(x + 80, y + 23, x + 150, y + 23, "ln acc thick") if i < 4 else "")
        if i < 4:
            b.append(T(x + 115, y + 11, "L/5 = 120 µm", "ta", "middle"))
    b.append(rect(760, y, 110, 46, "bx gr"))
    b.append(T(815, y + 20, "Inv 8×", "t tb", "middle")); b.append(T(815, y + 37, "C_L = 2.4 fF", "tm", "middle"))
    b.append(line(690, y + 23, 760, y + 23, "ln acc thick")); b.append(T(725, y + 11, "120 µm", "ta", "middle"))
    b.append(T(10, 30, "L = 600 µm, r = 2 Ω/µm, c = 0.2 fF/µm: K = 5 tratti uguali = 4 ripetitori uguali al driver", "ta tb"))
    b.append(T(10, 150, "Ogni stadio vede R_d = 1.25 kΩ davanti e C_L = 2.4 fF dietro: per questo la formula di τ(K) non richiede di scegliere una taglia.", "tm"))
    return svg(890, 170, "".join(b), "Filo di 600 micrometri diviso in 5 tratti da 4 ripetitori")


def fig_tau():
    f = lambda K: 152.88 + 3 * K + 72 / K
    return plot(f, 1, 7, 178, 232, "numero di tratti K", "τ (ps)",
                [],
                [(4.899, f(4.899), "K*")],
                [(1, 227.88, "K = 1: 227.9", "r"), (2, 194.88, "194.9", "r"), (3, 185.88, "185.9", "r"),
                 (5, 182.28, "K = 5: 182.3", "l")],
                [1, 2, 3, 4, 5, 6, 7], [180, 190, 200, 210, 220, 230])


FIGS = {
    "AOI": (fig_aoi_bc(), "La porta $y=\\overline{A+BC}$: pull-up in alto ($A$ in serie al parallelo $B\\parallel C$, tutti $4W_o$); pull-down in basso ($A$ da solo $W_o$ in parallelo alla serie $B,C$, $2W_o$)."),
    "CHAINT": (fig_chain_trace(), "Il cammino con le incognite: ingresso $B$ della porta, carico $C_L=32\\,C_{go}$."),
    "CHAINS": (fig_chain_sol(), "Taglie ed effort: caso ottimo, caso con tutte le porte minime, e cammino con il filo (punto 3)."),
    "PI": (fig_pi(), "Il filo come π tra l'inverter finale e il carico; con $R_T$ trascurata i due nodi coincidono in un unico nodo da $25.6\\ \\text{fF}$."),
    "TERMS": (fig_terms(), "I quattro termini di $\\tau_{eq}=C_LR_d+C_TR_d+C_LR_T+\\tfrac12R_TC_T$: dominano i primi due, che non dipendono da $R_T$."),
    "REP": (fig_rep(), "Il filo da 600 µm diviso in $K=5$ tratti con 4 ripetitori uguali al driver."),
    "TAU": (fig_tau(), "$\\tau(K)$ per $L=600\\ \\mu\\text{m}$: minimo piatto vicino a $K^*\\approx4.90$, quindi $K=5$."),
}

TRACE_FIGS = ["CHAINT"]
SOL_FIGS = {"Punto 1": ["AOI"], "Punto 2": ["CHAINS"], "Punto 3": ["PI", "TERMS"], "Punto 4": ["REP", "TAU"]}

g2.FIGS.clear()
g2.FIGS.update(FIGS)


class ConvMix(g2.Conv):
    def link(self, m):
        inner = m.group(1)
        names = {"pseudoesercizi-prima-prova": "serie 1", "pseudoesercizi-prima-prova-2": "serie 2",
                 "pseudoesercizi-prima-prova-3": "serie 3"}
        if inner in names:
            return f'<a href="{inner}.html">{names[inner]}</a>'
        return super().link(m)


def build():
    raw = MD.read_text(encoding="utf-8")
    raw = re.sub(r"\A---\n.*?\n---\n", "", raw, flags=re.S)
    raw = re.sub(r"\n_Aggiornato:.*\Z", "\n", raw, flags=re.S)
    parts = re.split(r"^# Parte 1 — Traccia\s*$", raw, flags=re.M)
    intro, rest = parts[0], parts[1]
    parts2 = re.split(r"^# Parte 2 — Soluzione\s*$", rest, flags=re.M)
    traccia, soluzione = parts2[0], parts2[1]
    sol_main, ricordare = re.split(r"^## Cosa ricordare\s*$", soluzione, flags=re.M)

    conv = ConvMix()
    ib = conv.blocks(intro)
    head_p = next(h for t, h in ib if t == "p")
    note = next(h for t, h in ib if t == "quote")
    skip = {head_p, note}
    card = "\n".join(h for t, h in ib if t not in ("h1", "quote") and h not in skip)

    tr_title = re.search(r"^## (.*)$", traccia, flags=re.M).group(1)
    tr_body = re.sub(r"^## .*$", "", traccia, count=1, flags=re.M)
    so_body = re.sub(r"^## .*$", "", sol_main, count=1, flags=re.M)

    trace_html = g2.render_blocks(conv, conv.blocks(tr_body), figs_before_list=TRACE_FIGS)
    sol_html = g2.render_blocks(conv, conv.blocks(so_body), figs_by_heading=SOL_FIGS)
    ric_html = "\n".join(h for t, h in conv.blocks(ricordare))

    head = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pseudoesercizio mix, 15 minuti</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>{g1.CSS}</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <h1>Pseudoesercizio mix — 15 minuti</h1>
  <p>Architettura dei Sistemi Integrati — LM Ingegneria Informatica, UNINA</p>
  <p>{head_p[3:-4]}</p>
</header>
<nav class="toc">
  <a href="#es">Traccia</a>
  <a href="#sol">Soluzione</a>
  <button type="button" id="toggle" class="noprint">Apri la soluzione</button>
</nav>
<div class="note">{note}</div>
<div class="card">{card}</div>
<h2 id="es">{tr_title} <span class="badge">15 min</span></h2>
<div class="card">{trace_html}</div>
<details class="sol" id="sol"><summary>Soluzione</summary><div class="body">{sol_html}</div></details>
<div class="card"><h3 style="margin-top:0">Cosa ricordare</h3>{ric_html}</div>
"""
    html = head + g1.TAIL.replace("Apri tutte le soluzioni", "Apri la soluzione").replace(
        "Chiudi tutte le soluzioni", "Chiudi la soluzione")
    html = conv.restore(html)
    OUT.write_text(html, encoding="utf-8")
    print("scritto", OUT, len(html) // 1024, "KiB")


if __name__ == "__main__":
    build()
