"""Figure didattiche di Lez007_Verilog03 (Verilog, parte 3).

1. decoder (p.10) e priority encoder (pp.14-16): tabelle di verità calcolate qui dalla semantica di case/casez;
2. case che descrive una memoria (p.11): forme d'onda calcolate applicando il codice a una sequenza di A;
3. fork-join (pp.30-31) e blocchi annidati (p.34): linee del tempo coerenti con gli output delle slide;
4. $readmemh (p.66): mappa della memoria ricostruita dal file e dagli argomenti, confrontata con l'output della slide.
Uso: python genera_figure_verilog3.py   (richiede genera_figure_progetto.py nella stessa cartella)
"""
from genera_figure_progetto import R, T, Ln, PL, save, legend, INK, INK2, PANEL, ACC, ACC2, BAD, GOOD

ORANGE, PURPLE = "#e08a3c", "#9a4fc4"


def fig_decoder_encoder():
    b = ""
    # decoder
    b += T(20, 54, "Decoder 4 → 8 (p.10): case (ctrl) con 7 valori + default", 13, INK, "start", "bold")
    b += T(40, 78, "ctrl", 11, INK2, "start", "bold") + T(120, 78, "ramo", 11, INK2, "start", "bold") + T(220, 78, "mybus", 11, INK2, "start", "bold")
    for v in range(16):
        y = 96 + v * 19
        out = 1 << min(v, 7)
        dflt = v >= 7
        b += R(30, y - 13, 330, 18, ACC2 if dflt else ("#ffffff" if v % 2 else PANEL), "none", 0, 1, 2)
        b += T(40, y, f"{v:2d} = {v:04b}", 11, INK, "start", mono=True) + T(120, y, "default" if dflt else f"4'd{v}", 11, ACC if dflt else INK, "start", mono=True)
        b += T(220, y, f"{out:08b}"[:4] + "_" + f"{out:08b}"[4:], 11, INK, "start", mono=True, weight="bold")
    b += T(30, 420, "ctrl da 7 a 15 → default → 1000_0000: l'uscita è definita", 11, ACC, "start")
    b += T(30, 436, "per tutti i 16 valori, quindi niente memoria (logica combinatoria)", 11, ACC, "start")
    # priority encoder
    ox = 420
    b += T(ox, 54, "Priority encoder (pp.14-16): casez (mybus)", 13, INK, "start", "bold")
    b += T(ox + 10, 78, "mybus", 11, INK2, "start", "bold") + T(ox + 90, 78, "ramo che vince", 11, INK2, "start", "bold") + T(ox + 250, 78, "ctrl", 11, INK2, "start", "bold")
    pats = [("??1", "00"), ("?10", "01"), ("100", "10")]

    def match(v, p):
        s = f"{v:03b}"
        return all(pc == "?" or pc == sc for pc, sc in zip(p, s))
    for v in range(8):
        y = 96 + v * 30
        hit = next(((p, c) for p, c in pats if match(v, p)), None)
        err = hit is None
        b += R(ox, y - 15, 440, 24, "#f6d9d3" if err else ("#ffffff" if v % 2 else PANEL), "none", 0, 1, 2)
        bits = f"{v:03b}"
        b += T(ox + 10, y, bits[0] + " " + bits[1] + " " + bits[2], 12, INK, "start", mono=True, weight="bold")
        if err:
            b += T(ox + 90, y, "default: $display(\"error\")", 11, BAD, "start", mono=True) + T(ox + 250, y, "non assegnato!", 11, BAD, "start", "bold")
        else:
            b += T(ox + 90, y, f"3'b{hit[0]}", 11, ACC, "start", mono=True) + T(ox + 250, y, hit[1], 12, INK, "start", mono=True, weight="bold")
    b += T(ox, 352, "Il bit a 1 più a destra decide (priorità a mybus[0]); con ? gli altri bit non contano.", 11, INK2, "start")
    b += T(ox, 370, "Con mybus = 000 il ramo default non assegna ctrl: ctrl tiene il valore precedente,", 11, BAD, "start")
    b += T(ox, 386, "cioè memoria (latch). In un circuito servirebbe un valore anche nel default.", 11, BAD, "start")
    save("figura-verilog3-decoder-encoder.svg", 880, 450, b, "case e casez: decoder e priority encoder")


