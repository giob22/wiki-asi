# -*- coding: utf-8 -*-
"""
Genera output/esercizi-brevi-tutti-gli-argomenti.html (file HTML autonomo).

Il testo viene letto da wiki/esame/esercizi-brevi-tutti-gli-argomenti.md e convertito
con il mini convertitore Markdown -> HTML della serie 2 (esteso qui con i blocchi di codice).
Le figure sono SVG inline create con le primitive della serie 1
(🧩 figure e dati inventati sul modello della prima prova intercorso).

Uso:  python genera_esercizi_brevi_tutti_gli_argomenti.py
"""
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import genera_pseudoesercizi_prima_prova as g1  # noqa: E402
import genera_pseudoesercizi_prima_prova_2 as g2  # noqa: E402
from genera_pseudoesercizi_prima_prova import (  # noqa: E402
    T, line, poly, dot, rect, arrow, svg, blocks,
)

ROOT = HERE.parents[1]
MD = ROOT / "wiki" / "esame" / "esercizi-brevi-tutti-gli-argomenti.md"
OUT = ROOT / "output" / "esercizi-brevi-tutti-gli-argomenti.html"

EXTRA_CSS = r"""
svg.fig .curve2{stroke:var(--accent2);stroke-width:2.4;fill:none}
svg.fig .curve3{stroke:var(--ok);stroke-width:2.2;fill:none}
svg.fig .curve4{stroke:var(--muted);stroke-width:2;fill:none;stroke-dasharray:6 4}
svg.fig .wv{stroke:var(--accent);stroke-width:2.4;fill:none;stroke-linejoin:round}
svg.fig .wv2{stroke:var(--accent2);stroke-width:2.4;fill:none;stroke-linejoin:round}
svg.fig .wv3{stroke:var(--ok);stroke-width:2.4;fill:none;stroke-linejoin:round}
svg.fig .nd{fill:var(--soft);stroke:var(--accent);stroke-width:1.6}
svg.fig .nd.am{fill:var(--softamb);stroke:var(--accent2)}
svg.fig .barn{fill:#0b6bcb} svg.fig .barp{fill:#b45309} svg.fig .barg{fill:#0f7b45}
svg.fig .tg{fill:var(--ok);font:13px system-ui,-apple-system,"Segoe UI",sans-serif}
svg.fig .halo{paint-order:stroke;stroke:var(--card);stroke-width:4px;stroke-linejoin:round}
pre{background:var(--code);padding:10px 14px;border-radius:10px;overflow-x:auto;font-size:.88rem;line-height:1.45}
"""
CSS = g1.CSS + EXTRA_CSS


# --------------------------------------------------------------------------
# Grafici di funzione con più curve (assi lineari o logaritmici)
# --------------------------------------------------------------------------
def mplot(curves, xr, yr, xlabel, ylabel, xt, yt, logx=False, logy=False,
          marks=(), notes=(), W=700, H=340, xfmt=None, yfmt=None):
    """curves: [(f, classe, etichetta, (x_etichetta, 'r'|'l'))]; marks: [(x, y, testo)];
    notes: [(x, y, testo, classe)] testi liberi in coordinate dati."""
    ml, mr, mt, mb = 66, 28, 16, 54
    pw, ph = W - ml - mr, H - mt - mb
    fx = (lambda v: math.log10(v)) if logx else (lambda v: v)
    fy = (lambda v: math.log10(v)) if logy else (lambda v: v)
    x0, x1, y0, y1 = fx(xr[0]), fx(xr[1]), fy(yr[0]), fy(yr[1])
    sx = lambda x: ml + (fx(x) - x0) / (x1 - x0) * pw
    sy = lambda y: mt + ph - (fy(y) - y0) / (y1 - y0) * ph
    xfmt = xfmt or (lambda v: f"{v:g}")
    yfmt = yfmt or (lambda v: f"{v:g}")
    b = []
    for v in yt:
        b.append(line(ml, f"{sy(v):.1f}", ml + pw, f"{sy(v):.1f}", "grid"))
        b.append(T(ml - 8, f"{sy(v)+4:.1f}", yfmt(v), "tm", "end"))
    for v in xt:
        b.append(line(f"{sx(v):.1f}", mt, f"{sx(v):.1f}", mt + ph, "grid"))
        b.append(T(f"{sx(v):.1f}", mt + ph + 18, xfmt(v), "tm", "middle"))
    b.append(line(ml, mt + ph, ml + pw, mt + ph, "ax"))
    b.append(line(ml, mt, ml, mt + ph, "ax"))
    b.append(T(ml + pw / 2, H - 8, xlabel, "t", "middle"))
    b.append(T(14, mt + ph / 2, ylabel, "t", "middle", f'transform="rotate(-90 14 {mt+ph/2})"'))
    n = 200
    for f, cls, lab, (lx, side) in curves:
        pts = []
        for i in range(n + 1):
            xv = xr[0] + (xr[1] - xr[0]) * i / n if not logx else 10 ** (x0 + (x1 - x0) * i / n)
            try:
                yv = f(xv)
            except (ValueError, ZeroDivisionError, OverflowError):
                continue
            if yv is None or (logy and yv <= 0):
                continue
            yy = sy(yv)
            if mt - 1 <= yy <= mt + ph + 1:
                pts.append((round(sx(xv), 1), round(yy, 1)))
        b.append(poly(pts, cls))
        if lab:
            yl = f(lx)
            dx, anchor = (8, "start") if side == "r" else (-8, "end")
            b.append(T(f"{sx(lx)+dx:.1f}", f"{sy(yl)-10:.1f}", lab, "tm halo", anchor))
    for xv, yv, lab in marks:
        b.append(line(f"{sx(xv):.1f}", f"{sy(yv):.1f}", f"{sx(xv):.1f}", mt + ph, "ln thin dash mut"))
        b.append(f'<circle cx="{sx(xv):.1f}" cy="{sy(yv):.1f}" r="4.5" class="mk"/>')
        right = sx(xv) > ml + pw - 90
        b.append(T(f"{sx(xv)+(-8 if right else 8):.1f}", f"{sy(yv)-10:.1f}", lab, "t tb halo", "end" if right else "start"))
    for xv, yv, txt, cls in notes:
        b.append(T(f"{sx(xv):.1f}", f"{sy(yv):.1f}", txt, cls + " halo"))
    return svg(W, H, "".join(b), ylabel + " in funzione di " + xlabel)


