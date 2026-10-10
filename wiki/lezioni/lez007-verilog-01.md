---
tipo: lezione
file_raw: "Lez007_Verilog01.pdf"
lezione: 7
pagine: "1-59"
---

# Lezione 7 — Verilog (parte 1)

> PDF: [[Lez007_Verilog01.pdf]]. Le slide non sono numerate: i numeri sono le pagine del PDF.

La prima parte su Verilog spiega che cos'è il linguaggio, come si organizza un progetto in file e moduli, come si dichiarano i segnali, quali sono i module item, e come si scrivono numeri e operatori. Le pp. 2 e 13 sono appunti a mano; altre annotazioni a mano sono sulle slide (✍️, da verificare).

---

## Verilog e SystemVerilog (pp. 2–4)

**Verilog** è un linguaggio di descrizione dell'hardware (HDL) con cui si scrive il livello **RTL** del circuito ([[lez002-tecniche-di-progetto|Lezione 2]]): registri più logica combinatoria, descritti come funzioni ingresso-uscita.

✍️ Appunti di p.2 (da verificare): «descrivere il circuito dal punto di vista funzionale → livello RTL»; schema COMB + REGISTRI; «sito edaplayground → mail universitaria».

![[lez007-verilog-p2-appunti-rtl-comb-registri.png]]
*✍️ Appunti di p.2: lo schema RTL disegnato a lezione.*

### Storia

| Anno | Evento |
|---|---|
| 1984 | linguaggio proprietario di Gateway Design Automation, per verifica e documentazione formale |
| 1990 | Cadence acquisisce Gateway |
| 1995 | versione pubblica (OVI, oggi Accellera); standard **IEEE 1364-1995** |
| 2001, 2005 | revisioni IEEE 1364-2001 e 1364-2005 |
| 2005 | Synopsys fornisce le estensioni per la verifica: **SystemVerilog** (IEEE P1800-2005) |
| 2009 | Verilog e SystemVerilog fusi in **IEEE 1800-2009**; ultimo aggiornamento IEEE 1800-2017 |

✍️ Appunti di p.3: nato come linguaggio per report, ma essendo una descrizione formale lo si usa per progettare; Verilog non ha le classi; nel corso si studia Verilog.

### Verilog e SystemVerilog

- SystemVerilog **include** Verilog.
- Verilog è **(quasi) sempre sintetizzabile**: il programma di sintesi lo trasforma in porte e registri.
- Le estensioni SystemVerilog servono (di solito) alla **verifica** o a **definizioni di sistema**.
- Estensioni dei file: `.v` (Verilog), `.sv` (SystemVerilog).

> 🎯 Esame: a quale livello si usa Verilog; differenza con SystemVerilog; cosa vuol dire sintetizzabile.

---

## Struttura di un progetto Verilog: file, container, gerarchia (pp. 5–9)

