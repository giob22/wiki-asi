---
tipo: concetto
importanza_esame: alta
prerequisiti: ["transistore-mos", "ritardo-di-propagazione"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=13", "Lez004-Richiami CMOS.pdf#page=16"]
---

# Capacità di carico

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=13]]

Data una porta logica (**driver**) di cui si vuole valutare il ritardo di propagazione, la sua **capacità di carico** si divide in **due aliquote principali**:
- **$C_W$** — capacità delle **interconnessioni** (*wire*) che si diramano dal driver. Dipende dalla **lunghezza dei collegamenti**, dai **vari livelli di metal** usati per le interconnessioni, ecc.
- **$C_G$** — capacità delle **porte logiche pilotate** dal driver (il **fan-out**).

![[lez004-cmos-p13-capacita-carico.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=13]]: a sinistra l'invertitore driver; sull'uscita il condensatore $C_W$ (azzurro) verso massa, rappresentativo del filo; una freccia $C_G$ indica la capacità vista entrando nei gate dell'invertitore di fan-out a destra ($W_P/L_P$, $W_N/L_N$). Il filo prosegue in basso con un tratteggio: il driver può pilotare altre porte.*

## Formule

> 🧮 Formula chiave ([[Lez004-Richiami CMOS.pdf#page=13]]):
> $$C_G = \sum_i W_iL_i\,C'_{ox}$$
> **La sommatoria si estende a tutti i MOS pilotati dal driver**, cioè a tutti i gate collegati al nodo di uscita.

Capacità di carico complessiva (🧩, somma delle due aliquote, come negli esempi di [[Lez004-Richiami CMOS.pdf#page=20]]):
$$C_L = C_W + C_G$$

| Simbolo | Significato | Unità |
|---|---|---|
| $C_W$ | capacità delle interconnessioni | F |
| $C_G$ | capacità di gate del fan-out | F |
| $W_i$, $L_i$ | larghezza e lunghezza del MOS $i$ pilotato | m |
| $C'_{ox}$ | capacità di gate per unità di area ([[transistore-mos]], [[Lez003-MOS.pdf#page=6]]) | F/m² |

## Derivazioni

### Derivazione — $C_G = \sum_i W_iL_iC'_{ox}$
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=13]]
**Si parte da:** capacità di gate del singolo MOS $C_{G,i} = W_iL_iC'_{ox}$ ([[transistore-mos]], [[Lez003-MOS.pdf#page=6]])

🧩 Tutti i gate pilotati sono collegati tra il nodo di uscita del driver e un nodo a tensione costante durante la commutazione (massa o $V_{DD}$, entrambi "massa" per le variazioni). Sono quindi **condensatori in parallelo** e le capacità si sommano:
$$C_G = \sum_i C_{G,i} = \sum_i W_iL_iC'_{ox}$$

### Derivazione — Capacità d'ingresso dell'invertitore: $C_{go} = 3\,C_{G,N}$
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=16]] («$C_{go} = 3\times C_{G,N} = 0.36$ fF», senza passaggi)
**Si parte da:** invertitore 1x con NMOS $W_o/L$ e PMOS $2W_o/L$ ([[dimensionamento-dei-dispositivi]]); $C_{G,N}$ = capacità di gate dell'NMOS $W_o/L$.

$$
\begin{aligned}
C_{go} &= W_NLC'_{ox} + W_PLC'_{ox} && \text{l'ingresso pilota entrambi i gate (somma di p.13)}\\
       &= W_oLC'_{ox} + 2W_oLC'_{ox} && W_N = W_o,\ W_P = 2W_o\\
       &= 3\,W_oLC'_{ox} = 3\,C_{G,N} && C_{G,N} = W_oLC'_{ox}\\
       &= 3\cdot0.12\ \text{fF} = 0.36\ \text{fF} && C_{G,N} = 0.12\ \text{fF (p.16)}
\end{aligned}
$$
**Generalizzazione** (🧩): un invertitore $k$x ($kW_o$, $2kW_o$) ha capacità d'ingresso $k\,C_{go} = 0.36k$ fF. È il «$3\times0.36$ fF» dello stadio 3x di [[Lez004-Richiami CMOS.pdf#page=20]].

**Sanity check** (🧩): da $C_{G,N} = W_oLC'_{ox}$ con $W_o$ = 64 nm e $L$ = 32 nm si ricava $C'_{ox} = 0.12\cdot10^{-15}/(64\cdot32\cdot10^{-18}) = 0.12\cdot10^{-15}/2.048\cdot10^{-15}\ \text{m}^2 \approx 0.059$ F/m² ≈ 59 fF/µm². È un valore alto, da ossido sottilissimo, ma plausibile per un'«ipotetica tecnologia» a 32 nm.

## Spiegazione

- **Il carico lo decidono gli altri.** $C_G$ dipende dalle dimensioni delle porte **a valle**: allargare una porta per renderla più veloce aumenta il carico della porta **a monte** ([[dimensionamento-dei-dispositivi]]).
- **$C_W$ non dipende dai MOS** ma dal layout: cresce con la lunghezza del filo. Negli esempi è data come valore fisso ($C_1$ = 4 fF, $C_2$ = 12 fF in [[Lez004-Richiami CMOS.pdf#page=20]]).
- Nel [[fo4]] non c'è $C_W$: il carico è solo $4C_{go}$.

> 🎯 Esame: elencare le due componenti e da cosa dipendono; scrivere $C_G = \sum W_iL_iC'_{ox}$; calcolare la capacità d'ingresso di un invertitore (3 $C_{G,N}$ con PMOS doppio).

## Perché importa

$C_L$ è la $C$ di $t_p = 0.69RC$ ([[modello-switch-level]]). Senza una stima corretta del carico non si può stimare il ritardo.

## Connessioni

- [[transistore-mos]]: $C_G = WLC'_{ox}$ del singolo MOS.
- [[modello-switch-level]], [[ritardo-di-propagazione]]: la $C$ nel ritardo.
- [[dimensionamento-dei-dispositivi]]: compromesso $R$ ↓ / $C_G$ ↑ al crescere di $W$.
- [[fo4]]: carico $C_L = 4C_{go}$.
- [[electrical-effort]], [[cammini-con-diramazioni]]: $h = C_L/C_{in}$; i fili $C_W$ rompono la relazione $H = C_{out}/C_{in}$ ([[Lez005-effort.pdf#page=33]]).
- [[wireload-model]]: come i CAD stimano $C_W$ in fase di sintesi, da fan-out e area del blocco ([[Lez002-TecnicheDiProgetto.pdf#page=25]]).

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=13]], [[Lez004-Richiami CMOS.pdf#page=16]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-09-28 — collegamenti alla Lez005 (electrical & logical effort)_
_Aggiornato: 2026-10-02 — collegamenti alle Lez001/Lez002_
