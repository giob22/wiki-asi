"""Grafici per la lezione "Latch e Registri" (Lez006-latch-registri.pdf).

1. Bistabile: caratteristica di due invertitori in cascata e retta di retroazione
   (ricostruzione qualitativa del grafico disegnato negli appunti a mano, p.3).
2. Budget temporale fra due registri: t_q + logica combinatoria + t_s entro un
   periodo di clock (appunti p.4, slide 16 del PDF a p.21).
Riusa le primitive SVG di genera_grafici_mos.py (serve solo numpy).
Uso: python genera_grafici_latch.py
"""
import numpy as np

from genera_grafici_mos import Plot, CAT, ORD, INK, INK_2

VDD = 1.0


def inv(v, gain=8.0):
    """VTC qualitativa di un invertitore CMOS simmetrico (soglia VDD/2, guadagno max = gain)."""
    return VDD / 2 * (1 - np.tanh(2 * gain / VDD * (v - VDD / 2) / 2))


def bistabile():
    p = Plot((0, 1), (0, 1.05), title="Bistabile: due invertitori in cascata e vincolo di retroazione V_{o} = V_{i}",
             xlabel="V_{i} [V]  (ingresso del primo invertitore)", ylabel="V_{o} [V]  (uscita del secondo)", h=420)
    p.ticks(np.arange(0, 1.01, 0.25), np.arange(0, 1.01, 0.25), lambda v: f"{v:g}", lambda v: f"{v:g}")
    v = np.linspace(0, 1, 600)
    p.line(v, inv(inv(v)), CAT[2], 2.6, label="anello aperto: V_{o} = f(f(V_{i}))")
    p.line(v, v, CAT[0], 1.8, "6 4", label="retroazione: V_{o} = V_{i}")
    for x, c, lab, dx, dy in [(0.0, CAT[1], "stabile: «0»", 8, -8), (1.0, CAT[1], "stabile: «1»", -8, 18),
                              (0.5, INK, "metastabile (instabile)", 10, 18)]:
        p.dot(x, x, c, 5)
        p.text(x, x, lab, c, 12, "start" if dx > 0 else "end", dx=dx, dy=dy)
    p.text(0.52, 0.30, "pendenza > 1 nel punto centrale:", INK_2, 10.5)
    p.text(0.52, 0.26, "un piccolo disturbo viene amplificato", INK_2, 10.5)
    p.text(0.52, 0.22, "e il nodo scivola verso 0 o verso 1", INK_2, 10.5)
    p.legend(0.03, 0.06)
    p.save("grafico-bistabile-vtc.svg")


def budget():
    p = Plot((0, 10), (0, 3.2), title="Fra due registri: t_{q} + t_{logica} + t_{s} ≤ T_{clk}  (unità arbitrarie)",
             xlabel="tempo", ylabel="", h=300, ml=40)
    p.ticks([0, 10], [], lambda v: "fronte" if v == 0 else "fronte successivo", lambda v: "")
    # clock
    t = np.array([0, 0, 5, 5, 10, 10])
    y = np.array([2.4, 3.0, 3.0, 2.4, 2.4, 3.0])
    p.line(t, y, INK, 2, label=None)
    p.text(0.1, 3.05, "clk", INK, 12, dy=-4)
    segs = [(0, 1.5, "t_{q} (REG 1)", ORD[1]), (1.5, 8.2, "logica combinatoria: deve stabilizzarsi", CAT[2]),
            (8.2, 10, "t_{s} (REG 2)", CAT[1])]
    for a, b, lab, c in segs:
        p.el.append(f'<rect x="{p.X(a):.1f}" y="{p.Y(1.6):.1f}" width="{p.X(b)-p.X(a):.1f}" height="{p.Y(1.0)-p.Y(1.6):.1f}" fill="{c}" opacity="0.85"/>')
        p.text((a + b) / 2, 1.3, lab, INK, 11.5, "middle", dy=4)
    p.seg(0, 0.6, 10, 0.6, INK_2, 1.2, arrow=True)
    p.seg(10, 0.6, 0, 0.6, INK_2, 1.2, arrow=True)
    p.text(5, 0.6, "T_{clk}", INK_2, 12, "middle", dy=-6)
    p.save("grafico-budget-registri.svg")


if __name__ == "__main__":
    bistabile()
    budget()
