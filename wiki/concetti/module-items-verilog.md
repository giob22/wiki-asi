---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modulo-verilog", "tipi-di-dato-verilog"]
fonti_pdf: ["Lez007_Verilog01.pdf#page=39", "Lez007_Verilog01.pdf#page=47", "Lez007_Verilog02.pdf#page=2", "Lez007_Verilog02.pdf#page=5"]
---

# Module item, continuous assign e istanze

## Definizione

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=39]] – [[Lez007_Verilog01.pdf#page=45]]

I **module item** descrivono la funzionalità del circuito dentro un modulo. Alcuni tipi non si usano mai per la sintesi e non sono trattati nel corso. I 5 tipi mostrati:

| Tipo | Cosa fa | Esempio (🧩) |
|---|---|---|
| **Continuous assign** | assegna un **driver** a una net. **Da preferire sempre**, ma **solo per logica combinatoria** | `assign y = a & b;` |
| **Module instance** | aggiunge un **sotto-modulo** alla gerarchia (per es. `b_op` definito in un altro file) | `b_op inst1 (B, zero, invert, B1);` |
| **Procedural description** | descrive una **sequenza di eventi**; è l'**unico item per i registri** e assegna valori alle variabili. A volte semplifica la logica combinatoria; si usa nei testbench | `always @(posedge clk) q <= d;` |
| **Gate e UDP instance** | come un'istanza, ma di **oggetti predefiniti** del linguaggio; raramente usato per la sintesi | `and g1 (y, a, b);` |
| **Generate** | generazione **parametrica** di codice (lezioni future) | — |

✍️ Appunto di p.40 sulla descrizione procedurale: «viola il funzionamento combinatorio». 🧩 Va letto così: la procedura si scrive come una sequenza, ma la sintesi ne ricava comunque un circuito, combinatorio o con registri ([[descrizione-procedurale-verilog]]).

## Spiegazione

### Continuous assign
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=46]], [[Lez007_Verilog01.pdf#page=47]]

```verilog
assign netname = expression;
```
L'espressione contiene net, variabili, operatori e costanti ([[numeri-e-operatori-verilog]]). Esempio della slide, nel blocco aritmetico:
```verilog
assign T = A * B;     // il moltiplicatore che pilota il filo T
```
✍️ Appunti: p.46 «l'espressione descrive il comportamento ingresso-uscita»; p.47 una costante è «un valore di un bit bloccato a 0 o 1».
🧩 T è a 16 bit come A e B, quindi riceve solo i 16 bit bassi del prodotto: per tenerlo intero servirebbero 32 bit ([[verilog-datapath-larghezza-dei-bit]]).

### Module instance
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=2]] – [[Lez007_Verilog02.pdf#page=5]]

```
<module name> <instance name> (<port connections>);
```
- **module name:** un modulo già dichiarato in un file del progetto.
- **instance name:** **unico** nel modulo corrente. Lo stesso modulo si può istanziare più volte, con nomi diversi.
- Le porte si collegano:
  - **per posizione**, «veloce ma inaffidabile», nell'ordine della dichiarazione del modulo;
  - **per nome**, più affidabile: `.porta_del_modulo(segnale_corrente)`.

```verilog
module b_op (myB, myZ, myI, Y);  /* ... */  endmodule

b_op inst1 (B, zero, invert, B1);                              // per posizione
b_op inst1 (.myB(B), .myZ(zero), .myI(invert), .Y(B1));         // per nome
```
🧩 Se cambia l'ordine delle porte di `b_op`, la versione per posizione collega i segnali sbagliati senza dare errori.

![[lez007b-verilog-p5-connessione-per-nome.png]]
*Figura di Lez007_Verilog02 p.5: `.Y(B1)` collega la porta Y di b_op al segnale B1 di myModule.*

> 🎯 Esame: i tipi di item; continuous assign solo combinatorio; istanze, collegamento per posizione e per nome.

## Connessioni

- [[descrizione-procedurale-verilog]]: la descrizione procedurale in dettaglio.
- [[progettazione-gerarchica]]: le istanze costruiscono la gerarchia.

## Fonti

- [[verilog-parte-1]], [[verilog-parte-2]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
