---
tipo: esercizio
argomento: "Ritardo di propagazione con il modello switch-level"
difficoltà: bassa
---

# Ritardo con il modello switch-level

## Metodo

1. $R_N = V_{DD}/(1.4\,I_{satn})$; con il PMOS largo il doppio $R_P \simeq R_N$.
2. Uno stadio $k$x ha resistenza $R/k$ e capacità d'ingresso $k\,C_{go}$.
3. Carico = fili + capacità d'ingresso degli stadi pilotati.
4. $t_p \simeq 0.69\,R\,C_L$. Unità: kΩ × fF = ps.

## Formule usate

- $t_p = 0.69\,RC$, $R = V_{DD}/(1.4\,I_{sat})$ — [[modello-switch-level]]
- $C_G = \sum W_iL_iC'_{ox}$ — [[capacita-di-carico]]

## Casi svolti

**Dati** ([[Lez004-Richiami CMOS.pdf#page=16]]): $L_{min}$ = 32 nm, $V_{DD}$ = 1 V, $W_o$ = 64 nm, $I_{satn}$ = 100 µA, PMOS largo il doppio, $C_{G,N}$ = 0.12 fF.

### Caso 1 — Invertitore 1x
$$R_N = \frac{1\ \text{V}}{1.4 \times 100\ \mu\text{A}} = 7.1\ \text{k}\Omega,\qquad R_P \simeq R_N,\qquad C_{go} = 3\,C_{G,N} = 0.36\ \text{fF}$$

### Caso 2 — Carico di 4 fF
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=17]]).
$$t_{pHL} \simeq t_{pLH} \simeq 0.69 \times 7.1\ \text{k}\Omega \times 4\ \text{fF} \simeq 19.6\ \text{ps}$$

### Caso 3 — FO4
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=19]]).
$$C_L = 4 \times 0.36 = 1.44\ \text{fF},\qquad FO4 \simeq 0.69 \times 7.1\ \text{k}\Omega \times 1.44\ \text{fF} \simeq 7.1\ \text{ps}$$

### Caso 4 — Due stadi con interconnessioni
**Traccia** ([[Lez004-Richiami CMOS.pdf#page=20]]): un invertitore 1x pilota un 3x. I fili valgono $C_1$ = 4 fF e $C_2$ = 12 fF.
- **Stadio 1:** $C_{L1} = C_1 + 3 \times 0.36$ fF $= 5.05$ fF (il conto esatto dà 5.08). $R_1$ = 7.1 kΩ, quindi $t_{p1}$ = 24.7 ps.
- **Stadio 2:** $C_{L2}$ = 12 fF. $R_2 = 7.1/3 = 2.37$ kΩ, quindi $t_{p2}$ = 19.6 ps.
- La **simulazione** ([[Lez004-Richiami CMOS.pdf#page=21]]) mostra invece il secondo stadio più lento: è pilotato da un ingresso lento ([[tempi-di-salita-e-discesa]]).

![[lez004-cmos-p20-esempio-due-stadi.png]]
*Figura di p.20: i due stadi con i carichi.*

## Trappole

- La capacità d'ingresso comprende **anche il PMOS**: $C_{go} = 3\,C_{G,N}$.
- Il carico di uno stadio include l'**ingresso dello stadio successivo**.
- Stadio $k$x: $R$ **diviso** $k$, capacità d'ingresso **per** $k$.

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