- Un progetto è fatto di **più file**, anche misti Verilog/SystemVerilog, **collegati** con **direttive di compilazione** o **script**.
- Si tengono **separate** le strutture **sintetizzabili** (per la sintesi) da quelle **non sintetizzabili** (per la simulazione).
- Ogni file è una lista di **container**, ognuno preceduto da eventuali direttive (che iniziano con `` ` ``, ASCII 96):

| Container | Linguaggio | Sintetizzabile? |
|---|---|---|
| `module` | Verilog | può esserlo |
| `program` | SystemVerilog | no |
| `interface` | SystemVerilog | di solito sì |

✍️ Appunti di p.5: due tipi di file (sintesi; simulazione/verifica/testing); per collegarli gli script danno «un'organizzazione migliore» delle direttive.

### Progettazione gerarchica

- La gerarchia serve a **progettare e verificare** più facilmente ([[lez002-tecniche-di-progetto|Lezione 2]]).
- È **indipendente dai file**: un modulo ne contiene un altro **istanziandolo**.
- **Top-level del circuito:** tutto ciò che contiene dev'essere sintetizzabile. **Top-level della simulazione:** il **testbench**, che contiene il circuito e lo pilota.
- Regole: container sintetizzabili e non in **file distinti**; **niente inclusioni annidate** (è il testbench o lo script a includere **tutti** i file); definire sempre il top-level; un testbench per ogni modulo da verificare.

![[lez007-verilog-p8-progettazione-gerarchica.png]]
*Figura di p.8: module 1 è il testbench (top-level della simulazione), module 2 è il top-level del circuito, che contiene module 3 e 4.*

> ⚠️ ✍️ L'appunto di p.8 dice «5 tipi di container ⇒ noi utilizzeremo solo il Module». Le slide ne nominano **3**. Probabilmente il «5» viene dai **5 tipi di module item** di p.40. Nel corso si usa solo `module`.

**Inclusioni annidate**, esempio (🧩): se `myModule.v` contiene `` `include "b_op.v" `` e anche il testbench include `b_op.v`, il modulo `b_op` viene compilato due volte, e il compilatore dà errore. Va incluso tutto **una sola volta**, nel testbench:
```verilog
// tb_myModule.sv
`include "b_op.v"
`include "myModule.v"
module tb_myModule; ... endmodule
```

> 🎯 Esame: file e container; gerarchia indipendente dai file; top-level del circuito e testbench.

---

## Il modulo Verilog (pp. 10–22)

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

### Le parti del modulo

L'esempio di tutte le slide è il **blocco aritmetico dell'ALU** della Lez002 ([[lez002-tecniche-di-progetto|Lezione 2]]): T = A × B, S = A + B1 + c, B1 da `b_op`, e un mux comandato da m che sceglie fra T e S.

| Parte | Cosa contiene | Nell'esempio |
|---|---|---|
| **porte I/O** | i segnali che collegano il modulo agli altri moduli: direzione, bit, aritmetica (`signed`) | A, B, Z, zero, invert, c, m |
| **segnali interni** | segnali calcolati nel modulo, **senza direzione** | B1, T, S |
| **module item** | la circuiteria interna e i suoi collegamenti | moltiplicatore, `b_op`, sommatore, MUX |
| **parametri** | cambiano bit dei segnali, livelli di pipeline, uso selettivo di un item; si possono cambiare quando il modulo viene istanziato | — |
| **task / funzioni / variabili** | di solito **non sintetizzabili**, per la simulazione | — |

**Gli item sono istruzioni concorrenti:** l'ordine in cui si scrivono non cambia il circuito. Tutti i blocchi funzionano insieme, come nell'hardware.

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

- Commenti come in C: `//` e `/* … */`.
- **Formato libero:** spazi e a capo vengono ignorati.
- **Dichiarazione implicita** dei segnali, con parametri di default: net a 1 bit.
- **Case-sensitive:** `A` e `a` sono segnali diversi. Controllare sempre le dichiarazioni.

🧩 La dichiarazione implicita è pericolosa. Un errore di battitura come `assign soma = A + B;`, con `somma` dichiarata, crea un filo `soma` da 1 bit e lascia `somma` senza driver.

> 🎯 Esame: struttura del modulo; porte e segnali interni; parametri; perché l'ordine degli item non conta.

---

## Tipi di dato e dichiarazione dei segnali in Verilog (pp. 23–38)

- Ogni bit vale **0**, **1**, **X** (valore sconosciuto) o **Z** (alta impedenza). I segnali sono di solito **vettori**, e i 4 valori valgono per ogni bit.
- Due famiglie di tipi:

| | **Variabili** (`reg`) | **Net** (`wire`) |
|---|---|---|
| Cosa sono | memorizzano un valore | connessioni fisiche fra nodi |
| Memoria | sì: tengono lo stato di registri e memorie | no |
| Cosa si assegna | **solo un valore** | **solo un driver** |

✍️ Appunti: p.24 «set di valori quaternario, per le situazioni eccezionali»; p.25 «alla net posso assegnare un driver, non un valore».

```verilog
wire w;  assign w = a & b;              // net: il driver è una AND
reg  r;  always @(posedge clk) r <= d;  // variabile: tiene il valore fra un fronte e l'altro
```

![[figura-verilog-valori-e-tipi.svg]]
*🧩 Figura mia: i 4 valori di un bit; variabile (valore memorizzato) e net (filo pilotato da un driver).*

### La tabella dei tipi

| Tipo | Gruppo | Default | Uso |
|---|---|---|---|
| `integer`, `time` | variabile | X | solo simulazione |
| `real`, `realtime` | variabile | 0 | solo simulazione |
| **`reg`** | variabile | X | **per i segnali**: memorie e logica combinatoria |
| **`wire`** | net | Z | **per i segnali**: logica combinatoria, driver singolo |
| `tri`, `supply0/1`, `tri0/1`, `wand`, `wor`, `triand`, `trior` | net | Z | **mai in RTL** (driver multipli, alimentazioni) |

Per i segnali RTL si usano **solo `reg` e `wire`**. ✍️ p.28: gli altri «servono più a basso livello».
🧩 I default si spiegano così: una variabile mai assegnata è sconosciuta (X), una net senza driver è scollegata (Z).

### La dichiarazione di un segnale

```
<direction> <type> <arithmetic> <vector range> <name> <array range>
```

| Campo | Valori | Significato |
|---|---|---|
| direction | `input` / `output` / `inout` | input: non si assegna; output: non si legge; inout: entrambe le cose. Solo per le porte |
| type | `reg` / `wire` / omesso | omesso = `wire` |
| arithmetic | `signed` / omesso | signed = complemento a 2; omesso = unsigned |
| vector range | `[MSB:LSB]` / omesso | omesso = 1 bit. Buona pratica: LSB = 0, MSB > 0. Il bit MSB è sempre il più significativo |
| name | stringa | non inizia con `$` né con un numero, niente spazi, case-sensitive |
| array range | `[MSB:LSB]` / omesso | per le memorie ([[lez007-verilog-03|Lezione 9]]) |

Esempio: `input signed [15:0] A, B;` sono due porte d'ingresso, `wire` (tipo omesso), a 16 bit, in complemento a 2. 🧩 Stessi bit, valore diverso: `4'b1111` vale 15 da unsigned e −1 da signed (−8 + 4 + 2 + 1).

### Stringhe

Non esiste un tipo stringa: una stringa si mette in un `reg` con 8 bit per carattere.
```verilog
reg [4*8:1] myString;      // 4 caratteri × 8 bit = 32 bit
myString = "abcd";
```

> 🎯 Esame: i 4 valori; variabili e net; perché `reg` e `wire`; i campi della dichiarazione; `signed`.

---

## Module item, continuous assign e istanze (pp. 39–47 e Lez007_Verilog02 pp. 2–5)

I **module item** descrivono la funzionalità del circuito dentro un modulo. Alcuni tipi non si usano mai per la sintesi e non sono trattati nel corso. I 5 tipi mostrati:

| Tipo | Cosa fa | Esempio (🧩) |
|---|---|---|
| **Continuous assign** | assegna un **driver** a una net. **Da preferire sempre**, ma **solo per logica combinatoria** | `assign y = a & b;` |
| **Module instance** | aggiunge un **sotto-modulo** alla gerarchia (per es. `b_op` definito in un altro file) | `b_op inst1 (B, zero, invert, B1);` |
| **Procedural description** | descrive una **sequenza di eventi**; è l'**unico item per i registri** e assegna valori alle variabili. A volte semplifica la logica combinatoria; si usa nei testbench | `always @(posedge clk) q <= d;` |
| **Gate e UDP instance** | come un'istanza, ma di **oggetti predefiniti** del linguaggio; raramente usato per la sintesi | `and g1 (y, a, b);` |
| **Generate** | generazione **parametrica** di codice (lezioni future) | — |

✍️ Appunto di p.40 sulla descrizione procedurale: «viola il funzionamento combinatorio». 🧩 Va letto così: la procedura si scrive come una sequenza, ma la sintesi ne ricava comunque un circuito, combinatorio o con registri ([[lez007-verilog-02|Lezione 8]]).

### Continuous assign

```verilog
assign netname = expression;
```
L'espressione contiene net, variabili, operatori e costanti. Esempio della slide, nel blocco aritmetico:
```verilog
assign T = A * B;     // il moltiplicatore che pilota il filo T
```
✍️ Appunti: p.46 «l'espressione descrive il comportamento ingresso-uscita»; p.47 una costante è «un valore di un bit bloccato a 0 o 1».
🧩 T è a 16 bit come A e B, quindi riceve solo i 16 bit bassi del prodotto: per tenerlo intero servirebbero 32 bit ([[lez007-verilog-02|Lezione 8]]).

### Module instance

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

---

## Numeri e operatori in Verilog (pp. 48–58)

### Numeri

```
<sign> <size> ' <representation base> <digits>
```
- **sign:** `-` oppure omesso.
- **size:** il **numero di bit**.
- **base:** `d`, `b`, `o`, `h`.
- `_` separa le cifre; cifre e base non distinguono maiuscole e minuscole.
- La size si può **omettere** quando la decide l'espressione.

```verilog
module myModule (y);
output wire [7:0] y;
assign y = -8'h1a;     // equivale a -8'b0001_1010 e a -8'd26
endmodule
```

**Derivazione** (🧩) di −8'h1a:
1. 1a₁₆ = 1·16 + 10 = 26, cioè 0001_1010.
2. Complemento a 2: si invertono i bit (1110_0101) e si aggiunge 1, quindi **1110_0110** = E6₁₆.
3. Verifica: −128 + 64 + 32 + 4 + 2 = −26 ✓.

✍️ Appunti di p.49: «cosa accade se non inserisco questo» (il segno meno). 🧩 Senza il meno y vale +26 = 0001_1010.

![[figura-verilog-numeri.svg]]
*🧩 Figura mia: il letterale scomposto e i passaggi bit per bit.*

### Categorie di operatori

Unari, binari o ternari: aritmetici (`+ - * / ** %`), relazionali (`> >= < <=`), logici, di riduzione, bitwise, di uguaglianza, condizionale, concatenazione/replica, bit-select e part-select, shift.

Esempi (🧩) con **A = 4'b1011** e **B = 4'b0110**:

| Categoria | Simboli | Risultato | Esempio |
|---|---|---|---|
| **Logici** | `!`, `&&`, <code>&#124;&#124;</code> | 1 bit: un vettore è vero se diverso da zero | `A && B` = 1 · `!A` = 0 |
| **Riduzione** (unari) | `&`, <code>&#124;</code>, `^`, `~&`, <code>~&#124;</code>, `~^` | 1 bit: l'operazione fra **tutti i bit** di A | `&A` = 0 · <code>&#124;A</code> = 1 · `^A` = 1 (tre 1) |
| **Bitwise** | `&`, <code>&#124;</code>, `^`, `~^` (binari); `~` (unario) | un vettore: bit per bit | `A & B` = 0010 · `A ^ B` = 1101 · `~A` = 0100 |
| **Uguaglianza** | `==`, `!=` (sconosciuto se ci sono x/z); `===`, `!==` (confrontano anche x e z) | 1 bit | `4'b10x1 == 4'b10x1` = x · `4'b10x1 === 4'b10x1` = 1 |
| **Condizionale** | `c ? e2 : e3` | e2 se c è vero, altrimenti e3 | `(A > B) ? A : B` = 1011 |
| **Concatenazione / replica** | `{e1, e2}` · `{n{e}}`, con n costante non negativa | un vettore | `{A, B}` = 1011_0110 · `{2{A}}` = 1011_1011 |
| **Bit-select / part-select** | `V[i]` · `V[a:b]` · `V[a +: n]` · `V[a -: n]` | bit o sotto-vettore, **senza invertire l'ordine** | `A[3]` = 1 · `A[3:2]` = 10 · `A[1 +: 2]` = A[2:1] = 01 |
| **Shift** | `<<`, `>>` (entrano 0); `<<<` (entrano 0); `>>>` (signed: entra l'MSB) | un vettore; operando destro sempre unsigned | con V = 1001_0110: `V >> 2` = 0010_0101; `V >>> 2` signed = 1110_0101 |

Esempio della slide di part-select: `assign Z = A[15:12];` equivale a `A[12 +: 4]` e ad `A[15 -: 4]`.

![[figura-verilog-operatori.svg]]
*🧩 Figura mia: gli esempi della tabella bit per bit.*

🧩 **Riduzione e bitwise usano lo stesso simbolo, ma con un numero diverso di operandi.**
- `|A` è **una** porta OR a 4 ingressi, che vale 1 se A ha almeno un 1.
- `A | B` sono **quattro** porte OR a 2 ingressi, una per bit.
- Usi tipici: `~|risultato` è il flag di zero, `^dato` è la parità.

**Attenzione:** `4'b0100 & 4'b0010` = 0000, mentre `4'b0100 && 4'b0010` = 1.

> 🎯 Esame: leggere `-8'h1a`; logici, riduzione e bitwise; `==` e `===`; part-select; shift logico e aritmetico.

---

## EDA Playground (p.59)

Un sito (edaplayground.com) per scrivere e **simulare Verilog/SystemVerilog dal browser**, usato a lezione. ✍️ Appunti: «sito edaplayground → mail universitaria», per la registrazione.

- Due riquadri: **`testbench.sv`** (simulazione) e **`design.sv`** (circuito). Pulsante **Run**; in basso il **Log** con gli errori.
- Il simulatore si sceglie a sinistra; nelle schermate delle lezioni compaiono Cadence Xcelium, Aldec Riviera e Synopsys VCS.
- **Forme d'onda:**
  1. scrivere nel testbench `$dumpfile("dump.vcd"); $dumpvars;`;
  2. spuntare **«Open EPWave after run»**;
  3. in EPWave cliccare «Get Signals» e aggiungere i segnali.

![[lez007-verilog-p59-foto-edaplayground.png]]
*Foto di p.59: la demo con il testbench `tb_LU`, il modulo `LU` e un errore nel log.*

---

## Verilog: modulo e testbench (esercizi)

### Metodo
1. **Porte:** i segnali che entrano ed escono, con direzione, bit e `signed`. **Segnali interni:** `wire` senza direzione.
2. **Un item per ogni blocco:** `assign` per la logica combinatoria, un'istanza per i sotto-moduli.
3. **Testbench:** un modulo senza porte. Gli ingressi pilotati dal testbench sono `reg`, le uscite del circuito `wire`.

### Caso 1 — Il blocco aritmetico dell'ALU
**Traccia** (p.12): dichiarare il modulo dello schema.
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
**Traccia** (foto di p.59): il docente scrive un modulo e un testbench; la simulazione dà un errore.
```verilog
module LU(A,B,sel,Y);
  input [15:0] A, B;
  input sel;
  output [15:0] Y;
  wire [15:0] mulY;
  assign mulY = A*B;
  assign Y = sel ? mulY : {(16){1'b0}};    // sel = 1: prodotto; sel = 0: 16 zeri
endmodule

module tb_LU;
  wire [15:0] A, B;
  wire sel;
  wire [15:0] Y;
  LU pippo(A,B,sel,Y);
  initial begin
    A <= 16'd0;  B <= 16'd0;  s <= 1'b0;   // errore: 's' non dichiarato
  end
endmodule
```
Il log dice: «Identifier 's' has not been declared yet». Le correzioni:
1. `s` va scritto `sel`;
2. A, B e sel ricevono **valori** dentro `initial`, quindi vanno dichiarati `reg`: a una net si assegna solo un driver.

```verilog
reg [15:0] A, B;  reg sel;  wire [15:0] Y;
```

### Trappole
- Niente `;` dopo `endmodule`.
- Nomi sbagliati: il linguaggio è case-sensitive e c'è la dichiarazione implicita.
- Un `wire` assegnato in un `initial`: serve `reg`.

_Aggiornato: 2026-10-10 — file unico per il PDF_
