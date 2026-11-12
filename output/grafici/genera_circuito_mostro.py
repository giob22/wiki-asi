# -*- coding: utf-8 -*-
"""
Genera output/circuito-mostro-intercorso.html (file HTML autonomo).

Un solo circuito "esagerato" che mette insieme tutti gli argomenti della prima prova:
una porta complessa a 6 ingressi disegnata a transistor (figura 1) dentro un cammino
registro -> logica -> fili con ripetitori -> registro, con diramazioni, ramo RC e skew di
clock (figura 2). Figure e dati inventati sul modello della prima prova (🧩).

Uso:  python genera_circuito_mostro.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import genera_pseudoesercizi_prima_prova as g1  # noqa: E402
from genera_pseudoesercizi_prima_prova import (  # noqa: E402
    T, line, poly, dot, rect, arrow, zig, ground, cap_down, svg, mos, blocks,
    rails_label,
)

OUT = HERE.parents[0] / "circuito-mostro-intercorso.html"


# --------------------------------------------------------------------------
# Figura 1: la porta complessa a transistor  y = NOT[ A(B+C) + DEF ]
# --------------------------------------------------------------------------
def fig_gate():
    b = []
    # alimentazione
    b.append(line(60, 15, 720, 15)); b.append(rails_label(56, 19, "V_{DD}", "end"))
    xa, xb = 120, 270
    # --- pull-up livello 1: A  ||  (B serie C)
    b.append(line(xa, 15, xa, 30)); b.append(mos(xa, 30, "p", "A", "6W_o"))
    b.append(line(xb, 15, xb, 30)); b.append(mos(xb, 30, "p", "B", "6W_o"))
    b.append(line(xb, 90, xb, 105)); b.append(mos(xb, 105, "p", "C", "6W_o"))
    b.append(line(xa, 90, xa, 180)); b.append(line(xb, 165, xb, 180))
    # nodo interno n1
    b.append(line(xa, 180, 660, 180)); b.append(dot(xb, 180))
    b.append(T(xa + 6, 172, "nodo interno", "tm"))
    # --- pull-up livello 2: D || E || F
    for x, nm in ((420, "D"), (540, "E"), (660, "F")):
        b.append(line(x, 180, x, 195)); b.append(mos(x, 195, "p", nm, "6W_o"))
        b.append(line(x, 255, x, 270))
    b.append(dot(420, 180)); b.append(dot(540, 180))
    # --- nodo di uscita y
    b.append(line(120, 270, 740, 270))
    b.append(dot(420, 270)); b.append(dot(540, 270)); b.append(dot(660, 270))
    b.append(arrow(700, 270, 760, 270)); b.append(T(768, 274, "y", "t tb"))
    # --- pull-down ramo 1: A in serie a (B || C)
    b.append(dot(120, 270)); b.append(line(120, 270, 120, 285))
    b.append(mos(120, 285, "n", "A", "3W_o"))
    b.append(line(120, 345, 120, 360)); b.append(line(120, 360, 320, 360)); b.append(dot(190, 360))
    b.append(line(190, 360, 190, 375)); b.append(mos(190, 375, "n", "B", "3W_o"))
    b.append(line(320, 360, 320, 375)); b.append(mos(320, 375, "n", "C", "3W_o"))
    b.append(line(190, 435, 190, 450)); b.append(line(320, 435, 320, 450))
    b.append(line(190, 450, 320, 450)); b.append(dot(255, 450))
    b.append(line(255, 450, 255, 525))
    # --- pull-down ramo 2: D, E, F in serie
    b.append(dot(480, 270)); b.append(line(480, 270, 480, 285))
    b.append(mos(480, 285, "n", "D", "3W_o")); b.append(line(480, 345, 480, 360))
    b.append(mos(480, 360, "n", "E", "3W_o")); b.append(line(480, 420, 480, 435))
    b.append(mos(480, 435, "n", "F", "3W_o")); b.append(line(480, 495, 480, 525))
    # massa
    b.append(line(255, 525, 480, 525)); b.append(dot(255, 525)); b.append(dot(480, 525))
    b.append(line(367, 525, 367, 533)); b.append(ground(367, 533))
    b.append(T(385, 552, "GND", "tm"))
    # etichette e note
    b.append(T(560, 120, "pull-up (PMOS)", "tm")); b.append(T(700, 292, "pull-down (NMOS)", "tm", "end"))
    notes = [
        ("Y = ¬[ A·(B + C) + D·E·F ]", "ta tb"),
        ("Dimensionamento a cammino peggiore:", "tm"),
        ("• PDN: D-E-F in serie (3) → tutti gli NMOS 3W_o", "tm"),
        ("• PUN: B-C-D / B-C-E / B-C-F in serie (3)", "tm"),
        ("  → tutti i PMOS 2·3 = 6W_o (μ_n/μ_p = 2)", "tm"),
        ("• inverter 1×: NMOS W_o, PMOS 2W_o → C_{go}", "tm"),
    ]
    for i, (s, c) in enumerate(notes):
        b.append(T(560, 330 + 20 * i, s, c))
    return svg(820, 565, "".join(b),
               "Porta complessa a sei ingressi y = NOT(A(B+C)+DEF) a livello di transistor, con le larghezze")


# --------------------------------------------------------------------------
# Figura 2: il cammino completo registro -> logica -> filo con ripetitori -> registro
# --------------------------------------------------------------------------
def fig_sys():
    b = []
    y = 250
    ym = y + 26
    # ---- albero di clock
    b.append('<circle cx="24" cy="62" r="15" class="bx"/>'); b.append(T(24, 66, "CLK", "tm", "middle"))
    b.append(line(39, 62, 66, 62))
    b.append(rect(66, 40, 56, 44, "bx")); b.append(T(94, 66, "BUF", "t tb", "middle"))
    b.append(line(122, 62, 150, 62)); b.append(dot(150, 62))
    b.append(poly([(150, 62), (150, 110), (60, 110), (60, y - 24)])); b.append(arrow(60, y - 24, 60, y))
    b.append(T(70, 132, "t_{CLK1} = 0", "ta"))
    b.append(line(150, 62, 200, 62))
    b.append(rect(200, 40, 56, 44, "bx am")); b.append(T(228, 66, "BUF", "t tb", "middle"))
    b.append(zig(256, 356, 62)); b.append(T(306, 46, "filo di clock", "tw", "middle"))
    b.append(poly([(356, 62), (922, 62), (922, y - 24)])); b.append(arrow(922, y - 24, 922, y))
    b.append(T(640, 50, "t_{CLK2} = δ = 60 ps  (R2 riceve il clock in ritardo: skew)", "tw", "middle"))
    # ---- catena principale
    b += blocks([
        (10, 100, "R1", "flip-flop m-s", "", "bx"),
        (135, 62, "Inv", "1×", "", "bx"),
        (222, 130, "porta Y", "g = 3 (ingresso D)", "Y = ¬[A(B+C)+DEF]", "bx am"),
        (392, 60, "Inv", "16×", "", "bx"),
        (786, 64, "NOR2", "16×", "", "bx"),
        (872, 100, "R2", "flip-flop m-s", "", "bx"),
    ], y)
    b.append(arrow(110, ym, 135, ym)); b.append(arrow(197, ym, 222, ym))
    b.append(line(352, ym, 372, ym)); b.append(dot(372, ym, 4)); b.append(T(360, ym - 10, "N", "t tb", "end"))
    b.append(arrow(372, ym, 392, ym))
    # filo con ripetitori incogniti
    b.append(zig(452, 510, ym, "ln acc thick"))
    for x0 in (510, 602, 694):
        b.append(rect(x0, ym - 22, 34, 44, "bx gr")); b.append(T(x0 + 17, ym + 5, "?×", "t tb", "middle"))
    for xa, xb in ((544, 602), (636, 694), (728, 786)):
        b.append(zig(xa, xb, ym, "ln acc thick"))
    b.append(arrow(850, ym, 872, ym))
    b.append(T(619, 232, "filo L = 800 µm   (r = 2 Ω/µm,  c = 0.2 fF/µm)", "ta tb", "middle"))
    b.append(T(619, 318, "ripetitori uguali al driver: quanti e di che taglia? (K = ?)", "tw", "middle"))
    # ---- ramo beta: NAND2 e carico
    b.append(poly([(372, ym), (372, 150)])); b.append(arrow(372, 150, 400, 150))
    b.append(rect(400, 124, 90, 52, "bx")); b.append(T(445, 146, "NAND2", "t tb", "middle"))
    b.append(T(445, 164, "4×", "tm", "middle"))
    b.append(arrow(490, 150, 540, 150))
    b.append(rect(540, 124, 130, 52, "bx gr")); b.append(T(605, 146, "carico", "t tb", "middle"))
    b.append(T(605, 164, "C_β = 24·C_{go}", "tm", "middle"))
    # ---- ramo gamma: R-C a terra
    b.append(line(372, ym, 372, 345)); b.append(dot(372, 345))
    b.append(zig(372, 462, 345)); b.append(T(417, 330, "R_γ = 400 Ω", "ta", "middle"))
    b.append(cap_down(462, 345, 372, 408)); b.append(T(478, 394, "C_γ = 30 fF", "ta"))
    # ---- parametri dei registri
    for i, s in enumerate(("t_{cq} = 45 ps", "t_{su} = 30 ps", "t_h = 20 ps")):
        b.append(T(10, y + 70 + 18 * i, s, "ta"))
    b.append(T(872, y + 70, "t_{su} = 30 ps", "ta")); b.append(T(872, y + 88, "t_h = 20 ps", "ta"))
    # ---- parentesi della logica combinatoria
    b.append(line(135, 432, 850, 432, "ln dash mut"))
    b.append(line(135, 426, 135, 438, "ln dash mut")); b.append(line(850, 426, 850, 438, "ln dash mut"))
    b.append(T(492, 454, "logica combinatoria da R1.Q a R2.D: T_{clk,min} = ?    verifica di hold = ?", "tm", "middle"))
    return svg(990, 470, "".join(b), "Cammino completo dal registro R1 al registro R2 con porta complessa, diramazioni, filo con ripetitori e skew di clock")


# --------------------------------------------------------------------------
# Pagina
# --------------------------------------------------------------------------
EXTRA_CSS = r"""
svg.fig.wide{max-width:none;min-width:760px}
.scrollx{overflow-x:auto}
"""

PAGE = r"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Circuito mostro intercorso</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>@@CSS@@</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <h1>Il circuito mostro dell'intercorso</h1>
  <p>Architettura dei Sistemi Integrati — LM Ingegneria Informatica, UNINA</p>
  <p>Un solo circuito che mette insieme <b>tutta</b> la prima prova: porta complessa a transistor, sizing con branching, filo RC con ripetitori, ramo RC da Elmore, registri con setup, hold e skew. Volutamente più difficile di qualunque traccia reale.</p>
</header>
<div class="note">🧩 Figure e dati inventati sul modello della prima prova: serve come «caso limite» per allenarsi, non è una traccia ufficiale.</div>

<h2>Figura 1 — La porta complessa a transistor</h2>
<div class="card">
<div class="scrollx">@@GATE@@</div>
<p class="chk">La porta è $y=\overline{A\,(B+C)+D\,E\,F}$: il pull-down ha due rami ($A$ in serie a $B\parallel C$, e $D$-$E$-$F$ in serie), il pull-up è il duale. Larghezze già fissate con la regola del cammino peggiore, così ogni ingresso ha $g=3$.</p>
</div>

<h2>Figura 2 — Il cammino completo</h2>
<div class="card">
<div class="scrollx">@@SYS@@</div>
<p class="chk">Il segnale parte da $R_1$, attraversa un inverter minimo e la porta $Y$ (ingresso $D$), arriva al nodo $N$ dove si <b>dirama</b> in tre: il ramo critico (inverter 16×, filo da 800 µm con ripetitori da dimensionare, NOR2, $R_2$), il ramo $\beta$ (NAND2 che pilota un carico) e il ramo $\gamma$ (resistenza e capacità a terra). Il clock di $R_2$ arriva con uno skew $\delta$.</p>
</div>

<h2>Dati</h2>
<div class="card">
<table>
<tr><th>Grandezza</th><th>Valore</th></tr>
<tr><td>Inverter 1×</td><td>NMOS $W_o$, PMOS $2W_o$; $C_{go}=0.3\ \text{fF}$, $R_o=10\ \text{k}\Omega$, $t_{p0}=0.69\,R_oC_{go}=2.07\ \text{ps}$</td></tr>
<tr><td>Filo di segnale</td><td>$r=2\ \Omega/\mu\text{m}$, $c=0.2\ \text{fF}/\mu\text{m}$, $L=800\ \mu\text{m}$ dall'inverter 16× al NOR2</td></tr>
<tr><td>Carico del ramo $\beta$</td><td>$C_\beta=24\,C_{go}$ dietro il NAND2 4×</td></tr>
<tr><td>Ramo $\gamma$</td><td>$R_\gamma=400\ \Omega$ in serie a $C_\gamma=30\ \text{fF}$ verso massa</td></tr>
<tr><td>Registri $R_1$ e $R_2$</td><td>$t_{cq}=45\ \text{ps}$, $t_{su}=30\ \text{ps}$, $t_h=20\ \text{ps}$</td></tr>
<tr><td>Skew di clock</td><td>$\delta=t_{CLK2}-t_{CLK1}=60\ \text{ps}$</td></tr>
<tr><td>Ricevitore</td><td>NOR2 16×; $C_{in}$ da ricavare con il suo $g$</td></tr>
</table>
</div>

<h2>Domande</h2>
<div class="card">
<ol class="q">
<li><b>Porta $Y$.</b> Verifica che il pull-up sia il duale del pull-down. Ricava $C_{in}$, $g$ e il parassita $p$ di ogni ingresso. Trova la combinazione degli ingressi che dà il ritardo peggiore in salita e quella in discesa.</li>
<li><b>Sizing.</b> Scrivi $G$, $B$ (branching al nodo $N$: quanto carico vede il ramo critico rispetto al totale), $H$, $F=GBH$, il numero di stadi $n$ e lo sforzo ottimo $f$. Ricava le taglie dell'inverter finale e dell'inverter 16× verificando che siano coerenti.</li>
<li><b>Ritardo logico.</b> Calcola il ritardo da $R_1.Q$ fino all'uscita dell'inverter 16× con $t_p=t_{p0}\sum f_i$. Confronta con il caso di tutte le porte minime.</li>
<li><b>Elmore sul nodo $N$.</b> Il ramo $\gamma$ è una rete RC ad albero attaccata a $N$: scrivi $\tau_N$ con la regola della resistenza in comune e dì se $R_\gamma$ si può trascurare con il criterio del 20 %.</li>
<li><b>Filo e ripetitori.</b> Con il driver 16× e il ricevitore NOR2 16×, calcola $R_T$, $C_T$, $\tau(K)$, $K^*$ e il numero intero di tratti. Quanti ripetitori servono? Verifica con $a>K(K+1)$.</li>
<li><b>Setup.</b> Con lo skew $\delta$ e il ritardo del cammino trovato, scrivi la disuguaglianza di setup e ricava $T_{clk,min}$. Lo skew aiuta o peggiora?</li>
<li><b>Hold.</b> Stima il ritardo minimo da $R_1$ a $R_2$ (porta $Y$ con l'ingresso più veloce, filo con i ripetitori trovati) e verifica $t_{cq}+t_{min}>t_h+\delta$ e, se fallisce, quanto ritardo minimo va aggiunto.</li>
<li><b>Teoria.</b> Spiega perché con lo scaling il ritardo del filo globale sale mentre quello delle porte scende, e quale parte di questo circuito risente di più.</li>
</ol>
<p class="chk">Se vuoi la soluzione completa, passo per passo e con i numeri, chiedila: la preparo in md e HTML come per gli altri pseudoesercizi.</p>
</div>
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
<script>
  document.addEventListener("DOMContentLoaded", function () {
    if (window.renderMathInElement) {
      renderMathInElement(document.body, {
        delimiters: [{left: "$$", right: "$$", display: true}, {left: "$", right: "$", display: false}],
        throwOnError: false
      });
    }
  });
</script>
</body>
</html>
"""


def build():
    gate = fig_gate().replace('class="fig"', 'class="fig wide"')
    sysf = fig_sys().replace('class="fig"', 'class="fig wide"')
    html = (PAGE.replace("@@CSS@@", g1.CSS + EXTRA_CSS)
            .replace("@@GATE@@", gate).replace("@@SYS@@", sysf))
    OUT.write_text(html, encoding="utf-8")
    print("scritto", OUT, len(html) // 1024, "KiB")


if __name__ == "__main__":
    build()
