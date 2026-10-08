"""Figure didattiche di Lez007_Verilog02 (Verilog, parte 2).

1. registro a scorrimento a 2 stadi descritto con assegnamento bloccante e non bloccante (Lez007_Verilog02 pp.21-25):
   le forme d'onda sono calcolate in questo script applicando le due semantiche agli stessi ingressi;
2. il modello di esecuzione a code (pp.26-33) con la traccia del registro non bloccante;
3. la linea del tempo dell'esempio $display/$strobe/$monitor di p.39 (valori ricavati dall'output del simulatore nella slide).
Uso: python genera_figure_verilog2.py   (richiede genera_figure_progetto.py nella stessa cartella)
"""
from genera_figure_progetto import R, T, Ln, PL, arrow, save, legend, INK, INK2, PANEL, ACC, ACC2, BAD, GOOD

C_Q, C_Y = "#3f6fd1", "#e08a3c"


def hatch_def():
    return (f'<defs><pattern id="hx" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<line x1="0" y1="0" x2="0" y2="7" stroke="{INK2}" stroke-width="1"/></pattern></defs>')


def wave(x0, xs, y, vals, color=INK, h=22, w=2):
    """vals[k] valore nell'intervallo [xs[k], xs[k+1]); 'x' = sconosciuto"""
    s, pts = "", []
    for k, v in enumerate(vals):
        a, b = xs[k], xs[k + 1]
        if v == "x":
            s += R(a, y - h, b - a, h, "url(#hx)")
            if pts:
                s += PL(pts, color, w); pts = []
            continue
        yy = y - h if v == 1 else y
        if pts and pts[-1][1] != yy:
            pts.append((a, yy))
        pts += [(a, yy), (b, yy)]
    if pts:
        s += PL(pts, color, w)
    return s


# ------------------------------------------------------------------ 1. shift register
def fig_shiftreg():
    edges = [1, 2, 3, 4, 5]
    I_at = {1: 0, 2: 1, 3: 1, 4: 0, 5: 0}          # valore di I campionato sul fronte k
    # semantica bloccante: Q1 = I; Y = Q1  -> entrambi = I
    blk_Q, blk_Y, nb_Q, nb_Y = ["x"], ["x"], ["x"], ["x"]
    q, y = "x", "x"
    for k in edges:
        q_b = I_at[k]; y_b = q_b
        blk_Q.append(q_b); blk_Y.append(y_b)
        q_new, y_new = I_at[k], q                    # non bloccante: tutti i lati destri valutati prima
        q, y = q_new, y_new
        nb_Q.append(q); nb_Y.append(y)
    assert blk_Q[1:] == [0, 1, 1, 0, 0] and nb_Y[1:] == ["x", 0, 1, 1, 0]
    X0, P = 170, 130
    xs = [X0] + [X0 + 40 + (k - 1) * P for k in edges] + [X0 + 40 + 5 * P]
    b = hatch_def()
    # clock
    ck = [(X0, 92)]
    for k in edges:
        xe = xs[k]
        ck += [(xe - P / 2, 92), (xe - P / 2, 92), (xe, 92), (xe, 70), (xe + P / 2, 70), (xe + P / 2, 92)]
    ck += [(xs[-1], 92)]
    b += T(150, 88, "clk", 13, INK, "end") + PL(ck)
    # I: cambia a metà fra i fronti
    Ipts = [(X0, 140)]
    seq = [0, 0, 1, 1, 0, 0]
    for k in range(1, 6):
        xm = xs[k] - P / 2
        yy = 118 if seq[k] else 140
        Ipts += [(xm, Ipts[-1][1]), (xm, yy)]
    Ipts.append((xs[-1], Ipts[-1][1]))
    b += T(150, 136, "I", 13, INK, "end") + PL(Ipts)
    for k in edges:
        b += Ln(xs[k], 60, xs[k], 470, "#c9c6bc", 1, "4 4")
    rows = [("bloccante: Q1", blk_Q, C_Q, 196), ("bloccante: Y", blk_Y, C_Y, 240),
            ("non bloccante: Q1", nb_Q, C_Q, 340), ("non bloccante: Y", nb_Y, C_Y, 384)]
    for lab, vals, col, y in rows:
        b += T(150, y - 4, lab, 12, col, "end", "bold") + wave(X0, xs, y, vals, col)
    b += R(X0 - 160, 158, 830, 104, "none", BAD, 1.2, 1, 6, "6 4") + T(X0 + 665, 176, "Y = Q1: un solo registro!", 12, BAD, "end", "bold")
    b += R(X0 - 160, 300, 830, 104, "none", GOOD, 1.2, 1, 6, "6 4") + T(X0 + 665, 318, "Y = Q1 ritardato di un ciclo: due registri", 12, GOOD, "end", "bold")
    b += code_small(16, 420, ["always @(posedge clk)", "begin", "  Q1 = I;   // bloccante", "  Y  = Q1;  // legge il Q1 appena scritto", "end"], "bloccante (p.21)")
    b += code_small(430, 420, ["always @(posedge clk) Q1 <= I;", "always @(posedge clk) Y  <= Q1;", "// i lati destri si valutano tutti con i", "// valori di PRIMA del fronte (p.25)"], "non bloccante (p.25)")
    b += T(16, 560, "Valori calcolati nello script con le due semantiche, sugli stessi ingressi. Zone tratteggiate: valore X (registro non ancora caricato).", 11.5, INK2, "start")
    save("figura-verilog2-shiftreg-bloccante-vs-non.svg", 860, 575, b, "Registro a scorrimento: assegnamento bloccante contro non bloccante")


