# Overview — Architettura dei Sistemi Integrati

Corso della LM in Ingegneria Informatica, UNINA. Docente, testo di riferimento e modalità d'esame: TODO. Non compaiono nelle fonti ingerite (Lez003, Lez004), che non hanno una slide introduttiva del corso.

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

Filo logico finora: per valutare le prestazioni dei circuiti CMOS servono modelli di NMOS e PMOS ([[transistore-mos]]). Il modello quadratico ([[modello-mos-primo-ordine]]) non vale nei dispositivi attuali ([[effetti-di-canale-corto]]), e l'[[alpha-power-law]] ne riassume le correzioni per il MOS **acceso**. Per il MOS **spento** la corrente non è nulla ([[conduzione-sottosoglia]]): $I_{OFF}$ produce potenza statica e $S$ misura la qualità dell'interruttore ([[subthreshold-slope]]). Le [[nuove-generazioni-mos]] migliorano il controllo del gate per ridurre il leakage.
La Lez004 usa $I_{sat}$ dell'α-power per stimare il **ritardo** delle porte ([[ritardo-di-propagazione]]). Lo riscrive come $0.69RC$ con MOS equivalenti a resistenze $R\propto1/W$ ([[modello-switch-level]]), e con il carico $C_L$ ([[capacita-di-carico]]) arriva al dimensionamento di invertitori e porte complesse ([[dimensionamento-dei-dispositivi]], [[dimensionamento-porte-complesse]]) fino al [[full-adder]]. Il [[fo4]] riassume la velocità di una tecnologia in un solo numero.

## Argomenti mancanti / da ingerire

- Lezioni 1 e 2 (dal nome dei file le fonti ingerite sono le lezioni 3 e 4) — TODO
- Programma del corso, docente, testo, modalità d'esame — TODO
- Potenza dinamica delle porte CMOS — TODO (non ancora trattata)
- Modellazione dei ritardi nei tool di timing, con la pendenza dell'ingresso — annunciata per «più avanti» ([[Lez004-Richiami CMOS.pdf#page=21]])

## Fonti ingerite

2 — [[caratteristiche-modelli-mos]], [[richiami-logiche-cmos]]

_Aggiornato: 2026-09-24 — ingest Lez004-Richiami CMOS.pdf_
