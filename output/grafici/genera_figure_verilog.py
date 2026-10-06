"""Figure didattiche della Lez007 (Verilog, parte 1).

Riprendono gli esempi delle slide (myModule = blocco aritmetico dell'ALU, Lez007 pp.12-46; il numero -8'h1a, p.49)
e aggiungono esempi miei di operatori su vettori di 4 e 8 bit, calcolati bit per bit in questo script.
Uso: python genera_figure_verilog.py   (richiede genera_figure_progetto.py nella stessa cartella)
"""
from genera_figure_progetto import R, T, Ln, PL, dot, arrow, save, legend, INK, INK2, PANEL, ACC, ACC2, BAD, GOOD

C_IN, C_OUT, C_INT, C_ITEM = "#3f6fd1", "#e08a3c", "#2f8a4a", "#9a4fc4"


def code_box(x, y, w, lines, size=13, lh=21, title=None):
    """lines: lista di (testo, colore)"""
    h = len(lines) * lh + (40 if title else 20)
    s = R(x, y, w, h, "#1f2328", "none", 0, 1, 8)
    yy = y + 24
    if title:
        s += T(x + 14, yy, title, 11, "#9aa4ad", "start", mono=True)
        yy += 22
    for t, c in lines:
        s += T(x + 14, yy, t, size, c, "start", mono=True)
        yy += lh
    return s


def bits(x, y, v, n, label="", w=26, hl=None, color=INK, fill="#ffffff"):
    """disegna n bit del valore v (stringa di '0','1','x','z') da MSB a LSB"""
    s = ""
    for i, b in enumerate(v):
        f = ACC2 if (hl and i in hl) else fill
        s += R(x + i * w, y, w - 2, 26, f, INK2, 1, 1, 3) + T(x + i * w + (w - 2) / 2, y + 18, b, 13, color, mono=True, weight="bold")
    if label:
        s += T(x - 10, y + 18, label, 12, INK, "end", mono=True)
    return s