def code_small(x, y, lines, title):
    s = R(x, y, 400, 22 + 17 * len(lines) + 8, "#1f2328", "none", 0, 1, 6) + T(x + 10, y + 16, title, 10.5, "#9aa4ad", "start", mono=True)
    for i, l in enumerate(lines):
        s += T(x + 10, y + 36 + 17 * i, l, 11.5, "#e6edf3" if not l.strip().startswith("//") else "#8b949e", "start", mono=True)
    return s


# ------------------------------------------------------------------ 2. modello di esecuzione
def fig_code_eventi():
    b = ""
    # code
    qs = [("1 · coda degli eventi ATTIVI", "#8fbf5a", 70), ("2 · coda degli eventi INATTIVI", "#c0504d", 126),
          ("3 · eventi NON BLOCCANTI", "#4bacc6", 182), ("4 · eventi MONITOR", "#f79646", 238)]
    for t, c, y in qs:
        b += R(30, y, 300, 40, c, "none", 0, .9, 4) + T(180, y + 25, t, 13, "#ffffff", weight="bold")
    b += R(30, 300, 300, 34, PANEL, INK2, 1, 1, 4) + T(180, 322, "tempo di simulazione: t", 12, INK)
    steps = [
        "a) si eseguono gli eventi della coda ATTIVA (in ordine qualsiasi);",
        "   gli eventi nuovi generati intanto vanno nella coda INATTIVA",
        "b) attiva vuota → gli inattivi passano nella coda attiva, si ripete (a)",
        "c) attiva e inattiva vuote → si applicano gli aggiornamenti NON BLOCCANTI",
        "   (possono generare nuovi eventi attivi: si torna ad a)",
        "d) per ultimi gli eventi MONITOR ($monitor, $strobe)",
        "e) tutte le code vuote → si passa al tempo successivo (es. dopo #10)",
    ]
    for i, s in enumerate(steps):
        b += T(360, 84 + i * 24, s, 12.5, INK, "start")
    # traccia
    y0 = 360
    b += T(30, y0, "Traccia al fronte di clk del registro non bloccante (p.25), con I = 1, Q1 = 0, Y = 0 prima del fronte", 13, ACC, "start", "bold")
    rows = [("evento attivo", "posedge clk → si valutano i due always", "Q1 = 0, Y = 0"),
            ("attivo", "Q1 <= I: calcola 1, mette «Q1 ← 1» nella coda non bloccante", "Q1 = 0 (non ancora aggiornato)"),
            ("attivo", "Y <= Q1: calcola 0 (vecchio Q1), mette «Y ← 0» nella coda non bloccante", "Y = 0"),
            ("attiva/inattiva vuote", "si applicano gli aggiornamenti non bloccanti", "Q1 = 1, Y = 0"),
            ("risultato", "Y ha preso il valore di Q1 di PRIMA del fronte, qualunque sia l'ordine dei due always", "registro a 2 stadi corretto")]
    for i, (a, bb, c) in enumerate(rows):
        y = y0 + 22 + i * 26
        b += R(30, y - 16, 940, 24, ACC2 if i == 4 else ("#ffffff" if i % 2 else PANEL), "none", 0, 1, 2)
        b += T(40, y, a, 11.5, INK, "start", "bold") + T(220, y, bb, 11.5, INK, "start") + T(960, y, c, 11.5, INK2, "end")
    save("figura-verilog2-code-eventi.svg", 990, 520, b, "Il modello di esecuzione di Verilog: 4 code per ogni istante di simulazione")


