---
tipo: concetto
importanza_esame: alta
prerequisiti: ["verilog", "struttura-progetto-verilog"]
fonti_pdf: ["Lez007_Verilog01.pdf#page=10", "Lez007_Verilog01.pdf#page=22"]
---

# Il modulo Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=10]], [[Lez007_Verilog01.pdf#page=11]]

```verilog
module <name> ( <I/O ports list> );
<parameters declaration>
<I/O ports declaration>
<internal signals declaration>
<task/functions/variables>

<module item 1>
<module item 2>
…
endmodule              // nessun ; dopo endmodule
```

## Spiegazione

### Le parti del modulo
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=12]] – [[Lez007_Verilog01.pdf#page=20]]

L'esempio di tutte le slide è il **blocco aritmetico dell'ALU** della Lez002 ([[progettazione-gerarchica]]): T = A × B, S = A + B1 + c, B1 da `b_op`, e un mux comandato da m che sceglie fra T e S.

| Parte | Cosa contiene | Nell'esempio |
|---|---|---|
| **porte I/O** | i segnali che collegano il modulo agli altri moduli: direzione, bit, aritmetica (`signed`) | A, B, Z, zero, invert, c, m |
| **segnali interni** | segnali calcolati nel modulo, **senza direzione** | B1, T, S |
| **module item** | la circuiteria interna e i suoi collegamenti | moltiplicatore, `b_op`, sommatore, MUX |
| **parametri** | cambiano bit dei segnali, livelli di pipeline, uso selettivo di un item; si possono cambiare quando il modulo viene istanziato | — |
| **task / funzioni / variabili** | di solito **non sintetizzabili**, per la simulazione | — |

**Gli item sono istruzioni concorrenti:** l'ordine in cui si scrivono non cambia il circuito ([[Lez007_Verilog01.pdf#page=18]]). Tutti i blocchi funzionano insieme, come nell'hardware.

✍️ Appunti: p.12 «unità di calcolo di un calcolatore»; p.14 su b_op «altro modulo visto come scatola»; p.18 i parametri «configurano il circuito ma non modificano l'architettura»; p.20 task e funzioni «esistono per simulare il circuito, non per descriverlo».

**Esempio di parametro** (🧩):
```verilog
module sommatore (A, B, S);
  parameter N = 16;
  input  [N-1:0] A, B;
  output [N-1:0] S;
  assign S = A + B;
endmodule

sommatore #(.N(8)) u1 (a8, b8, s8);   // istanza a 8 bit dello stesso modulo
```
Il codice resta lo stesso, il circuito sintetizzato no.

### L'esempio dichiarato
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=37]]

```verilog
module myModule ( A,B,c,zero,invert,m ,Z);
input signed [15:0] A, B;
input zero, invert, c, m;
output [15:0] Z;
wire [15:0] B1;
wire signed [15:0] S, T;
<module item 1>
…
endmodule
```

![[figura-verilog-modulo-e-schema.svg]]
*🧩 Figura mia: il codice e lo schema con lo stesso colore per lo stesso ruolo. Porte d'ingresso in blu, uscita in arancio, segnali interni in verde, module item in viola.*

### Commenti, formato, maiuscole
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=21]], [[Lez007_Verilog01.pdf#page=22]]

- Commenti come in C: `//` e `/* … */`.
- **Formato libero:** spazi e a capo vengono ignorati.
- **Dichiarazione implicita** dei segnali, con parametri di default: net a 1 bit.
- **Case-sensitive:** `A` e `a` sono segnali diversi. Controllare sempre le dichiarazioni.

🧩 La dichiarazione implicita è pericolosa. Un errore di battitura come `assign soma = A + B;`, con `somma` dichiarata, crea un filo `soma` da 1 bit e lascia `somma` senza driver.

> 🎯 Esame: struttura del modulo; porte e segnali interni; parametri; perché l'ordine degli item non conta.

## Connessioni

- [[tipi-di-dato-verilog]], [[module-items-verilog]], [[task-e-funzioni-verilog]]

## Fonti

- [[verilog-parte-1]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
