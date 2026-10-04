"""Diagramma temporale preciso di setup, hold e clock-to-q di un flip-flop.

Ricostruzione 🧩 delle figure di Lez006-latch-registri.pdf pp.14-16 (slide 9-11) con:
- fronti di durata finita e tutti i tempi misurati al 50 % di V_DD (stessa convenzione
  del ritardo di propagazione della Lez004);
- finestra proibita [t_edge - t_s, t_edge + t_h] evidenziata su tutte le tracce;
- un secondo caso con violazione del setup che porta a metastabilità.
Valori illustrativi: t_i = 10 ps, t_m = 8 ps -> t_s = 3t_i + t_m = 38 ps, t_q = t_i + t_m = 18 ps.
t_h è disegnato a 12 ps per renderlo visibile (nel master-slave delle slide t_h = 0).
Uso: python genera_timing_ff.py   (nessuna dipendenza esterna)
"""
from pathlib import Path

OUT = Path(__file__).parent


def SUB(x):
    return f"t<tspan baseline-shift='sub' font-size='70%'>{x}</tspan>"
SURFACE, INK, INK_2, GRID = "#fcfcfb", "#1f1f1e", "#5f5e57", "#e4e3dc"
BLUE, ORANGE, GREEN, RED = "#2a78d6", "#eb6834", "#1baf7a", "#c0392b"
FONT = "Helvetica, Arial, sans-serif"

TS, TH, TQ, TR = 38, 12, 18, 10        # ps; TR = durata di un fronte (10 %-90 % circa)
EDGE = 100                              # istante (50 %) del fronte di salita del clock
T0, T1 = 0, 210
X0, XW = 120, 760                       # area del grafico in pixel
ROW_H, AMP = 82, 46


def X(t):
    return X0 + (t - T0) / (T1 - T0) * XW


def wave(points, y0, color, width=2.4, dash=None):
    """points: lista (t, livello 0..1). Restituisce una polyline."""
    pts = " ".join(f"{X(t):.1f},{y0 - v * AMP:.1f}" for t, v in points)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"{d}/>'


def edge(t50, v0, v1):
    """Fronte lineare centrato in t50 (punto al 50 %)."""
    return [(t50 - TR / 2, v0), (t50 + TR / 2, v1)]


def text(x, y, s, color=INK, size=13, anchor="start", weight="normal", italic=False):
    st = ' font-style="italic"' if italic else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}"{st}>{s}</text>'


def harrow(t1, t2, y, color, label, above=True):
    x1, x2 = X(t1), X(t2)
    el = [f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="{color}" stroke-width="1.8" '
          f'marker-start="url(#a{color[1:]})" marker-end="url(#a{color[1:]})"/>']
    el.append(text((x1 + x2) / 2, y - 7 if above else y + 16, label, color, 13, "middle", "bold", True))
    return el


