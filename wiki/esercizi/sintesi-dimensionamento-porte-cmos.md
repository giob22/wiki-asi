---
tipo: esercizio
argomento: "Sintesi di porte CMOS complesse per ispezione e dimensionamento sul cammino peggiore"
difficoltà: media
---

# Sintesi e dimensionamento di porte CMOS complesse

## Metodo

**A. Sintesi** ([[porte-cmos-complesse]], [[Lez004-Richiami CMOS.pdf#page=23]])
1. Scrivere la funzione come $Y = \overline F$, con $F$ espressione AND/OR degli ingressi.
2. **PDN:** AND → serie, OR → parallelo, fino ai singoli NMOS.
3. **PUN:** AND → parallelo, OR → serie, fino ai singoli PMOS.
4. Verifica: la PUN deve realizzare $\overline F$ con i letterali negati (De Morgan).

**B. Semplificazione** (se possibile, come nel [[full-adder]], [[Lez004-Richiami CMOS.pdf#page=31]]): cercare una sottorete che conduce solo quando è sicuramente chiuso anche un altro blocco in serie. In quel caso si può collegare la sottorete a monte del blocco, riducendo i MOS in serie.

**C. Dimensionamento** ([[dimensionamento-porte-complesse]], [[Lez004-Richiami CMOS.pdf#page=25]]–[[Lez004-Richiami CMOS.pdf#page=28]])
1. Per ogni rete, individuare i **cammini conduttivi** e contare i MOS in serie $n$ di ciascuno.
2. A ogni MOS di un cammino con $n$ MOS assegnare $R/n$. Se un MOS sta su più cammini, vale il $n$ **massimo**.
3. Convertire: NMOS $W = nW_o$, PMOS $W = 2nW_o$.
4. Versione $k$x: moltiplicare tutte le $W$ per $k$.

## Formule usate

- Regole serie/parallelo — [[porte-cmos-complesse]] ([[Lez004-Richiami CMOS.pdf#page=23]])
- $R\propto1/W$, PMOS $\approx2\times$ NMOS — [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=10]]), [[invertitore-cmos]] ([[Lez004-Richiami CMOS.pdf#page=12]])
- Resistenze in serie si sommano: $n\cdot R/n = R$

## Casi svolti

### Caso 1 — Sintesi di $Y = \overline{A+BCD}$
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=24]]): ricavare lo schema a transistori.

1. $F = A + BCD$: OR esterno tra $A$ e il prodotto $BCD$.
2. **PDN:** NMOS A **in parallelo** alla serie NMOS B–C–D.
3. **PUN:** PMOS A **in serie** al parallelo PMOS B ‖ C ‖ D.
4. **Verifica:** $\overline{A+BCD} = \overline A\,(\overline B+\overline C+\overline D)$ ✓.

**Risultato:** 8 transistori, schema come nel quarto pannello di p.24 ([[porte-cmos-complesse]]). La slide non dimensiona questa porta.

### Caso 2 — Dimensionamento di $Y = \overline{A+B+CD}$ (gate 1x, 2x, 4x)
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=25]]–[[Lez004-Richiami CMOS.pdf#page=28]]): ottenere resistenza equivalente $R$ (pari a quella dell'invertitore 1x) e dimensionare.

**Sintesi:** PDN = A ‖ B ‖ (C–D); PUN = A – B – (C ‖ D).
**PDN** — cammini: {A} ($n$ = 1), {B} ($n$ = 1), {C, D} ($n$ = 2):
$$R_A = R_B = R \Rightarrow W = W_o,\qquad R_C = R_D = R/2 \Rightarrow W = 2W_o$$
**PUN** — cammini: {A, B, C} e {A, B, D}, entrambi con $n$ = 3:
$$R_A = R_B = R_C = R_D = R/3 \Rightarrow W = 3\cdot2W_o = 6W_o$$
**Risultato (gate 1x):** PMOS tutti $6W_o$; NMOS A, B $W_o$; NMOS C, D $2W_o$ ✓ (p.27).
**Gate 2x / 4x:** ×2 → PMOS $12W_o$, NMOS $2W_o$ / $4W_o$; ×4 → PMOS $24W_o$, NMOS $4W_o$ / $8W_o$ ✓ (p.28).
**Sanity check:** ogni cammino ha resistenza $R$: PDN $R$, $R$, $R/2+R/2$; PUN $3\cdot R/3$ ✓.

### Caso 3 — Cella del riporto del full-adder
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=31]]–[[Lez004-Richiami CMOS.pdf#page=32]]): realizzare $\overline{C_{out}} = \overline{c(a+b)+ab}$, semplificarla e dimensionarla al minimo.

1. **Sintesi:** PDN = [A–B] ‖ [C–(A‖B)]; PUN = [A‖B] – [C ‖ (A–B)]. Cammino peggiore della PUN: A(alto)–A–B, **3 PMOS**.
2. **Semplificazione:** la serie A–B della PUN conduce solo con A = B = 0, quando il parallelo A‖B è certamente chiuso. Si collega quindi direttamente a $V_{DD}$: PUN = [(A‖B)–C] ‖ [A–B]. Il massimo diventa **2 in serie** in entrambe le reti.
3. **Dimensionamento:** $n$ = 2 ovunque ⇒ NMOS $2W_o$, PMOS $4W_o$.

**Risultato:** tutti gli NMOS $2W_o$, tutti i PMOS $4W_o$ ✓ (p.32), più l'invertitore finale.

### Caso 4 — Cella della somma del full-adder
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=33]]–[[Lez004-Richiami CMOS.pdf#page=34]]): realizzare $\overline S$ con $S = \overline{C_{out}}(a+b+c)+abc$, semplificarla e dimensionarla.

1. **Sintesi:** PDN = [$\overline{C_{out}}$–(A‖B‖C)] ‖ [A–B–C]; PUN = [A‖B‖C] – [$\overline{C_{out}}$ ‖ (C–B–A)]. Cammino peggiore della PUN: **4 PMOS**.
2. **Semplificazione:** la serie C–B–A conduce solo con A = B = C = 0, quando il parallelo A‖B‖C è certamente chiuso ⇒ si collega a $V_{DD}$. Massimo **3 in serie**.
3. **Dimensionamento:**
   - rami con 2 MOS ($\overline{C_{out}}$ con A‖B‖C): NMOS $2W_o$, PMOS $4W_o$;
   - rami con 3 MOS (A–B–C): NMOS $3W_o$, PMOS $6W_o$.

**Risultato:** come in p.34 ✓.

## Trappole

- **Parallelo nel caso peggiore:** in un parallelo può condurre **un solo** ramo, quindi ogni MOS del parallelo va dimensionato come se fosse solo (C‖D del Caso 2 vale $R/3$ ciascuno, non $2R/3$).
- **MOS su più cammini:** si prende il cammino con più MOS in serie (A e B del Caso 2 stanno su due cammini da 3).
- **Il fattore 2 vale per il PMOS "da $R$"**: PMOS da $R/n$ ⇒ $2nW_o$, non $nW_o$.
- **Funzione giusta:** p.24 usa $\overline{A+BCD}$, pp.25–28 usano $\overline{A+B+CD}$.
- **Semplificazione:** è lecita solo se la sottorete spostata conduce **esclusivamente** in condizioni in cui il blocco saltato è chiuso. Va verificato caso per caso.

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=23]] – [[Lez004-Richiami CMOS.pdf#page=28]], [[Lez004-Richiami CMOS.pdf#page=31]] – [[Lez004-Richiami CMOS.pdf#page=34]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
