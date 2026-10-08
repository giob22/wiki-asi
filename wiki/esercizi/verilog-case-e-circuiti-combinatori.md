---
tipo: esercizio
argomento: "Verilog: descrivere circuiti combinatori e registri con if/case; riconoscere le memorie non volute"
difficoltà: media
---

# Verilog: if, case e circuiti combinatori

## Metodo

1. **Ingressi:** sono i segnali letti, e devono stare tutti nella lista degli eventi o nella case expression ([[Lez007_Verilog03.pdf#page=12]]).
2. **Uscite:** sono i segnali assegnati.
3. **Controllo di copertura:** ogni ramo, compresi `else` e `default`, assegna **tutte** le uscite? Se sì, il circuito è combinatorio. Se no, c'è **memoria** (latch), cioè un'uscita che conserva il valore ([[controllo-di-flusso-verilog]]).
4. **Registri:** si usa il modello di [[Lez007_Verilog03.pdf#page=5]]:
   - `always @(posedge clk or posedge arst)`;
   - `if (arst)` prima di tutto, poi `else if (rst)`, poi `else Q <= D`;
   - sempre `<=`.
5. **Do-not-care:** si usa `casez` con `?` quando alcuni bit non contano.

## Formule usate

- Le 4 condizioni per un case combinatorio — [[controllo-di-flusso-verilog]] ([[Lez007_Verilog03.pdf#page=12]])
- Modello del registro con arst e rst — [[reset-sincrono-e-asincrono]] ([[Lez007_Verilog03.pdf#page=5]])

## Casi svolti

### Caso 1 — Il decoder di p.10: tabella completa
**Traccia** ([[Lez007_Verilog03.pdf#page=10]]): cosa vale mybus per ctrl = 3, 7, 12?

1. ctrl = 3 → ramo `4'd3` → `0000_1000`.
2. ctrl = 7 → nessun ramo esplicito (0…6) → `default` → `1000_0000`.
3. ctrl = 12 → `default` → `1000_0000`.

**Risultato:** combinatorio, perché il default copre i 9 valori da 7 a 15. Tabella in [[controllo-di-flusso-verilog]].

### Caso 2 — Perché il codice di p.11 ha memoria
**Traccia** ([[Lez007_Verilog03.pdf#page=11]]): `case (A) 1'b0: Y[0] <= 1'b1; default Y[1] <= 1'b1; endcase`. Sequenza A = 0, 1, 0.

| A | Ramo | Y[1] | Y[0] |
|---|---|---|---|
| 0 | `1'b0` | x (non assegnato) | 1 |
| 1 | default | 1 | 1 (non assegnato: resta 1) |
| 0 | `1'b0` | 1 (resta 1) | 1 |

**Risultato:** con A = 0 la seconda volta Y vale 11 invece di 01: il circuito ricorda. **Correzione:** `1'b0: Y <= 2'b01; default: Y <= 2'b10;`.

### Caso 3 — Priority encoder con case (1'b1) e con casez
**Traccia** ([[Lez007_Verilog03.pdf#page=14]], [[Lez007_Verilog03.pdf#page=16]]): ctrl per mybus = 101, 110, 100, 000.

| mybus | Primo bit a 1 da destra | case (1'b1) | casez |
|---|---|---|---|
| 101 | bit 0 | `mybus[0]` → 00 | `3'b??1` → 00 |
| 110 | bit 1 | `mybus[1]` → 01 | `3'b?10` → 01 |
| 100 | bit 2 | `mybus[2]` → 10 | `3'b100` → 10 |
| 000 | nessuno | default: «error detected» | default: «error detected» |

**Trappola:** con 000 ctrl non viene assegnato, quindi memoria. Per un circuito serve `default: ctrl <= 2'b00;`.

### Caso 4 — Registro con reset asincrono e sincrono
**Traccia** ([[Lez007_Verilog03.pdf#page=5]]): Q a 8 bit, D = 8'd42. Che cosa vale Q in questi casi?

| Evento | arst | rst | Ramo | Q dopo |
|---|---|---|---|---|
| posedge arst (a metà ciclo) | 1 | — | `if (arst)` | 0, **subito** |
| posedge clk | 1 | 0 | `if (arst)`: priorità | 0 |
| posedge clk | 0 | 1 | `else if (rst)` | 0, ma solo sul fronte |
| rst = 1 senza fronte di clk | 0 | 1 | nessuno: rst non è nella lista | invariato |
| posedge clk | 0 | 0 | `else` | 42 |

### Caso 5 — Una tabella di verità con if-else e con case
**Traccia** (🧩, l'idea di [[Lez007_Verilog03.pdf#page=4]]): descrivere la XOR di a e b senza memoria.
```verilog
always @ (a or b)                       always @ (a or b)
  if (a == b) y <= 1'b0;                  case ({a, b})
  else        y <= 1'b1;                    2'b00, 2'b11: y <= 1'b0;   // lista in OR
                                            default       y <= 1'b1;
                                          endcase
```
Entrambi sono combinatori: l'else e il default coprono tutto, anche gli ingressi x/z.

## Trappole

- **if senza else, case senza default** in un circuito combinatorio: latch non voluto.
- **Ingresso dimenticato** nella lista degli eventi o nella case expression.
- **Un ramo che assegna solo una parte delle uscite.**
- **rst nella lista degli eventi:** il reset diventerebbe asincrono.
- **arst controllato dopo rst:** il reset asincrono perde la priorità.
- **`$display` nel default di un circuito:** non è sintetizzabile.
- **`casex` con ingressi x:** può scegliere un ramo per sbaglio; meglio `casez`.

## Fonti

- [[verilog-parte-3]]
- [[Lez007_Verilog03.pdf#page=4]], [[Lez007_Verilog03.pdf#page=5]], [[Lez007_Verilog03.pdf#page=10]] – [[Lez007_Verilog03.pdf#page=16]]

_Aggiornato: 2026-10-08 — creazione da ingest Lez007_Verilog03.pdf_
