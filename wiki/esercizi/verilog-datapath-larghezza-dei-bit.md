---
tipo: esercizio
argomento: "Verilog: crescita dei bit in un datapath aritmetico (il neurone mostrato a lezione)"
difficoltà: media
---

# Datapath in Verilog: quanti bit servono (il neurone)

> 📄 Fonte: codice mostrato dal docente su EDA Playground a fine Lezione 8 (schermata in `raw/assets/lez007b-verilog-neurone-codice-prof.png`). Spiegazione mia (🧩).

## Metodo

- **Prodotto** n × m bit → **n + m** bit. **Somma** di due numeri a n bit → **n + 1** bit.
- In virgola fissa i bit frazionari si **sommano** nel prodotto. Scartare k bit bassi = dividere per $2^k$.

## Formule usate

- Part-select `outs[16 -: 10]` = `outs[16:7]` — [[numeri-e-operatori-verilog]]
- Registro con reset asincrono — [[controllo-di-flusso-verilog]]

## Casi svolti

### Caso 1 — Il neurone
Il codice del docente, con i refusi originali:
```verilog
module neurone(ck, arst, I1, I2, Y);
  input clk, arst;
  input signed [7:0] I1, I2;
  output reg [9:0] Y;
  wire signed [7:0] C1,C2;
  wire signed [15:0] outM1, outM2;
  wire signed [16:0] outs;
  wire signed [9:0] inReg;

  assign outs = outM1 +outM2;
  assign outM1 = I1*C1;
  assign outM2 = I2*C2;
  assign inReg = outs[16 -:10];

  always @ (posedge clk or posedge arts)
    if (arts) Y <= {(10){1'd0}};
    else      Y <= inReg;
endmodule
```
![[lez007b-verilog-neurone-codice-prof.png]]

**Cosa fa:** $Y \leftarrow I_1C_1 + I_2C_2$, cioè due moltiplicatori, un sommatore e un registro a 10 bit con reset asincrono.

**Perché 8 → 16 → 17 → 10 bit:**
1. **Prodotto:** (−128)·(−128) = 16384 = 2¹⁴, che non sta in 15 bit signed ma sta in **16**.
2. **Somma:** 16384 + 16384 = 32768 = 2¹⁵, che non sta in 16 bit signed ma sta in **17**.
3. **Uscita:** si leggono gli ingressi in virgola fissa **Q1.7**, cioè valore = intero/128. Allora:
   - i prodotti sono Q2.14;
   - la somma è Q3.14;
   - togliendo 7 bit (÷128) si torna a **7 bit frazionari** come gli ingressi, e restano **3 bit interi**: **Q3.7, 10 bit**.

   I 3 bit interi servono perché il risultato può arrivare a ±2.

**Esempio:** I1 = 0.5 (64), C1 = 0.75 (96), I2 = −0.25 (−32), C2 = 0.5 (64).
- outM1 = 6144 e outM2 = −2048, quindi outs = 4096;
- inReg = 4096/128 = 32, e 32/128 = **0.25**, cioè proprio 0.5·0.75 − 0.25·0.5.

**Caso peggiore:** tutti i valori a −1. Allora outs = 32768, inReg = 256, cioè 2.0: 256 non sta in 8 bit, ma sta in 10.

![[figura-verilog2-neurone-bit.svg]]
*🧩 Figura mia: larghezza di ogni bus e i 7 bit scartati.*

**Errori del codice:**
- `ck` invece di `clk`;
- `arts` invece di `arst`;
- `C1` e `C2` senza driver: vanno resi ingressi (o costanti).

### Caso 2 — Il testbench del neurone (correzione)
Errori trovati in simulazione:
- `wire` assegnati in un `initial`: servono `reg`;
- `8'd0.1`: i numeri con base non accettano decimali; in Q1.7, 0.1 si scrive 0.1·128 ≈ `8'sd13`;
- clock con un solo fronte.

```verilog
`timescale 1ns/1ps
module neurone_tb();
  reg clk1, arst1;
  reg signed [7:0] A, B, W1, W2;
  wire [9:0] Y1;
  neurone n(.clk(clk1), .arst(arst1), .I1(A), .I2(B), .C1(W1), .C2(W2), .Y(Y1));
  always #5 clk1 = ~clk1;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars;      // per vedere le forme d'onda in EPWave
    clk1 = 0; arst1 = 1;
    A = 8'sd64; B = 8'sd32; W1 = 8'sd13; W2 = 8'sd26;    // 0.5, 0.25, ≈0.1, ≈0.2
    #12 arst1 = 0;
    @(posedge clk1); #1;
    $display("Y = %d -> %f", $signed(Y1), $signed(Y1) / 128.0);   // Y = 13 -> 0.101562
    $finish;
  end
endmodule
```

## Trappole

- Risultati intermedi troppo stretti: si perde il prodotto o si va in overflow.
- `signed` dimenticato.
- `[16 -: 10]` (10 bit) confuso con `[16:10]` (7 bit).

## Fonti

- [[verilog-parte-2]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta; aggiunto il testbench corretto_