# --------------------------------------------------------------------------
# Es. 1 — costi
# --------------------------------------------------------------------------
def fig_cost1():
    fpga = lambda N: 20000 / N + 60
    asic = lambda N: 2.4e6 / N + 4
    return mplot(
        [(fpga, "curve2", "", (3e3, "r")), (asic, "curve", "", (1.2e6, "l"))],
        (1e3, 1e7), (1, 3000), "volume N (pezzi)", "costo per chip C₁ (€)",
        [1e3, 1e4, 1e5, 1e6, 1e7], [1, 10, 100, 1000],
        logx=True, logy=True,
        marks=[(42500, 60.47, "N* = 42 500")],
        notes=[(1.3e3, 1500, "ASIC: 2.4 M€ + 4 €/pezzo", "ta tb"),
               (1.5e5, 110, "FPGA: 20 k€ + 60 €/pezzo", "tw tb"),
               (1.3e4, 500, "a 10⁴ pezzi: FPGA 62 €, ASIC 244 €", "tm"),
               (1.5e6, 14, "a 10⁶ pezzi: ASIC 6.4 €", "tm")],
        xfmt=lambda v: f"10^{int(round(math.log10(v)))}".replace("10^3", "10³").replace("10^4", "10⁴")
        .replace("10^5", "10⁵").replace("10^6", "10⁶").replace("10^7", "10⁷"))


# --------------------------------------------------------------------------
# Es. 2 — resa e costo
# --------------------------------------------------------------------------
def fig_area2():
    f = lambda A: A * math.exp(0.5 * A)
    lin = lambda A: 1.6487 * A
    return mplot(
        [(f, "curve", "A·e^(A·D)  (costo relativo)", (2.35, "l")),
         (lin, "curve4", "se fosse lineare in A", (2.35, "l"))],
        (0, 2.5), (0, 9), "area del chip A (cm²)", "costo di processo (unità arbitrarie)",
        [0, 0.5, 1, 1.5, 2, 2.5], [0, 2, 4, 6, 8],
        marks=[(1, f(1), "1 cm²: 1.65"), (2, f(2), "2 cm²: 5.44 (×3.3)")])


# --------------------------------------------------------------------------
# Es. 3 — channel routing
# --------------------------------------------------------------------------
TOP = ["A", "B", "C", "", "A", "D", "C", "E"]
BOT = ["", "A", "B", "C", "D", "E", "", ""]


def fig_channel(routed):
    xs = lambda c: 70 + (c - 1) * 70
    n = 5 if routed else 2
    ytop, ybot = 56, 56 + 36 * (n + 1)
    b = [T(8, ytop - 30, "sopra", "tm"), T(8, ybot + 40, "sotto", "tm")]
    for c in range(1, 9):
        b.append(T(xs(c), ytop - 38, str(c), "tm", "middle"))
        if TOP[c - 1]:
            b.append(T(xs(c), ytop - 14, TOP[c - 1], "t tb", "middle"))
        if BOT[c - 1]:
            b.append(T(xs(c), ybot + 28, BOT[c - 1], "t tb", "middle"))
    if routed:
        tracks = {"C": 1, "B": 2, "A": 3, "D": 4, "E": 5}
        iv = {"A": (1, 5), "B": (2, 3), "C": (3, 7), "D": (5, 6), "E": (6, 8)}
        cols = {"A": "acc", "B": "amb", "C": "acc", "D": "amb", "E": "acc"}
        for net, t in tracks.items():
            y = ytop + 36 * t
            a, z = iv[net]
            b.append(line(xs(a), y, xs(z), y, f"ln thick {cols[net]}"))
            b.append(T(xs(z) + 14, y + 4, net, "tw" if cols[net] == "amb" else "ta"))
            for c in range(1, 9):
                if TOP[c - 1] == net:
                    b.append(line(xs(c), ytop - 6, xs(c), y, f"ln thin {cols[net]}")); b.append(dot(xs(c), y, 3))
                if BOT[c - 1] == net:
                    b.append(line(xs(c), ybot + 8, xs(c), y, f"ln thin {cols[net]}")); b.append(dot(xs(c), y, 3))
        b.append(T(xs(1) - 30, ytop + 36 * 3 + 4, "", "tm"))
    else:
        for c in range(1, 9):
            if TOP[c - 1]:
                b.append(line(xs(c), ytop - 6, xs(c), ytop + 10, "ln thin mut"))
            if BOT[c - 1]:
                b.append(line(xs(c), ybot + 8, xs(c), ybot - 10, "ln thin mut"))
        b.append(T(xs(1), (ytop + ybot) / 2 + 4, "tracce: da trovare (almeno 3? di più?)", "tw"))
    return svg(640, ybot + 56, "".join(b),
               "Canale di routing con i terminali delle net A-E" + (" e le cinque tracce del left-edge" if routed else ""))


