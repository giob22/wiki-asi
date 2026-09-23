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

## Entità
- [[strained-silicon]] — dispositivo/processo: stress meccanico per aumentare $\mu$
- [[utb-soi]] — dispositivo: canale ultrasottile su ossido sepolto
- [[finfet]] — dispositivo: canale a pinna, gate su 3 lati
- [[gaafet]] — dispositivo: nanosheet/nanowire, gate su 4 lati

## Fonti
- [[caratteristiche-modelli-mos]] — Lez003-MOS.pdf, pp. 1–57

## Esercizi
- [[rapporto-id0-ioff]] — $S$, $I_{D0}/I_{OFF}$, $I_{OFF}$ (bassa)

## Esame
_nessun materiale ancora — lancia `prepara esame`_

## Asset
Figure in `raw/assets/`: 29 da Lez003-MOS (nome `lez003-mos-pN-descrizione.png`).
Grafici di funzione generati (🧩) in `output/grafici/` — script `genera_grafici_mos.py` (SVG, solo numpy): level 1 $I_D$–$V_{DS}$, $v(E)$, $I_{sat}$–$V_{GS}$ per $\alpha$ = 2/1.16/1, α-power con fit p.27, $V_{DS,sat}$ lungo vs corto, sottosoglia semilog, $I_{D0}/I_{OFF}$ vs $S$, fattore $(1-e^{-V_{DS}/V_{th}})$, $I_{OFF}$ vs $T$.