def fig_case_memoria():
    # codice di p.11: case (A) 1'b0: Y[0] <= 1; default Y[1] <= 1;
    seqA = [0, 1, 0, 1, 0]
    y0, y1 = "x", "x"
    Y0, Y1 = [], []
    for a in seqA:
        if a == 0:
            y0 = 1
        else:
            y1 = 1
        Y0.append(y0); Y1.append(y1)
    assert Y0 == [1, 1, 1, 1, 1] and Y1 == ["x", 1, 1, 1, 1]
    b = '<defs><pattern id="hx" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="#5f5e57" stroke-width="1"/></pattern></defs>'
    X0, P = 140, 130
    rows = [("A", seqA, INK, 90), ("Y[0]", Y0, ACC, 160), ("Y[1]", Y1, ORANGE, 230)]
    for lab, vals, col, y in rows:
        b += T(120, y - 6, lab, 13, col, "end", "bold")
        pts = []
        for k, v in enumerate(vals):
            a, c = X0 + k * P, X0 + (k + 1) * P
            if v == "x":
                b += R(a, y - 24, P, 24, "url(#hx)")
                continue
            yy = y - 24 if v == 1 else y
            if pts and pts[-1][1] != yy:
                pts.append((a, yy))
            pts += [(a, yy), (c, yy)]
        b += PL(pts, col, 2.4)
    for k in range(len(seqA)):
        b += Ln(X0 + k * P, 50, X0 + k * P, 250, "#c9c6bc", 1, "4 4") + T(X0 + k * P + P / 2, 46, f"A = {seqA[k]}", 11, INK2)
    b += T(20, 284, "Dopo il primo A = 1, Y vale 11 per sempre: nessun ramo rimette Y[0] o Y[1] a 0.", 12, BAD, "start", "bold")
    b += T(20, 304, "Ogni uscita non assegnata in un ramo conserva il valore precedente → il circuito ha memoria (p.11).", 12, INK2, "start")
    b += T(20, 324, "Per avere logica combinatoria ogni ramo deve assegnare tutte le uscite, per es. 1'b0: Y <= 2'b01; default: Y <= 2'b10;", 12, INK2, "start", mono=False)
    save("figura-verilog3-case-memoria.svg", 820, 340, b, "Un case che NON è combinatorio (p.11): le uscite ricordano")


def fig_fork_join():
    b = ""
    X0, SC = 150, 260
    tx = lambda t: X0 + t * SC
    b += T(20, 54, "fork-join (pp.30-31): due chiamate dello stesso task automatic, avviate insieme", 13, INK, "start", "bold")
    for t in (0, 1, 2):
        b += Ln(tx(t), 70, tx(t), 210, "#c9c6bc", 1, "4 4") + T(tx(t), 226, f"{t} ns", 11, INK2)
    b += T(130, 100, "child #1 (myDel = 2)", 11, INK, "end") + R(tx(0), 86, 2 * SC, 22, ACC2, ACC, 1.2, 1, 3)
    b += T(130, 140, "child #2 (myDel = 1)", 11, INK, "end") + R(tx(0), 126, 1 * SC, 22, "#fde6d2", ORANGE, 1.2, 1, 3)
    b += T(130, 180, "dopo join", 11, INK, "end") + R(tx(2), 166, 8, 22, INK)
    b += T(tx(1) + 6, 152, "1.000000ns: terminated child # 2", 10.5, ORANGE, "start", mono=True)
    b += T(tx(2) + 6, 112, "2.000000ns: terminated child # 1", 10.5, ACC, "start", mono=True)
    b += T(tx(2) + 14, 182, "2.000000ns: exit from fork", 10.5, INK, "start", mono=True)
    # blocchi annidati
    y0 = 270
    b += T(20, y0, "Blocchi annidati (p.34): fork con due rami che aspettano @(negedge clk) e @(posedge clk)", 13, INK, "start", "bold")
    SC2 = 26
    tx2 = lambda t: X0 + t * SC2
    ck = [(tx2(0), y0 + 70), (tx2(10), y0 + 70), (tx2(10), y0 + 40), (tx2(20), y0 + 40), (tx2(20), y0 + 70), (tx2(24), y0 + 70)]
    b += T(130, y0 + 62, "clk", 12, INK, "end", "bold") + PL(ck, INK, 2)
    for t in (0, 10, 20):
        b += Ln(tx2(t), y0 + 30, tx2(t), y0 + 160, "#c9c6bc", 1, "4 4") + T(tx2(t), y0 + 176, f"{t} ns", 11, INK2)
    b += T(130, y0 + 104, "ramo @(posedge)", 11, INK, "end") + R(tx2(0), y0 + 92, 10 * SC2, 16, "#fde6d2", ORANGE, 1, 1, 3)
    b += T(130, y0 + 132, "ramo @(negedge)", 11, INK, "end") + R(tx2(0), y0 + 120, 20 * SC2, 16, ACC2, ACC, 1, 1, 3)
    b += T(tx2(10) + 6, y0 + 104, "10.000000ns: posedge clk triggered", 10.5, ORANGE, "start", mono=True)
    b += T(tx2(20) + 6, y0 + 132, "20.000000ns: negedge clk triggered", 10.5, ACC, "start", mono=True)
    b += T(tx2(20) + 6, y0 + 152, "20.000000ns: exit from fork", 10.5, INK, "start", mono=True)
    b += T(20, y0 + 206, "Il join aspetta il ramo più lento: l'uscita dal fork avviene al tempo dell'ultimo ramo che termina.", 12, INK2, "start")
    save("figura-verilog3-fork-join.svg", 900, y0 + 222, b, "fork-join: rami paralleli e attesa del più lento")