# --------------------------------------------------------------------------
# Es. 4 — α-power
# --------------------------------------------------------------------------
def fig_alpha4():
    f1 = lambda v: 0.5 * (v - 0.36) ** 0.58
    f2 = lambda v: v - 0.36
    return mplot(
        [(f1, "curve", "α-power: D·(V_{GS}−V_T)^(α/2)", (0.9, "l")),
         (f2, "curve4", "primo ordine: V_{GS}−V_T", (0.9, "l"))],
        (0.36, 1.0), (0, 0.7), "V_{GS} (V)", "V_{DS,sat} (V)",
        [0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0], [0, 0.2, 0.4, 0.6],
        marks=[(1.0, f1(1.0), "0.386 V")],
        notes=[(0.4, 0.64, "a 1 V il primo ordine darebbe 0.64 V (linea tratteggiata)", "tm")])


# --------------------------------------------------------------------------
# Es. 5 — sottosoglia
# --------------------------------------------------------------------------
def fig_sub5():
    S1, S2 = 0.0898, 0.1078
    f1 = lambda v: 10 ** ((v - 0.30) / S1)
    f2 = lambda v: 10 ** ((v - 0.30) / S2)
    return mplot(
        [(f1, "curve", "S = 90 mV (300 K)", (0.16, "l")),
         (f2, "curve2", "S = 108 mV (360 K)", (0.30, "r"))],
        (0, 0.4), (1e-4, 10), "V_{GS} (V)", "I_D / I_{D0} (scala log)",
        [0, 0.1, 0.2, 0.3, 0.4], [1e-4, 1e-3, 1e-2, 1e-1, 1, 10], logy=True,
        yfmt=lambda v: "10^" + str(int(round(math.log10(v)))),
        notes=[(0.012, 2e-3, "I_{OFF}/I_{D0}: 4.6·10⁻⁴ (300 K)  →  1.6·10⁻³ (360 K)", "tm"),
               (0.012, 6e-4, "rapporto I_{D0}/I_{OFF}: 2.2·10³ → 6.1·10²", "tm")],
        marks=[])


# --------------------------------------------------------------------------
# Es. 6 — FO4
# --------------------------------------------------------------------------
def fig_fo46():
    b = []
    for y, k in ((20, 1), (150, 3)):
        b.append(T(10, y + 8, f"Invertitori {k}×:", "ta tb"))
        b.append(rect(10, y + 20, 110, 48, "bx"))
        b.append(T(65, y + 40, f"Inv {k}×", "t tb", "middle")); b.append(T(65, y + 58, f"R = R_o/%d" % k if k > 1 else "R = R_o", "tm", "middle"))
        b.append(arrow(120, y + 44, 210, y + 44))
        for i in range(4):
            yy = y + 6 + i * 20
            b.append(rect(210, yy, 100, 16, "bx", 4))
            b.append(T(260, yy + 12, f"Inv {k}×", "tm", "middle"))
        b.append(T(330, y + 30, f"carico = 4·{k}·C_{{go}}", "ta"))
        b.append(T(330, y + 50, f"FO4 = 0.69·(R_o/{k})·{4*k}·C_{{go}} = 8.28 ps" if k > 1 else "FO4 = 0.69·R_o·4·C_{go} = 8.28 ps", "tm"))
    b.append(T(10, 270, "Ingrandendo tutto di k, R cala di k e C cresce di k: il prodotto RC (cioè il FO4) non cambia.", "tw"))
    return svg(760, 288, "".join(b), "Il FO4 non dipende dalla taglia degli invertitori")


# --------------------------------------------------------------------------
# Es. 7 — barre C_in
# --------------------------------------------------------------------------
def fig_gates7():
    b = []
    x0, scale = 190, 70
    data = [("NOR2", 1, 4, "5/3"), ("NAND3", 3, 2, "5/3"), ("AOI22", 2, 4, "2")]
    for i, (name, n, p, g) in enumerate(data):
        y = 20 + i * 54
        b.append(T(x0 - 14, y + 20, name, "t tb", "end"))
        b.append(f'<rect x="{x0}" y="{y}" width="{n*scale}" height="30" class="barn"/>')
        b.append(f'<rect x="{x0+n*scale}" y="{y}" width="{p*scale}" height="30" class="barp"/>')
        b.append(T(x0 + n * scale / 2, y + 20, f"NMOS {n}W_o", "t", "middle", 'style="fill:#fff"'))
        b.append(T(x0 + n * scale + p * scale / 2, y + 20, f"PMOS {p}W_o", "t", "middle", 'style="fill:#fff"'))
        b.append(T(x0 + (n + p) * scale + 12, y + 20, f"C_{{in}} = {n+p}·C_0 = {(n+p)*0.1:.1f} fF   g = {g}", "ta tb"))
    b.append(T(x0, 190, "NOR2 e NAND3 hanno lo stesso C_in e quindi lo stesso g = 5/3, pur essendo porte diverse.", "tw"))
    return svg(840, 205, "".join(b), "Capacità d'ingresso di NOR2, NAND3 e AOI22 divisa in contributo NMOS e PMOS")


# --------------------------------------------------------------------------
# Es. 8 — cammino
# --------------------------------------------------------------------------
ARR8 = [(100, 190), (320, 410), (570, 650)]


def chain8(rows):
    b = []
    y = 40
    b += blocks(rows, y)
    return b


def fig_path8_trace():
    b = blocks([
        (10, 90, "Inv 1×", "g = 1", "C_{in} = C_{go}", "bx"),
        (190, 130, "NAND2  ?×", "g = 4/3", "C_{in} = ?", "bx am"),
        (410, 160, "Inv  ?×", "g = 1", "C_{in} = ?", "bx am"),
        (650, 100, "C_L = ?", "", "", "bx gr"),
    ], 40)
    for (x1, x2) in ARR8:
        b.append(arrow(x1, 66, x2, 66))
        b.append(T((x1 + x2) / 2, 34, "h = ?", "tw", "middle"))
    b.append(T(10, 150, "T = 15·t_{p0} (ottimo), N = 3, G = 4/3; t_{p0} = 2.07 ps.", "tm"))
    return svg(780, 168, "".join(b), "Cammino inverter, NAND2, inverter con carico incognito")


