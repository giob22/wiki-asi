"""Grafici per le lezioni 1-2 (Lez001-introduzione.pdf, Lez002-TecnicheDiProgetto.pdf).

1. Resa Y = e^{-A D} in funzione dell'area del chip, per i valori di D della slide 35.
2. Costo di processo normalizzato C_processo/C_wafer*A_W = A e^{A D} (slide 36):
   quasi lineare per A D << 1, poi esponenziale.
3. Costo per chip C1 = CF/N + CV in funzione di N per tre tecniche (forma della slide 62,
   numeri illustrativi scelti da me).
Riusa le primitive SVG di genera_grafici_mos.py (serve solo numpy).
"""
import numpy as np

from genera_grafici_mos import Plot, CAT, ORD, INK, INK_2


def resa():
    p = Plot((0, 3), (0, 1.02), title="Resa Y_{W} ≈ e^{−A·D} in funzione dell'area del chip (Lez001 p.35)",
             xlabel="A — area del chip [cm^{2}]", ylabel="Y_{W} (frazione di chip funzionanti)")
    p.ticks(np.arange(0, 3.01, 0.5), np.arange(0, 1.01, 0.2), lambda v: f"{v:g}", lambda v: f"{v:.1f}")
    A = np.linspace(0, 3, 300)
    for D, c in [(0.3, CAT[2]), (0.5, CAT[0]), (1.0, CAT[1])]:
        p.line(A, np.exp(-A * D), c, 2.4, label=f"D = {D} cm^{{-2}}")
        p.dot(1, np.exp(-D), c)
        p.text(1, np.exp(-D), f"{np.exp(-D):.2f}", c, 11, dx=8, dy=-4)
    p.seg(1, 0, 1, 1, INK_2, 1, "3 3")
    p.text(1, 0.03, "A = 1 cm^{2}", INK_2, 11, dx=5)
    p.legend(0.62, 0.08)
    p.save("grafico-resa-vs-area.svg")


def costo_processo():
    p = Plot((0, 3), (0, 12), title="C_{processo} ∝ A·e^{A·D}: lineare per chip piccoli, esponenziale per chip grandi (Lez001 p.36)",
             xlabel="A — area del chip [cm^{2}]", ylabel="C_{processo} · A_{W} / C_{wafer}  [cm^{2}]")
    p.ticks(np.arange(0, 3.01, 0.5), range(0, 13, 2), lambda v: f"{v:g}", lambda v: f"{v:g}")
    A = np.linspace(0, 3, 300)
    p.line(A, A, INK_2, 1.6, "6 4", label="resa ideale (Y_{W} = 1): A")
    for D, c in [(0.3, CAT[2]), (0.5, CAT[0]), (1.0, CAT[1])]:
        p.line(A, A * np.exp(A * D), c, 2.4, label=f"D = {D} cm^{{-2}}: A·e^{{A·D}}")
    p.legend(0.03, 0.08)
    p.save("grafico-costo-processo-vs-area.svg")


def costo_volume():
    p = Plot((0, 100), (0, 120), title="C_{1} = C_{F}/N + C_{V}: costo per chip in funzione del volume (numeri illustrativi)",
             xlabel="N — volume di produzione [migliaia di pezzi]", ylabel="costo per chip [u.a.]")
    p.ticks(range(0, 101, 20), range(0, 121, 20), lambda v: f"{v:g}", lambda v: f"{v:g}")
    N = np.linspace(1, 100, 400)
    for CF, CV, lab, c in [(50, 80, "FPGA: C_{F} piccoli, C_{V} grandi", CAT[1]),
                           (800, 25, "structured ASIC", CAT[2]),
                           (2000, 5, "ASIC cell-based: C_{F} enormi, C_{V} piccoli", CAT[0])]:
        p.line(N, CF / N + CV, c, 2.4, label=lab)
        p.seg(0, CV, 100, CV, c, 1, "2 4")
    p.text(99, 82, "asintoto C_{V}", INK_2, 10.5, "end")
    p.legend(0.35, 0.08)
    p.save("grafico-costo-per-chip-vs-volume.svg")


if __name__ == "__main__":
    resa()
    costo_processo()
    costo_volume()
