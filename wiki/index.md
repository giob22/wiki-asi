# Index — Architettura dei Sistemi Integrati

## Overview
- [[overview]] — panoramica del corso, copertura
- [[lezioni]] — elenco lezioni con gli argomenti in ordine di PDF e **percorso di lettura**

## Concetti

**Sistemi VLSI, costi e implementazione** (Lez001)
- [[sistemi-vlsi]] — cosa sono, applicazioni, sistema → chip → wafer (media)
- [[storia-e-legge-di-moore]] — Kilby, legge di Moore, nodi tecnologici, 4004 (media)
- [[costi-dei-circuiti-integrati]] — $C_1 = C_F/N + C_V$, $C_{processo} \approx C_{wafer}(A/A_W)e^{AD}$ (alta)
- [[resa-di-fabbricazione]] — $Y_W \approx e^{-AD}$ (alta)
- [[fabbricazione-cmos]] — maschere, sezione, layout; come si costruiscono i MOSFET (media)
- [[tecniche-di-implementazione]] — FPGA, structured ASIC, ASIC cell-based/full-custom, confronto (alta)
- [[system-on-chip-e-ip]] — SoC, IP soft/hard, co-design HW-SW (media)
- [[idm-fabless-e-fonderie]] — modelli di business (bassa)

**Flusso di progetto e back-end** (Lez002)
- [[livelli-di-astrazione]] — specifiche, comportamentale, RTL, gate, transistor, layout (alta)
- [[flussi-top-down-bottom-up]] — ritorni a layout, gate, RTL (media)
- [[progettazione-gerarchica]] — scomposizione ricorsiva, esempio ALU (media)
- [[flusso-di-progetto-semicustom]] — front-end, back-end, chiusura del timing, sintesi fisica (alta)
- [[wireload-model]] — capacità di filo da fan-out e area, limiti (media)
- [[floorplanning]] — macroblocchi, I/O, alimentazioni, clock (media)
- [[piazzamento-celle-standard]] — righe, livelli di metal, utilizzo, power stripes (media)
- [[channel-routing-left-edge]] — tracce, VCG, left-edge, dogleg (alta)
- [[maze-routing]] — multi-layer, algoritmo di Lee, ordine delle net (media)
- [[esempio-guidato-dal-codice-al-chip]] — 🧩 esempio unico: il riporto registrato dalle specifiche al tape-out; cella vs porta vs istanza; stesso circuito con le 4 tecniche (alta)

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
- [[invertitore-cmos]] — $V_{OH}=V_{DD}$, $V_{OL}=0$; invertitore simmetrico $(W/L)_P\approx2(W/L)_N$ (alta)
- [[ritardo-di-propagazione]] — $t_{pLH}$, $t_{pHL}$, $t_p$; stima a corrente costante (alta)
- [[modello-switch-level]] — MOS = R + interruttore, $t_p = 0.69RC$, $R = V_{DD}/(1.4I_{sat})$ (alta)
- [[capacita-di-carico]] — $C_W$ + $C_G = \sum W_iL_iC'_{ox}$, $C_{go} = 3C_{G,N}$ (alta)
- [[dimensionamento-dei-dispositivi]] — $L$ minima, $W$ grado di libertà, invertitori $k$x (alta)
- [[fo4]] — ritardo con fan-out 4, parametro della tecnologia (alta)
- [[tempi-di-salita-e-discesa]] — $t_{RISE}$/$t_{FALL}$ 10–90 %, effetto sul ritardo (media)
- [[porte-cmos-complesse]] — AOI/OAI per ispezione (alta)
- [[dimensionamento-porte-complesse]] — cammino peggiore, $R/n$, gate 1x/2x/4x (alta)