# ------------------------------------------------------------------ 3. display / strobe / monitor
def fig_display_strobe_monitor():
    b = ""
    X0, SC = 90, 18.0        # px per ns
    tx = lambda t: X0 + t * SC
    # asse dei tempi
    b += Ln(tx(0), 300, tx(42), 300, INK, 1.2)
    for t in (0, 10.123, 20.123, 30.123, 40.123):
        b += Ln(tx(t), 296, tx(t), 304, INK) + T(tx(t), 320, f"{t:g} ns", 11, INK2)
    # forma d'onda di A
    b += T(X0 - 10, 210, "A", 14, INK, "end", "bold")
    pts = [(tx(0), 220), (tx(10.123), 220), (tx(10.123), 190), (tx(30.123), 190), (tx(30.123), 220), (tx(41), 220)]
    b += PL(pts, ACC, 2.6) + T(tx(4), 214, "0", 12, ACC) + T(tx(20), 184, "1", 12, ACC) + T(tx(36), 214, "0", 12, ACC)
    # eventi stampati
    ev = [(10.123, 70, "[display] A: 0", INK, "letto subito, prima di A = 1"),
          (10.123, 110, "[monitor] A: 1", "#e08a3c", "fine dell'istante 10.123"),
          (10.123, 150, "[strobe]  A: 1", GOOD, "fine dell'istante 10.123"),
          (30.123, 110, "[monitor] A: 0", "#e08a3c", "A cambia → monitor stampa"),
          (40.123, 274, "fine simulazione", INK2, "")]
    for t, y, txt, col, note in ev:
        b += Ln(tx(t), y + 8, tx(t), 186, col, 1.2, "3 3") if t < 40 else Ln(tx(t), 220, tx(t), y - 14, col, 1.2, "3 3")
        bx = tx(t) + 6 if t < 40 else tx(t) - 156
        b += R(bx, y - 14, 150, 22, "#ffffff", col, 1.2, 1, 4) + T(bx + 6, y + 2, txt, 11.5, col, "start", "bold", mono=True)
        b += T(tx(t) + 162, y + 2, note, 10.5, INK2, "start")
    b += T(tx(20.123), 260, "a 20.123 ns monitor non stampa: cambia solo $realtime, non A", 10.5, INK2)
    # dettaglio dell'istante 10.123
    y = 360
    b += T(30, y, "Dentro l'istante t = 10.123 ns (stesso tempo di simulazione, ordine del modello a code):", 13, ACC, "start", "bold")
    steps = ["1. $display legge A → stampa 0", "2. $monitor viene attivato, $strobe prenotato (coda monitor)",
             "3. A = 1'b1 (bloccante, evento attivo)", "4. code attiva/inattiva/non bloccanti vuote → eventi monitor:",
             "   $monitor e $strobe leggono A → stampano 1"]
    for i, s in enumerate(steps):
        b += T(40, y + 24 + i * 20, s, 12, INK, "start", mono=True)
    b += T(30, y + 140, "#10.1234 con `timescale 1ns/1ps: unità 1 ns, precisione 1 ps → il ritardo viene arrotondato a 10.123 ns (= 10123 ps).", 11.5, INK2, "start")
    save("figura-verilog2-display-strobe-monitor.svg", 1000, y + 160, b, "$display, $strobe e $monitor nell'esempio di p.39")


