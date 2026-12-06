# Log — Architettura dei Sistemi Integrati

Formato entry: `## [YYYY-MM-DD] <operazione> | <dettaglio>`
Filtra ultimi 10: `grep "^## " wiki/log.md | tail -10`

---

## [2026-09-23] setup | Wiki asi inizializzato (struttura vuota, nessuna fonte)

## [2026-09-24] ingest | Caratteristiche e modelli per il transistore MOS (Lez003-MOS.pdf) | pagine coperte: 1-57
- fonte: [[caratteristiche-modelli-mos]]
- concetti creati (13): transistore-mos, modello-mos-primo-ordine, effetti-di-canale-corto, degradazione-della-mobilita, saturazione-della-velocita, dibl, alpha-power-law, pmos, dipendenza-dalla-temperatura, correnti-di-leakage, conduzione-sottosoglia, subthreshold-slope, nuove-generazioni-mos
- entità create (4): strained-silicon, utb-soi, finfet, gaafet
- esercizi: rapporto-id0-ioff (esempio p.46 + casi S e p.45)
- figure: 29 pagine estratte in raw/assets/lez003-mos-pN-*.png, incorporate e descritte
- grafici: 9 SVG in output/grafici/ (genera_grafici_mos.py, solo numpy: matplotlib non disponibile)
- derivazioni espanse: C_G, raccordo triodo/pinch-off, V_sat = E_c L, I_sat lineare con v_sat, riscrittura α-power ≡ level 1, raccordo 2x−x², verifica numerica fit p.27, sostituzioni PMOS, esponente con DIBL/body, fattore (1−e^{−Vds/Vth}), S = nVth ln10, base 10, I_D0/I_OFF, esempio p.46, I_OFF(T)
- refusi segnalati: p.3 verso corrente NMOS, p.4 body NMOS, p.29 segno V_TP, p.32 condizione triodo PMOS, p.39/43 Vth 26 vs 25 mV, p.46 10^2.5 ≈ 316 (non 330)
- lezioni.md: Lezione 3 con percorso di lettura (18 file in ordine di PDF) + 57 argomenti
- revisione di copertura totale: tutte le 57 pagine citate, nessun link rotto

## [2026-09-24] ingest | Richiami sulle logiche CMOS (Lez004-Richiami CMOS.pdf) | pagine coperte: 1-36
- fonte: [[richiami-logiche-cmos]]
- concetti creati (10): porta-logica-cmos, invertitore-cmos, ritardo-di-propagazione, modello-switch-level, capacita-di-carico, dimensionamento-dei-dispositivi, fo4, tempi-di-salita-e-discesa, porte-cmos-complesse, dimensionamento-porte-complesse
- entità create (1): full-adder
- esercizi creati (2): ritardo-switch-level (casi pp.16-20), sintesi-dimensionamento-porte-cmos (casi pp.24-28, 31-34)
- pagine Lez003 aggiornate con rimandi: alpha-power-law, pmos, transistore-mos, conduzione-sottosoglia, caratteristiche-modelli-mos (domanda aperta sui ritardi)
- figure: 25 pagine estratte in raw/assets/lez004-cmos-pN-*.png (a 110 dpi con PyMuPDF), incorporate e descritte; pp.6/19/25/30 ripetono figure già estratte
- grafici: 3 SVG in output/grafici/ (genera_grafici_cmos.py, riusa genera_grafici_mos.py)
- derivazioni espanse: t_pLH a corrente costante, soluzione RC e ln2, R = VDD/(1.4 Isat), R ∝ L/W, simmetria (W/L)_P ≈ 2(W/L)_N, C_go = 3 C_G,N, esempi numerici pp.16-20, FO4 e indipendenza da Wo, t_RISE = RC ln9, regole AOI via De Morgan, cammino peggiore R/n, C_out e S del full-adder, semplificazione e autodualità delle celle
- refusi segnalati: p.12 (W/L)_P ≈ 2(W/L)_P → _N; p.20 C_L1 = 5.08 fF (non 5.05) → t_p1 = 24.9 ps; note su log(2) = ln2 (p.9) e V_T → V_TN (p.10)
- lezioni.md: Lezione 4 con percorso di lettura (15 passi) + 36 argomenti in ordine di PDF
- revisione di copertura totale: tutte le 36 pagine citate, nessun link rotto, nessuna pagina orfana

## [2026-09-28] ingest | Electrical & logical effort (Lez005-effort.pdf + lezione5_appunti_a_mano.pdf) | pagine coperte: slide 1-40, appunti 1-2
- fonti: [[electrical-logical-effort]] (slide), [[appunti-lezione-5]] (appunti a mano, formato: appunti); informazioni unite nelle stesse pagine concetto con link a entrambi i PDF
- concetti creati (6): electrical-effort, logical-effort, ritardo-su-un-cammino, effort-complessivo, dimensionamento-ottimo, cammini-con-diramazioni
- entità create (1): addizionatore-ripple-carry; aggiornata full-adder (logical effort delle celle, percorso critico)
- esercizi creati (1): logical-effort-cammini (10 casi: esempi pp.9-10, cammino p.15, ottimo pp.16-26, catena e cammino da intercorso degli appunti, porta ABC+DE, ripple-carry, fili, reconvergent fanout)
- pagine Lez004 aggiornate con rimandi: fo4, modello-switch-level, capacita-di-carico, dimensionamento-dei-dispositivi, dimensionamento-porte-complesse, porte-cmos-complesse, tempi-di-salita-e-discesa, ritardo-di-propagazione
- figure: 32 pagine di slide in raw/assets/lez005-effort-pN-*.png, 10 ritagli degli appunti in raw/assets/lez005-appunti-pN-*.png
- schemi a transistori (🧩): output/grafici/genera_schemi_porte.py → 10 SVG (INV, NAND2, NAND3, NOR2, NOR3, 1x vs 3x, ABC+DE, fattorizzazione di A, cella carry, cella sum) con larghezze e calcolo di g
- grafici (🧩): output/grafici/genera_grafici_effort.py → tp/tp0 vs h (pendenza g), ripple-carry r+2/r, effort per stadio in 4 casi
- verifiche numeriche (scipy): FO4/4, 1.93, X=(1.16,1.34,2.59), fminsearch con fili (2.117, 2.682, 3.662; 10.53), reconvergent (16.455), sqrt2
- derivazioni espanse: tp = h tp0, Cgo = 3C'ox Wo L, tp0 = FO4/4, invarianza di tp0 e g col sizing, tabella g (NANDn, NORn), g per ingresso (carry, sum, ABC+DE, fattorizzazione), H telescopico, minimo a prodotto costante (n=3 e N generale), sizing a ritroso, condizioni di ottimo con fili, ripple-carry r = sqrt2
- refusi/incongruenze: slide p.25 9.93 → 9.33; p.9-10 arrotondamento 4/3→1.3 (19.0 ps, non 18); 3Ggo → 3Cgo; appunti: NAND «2W_N = 4Wo» → 2Wo, blocco 3x tp = tp0·X/3 (non tp0·X), segno di dS/df2
- corretto difetto dell'ingest precedente: caratteri di controllo al posto di «\a» (\approx, \alpha) in index.md, lezioni.md, pmos.md
- lezioni.md: Lezione 5 (due PDF) con percorso di lettura (11 passi) + 40 argomenti delle slide + 10 argomenti degli appunti
- revisione di copertura totale: tutte le 40 slide e le 2 pagine di appunti citate, nessun link rotto, nessuna pagina orfana

