---
tipo: esercizio
argomento: "Verilog: dichiarare un modulo da uno schema, scrivere un testbench, leggere numeri e operatori"
difficoltà: bassa
---

# Verilog: modulo, testbench, numeri

## Metodo

**A. Dallo schema RTL al modulo** ([[modulo-verilog]], [[tipi-di-dato-verilog]])
1. **Porte:** i segnali che entrano ed escono dal blocco. Per ognuno scegli direzione, numero di bit e `signed` se serve.
2. **Segnali interni:** i fili fra un blocco interno e l'altro. Vanno dichiarati `wire`, senza direzione.
3. **Module item:** un item per ogni blocco interno ([[module-items-verilog]]):
   - `assign` per la logica combinatoria;
   - istanza di modulo per i sotto-blocchi;
   - descrizione procedurale per i registri.
4. **Controlla:**
   - ogni porta dichiarata compare nella lista delle porte;
   - nessun nome sbagliato, perché il linguaggio è case-sensitive e c'è la dichiarazione implicita ([[Lez007_Verilog01.pdf#page=22]]).

**B. Il testbench** ([[struttura-progetto-verilog]])
1. Un modulo **senza porte**, il top-level della simulazione.
2. Gli ingressi del circuito da pilotare sono **variabili** (`reg`), perché gli si assegnano valori. Le uscite da osservare sono **net** (`wire`), perché le pilota il circuito ([[tipi-di-dato-verilog]]).
3. **Istanzia** il modulo da provare e collegagli i segnali.
4. Assegna gli ingressi nella descrizione procedurale (`initial begin … end`).

**C. Numeri** ([[numeri-e-operatori-verilog]]): cifre → binario sulla size indicata → se c'è il segno meno, complemento a 2.

## Formule usate