# ------------------------------------------------------------------ 1. modulo e schema
def fig_modulo():
    lines = [("module myModule (A,B,c,zero,invert,m,Z);", "#e6edf3"),
             ("  input signed [15:0] A, B;", "#7fb0ff"),
             ("  input zero, invert, c, m;", "#7fb0ff"),
             ("  output [15:0] Z;", "#f5b26b"),
             ("  wire [15:0] B1;", "#7ed492"),
             ("  wire signed [15:0] S, T;", "#7ed492"),
             ("", "#e6edf3"),
             ("  assign T = A * B;", "#d7a6f5"),
             ("  // altri module item: b_op, sommatore,", "#8b949e"),
             ("  // multiplexer (non scritti nelle slide)", "#8b949e"),
             ("endmodule", "#e6edf3")]
    b = code_box(16, 50, 470, lines, 13, 22, "myModule.v (Lez007 pp.37, 46)")
    # schema a destra
    ox = 510
    b += R(ox, 50, 474, 300, "#ffffff", INK2, 1, 1, 8)
    def lab(x, y, t, c, a="end"):
        return T(x, y, t, 13, c, a, weight="bold")
    # moltiplicatore
    mx, my = ox + 190, 110
    b += f'<circle cx="{mx}" cy="{my}" r="18" fill="#ffffff" stroke="{C_ITEM}" stroke-width="2.4"/>' + T(mx, my + 6, "×", 18, C_ITEM)
    b += lab(ox + 28, 86, "A", C_IN) + PL([(ox + 34, 82), (mx - 30, 82), (mx - 13, my - 12)], C_IN, 2)
    b += lab(ox + 28, 146, "B", C_IN) + PL([(ox + 34, 142), (mx - 30, 142), (mx - 13, my + 12)], C_IN, 2)
    # sommatore e b_op
    ax, ay = ox + 190, 230
    b += f'<circle cx="{ax}" cy="{ay}" r="18" fill="#ffffff" stroke="{C_ITEM}" stroke-width="2.4"/>' + T(ax, ay + 6, "+", 18, C_ITEM)
    b += lab(ox + 28, 206, "A", C_IN) + PL([(ox + 34, 202), (ax - 30, 202), (ax - 13, ay - 12)], C_IN, 2)
    b += R(ox + 70, 262, 64, 36, "#ffffff", C_ITEM, 2.4, 1, 4) + T(ox + 102, 285, "b_op", 13, C_ITEM, italic=True)
    b += lab(ox + 28, 284, "B", C_IN) + Ln(ox + 34, 280, ox + 70, 280, C_IN, 2)
    b += PL([(ox + 134, 280), (ax - 30, 280), (ax - 13, ay + 12)], C_INT, 2.4) + T(ox + 150, 296, "B1", 12, C_INT, "start", "bold")
    b += Ln(ox + 88, 335, ox + 88, 298, C_IN, 2) + Ln(ox + 118, 335, ox + 118, 298, C_IN, 2)
    b += T(ox + 80, 346, "zero", 11, C_IN, "end") + T(ox + 126, 346, "invert", 11, C_IN, "start")
    b += Ln(ax, 290, ax, ay + 18, C_IN, 2) + T(ax + 8, 300, "c", 12, C_IN, "start", "bold")
    # multiplexer
    xm = ox + 360
    b += f'<polygon points="{xm},{120} {xm + 26},{140} {xm + 26},{200} {xm},{220}" fill="#ffffff" stroke="{C_ITEM}" stroke-width="2.4"/>'
    b += T(xm + 8, 146, "1", 11, INK) + T(xm + 8, 204, "0", 11, INK)
    b += PL([(mx + 18, my), (xm - 40, my), (xm - 40, 142), (xm, 142)], C_INT, 2.4) + T(mx + 40, my - 8, "T", 13, C_INT, "start", "bold")
    b += PL([(ax + 18, ay), (xm - 40, ay), (xm - 40, 198), (xm, 198)], C_INT, 2.4) + T(ax + 40, ay - 8, "S", 13, C_INT, "start", "bold")
    b += Ln(xm + 13, 260, xm + 13, 213, C_IN, 2) + T(xm + 13, 274, "m", 12, C_IN, weight="bold")
    b += Ln(xm + 26, 170, xm + 80, 170, C_OUT, 2.6) + lab(xm + 86, 175, "Z", C_OUT, "start")
    b += T(ox + 237, 70, "16 bit su tutti i bus", 10, INK2)
    # legenda
    b += legend(16, 386, [("porte di ingresso (input)", C_IN), ("porta di uscita (output)", C_OUT),
                          ("segnali interni (wire, senza direzione)", C_INT), ("module item (circuiteria interna)", C_ITEM)], 12)
    b += T(16, 414, "Stesso circuito, due descrizioni: lo schema RTL del blocco aritmetico dell'ALU (Lez002 p.19) e la sua intestazione Verilog.", 12, INK2, "start")
    b += T(16, 432, "Le porte collegano il modulo all'esterno; i segnali interni collegano gli item fra loro; ogni blocco dello schema diventa un module item.", 12, INK2, "start")
    save("figura-verilog-modulo-e-schema.svg", 1000, 446, b, "Un modulo Verilog e il suo schema: porte, segnali interni, item")


