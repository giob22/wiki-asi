"""Grafici per la lezione "Moltiplicatori" (Lez012-multiplier.pdf).

1. Numero di livelli di riduzione dei prodotti parziali al crescere di N:
   - array carry-save: N - 1 livelli (per N = 5 la slide di p.36 scrive 3 t_fa + t_ha, cioe 4 livelli);
   - albero (Wallace/Dadda): numero di termini della successione di Dadda minori di N
     (p.30-31), confrontato con l'andamento continuo log_{3/2}(N/2) di p.29.
Riusa le primitive SVG di genera_grafici_mos.py (serve solo numpy).
Uso: python genera_grafici_moltiplicatori.py
"""
import math

import numpy as np

from genera_grafici_mos import Plot, CAT, INK, INK_2


def dadda(limit=70):
    """Successione di Dadda: A0 = 2, A(n+1) = floor(3/2 * A(n))  (p.30)."""
    a = [2]
    while a[-1] < limit:
        a.append(a[-1] * 3 // 2)
    return a


def livelli_albero(n):
    """Livelli necessari per portare un'altezza n a 2: quanti termini di Dadda sono < n."""
    return sum(1 for d in dadda(n + 1) if d < n)


def grafico_livelli():
    ns = np.arange(2, 65)
    p = Plot((2, 64), (0, 20), title="Livelli di riduzione dei prodotti parziali al crescere di N",
             xlabel="N  (bit di ciascun operando = altezza iniziale della matrice)",
             ylabel="livelli (ognuno costa circa t_{fa})", h=430)
    p.ticks(np.arange(0, 65, 8), np.arange(0, 21, 4), lambda v: f"{v:g}", lambda v: f"{v:g}")
    p.line(ns, ns - 1, CAT[0], 2.4, label="array carry-save: N - 1")
    # scalini dell'albero
    xs, ys = [], []
    for n in ns:
        xs += [n - 0.5 if n > 2 else n, n + 0.5 if n < 64 else n]
        ys += [livelli_albero(n)] * 2
    p.line(np.array(xs), np.array(ys), CAT[2], 2.6, label="albero (Wallace/Dadda): termini di Dadda < N")
    p.line(ns, np.log(ns / 2) / math.log(1.5), CAT[1], 1.8, "6 4", label="andamento continuo log_{3/2}(N/2)")
    for n in (5, 8, 16, 32, 64):
        p.dot(n, livelli_albero(n), CAT[2], 4)
        p.text(n, livelli_albero(n), f"N={n}: {livelli_albero(n)}", INK, 11, "middle", dy=18)
    p.dot(5, 4, CAT[0], 4)
    p.text(5, 4, "N=5: 4 (3 t_{fa} + t_{ha})", CAT[0], 11, "start", dx=8, dy=-4)
    p.legend(0.40, 0.72)
    p.save("grafico-moltiplicatori-livelli-riduzione.svg")


if __name__ == "__main__":
    print("successione di Dadda:", dadda(70))
    print("livelli albero N=2..16:", [livelli_albero(n) for n in range(2, 17)])
    grafico_livelli()
