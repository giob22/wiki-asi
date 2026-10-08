---
tipo: esercizio
argomento: "Verilog: istanze, timescale, fronti, bloccante/non bloccante, race"
difficoltà: media
---

# Verilog: simulazione e assegnamenti

## Metodo

1. **Registri descritti con `<=`:** i lati destri si leggono con i valori di **prima** del fronte. **Con `=`:** le variabili cambiano subito.
2. **Tempi:** numero × unità di `` `timescale ``, arrotondato alla precisione.
3. **Fronti:** posedge = verso l'alto, negedge = verso il basso; conta solo il bit meno significativo.

## Formule usate

- [[assegnamento-bloccante-e-non-bloccante]], [[direttive-di-compilazione-verilog]], [[descrizione-procedurale-verilog]]

## Casi svolti

### Caso 1 — Registro a scorrimento con = e con <=
**Traccia** ([[Lez007_Verilog02.pdf#page=21]]): I campionato sui fronti vale 0, 1, 1, 0. Q1 e Y partono da X.

| Fronte | I | Q1 (=) | Y (=) | Q1 (<=) | Y (<=) |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | X |
| 2 | 1 | 1 | 1 | 1 | 0 |
| 3 | 1 | 1 | 1 | 1 | 1 |
| 4 | 0 | 0 | 0 | 0 | 1 |

Con `=` Y = Q1, cioè un registro; con `<=` Y è Q1 ritardato di un ciclo, cioè due registri.

### Caso 2 — Scambio di due variabili (🧩)
Con a = 1 e b = 0:
- `a = b; b = a;` dà a = 0, b = 0, perché b legge il nuovo a;
- `a <= b; b <= a;` dà a = 0, b = 1: è uno scambio.

### Caso 3 — Ritardi e fronti
- `` `timescale 10ns/1ns `` con `#2.37`: 23.7 ns, arrotondato a **24 ns**.
- posedge clk scatta per 0→1, x→1, 0→z; non scatta per 1→x (negedge) né per z→x (nessun fronte).

### Caso 4 — La race di p.40
**Traccia** ([[Lez007_Verilog02.pdf#page=40]]): con `assign p = q;` e `q = 1; #1; q = 0; $display(p);`, la stampa vale 0 o 1. **Correzione:** `q = 0; #1; $display(p);` stampa 0.

## Trappole

- `=` per descrivere registri.
- `always` senza `#` né `@`: ciclo infinito nello stesso istante.
- Lista degli eventi incompleta in un `always` combinatorio.
- Istanza collegata per posizione con l'ordine delle porte sbagliato.

## Fonti

- [[verilog-parte-2]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
