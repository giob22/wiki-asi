---
tipo: concetto
importanza_esame: media
prerequisiti: ["struttura-progetto-verilog"]
fonti_pdf: ["Lez007_Verilog02.pdf#page=6", "Lez007_Verilog02.pdf#page=10"]
---

# Direttive di compilazione: `include e `timescale

## Definizione

> 📄 Fonte: [[Lez007_Verilog02.pdf#page=6]], [[Lez007_Verilog02.pdf#page=7]]

- Le direttive iniziano con l'**accento grave** `` ` `` (ASCII 0x60), diverso dall'apostrofo `'` (0x27) dei numeri.
- **Portata:** valgono dal punto in cui vengono lette, **in tutti i file successivi**, finché un'altra direttiva non le sostituisce.
- Elenco: `` `begin_keywords ``, `` `celldefine ``, `` `default_nettype ``, `` `define ``, `` `else ``, `` `elsif ``, `` `end_keywords ``, `` `endcelldefine ``, `` `endif ``, `` `ifdef ``, `` `ifndef ``, `` `include ``, `` `line ``, `` `nounconnected_drive ``, `` `pragma ``, `` `resetall ``, `` `timescale ``, `` `unconnected_drive ``, `` `undef ``.
- Per le simulazioni semplici servono **`` `include ``** e **`` `timescale ``**. `` `timescale `` agisce sulle istruzioni delle procedure.

## Spiegazione

### `include
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=8]]

Inserisce **tutto il contenuto** di un file al posto della direttiva. Serve per definizioni comuni e task, e migliora organizzazione e manutenzione del codice.
```verilog
`include "parts/count.v"
`include "fileB"
```

### `timescale
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=9]], [[Lez007_Verilog02.pdf#page=10]]

```
`timescale time_unit / time_precision
```
- **time_unit:** l'unità dei tempi e dei ritardi.
- **time_precision:** come si **arrotondano** i ritardi.
- Valori ammessi: 1, 10 o 100 seguiti da s, ms, us, ns, ps, fs.
- Vale per i moduli che seguono, fino al prossimo `` `timescale ``.
- Senza `` `timescale `` (o dopo `` `resetall ``) unità e precisione dipendono dal simulatore. È un **errore** se solo alcuni moduli lo hanno.
- La precisione **più piccola** di tutto il progetto fissa quella della simulazione.

**Esempio** (🧩, dalla simulazione di p.39): con `` `timescale 1ns/1ps ``, `#10.1234` vale 10.1234 ns, cioè 10123.4 ps, arrotondato alla precisione di 1 ps: **10.123 ns**.

> 🎯 Esame: `` ` `` contro `'`; portata di una direttiva; `` `include ``; unità e precisione di `` `timescale ``.

## Connessioni

- [[struttura-progetto-verilog]], [[descrizione-procedurale-verilog]]

## Fonti

- [[verilog-parte-2]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
