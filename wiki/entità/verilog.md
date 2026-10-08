---
tipo: entità
categoria: linguaggio
---

# Verilog e SystemVerilog

## Cos'è

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=2]] – [[Lez007_Verilog01.pdf#page=4]]

**Verilog** è un linguaggio di descrizione dell'hardware (HDL) con cui si scrive il livello **RTL** del circuito ([[livelli-di-astrazione]]): registri più logica combinatoria, descritti come funzioni ingresso-uscita.

✍️ Appunti di p.2 (da verificare): «descrivere il circuito dal punto di vista funzionale → livello RTL»; schema COMB + REGISTRI; «sito edaplayground → mail universitaria» ([[eda-playground]]).

![[lez007-verilog-p2-appunti-rtl-comb-registri.png]]
*✍️ Appunti di p.2: lo schema RTL disegnato a lezione.*

## Storia

| Anno | Evento |
|---|---|
| 1984 | linguaggio proprietario di Gateway Design Automation, per verifica e documentazione formale |
| 1990 | Cadence acquisisce Gateway |
| 1995 | versione pubblica (OVI, oggi Accellera); standard **IEEE 1364-1995** |
| 2001, 2005 | revisioni IEEE 1364-2001 e 1364-2005 |
| 2005 | Synopsys fornisce le estensioni per la verifica: **SystemVerilog** (IEEE P1800-2005) |
| 2009 | Verilog e SystemVerilog fusi in **IEEE 1800-2009**; ultimo aggiornamento IEEE 1800-2017 |

✍️ Appunti di p.3: nato come linguaggio per report, ma essendo una descrizione formale lo si usa per progettare; Verilog non ha le classi; nel corso si studia Verilog.

## Verilog e SystemVerilog

- SystemVerilog **include** Verilog.
- Verilog è **(quasi) sempre sintetizzabile**: il programma di sintesi lo trasforma in porte e registri.
- Le estensioni SystemVerilog servono (di solito) alla **verifica** o a **definizioni di sistema**.
- Estensioni dei file: `.v` (Verilog), `.sv` (SystemVerilog).

> 🎯 Esame: a quale livello si usa Verilog; differenza con SystemVerilog; cosa vuol dire sintetizzabile.

## Come si usa nel corso

Percorso di lettura nelle Lezioni 7–9 di [[lezioni]]:
- parte 1 ([[verilog-parte-1]]): [[struttura-progetto-verilog]], [[modulo-verilog]], [[tipi-di-dato-verilog]], [[module-items-verilog]], [[numeri-e-operatori-verilog]];
- parte 2 ([[verilog-parte-2]]): [[direttive-di-compilazione-verilog]], [[descrizione-procedurale-verilog]], [[assegnamento-bloccante-e-non-bloccante]], [[modello-di-esecuzione-verilog]], [[system-task-verilog]];
- parte 3 ([[verilog-parte-3]]): [[controllo-di-flusso-verilog]], [[task-e-funzioni-verilog]], [[fork-join-e-blocchi-verilog]], [[funzioni-di-sistema-verilog]], [[file-in-verilog]], [[array-e-memorie-verilog]].

## Link ai concetti correlati

- [[livelli-di-astrazione]], [[flusso-di-progetto-semicustom]], [[progettazione-gerarchica]], [[eda-playground]]

## Fonti

- [[verilog-parte-1]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
