# Overview — Architettura dei Sistemi Integrati

Corso della LM in Ingegneria Informatica, UNINA. Docente, testo di riferimento e modalità d'esame: TODO. Non compaiono nelle fonti ingerite (Lez003–Lez006), che non hanno una slide introduttiva del corso.

**Temi principali:** TODO — manca il programma del corso. Dalle fonti ingerite il corso tratta la progettazione di **circuiti digitali in logica CMOS** e ne valuta le prestazioni partendo dai modelli dei dispositivi NMOS e PMOS ([[Lez003-MOS.pdf#page=2]]), fino al ritardo e al dimensionamento delle porte logiche ([[Lez004-Richiami CMOS.pdf#page=4]], [[Lez004-Richiami CMOS.pdf#page=14]]).

Elenco lezioni e percorso di lettura → [[lezioni]]

## Argomenti coperti nel wiki

| Area                                       | Pagine                                                                                                                      | Stato                          |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------- | ------------------------------ |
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

Filo logico finora: per valutare le prestazioni dei circuiti CMOS servono modelli di NMOS e PMOS ([[transistore-mos]]). Il modello quadratico ([[modello-mos-primo-ordine]]) non vale nei dispositivi attuali ([[effetti-di-canale-corto]]), e l'[[alpha-power-law]] ne riassume le correzioni per il MOS **acceso**. Per il MOS **spento** la corrente non è nulla ([[conduzione-sottosoglia]]): $I_{OFF}$ produce potenza statica e $S$ misura la qualità dell'interruttore ([[subthreshold-slope]]). Le [[nuove-generazioni-mos]] migliorano il controllo del gate per ridurre il leakage.
La Lez004 usa $I_{sat}$ dell'α-power per stimare il **ritardo** delle porte ([[ritardo-di-propagazione]]). Lo riscrive come $0.69RC$ con MOS equivalenti a resistenze $R\propto1/W$ ([[modello-switch-level]]), e con il carico $C_L$ ([[capacita-di-carico]]) arriva al dimensionamento di invertitori e porte complesse ([[dimensionamento-dei-dispositivi]], [[dimensionamento-porte-complesse]]) fino al [[full-adder]]. Il [[fo4]] riassume la velocità di una tecnologia in un solo numero.
La Lez005 fattorizza il ritardo come $t_p = t_{p0}\,g\,h$: $t_{p0} = FO4/4$ dipende dalla tecnologia ([[electrical-effort]]), il logical effort $g$ dalla funzione logica ([[logical-effort]]), $h$ dal carico e dal dimensionamento. Su un cammino i prodotti $G$, $H$, $F$ non dipendono dal sizing ([[effort-complessivo]]), e il ritardo minimo si ottiene con stadi di effort uguale $F^{1/N}$ ([[dimensionamento-ottimo]]). Applicazione: la cella di riporto dell'[[addizionatore-ripple-carry]].
La Lez006 passa agli elementi di memoria: latch (livello) e flip-flop (fronte) costruiti su un bistabile ([[bistabile-e-metastabilita]]), il master-slave con i parametri $t_s$, $t_h$, $t_q$ che si sommano al ritardo della logica ($T_{clk} \ge t_q + t_{logica} + t_s$, [[parametri-di-timing-flip-flop]]), e le architetture avanzate (SRAM, SRIS, sense-amplifier, latch impulsati) che riducono setup, carico sul clock e overlap.

## Argomenti mancanti / da ingerire

- Lezioni 1 e 2 (dal nome dei file le fonti ingerite sono le lezioni 3–6) — TODO
- Programma del corso, docente, testo, modalità d'esame — TODO
- Potenza dinamica delle porte CMOS — TODO (non ancora trattata)
- Modellazione dei ritardi nei tool di timing, con la pendenza dell'ingresso — annunciata per «più avanti» ([[Lez004-Richiami CMOS.pdf#page=21]])
- Architetture di addizionatori più veloci del ripple-carry — annunciate ([[Lez005-effort.pdf#page=27]])
- Clock skew nei sistemi sequenziali e clock gating per la potenza — annunciati ([[Lez006-latch-registri.pdf#page=25]])

## Fonti ingerite

5 — [[caratteristiche-modelli-mos]], [[richiami-logiche-cmos]], [[electrical-logical-effort]], [[appunti-lezione-5]] (appunti a mano), [[latch-e-registri]]

_Aggiornato: 2026-09-24 — ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-09-28 — ingest Lez005-effort.pdf + appunti a mano lezione 5_
_Aggiornato: 2026-10-01 — ingest Lez006-latch-registri.pdf_
