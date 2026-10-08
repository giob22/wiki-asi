---
tipo: esercizio
argomento: "Verilog: prevedere l'output di testbench con task, fork-join, $random, file e memorie"
difficoltà: media
---

# Verilog: testbench con task, fork-join, file e memorie

## Metodo

- **Task:** input letti all'inizio, output scritti alla fine.
- **fork-join:** i rami partono insieme; il join aspetta il più lento.
- **`$readmemh`:** si segue l'indirizzo corrente; `@hh` è esadecimale; ci si ferma a finish_addr.

## Formule usate

- [[task-e-funzioni-verilog]], [[fork-join-e-blocchi-verilog]], [[funzioni-di-sistema-verilog]], [[array-e-memorie-verilog]]

## Casi svolti

### Caso 1 — Il task my_task (pp. 21–24)
- 1ª chiamata (a = 1, b = 0, c = 1): d = 1^1 = 0, e = 0&1 = 0, c = 1.
- 2ª chiamata (a = 0): d = 0^1 = **1**, perché c è letto all'inizio e vale ancora 1; poi c = 0.

### Caso 2 — fork-join (pp. 30–31)
I due figli partono a 0 ns. Il figlio 2 (ritardo 1) stampa a **1 ns**, il figlio 1 (ritardo 2) a **2 ns**; il join esce a **2 ns**. Con `begin…end` le uscite sarebbero a 2, 3 e 3 ns.

### Caso 3 — Intervalli di $random (p.39)
`$random % 6` va da −5 a 5; `{$random} % 6` da 0 a 5. Un indirizzo casuale per 100 parole: `{$random} % 100`, su `$clog2(100)` = 7 bit.

### Caso 4 — $readmemh (p.66)
Con `start_addr` = 3 e `finish_addr` = 16:
- 01–03 → 3–5;
- @07 → 7–12;
- @10 → 16;
- il resto vale x.

## Trappole

- `<=` sulle uscite di un task: si restituisce il valore vecchio.
- Task chiamati in parallelo senza `automatic`.
- `$random % b` senza `{}` dà anche valori negativi.
- `$fopen` fallito restituisce fd = 0: va controllato.

## Fonti

- [[verilog-parte-3]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
