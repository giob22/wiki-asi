"""Grafici per la lezione "Testing" (Lez014-testing.pdf).

1. Durata del testing esaustivo t_test = T * 2^n = 2^n / f  (p.12), con f = 1 GHz, al crescere di n.
2. Probabilita di aliasing (2^(L-R) - 1) / (2^L - 1)  (p.94 del PDF, slide 93) in funzione della
   lunghezza R del registro di firma, per L = 7 (esempio di p.92) e per L >> 1 (limite 2^-R).
Riusa le primitive SVG di genera_grafici_mos.py (serve solo numpy).
Uso: python genera_grafici_testing.py
"""
import numpy as np

from genera_grafici_mos import Plot, CAT, INK, INK_2


def grafico_test_esaustivo():
    f = 1e9                                 # frequenza dei vettori di test [Hz] (ipotesi del grafico)
    ns = np.arange(8, 65)
    t = 2.0 ** ns / f                       # secondi
    p = Plot((8, 64), (1e-7, 1e11), title="Durata del testing esaustivo (f = 1 GHz)",
             xlabel="n  (numero di ingressi del sistema combinatorio)", ylabel="t_{test} [s]", ylog=True, h=430)
    ylab = {1e-6: "1 µs", 1e-3: "1 ms", 1e0: "1 s", 1e3: "1 ks", 1e6: "1 Ms", 1e9: "1 Gs"}
    p.ticks(np.arange(8, 65, 8), list(ylab), lambda v: f"{v:g}", lambda v: ylab[v])
    p.line(ns, t, CAT[0], 2.6, label="t_{test} = 2^{n} / f")
    for sec, nome in [(1.0, "1 secondo"), (3600.0, "1 ora"), (3.156e7, "1 anno")]:
        p.seg(8, sec, 64, sec, INK_2, 1, "4 4")
        p.text(9, sec, nome, INK_2, 11, dy=-4)
    for n in (32, 48, 64):
        p.dot(n, 2.0 ** n / f, CAT[1], 4.5)
    p.text(32, 2.0 ** 32 / f, "n=32: 4.3 s", INK, 11, "start", dx=10, dy=18)
    p.text(48, 2.0 ** 48 / f, "n=48: 3.3 giorni", INK, 11, "start", dx=10, dy=18)
    p.text(64, 2.0 ** 64 / f, "n=64: 585 anni", INK, 11, "end", dx=-10, dy=22)
    p.legend(0.04, 0.04)
    p.save("grafico-testing-esaustivo.svg")


def grafico_aliasing():
    r = np.arange(1, 17)
    p = Plot((1, 16), (1e-5, 1), title="Probabilita di aliasing al crescere della lunghezza R della firma",
             xlabel="R  (bit del registro di firma)", ylabel="probabilita di aliasing", ylog=True, h=430)
    ylab = {1e-5: "10^{-5}", 1e-4: "10^{-4}", 1e-3: "10^{-3}", 1e-2: "10^{-2}", 1e-1: "10^{-1}", 1.0: "1"}
    p.ticks(np.arange(1, 17, 1), list(ylab), lambda v: f"{v:g}", lambda v: ylab[v])
    # L = 7 : formula esatta, definita per R <= L (per R > L la firma non puo' mascherare nulla: 0)
    r7 = np.arange(1, 8)
    p.line(r7, (2.0 ** (7 - r7) - 1) / (2.0 ** 7 - 1), CAT[2], 2.4, label="L = 7: (2^{L-R} - 1)/(2^{L} - 1)")
    p.line(r, 2.0 ** (-r.astype(float)), CAT[0], 2.4, label="L >> 1: 2^{-R}")
    p.dot(3, 15 / 127, CAT[1], 5)
    p.text(3, 15 / 127, "R=3, L=7: 15/127 = 0.118", INK, 11, dx=10, dy=-8)
    p.dot(16, 2.0 ** -16, CAT[1], 5)
    p.text(16, 2.0 ** -16, "R=16: 1.52·10^{-5}", INK, 11, "end", dx=-4, dy=-16)
    p.legend(0.45, 0.12)
    p.save("grafico-testing-aliasing.svg")


if __name__ == "__main__":
    grafico_test_esaustivo()
    grafico_aliasing()
    print("n=32:", 2.0 ** 32 / 1e9, "s;  n=48:", 2.0 ** 48 / 1e9 / 86400, "giorni;  n=64:", 2.0 ** 64 / 1e9 / 3.156e7, "anni")
    print("aliasing L=7,R=3:", 15 / 127, " R=16:", 2.0 ** -16)