**Electrical & logical effort** (Lez005)
- [[electrical-effort]] — $t_p = h\,t_{p0}$, $t_{p0} = 0.69R_oC_{go} = FO4/4$, sizing (alta)
- [[logical-effort]] — $g$ = rapporto di capacità d'ingresso a pari $R$; tabella; indipendenza dal sizing; schemi delle porte (alta)
- [[ritardo-su-un-cammino]] — $t_p = t_{p0}\sum g_ih_i$, esempi, limiti del modello (alta)
- [[effort-complessivo]] — $G$, $H = C_{out}/C_{in}$, $F = GH$ indipendenti dal sizing (alta)
- [[dimensionamento-ottimo]] — $f_{opt} = F^{1/N}$, $T_{min} = NF^{1/N}t_{p0}$, sizing a ritroso (alta)
- [[cammini-con-diramazioni]] — fili e diramazioni, minimizzazione numerica, reconvergent fanout (media)

**Latch e registri** (Lez006)
- [[latch-e-flip-flop]] — latch (livello) vs flip-flop (fronte), REG–COMB–REG (alta)
- [[bistabile-e-metastabilita]] — due invertitori in anello, 3 punti di equilibrio (alta)
- [[latch-statico]] — latch a porte di trasmissione; latch dinamico (alta)
- [[parametri-di-timing-flip-flop]] — $t_s$, $t_h$, $t_q$; $t_s+t_q$; $t_q>t_h$ (alta)
- [[flip-flop-master-slave]] — $t_s = 3t_i+t_m$, $t_q = t_i+t_m$, $t_h = 0$ (alta)
- [[reset-sincrono-e-asincrono]] — mux esterno vs NOR negli anelli (media)
- [[caricamento-condizionale]] — clock gating vs mux (media)
- [[clock-overlap]] — overlap 1-1/0-0, limiti dei registri a TG (media)
- [[latch-sram]] — logica a rapporto, varianti, TSPC, logica embedded (alta)
- [[latch-sris]] — ratio insensitive, rete in serie all'alimentazione (alta)
- [[registro-sense-amplifier]] — precarica/valutazione, setup piccolo (media)
- [[latch-impulsati]] — un latch con impulso di 3 invertitori (media)

**Verilog** (Lez007)
- [[struttura-progetto-verilog]] — file, container (module/program/interface), gerarchia, top-level e testbench (media)
- [[modulo-verilog]] — struttura del modulo, porte, segnali interni, parametri, item concorrenti (alta)
- [[tipi-di-dato-verilog]] — valori 0/1/X/Z, variabili vs net, reg/wire, dichiarazione dei segnali, stringhe (alta)
- [[module-items-verilog]] — continuous assign, istanze, descrizione procedurale, generate (alta)
- [[numeri-e-operatori-verilog]] — `-8'h1a`, operatori logici/riduzione/bitwise, ==/===, part-select, shift (alta)

**Verilog, parte 2** (Lez007_Verilog02)
- [[direttive-di-compilazione-verilog]] — `include, `timescale (unità/precisione), elenco delle direttive (media)
- [[descrizione-procedurale-verilog]] — initial, always, always @, lista eventi, fronti 0/1/x/z, ritardo # ed evento @ (alta)
- [[assegnamento-bloccante-e-non-bloccante]] — = contro <=, registro a scorrimento, buone pratiche (alta)
- [[modello-di-esecuzione-verilog]] — eventi, processi, 4 code, race condition (alta)
- [[system-task-verilog]] — $display, $write, $strobe, $monitor, formati (media)

**Verilog, parte 3** (Lez007_Verilog03)
- [[controllo-di-flusso-verilog]] — if-else, case/casez/casex, cicli; combinatorio vs memoria; modello del registro (alta)
- [[task-e-funzioni-verilog]] — differenze, argomenti, automatic (media)
- [[fork-join-e-blocchi-verilog]] — blocchi paralleli, blocchi con nome, disable (media)
- [[funzioni-di-sistema-verilog]] — $time, conversioni, $finish/$stop, $random, $clog2 (bassa)
- [[file-in-verilog]] — fd/mcd, $fopen, $fscanf, $fgets, $fseek (bassa)
- [[array-e-memorie-verilog]] — array, memorie, $readmemh, ROM vs RAM (media)