## [2026-10-01] ingest | Latch e Registri (Lez006-latch-registri.pdf) | pagine coperte: 1-44 (pp.2-6 appunti a mano, pp.7-44 slide 2-39)
- fonte: [[latch-e-registri]]
- concetti creati (12): latch-e-flip-flop, bistabile-e-metastabilita, latch-statico, parametri-di-timing-flip-flop, flip-flop-master-slave, reset-sincrono-e-asincrono, caricamento-condizionale, clock-overlap, latch-sram, latch-sris, registro-sense-amplifier, latch-impulsati
- rimandi aggiunti in: invertitore-cmos, correnti-di-leakage, ritardo-su-un-cammino, porta-logica-cmos
- figure: 33 slide in raw/assets/lez006-latch-pN-*.png, 12 ritagli degli appunti in raw/assets/lez006-appunti-pN-*.png
- grafici (🧩): output/grafici/genera_grafici_latch.py → caratteristica del bistabile, budget t_q + t_logica + t_s
- derivazioni espanse: t_s = 3t_i+t_m, t_q = t_i+t_m, t_h = 0 per percorsi; t_q > t_h e registri a scorrimento; instabilità del punto metastabile; NOR per il reset asincrono; logica a rapporto del latch SRAM; finestra del latch impulsato = 3t_i; logica embedded Q = AB
- refusi: slide 27 «Q = 0» → Q̄ = 0; slide 38 «I questa»; appunti «single face» → single-phase
- lezioni.md: Lezione 6 con percorso di lettura (13 passi) + 44 argomenti

## [2026-10-01] correzione | latch dinamico degli appunti Lez006 p.3
- il circuito intitolato «porta NMOS» è una porta di trasmissione (NMOS + PMOS in parallelo, CK/CK̄) con capacità sul nodo Q: corretti latch-statico, latch-e-registri, correnti-di-leakage; aggiunta nota 📚 sul perché servono due transistori (livelli pieni) e sul confronto con la cella DRAM 1T1C

## [2026-10-02] ingest | Introduzione al corso (Lez001-introduzione.pdf) e Tecniche di progetto dei sistemi VLSI (Lez002-TecnicheDiProgetto.pdf) | pagine coperte: 1-63 e 1-63
- fonti: [[introduzione-al-corso]], [[tecniche-di-progetto-vlsi]]
- concetti creati (17): sistemi-vlsi, storia-e-legge-di-moore, costi-dei-circuiti-integrati, resa-di-fabbricazione, fabbricazione-cmos, tecniche-di-implementazione, system-on-chip-e-ip, idm-fabless-e-fonderie, livelli-di-astrazione, flussi-top-down-bottom-up, progettazione-gerarchica, flusso-di-progetto-semicustom, wireload-model, floorplanning, piazzamento-celle-standard, channel-routing-left-edge, maze-routing
- entità create (5): fpga, asic-full-custom, celle-standard, structured-asic, intel-4004
- esercizi (1): routing-left-edge-e-maze (esempio delle slide passo per passo, verificato con script: 5 tracce = densità del canale)
- overview: docente (prof. Nicola Petra), testi (Weste-Harris, Rabaey), esame orale + elaborato delle esercitazioni, temi principali
- fabbricazione-cmos: spiegazione del processo di fabbricazione dei MOSFET su richiesta (📚 Weste-Harris, Rabaey) + schema in 8 fasi (output/grafici/genera_fabbricazione_cmos.py)
- grafici: genera_grafici_intro.py (resa vs area, costo di processo vs area, costo per chip vs volume)
- figure: 24 slide Lez001 (lez001-intro-pN-*), 40 slide Lez002 (lez002-progetto-pN-*)
- derivazioni: C1 = CF/N + CV, Cprocesso = Cwafer/(nC YW) → Cwafer (A/AW) e^{AD}, Y = e^{-AD} (Poisson), N* di pareggio, scaling densità ∝ s², tabella wireload ≈ lineare nel fan-out, tabella NAND3 ↔ 0.69RC e tempi di salita, left-edge e dogleg, Lee
- refusi: Lez001 p.63 «costi ricorrenti» → non ricorrenti; p.33 «provi»; Lez002 p.54 «ad N.» → N1; p.30 «definsce»
- lezioni.md: Lezione 1 (16 passi) e Lezione 2 (13 passi) + 126 argomenti; rimandi aggiunti in 8 pagine esistenti
- revisione di copertura totale: tutte le 126 pagine citate, nessun link rotto, nessuna pagina orfana