def fig_path8_sol():
    b = blocks([
        (10, 90, "Inv 1×", "f = 5", "C_{in} = 1 C_{go}", "bx"),
        (190, 130, "NAND2  3.75×", "f = 5", "C_{in} = 5 C_{go}", "bx"),
        (410, 160, "Inv  18.75×", "f = 5", "C_{in} = 18.75 C_{go}", "bx"),
        (650, 100, "C_L", "", "= 93.75 C_{go} = 28.1 fF", "bx gr"),
    ], 40)
    for (x1, x2), lab in zip(ARR8, ["h = 5", "h = 3.75", "h = 5"]):
        b.append(arrow(x1, 66, x2, 66))
        b.append(T((x1 + x2) / 2, 34, lab, "tw", "middle"))
    b.append(T(10, 150, "F = G·H = (4/3)·93.75 = 125;  f = 125^{1/3} = 5;  T = 3·5·2.07 ps = 31.05 ps (= 15 t_{p0})", "tm"))
    return svg(780, 168, "".join(b), "Taglie ottime del cammino con carico di 28.1 fF")


# --------------------------------------------------------------------------
# Es. 9 — tau(K)
# --------------------------------------------------------------------------
def fig_tau9():
    f = lambda K: 76.44 + 3 * K + 18 / K
    return mplot(
        [(f, "curve", "", (1, "r"))],
        (0.7, 4.5), (88, 100), "numero di tratti K", "τ (ps)",
        [1, 1.5, 2, 2.449, 3, 4], [88, 90, 92, 94, 96, 98, 100],
        marks=[(2.449, f(2.449), "K* = 2.45")],
        notes=[(1.02, 97.6, "K=1: 97.44", "tm"), (1.55, 89.0, "K=2 = K=3: 91.44", "tm"), (3.55, 93.3, "K=4: 92.94", "tm")],
        xfmt=lambda v: "2.45" if abs(v - 2.449) < 1e-3 else f"{v:g}")


# --------------------------------------------------------------------------
# Es. 10 — fattore di ritardo del crosstalk
# --------------------------------------------------------------------------
def fig_xt10():
    cur = []
    for k, cls in ((0, "curve4"), (1, "curve3"), (2, "curve2"), (4, "curve")):
        cur.append(((lambda r, k=k: 1 + k * r), cls, f"k = {k}", (0.9, "l")))
    return mplot(
        cur, (0, 1), (0.8, 5.2), "r = C_C / C_G", "t_p / t_{p0}",
        [0, 0.25, 0.4, 0.5, 0.75, 1], [1, 2, 2.6, 3, 4, 5],
        marks=[(0.4, 2.6, "r = 0.4: 2.6")],
        notes=[(0.03, 2.1, "limite 2·t_{p0}: r ≤ 0.25 (k = 4)", "tw")],
        xfmt=lambda v: f"{v:g}")


# --------------------------------------------------------------------------
# Es. 11 — forme d'onda latch / flip-flop
# --------------------------------------------------------------------------
X0, SC = 90, 20  # 20 px per ns


def levels(steps, end=30):
    """steps: [(t, livello)] -> poligonale (t in ns)."""
    pts, prev = [], None
    for t, lv in steps:
        yy = 0 if lv else 1
        if prev is not None:
            pts.append((t, prev))
        pts.append((t, yy))
        prev = yy
    pts.append((end, prev))
    return pts


def wave_path(row_y, steps, cls, end=30, h=24):
    pts = [(X0 + t * SC, row_y + yy * h) for t, yy in levels(steps, end)]
    return poly(pts, cls)


CK_STEPS = [(0, 1), (5, 0), (10, 1), (15, 0), (20, 1), (25, 0), (30, 0)]
D_STEPS = [(0, 0), (2, 1), (7, 0), (9, 1), (17, 0), (30, 0)]
QL_STEPS = [(0, 0), (2, 1), (20, 0), (30, 0)]
QF_STEPS = [(0, 0), (10, 1), (20, 0), (30, 0)]
QT = [1, 4, 8, 12, 18, 22]


def fig_wave11(with_q):
    rows = [("CK", 40), ("D", 100)] + ([("Q latch", 160), ("Q flip-flop", 220)] if with_q else [])
    H = 310 if with_q else 190
    b = []
    for name, y in rows:
        b.append(T(X0 - 12, y + 18, name, "t tb", "end"))
        b.append(line(X0, y + 24, X0 + 30 * SC, y + 24, "grid"))
    b.append(wave_path(40, CK_STEPS, "wv"))
    b.append(wave_path(100, D_STEPS, "wv2"))
    if with_q:
        b.append(wave_path(160, QL_STEPS, "wv3"))
        b.append(wave_path(220, QF_STEPS, "wv3"))
    for t in (0, 5, 10, 15, 20, 25, 30):
        b.append(T(X0 + t * SC, H - 22, str(t), "tm", "middle"))
    b.append(T(X0 + 15 * SC, H - 4, "t (ns)", "t", "middle"))
    for t in QT:
        b.append(line(X0 + t * SC, 24, X0 + t * SC, H - 36, "ln thin dash mut"))
        b.append(T(X0 + t * SC, 20, str(t), "tw", "middle"))
    if with_q:
        b.append(T(X0 + 7 * SC, 150, "impulso basso a CK=0: non visto", "tm", "middle"))
    return svg(X0 + 30 * SC + 30, H, "".join(b),
               "CK, D e le uscite di latch e flip-flop" if with_q else "CK e D da applicare a latch e flip-flop")


