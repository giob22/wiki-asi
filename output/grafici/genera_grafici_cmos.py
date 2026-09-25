"""Grafici di funzione per la lezione "Richiami sulle logiche CMOS".

Nessun grafico riproduce una figura delle slide: sono generati dalle formule
presenti in "Lez004-Richiami CMOS.pdf" (con i valori numerici dati nelle slide),
come supporto alla comprensione.

Riusa le primitive SVG di genera_grafici_mos.py (serve solo numpy).
Uso: python genera_grafici_cmos.py
"""
import numpy as np

from genera_grafici_mos import Plot, CAT, ORD, INK, INK_2

LN2 = np.log(2)


# 1. Carica / scarica RC: t_p = 0.69 RC (p.9) e tempi 10%-90% (p.22)
def rc_carica_scarica():
    p = Plot((0, 4), (0, 1.05), title="Transitorio RC del modello switch-level: 50 % a 0.69 RC, 10 %→90 % in 2.2 RC",
             xlabel="t / (RC)", ylabel="v_{O} / V_{DD}")
    p.ticks(np.arange(0, 4.01, 0.5), np.arange(0, 1.01, 0.1), lambda v: f"{v:g}", lambda v: f"{v:.1f}")
    x = np.linspace(0, 4, 500)
    p.line(x, 1 - np.exp(-x), CAT[0], 2.4, label="carica attraverso R_{P}: 1 − e^{−t/R_{P}C}  (t_{pLH})")
    p.line(x, np.exp(-x), CAT[1], 2.4, label="scarica attraverso R_{N}: e^{−t/R_{N}C}  (t_{pHL})")
    for lvl in (0.1, 0.5, 0.9):
        p.seg(0, lvl, 4, lvl, INK_2, 1, "3 3")
    p.text(4, 0.5, "V_{DD}/2", INK_2, 11, "end", dy=-5)
    p.text(4, 0.9, "90 %", INK_2, 11, "end", dy=-5)
    p.text(4, 0.1, "10 %", INK_2, 11, "end", dy=-5)
    p.seg(LN2, 0, LN2, 0.5, INK, 1.2, "4 3")
    p.dot(LN2, 0.5, INK)
    p.text(LN2, 0.03, "ln 2 = 0.693", INK, 11.5, dx=6)
    t10, t90 = np.log(10 / 9), np.log(10)
    p.dot(t10, 0.1, CAT[0], 3.8)
    p.dot(t90, 0.9, CAT[0], 3.8)
    p.seg(t10, 0.72, t90, 0.72, CAT[0], 1.4, arrow=True)
    p.seg(t90, 0.72, t10, 0.72, CAT[0], 1.4, arrow=True)
    p.text(1.75, 0.72, "t_{RISE} = RC ln 9 ≈ 2.2 RC", CAT[0], 11.5, "middle", dy=17)
    p.legend(0.36, 0.62)
    p.save("grafico-rc-carica-scarica.svg")


# 2. Corrente costante (p.6) vs RC equivalente (p.9-10): stesso t_p per costruzione
def corrente_costante_vs_rc():
    p = Plot((0, 1.5), (0, 1.05), title="Carica di C: corrente costante I_{sat} vs resistenza equivalente R = V_{DD}/(1.38 I_{sat})",
             xlabel="t / (C V_{DD} / I_{sat})", ylabel="v_{O} / V_{DD}")
    p.ticks(np.arange(0, 1.51, 0.25), np.arange(0, 1.01, 0.1), lambda v: f"{v:g}", lambda v: f"{v:.1f}")
    x = np.linspace(0, 1.5, 400)
    p.line(x, np.minimum(x, 1), CAT[1], 2.3, "6 4", label="i = I_{sat} costante (p.6): v cresce linearmente")
    p.line(x, 1 - np.exp(-2 * LN2 * x), CAT[0], 2.4, label="modello RC (p.9) con R = V_{DD}/(2·0.69·I_{sat})")
    p.seg(0, 0.5, 1.5, 0.5, INK_2, 1, "3 3")
    p.seg(0.5, 0, 0.5, 0.5, INK, 1.2, "4 3")
    p.dot(0.5, 0.5, INK)
    p.text(0.5, 0.5, "stesso t_{p} = C (V_{DD}/2) / I_{sat}", INK, 11.5, dx=10, dy=18)
    p.text(1.48, 0.06, "oltre V_{DD}/2 i due modelli divergono, ma t_{p} si misura a V_{DD}/2", INK_2, 10.5, "end")
    p.legend(0.33, 0.12)
    p.save("grafico-corrente-costante-vs-rc.svg")


# 3. t_p in funzione del carico per invertitori 1x, 2x, 3x, 5x (p.15-20)
def tp_vs_carico():
    R1 = 7.1e3      # ohm, invertitore 1x (p.16)
    p = Plot((0, 14), (0, 45), title="t_{p} = 0.69 (R/k) C_{L}: invertitori kx con i valori dell'esempio (R_{1x} = 7.1 kΩ)",
             xlabel="C_{L} [fF]", ylabel="t_{p} [ps]")
    p.ticks(range(0, 15, 2), range(0, 46, 5), lambda v: f"{v:g}", lambda v: f"{v:g}")
    c = np.linspace(0, 14, 200)
    for k, col in [(1, CAT[0]), (2, ORD[1]), (3, CAT[2]), (5, CAT[1])]:
        tp = 0.69 * R1 / k * c * 1e-15 * 1e12
        p.line(c, tp, col, 2.3, label=f"invertitore {k}x: R = {R1/k/1e3:.2f} kΩ, C_{{go}} = {0.36*k:.2f} fF")
    pts = [(1.44, 1, "FO4 (p.19): 7.1 ps", CAT[0], -8, -8),
           (4.0, 1, "p.17: 19.6 ps", CAT[0], -8, -6),
           (5.08, 1, "p.20 stadio 1: 24.9 ps", CAT[0], 8, 4),
           (12.0, 3, "p.20 stadio 2: 19.6 ps", CAT[2], -8, 18)]
    for cl, k, lab, col, dx, dy in pts:
        tp = 0.69 * R1 / k * cl * 1e-3
        p.dot(cl, tp, col)
        p.text(cl, tp, lab, col, 11, "start" if dx > 0 else "end", dx=dx, dy=dy)
    p.legend(0.50, 0.06)
    p.save("grafico-tp-vs-carico-invertitori.svg")


if __name__ == "__main__":
    rc_carica_scarica()
    corrente_costante_vs_rc()
    tp_vs_carico()