## Entità
- [[fpga]] — dispositivo: logica programmabile; costi fissi bassi, prestazioni ridotte
- [[asic-full-custom]] — architettura: ASIC, ASSP, progetto full-custom
- [[celle-standard]] — architettura: celle di libreria, righe, tabella dei ritardi NAND3
- [[structured-asic]] — architettura: master wafer personalizzati con pochi metal
- [[intel-4004]] — dispositivo: primo microprocessore (1971), layout a mano
- [[strained-silicon]] — dispositivo/processo: stress meccanico per aumentare $\mu$
- [[utb-soi]] — dispositivo: canale ultrasottile su ossido sepolto
- [[finfet]] — dispositivo: canale a pinna, gate su 3 lati
- [[gaafet]] — dispositivo: nanosheet/nanowire, gate su 4 lati
- [[full-adder]] — architettura: addizionatore elementare CMOS, celle di riporto e somma ottimizzate
- [[addizionatore-ripple-carry]] — architettura: $n$ full-adder in cascata; cella carry con $X_i = \sqrt2X_c$
- [[verilog]] — linguaggio: HDL per l'RTL; storia, Verilog vs SystemVerilog
- [[eda-playground]] — strumento: simulatore Verilog online usato in aula

## Fonti
- [[introduzione-al-corso]] — Lez001-introduzione.pdf, pp. 1–63
- [[tecniche-di-progetto-vlsi]] — Lez002-TecnicheDiProgetto.pdf, pp. 1–63
- [[caratteristiche-modelli-mos]] — Lez003-MOS.pdf, pp. 1–57
- [[richiami-logiche-cmos]] — Lez004-Richiami CMOS.pdf, pp. 1–36
- [[electrical-logical-effort]] — Lez005-effort.pdf, pp. 1–40
- [[appunti-lezione-5]] — lezione5_appunti_a_mano.pdf, pp. 1–2 (appunti a mano)
- [[latch-e-registri]] — Lez006-latch-registri.pdf, pp. 1–44 (slide + appunti a mano pp. 2–6)
- [[verilog-parte-1]] — Lez007_Verilog01.pdf, pp. 1–59 (slide + appunti a mano pp. 2, 13 e annotazioni; foto della demo p.59)
- [[verilog-parte-2]] — Lez007_Verilog02.pdf, pp. 1–40 (slide; output di simulazione p.39)
- [[verilog-parte-3]] — Lez007_Verilog03.pdf, pp. 1–66 (slide; appunti a mano pp. 7, 10)

## Esercizi
- [[rapporto-id0-ioff]] — $S$, $I_{D0}/I_{OFF}$, $I_{OFF}$ (bassa)
- [[routing-left-edge-e-maze]] — left-edge passo per passo, dogleg, maze routing (media)
- [[ritardo-switch-level]] — $R_N$, $C_{go}$, $t_p$, FO4, catena a due stadi (bassa)
- [[sintesi-dimensionamento-porte-cmos]] — sintesi AOI/OAI, dimensionamento sul cammino peggiore, celle del full-adder (media)
- [[verilog-modulo-e-testbench]] — dichiarazioni da uno schema, demo LU + testbench con errori, -8'h1a, stringhe (bassa)
- [[verilog-simulazione-e-assegnamenti]] — istanze, timescale, fronti, = vs <=, output dei system task, race (media)
- [[verilog-datapath-larghezza-dei-bit]] — il neurone di fine lezione: bit di prodotti e somme, virgola fissa Q1.7 → Q3.7, troncamento (media)
- [[verilog-case-e-circuiti-combinatori]] — decoder, case con memoria, priority encoder, registro con reset (media)
- [[verilog-testbench-task-e-file]] — task, fork-join, $random, $fscanf, $readmemh, multicanale (media)
- [[logical-effort-cammini]] — ritardo di cammini, $G/H/F$, dimensionamento ottimo, ripple-carry, fili (media)

## Esame
_nessun materiale ancora — lancia `prepara esame`_