# --------------------------------------------------------------------------
# Es. 12 — registro a scorrimento
# --------------------------------------------------------------------------
def fig_shift12():
    b = []
    b.append(T(10, 24, "Versione  <=  (non bloccante): tre flip-flop in cascata", "ta tb"))
    labs = ["d", "a", "b", "c"]
    for i in range(3):
        x = 70 + i * 160
        b.append(rect(x, 40, 70, 46, "bx"))
        b.append(T(x + 35, 68, "FF", "t tb", "middle"))
        b.append(arrow(x - 40 if i else 20, 63, x, 63))
        b.append(T(x - 22 if i else 12, 54, labs[i], "ta tb", "middle" if i else "start"))
    b.append(arrow(70 + 2 * 160 + 70, 63, 70 + 2 * 160 + 130, 63)); b.append(T(70 + 2 * 160 + 100, 54, "c", "ta tb", "middle"))
    b.append(T(10, 112, "c_k = d_{k−2}: il dato arriva dopo tre fronti", "tm"))
    b.append(T(10, 146, "Versione  =  (bloccante): un solo flip-flop", "tw tb"))
    b.append(rect(300, 160, 70, 46, "bx am")); b.append(T(335, 188, "FF", "t tb", "middle"))
    b.append(arrow(20, 183, 300, 183)); b.append(T(12, 174, "d", "ta tb"))
    b.append(arrow(370, 183, 450, 183)); b.append(T(410, 174, "c", "ta tb", "middle"))
    b.append(T(120, 174, "a = d,  b = a = d  (fili)", "tm", "middle"))
    b.append(T(10, 232, "a e b sono solo nomi per lo stesso valore: dopo ogni fronte a = b = c = d.", "tm"))
    return svg(700, 250, "".join(b), "Registro a scorrimento con assegnamenti non bloccanti e bloccanti")


# --------------------------------------------------------------------------
# Es. 13 — grafi FSM e uscite
# --------------------------------------------------------------------------
def node(x, y, name, sub="", am=False):
    s = f'<circle cx="{x}" cy="{y}" r="26" class="nd{" am" if am else ""}"/>'
    s += T(x, y + (-1 if sub else 5), name, "t tb", "middle")
    if sub:
        s += T(x, y + 14, sub, "tm", "middle")
    return s


def edge(x1, y1, x2, y2, label, bend=0, dy=0, lx=0):
    """Arco con eventuale curvatura (bend px perpendicolare)."""
    dx, dyy = x2 - x1, y2 - y1
    L = math.hypot(dx, dyy)
    ux, uy = dx / L, dyy / L
    sx_, sy_ = x1 + ux * 26, y1 + uy * 26
    ex, ey = x2 - ux * 29, y2 - uy * 29
    mx, my = (sx_ + ex) / 2 - uy * bend, (sy_ + ey) / 2 + ux * bend
    path = f'<path d="M {sx_:.1f} {sy_:.1f} Q {mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}" class="ln"/>'
    ang = math.atan2(ey - my, ex - mx)
    a = 8
    p1 = (ex - a * math.cos(ang - 0.45), ey - a * math.sin(ang - 0.45))
    p2 = (ex - a * math.cos(ang + 0.45), ey - a * math.sin(ang + 0.45))
    head = f'<polygon points="{ex:.1f},{ey:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" class="arw"/>'
    tx, ty = (sx_ + 2 * mx + ex) / 4 + lx, (sy_ + 2 * my + ey) / 4 + dy
    return path + head + T(tx, ty, label, "tw tb", "middle")


def selfloop(x, y, label, up=True):
    s = -1 if up else 1
    path = (f'<path d="M {x-12} {y+s*24} C {x-30} {y+s*60} {x+30} {y+s*60} {x+12} {y+s*24}" class="ln"/>')
    head = f'<polygon points="{x+12},{y+s*24} {x+19},{y+s*34} {x+6},{y+s*33}" class="arw"/>'
    return path + head + T(x, y + s * 66 + (0 if up else 10), label, "tw tb", "middle")


def fig_fsm13():
    b = []
    b.append(T(10, 20, "Moore (4 stati, z nello stato)", "ta tb"))
    xs = [70, 230, 390, 550]
    y = 110
    b.append(node(xs[0], y, "S0", "z=0")); b.append(node(xs[1], y, "S1", "z=0"))
    b.append(node(xs[2], y, "S2", "z=0")); b.append(node(xs[3], y, "S3", "z=1", am=True))
    b.append(selfloop(xs[0], y, "x=0")); b.append(selfloop(xs[1], y, "x=1"))
    b.append(edge(xs[0], y, xs[1], y, "x=1", dy=20))
    b.append(edge(xs[1], y, xs[2], y, "x=0", dy=20))
    b.append(edge(xs[2], y, xs[3], y, "x=1", dy=20))
    b.append(edge(xs[2], y, xs[0], y, "x=0", bend=-120, dy=10))
    b.append(edge(xs[3], y, xs[2], y, "x=0", bend=38, dy=-4))
    b.append(edge(xs[3], y, xs[1], y, "x=1", bend=80, dy=-4))
    # Mealy
    b.append(T(10, 250, "Mealy (3 stati, z sugli archi: x / z)", "ta tb"))
    ym = 340
    xm = [90, 290, 490]
    b.append(node(xm[0], ym, "S0")); b.append(node(xm[1], ym, "S1")); b.append(node(xm[2], ym, "S2"))
    b.append(selfloop(xm[0], ym, "0/0")); b.append(selfloop(xm[1], ym, "1/0"))
    b.append(edge(xm[0], ym, xm[1], ym, "1/0", dy=20))
    b.append(edge(xm[1], ym, xm[2], ym, "0/0", dy=20))
    b.append(edge(xm[2], ym, xm[0], ym, "0/0", bend=-80, dy=6))
    b.append(edge(xm[2], ym, xm[1], ym, "1/1", bend=34, dy=-4))
    return svg(640, 440, "".join(b), "Grafi degli stati del riconoscitore 101, versioni Moore e Mealy")