# ------------------------------------------------------------------ 2. valori e tipi
def fig_valori_tipi():
    b = ""
    # quattro valori
    b += R(16, 44, 470, 330, PANEL, "none", 0, 1, 8) + T(30, 68, "I 4 valori di ogni bit", 15, INK, "start", "bold")
    rows = [("0", "zero logico / falso", "nodo collegato a GND"), ("1", "uno logico / vero", "nodo collegato a VDD"),
            ("X", "valore sconosciuto", "es. reg mai assegnato, o conflitto fra driver"),
            ("Z", "alta impedenza", "nodo scollegato: nessun driver attivo")]
    for i, (v, m, ex) in enumerate(rows):
        y = 92 + i * 68
        col = [INK, INK, BAD, C_IN][i]
        b += R(30, y, 44, 44, "#ffffff", col, 2, 1, 6) + T(52, y + 30, v, 22, col, mono=True, weight="bold")
        b += T(90, y + 18, m, 13, INK, "start", "bold") + T(90, y + 36, ex, 11.5, INK2, "start")
        # icona nodo
        nx = 420
        if v == "0":
            b += Ln(nx, y + 6, nx, y + 30) + Ln(nx - 12, y + 30, nx + 12, y + 30) + Ln(nx - 7, y + 35, nx + 7, y + 35) + Ln(nx - 3, y + 40, nx + 3, y + 40)
        elif v == "1":
            b += Ln(nx - 12, y + 8, nx + 12, y + 8) + Ln(nx, y + 8, nx, y + 38) + T(nx + 16, y + 12, "VDD", 9, INK2, "start")
        elif v == "X":
            b += Ln(nx - 30, y + 22, nx + 30, y + 22, BAD, 2) + T(nx - 34, y + 18, "0", 11, INK2, "end") + T(nx + 34, y + 18, "1", 11, INK2, "start") + T(nx, y + 14, "?", 14, BAD, weight="bold")
        else:
            b += Ln(nx - 30, y + 22, nx - 8, y + 22) + Ln(nx + 8, y + 22, nx + 30, y + 22) + Ln(nx - 8, y + 22, nx + 6, y + 12) + T(nx, y + 40, "aperto", 9, INK2)
    b += T(30, 362, "Ogni bit di un vettore usa lo stesso insieme di 4 valori (p.24).", 11.5, INK2, "start")
    # variabili e net
    ox = 506
    b += R(ox, 44, 478, 330, PANEL, "none", 0, 1, 8) + T(ox + 14, 68, "Variabili e net", 15, INK, "start", "bold")
    # variabile
    b += T(ox + 14, 98, "VARIABILE (reg)", 13, C_ITEM, "start", "bold") + T(ox + 14, 116, "contiene un valore, come una variabile in C", 11.5, INK2, "start")
    b += R(ox + 40, 130, 110, 60, "#ffffff", C_ITEM, 2, 1, 6) + T(ox + 95, 166, "q = 1", 15, C_ITEM, mono=True, weight="bold")
    b += T(ox + 170, 150, "si assegna un VALORE", 12, INK, "start") + T(ox + 170, 168, "mantiene lo stato (registro/flip-flop)", 11, INK2, "start")
    b += T(ox + 170, 186, "valore di default: X", 11, INK2, "start")
    # net
    b += T(ox + 14, 228, "NET (wire)", 13, GOOD, "start", "bold") + T(ox + 14, 246, "connessione fisica fra nodi: non memorizza nulla", 11.5, INK2, "start")
    b += f'<path d="M{ox + 40},{262} H{ox + 72} A20,20 0 0 1 {ox + 72},{302} H{ox + 40} Z" fill="#ffffff" stroke="{INK}" stroke-width="1.8"/>'
    b += Ln(ox + 92, 282, ox + 160, 282, GOOD, 3) + T(ox + 126, 276, "w", 13, GOOD, weight="bold", mono=True)
    b += Ln(ox + 160, 282, ox + 190, 270, GOOD, 2) + Ln(ox + 160, 282, ox + 190, 294, GOOD, 2)
    b += T(ox + 66, 318, "driver", 10.5, INK2)
    b += T(ox + 210, 276, "si assegna un DRIVER", 12, INK, "start") + T(ox + 210, 294, "(assign w = ...): il valore dipende", 11, INK2, "start")
    b += T(ox + 210, 310, "sempre da chi la pilota", 11, INK2, "start") + T(ox + 210, 328, "senza driver vale Z (default)", 11, INK2, "start")
    b += T(ox + 14, 362, "Per i segnali RTL usare solo reg e wire (p.29).", 11.5, INK2, "start")
    save("figura-verilog-valori-e-tipi.svg", 1000, 390, b, "Verilog: i 4 valori logici, variabili e net")