## Asset
Figure in `raw/assets/`: 29 da Lez003-MOS (nome `lez003-mos-pN-descrizione.png`), 25 da Lez004-Richiami CMOS (`lez004-cmos-pN-descrizione.png`), 32 da Lez005-effort (`lez005-effort-pN-*.png`) e 10 ritagli degli appunti a mano (`lez005-appunti-pN-*.png`); Lez006: 33 slide (`lez006-latch-pN-*.png`) e 12 ritagli di appunti (`lez006-appunti-pN-*.png`).
Grafici di funzione generati (🧩) in `output/grafici/` — script `genera_grafici_mos.py` (SVG, solo numpy): level 1 $I_D$–$V_{DS}$, $v(E)$, $I_{sat}$–$V_{GS}$ per $\alpha$ = 2/1.16/1, α-power con fit p.27, $V_{DS,sat}$ lungo vs corto, sottosoglia semilog, $I_{D0}/I_{OFF}$ vs $S$, fattore $(1-e^{-V_{DS}/V_{th}})$, $I_{OFF}$ vs $T$.
Grafici Lez004 — script `genera_grafici_cmos.py`: transitorio RC ($0.69RC$, $2.2RC$), corrente costante vs RC, $t_p$ vs $C_L$ per invertitori 1x/2x/3x/5x.
Grafici Lez005 — script `genera_grafici_effort.py`: $t_p/t_{p0}$ vs $h$ per porta (pendenza $g$), ritardo per bit del ripple-carry vs $X_i/X_c$, effort per stadio in 4 casi.
Schemi a transistori (🧩) — script `genera_schemi_porte.py`: invertitore, NAND2, NAND3, NOR2, NOR3, 1x vs 3x, $\overline{ABC+DE}$, fattorizzazione di A, celle carry e sum, con larghezze e calcolo di $g$.
Grafici Lez006 — script `genera_grafici_latch.py`: caratteristica del bistabile, budget temporale fra registri.
Figure Lez001/Lez002: 24 slide (`lez001-intro-pN-*.png`) e 40 slide (`lez002-progetto-pN-*.png`).
Grafici Lez001 — script `genera_grafici_intro.py`: resa e costo di processo in funzione dell'area, costo per chip in funzione del volume. Schema `genera_fabbricazione_cmos.py`: le fasi del processo CMOS in sezione.
Figure Lez002 (🧩) — script `genera_figure_progetto.py`: il riporto registrato a ogni livello di astrazione, porte logiche (simboli e funzioni), layout schematico della cella NAND2 1x e 2x, una cella e tre istanze, RTL con forme d'onda, schema a porte con netlist, floorplan, placement e routing, chiusura del timing (ritardo di U4), le quattro tecniche (`figura-progetto-*.svg`).
Figure Lez007: 15 slide e la foto della demo (`lez007-verilog-pN-*.png`). Figure 🧩 — script `genera_figure_verilog.py`: modulo e schema, valori e tipi, numeri, operatori (`figura-verilog-*.svg`).
Figure Lez007_Verilog02: 28 slide (`lez007b-verilog-pN-*.png`). Figure 🧩 — script `genera_figure_verilog2.py`: registro a scorrimento bloccante vs non bloccante, code del modello di esecuzione, display/strobe/monitor (`figura-verilog2-*.svg`).
Figure Lez007_Verilog03: 43 slide (`lez007c-verilog-pN-*.png`). Figure 🧩 — script `genera_figure_verilog3.py`: decoder e priority encoder, case con memoria, fork-join, $readmemh (`figura-verilog3-*.svg`).
Animazioni interattive (🧩) in `output/`: `animazione-fabbricazione-cmos.html` (dal wafer all'invertitore) e `animazione-dal-codice-al-chip.html` (flusso cell-based fase per fase e confronto delle quattro tecniche); online come artifact, link nelle pagine [[fabbricazione-cmos]] e [[esempio-guidato-dal-codice-al-chip]].
_Aggiornato: 2026-10-03 — esempio guidato della Lez002 e animazione «Dal codice al chip»_
_Aggiornato: 2026-10-03 — figure della Lez002 (genera_figure_progetto.py)_
_Aggiornato: 2026-10-06 — ingest Lez007_Verilog01.pdf_
_Aggiornato: 2026-10-07 — ingest Lez007_Verilog02.pdf_
_Aggiornato: 2026-10-08 — collegato l'esercizio sul neurone (codice di fine lezione)_
_Aggiornato: 2026-10-08 — ingest Lez007_Verilog03.pdf_