def fig_wave13():
    xin = [1, 0, 1, 0, 1, 1, 0, 1, 0, 1]
    zl = [0, 0, 1, 0, 1, 0, 0, 1, 0, 1]
    zm = [0, 0, 0, 1, 0, 1, 0, 0, 1, 0]
    cw, x0 = 56, 110
    b = []
    rows = [("x", 30, xin, "wv2"), ("z Mealy", 100, zl, "wv"), ("z Moore", 170, zm, "wv3")]
    for name, y, bits, cls in rows:
        b.append(T(x0 - 12, y + 18, name, "t tb", "end"))
        b.append(line(x0, y + 24, x0 + 10 * cw, y + 24, "grid"))
        pts, prev = [], None
        for i, v in enumerate(bits):
            yy = y if v else y + 24
            if prev is not None and prev != yy:
                pts.append((x0 + i * cw, prev))
            pts.append((x0 + i * cw, yy))
            prev = yy
        pts.append((x0 + 10 * cw, prev))
        b.append(poly(pts, cls))
    for i in range(10):
        b.append(line(x0 + i * cw, 20, x0 + i * cw, 210, "ln thin dash mut"))
        b.append(T(x0 + i * cw + cw / 2, 232, str(i + 1), "tm", "middle"))
    b.append(T(x0 + 5 * cw, 252, "ciclo di clock", "t", "middle"))
    b.append(T(x0 + 10 * cw + 8, 118, "la Mealy risponde nello stesso ciclo", "tw"))
    b.append(T(x0 + 10 * cw + 8, 188, "la Moore un ciclo dopo", "tw"))
    return svg(x0 + 10 * cw + 280, 262, "".join(b), "Uscite z della Mealy e della Moore sul flusso di ingresso")


# --------------------------------------------------------------------------
# Es. 14 — timing
# --------------------------------------------------------------------------
def fig_time14():
    b = []
    sc = 1.15
    x0 = 20

    def bar(y, segs, label):
        x = x0
        b.append(T(x0, y - 8, label, "ta tb"))
        for w, cls, txt in segs:
            b.append(f'<rect x="{x:.1f}" y="{y}" width="{w*sc:.1f}" height="34" class="{cls}" stroke="var(--card)" stroke-width="1.5"/>')
            if w * sc > 40:
                b.append(T(x + w * sc / 2, y + 22, txt, "t", "middle", 'style="fill:#fff"'))
            x += w * sc
        return x

    bar(40, [(40, "barn", "t_q 40"), (420, "barp", "t_{c,max} 420"), (30, "barn", "t_s 30")], "Ideale: T_{min} = 490 ps (2.04 GHz)")
    bar(120, [(40, "barn", "t_q 40"), (420, "barp", "t_{c,max} 420"), (30, "barn", "t_s 30"), (15, "barg", "Δ"), (10, "barg", "2T_J")],
        "Con skew Δ = 15 ps e jitter T_J = 5 ps: T_{min} = 515 ps (1.94 GHz)")
    b.append(T(x0 + 40 * sc, 118 + 56, "", "tm"))
    b.append(T(x0, 214, "Hold:  t_q + t_{c,min} = 55 ps   contro   t_h + 2T_J + Δ = 25 + 10 + 15 = 50 ps   →   margine 5 ps", "tw tb"))
    b.append(T(x0, 236, "Skew massimo per l'hold:  Δ < 30 ps  (T_J = 0)  ;  Δ < 20 ps  (T_J = 5 ps)", "tm"))
    return svg(640, 252, "".join(b), "Bilancio del periodo con skew e jitter e margine di hold")


def fig_pipe14():
    b = []
    xs = [20, 190, 360, 530]
    for i, x in enumerate(xs):
        b.append(rect(x, 40, 50, 46, "bx"))
        b.append(T(x + 25, 68, "FF", "t tb", "middle"))
        if i < 3:
            b.append(arrow(x + 50, 63, xs[i + 1], 63))
            wlab = ["150 ps", "140 ps", "130 ps"][i]
            b.append(rect(x + 70, 48, 90, 30, "bx am", 5))
            b.append(T(x + 115, 68, f"logica {wlab}", "tw", "middle"))
    b.append(arrow(xs[3] + 50, 63, 630, 63))
    b.append(T(20, 130, "T_{pipe} = t_q + t_s + max(150, 140, 130) = 40 + 30 + 150 = 220 ps  →  4.55 GHz (2.2× più veloce di 490 ps)", "ta tb"))
    b.append(T(20, 154, "Latenza: tre cicli (660 ps) per il primo dato; poi un dato a ogni fronte. Non si scende sotto t_q + t_s = 70 ps.", "tm"))
    b.append(T(20, 178, "Per T ≤ 250 ps con N stadi bilanciati: 70 + 420/N ≤ 250  →  N ≥ 2.33  →  N = 3.", "tm"))
    return svg(660, 196, "".join(b), "Pipeline con tre stadi di logica e quattro registri")