# ------------------------------------------------------------------ 3. numeri
def to_bits(v, n):
    return format(v & ((1 << n) - 1), f"0{n}b")


def fig_numeri():
    b = ""
    # scomposizione del letterale
    parts = [("-", "segno", "negativo"), ("8", "size", "8 bit"), ("'", "apice", ""), ("h", "base", "esadecimale"), ("1a", "cifre", "1A₁₆")]
    x = 60
    b += T(16, 66, "Il numero -8'h1a (Lez007 p.49), pezzo per pezzo", 14, INK, "start", "bold")
    for tok, nm, mean in parts:
        w = 30 + 14 * len(tok)
        b += R(x, 82, w, 44, ACC2, ACC, 1.5, 1, 6) + T(x + w / 2, 112, tok, 22, ACC, mono=True, weight="bold")
        b += T(x + w / 2, 144, nm, 11, INK, weight="bold") + T(x + w / 2, 160, mean, 10.5, INK2)
        x += w + 26
    b += T(500, 100, "<sign> <size> ' <base> <digits>", 13, INK2, "start", mono=True)
    b += T(500, 120, "le cifre e la base ignorano maiuscole/minuscole; _ separa le cifre", 11, INK2, "start")
    # passaggi
    y0 = 196
    b += T(16, y0, "Dalle cifre al valore memorizzato negli 8 bit", 14, INK, "start", "bold")
    v = 0x1A
    steps = [
        ("1a esadecimale", to_bits(v, 8), "1·16 + 10 = 26  →  0001 1010  (cioè 8'b0001_1010 = 8'd26)"),
        ("inverto i bit", to_bits(~v, 8), "complemento a 1: ogni 0 diventa 1 e viceversa"),
        ("aggiungo 1", to_bits(-v, 8), "complemento a 2 = -26 su 8 bit"),
    ]
    for i, (lab, bb, note) in enumerate(steps):
        y = y0 + 20 + i * 46
        b += T(150, y + 18, lab, 12, INK, "end")
        b += bits(170, y, bb, 8, hl=None if i < 2 else range(8))
        b += T(390, y + 18, note, 11.5, INK2, "start")
    y = y0 + 20 + 3 * 46 + 10
    b += T(16, y, f"Risultato: y = {to_bits(-v, 8)[:4]} {to_bits(-v, 8)[4:]}₂ = E6₁₆.  Letto con segno (complemento a 2) vale -26; letto senza segno vale 230 = 256 - 26.", 12.5, INK, "start", "bold")
    b += T(16, y + 20, "Le tre scritture -8'h1a, -8'b0001_1010 e -8'd26 producono gli stessi 8 bit. Con -'d26 (size omessa) la dimensione la decide l'espressione: qui y, 8 bit.", 11.5, INK2, "start")
    assert to_bits(-v, 8) == "11100110"
    save("figura-verilog-numeri.svg", 1000, y + 40, b, "Numeri in Verilog: segno, dimensione, base, cifre")


