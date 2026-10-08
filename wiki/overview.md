# Overview — Architettura dei Sistemi Integrati

Corso della LM in Ingegneria Informatica, UNINA.

| | |
|---|---|
| **Docente** | prof. **Nicola Petra**, DIETI, via Claudio 21, Edificio 2; ricevimento a fine lezione o su Teams, su appuntamento ([[Lez001-introduzione.pdf#page=2]]) |
| **Materiale** | le slide, sul Team del corso ([[Lez001-introduzione.pdf#page=3]]) |
| **Testo consigliato** | Weste, Harris, *CMOS VLSI Design – A Circuits and Systems Perspective* (Pearson – Addison Wesley); ulteriore testo: Rabaey, *Circuiti integrati digitali, l'ottica del progettista*, II ed. (Pearson – Prentice Hall) ([[Lez001-introduzione.pdf#page=3]]) |
| **Esame** | **orale**, sugli argomenti del corso **incluse le esercitazioni**; date sul sito docente ([[Lez001-introduzione.pdf#page=4]]) |
| **Organizzazione** | lezioni di teoria + **esercitazioni al calcolatore**: progetto di un semplice circuito VLSI con programmi CAD industriali (ambiente Linux; la simulazione HDL anche in locale su Windows). All'esame si porta un **sintetico elaborato** con simulazioni, layout e descrizioni sviluppati nelle esercitazioni ([[Lez001-introduzione.pdf#page=5]]) |

**Temi principali** (ricostruiti dalle lezioni ingerite; manca un programma ufficiale):
1. contesto, costi e tecniche di implementazione dei sistemi VLSI ([[Lez001-introduzione.pdf#page=6]]);
2. flusso di progetto: livelli di astrazione, flusso semicustom, piazzamento e routing ([[Lez002-TecnicheDiProgetto.pdf#page=2]]);
3. modelli dei dispositivi NMOS e PMOS ([[Lez003-MOS.pdf#page=2]]);
4. porte logiche CMOS: ritardo e dimensionamento ([[Lez004-Richiami CMOS.pdf#page=4]]);
5. cammini di porte: electrical & logical effort ([[Lez005-effort.pdf#page=2]]);
6. elementi di memoria: latch e registri ([[Lez006-latch-registri.pdf#page=7]]).
7. linguaggio di descrizione dell'hardware: Verilog ([[Lez007_Verilog01.pdf#page=3]]), con descrizione procedurale e modello di esecuzione ([[Lez007_Verilog02.pdf#page=11]]).

Elenco lezioni e percorso di lettura → [[lezioni]]

## Argomenti coperti nel wiki

| Area                                       | Pagine                                                                                                                      | Stato                          |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------- | ------------------------------ |
| Sistemi VLSI, storia, costi                | [[sistemi-vlsi]], [[storia-e-legge-di-moore]], [[costi-dei-circuiti-integrati]], [[resa-di-fabbricazione]], [[intel-4004]]   | completo per la fonte          |
| Fabbricazione CMOS                         | [[fabbricazione-cmos]]                                                                                                      | slide + spiegazione del processo (📚) |
| Tecniche di implementazione                | [[tecniche-di-implementazione]], [[fpga]], [[asic-full-custom]], [[celle-standard]], [[structured-asic]], [[system-on-chip-e-ip]], [[idm-fabless-e-fonderie]] | completo per la fonte |
| Flusso di progetto                         | [[livelli-di-astrazione]], [[flussi-top-down-bottom-up]], [[progettazione-gerarchica]], [[flusso-di-progetto-semicustom]], [[wireload-model]] | completo per la fonte |
| Back-end: piazzamento e routing            | [[floorplanning]], [[piazzamento-celle-standard]], [[channel-routing-left-edge]], [[maze-routing]], [[routing-left-edge-e-maze]] | completo per la fonte |
| Dispositivo MOS e modello del primo ordine | [[transistore-mos]], [[modello-mos-primo-ordine]], [[pmos]]                                                                 | completo per la fonte          |
| Effetti di canale corto e modello α-power  | [[effetti-di-canale-corto]], [[degradazione-della-mobilita]], [[saturazione-della-velocita]], [[dibl]], [[alpha-power-law]] | completo per la fonte          |
| Temperatura                                | [[dipendenza-dalla-temperatura]]                                                                                            | qualitativo (come nelle slide) |
| Leakage e conduzione sottosoglia           | [[correnti-di-leakage]], [[conduzione-sottosoglia]], [[subthreshold-slope]], [[rapporto-id0-ioff]]                          | completo per la fonte          |
| Tecnologie MOS avanzate                    | [[nuove-generazioni-mos]], [[strained-silicon]], [[utb-soi]], [[finfet]], [[gaafet]]                                        | descrittivo                    |
| Porte CMOS e ritardo                       | [[porta-logica-cmos]], [[invertitore-cmos]], [[ritardo-di-propagazione]], [[modello-switch-level]], [[tempi-di-salita-e-discesa]], [[fo4]], [[ritardo-switch-level]] | completo per la fonte          |
| Carico e dimensionamento                   | [[capacita-di-carico]], [[dimensionamento-dei-dispositivi]], [[dimensionamento-porte-complesse]]                            | completo per la fonte          |
| Porte complesse e aritmetica               | [[porte-cmos-complesse]], [[full-adder]], [[sintesi-dimensionamento-porte-cmos]]                                            | completo per la fonte          |
| Electrical & logical effort                | [[electrical-effort]], [[logical-effort]], [[ritardo-su-un-cammino]], [[effort-complessivo]], [[dimensionamento-ottimo]], [[cammini-con-diramazioni]], [[addizionatore-ripple-carry]], [[logical-effort-cammini]] | completo per la fonte (slide + appunti) |
| Latch e registri                           | [[latch-e-flip-flop]], [[bistabile-e-metastabilita]], [[latch-statico]], [[flip-flop-master-slave]], [[parametri-di-timing-flip-flop]], [[reset-sincrono-e-asincrono]], [[caricamento-condizionale]], [[clock-overlap]], [[latch-sram]], [[latch-sris]], [[registro-sense-amplifier]], [[latch-impulsati]] | completo per la fonte (slide + appunti) |
| Verilog                                    | [[verilog]], [[struttura-progetto-verilog]], [[modulo-verilog]], [[tipi-di-dato-verilog]], [[module-items-verilog]], [[numeri-e-operatori-verilog]], [[eda-playground]], [[verilog-modulo-e-testbench]], [[direttive-di-compilazione-verilog]], [[descrizione-procedurale-verilog]], [[assegnamento-bloccante-e-non-bloccante]], [[modello-di-esecuzione-verilog]], [[system-task-verilog]], [[verilog-simulazione-e-assegnamenti]], [[controllo-di-flusso-verilog]], [[task-e-funzioni-verilog]], [[fork-join-e-blocchi-verilog]], [[funzioni-di-sistema-verilog]], [[file-in-verilog]], [[array-e-memorie-verilog]], [[verilog-case-e-circuiti-combinatori]], [[verilog-testbench-task-e-file]] | parti 1–3: sintassi, procedure, assegnamenti, modello di esecuzione, controllo di flusso, task, file, memorie; generate ancora da trattare |

Filo logico:
- **Lez001 e Lez002, il contesto.** Un chip VLSI contiene milioni o miliardi di transistori grazie alla riduzione dei nodi tecnologici ([[storia-e-legge-di-moore]]). Il suo costo è $C_F/N + C_V$, con il costo di processo che cresce rapidamente con l'area per effetto della resa ([[costi-dei-circuiti-integrati]], [[resa-di-fabbricazione]]); per questo la tecnica di implementazione si sceglie in base al volume ([[tecniche-di-implementazione]]). Un ASIC a celle standard si progetta scendendo per livelli di astrazione, dall'RTL in HDL alla netlist e al layout ([[livelli-di-astrazione]], [[flusso-di-progetto-semicustom]]), con floorplanning, piazzamento e routing ([[floorplanning]], [[piazzamento-celle-standard]], [[channel-routing-left-edge]], [[maze-routing]]). I parassiti dei fili impongono iterazioni fino alla chiusura del timing.
- **Lez003, il dispositivo.** Per valutare le prestazioni dei circuiti CMOS servono modelli di NMOS e PMOS ([[transistore-mos]]), realizzati sul wafer con il processo CMOS ([[fabbricazione-cmos]]). Il modello quadratico ([[modello-mos-primo-ordine]]) non vale nei dispositivi attuali ([[effetti-di-canale-corto]]), e l'[[alpha-power-law]] ne riassume le correzioni per il MOS **acceso**. Per il MOS **spento** la corrente non è nulla ([[conduzione-sottosoglia]]): $I_{OFF}$ produce potenza statica e $S$ misura la qualità dell'interruttore ([[subthreshold-slope]]). Le [[nuove-generazioni-mos]] migliorano il controllo del gate per ridurre il leakage.
- **Lez004, le porte.** Usa $I_{sat}$ dell'α-power per stimare il **ritardo** delle porte ([[ritardo-di-propagazione]]). Lo riscrive come $0.69RC$ con MOS equivalenti a resistenze $R\propto1/W$ ([[modello-switch-level]]), e con il carico $C_L$ ([[capacita-di-carico]]) arriva al dimensionamento di invertitori e porte complesse ([[dimensionamento-dei-dispositivi]], [[dimensionamento-porte-complesse]]) fino al [[full-adder]]. Il [[fo4]] riassume la velocità di una tecnologia in un solo numero.
- **Lez005, i cammini.** Fattorizza il ritardo come $t_p = t_{p0}\,g\,h$: $t_{p0} = FO4/4$ dipende dalla tecnologia ([[electrical-effort]]), il logical effort $g$ dalla funzione logica ([[logical-effort]]), $h$ dal carico e dal dimensionamento. Su un cammino i prodotti $G$, $H$, $F$ non dipendono dal sizing ([[effort-complessivo]]), e il ritardo minimo si ottiene con stadi di effort uguale $F^{1/N}$ ([[dimensionamento-ottimo]]). Applicazione: la cella di riporto dell'[[addizionatore-ripple-carry]].
- **Lez006, la memoria.** Latch (livello) e flip-flop (fronte) costruiti su un bistabile ([[bistabile-e-metastabilita]]); il master-slave con i parametri $t_s$, $t_h$, $t_q$ che si sommano al ritardo della logica ($T_{clk} \ge t_q + t_{logica} + t_s$, [[parametri-di-timing-flip-flop]]); le architetture avanzate (SRAM, SRIS, sense-amplifier, latch impulsati) che riducono setup, carico sul clock e overlap.
- **Lez007, il linguaggio.** L'RTL si scrive in [[verilog]]: un progetto è fatto di file con container `module` ([[struttura-progetto-verilog]]). Un modulo dichiara porte e segnali interni ([[tipi-di-dato-verilog]]: `wire` per le connessioni, `reg` per ciò che memorizza) e descrive la circuiteria con item concorrenti ([[module-items-verilog]]). L'esempio è il blocco aritmetico della Lez002.
- **Verilog parte 2, la simulazione.** I registri si descrivono con `always @(posedge clk)` e l'assegnamento **non bloccante** ([[assegnamento-bloccante-e-non-bloccante]]): il [[modello-di-esecuzione-verilog]] a code fa campionare tutti i registri sullo stesso fronte, come i flip-flop reali della Lez006. I testbench usano `initial`, ritardi `#` con `` `timescale `` e le stampe `$display`/`$strobe`/`$monitor` ([[system-task-verilog]]).
- **Verilog parte 3, il controllo.** `if` e `case` descrivono logica combinatoria solo se ogni ramo, con `else`/`default`, assegna tutte le uscite; altrimenti la sintesi inserisce una memoria ([[controllo-di-flusso-verilog]]). Il registro ha un modello fisso con reset asincrono e sincrono. Task, fork-join, funzioni di sistema, file e `$readmemh` servono a costruire testbench ([[task-e-funzioni-verilog]], [[file-in-verilog]], [[array-e-memorie-verilog]]).

## Argomenti mancanti / da ingerire

- Programma ufficiale del corso — TODO (le slide non lo riportano)
- Materiale delle esercitazioni al calcolatore (CAD, HDL) — TODO; fa parte dell'esame ([[Lez001-introduzione.pdf#page=4]]). La Lez007 introduce Verilog e la simulazione su [[eda-playground]]
- Verilog: generate — annunciato ([[Lez007_Verilog01.pdf#page=36]], [[Lez007_Verilog01.pdf#page=45]], [[Lez007_Verilog02.pdf#page=16]]); la descrizione procedurale è trattata nella parte 2
- Potenza dinamica delle porte CMOS — TODO (non ancora trattata)
- Architetture di addizionatori più veloci del ripple-carry — annunciate ([[Lez005-effort.pdf#page=27]])
- Clock skew nei sistemi sequenziali e clock gating per la potenza — annunciati ([[Lez006-latch-registri.pdf#page=25]])

La modellazione dei ritardi nei tool di timing, con la pendenza dell'ingresso ([[Lez004-Richiami CMOS.pdf#page=21]]), trova risposta nella caratterizzazione delle celle standard della Lez002 ([[celle-standard]]).

## Fonti ingerite

10 — [[introduzione-al-corso]], [[tecniche-di-progetto-vlsi]], [[caratteristiche-modelli-mos]], [[richiami-logiche-cmos]], [[electrical-logical-effort]], [[appunti-lezione-5]] (appunti a mano), [[latch-e-registri]], [[verilog-parte-1]], [[verilog-parte-2]], [[verilog-parte-3]]

_Aggiornato: 2026-09-24 — ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-09-28 — ingest Lez005-effort.pdf + appunti a mano lezione 5_
_Aggiornato: 2026-10-01 — ingest Lez006-latch-registri.pdf_
_Aggiornato: 2026-10-02 — ingest Lez001-introduzione.pdf e Lez002-TecnicheDiProgetto.pdf: informazioni sul corso, temi principali_
_Aggiornato: 2026-10-06 — ingest Lez007_Verilog01.pdf: tema 7 (Verilog), area, filo logico_
_Aggiornato: 2026-10-07 — ingest Lez007_Verilog02.pdf_
_Aggiornato: 2026-10-08 — ingest Lez007_Verilog03.pdf_