## [2026-10-03] esempi | Lez002 — esempio guidato «dal codice al chip» e animazione
- nuova pagina [[esempio-guidato-dal-codice-al-chip]] (🧩): il riporto registrato $y \leftarrow ab+ac+bc$ in 10 fasi (specifiche → tape-out), con il codice C, il Verilog RTL e la netlist; un glossario cella / porta / istanza / gate del MOS / pin / net / fan-out; lo stesso circuito con FPGA, structured ASIC, celle standard e full-custom; i ritorni bottom-up e la gerarchia sull'esempio
- derivazioni: forma NAND-NAND del riporto (De Morgan, 18 MOS contro 12 della porta complessa Lez004 p.32); lettura della tabella wireload (net a: FO 2 → 0.95; n1, d: FO 1 → 0.65); ritardo di U4 con la tabella NAND3 di p.34 (0.274 → 0.611 ns con valori ipotetici, 0.358 ns con NAND3_X2)
- riquadri «🧩 esempio concreto» in 12 pagine: livelli-di-astrazione, celle-standard, flusso-di-progetto-semicustom, wireload-model, floorplanning, piazzamento-celle-standard, progettazione-gerarchica, flussi-top-down-bottom-up, tecniche-di-implementazione, fpga (LUT 📚 Weste-Harris), structured-asic, asic-full-custom
- animazione interattiva [Dal codice al chip](https://claude.ai/artifact/Wgj4KiCZDbdPXnM6tgCZjo) (10 fasi + 4 approcci + glossario), copia locale `output/animazione-dal-codice-al-chip.html`; aggiunta la dichiarazione di charset alla copia locale `output/animazione-fabbricazione-cmos.html`
- lezioni.md: Lezione 2, passo 14 del percorso di lettura

## [2026-10-03] figure | Lez002 — figure di celle, porte, RTL, netlist e back-end
- script `output/grafici/genera_figure_progetto.py` (SVG, nessuna dipendenza), 10 figure 🧩 `figura-progetto-*.svg`: livelli di astrazione sul riporto, porte logiche, cella NAND2 X1/X2 (layout schematico con n-well, diffusioni, poly, metal, pin; versione 2x a dita), cella vs istanze, RTL (Verilog + blocchi + forme d'onda), schema a porte + netlist, floorplan, placement + routing (metal3/metal4), chiusura del timing (0.274 / 0.611 / 0.358 ns scomposti in t0, kC·C, kT·T), quattro tecniche
- inserite con didascalia in [[esempio-guidato-dal-codice-al-chip]] (insieme alle figure vere delle slide: NAND3 ST p.34, layout dell'invertitore Lez001 p.31, microcontrollore RTL p.7, routing p.40, FPGA Virtex Lez001 p.41, Intel 4004 Lez001 p.55) e in livelli-di-astrazione, celle-standard, flusso-di-progetto-semicustom, floorplanning, piazzamento-celle-standard, tecniche-di-implementazione

## [2026-10-05] chiarimento | canale di routing vs canale del MOSFET
- [[channel-routing-left-edge]]: riquadro ⚠️ sul doppio significato di «canale» e figura 🧩 `figura-progetto-due-canali.svg` (sezione del MOSFET con il canale sotto il gate; vista dall'alto di un canale di routing fra due righe di celle, con tracce, pin e fili)
- script: `fig_canali()` in `output/grafici/genera_figure_progetto.py`

## [2026-10-05] chiarimento | intervalli nel left-edge
- [[routing-left-edge-e-maze]] § Passo 0: spiegazione semplice di intervallo, sovrapposizione e densità; figura 🧩 `figura-progetto-intervalli-left-edge.svg` (canale con l'intervallo di N4, barre degli intervalli con la colonna 3 a densità 5, assegnazione alle 5 tracce)
- [[channel-routing-left-edge]]: rimando alla spiegazione

## [2026-10-06] ingest | Verilog — parte 1 (Lez007_Verilog01.pdf) | pagine coperte: 1-59
- fonte: [[verilog-parte-1]]
- entità create (2): [[verilog]] (linguaggio), [[eda-playground]] (strumento)
- concetti creati (5): [[struttura-progetto-verilog]], [[modulo-verilog]], [[tipi-di-dato-verilog]], [[module-items-verilog]], [[numeri-e-operatori-verilog]]
- esercizi (1): [[verilog-modulo-e-testbench]] (dichiarazioni del blocco aritmetico, demo LU + testbench dalla foto di p.59 con i due errori, -8'h1a, stringa)
- appunti a mano (pp. 2, 13 e annotazioni su 16 slide) riportati come ✍️ «da verificare»; incongruenze segnalate: «5 tipi di container» vs 3 nelle slide; «i parametri non modificano l'architettura» vs pipeline/uso selettivo (p.19); nota poco leggibile a p.40
- derivazioni: -8'h1a = 1110_0110 = E6 (complemento a 2) e caso unsized; bit di una stringa (4·8 = 32, 0x61626364); larghezza di T = A*B (perdita dei 16 bit alti); part-select +: / -:; esempi di operatori e shift aritmetico (-106 >>> 2 = -27)
- refusi: p.46 manca Z nella lista delle porte; pp. 56–57 lista (A,Y) ma uscita Z; p.3 «systemVerilog»
- figure: 16 asset `lez007-verilog-pN-*`, 4 figure 🧩 (`genera_figure_verilog.py`)
- collegamenti: livelli-di-astrazione, progettazione-gerarchica (il blocco Aritm è l'esempio delle slide), flusso-di-progetto-semicustom, esempio-guidato-dal-codice-al-chip
- lezioni.md: Lezione 7 (8 passi) + 59 argomenti; overview: tema 7, area Verilog, filo logico
- revisione di copertura totale: tutte le 59 pagine citate

## [2026-10-07] verifica | numero di container in Verilog/SystemVerilog
- appunto ✍️ di Lez007 p.8 «5 tipi di container» confrontato con lo standard: SystemVerilog (IEEE 1800-2009 e successivi) ha 7 design element (module, program, interface, checker, package, primitive, config); Verilog (IEEE 1364) ne ha 3 (module, primitive, config); le slide ne nominano 3
- aggiornati [[struttura-progetto-verilog]] (riquadro ⚠️ con fonti 📚) e [[verilog-parte-1]] (domande aperte)
- appunto ingrandito: il numero è davvero «5». Ipotesi più probabile: i 5 container non-interfaccia della figura di p.8 (module 1–4, program 1) contati come tipi. Aggiornati [[struttura-progetto-verilog]], [[verilog-parte-1]] e lezioni.md (Lezione 7, argomento 8)
- nuova ipotesi, la più probabile (suggerita dallo studente): il «5» sono i **5 tipi di module item** della tabella di p.40, trascritti sulla slide dei container. Aggiornati [[struttura-progetto-verilog]], [[module-items-verilog]], [[verilog-parte-1]], lezioni.md

## [2026-10-07] chiarimento | descrizione procedurale (Lez007 p.40)
- [[module-items-verilog]]: il ❓ sull'appunto «viola il funzionamento combinatorio» diventa un riquadro ⚠️. Il modello di scrittura è sequenziale, ma la descrizione procedurale serve anche per la logica combinatoria (p.43), non solo per i registri
- 4 esempi 🧩/📚: mux con `always @(*)`, flip-flop con `always @(posedge clk)`, latch non voluto (manca l'else), testbench non sintetizzabile (`initial`, `#ritardi`, `$display`, `forever`)

## [2026-10-07] esempi | codice Verilog per ogni definizione (Lez007)
- [[numeri-e-operatori-verilog]]: esempi di numeri in tutte le basi, operatori aritmetici e relazionali, righe aggiunte alla tabella (bit-select, +:, ~&, ~|, ~^, XNOR, ||, !=, !==, replica + concatenazione), moduli di bit-select/part-select delle slide
- [[struttura-progetto-verilog]]: i tre container, direttive (`timescale, `define, `include), gerarchia su tre file con testbench, inclusioni annidate (sbagliato / corretto)
- [[modulo-verilog]]: parametri (dichiarazione, override con #(), stile 2001, propagazione nella gerarchia), task nel testbench, commenti e formato libero, case sensitivity, dichiarazione implicita con `default_nettype none
- [[tipi-di-dato-verilog]]: i 4 valori, variabile vs net (con gli errori tipici), tipi della tabella, campi della dichiarazione (signed vs unsigned: 1111 = 15 o -1), nomi validi/non validi, array (memoria)
- [[module-items-verilog]]: un esempio per ognuno dei 5 item, collegamento per posizione e per nome, ripple-carry a 4 bit con 4 istanze di full-adder
- [[verilog]]: lo stesso mux in Verilog + estensioni SystemVerilog (class, typedef enum)
- tutti marcati 🧩 (esempi miei) e 📚 (sintassi IEEE 1364/1800, che le slide non mostrano)

## [2026-10-07] fix | barre «\|» visibili nel codice dentro le tabelle
- in Obsidian `\|` dentro un frammento di codice in una tabella mostra la barra rovesciata: 10 frammenti convertiti in `<code>` con `&#124;` (si vede «|», «||»)
- pagine: [[numeri-e-operatori-verilog]] (OR, OR logico, riduzione OR/NOR), [[esempio-guidato-dal-codice-al-chip]] (riga RTL)

## [2026-10-07] esempi | tabella degli operatori Verilog con colonna di esempi
- [[numeri-e-operatori-verilog]]: nella tabella degli operatori la colonna «Fonte» diventa «Esempio» (esempi numerici con A = 4'b1011, B = 4'b0110); il link alla slide è accanto a ogni categoria
- sezione «Logici, di riduzione, bitwise» riscritta: vettori come booleani (falso = 0000), operatori di riduzione con usi (flag zero, contatore, parità), riduzione vs bitwise (1 porta a N ingressi vs N porte a 2), logico vs bitwise, precedenza

## [2026-10-07] esempi | colonna di esempi nelle tabelle delle pagine Verilog
- [[modulo-verilog]] (parti del modulo), [[tipi-di-dato-verilog]] (variabili/net, tabella dei tipi, campi della dichiarazione), [[module-items-verilog]] (5 item), [[struttura-progetto-verilog]] (container), [[numeri-e-operatori-verilog]] (riduzione): la colonna «Fonte» diventa «Esempio» con valori numerici; il link alla slide resta nella prima colonna

## [2026-10-07] ingest | Verilog — parte 2 (Lez007_Verilog02.pdf) | pagine coperte: 1-40
- fonte: [[verilog-parte-2]] (in lezioni.md è la Lezione 8)
- concetti creati (5): [[direttive-di-compilazione-verilog]], [[descrizione-procedurale-verilog]], [[assegnamento-bloccante-e-non-bloccante]], [[modello-di-esecuzione-verilog]], [[system-task-verilog]]
- aggiornati: [[module-items-verilog]] (regole dell'istanza, posizionale vs per nome; esempi procedurali con <= come da p.40), [[struttura-progetto-verilog]], [[modulo-verilog]], [[tipi-di-dato-verilog]], [[verilog]], [[eda-playground]] (simulatore Xcelium)
- esercizi (1): [[verilog-simulazione-e-assegnamenti]] (7 casi)
- tabelle con colonna di esempi e link alla slide nella prima colonna, come nelle pagine della parte 1
- derivazioni: arrotondamento di #10.1234 con `timescale 1ns/1ps (10.123 ns, fine a 40123 ps), regola dei fronti, registro a scorrimento con = e <= (tabella dei fronti), traccia delle code per <=, output di p.39 passo per passo, race di p.40, conversioni dei formati %h/%o/%b
- incongruenza segnalata: p.19 usa = per un circuito combinatorio, p.40 chiede <= per ogni circuito
- refusi: «treaded» (p.17), «mantains» (p.29), Z assente dalla lista delle porte (pp. 4–5)
- figure: 28 asset `lez007b-verilog-pN-*`, 3 figure 🧩 (`genera_figure_verilog2.py`)
- lezioni.md: Lezione 8 (7 passi) + 40 argomenti; overview: tema 7 ampliato, area Verilog, filo logico
- revisione di copertura totale: tutte le 40 pagine citate

## [2026-10-08] esercizio | il neurone mostrato a fine lezione (Lezione 8)
- nuova pagina [[verilog-datapath-larghezza-dei-bit]]: codice del docente trascritto (con i refusi ck/clk, arts/arst, C1/C2 senza driver), spiegazione riga per riga, crescita dei bit 8 → 16 → 17 → 10 con le derivazioni, lettura in virgola fissa Q1.7 → Q2.14 → Q3.14 → Q3.7, esempio numerico bit per bit e caso peggiore (+2.0 = 256 non sta in 8 bit), versione corretta
- schermata salvata in `raw/assets/lez007b-verilog-neurone-codice-prof.png`; figura 🧩 `figura-verilog2-neurone-bit.svg` (fig_neurone in genera_figure_verilog2.py)
- collegamenti: lezioni.md (Lezione 8, passo 8), index, [[verilog-parte-2]], [[numeri-e-operatori-verilog]]

## [2026-10-08] ingest | Verilog — parte 3 (Lez007_Verilog03.pdf) | pagine coperte: 1-66
- fonte: [[verilog-parte-3]] (in lezioni.md è la Lezione 9)
- concetti creati (6): [[controllo-di-flusso-verilog]], [[task-e-funzioni-verilog]], [[fork-join-e-blocchi-verilog]], [[funzioni-di-sistema-verilog]], [[file-in-verilog]], [[array-e-memorie-verilog]]
- esercizi (2): [[verilog-case-e-circuiti-combinatori]] (5 casi), [[verilog-testbench-task-e-file]] (7 casi)
- aggiornati: [[reset-sincrono-e-asincrono]] (modello Verilog del registro), [[descrizione-procedurale-verilog]], [[system-task-verilog]], [[tipi-di-dato-verilog]], [[modulo-verilog]], [[verilog]]
- appunti a mano pp. 7 e 10 (default che evita le memorie; la ROM in stile decoder «non è una memoria»)
- derivazioni e verifiche: tabella del decoder (default 7…15), case con memoria passo per passo, priority encoder con case(1'b1) e casez, output del task (input letti all'inizio), factorial(4) = 24, fork-join (1 ns, 2 ns, uscita a 2 ns), intervalli di $random e {$random}, $clog2, bit dei descrittori multicanale, $fscanf, mappa della memoria dopo $readmemh (@10 = 16, finish_addr)
- incongruenze: p.43 «MSB dell'fd sempre 0» contro gli fd predefiniti con MSB = 1 (📚 IEEE 1364: bit 31 = 1); p.11 «output [1:0] reg Y»; p.56 «$sscanf» → $fscanf; default del priority encoder che non assegna ctrl
- tabelle con colonna di esempi e link alla slide nella prima colonna
- figure: 43 asset `lez007c-verilog-pN-*`, 4 figure 🧩 (`genera_figure_verilog3.py`)
- revisione di copertura totale: tutte le 66 pagine citate

## [2026-10-08] revisione | pagine Verilog (Lezioni 7–9) in forma compatta; lezioni.md solo percorsi di lettura
- riscritte 26 pagine (concetti, entità, esercizi, fonti) delle Lezioni 7, 8, 9: solo il contenuto del PDF, niente ripetizioni, un riferimento 📄 per sezione; codice delle slide, figure chiave e incongruenze mantenuti
- parole: Lezione 7 ≈ 14,8k → 3,9k; Lezione 8 ≈ 9,8k → 3,4k; Lezione 9 ≈ 11,8k → 4,1k (lettura ≈ 1 h a lezione)
- [[lezioni]]: tolte tutte le sezioni «Argomenti in ordine di PDF», restano i percorsi di lettura

## [2026-10-10] ristrutturazione | un file per PDF in wiki/lezioni/
- su richiesta: ogni PDF di `raw/` ha un unico file in `wiki/lezioni/` (10 file); concetti spiegati in dettaglio, senza digressioni esterne; riferimenti alle pagine solo nei titoli di sezione
- eliminate le cartelle `concetti/`, `entità/`, `esercizi/`, `fonti/`; riscritti `index.md`, `lezioni.md`, `overview.md`

## [2026-10-16] revisione | Lez007_Verilog03 confrontata pagina per pagina con il PDF
- aggiunti i codici completi delle slide (registro, decoder, case con memoria, testbench con case, priority encoder, task my_task, funzioni, fork-join, blocchi annidati, disable di un task, file multicanale, $fscanf, esempio con commenti e $fgets/$sscanf, $readmemh) e i dettagli mancanti (dichiarazione di task e funzioni, tabella multicanale, formato di $fscanf, $fgets, $fseek, $ferror, indici degli array)

## [2026-10-16] figura | animazione fork-join contro begin-end (Lez007_Verilog03 p.29)

## [2026-10-17] ingest | Lez007_Verilog04 (Verilog parte 4) | pagine coperte: 1-29
- nuovo file [[lez007-verilog-04]] (Lezione 10): assign-deassign, force-release, ritardi (#delay, intra-assignment, net e assign), descrizioni riconfigurabili, `define/`ifdef, parametri e localparam, generate (loop con genvar: ripple-carry parametrico; if/case generate)
- appunti a mano pp. 3, 5, 6, 16, 17 e p.29 (esercizio: AND di N bit ad albero con loop generate, soluzione 🧩)
- segnalati: `reg m` con `assign` (p.11), `myNand` che calcola uno XOR (p.13)
- 17 figure `raw/assets/lez007d-verilog-pN-*.png`

## [2026-10-17] esempio | if-generate (registro con reset sincrono o asincrono) in [[lez007-verilog-04]]

## [2026-10-18] revisione | numeri casuali in [[lez007-verilog-03]]: riscritta la sezione; aggiunta la troncatura alla dimensione della variabile

## [2026-10-19] ingest | Lez007_Verilog05 (FSM) | pagine coperte: 1-38
- nuovo file [[lez007-verilog-05]] (Lezione 11): definizione di FSM, Moore e Mealy, grafo e tabella, F e G, problema della Mealy e uscite sincrone, codifiche (binaria, one-hot, zero-one-hot, Gray, output), FSM in Verilog a 3 e 2 blocchi, esempio Moore e Mealy del riconoscitore di sequenza (codice trascritto dalle immagini), ingressi vettoriali, tolleranza ai guasti
- appunti a mano pp. 3, 9, 38 e annotazioni sulle slide; p.38: esercizio sulla FSM di controllo di una catena GAIN–AMP–NR («da fare per domani»)
- segnalati: transizioni con 0 di S3 e S4 nella Mealy diverse dalle specifiche dell'esempio 1 (p.29); `case {…}` senza parentesi e nomi con spazi (pp. 35, 37)
- 14 figure `raw/assets/lez007e-verilog-*`

## [2026-10-19] correzione | [[lez007-verilog-05]] p.12: la Mealy è sequenziale; chiarito l'appunto «macchina combinatoria»

## [2026-11-01] esame | ripasso porte logiche, ritardi, effort, latch e flip-flop, interconnessioni e disturbi
- nuovo file [[ripasso-porte-ritardi-memorie-interconnessioni]] in `esame/`: ritardo di propagazione (corrente costante, switch-level, FO4, temperatura, tempi di salita), porte complesse, electrical e logical effort (G, H, F, ottimo, ripple-carry, diramazioni), latch e flip-flop (timing, reset, enable, overlap, SRAM, SRIS, sense-amplifier), interconnessioni (capacità, resistenza, Elmore, linea distribuita, τeq, esempi, ripetitori, scaling), disturbi (crosstalk flottante e pilotato, schermatura, staggered repeaters, crosstalk e ritardi, clock, glitch), formulario e domande
- fonti: Lez003, Lez004, Lez005 (+ appunti), Lez006, Lez008-interconnessioni (non ancora ingerita nel wiki), Lez002; appunti a mano Lezione4.pdf e Appunti Architetture Digitali e Testabilità (✍️)
- 33 figure `raw/assets/lez008-interconnessioni-pN-*.png` estratte da Lez008-interconnessioni.pdf

## [2026-11-01] esame | ripasso riscritto: porte logiche, ritardi, effort, latch e flip-flop, interconnessioni e disturbi
- [[ripasso-porte-ritardi-memorie-interconnessioni]] ricreato da capo dai PDF di `raw/` (il file era stato eliminato dalla cartella `esame/`)
- 27 sezioni: porta CMOS, α-power e capacità di gate, ritardo a corrente costante, switch-level, carico, esempio numerico e FO4, porte complesse; electrical e logical effort, full-adder, cammino, dimensionamento ottimo, ripple-carry, diramazioni e reconvergent fanout; latch, metastabilità, master-slave, setup/hold/clock-to-q, reset, enable, overlap, registri avanzati; parassiti dei fili, Elmore, linea distribuita, τeq, esempi 1–3, ripetitori, crosstalk (flottante, pilotato, schermatura, staggered repeaters, effetto sui ritardi), scaling; potenza statica e dinamica, temperatura, glitch; formulario e domande
- argomenti aggiunti a contorno: α-power, capacità di gate, temperatura e I_OFF, full-adder e ripple-carry, metastabilità, clock skew, wireload model e sintesi fisica, potenza dinamica e glitch
- fonti: Lez002, Lez003, Lez004, Lez005 (+ appunti), Lez006 (+ appunti), Lez008 (+ annotazioni), Lezione4.pdf, Appunti Architetture Digitali e Testabilità (✍️); nessun contenuto su Verilog

## [2026-11-02] esame | [[formulario-lez003-mos]]: formulario della Lezione 3 (MOS) per il ripasso

## [2026-11-03] output | nuove generazioni di MOS | output/nuove-generazioni-mos.html — pagina illustrata di Lez003 pp. 48-57 (strained silicon, UTB SOI, FinFET, nanosheet, cronologia)

## [2026-11-03] fix | ripasso interconnessioni | corretta la capacità di bordo C2: proporzionale (non uguale) a pH, C'' = kH (Lez008 p.11)

## [2026-11-03] ingest | Lez009-clock (Lezione 13) | pagine coperte: 1-43
- nuovo file [[lez009-clock]]: clock skew e le tre componenti (sistematica, casuale, di drift), strategie di distribuzione, albero ad hoc con buffer distribuiti dal place & route, criterio di sizing (skew massimo), esempio numerico dello skew di un albero (73 ps, 80.1 ps, 7.1 ps; con 13X: -0.7 ps), skew dovuto alle interconnessioni (derivazione di Δ, esempio 32 ps → 0.2 ps allargando la linea), griglia (esempi con un driver e con due driver, svantaggi), albero ad H, albero binario e dorsale (Pentium III e 4), distribuzioni ibride dorsale + griglia, tabella dei processori Alpha
- appunti a mano: p.8 (pagina vuota), p.10 (chip con PLL), annotazioni sulle pp. 2, 7, 11, 22, 25, 26, 29, 31 (✍️, alcune poco leggibili)
- segnalato: a p.21 la slide scrive «Δ = tB + tA» ma il calcolo è la differenza Tb − Ta
- 34 figure `raw/assets/lez009-clock-*`

## [2026-11-03] ingest | Lez010-timing (Lezione 14) | pagine coperte: 1-44
- nuovo file [[lez010-timing]]: parametri di timing del flip-flop, FSM e architettura pipelined, vincoli di setup e di hold (con la derivazione), pipelining (T e T_pipe, latenza) e l'esempio dell'addizionatore carry ripple, non idealità del clock (skew e jitter, cause), skew positivo e negativo, effetto dello skew sui due vincoli (t_q → t_q − Δ), effetto del jitter, vincoli con skew e jitter
- annotazioni a mano sulle pp. 6, 7, 8, 10, 12, 16, 19, 28, 30 (✍️)
- 27 figure `raw/assets/lez010-timing-*`
- lezione 12 (Lez008-interconnessioni) ancora da ingerire: nella tabella di [[lezioni]] è segnata come tale

## [2026-11-05] esame | Prima prova intercorso (esercitazione 05/11/2026) | appunti manoscritti pp. 1-2
- nuovo file [[prima-prova-intercorso]]: i cinque esercizi spiegati uno ad uno (porta complessa OAI22 e logical effort; ritardo di un cammino con fili e percorsi multipli; rete di interconnessioni ramificata con Elmore; dimensionamento ottimo con tre varianti; convenienza dei ripetitori) e la tabella delle tipologie A-E
- punti ❓ elencati in fondo alla pagina: unità di L e W, valore di c_unit (10 fF di C1 non torna), t_p0, significato di R_inv,driver, risposta alla domanda su C3
- 5 ritagli degli appunti in `raw/assets/prova-intercorso-*`

## [2026-11-06] esame | Pseudoesercizi sul modello della prima prova | nessuna nuova fonte
- nuovo file [[pseudoesercizi-prima-prova]]: cinque esercizi inventati (🧩), uno per tipologia A-E (OAI21/AOI21; cammino con NAND/NOR e carichi aggiuntivi; rete ramificata con Elmore e domanda inversa su L2; dimensionamento ottimo con cella bloccata, buffer e percorso multiplo; ripetitori con diramazione), con tracce e soluzioni passo-passo
- controlli incrociati nelle soluzioni: errore di trascurare R1 (3.5 %) coerente con il rapporto 4 %; soglia L* dei ripetitori coerente con le risposte ai punti 2 e 3
- chiarito che il ripasso [[ripasso-porte-ritardi-memorie-interconnessioni]] cita per Lez008 i numeri di slide stampati, 3 in meno del contatore PDF (Elmore: slide 25 = PDF p.28)

## [2026-11-06] esame | Versione HTML degli pseudoesercizi | nessuna nuova fonte
- nuovo file `output/pseudoesercizi-prima-prova.html` (autonomo, formule con KaTeX da CDN): tracce e soluzioni degli stessi cinque esercizi, soluzioni apribili e pulsante «Apri tutte», modo chiaro/scuro
- 11 figure SVG 🧩: schemi a transistor di OAI21 e AOI21 con le larghezze, cammino dell'Es. 2 con i punti 3 e 4 tratteggiati, grafico a barre dei ritardi per stadio, rete ramificata dell'Es. 3 e circuito a π con i valori, grafico di t_p,A in funzione di L2 (vincolo a 70 ps), catene dell'Es. 4 (caso libero e FA2 bloccato), filo con ripetitori dell'Es. 5 e grafico di ½·R_T·C_T in funzione di L con le due soglie (141 e 206 µm)
- script generatore: `output/grafici/genera_pseudoesercizi_prima_prova.py`

## [2026-11-07] esame | Correzione punto 3 (filo + buffer) degli pseudoesercizi | nessuna nuova fonte
- il buffer è una catena di due inverter (Lez009 p.11): nella Soluzione 4, punto 3, i due inverter contano come stadi con g = 1 del secondo tratto (n2 = 3, G2 = 2, H2 = C_L / C_in,a); prima il buffer era trattato come un blocco unico
- chiarito il legame fra i due tratti (C_in,a, ingresso del buffer) e il ritardo del filo con Elmore; esempio numerico 🧩 con C_in,a = 12 C_go (T2 = 14.4 ps)
- rigenerato `output/pseudoesercizi-prima-prova.html` dallo script

## [2026-11-07] output | Pagina HTML interattiva sul registro sense-amplifier | pagine coperte: Lez006 pp. 39–42, appunti p.6
- `output/registro-sense-amplifier.html`: schema con i due stadi evidenziati (sense-amplifier e latch SR a NAND), simulatore con clk e D (transistor accesi/spenti, valori dei fili, percorso di scarica) e diagramma temporale che si costruisce con gli eventi
- spiegati precarica, valutazione, blocco, tabella del latch SR e perché è un registro edge-triggered pur non essendo due latch in cascata
- 🧩 marcati: collegamenti incrociati dei PMOS interni, lettura dell'elemento con Vdd fra i nodi interni, stato S̄ = R̄ = 0 mai prodotto, motivo plausibile del setup piccolo

## [2026-11-08] esame | Pseudoesercizi della prima prova, serie 2 | nessuna nuova fonte
- nuovo file [[pseudoesercizi-prima-prova-2]]: cinque esercizi inventati (🧩) uno per tipologia A–E, con tracce e soluzioni passo-passo; Es. 2 e 3 riusano le porte dell'Es. 1 come nella prova
- novità: AOI21, porta a 3 NMOS in serie, variabile ripetuta (forma espansa $g_B=4$ contro fattorizzata $g_B=4/3$, effetto sul ritardo del cammino), Elmore a due uscite con domanda inversa su $L_3$ (≈273 µm), capacità di filo nel dimensionamento ottimo con minimizzazione numerica e domanda inversa su $C_L$, ripetitori con $K^*$ non intero (tabella $\tau(K)$) e soglia con diramazione
- tutti i risultati numerici ricalcolati con uno script

## [2026-11-08] esame | Versione HTML della serie 2 degli pseudoesercizi | nessuna nuova fonte
- nuovo file `output/pseudoesercizi-prima-prova-2.html` (autonomo, formule con KaTeX da CDN): tracce e soluzioni di [[pseudoesercizi-prima-prova-2]], 15 figure SVG (schemi a transistor di y1, y2, y3 espansa e fattorizzata, cammino, barre dei ritardi, rete e π, grafico di L₃, catene di taglie, τ(K), soglia dei ripetitori), soluzioni apribili e pulsante «Apri tutte»
- script generatore: `output/grafici/genera_pseudoesercizi_prima_prova_2.py` (legge il .md e riusa le primitive della serie 1)

## [2026-11-08] correzione | Ripetitori con diramazione in fondo alla linea | nessuna nuova fonte
- errore trovato in [[pseudoesercizi-prima-prova-2]] (Es. 5), [[pseudoesercizi-prima-prova]] (Es. 5) e [[prima-prova-intercorso]] (Es. 5): la capacità della diramazione $C_b$ era sommata a $C_L$ nel criterio $\tfrac12R_TC_T>2R_{DR}C_L$, cioè su ogni ripetitore, con la conclusione «non conviene più»
- corretto: $C_b$ sta solo in fondo, $\tau(K)=R_{DR}C_T+R_TC_L+K\,R_{DR}C_L+\tfrac{R_TC_T}{2K}+R_{DR}C_b+\tfrac{R_TC_b}{K}$; il ritardo aumenta ma il ripetitore conviene di più, e la soglia $L^*$ scende (serie 2: da 179 a 153 µm; serie 1: da 141 a 131 µm); verificato con Elmore stadio per stadio
- grafici della soglia sostituiti con il guadagno $\tau(1)-\tau(2)$ in funzione di $L$; HTML di entrambe le serie rigenerati

## [2026-11-09] esame | Serie 3 degli pseudoesercizi della prima prova | nessuna nuova fonte
- nuovo file [[pseudoesercizi-prima-prova-3]]: cinque esercizi (A–E) con tracce e soluzioni complete più una domanda di teoria sul registro sense-amplifier ([[Lez006-latch-registri.pdf#page=39]]–[[Lez006-latch-registri.pdf#page=42]])
- novità: rapporto $I_{sat,n}/I_{sat,p}=3$ con dimostrazione del PMOS $3W_o$; resistenze trascurate solo in parte con calcolo dell'errore; quattro stadi con invertitore bloccato, filo e ramo extra; domanda inversa con taglie riottimizzate o fisse; ripetitori con fasce di $L$, due strati e $\tau$ in forma chiusa
- tutti i risultati numerici ricalcolati con uno script

## [2026-11-09] esame | Versione HTML della serie 3 degli pseudoesercizi | nessuna nuova fonte
- nuovo file `output/pseudoesercizi-prima-prova-3.html` (autonomo, formule con KaTeX da CDN): tracce e soluzioni di [[pseudoesercizi-prima-prova-3]], 17 figure SVG (schemi a transistor di y1, y2, y3 espansa e fattorizzata con PMOS $3W_o$, cammino, barre dei ritardi, rete e π, grafico di $L_2$, catene di taglie, $\tau(K)$, fasce di $L$ per i ripetitori, registro sense-amplifier a due stadi e diagramma temporale), soluzioni apribili e pulsante «Apri tutte»
- script generatore: `output/grafici/genera_pseudoesercizi_prima_prova_3.py` (legge il .md e riusa le primitive delle serie 1 e 2)
- regola da ora in poi: ogni serie di esercizi esce sempre con md e HTML con figure

## [2026-11-10] correzione | Sense-amplifier: segnali negati $\bar S$ e $\bar R$ | nessuna nuova fonte
- nelle slide Lez006 pp. 39–41 le uscite del sense-amplifier sono $\bar S$ e $\bar R$ (con la sbarra: ingressi attivi bassi del latch a NAND); le sbarre erano state perse in [[lez006-latch-registri]] §12, nel ripasso (tabella dei registri) e nell'Es. 6 di [[pseudoesercizi-prima-prova-3]] (md e HTML, figure comprese)
- la pagina interattiva `output/registro-sense-amplifier.html` aveva già le sbarre

## [2026-11-11] esame | Pseudoesercizio mix da 15 minuti (md e HTML) | nessuna nuova fonte
- nuova pagina [[pseudoesercizio-mix-15-minuti]]: un solo esercizio facile in quattro punti con tempi (3 + 5 + 4 + 3 min): porta $y=\overline{A+BC}$ con logical effort (rapporto 2), cammino inv 1× → $y$ → inv con dimensionamento ottimo ($F=64$, $f=4$, 24.84 ps contro 72.45 ps con porte minime), filo di 80 µm con Elmore e i quattro termini di $\tau_{eq}$ (trascurare $R_T$ costa l'8.1 % su $\tau$), ripetitori su 600 µm con inverter 8× ($a=24$, $K=5$, 182.3 ps contro 227.9 ps)
- HTML con 7 figure: `output/pseudoesercizio-mix-15-minuti.html`, generato da `output/grafici/genera_pseudoesercizio_mix_15_minuti.py`
- numeri ricalcolati con uno script; le citazioni di pagina seguono quelle delle serie precedenti

## [2026-11-11] esame | Esercizi brevi su tutti gli argomenti (md e HTML) | nessuna nuova fonte
- nuova pagina [[esercizi-brevi-tutti-gli-argomenti]]: sedici esercizi brevi (3–6 min) che coprono le lezioni 1–14 (costi e resa, channel routing con left-edge e dogleg, α-power, sottosoglia, FO4, logical effort, cammini, filo e ripetitori, crosstalk e scaling, latch e master-slave, `=` e `<=`, FSM Moore e Mealy con codifiche, setup/hold/skew/jitter e pipeline, skew dell'albero di clock) più un vero/falso di dodici affermazioni
- molte domande **inverse** (segnate ⇄): volume di pareggio e $C_F$ massimo, area dalla resa, densità contro vincoli verticali, $W$ e $V_{GS}$ da una corrente, $S$ e $n$ massimi per un rapporto $I_{on}/I_{off}$, carico dal ritardo, $C_L$ massimo dal ritardo target, soglie in lunghezza per i ripetitori, $y$ dallo scaling, $t_i$ e $t_m$ da $t_s$ e $t_q$, $d$ dalle uscite di un registro a scorrimento, Moore o Mealy dal diagramma, skew massimo dall'hold, taglia per skew nullo
- HTML con 22 figure: `output/esercizi-brevi-tutti-gli-argomenti.html`, generato da `output/grafici/genera_esercizi_brevi_tutti_gli_argomenti.py` (riusa primitive e convertitore delle serie precedenti, esteso con i blocchi di codice e i grafici a più curve)
- tutti i numeri ricalcolati con uno script; i dati sono inventati sul modello della prima prova; le citazioni di pagina seguono quelle delle lezioni in `wiki/lezioni/`

## [2026-11-11] esame | Serie 4 degli pseudoesercizi nel formato dell'intercorso (md e HTML) | nessuna nuova fonte
- nuova pagina [[pseudoesercizi-prima-prova-4]]: correzione di rotta rispetto a [[esercizi-brevi-tutti-gli-argomenti]] (troppo ampia e fuori formato). Qui cinque esercizi, uno per tipologia A–E di [[prima-prova-intercorso]], con porte e dati nuovi; gli Es. 2 e 3 riusano le porte dell'Es. 1
- novità: larghezze diverse nella stessa rete (OAI32), variabile ripetuta con $g_{A_3}$ da 13/3 a 5/3, dai $g$ alla funzione, ordine dei MOS per privilegiare un ingresso; taglia ottima di uno stadio; Elmore con inverse su $L_2$ (≈192 µm) e sul driver (≥10×); ottimo con NOR2 bloccata, ramo extra e filo (minimizzazione numerica), inversa su $C_L$ con taglie riottimizzate o fisse; ripetitori con soglie 155/268/379/490 µm, $R_{DR}C_L$ indipendente dalla taglia, diramazione in fondo, $L$ massimo con e senza ripetitori
- tre blocchi di teoria (Es. 6–8): porte, effort e percorsi multipli; interconnessioni, crosstalk, scaling e ripetitori; latch, master-slave, SRAM/SRIS, reset, enable, timing con skew e jitter
- HTML con 16 figure: `output/pseudoesercizi-prima-prova-4.html`, generato da `output/grafici/genera_pseudoesercizi_prima_prova_4.py`; numeri ricalcolati con uno script

## [2026-11-12] output | Circuito mostro dell'intercorso (HTML con 2 figure, senza soluzione)
- `output/circuito-mostro-intercorso.html`: porta Y = ¬[A(B+C)+DEF] a transistor (NMOS 3W_o, PMOS 6W_o) e cammino completo R1 → inv → Y → diramazione (NAND2, ramo RC) → inv 16× → filo 800 µm con ripetitori incogniti → NOR2 → R2 con skew; generato da `output/grafici/genera_circuito_mostro.py`.

## [2026-11-12] esame | Serie 5 degli pseudoesercizi, un po' più difficile (md e HTML) | nessuna nuova fonte
- nuova pagina [[pseudoesercizi-prima-prova-5]]: cinque esercizi A–E, uno per tipologia di [[prima-prova-intercorso]], più una domanda di teoria; stessa lunghezza delle serie 1–3 ma ogni esercizio con una trappola. Gli Es. 2 e 3 riusano le porte dell'Es. 1
- novità: AOI221 e OAI221 duali con $g$ diversi (8/3, 7/3 contro 7/3, 5/3), $y_3$ espansa ($g=20/3$, 16 MOS) contro fattorizzata ($g=2$, 8 MOS); cammino con minimo di $y_2$ a 3.21× e forma espansa che costa +19.3 ps sullo stadio precedente; albero di Elmore con due giunti (errori 13.5/15.9/16.8 %, trappola del criterio del 20 % con la taglia del driver); ottimo con NAND2 bloccata e filo (F=1296, f=6, 49.7 ps); ripetitori su 450 µm ($K=5$, 155.7 → 107.0 ps, soglie 126/219/310/400 µm, metallo a resistenza dimezzata ×√2)
- teoria (Es. 6): sottosoglia, $S$ e $I_{D0}/I_{OFF}$, perché il FinFET riduce $S$ (🧩 con $n=1+C_d/C_{ox}$ da fonte esterna), high-$k$ nel gate contro low-$k$ fra i fili, dipendenza dalla temperatura
- HTML con 15 figure: `output/pseudoesercizi-prima-prova-5.html`, generato da `output/grafici/genera_pseudoesercizi_prima_prova_5.py`; numeri ricalcolati con uno script; figure controllate con un controllo geometrico (il browser non disegnava la pagina)

## [2026-11-23] output | Pagina di ricerca sul corso (HTML) | nessuna nuova fonte
- `output/cerca-nel-corso.html`: pagina autonoma con barra di ricerca su 478 sezioni di 15 lezioni (le lezioni 1-11, 13 e 14 più il ripasso sulle interconnessioni, che fa da lezione 12). Ricerca senza accenti, più parole in AND, tolleranza a un refuso, ricerca per radice e piccola tabella di sinonimi; filtro per lezione, opzione «solo titoli», stato nell'indirizzo (#q=...&l=...), scorciatoia `/`
- ogni risultato mostra lezione, titolo della sezione e estratto evidenziato; il clic apre la sezione con formule (KaTeX), immagini da `raw/assets/` e link alla pagina del PDF in `raw/`
- generata da `output/grafici/genera_cerca_nel_corso.py`; da rigenerare quando si ingerisce una nuova lezione (aggiungerla all'elenco `SOURCES`)

## [2026-11-29] ingest | Addizionatori (Lez011-adder.pdf) | pagine coperte: 1-67
- nuova lezione [[lez011-adder]] (lezione 15): carry ripple come riferimento, carry select (struttura, ritardo $M t_a + (P-1) t_m$, ottimo $p^*, m^*, t^*$, esempio $n=32$) e carry select migliorato ($m,m,m+1,\dots$, esempio dei 64 bit: $15\,t_a 	o 13\,t_a$); $p$, $g$, block generate/propagate; carry skip (quattro casi e tabella dei ritardi di $C_{12}$, cammino critico $2Mt_a+(P-1)t_m$, ottimo, confronto con il carry select); false path e ridondanza; carry skip migliorato (secondo e terzo blocco +1 bit); parallel prefix (tre blocchi, operatore associativo, ripple/albero, Sklansky, Kogge-Stone); confronto; multi-operando e carry-save ($2t_a + T_{VMA}$)
- il PDF contiene slide e pagine di appunti a mano (pp. 2-6 e 17, più annotazioni): il rapporto $i\,T_{MUX}/T_{FA}$ degli appunti è spiegato nel §3 con la regola $\lfloor i\,t_m/t_afloor$; la tabella di p.28 è commentata riga per riga
- 31 immagini in `raw/assets/lez011-adder-p*`; derivazioni espanse (🧩) per $p^*$, $m^*$, $t^*$ del carry select e del carry skip e per gli esempi numerici
- ❓ aperti: notazione dell'operatore $\Diamond$ a p.53 (apici scambiati rispetto a p.54), $m$/$n$ negli appunti, annotazione «se G è zero» a p.3; i moltiplicatori elencati a p.7 non sono in questo PDF

## [2026-11-30] ingest | Lez011-adder.pdf, riscrittura del §7 | pagine coperte: 34-43
- [[lez011-adder]] §7 (carry skip migliorato) rifatto: prima le regole per calcolare l'istante di ogni segnale (bit di somma e riporto uscente), poi la tabella della slide di p.34 spiegata (righe = istanti, colonne = blocchi 4, 3, 2), poi la formula $T=m_1t_a+(P-1)t_m+m_Pt_a$ da cui i blocchi centrali risultano assenti, le due condizioni A e B per allargare un blocco, la tabella delle sei modifiche con le colonne spiegate, la distribuzione triangolare $m_k=\min(m_1+(k-1)\tau,\ m_P+(P-k)\tau)$ con un esempio (4,5,6,6,5,4 = 30 bit a T=13)

## [2026-12-01] ingest | Lez012-multiplier.pdf | pagine coperte: 1-48
- Creata [[lez012-multiplier]] (lezione 16): moltiplicazione binaria, array multiplier e carry-save, MAC, pipelined, numeri con segno (costante correttiva 101000, celle NAND), alberi di Wallace e Dadda (conteggio per colonne: Wallace 9 FA + 12 HA, Dadda 9 FA + 3 HA), confronto, recoding di Booth con esempio 10·(-18) = -180
- 38 immagini in `raw/assets/lez012-multiplier-p*`; grafico 🧩 `grafico-moltiplicatori-livelli-riduzione.svg` (script `output/grafici/genera_grafici_moltiplicatori.py`)
- Derivazioni 🧩: $(3N-2)t_B$ contando le celle, conteggio FA/HA sull'array 4×4, costante $101000$ e due verifiche numeriche del moltiplicatore con segno, livelli di Wallace e Dadda colonna per colonna (coincidono con p.35 e p.36), tabella di Booth, verifica $-180$
- ❓ aperti: motivo del grigio nell'array a p.8; conciliazione delle due stime del carry-save (p.10 e p.36)
- Aggiunto in [[lez011-adder]] il rimando ai moltiplicatori; aggiornati lezioni, index, overview e pagina di ricerca

## [2026-12-02] porting | wiki asi sul template wiki-template
- branch `porting-template` (non unito a main): copiati dal template `output/*.py`, `modelli/`, `.github/workflows/sito.yml`, `requirements.txt`, `corso.toml`, README adattato; `.gitignore` unito; cartelle `wiki/concetti`, `entità`, `fonti`, `esercizi` con `.gitkeep` (nessuna pagina creata)
- `CLAUDE.md` fuso con lo schema del template (operazione SITO, «Il testo di studio», «Sito di studio»), mantenute le regole di asi
- nuovo `output/genera_corso_completo.py`: genera `wiki/corso-completo.md` (16 lezioni) da `wiki/lezioni/*.md` seguendo `wiki/lezioni.md`; la lezione 5 unisce slide e appunti a mano; la lezione 12 è **provvisoria** (dal ripasso `wiki/esame/ripasso-porte-ritardi-memorie-interconnessioni.md`, usa `lez008-interconnessioni.md` quando esisterà)
- `corso.toml` compilato (16 `[[lezioni]]`, `[pdf_corti]`); `crea_sito.py` ora indicizza anche gli `.svg` (13 figure) ; `controlla_corso.py` ignora il codice in linea
- sito: 16 pagine, 371 immagini, nessuna riga «attenzione»; `_site/` è in `.gitignore`
- aperti: `controlla_corso.py` segnala ~29 avvisi di formato (es. `p^*` con asterisco in formula, `$fscanf` nei titoli) che non bloccano il sito; pagine PDF non citate nei titoli (Verilog01 pp. 39–47, Verilog02 pp. 1–5, adder pp. 3, 5, 7, 18); lezione 12 da ingerire; unire il branch a main quando si decide

## [2026-12-02] ingest | Interconnessioni (Lez008-interconnessioni.pdf) | pagine coperte: 1-88
- nuova lezione [[lez008-interconnessioni]] (lezione 12): capacità e resistenza dei fili, modelli, Elmore, linea distribuita, $	au_{eq}$, tre esempi numerici, ripetitori, crosstalk, scaling; sostituisce il testo provvisorio preso dal ripasso
- fonte: il ripasso [[ripasso-porte-ritardi-memorie-interconnessioni]] (§19–24, già tracciato su Lez008) verificato sul testo di tutte le 88 pagine; aggiunte la capacità di gate (p.9), l'estrazione dei parametri (pp. 8, 14–17), l'introduzione a mano di pp. 2–3, il passo di Elmore di p.25 e la derivazione di $	au_{eq}$ di p.37, più verifiche 🧩 su $K^*$ e sulla convenienza del ripetitore
- ❓ aperti: curve di confronto di pp. 34 e 39 senza valori scritti; annotazioni a mano delle pp. 38, 52, 54, 56, 60, 76, 78 non riletta sull'immagine (testo preso dal ripasso)
- Le altre PDF di `raw/` (Lezione4, lezione5, Senza Titolo, Lezione Esercizio Teorico, Appunti Architetture Digitali e Testabilità, Lez011-adder 1) sono appunti a mano o copie annotate, già usati dal ripasso e dalle lezioni: nessuna nuova lezione

## [2026-12-04] ingest | Testing (Lez014-testing.pdf) | pagine coperte: 1-95
- nuova lezione [[lez014-testing]] (lezione 17): resa e regola del 10, test esaustivo, modelli di guasto, guasto singolo e fault coverage, fault simulation, algoritmo di generazione dei vettori (manifestazione, propagazione, consistenza), Test Example (16 guasti, 5 vettori), circuiti ridondanti, controllabilità/osservabilità, IDDQ, scan, BIST (LFSR, analizzatore di firma, aliasing)
- 🧩 aggiunti: verifica numerica degli esempi (set di vettori, minimo di 3 vettori, 16 guasti coperti da 5 vettori, tabelle LFSR, firme 011/000, aliasing 15/127), due grafici (`output/grafici/genera_grafici_testing.py`: durata del test esaustivo e probabilità di aliasing)
- ✍️ trascritte le annotazioni a mano di p.93–94
- ⚠️ refusi delle slide: lista dei guasti SA0 di Y alle pp. 47–49; definizione di L a p.94 («numero di sequenze»)
- ❓ aperti: ricostruite le ricorrenze del registro di firma dell'esempio di p.92 (R0'=IN⊕R0⊕R2, Z=B(C+¬A)); lettura incerta di alcune annotazioni a mano
- collegamenti: carry-skip con BP stuck-at-0 (circuito ridondante) richiama [[lez011-adder]]

## [2026-12-06] aggiornamento | Lezione 17 (Testing): figure e chiarimenti
- le figure della lezione non sono più slide intere: 37 ritagli della sola figura (le slide di solo testo, o con la stessa figura già mostrata, sono state tolte: 32 immagini rimosse)
- aggiunte note 🧩: esempio di bridge (wired-AND/OR), che cosa significa «ridondante» (funzione con e senza inverter, h S-1 testabile), perché uno stuck-at fa passare corrente nell'IDDQ, perché pseudo-NMOS e blocchi analogici disturbano l'IDDQ, tabella di scan-out per il test del registro a p.71 (con l'ipotesi di stato iniziale 0)
