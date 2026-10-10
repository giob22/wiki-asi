---
tipo: esercizio
argomento: "Rapporto fra corrente in conduzione e in interdizione"
difficoltà: bassa
---

# Rapporto $I_{D0}/I_{OFF}$

## Metodo

1. Trascura il DIBL e prendi $V_{SB} = 0$.
2. Applica $I_{D0}/I_{OFF} = 10^{V_T/S}$ ([[subthreshold-slope]]).
3. Se serve $S$, usa $S = nV_{th}\ln 10 \approx 60n$ mV.

## Formule usate

- $I_{D0}/I_{OFF} = 10^{V_T/S}$ — [[Lez003-MOS.pdf#page=45]]
- $S = nV_{th}\ln 10$ — [[Lez003-MOS.pdf#page=43]]

## Casi svolti

### Caso 1 — Esempio delle slide
**Traccia** ([[Lez003-MOS.pdf#page=46]]): $V_{T0}$ = 250 mV, $S$ = 100 mV. Cosa succede con $S$ = 70 mV?
- $S$ = 100 mV: $V_T/S$ = 2.5, quindi $I_{D0}/I_{OFF} = 10^{2.5} \approx 316$ (la slide scrive 330).
- $S$ = 70 mV: $V_T/S$ = 3.57, quindi $I_{D0}/I_{OFF} = 10^{3.57} \approx 3700$.

Con una pendenza più piccola il rapporto cresce di più di 10 volte.

## Trappole

- $V_T$ e $S$ nella stessa unità (mV).
- La base è **10**, non $e$.

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
