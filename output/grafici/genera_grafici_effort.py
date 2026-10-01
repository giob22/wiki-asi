"""Grafici di funzione per la lezione "Electrical & Logical effort" (Lez005-effort.pdf).

Nessun grafico riproduce una figura delle slide: sono calcolati dalle formule
delle slide (tp = tp0*g*h, somma degli effort, cella carry) con i numeri dati.
Riusa le primitive SVG di genera_grafici_mos.py (serve solo numpy).
Uso: python genera_grafici_effort.py
"""
import numpy as np

from genera_grafici_mos import Plot, CAT, ORD, INK, INK_2, SURFACE


# 1. tp/tp0 = g*h: una retta per porta, pendenza g (p.7-8)
def tp_vs_h():
    p = Plot((0, 6), (0, 14), title="t_{p} / t_{p0} = g · h: il logical effort è la pendenza della retta (Lez005 p.7–8)",
             xlabel="h = C_{L} / C_{in}  (electrical effort)", ylabel="t_{p} / t_{p0} = f")
    p.ticks(range(0, 7), range(0, 15, 2), lambda v: f"{v:g}", lambda v: f"{v:g}")
    h = np.linspace(0, 6, 100)
    gates = [(1, "INVERTER, g = 1", CAT[0]), (4 / 3, "NAND2, g = 4/3", ORD[1]),
             (5 / 3, "NAND3 / NOR2, g = 5/3", CAT[2]), (7 / 3, "NOR3, g = 7/3", CAT[1])]
    for g, lab, c in gates:
        p.line(h, g * h, c, 2.4, label=lab)
    p.seg(4, 0, 4, 4, INK_2, 1, "3 3")
    p.dot(4, 4, CAT[0])
    p.text(4, 4, "h = 4: FO4 = 4 t_{p0}", CAT[0], 11.5, dx=8, dy=14)
    p.dot(3, 5, CAT[2])
    p.text(3, 5, "stessa h, porta più «pesante» ⇒ più lenta", CAT[2], 11, "end", dx=-8, dy=-6)
    p.legend(0.03, 0.08)
    p.text(5.95, 0.6, "il sizing sposta il punto lungo la retta (cambia h), non la pendenza g", INK_2, 10.5, "end")
    p.save("grafico-tp-vs-h-logical-effort.svg")


# 2. Cella carry del ripple-carry: ritardo per bit vs Xi/Xc (p.31-32)
def carry_ottimo():
    p = Plot((0.4, 4), (2, 6), title="Ripple-carry: ritardo per bit = f_{carry} + f_{inv} = r + 2/r, con r = X_{i}/X_{c} (Lez005 p.31)",
             xlabel="r = X_{i} / X_{c}", ylabel="ritardo per bit / t_{p0}")
    p.ticks(np.arange(0.5, 4.01, 0.5), range(2, 7), lambda v: f"{v:g}", lambda v: f"{v:g}")
    r = np.linspace(0.4, 4, 400)
    p.line(r, r, CAT[0], 1.5, "5 4", label="f_{carry} = X_{i}/X_{c} = r")
    p.line(r, 2 / r, CAT[1], 1.5, "5 4", label="f_{inv} = 2X_{c}/X_{i} = 2/r")
    p.line(r, r + 2 / r, INK, 2.6, label="somma")
    s2 = np.sqrt(2)
    p.dot(s2, 2 * s2, CAT[2])
    p.text(s2, 2 * s2, "ottimo: r = √2, 2√2 ≈ 2.83 t_{p0}", CAT[2], 12, dx=8, dy=20)
    p.dot(1, 3, INK_2)
    p.text(1, 3, "r = 1 (X_{i} = X_{c}): 3 t_{p0}", INK_2, 11, "end", dx=-8, dy=-6)
    p.seg(s2, 2, s2, 2 * s2, CAT[2], 1, "3 3")
    p.legend(0.55, 0.08)
    p.save("grafico-carry-ritardo-vs-xi-xc.svg")


# 3. Effort per stadio del cammino di p.15-37 in quattro casi
def effort_stadi():
    casi = [("1x, senza fili (p.15): 9.33", [5 / 3, 5 / 3, 1, 5], ORD[1]),
            ("ottimo, senza fili (p.25–26): 7.72", [1.9305] * 4, CAT[0]),
            ("1x, con fili 3C_{go} e 2C_{go}: 14.33", [5 / 3, 5 / 3 + 3, 3, 5], CAT[1]),
            ("ottimo numerico con fili (p.37): 10.53", [3.5283, 3.5283, 2.1112, 1.3655], CAT[2])]
    p = Plot((0.4, 4.6), (0, 7), title="Effort f_{i} dei 4 stadi (INV → NAND3 → NOR2 → INV, C_{L} = 5C_{go})",
             xlabel="stadio i", ylabel="f_{i} = g_{i} h_{i}   (ritardo dello stadio / t_{p0})", h=420)
    p.ticks([1, 2, 3, 4], range(0, 8), lambda v: f"{v:g}", lambda v: f"{v:g}")
    bw = 0.19
    for j, (lab, vals, c) in enumerate(casi):
        for i, v in enumerate(vals):
            x0 = i + 1 - 2 * bw + j * bw + 0.01
            x1 = x0 + bw - 0.02
            p.el.append(f'<rect x="{p.X(x0):.1f}" y="{p.Y(v):.1f}" width="{p.X(x1)-p.X(x0):.1f}" '
                        f'height="{p.Y(0)-p.Y(v):.1f}" fill="{c}"/>')
        p.legend_items.append((lab, c, None))
    p.seg(0.4, 1.9305, 4.6, 1.9305, CAT[0], 1, "4 3")
    p.text(4.58, 1.93, "F^{1/4} = 1.93", CAT[0], 11, "end", dy=-5)
    p.legend(0.03, 0.05)
    p.save("grafico-effort-per-stadio.svg")


if __name__ == "__main__":
    tp_vs_h()
    carry_ottimo()
    effort_stadi()
