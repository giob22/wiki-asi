# Overview — Architettura dei Sistemi Integrati

Corso della LM in Ingegneria Informatica, UNINA. Docente, testo di riferimento e modalità d'esame: TODO. Non sono nella prima fonte ingerita (Lez003), che non ha una slide introduttiva del corso.

**Temi principali:** TODO — manca il programma del corso. Dalla prima fonte ingerita il corso tratta la progettazione di **circuiti digitali in logica CMOS** e ne valuta le prestazioni partendo dai modelli dei dispositivi NMOS e PMOS ([[Lez003-MOS.pdf#page=2]]).

Elenco lezioni e percorso di lettura → [[lezioni]]

## Argomenti coperti nel wiki

| Area | Pagine | Stato |
|---|---|---|
| Dispositivo MOS e modello del primo ordine | [[transistore-mos]], [[modello-mos-primo-ordine]], [[pmos]] | completo per la fonte |
| Effetti di canale corto e modello α-power | [[effetti-di-canale-corto]], [[degradazione-della-mobilita]], [[saturazione-della-velocita]], [[dibl]], [[alpha-power-law]] | completo per la fonte |
| Temperatura | [[dipendenza-dalla-temperatura]] | qualitativo (come nelle slide) |
| Leakage e conduzione sottosoglia | [[correnti-di-leakage]], [[conduzione-sottosoglia]], [[subthreshold-slope]], [[rapporto-id0-ioff]] | completo per la fonte |
| Tecnologie MOS avanzate | [[nuove-generazioni-mos]], [[strained-silicon]], [[utb-soi]], [[finfet]], [[gaafet]] | descrittivo |

Filo logico finora: per valutare le prestazioni dei circuiti CMOS servono modelli di NMOS e PMOS ([[transistore-mos]]). Il modello quadratico ([[modello-mos-primo-ordine]]) non vale nei dispositivi attuali ([[effetti-di-canale-corto]]), e l'[[alpha-power-law]] ne riassume le correzioni per il MOS **acceso**. Per il MOS **spento** la corrente non è nulla ([[conduzione-sottosoglia]]): $I_{OFF}$ produce potenza statica e $S$ misura la qualità dell'interruttore ([[subthreshold-slope]]). Le [[nuove-generazioni-mos]] migliorano il controllo del gate per ridurre il leakage.

## Argomenti mancanti / da ingerire

- Lezioni 1 e 2 (dal nome del file la fonte ingerita è la lezione 3) — TODO
- Programma del corso, docente, testo, modalità d'esame — TODO
- Uso dei modelli MOS per ritardi e potenza delle porte CMOS — TODO (probabilmente nelle lezioni successive)

## Fonti ingerite

1 — [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-09-24 — primo ingest (Lez003-MOS.pdf)_