def main():
    rows = ["CLK", "D", "Q", "D", "Q"]
    top = 100
    ys = [top + 40 + i * ROW_H + (34 if i >= 3 else 0) for i in range(5)]   # baseline (livello 0) di ogni traccia
    H = ys[-1] + 70
    W = X0 + XW + 40
    el = []
    markers = "".join(
        f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in (BLUE, ORANGE, GREEN, RED, INK_2))
    el.append(text(20, 28, "Setup, hold e clock-to-q di un flip-flop attivo sul fronte di salita", INK, 17, weight="bold"))
    el.append(text(20, 50, "tempi misurati al 50 % di V<tspan baseline-shift='sub' font-size='70%'>DD</tspan> · valori illustrativi: "
                   "t<tspan baseline-shift='sub' font-size='70%'>s</tspan> = 38 ps, t<tspan baseline-shift='sub' font-size='70%'>h</tspan> = 12 ps, "
                   "t<tspan baseline-shift='sub' font-size='70%'>q</tspan> = 18 ps", INK_2, 12.5))
    # finestra proibita su tutte le tracce
    yA, yB = ys[0] - AMP - 18, ys[-1] + 14
    el.append(f'<rect x="{X(EDGE - TS):.1f}" y="{yA:.1f}" width="{X(EDGE) - X(EDGE - TS):.1f}" height="{yB - yA:.1f}" fill="{BLUE}" opacity="0.10"/>')
    el.append(f'<rect x="{X(EDGE):.1f}" y="{yA:.1f}" width="{X(EDGE + TH) - X(EDGE):.1f}" height="{yB - yA:.1f}" fill="{ORANGE}" opacity="0.14"/>')
    el.append(f'<line x1="{X(EDGE):.1f}" y1="{yA:.1f}" x2="{X(EDGE):.1f}" y2="{yB:.1f}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="5 4"/>')
    el.append(text(X(EDGE), yA - 6, "fronte attivo del clock (50 %)", INK, 11.5, "middle", "bold"))
    # etichette di riga, linee di base e livelli 50 %
    panel_titles = {1: "Caso corretto: D stabile per tutta la finestra", 3: "Violazione del setup: D cambia dentro la finestra"}
    for i, (name, y) in enumerate(zip(rows, ys)):
        if i in panel_titles:
            el.append(text(X0, y - AMP - 22, panel_titles[i], GREEN if i == 1 else RED, 13, weight="bold"))
        el.append(text(X0 - 16, y - AMP / 2 + 5, name, INK, 15, "end", "bold"))
        el.append(f'<line x1="{X0}" y1="{y - AMP / 2:.1f}" x2="{X0 + XW}" y2="{y - AMP / 2:.1f}" stroke="{GRID}" stroke-width="1" stroke-dasharray="2 3"/>')
        el.append(text(X0 - 16, y - AMP / 2 + 18, "50 %", INK_2, 9.5, "end"))
    # --- CLK
    clk = [(T0, 1)] + edge(20, 1, 0) + edge(EDGE, 0, 1) + [(T1, 1)]
    el.append(wave(clk, ys[0], INK))
    # --- caso corretto
    d_ok = [(T0, 0)] + edge(40, 0, 1) + edge(160, 1, 0) + [(T1, 0)]
    el.append(wave(d_ok, ys[1], BLUE))
    el.append(text(X((EDGE - TS + EDGE + TH) / 2), ys[1] - AMP + 18, "DATI STABILI", BLUE, 11.5, "middle", "bold"))
    el += harrow(EDGE - TS, EDGE, ys[1] - AMP - 6, BLUE, "t<tspan baseline-shift='sub' font-size='70%'>s</tspan>")
    el += harrow(EDGE, EDGE + TH, ys[1] - AMP - 6, ORANGE, "t<tspan baseline-shift='sub' font-size='70%'>h</tspan>")
    el.append(text(X(40) + 6, ys[1] - 6, "ultimo cambiamento", INK_2, 10.5))
    el.append(text(X(40) + 6, ys[1] + 7, "prima di (fronte - " + SUB("s") + ") OK", INK_2, 10.5))
    el.append(text(X(150) - 6, ys[1] - AMP + 14, "primo cambiamento dopo", INK_2, 10.5, "end"))
    el.append(text(X(150) - 6, ys[1] - AMP + 27, "(fronte + " + SUB("h") + ") OK", INK_2, 10.5, "end"))
    q_ok = [(T0, 0)] + edge(EDGE + TQ, 0, 1) + [(T1, 1)]
    el.append(wave(q_ok, ys[2], GREEN))
    el += harrow(EDGE, EDGE + TQ, ys[2] + 16, GREEN, "t<tspan baseline-shift='sub' font-size='70%'>q</tspan>", above=False)
    el.append(text(X(EDGE + TQ) + 28, ys[2] - AMP + 16, "Q = nuovo valore di D", GREEN, 11.5))
    # --- violazione
    d_bad = [(T0, 0)] + edge(EDGE - 14, 0, 1) + edge(160, 1, 0) + [(T1, 0)]
    el.append(wave(d_bad, ys[3], BLUE))
    el.append(text(X(EDGE - 14) - 8, ys[3] - AMP + 14, "D cambia solo 14 ps prima", RED, 10.5, "end"))
    el.append(text(X(EDGE - 14) - 8, ys[3] - AMP + 27, "del fronte (&lt; " + SUB("s") + ")", RED, 10.5, "end"))
    meta_end = 170
    q_meta = [(T0, 0), (EDGE + TQ - 10, 0), (EDGE + TQ, 0.5), (meta_end, 0.52)]
    el.append(wave(q_meta, ys[4], RED))
    el.append(wave([(meta_end, 0.52), (meta_end + 10, 1), (T1, 1)], ys[4], RED))
    el.append(wave([(meta_end, 0.52), (meta_end + 10, 0), (T1, 0)], ys[4], RED, 1.8, "5 4"))
    el.append(text(X((EDGE + TQ + meta_end) / 2), ys[4] - AMP / 2 - 9, "metastabile: né 0 né 1", RED, 11.5, "middle", "bold"))
    el.append(text(X((EDGE + TQ + meta_end) / 2), ys[4] + 16, "per un tempo non prevedibile", RED, 10.5, "middle"))
    el.append(text(X(meta_end + 12), ys[4] - AMP - 4, "esito: 1 …", RED, 10.5))
    el.append(text(X(meta_end + 12), ys[4] + 14, "… oppure 0", RED, 10.5))
    # asse dei tempi
    yax = ys[-1] + 40
    el.append(f'<line x1="{X0}" y1="{yax}" x2="{X0 + XW}" y2="{yax}" stroke="{INK_2}"/>')
    for t in range(0, T1 + 1, 20):
        el.append(f'<line x1="{X(t):.1f}" y1="{yax}" x2="{X(t):.1f}" y2="{yax + 5}" stroke="{INK_2}"/>')
        el.append(text(X(t), yax + 18, f"{t}", INK_2, 10.5, "middle"))
    el.append(text(X0 + XW, yax + 18, "t [ps]", INK_2, 10.5, "end"))
    # legenda finestre
    el.append(f'<rect x="{X0 + XW - 300}" y="64" width="12" height="12" fill="{BLUE}" opacity="0.25"/>')
    el.append(text(X0 + XW - 283, 75, "finestra di setup", INK, 11))
    el.append(f'<rect x="{X0 + XW - 170}" y="64" width="12" height="12" fill="{ORANGE}" opacity="0.3"/>')
    el.append(text(X0 + XW - 153, 75, "finestra di hold", INK, 11))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H + 30}" width="{W}" height="{H + 30}" font-family="{FONT}">'
           f'<defs>{markers}</defs><rect width="100%" height="100%" fill="{SURFACE}"/>' + "".join(el) + "</svg>")
    (OUT / "grafico-timing-setup-hold.svg").write_text(svg, encoding="utf-8")
    print("scritto grafico-timing-setup-hold.svg")


if __name__ == "__main__":
    main()
