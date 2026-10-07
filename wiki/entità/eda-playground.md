---
tipo: entità
categoria: strumento
---

# EDA Playground

## Cos'è

> 📄 Fonte: appunti [[Lez007_Verilog01.pdf#page=2]], foto [[Lez007_Verilog01.pdf#page=59]]

Un **sito web** (edaplayground.com) per scrivere e **simulare codice Verilog/SystemVerilog dal browser**, senza installare nulla. Il docente lo ha usato in aula per la demo della Lez007.

✍️ Appunti di [[Lez007_Verilog01.pdf#page=2]] (da verificare): «sito edaplayground → mail universitaria». 🧩 Probabilmente: registrarsi con la mail universitaria.

## Come si usa nel corso

Dalla foto di [[Lez007_Verilog01.pdf#page=59]] si vede l'organizzazione della pagina:
- due riquadri di codice, **`testbench.sv`** a sinistra e **`design.sv`** a destra;
- i pulsanti **New**, **Run**, **Save**;
- in basso il **Log** con i messaggi del simulatore, per esempio gli errori di compilazione.

🧩 La divisione in due file è la regola di [[struttura-progetto-verilog]]: il circuito sintetizzabile (`design.sv`) separato dal testbench, che è il top-level della simulazione.

![[lez007-verilog-p59-foto-edaplayground.png]]
*Foto incorporata in [[Lez007_Verilog01.pdf#page=59]]: lo schermo dell'aula con EDA Playground. A sinistra il testbench `tb_LU`, a destra il modulo `LU`, in basso il log con l'errore «Identifier not declared». Trascrizione e spiegazione in [[verilog-modulo-e-testbench]].*

> 📚 Nella schermata di [[Lez007_Verilog02.pdf#page=39]] il prompt è `xcelium>`: il simulatore usato è **Cadence Xcelium**, uno di quelli selezionabili in EDA Playground. L'output (`Simulation complete via $finish(1) at time 40123 PS`) è spiegato in [[system-task-verilog]].

## Link ai concetti correlati

- [[verilog]], [[struttura-progetto-verilog]], [[verilog-modulo-e-testbench]]

## Fonti

- [[verilog-parte-1]]
- [[Lez007_Verilog01.pdf#page=2]] (appunti), [[Lez007_Verilog01.pdf#page=59]] (foto)

_Aggiornato: 2026-10-06 — creazione da ingest Lez007_Verilog01.pdf_
_Aggiornato: 2026-10-07 — collegamenti e integrazioni dalla Lez007_Verilog02 (parte 2)_
