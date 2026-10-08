---
tipo: fonte
titolo: "Verilog — parte 3: controllo di flusso, task e funzioni, fork-join, funzioni di sistema, file, array e memorie"
file_raw: "Lez007_Verilog03.pdf"
pagine: "1-66"
data_ingest: 2026-10-08
formato: slide-pdf
argomenti: [if-else, case, casez, casex, cicli, registro con reset, task, function, automatic, fork-join, disable, $time, $random, $clog2, file, $fopen, $fscanf, array, memorie, $readmemh]
---

# Verilog — parte 3 — [[Lez007_Verilog03.pdf]]

## Sommario

Terza lezione su [[verilog]] (Lezione 9 in [[lezioni]]). Completa le istruzioni delle procedure e gli strumenti dei testbench:
- **controllo di flusso**, con il tema centrale della lezione: quando if e case descrivono logica combinatoria e quando una memoria;
- il **modello del registro** con reset asincrono e sincrono;
- **task e funzioni**;
- **fork-join**;
- **funzioni di sistema**;
- **file**;
- **array e memorie.**

## Punti chiave

1. if e case sono combinatori solo se coprono tutti i casi; else e default lo garantiscono (pp. 2–12).
2. Il registro: `always @(posedge clk or posedge arst)`, con priorità ad arst (p.5).
3. case nel testbench; priority encoder; casez e casex con do-not-care; i 4 cicli (pp. 13–17).
4. Task e funzioni: 4 differenze; `automatic` (pp. 18–28).
5. fork-join, blocchi con nome, disable (pp. 29–34).
6. Funzioni di tempo, conversione, controllo, numeri casuali, matematiche (pp. 35–41).
7. File: fd e mcd, `$fopen`, `$fscanf`, `$fgets`, `$fseek` (pp. 42–61).
8. Array e memorie, `$readmemh`; ROM sintetizzabile, RAM no (pp. 62–66).

## Concetti introdotti

[[controllo-di-flusso-verilog]] · [[task-e-funzioni-verilog]] · [[fork-join-e-blocchi-verilog]] · [[funzioni-di-sistema-verilog]] · [[file-in-verilog]] · [[array-e-memorie-verilog]] · esercizi: [[verilog-case-e-circuiti-combinatori]], [[verilog-testbench-task-e-file]]

## Note

- Appunti a mano (✍️) a pp. 7 e 10.
- Incongruenze:
  - p.43, «MSB dell'fd sempre 0», contro esempi con MSB = 1;
  - p.11, `output [1:0] reg Y`;
  - p.56, «$sscanf» per «$fscanf»;
  - pp. 14–16, il default del priority encoder non assegna ctrl.
- Figure: `raw/assets/lez007c-verilog-pN-*.png`; figure 🧩 da `output/grafici/genera_figure_verilog3.py`.

## Domande da esame

- if/case combinatori o con memoria; il modello del registro; casez e casex.
- Task e funzioni; automatic; fork-join.
- `$random % b`; `$readmemh` con `@indirizzo`.

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
