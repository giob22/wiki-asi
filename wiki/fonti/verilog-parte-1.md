---
tipo: fonte
titolo: "Verilog — parte 1: struttura del progetto, moduli, tipi di dato, operatori"
file_raw: "Lez007_Verilog01.pdf"
pagine: "1-59"
data_ingest: 2026-10-06
formato: slide-pdf
argomenti: [Verilog, SystemVerilog, container, gerarchia, testbench, module, porte, parametri, module item, reg, wire, valori 0 1 X Z, dichiarazione dei segnali, continuous assign, numeri, operatori, EDA Playground]
---

# Verilog — parte 1 — [[Lez007_Verilog01.pdf]]

## Sommario

Prima lezione su [[verilog]], il linguaggio con cui si scrive il livello RTL. Tratta cinque temi:
- **organizzazione del progetto:** file, container, gerarchia, testbench;
- **il modulo:** porte, segnali interni, parametri, item concorrenti;
- **i tipi di dato:** i valori 0/1/X/Z, `reg` e `wire`, la dichiarazione dei segnali;
- **i module item**, in particolare il continuous assign;
- **numeri e operatori.**

L'esempio che attraversa tutte le slide è il blocco aritmetico dell'ALU della Lez002. A fine lezione c'è una demo su EDA Playground (foto di p.59).

## Punti chiave

1. Verilog è (quasi) sempre sintetizzabile; SystemVerilog lo estende per la verifica (pp. 3–4).
2. Progetto in più file; container `module`, `program`, `interface`; gerarchia indipendente dai file; top-level del circuito e testbench (pp. 5–9).
3. Struttura del modulo e item concorrenti (pp. 10–22).
4. Variabili (valori) e net (driver); per i segnali solo `reg` e `wire` (pp. 23–38).
5. Cinque tipi di module item; `assign` per la logica combinatoria (pp. 39–47).
6. Numeri `<sign><size>'<base><digits>` e operatori (pp. 48–59).

## Concetti introdotti

[[verilog]] · [[struttura-progetto-verilog]] · [[modulo-verilog]] · [[tipi-di-dato-verilog]] · [[module-items-verilog]] · [[numeri-e-operatori-verilog]] · [[eda-playground]] · esercizi: [[verilog-modulo-e-testbench]]

## Note

- Slide non numerate: si usa il numero di pagina del PDF. Pp. 2 e 13: appunti a mano (✍️, da verificare); altre annotazioni sulle slide.
- Refusi: p.46 manca Z nella lista delle porte; pp. 56–57 lista `(A,Y)` ma uscita Z.
- Figure: `raw/assets/lez007-verilog-pN-*.png`; figure 🧩 da `output/grafici/genera_figure_verilog.py`.

## Domande aperte

- L'appunto «5 tipi di container» (p.8): probabilmente sono i 5 tipi di module item ([[struttura-progetto-verilog]]).

## Domande da esame

- Verilog e SystemVerilog; container e gerarchia; struttura del modulo.
- `reg` e `wire`; i 4 valori; la dichiarazione dei segnali.
- I tipi di item; `assign`.
- `-8'h1a`; operatori logici, di riduzione e bitwise; part-select; shift.

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