# --------------------------------------------------------------------------
# Es. 15 — albero e skew da fili
# --------------------------------------------------------------------------
def fig_tree15(sol):
    b = []
    b.append('<circle cx="40" cy="120" r="14" class="bx"/>'); b.append(T(40, 124, "P", "t tb", "middle"))
    b.append(line(54, 120, 120, 120)); b.append(dot(120, 120))
    b.append(line(120, 120, 120, 60)); b.append(line(120, 120, 120, 180))
    b.append(arrow(120, 60, 190, 60)); b.append(arrow(120, 180, 190, 180))
    b.append(rect(190, 36, 110, 48, "bx")); b.append(T(245, 56, "Inv 10X", "t tb", "middle")); b.append(T(245, 74, "ramo 1", "tm", "middle"))
    s2 = "Inv 9X" if sol else "Inv 8X  (?)"
    b.append(rect(190, 156, 110, 48, "bx am")); b.append(T(245, 176, s2, "t tb", "middle")); b.append(T(245, 194, "ramo 2", "tm", "middle"))
    b.append(arrow(300, 60, 380, 60)); b.append(arrow(300, 180, 380, 180))
    b.append(rect(380, 40, 120, 40, "bx gr")); b.append(T(440, 65, "C = 140 fF", "t", "middle"))
    b.append(rect(380, 160, 120, 40, "bx gr")); b.append(T(440, 185, "C = 130 fF", "t", "middle"))
    if sol:
        b.append(T(520, 58, "t₁ = 1.8·140/3.6 = 70.0 ps", "tm"))
        b.append(T(520, 76, "(10X: 10·0.36 = 3.6 fF)", "tm"))
        b.append(T(520, 178, "8X: 81.25 ps (Δ = 11.25)", "tm"))
        b.append(T(520, 196, "9X: 72.2 ps (Δ = +2.2) ;  10X: 65.0 (Δ = −5)", "tm"))
        b.append(T(520, 214, "X ideale = 9.29", "tw"))
    else:
        b.append(T(520, 58, "t = t_o · C_{carico} / C_{ingresso}", "tm"))
        b.append(T(520, 178, "skew = t₂ − t₁", "tm"))
    return svg(820, 232, "".join(b), "Albero di clock con due rami e un inverter per ramo")


def fig_skew15():
    f = lambda R: 0.69 * (0.301 * R - 13.2) if R is not None else None
    # R in ohm: R''[kΩ]=R/1000; 0.69*(301*R/1000 - 13.2)
    g = lambda R: 0.69 * (301 * R / 1000 - 13.2)
    return mplot(
        [(g, "curve", "Δ(R'')", (95, "l"))],
        (0, 100), (-10, 14), "R'' della linea 2 (Ω)", "skew Δ (ps)",
        [0, 20, 40, 60, 80, 100], [-8, -4, 0, 4, 8, 12],
        marks=[(43.9, 0.0, "Δ = 0 a 43.9 Ω")],
        notes=[(50, 3.6, "a 45 Ω: Δ = 0.24 ps", "tm")],
        xfmt=lambda v: f"{v:g}")


# --------------------------------------------------------------------------
FIGS = {
    "COST1": (fig_cost1(), "Costo per chip in funzione del volume (scala log): la FPGA parte bassa ma sale ripida; l'ASIC parte alto ma scende. Pareggio a $N^*=42\\,500$ pezzi ($60.47\\ €$)."),
    "AREA2": (fig_area2(), "Costo di processo relativo $A\\,e^{AD}$ con $D=0.5\\ \\text{cm}^{-2}$: oltre la retta (costo lineare in $A$) perché $A$ compare due volte. Raddoppiare l'area costa $3.3$ volte."),
    "CHANTR": (fig_channel(False), "Il canale dell'Es. 3: terminali sopra e sotto, colonne da 1 a 8."),
    "CHAN3": (fig_channel(True), "Il risultato del left-edge: cinque tracce, una per net, nell'ordine imposto dalla catena $C\\to B\\to A\\to D\\to E$ (la densità sarebbe solo 3)."),
    "ALPHA4": (fig_alpha4(), "$V_{DS,sat}$ in funzione di $V_{GS}$: l'α-power law sta sempre sotto $V_{GS}-V_T$ (saturazione anticipata)."),
    "SUB5": (fig_sub5(), "Corrente sottosoglia in scala log, normalizzata a $I_{D0}$ (a $V_{GS}=V_T=0.30\\ \\text{V}$): a 360 K la pendenza peggiora e $I_{OFF}$ sale di 3.6 volte (solo effetto di $V_{th}$)."),
    "FO46": (fig_fo46(), "Il FO4 è lo stesso per invertitori 1× e 3×."),
    "GATES7": (fig_gates7(), "Capacità d'ingresso per ingresso, divisa in NMOS e PMOS (unità $C_0=0.1\\ \\text{fF}$): NOR2 e NAND3 coincidono in $C_{in}$ e quindi in $g$."),
    "PATH8T": (fig_path8_trace(), "Il cammino dell'Es. 8 con le incognite."),
    "PATH8": (fig_path8_sol(), "Taglie ottime con $f=5$ in ogni stadio."),
    "TAU9": (fig_tau9(), "$\\tau(K)$ per $L=300\\ \\mu\\text{m}$: minimo piatto vicino a $K^*=2.45$; $K=2$ e $K=3$ sono pari."),
    "XT10": (fig_xt10(), "Il ritardo normalizzato $t_p/t_{p0}=1+k\\,r$ al variare di $r$ per diversi $k$ (da 0 a 4)."),
    "WAVE11T": (fig_wave11(False), "I segnali da applicare. Le linee tratteggiate segnano gli istanti da leggere."),
    "WAVE11": (fig_wave11(True), "Uscita del latch (trasparente a CK=1) e del flip-flop (fronte di salita): il latch propaga D mentre CK=1, il flip-flop campiona ai fronti 0, 10 e 20 ns."),
    "SHIFT12": (fig_shift12(), "Le due versioni del codice: tre flip-flop in cascata con `<=`, un solo flip-flop con `=`."),
    "FSM13": (fig_fsm13(), "Grafi del riconoscitore di 101: Moore con 4 stati (uscita nel nodo), Mealy con 3 stati (uscita sull'arco)."),
    "WAVE13": (fig_wave13(), "Uscite $z$ per $x=1,0,1,0,1,1,0,1,0,1$: la Mealy è in anticipo di un ciclo."),
    "TIME14": (fig_time14(), "Il periodo minimo come somma di termini; skew e jitter si aggiungono, e riducono il margine di hold."),
    "PIPE14": (fig_pipe14(), "Pipeline a tre stadi: il periodo dipende dallo stadio più lento."),
    "TREE15T": (fig_tree15(False), "L'albero dell'Es. 15: un inverter per ramo."),
    "TREE15": (fig_tree15(True), "Ritardi dei due rami e taglie candidate per il ramo 2."),
    "SKEW15": (fig_skew15(), "Lo skew da fili in funzione di $R''$ (con $C''=90\\ \\text{fF}$): si annulla a $43.9\\ \\Omega$, molto vicino ai $45\\ \\Omega$ del dimensionamento a 200 nm."),
}

