---
tipo: esercizio
argomento: "Sintesi di porte CMOS complesse e dimensionamento sul cammino peggiore"
difficoltà: media
---

# Sintesi e dimensionamento di porte CMOS complesse

## Metodo

1. **Sintesi** ([[porte-cmos-complesse]]):
   - pull-down: AND → serie, OR → parallelo;
   - pull-up: AND → parallelo, OR → serie.
2. **Semplificazione** (come nel full-adder): cerca una rete che conduce solo quando un altro blocco in serie è sicuramente acceso.
3. **Dimensionamento** ([[dimensionamento-porte-complesse]]):
   - in ogni rete trova il cammino con più MOS in serie ($n$);
   - dai $R/n$ a ognuno dei suoi MOS;
   - converti: NMOS $W = nW_o$, PMOS $W = 2nW_o$.

## Casi svolti

### Caso 1 — $Y = \overline{A+BCD}$
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=24]]).
- Pull-down: A in parallelo alla serie B–C–D.
- Pull-up: A in serie al parallelo B ‖ C ‖ D.

### Caso 2 — $Y = \overline{A+B+CD}$, gate 1x, 2x, 4x
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=25]] – [[Lez004-Richiami CMOS.pdf#page=28]]).
- NMOS A, B: $W_o$; NMOS C, D: $2W_o$; PMOS tutti $6W_o$.
- 2x e 4x: tutte le $W$ per 2 e per 4.

### Caso 3 — Cella del riporto
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=31]], [[Lez004-Richiami CMOS.pdf#page=32]]). Dopo la semplificazione ci sono al massimo 2 MOS in serie: NMOS $2W_o$, PMOS $4W_o$.

### Caso 4 — Cella della somma
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=33]], [[Lez004-Richiami CMOS.pdf#page=34]]). Dopo la semplificazione ci sono al massimo 3 MOS in serie:
- rami con 2 MOS: NMOS $2W_o$, PMOS $4W_o$;
- serie A–B–C: NMOS $3W_o$, PMOS $6W_o$.

## Trappole

- In un **parallelo** nel caso peggiore conduce un solo MOS: ognuno va dimensionato come se fosse solo.
- Se un MOS sta su più cammini, conta quello con **più** MOS in serie.
- Il PMOS è **il doppio** dell'NMOS di pari resistenza.

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
