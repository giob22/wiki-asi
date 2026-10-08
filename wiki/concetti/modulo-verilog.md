---
tipo: concetto
importanza_esame: alta
prerequisiti: ["verilog", "struttura-progetto-verilog"]
fonti_pdf: ["Lez007_Verilog01.pdf#page=10", "Lez007_Verilog01.pdf#page=11", "Lez007_Verilog01.pdf#page=12", "Lez007_Verilog01.pdf#page=14", "Lez007_Verilog01.pdf#page=15", "Lez007_Verilog01.pdf#page=16", "Lez007_Verilog01.pdf#page=17", "Lez007_Verilog01.pdf#page=18", "Lez007_Verilog01.pdf#page=19", "Lez007_Verilog01.pdf#page=20", "Lez007_Verilog01.pdf#page=21", "Lez007_Verilog01.pdf#page=22", "Lez007_Verilog01.pdf#page=37"]
---

# Il modulo Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=10]], [[Lez007_Verilog01.pdf#page=11]]

Il **`module`** è il container Verilog che descrive un blocco di circuito; può essere sintetizzabile ([[struttura-progetto-verilog]]). Struttura di riferimento:

```verilog
module <name> ( <I/O ports list> );
<parameters declaration>
<I/O ports declaration>
<internal signals declaration>
<task/functions/variables>

<module item 1>
<module item 2>
…

endmodule
```