- `assign netname = expression;` — [[module-items-verilog]] ([[Lez007_Verilog01.pdf#page=46]])
- `<direction> <type> <arithmetic> <vector range> <name> <array range>` — [[tipi-di-dato-verilog]] ([[Lez007_Verilog01.pdf#page=30]])
- `<sign><size>'<base><digits>`; complemento a 2: $-x = \overline{x} + 1$ — [[numeri-e-operatori-verilog]] ([[Lez007_Verilog01.pdf#page=48]])

## Casi svolti

### Caso 1 — Dichiarare il blocco aritmetico dell'ALU
**Traccia** ([[Lez007_Verilog01.pdf#page=12]], [[Lez007_Verilog01.pdf#page=37]]): scrivere intestazione e dichiarazioni del modulo che descrive lo schema (moltiplicatore, `b_op`, sommatore, mux; bus a 16 bit).

1. **Porte d'ingresso:**
   - A e B a 16 bit, con segno: `input signed [15:0] A, B;`
   - zero, invert, c, m a 1 bit: `input zero, invert, c, m;`
2. **Porta d'uscita:** Z a 16 bit: `output [15:0] Z;`
3. **Segnali interni:** l'uscita di `b_op` (B1), del moltiplicatore (T) e del sommatore (S): `wire [15:0] B1;` e `wire signed [15:0] S, T;`
4. **Primo item:** il moltiplicatore, `assign T = A * B;` ([[Lez007_Verilog01.pdf#page=46]]).

**Risultato:** il codice di [[Lez007_Verilog01.pdf#page=37]] e [[Lez007_Verilog01.pdf#page=46]], riportato in [[modulo-verilog]] e [[module-items-verilog]] insieme agli altri item.

### Caso 2 — La demo in aula: il modulo LU e il suo testbench
**Traccia** (foto di [[Lez007_Verilog01.pdf#page=59]]): il docente scrive in EDA Playground un modulo `LU` e un testbench che lo istanzia; la simulazione dà un errore.

**Trascrizione** (🧩 dalla foto; alcune parti sono sfocate o tagliate dal bordo dello schermo):

`design.sv`
```verilog
// Code your design here
module LU(A,B,sel,Y);
  input [15:0] A, B;
  input sel;
  output [15:0] Y;
  wire [15:0] mulY;
  assign mulY = A*B;
  assign Y = sel ? mulY : {(16){1'b0}};
endmodule
```

`testbench.sv`
```verilog
// Code your testbench here
// or browse Examples
module tb_LU();
  wire [15:0] A, B;
  wire sel;            // nella foto si legge «wiret sel»: probabilmente «wire sel»
  wire [15:0] Y;
  LU pippo(A,B,sel,Y);
  initial begin
    A <= 16'd0;
    B <= 16'd0;
    s <= 1'b0;
  end
endmodule
```

Log: `Error-[IND] Identifier not declared` — `testbench.sv, 11` — «Identifier 's' has not been declared yet.»

**Svolgimento** (🧩):
1. **Cosa fa `LU`:**
   - `mulY = A*B` è un moltiplicatore;
   - `Y = sel ? mulY : {(16){1'b0}}` è un multiplexer: se sel = 1 esce il prodotto, altrimenti 16 bit a zero.
   - La replica `{(16){1'b0}}` ripete `1'b0` 16 volte ([[numeri-e-operatori-verilog]]).
   - Come in [[module-items-verilog]], `mulY` tiene solo i 16 bit bassi del prodotto.
2. **Il testbench:**
   - è un modulo senza porte (`tb_LU()`);
   - istanzia `LU` con il nome d'istanza **`pippo`**: il nome è arbitrario, come U1, U2 per le celle ([[celle-standard]]);
   - collega i segnali **per posizione**: A, B, sel, Y nell'ordine della lista delle porte di `LU`.
3. **L'errore della riga 11:** `s <= 1'b0;` usa `s`, che non esiste: il segnale si chiama `sel`. La dichiarazione implicita non salva il testbench ([[Lez007_Verilog01.pdf#page=22]]), e il simulatore segnala un identificatore non dichiarato. **Correzione:** `sel <= 1'b0;`.
4. **Il secondo problema, che emergerebbe subito dopo:** A, B e sel sono dichiarati `wire` ma vengono assegnati con un **valore** dentro `initial`, che è una descrizione procedurale. Le net accettano solo un driver, non un valore ([[Lez007_Verilog01.pdf#page=25]]). **Correzione:** `reg [15:0] A, B;` e `reg sel;`. Y resta `wire`, perché lo pilota `LU`.

**Testbench corretto** (🧩):
```verilog
module tb_LU();
  reg  [15:0] A, B;   // ingressi pilotati dal testbench: variabili
  reg  sel;
  wire [15:0] Y;      // uscita pilotata dal circuito: net
  LU pippo(A,B,sel,Y);
  initial begin
    A <= 16'd0;
    B <= 16'd0;
    sel <= 1'b0;
  end
endmodule
```
**Risultato atteso:** con sel = 0 l'uscita Y vale 16'd0, qualunque siano A e B.

![[lez007-verilog-p59-foto-edaplayground.png]]
*Foto di [[Lez007_Verilog01.pdf#page=59]]: EDA Playground con `testbench.sv` (sinistra), `design.sv` (destra) e il log dell'errore.*

### Caso 3 — Leggere un numero: -8'h1a
**Traccia** ([[Lez007_Verilog01.pdf#page=49]]): quali bit assume `y` (8 bit) con `assign y = -8'h1a;`?

1. Cifre: 1a₁₆ = 1·16 + 10 = 26.
2. Su 8 bit: 26 = 0001 1010₂.
3. Segno meno, complemento a 2: si invertono i bit (1110 0101) e si aggiunge 1 (1110 0110).

**Risultato:** y = 8'b1110_0110 = 8'hE6, cioè −26 con segno oppure 230 senza segno. Derivazione completa in [[numeri-e-operatori-verilog]].

### Caso 4 — Quanti bit servono per una stringa
**Traccia** ([[Lez007_Verilog01.pdf#page=38]]): dimensionare `reg` per memorizzare `"abcd"`.

4 caratteri × 8 bit = 32 bit, quindi `reg [4*8:1] myString;` = `reg [32:1]`; contenuto 0x61626364 (codici ASCII di a, b, c, d) ([[tipi-di-dato-verilog]]).

## Trappole

- **`;` dopo `endmodule`:** non va ([[Lez007_Verilog01.pdf#page=11]]).
- **Una porta dichiarata ma assente dalla lista delle porte**, come Z nella slide [[Lez007_Verilog01.pdf#page=46]].
- **Nomi sbagliati:** il linguaggio è case-sensitive e con la dichiarazione implicita un errore di battitura può passare inosservato o, come nella demo, dare «Identifier not declared».
- **`wire` assegnato con un valore** (in `initial` o in un blocco procedurale): serve `reg`. Al contrario, un `reg` non si pilota con `assign`.
- **Larghezza dei risultati:** `T = A * B` con T a 16 bit perde la metà alta del prodotto.
- **`signed` dimenticato:** cambia il significato di `>>>` e dei confronti ([[numeri-e-operatori-verilog]]).
- **`==` con bit X o Z:** dà un risultato sconosciuto; nei testbench per confrontare anche X e Z si usa `===`.

## Fonti

- [[verilog-parte-1]]
- [[Lez007_Verilog01.pdf#page=12]], [[Lez007_Verilog01.pdf#page=22]], [[Lez007_Verilog01.pdf#page=25]], [[Lez007_Verilog01.pdf#page=37]], [[Lez007_Verilog01.pdf#page=38]], [[Lez007_Verilog01.pdf#page=46]], [[Lez007_Verilog01.pdf#page=49]], [[Lez007_Verilog01.pdf#page=59]]

_Aggiornato: 2026-10-06 — creazione da ingest Lez007_Verilog01.pdf_
