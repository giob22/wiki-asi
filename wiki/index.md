# Index — Architettura dei Sistemi Integrati

## Overview
- [[overview]] — panoramica del corso, copertura
- [[lezioni]] — elenco lezioni con gli argomenti in ordine di PDF e **percorso di lettura**

## Concetti

**Dispositivo MOS e modelli**
- [[transistore-mos]] — struttura NMOS, body, simboli, $L$/$W$, capacità di gate (alta)
- [[modello-mos-primo-ordine]] — level 1: tre regioni, $K_n$, effetto body (alta)
- [[effetti-di-canale-corto]] — limiti del level 1, dispositivo da 45 nm (alta)
- [[degradazione-della-mobilita]] — $\mu$ cala con $V_{DS}$ e $V_{GS}$ (alta)
- [[saturazione-della-velocita]] — $v_{sat}$, $E_c$, $V_{sat}\propto L$ (alta)
- [[dibl]] — $V_T\approx V_{TO}-\eta V_{DS}$ (alta)
- [[alpha-power-law]] — $B$, $\alpha$, $D$, $\lambda$; fit a 45 nm; $B\propto W$ (alta)
- [[pmos]] — struttura, simboli, sostituzioni, α-power PMOS (alta)
- [[dipendenza-dalla-temperatura]] — $\mu$ vs $V_T$; $I_{OFF}$ vs $T$ (media)

**Leakage**
- [[correnti-di-leakage]] — $I_1$, $I_2$, $I_3$; ossidi high-k (alta)
- [[conduzione-sottosoglia]] — debole inversione, $I_{OFF}$, potenza statica (alta)
- [[subthreshold-slope]] — $S = nV_{th}\ln10$, $I_{D0}/I_{OFF} = 10^{V_T/S}$ (alta)

**Tecnologia**
- [[nuove-generazioni-mos]] — evoluzione planar → FinFET → GAA, nodi tecnologici (media)

**Porte CMOS e ritardo** (Lez004)
- [[porta-logica-cmos]] — pull-up PMOS / pull-down NMOS, una sola rete conduce (alta)
- [[invertitore-cmos]] — $V_{OH}=V_{DD}$, $V_{OL}=0$; invertitore simmetrico $(W/L)_Ppprox2(W/L)_N$ (alta)
- [[ritardo-di-propagazione]] — $t_{pLH}$, $t_{pHL}$, $t_p$; stima a corrente costante (alta)
- [[modello-switch-level]] — MOS = R + interruttore, $t_p = 0.69RC$, $R = V_{DD}/(1.4I_{sat})$ (alta)
- [[capacita-di-carico]] — $C_W$ + $C_G = \sum W_iL_iC'_{ox}$, $C_{go} = 3C_{G,N}$ (alta)
- [[dimensionamento-dei-dispositivi]] — $L$ minima, $W$ grado di libertà, invertitori $k$x (alta)
- [[fo4]] — ritardo con fan-out 4, parametro della tecnologia (alta)
- [[tempi-di-salita-e-discesa]] — $t_{RISE}$/$t_{FALL}$ 10–90 %, effetto sul ritardo (media)
- [[porte-cmos-complesse]] — AOI/OAI per ispezione (alta)
- [[dimensionamento-porte-complesse]] — cammino peggiore, $R/n$, gate 1x/2x/4x (alta)

## Entità
- [[strained-silicon]] — dispositivo/processo: stress meccanico per aumentare $\mu$
- [[utb-soi]] — dispositivo: canale ultrasottile su ossido sepolto
- [[finfet]] — dispositivo: canale a pinna, gate su 3 lati
- [[gaafet]] — dispositivo: nanosheet/nanowire, gate su 4 lati
- [[full-adder]] — architettura: addizionatore elementare CMOS, celle di riporto e somma ottimizzate

## Fonti
- [[caratteristiche-modelli-mos]] — Lez003-MOS.pdf, pp. 1–57
- [[richiami-logiche-cmos]] — Lez004-Richiami CMOS.pdf, pp. 1–36

## Esercizi
- [[rapporto-id0-ioff]] — $S$, $I_{D0}/I_{OFF}$, $I_{OFF}$ (bassa)
- [[ritardo-switch-level]] — $R_N$, $C_{go}$, $t_p$, FO4, catena a due stadi (bassa)
- [[sintesi-dimensionamento-porte-cmos]] — sintesi AOI/OAI, dimensionamento sul cammino peggiore, celle del full-adder (media)

## Esame
_nessun materiale ancora — lancia `prepara esame`_

## Asset
Figure in `raw/assets/`: 29 da Lez003-MOS (nome `lez003-mos-pN-descrizione.png`), 25 da Lez004-Richiami CMOS (`lez004-cmos-pN-descrizione.png`).
Grafici di funzione generati (🧩) in `output/grafici/` — script `genera_grafici_mos.py` (SVG, solo numpy): level 1 $I_D$–$V_{DS}$, $v(E)$, $I_{sat}$–$V_{GS}$ per $\alpha$ = 2/1.16/1, α-power con fit p.27, $V_{DS,sat}$ lungo vs corto, sottosoglia semilog, $I_{D0}/I_{OFF}$ vs $S$, fattore $(1-e^{-V_{DS}/V_{th}})$, $I_{OFF}$ vs $T$.
Grafici Lez004 — script `genera_grafici_cmos.py`: transitorio RC ($0.69RC$, $2.2RC$), corrente costante vs RC, $t_p$ vs $C_L$ per invertitori 1x/2x/3x/5x.
