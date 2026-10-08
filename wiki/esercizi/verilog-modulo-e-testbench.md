---
tipo: esercizio
argomento: "Verilog: dichiarare un modulo da uno schema e scrivere un testbench"
difficoltà: bassa
---

# Verilog: modulo e testbench

## Metodo

1. **Porte:** i segnali che entrano ed escono, con direzione, bit e `signed`. **Segnali interni:** `wire` senza direzione.
2. **Un item per ogni blocco:** `assign` per la logica combinatoria, un'istanza per i sotto-moduli.
3. **Testbench:** un modulo senza porte. Gli ingressi pilotati dal testbench sono `reg`, le uscite del circuito `wire`.

## Formule usate

- Dichiarazione dei segnali — [[tipi-di-dato-verilog]]; `assign` — [[module-items-verilog]]

## Casi svolti

### Caso 1 — Il blocco aritmetico dell'ALU
**Traccia** ([[Lez007_Verilog01.pdf#page=37]]): dichiarare il modulo dello schema di p.12.
```verilog
module myModule (A, B, c, zero, invert, m, Z);
  input  signed [15:0] A, B;     // porte d'ingresso a 16 bit
  input  zero, invert, c, m;     // porte a 1 bit
  output [15:0] Z;
  wire   [15:0] B1;              // segnali interni
  wire   signed [15:0] S, T;
  assign T = A * B;              // primo item: il moltiplicatore
endmodule
```

### Caso 2 — La demo in aula: modulo LU e testbench
**Traccia** (foto di [[Lez007_Verilog01.pdf#page=59]]): il docente scrive un modulo e un testbench; la simulazione dà un errore.
```verilog
module LU(A,B,sel,Y);
  input [15:0] A, B;
  input sel;
  output [15:0] Y;
  wire [15:0] mulY;
  assign mulY = A*B;
  assign Y = sel ? mulY : {(16){1'b0}};    // sel = 1: prodotto; sel = 0: 16 zeri
endmodule

module tb_LU();
  wire [15:0] A, B;
  wire sel;
  wire [15:0] Y;
  LU pippo(A,B,sel,Y);
  initial begin
    A <= 16'd0;  B <= 16'd0;  s <= 1'b0;   // errore: 's' non dichiarato
  end
endmodule
```
Il log dice: «Identifier 's' has not been declared yet».

**Correzione** (🧩):
1. `s` va scritto `sel`.
2. A, B e sel ricevono **valori** dentro `initial`, quindi vanno dichiarati `reg`: alle net si assegna solo un driver.

```verilog
reg [15:0] A, B;  reg sel;  wire [15:0] Y;
```

## Trappole

- Niente `;` dopo `endmodule`.
- Nomi sbagliati: il linguaggio è case-sensitive e c'è la dichiarazione implicita.
- Un `wire` assegnato in un `initial`: serve `reg`.

## Fonti

- [[verilog-parte-1]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
