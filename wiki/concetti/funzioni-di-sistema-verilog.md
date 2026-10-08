---
tipo: concetto
importanza_esame: bassa
prerequisiti: ["system-task-verilog"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=35", "Lez007_Verilog03.pdf#page=41"]
---

# Funzioni di sistema: tempo, conversioni, controllo, numeri casuali, matematica

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=35]] – [[Lez007_Verilog03.pdf#page=37]]

Funzioni e task con il prefisso `$`, per la simulazione. Le funzioni si usano come operandi nelle espressioni.

| Gruppo | Funzioni |
|---|---|
| **Tempo** | `$time`: intero a 64 bit · `$stime`: unsigned a 32 bit (i 32 bit bassi) · `$realtime`: reale. Tutte scalate all'unità di `` `timescale `` del modulo |
| **Conversioni** | `$rtoi` (reale → intero, troncando: 123.45 → 123) · `$itor` (123 → 123.0) · `$realtobits` / `$bitstoreal` (reale ↔ 64 bit IEEE 754) · `$signed` / `$unsigned` (stessi bit, interpretazione diversa) |
| **Controllo** | `$finish(n)`: esce dal simulatore; n = 0 nessun messaggio, 1 tempo e posizione, 2 anche memoria e CPU · `$stop(n)`: sospende la simulazione (simulatori interattivi) |

## Spiegazione

### Numeri casuali
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=38]] – [[Lez007_Verilog03.pdf#page=40]]

- **`$random(seed)`** restituisce un intero con segno a 32 bit, uniforme. Il seed è opzionale ed è una variabile (non una costante), aggiornata a ogni chiamata.
- **`$random % b`** sta in [−b+1, b−1]; **`{$random} % b`** sta in [0, b−1], perché la concatenazione rende il numero unsigned.
- Distribuzioni: `$dist_uniform`, `$dist_normal`, `$dist_exponential`, `$dist_poisson`, `$dist_chi_square`, `$dist_t`, `$dist_erlang`. Gli argomenti sono interi; mean, gradi di libertà e k_stage devono essere > 0.
- **Lo stesso seed dà sempre gli stessi valori:** la simulazione è ripetibile.

### Funzioni matematiche
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=41]]

- **`$clog2(x)`**: ⌈log₂ x⌉, con ingresso e uscita interi. Per esempio `$clog2(256)` = 8, cioè i bit d'indirizzo di una memoria da 256 parole.
- Con ingresso e uscita **reali**:
  - `$ln`, `$log10`, `$exp`, `$sqrt`, `$pow(x,y)`, `$floor`, `$ceil`;
  - funzioni trigonometriche e iperboliche e le loro inverse;
  - `$atan2(x,y)`, `$hypot(x,y)` = √(x² + y²).

> 🎯 Esame: `$time` e `$realtime`; `$finish` e `$stop`; intervalli di `$random`; `$clog2`.

## Connessioni

- [[system-task-verilog]], [[file-in-verilog]], [[array-e-memorie-verilog]]

## Fonti

- [[verilog-parte-3]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