# ------------------------------------------------------------------ 4. operatori
def fig_operatori():
    A, B = 0b1011, 0b0110
    b = ""
    b += T(16, 62, "Esempi con A = 4'b1011 e B = 4'b0110 (esempi miei, regole di Lez007 pp.50-58)", 13, INK2, "start")
    col1, col2 = 16, 510
    def row(x, y, expr, val, note, hl=None):
        s = T(x + 150, y + 18, expr, 13, INK, "end", mono=True) + T(x + 158, y + 18, "=", 13, INK2, mono=True)
        s += bits(x + 178, y, val, len(val), hl=hl)
        s += T(x + 178 + 26 * len(val) + 10, y + 18, note, 11, INK2, "start")
        return s
    # bitwise
    y = 84
    b += T(col1, y, "Bitwise: bit per bit, risultato a 4 bit", 13, ACC, "start", "bold")
    b += row(col1, y + 10, "A & B", to_bits(A & B, 4), "") + row(col1, y + 42, "A | B", to_bits(A | B, 4), "")
    b += row(col1, y + 74, "A ^ B", to_bits(A ^ B, 4), "") + row(col1, y + 106, "~A", to_bits(~A, 4), "")
    # riduzione e logici
    b += T(col2, y, "Riduzione e logici: risultato a 1 bit", 13, ACC, "start", "bold")
    red_and = 1
    for i in range(4):
        red_and &= (A >> i) & 1
    red_xor = bin(A).count("1") % 2
    b += row(col2, y + 10, "&A", str(red_and), "1&0&1&1: c'è uno 0")
    b += row(col2, y + 42, "|A", "1", "almeno un 1")
    b += row(col2, y + 74, "^A", str(red_xor), "tre 1: numero dispari")
    b += row(col2, y + 106, "A && B", "1", "entrambi diversi da 0")
    # concatenazione e selezione
    y = 250
    b += T(col1, y, "Concatenazione, replica, selezione", 13, ACC, "start", "bold")
    b += row(col1, y + 10, "{A, B}", to_bits(A, 4) + to_bits(B, 4), "8 bit")
    b += row(col1, y + 42, "{2{A}}", to_bits(A, 4) * 2, "A replicato 2 volte")
    b += row(col1, y + 74, "A[3:2]", to_bits(A, 4)[0:2], "bit 3 e 2")
    b += row(col1, y + 106, "A[1 +: 2]", to_bits(A, 4)[1:3], "= A[2:1]")
    # uguaglianza
    b += T(col2, y, "Uguaglianza con bit X", 13, ACC, "start", "bold")
    b += T(col2 + 150, y + 28, "4'b10x1 == 4'b10x1", 13, INK, "end", mono=True) + T(col2 + 160, y + 28, "→ x  (risultato sconosciuto)", 12, BAD, "start")
    b += T(col2 + 150, y + 58, "4'b10x1 === 4'b10x1", 13, INK, "end", mono=True) + T(col2 + 160, y + 58, "→ 1  (confronta anche X e Z)", 12, GOOD, "start")
    b += T(col2 + 150, y + 88, "sel ? T : S", 13, INK, "end", mono=True) + T(col2 + 160, y + 88, "→ T se sel è vero, altrimenti S (mux)", 12, INK2, "start")
    # shift
    y = 410
    V = 0b10010110
    b += T(col1, y, "Shift di V = 8'b1001_0110 di 2 posizioni", 13, ACC, "start", "bold")
    b += row(col1, y + 10, "V", to_bits(V, 8), "")
    b += row(col1, y + 42, "V << 2", to_bits(V << 2, 8), "esce 10 a sinistra, entrano due 0", hl=[6, 7])
    b += row(col1, y + 74, "V >> 2", to_bits(V >> 2, 8), "entrano due 0 a sinistra", hl=[0, 1])
    sra = to_bits((V - 256) >> 2, 8)
    b += row(col1, y + 106, "V >>> 2", sra, "se V è signed: entrano copie dell'MSB (1) → 1110_0101; se unsigned come >>", hl=[0, 1])
    assert sra == "11100101" and to_bits(V >> 2, 8) == "00100101" and to_bits(V << 2, 8) == "01011000"
    save("figura-verilog-operatori.svg", 1000, y + 150, b, "Operatori Verilog bit per bit")


if __name__ == "__main__":
    fig_modulo()
    fig_valori_tipi()
    fig_numeri()
    fig_operatori()