def fig_readmemh():
    # file della slide 66 e chiamata $readmemh("myfile.txt", myMem, 3, 16)
    words = [("01", None), ("02", None), ("03", None), ("@07", None), ("07", None), ("08", None), ("09", None), ("0a", None),
             ("0b", None), ("0c", None), ("@10", None), ("10", None), ("11", None), ("12", None), ("13", None), ("14", None)]
    mem, src = {}, {}
    addr, fin = 3, 16
    group = 0
    for w, _ in words:
        if w.startswith("@"):
            addr = int(w[1:], 16); group += 1
            continue
        if addr > fin:
            break
        mem[addr] = int(w, 16); src[addr] = group
        addr += 1
    expected = {3: 1, 4: 2, 5: 3, 7: 7, 8: 8, 9: 9, 10: 10, 11: 11, 12: 12, 16: 16}
    assert mem == expected
    cols = [ACC2, "#fde6d2", "#e4d6f1"]
    edge = [ACC, ORANGE, PURPLE]
    b = T(20, 54, "$readmemh(\"myfile.txt\", myMem, 3, 16) con il file di p.66", 13, INK, "start", "bold")
    for a in range(1, 22):
        x = 30 + (a - 1) * 40
        has = a in mem
        b += R(x, 80, 36, 50, cols[src[a]] if has else "#f1f0ec", edge[src[a]] if has else "#b5b2a8", 1.2, 1, 3)
        b += T(x + 18, 98, str(a), 10, INK2) + T(x + 18, 120, str(mem[a]) if has else "x", 13, INK if has else INK2, weight="bold")
    b += T(30, 72, "indirizzo →", 10, INK2, "start")
    b += Ln(30 + 2 * 40 - 2, 140, 30 + 2 * 40 - 2, 160, ACC, 2) + T(30 + 2 * 40, 174, "start_addr = 3", 11, ACC, "start")
    b += Ln(30 + 15 * 40 + 38, 140, 30 + 15 * 40 + 38, 160, BAD, 2) + T(30 + 15 * 40 + 36, 174, "finish_addr = 16", 11, BAD, "end")
    notes = [("01 02 03 → indirizzi 3, 4, 5 (dal start_addr)", ACC), ("@07 → si salta a 7: 07…0c → indirizzi 7…12 (0a = 10, 0b = 11, 0c = 12)", ORANGE),
             ("@10 → si salta a 0x10 = 16: 10 → indirizzo 16; 11, 12, 13, 14 andrebbero oltre finish_addr e non vengono letti", PURPLE),
             ("indirizzi 1, 2, 6, 13–15, 17–21: mai scritti → x", INK2)]
    for i, (t, c) in enumerate(notes):
        b += R(30, 200 + i * 24 - 11, 12, 12, c if c != INK2 else "#f1f0ec") + T(50, 200 + i * 24, t, 12, INK, "start")
    b += T(30, 310, "Valori in esadecimale nel file, stampati in decimale dal $display (%d): 0x10 = 16.", 11, INK2, "start")
    save("figura-verilog3-readmemh.svg", 890, 326, b, "Caricare una memoria da file: $readmemh")


if __name__ == "__main__":
    fig_decoder_encoder()
    fig_case_memoria()
    fig_fork_join()
    fig_readmemh()
