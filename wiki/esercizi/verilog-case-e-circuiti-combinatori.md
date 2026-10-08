---
tipo: esercizio
argomento: "Verilog: circuiti combinatori e registri con if/case; memorie non volute"
difficoltà: media
---

# Verilog: if, case e circuiti combinatori

## Metodo

1. **Ingressi:** tutti nella lista degli eventi o nella case expression.
2. **Copertura:** ogni ramo, con `else`/`default`, assegna **tutte** le uscite? Se no, c'è memoria.
3. **Registri:** sempre il modello `always @(posedge clk or posedge arst)` con `if (arst) … else if (rst) … else …` e `<=`.

## Formule usate

- [[controllo-di-flusso-verilog]], [[reset-sincrono-e-asincrono]]

## Casi svolti

### Caso 1 — Decoder (p.10)
ctrl = 3 → ramo `4'd3` → 0000_1000. ctrl = 7 o 12 → `default` → 1000_0000. Il circuito è combinatorio, perché il default copre i valori da 7 a 15.

### Caso 2 — Il case di p.11 ha memoria
Sequenza A = 0, 1, 0 → Y = x1, poi 11, poi ancora **11** (invece di 01). Nessun ramo rimette i bit a 0.
**Correzione:** `1'b0: Y <= 2'b01; default: Y <= 2'b10;`.

### Caso 3 — Priority encoder (pp. 14–16)

| mybus | Vince | ctrl |
|---|---|---|
| 101 | `mybus[0]` / `3'b??1` | 00 |
| 110 | `mybus[1]` / `3'b?10` | 01 |
| 100 | `mybus[2]` / `3'b100` | 10 |
| 000 | default (errore) | non assegnato → memoria |

### Caso 4 — Registro con reset (p.5)

| Evento | arst | rst | Q dopo |
|---|---|---|---|
| posedge arst a metà ciclo | 1 | — | 0, subito |
| posedge clk | 0 | 1 | 0, sul fronte |
| rst = 1 senza fronte | 0 | 1 | invariato |
| posedge clk | 0 | 0 | D |

## Trappole

- if senza else, case senza default: latch non voluto.
- Un ramo che assegna solo una parte delle uscite.
- rst nella lista degli eventi (diventerebbe asincrono); arst valutato dopo rst.

## Fonti

- [[verilog-parte-3]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