TRACE_FIGS = {3: ["CHANTR"], 8: ["PATH8T"], 11: ["WAVE11T"], 15: ["TREE15T"]}
SOL_FIGS = {
    1: {"Punto 2": ["COST1"]},
    2: {"Punto 2": ["AREA2"]},
    3: {"Punto 2": ["CHAN3"]},
    4: {"Punto 1": ["ALPHA4"]},
    5: {"Punto 4": ["SUB5"]},
    6: {"Punto 3": ["FO46"]},
    7: {"Punto 1": ["GATES7"]},
    8: {"Punto 1": ["PATH8"]},
    9: {"Punto 2": ["TAU9"]},
    10: {"Punto 2": ["XT10"]},
    11: {"Punto 1": ["WAVE11"]},
    12: {"Punto 2": ["SHIFT12"]},
    13: {"Punto 1": ["FSM13"], "Punto 2": ["WAVE13"]},
    14: {"Punto 2": ["TIME14"], "Punto 5": ["PIPE14"]},
    15: {"Punto 2": ["TREE15"], "Punto 3": ["SKEW15"]},
}

g2.FIGS.clear()
g2.FIGS.update(FIGS)


# --------------------------------------------------------------------------
# Convertitore: link con nomi di lezione leggibili e blocchi di codice
# --------------------------------------------------------------------------
class ConvB(g2.Conv):
    def __init__(self):
        super().__init__()
        self.codes = []

    def link(self, m):
        inner = m.group(1)
        pm = re.match(r"(.+?)\.pdf#page=(\d+)$", inner)
        if pm:
            vm = re.match(r"Lez007_Verilog0(\d)", pm.group(1))
            if vm:
                return f"Verilog {vm.group(1)} p. {pm.group(2)}"
        series = {"pseudoesercizi-prima-prova": "serie 1", "pseudoesercizi-prima-prova-2": "serie 2",
                  "pseudoesercizi-prima-prova-3": "serie 3"}
        if inner in series:
            return f'<a href="{inner}.html">{series[inner]}</a>'
        if inner == "pseudoesercizio-mix-15-minuti":
            return '<a href="pseudoesercizio-mix-15-minuti.html">mix da 15 minuti</a>'
        return super().link(m)

    def blocks(self, text):
        def rep(mm):
            self.codes.append(mm.group(1))
            return f"\n\n@@CODE{len(self.codes)-1}@@\n\n"
        text = re.sub(r"```\n(.*?)```", rep, text, flags=re.S)
        out = super().blocks(text)
        res = []
        for t, h in out:
            cm = re.fullmatch(r"<p>@@CODE(\d+)@@</p>", h)
            if cm:
                code = self.codes[int(cm.group(1))].rstrip("\n")
                res.append(("code", "<pre>" + g2.esc(code) + "</pre>"))
            else:
                res.append((t, h))
        return res


def build():
    raw = MD.read_text(encoding="utf-8")
    raw = re.sub(r"\A---\n.*?\n---\n", "", raw, flags=re.S)
    raw = re.sub(r"\n_Aggiornato:.*\Z", "\n", raw, flags=re.S)
    parts = re.split(r"^# Parte 1 — Tracce\s*$", raw, flags=re.M)
    intro, rest = parts[0], parts[1]
    parts2 = re.split(r"^# Parte 2 — Soluzioni\s*$", rest, flags=re.M)
    tracce, soluzioni = parts2[0], parts2[1]
    sol_main, ricordare = re.split(r"^## Cosa ricordare\s*$", soluzioni, flags=re.M)

    conv = ConvB()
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
    assert len(tr) == len(so) == 16, (len(tr), len(so))

    body = []
    for n, ((tt, tb), (st, sb)) in enumerate(zip(tr, so), start=1):
        m = re.match(r"Esercizio \d+ — (.*?) \((.*)\)$", tt)
        title, lez = m.group(1), m.group(2)
        body.append(f'<h2 id="es{n}">Esercizio {n} — {title} <span class="badge">{lez}</span></h2>')
        trace_html = g2.render_blocks(conv, conv.blocks(tb), figs_before_list=TRACE_FIGS.get(n))
        body.append(f'<div class="card">{trace_html}</div>')
        sol_html = g2.render_blocks(conv, conv.blocks(sb), figs_by_heading=SOL_FIGS.get(n))
        body.append(f'<details class="sol"><summary>Soluzione dell\'Esercizio {n}</summary>'
                    f'<div class="body">{sol_html}</div></details>')

    ric = "\n".join(h for t, h in conv.blocks(ricordare))
    body.append(f'<div class="card"><h3 style="margin-top:0">Cosa ricordare</h3>{ric}</div>')

    head = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Esercizi brevi su tutti gli argomenti</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <h1>Esercizi brevi su tutti gli argomenti — domande dirette e inverse</h1>
  <p>Architettura dei Sistemi Integrati — LM Ingegneria Informatica, UNINA</p>
  <p>{head_p[3:-4]}</p>
</header>
<nav class="toc">
  <a href="#es1">1–3 · costi e flusso</a>
  <a href="#es4">4–5 · MOS</a>
  <a href="#es6">6–8 · porte e effort</a>
  <a href="#es9">9–10 · fili</a>
  <a href="#es11">11 · registri</a>
  <a href="#es12">12–13 · Verilog e FSM</a>
  <a href="#es14">14–15 · timing e clock</a>
  <a href="#es16">16 · vero/falso</a>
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