- In rosso grassetto la slide mette le **parole riservate** (`module`, `endmodule`) e la punteggiatura obbligatoria (le parentesi e il `;` della prima riga).
- **Dopo `endmodule` non va il `;`** ([[Lez007_Verilog01.pdf#page=11]]).

✍️ Appunti, [[Lez007_Verilog01.pdf#page=13]] (da verificare): «devo descrivere il circuito con le regole del linguaggio».

## Spiegazione

### L'esempio delle slide: il blocco aritmetico dell'ALU
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=12]]

Tutte le slide sul modulo usano lo stesso schema, che è il **blocco aritmetico (Aritm) dell'ALU** del microcontrollore della Lez002 ([[progettazione-gerarchica]], [[Lez002-TecnicheDiProgetto.pdf#page=19]]).
- **T** = A × B: un moltiplicatore fra A e B, 16 bit.
- **S** = A + B1 + c: un sommatore, con B1 a 16 bit e il riporto c.
- **B1**: lo produce il blocco **`b_op`** a partire da B, con i comandi `zero` e `invert`.
- **Z**: un multiplexer comandato da **m** sceglie fra T (ingresso 1) e S (ingresso 0).

✍️ Appunti di [[Lez007_Verilog01.pdf#page=12]] (da verificare): «unità di calcolo di un calcolatore».

![[lez007-verilog-p12-module-porte-io.png]]
*Figura di [[Lez007_Verilog01.pdf#page=12]]: a sinistra la struttura del modulo, a destra lo schema del blocco aritmetico. Il riquadro spiega le porte I/O: «i segnali usati per collegare il modulo ad altri moduli; nell'esempio A, B, Z, zero, invert, c, m».*

### Le parti del modulo, una per una

| Parte | Cosa contiene | Nell'esempio | Esempio di codice |
|---|---|---|---|
| **lista delle porte** e **dichiarazione delle porte I/O** [[Lez007_Verilog01.pdf#page=12]], [[Lez007_Verilog01.pdf#page=14]] | i **segnali che collegano il modulo agli altri moduli**. La dichiarazione aggiunge i dettagli: **direzione**, **numero di bit**, **informazione aritmetica** (per esempio `signed`) | A, B, Z, zero, invert, c, m | `module myModule (A,B,c,zero,invert,m,Z);` poi `input signed [15:0] A, B;` e `output [15:0] Z;` |
| **dichiarazione dei segnali interni** [[Lez007_Verilog01.pdf#page=15]] | i segnali **calcolati dentro il modulo**. **Nessuna direzione**; numero di bit e informazione aritmetica sì | B1, T, S | `wire [15:0] B1;` · `wire signed [15:0] S, T;` |
| **module item** [[Lez007_Verilog01.pdf#page=16]] – [[Lez007_Verilog01.pdf#page=17]] | la **circuiteria interna**: descrive la funzionalità dei blocchi interni e come sono collegati ai segnali | moltiplicatore, `b_op`, sommatore, MUX | `assign T = A * B;` (moltiplicatore) · `assign Z = m ? T : S;` (mux) |
| **parametri** [[Lez007_Verilog01.pdf#page=19]] | permettono di cambiare il **numero di bit** dei segnali, il **numero di livelli di pipeline**, l'**uso selettivo** di un module item, ecc. Si possono **cambiare quando il modulo viene usato** in un livello superiore della gerarchia | — | `parameter N = 16;` e, nell'istanza, `sommatore #(.N(8)) u2 (a, b, s);` → 8 bit invece di 16 |
| **task / funzioni / variabili** [[Lez007_Verilog01.pdf#page=20]] | **di solito non sintetizzabili**, si usano per la **simulazione** | — | `task prova(...); ... #10; $display(...); endtask` nel testbench (esempio completo più sotto) |

✍️ Appunti (da verificare):
- [[Lez007_Verilog01.pdf#page=14]]: la dichiarazione delle porte è «ciò che si dichiara dei segnali in ingresso e uscita». Su `b_op`: «altro modulo visto come scatola».
- [[Lez007_Verilog01.pdf#page=18]], accanto ai parametri: «definire dei parametri che mi permettono di configurare il circuito ma non modificare l'architettura».
- [[Lez007_Verilog01.pdf#page=20]], su task/funzioni: «esistono per simulare il circuito → non sono da utilizzare per descrivere il circuito, è un approccio scorretto».

> ⚠️ Possibile contraddizione: l'appunto di [[Lez007_Verilog01.pdf#page=18]] dice che i parametri «non modificano l'architettura», ma la slide [[Lez007_Verilog01.pdf#page=19]] dice che possono cambiare il **numero di livelli di pipeline** e l'**uso selettivo** di un item, cioè la struttura del circuito. 🧩 Il senso più probabile: il parametro non cambia il **codice** del modulo, ma può cambiare il circuito generato.

![[lez007-verilog-p19-module-parametri.png]]
*Figura di [[Lez007_Verilog01.pdf#page=19]]: la freccia dai parametri al riquadro: «Can be used to change: the number of bits of signals, number of pipeline levels, selective use of a module item, etc. Can be changed when the module is used within the project hierarchy».*

### Esempi: parametri
> 🧩 Esempi miei; 📚 sintassi IEEE 1364-2001 (le slide non mostrano il codice dei parametri)

**Dichiarare un parametro.** Un sommatore scritto una volta per un numero di bit qualsiasi:
```verilog
module sommatore (A, B, S);
  parameter N = 16;              // valore di default: 16 bit
  input  [N-1:0] A, B;           // la larghezza dipende da N
  output [N-1:0] S;
  assign S = A + B;
endmodule
```

**Cambiarlo quando si istanzia il modulo** («can be changed when the module is used within the project hierarchy»):
```verilog
sommatore              u1 (a16, b16, s16);   // N di default: 16 bit
sommatore #(.N(8))     u2 (a8,  b8,  s8);    // stesso modulo, 8 bit
sommatore #(.N(32))    u3 (a32, b32, s32);   // stesso modulo, 32 bit
```
Il codice di `sommatore` è uno solo, ma la sintesi produce tre circuiti diversi. È il senso dell'appunto di p.18: il parametro non cambia il **codice**, ma cambia il **circuito**.

**Stile Verilog-2001**, con il parametro nell'intestazione (equivalente):
```verilog
module sommatore #(parameter N = 16) (input [N-1:0] A, B, output [N-1:0] S);
  assign S = A + B;
endmodule
```

**Il parametro scende nella gerarchia:**
```verilog
module myModule (A, B, c, zero, invert, m, Z);
  parameter W = 16;
  input  signed [W-1:0] A, B;
  ...
  b_op #(.W(W)) u_bop (B, zero, invert, B1);   // anche b_op prende la larghezza W
endmodule
```

### Esempio: task e funzioni
> 💡 Regole complete di task e funzioni (differenze, argomenti, `automatic`) in [[task-e-funzioni-verilog]] (Lez007_Verilog03).

> 🧩 Esempio mio; 📚 sintassi IEEE 1364. La slide: «usually non-synthesizable, used for simulation purposes» ([[Lez007_Verilog01.pdf#page=20]])

```verilog
module tb_sommatore;
  reg  [7:0] A, B;
  wire [7:0] S;
  sommatore #(.N(8)) dut (A, B, S);

  task prova (input [7:0] x, input [7:0] y);   // task: una sequenza di passi
    begin
      A = x;  B = y;
      #10;                                      // aspetta 10 unità di tempo
      if (S !== x + y) $display("ERRORE: %d + %d = %d", x, y, S);
    end
  endtask

  initial begin
    prova(8'd3, 8'd4);       // ogni chiamata applica un vettore di test e controlla
    prova(8'd200, 8'd50);
  end
endmodule
```
Ritardi e system task sono spiegati in [[descrizione-procedurale-verilog]] e [[system-task-verilog]]. Il task usa ritardi (`#10`) e stampe (`$display`): serve a scrivere il testbench in modo compatto, non a descrivere hardware. È il «non utilizzare per descrivere il circuito» degli appunti di p.20.

### I module item sono istruzioni concorrenti
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=18]]

**L'ordine in cui si descrivono gli item NON deve cambiare la funzionalità del circuito: sono istruzioni concorrenti.**

🧩 **Perché.** In C le istruzioni si eseguono una dopo l'altra. In un circuito tutti i blocchi funzionano **nello stesso momento**: il moltiplicatore e il sommatore calcolano in parallelo. Ogni item descrive un pezzo di hardware sempre presente, quindi scrivere prima il sommatore o prima il moltiplicatore produce lo stesso circuito. Per esempio queste due righe sono equivalenti in qualunque ordine:
```verilog
assign T = A * B;        // moltiplicatore
assign Z = m ? T : S;    // multiplexer: usa T anche se T è "definito" sopra o sotto
```

### Il modulo dell'esempio, dichiarazioni comprese
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=37]]

```verilog
module myModule ( A,B,c,zero,invert,m ,Z);
input signed [15:0] A, B;
input zero, invert, c, m;
output [15:0] Z;
wire [15:0] B1;
wire signed [15:0] S, T;
<module item 1>
<module item 2>
…
endmodule
```

Le regole della dichiarazione sono in [[tipi-di-dato-verilog]].

![[figura-verilog-modulo-e-schema.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_verilog.py`): a sinistra il codice di [[Lez007_Verilog01.pdf#page=37]] e [[Lez007_Verilog01.pdf#page=46]], a destra lo schema di [[Lez007_Verilog01.pdf#page=12]], con lo stesso colore per lo stesso ruolo. Blu: le porte d'ingresso. Arancio: la porta d'uscita Z. Verde: i segnali interni B1, T, S, che collegano un blocco all'altro. Viola: i blocchi, cioè i module item. Le slide scrivono un solo item, `assign T = A * B;` ([[module-items-verilog]]).*

> 📚 Fonte esterna (Verilog-2001): esiste anche lo stile «ANSI», in cui direzione e tipo stanno nella lista delle porte, per esempio `module riporto_reg(input clk, a, b, c, output reg y);`. È quello usato in [[esempio-guidato-dal-codice-al-chip]]. Le slide usano lo stile con la lista dei nomi seguita dalle dichiarazioni: sono equivalenti.

### Commenti, spazi, maiuscole
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=21]], [[Lez007_Verilog01.pdf#page=22]]

- **Commenti** molto simili al C: `//` per una riga, `/* … */` per un blocco su più righe.
- Verilog è un linguaggio a **formato libero**: spazi, tabulazioni, a capo e salti pagina vengono **ignorati**.
- Verilog permette la **dichiarazione implicita** dei segnali, con parametri di default.
- Verilog è **case-sensitive**: `A` e `a` sono due segnali diversi. **Controllare sempre le dichiarazioni**, per evitare comportamenti imprevedibili.

🧩 **Perché la dichiarazione implicita è pericolosa:** un errore di battitura in un nome può creare un segnale nuovo invece di dare un errore. 📚 Lo standard crea implicitamente net a 1 bit solo in certi contesti, per esempio nelle connessioni delle porte. In altri casi un nome non dichiarato è un errore, come nella demo di [[Lez007_Verilog01.pdf#page=59]], dove `s` era scritto al posto di `sel` ([[verilog-modulo-e-testbench]]).

**Esempi** (🧩; 📚 IEEE 1364):

*Commenti e formato libero.* Le due versioni sono identiche per il compilatore:
```verilog
// commento su una riga
/* commento
   su più righe */
assign y = a & b;              // versione leggibile
assign    y=a
     &b ;                      // stessa istruzione: spazi e a capo ignorati
```

*Case-sensitive.* Tre segnali diversi:
```verilog
wire dato, Dato, DATO;         // per Verilog sono tre fili distinti
```

*Dichiarazione implicita con i parametri di default* (net `wire`, 1 bit, unsigned). Succede nei collegamenti di un'istanza e nel lato sinistro di un `assign`:
```verilog
module esempio (A, B, Y);
  input  [7:0] A, B;             // tipo omesso → wire (default): caso innocuo
  output [7:0] Y;
  wire   [7:0] somma;

  assign soma = A + B;           // ERRORE DI BATTITURA: "soma" non esiste
  assign Y = somma;
endmodule
```
Nessun errore di compilazione, al più un avviso:
1. Verilog crea `wire soma` a **1 bit**, e `A + B` viene troncato a 1 bit;
2. `somma`, quella vera, resta senza driver e vale **Z**;
3. quindi anche `Y` vale `zzzzzzzz`.

*Come proteggersi:*
```verilog
`default_nettype none          // da qui in poi niente dichiarazioni implicite:
                               // "soma" diventa un errore di compilazione
```
Con questa direttiva bisogna scrivere `wire` anche sulle porte.

> 🎯 Esame: struttura di un modulo; differenza fra porte e segnali interni; a cosa servono i parametri; perché task e funzioni non si usano per descrivere il circuito; perché l'ordine dei module item non conta.

## Perché importa

Il modulo è l'unità della gerarchia: ogni blocco dello schema RTL diventa un modulo o un item di un modulo ([[progettazione-gerarchica]]). È ciò che il programma di sintesi trasforma in netlist ([[flusso-di-progetto-semicustom]]).

## Connessioni

- [[struttura-progetto-verilog]]: il modulo come container.
- [[tipi-di-dato-verilog]]: come si dichiarano porte e segnali interni.
- [[module-items-verilog]]: cosa si scrive dopo le dichiarazioni.
- [[progettazione-gerarchica]]: lo schema dell'esempio viene dalla Lez002 p.19.
- [[livelli-di-astrazione]]: il modulo è una descrizione a livello RTL.

## Fonti

- [[verilog-parte-1]]
- [[Lez007_Verilog01.pdf#page=10]] – [[Lez007_Verilog01.pdf#page=22]], [[Lez007_Verilog01.pdf#page=37]]

_Aggiornato: 2026-10-06 — creazione da ingest Lez007_Verilog01.pdf_
_Aggiornato: 2026-10-07 — esempi di codice per ogni definizione_
_Aggiornato: 2026-10-07 — colonna di esempi nelle tabelle_
_Aggiornato: 2026-10-07 — collegamenti e integrazioni dalla Lez007_Verilog02 (parte 2)_
_Aggiornato: 2026-10-08 — collegamenti alla Lez007_Verilog03 (parte 3)_