def fig_neurone():
    """Datapath del neurone mostrato a fine lezione: larghezze dei bit e selezione outs[16 -: 10]."""
    b = ""
    def box(x, y, w, h, t, col=INK):
        return R(x, y, w, h, "#ffffff", col, 1.8, 1, 6) + T(x + w / 2, y + h / 2 + 5, t, 13, col, weight="bold")
    def bus(x1, y1, x2, y2, n, col=INK):
        return Ln(x1, y1, x2, y2, col, 2) + Ln((x1 + x2) / 2 - 5, y1 + 6, (x1 + x2) / 2 + 5, y1 - 6, col, 1.4) + T((x1 + x2) / 2, y1 - 9, str(n), 11, col)
    # ingressi e moltiplicatori
    for k, (y, i, c) in enumerate([(80, "I1", "C1"), (200, "I2", "C2")]):
        b += T(40, y - 12, i, 13, INK, "end", "bold") + bus(46, y - 16, 150, y - 16, 8) + T(40, y + 26, c, 13, INK, "end", "bold") + bus(46, y + 22, 150, y + 22, 8)
        b += f'<circle cx="172" cy="{y + 3}" r="22" fill="#ffffff" stroke="{ACC}" stroke-width="2"/>' + T(172, y + 9, "×", 20, ACC)
        b += bus(194, y + 3, 300, y + 3, 16, ACC) + T(247, y + 24, f"outM{k + 1}", 11, ACC)
    # sommatore
    b += f'<circle cx="330" cy="143" r="22" fill="#ffffff" stroke="{ACC}" stroke-width="2"/>' + T(330, 149, "+", 20, ACC)
    b += PL([(300, 83), (318, 83), (318, 125)], ACC, 2) + PL([(300, 203), (318, 203), (318, 161)], ACC, 2)
    b += bus(352, 143, 470, 143, 17, "#9a4fc4") + T(411, 164, "outs", 11, "#9a4fc4")
    # selezione
    b += box(470, 118, 110, 50, "[16 -: 10]", "#9a4fc4") + bus(580, 143, 660, 143, 10, GOOD) + T(620, 164, "inReg", 11, GOOD)
    # registro
    b += R(660, 103, 90, 80, "#ffffff", INK, 1.8, 1, 4) + PL([(660, 165), (672, 172), (660, 179)], INK, 1.6) + T(705, 140, "REG", 12, INK, weight="bold")
    b += T(705, 158, "10 bit", 10, INK2) + Ln(705, 103, 705, 80, INK, 1.6) + T(705, 72, "arst (reset asincrono)", 10.5, INK2)
    b += Ln(620, 176, 660, 176, INK, 1.6) + T(616, 180, "clk", 11, INK2, "end")
    b += bus(750, 143, 840, 143, 10, GOOD) + T(850, 148, "Y", 14, GOOD, "start", "bold")
    # barra dei 17 bit
    y0 = 270
    b += T(30, y0, "outs a 17 bit: si tengono i bit 16…7, si buttano i bit 6…0", 13, INK, "start", "bold")
    for i in range(17):
        bit = 16 - i
        keep = bit >= 7
        x = 30 + i * 46
        b += R(x, y0 + 14, 42, 34, ACC2 if keep else "#eeeeea", ACC if keep else "#b5b2a8", 1.2, 1, 3)
        b += T(x + 21, y0 + 36, str(bit), 11, ACC if keep else INK2)
    b += T(30 + 5 * 46, y0 + 70, "inReg = 10 bit (Q3.7): 3 bit interi + 7 bit frazionari", 12, ACC, "middle", "bold")
    b += T(30 + 13.5 * 46, y0 + 70, "7 bit scartati = ÷ 128", 12, INK2, "middle")
    rows = [("ingressi I, C", "8 bit", "Q1.7", "−1 … +0.99"), ("prodotti outM", "16 bit", "Q2.14", "8 + 8 bit; max (−1)·(−1) = +1"),
            ("somma outs", "17 bit", "Q3.14", "+1 bit; max 1 + 1 = +2"), ("uscita Y", "10 bit", "Q3.7", "÷128: torna a 7 bit frazionari")]
    yt = y0 + 100
    b += T(30, yt, "formato", 12, INK2, "start", "bold") + T(220, yt, "bit", 12, INK2, "start", "bold") + T(320, yt, "virgola fissa", 12, INK2, "start", "bold") + T(470, yt, "perché", 12, INK2, "start", "bold")
    for k, (a, bb, c, d) in enumerate(rows):
        yy = yt + 22 + k * 22
        b += T(30, yy, a, 12, INK, "start") + T(220, yy, bb, 12, INK, "start", "bold") + T(320, yy, c, 12, ACC, "start", "bold") + T(470, yy, d, 12, INK2, "start")
    save("figura-verilog2-neurone-bit.svg", 880, yt + 120, b, "Il neurone: come crescono i bit e perché l'uscita ha 10 bit")


if __name__ == "__main__":
    fig_shiftreg()
    fig_code_eventi()
    fig_display_strobe_monitor()
    fig_neurone()
