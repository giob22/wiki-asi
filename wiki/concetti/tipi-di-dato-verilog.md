---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modulo-verilog"]
fonti_pdf: ["Lez007_Verilog01.pdf#page=23", "Lez007_Verilog01.pdf#page=24", "Lez007_Verilog01.pdf#page=25", "Lez007_Verilog01.pdf#page=26", "Lez007_Verilog01.pdf#page=27", "Lez007_Verilog01.pdf#page=28", "Lez007_Verilog01.pdf#page=29", "Lez007_Verilog01.pdf#page=30", "Lez007_Verilog01.pdf#page=31", "Lez007_Verilog01.pdf#page=32", "Lez007_Verilog01.pdf#page=33", "Lez007_Verilog01.pdf#page=34", "Lez007_Verilog01.pdf#page=35", "Lez007_Verilog01.pdf#page=36", "Lez007_Verilog01.pdf#page=37", "Lez007_Verilog01.pdf#page=38"]
---

# Tipi di dato e dichiarazione dei segnali in Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=23]] – [[Lez007_Verilog01.pdf#page=25]]

I **tipi di dato** si usano per le **porte I/O** e per i **segnali interni** ([[modulo-verilog]]).
- La definizione dei tipi in Verilog **può confondere**: oltre alle regole, il progettista deve seguire **linee guida di buona pratica**, che valgono per il codice **sintetizzabile** ([[Lez007_Verilog01.pdf#page=23]]).
- **Insieme dei valori:** ogni segnale o variabile è costruito con **4 valori di base** ([[Lez007_Verilog01.pdf#page=24]]):
  - **0**: zero logico, condizione falsa;
  - **1**: uno logico, condizione vera;
  - **X**: valore logico **sconosciuto**;
  - **Z**: stato di **alta impedenza**.
- I segnali di un circuito sono di solito **vettori**; per i vettori l'insieme dei valori vale **per ogni bit**.

**Esempio dei 4 valori** (🧩; 📚 IEEE 1364):
```verilog
wire [3:0] v = 4'b10xz;            // un vettore: ogni bit ha il suo valore (1, 0, x, z)
reg  q;                            // mai assegnato: in simulazione vale x
wire [7:0] bus;
assign bus = en ? dato : 8'bz;     // con en = 0 il filo è scollegato: tutti i bit a z
```

✍️ Appunti di [[Lez007_Verilog01.pdf#page=24]] (da verificare): «il set di valori è quaternario ← non binario (come nel caso nominale) → per caratterizzare situazioni eccezionali».

**Due famiglie di tipi** ([[Lez007_Verilog01.pdf#page=25]]):

| | **Variabili** | **Net** |
|---|---|---|
| Cosa sono | **memorizzano valori**, come in un linguaggio di programmazione | **connessioni fisiche** fra nodi del circuito |
| Memoria | sì: possono rappresentare **memorie**; la variabile **tiene lo stato** del registro/flip-flop | **non memorizzano** valori |
| Cosa si assegna | **solo un valore** | **solo un driver**: un valore è vietato, serve un driver |
| Esempio (🧩) | `reg q;` e `always @(posedge clk) q <= d;`: a ogni fronte q prende il valore di d e lo tiene (con d = 1 al fronte, q resta 1 anche se poi d torna a 0) | `wire w;` e `assign w = a & b;`: con a = 1, b = 1 w vale 1; appena b va a 0 anche w va a 0, perché segue sempre la sua AND |

✍️ Appunti di [[Lez007_Verilog01.pdf#page=25]] (da verificare):
- le variabili «sono oggetti che caratterizzano memorie → non descrivono bene i nodi interni», «motivo per cui esistono le net»;
- per le net: «posso assegnare un driver, non un valore».

![[figura-verilog-valori-e-tipi.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_verilog.py`).*
- *A sinistra i 4 valori di un bit: 0 (nodo a massa), 1 (nodo a VDD), X (valore sconosciuto, per esempio un registro mai inizializzato o due driver in conflitto), Z (nessun driver: nodo aperto).*
- *A destra la differenza fra variabile e net. Alla variabile si assegna un valore, che resta memorizzato. La net è un filo: il suo valore è sempre quello del driver che la pilota.*

🧩 **Driver:** è la «sorgente» che impone il valore su un filo, per esempio l'uscita di una porta logica. Scrivere `assign w = a & b;` vuol dire collegare il filo `w` all'uscita di una AND: non si sta scrivendo un valore in `w`, si sta dicendo **chi lo pilota** ([[module-items-verilog]]).

Nelle procedure a una variabile si assegna un valore con `=` (bloccante) o `<=` (non bloccante): [[assegnamento-bloccante-e-non-bloccante]].

**Esempio: variabile e net** (🧩):
```verilog
wire w;                       // net
reg  r;                       // variabile

assign w = a & b;             // OK: alla net si assegna un DRIVER (una AND)
always @(posedge clk)
  r <= a & b;                 // OK: alla variabile si assegna un VALORE, che resta memorizzato

// assign r = a & b;          // ERRORE: un reg non si pilota con assign
// always @(posedge clk) w <= a;  // ERRORE: a un wire non si assegna un valore
```

## Spiegazione

### La tabella dei tipi
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=26]] – [[Lez007_Verilog01.pdf#page=29]]

| Tipo | Gruppo | Nota | Valore di default | Uso ([[Lez007_Verilog01.pdf#page=27]] – [[Lez007_Verilog01.pdf#page=29]]) | Esempio (🧩) |
|---|---|---|---|---|---|
| `integer` | variabile | simulazione | X | solo codice **non sintetizzabile** | `integer i;` contatore di un ciclo nel testbench: `for (i = 0; i < 4; i = i + 1)` |
| `real` | variabile | simulazione | 0 | solo codice non sintetizzabile | `real r = 2.5;` un numero con la virgola |
| `time` | variabile | simulazione | X | solo codice non sintetizzabile | `time t;` e `t = $time;` dopo `#40` → t = 40 |
| `realtime` | variabile | simulazione | 0 | solo codice non sintetizzabile | `realtime rt = $realtime;` come time, ma con la virgola |
| **`reg`** | variabile | per i segnali; usabile **sia per memorie sia per logica combinatoria** | X | **usare solo questi per i segnali** | `reg [7:0] conteggio;` un registro a 8 bit (vale x finché non viene assegnato) |
| **`wire`** | net | per i segnali, **driver singolo**; per **logica combinatoria** | Z | **usare solo questi per i segnali** | `wire [7:0] somma;` e `assign somma = a + b;` (vale z se nessuno la pilota) |
| `tri` | net | driver multipli | Z | **mai per l'RTL** | `tri bus;` una linea con più sorgenti, come un bus a tre stati |
| `supply0`, `supply1` | net | net di alimentazione | Z | mai per l'RTL | `supply0 gnd;` vale sempre 0 · `supply1 vdd;` vale sempre 1 |
| `tri0`, `tri1` | net | driver multipli con pull-down / pull-up | Z | mai per l'RTL | `tri1 linea;` se nessuno la pilota vale 1 invece di z |
| `wand`, `wor`, `trior`, `triand` | net | driver multipli con priorità fra valori logici | Z | mai per l'RTL | `wand w;` con due driver a 1 e 0 → w = 1 AND 0 = 0 |

✍️ Appunti di [[Lez007_Verilog01.pdf#page=28]] (da verificare), sui tipi «mai per l'RTL»: «servono più a basso livello; noi ci fermiamo ad un livello di astrazione più alto».

![[lez007-verilog-p26-tipi-di-dato-tabella.png]]
*Figura di [[Lez007_Verilog01.pdf#page=26]]: la tabella dei tipi. Nelle [[Lez007_Verilog01.pdf#page=27]] – [[Lez007_Verilog01.pdf#page=29]] le righe sono evidenziate a gruppi: «Use in non-synthesizable code» (integer, real, time, realtime), «Never use these for RTL» (tri, supply, tri0/1, wand…), «ONLY use these for signals» (reg, wire).*

🧩 **Perché i default sono diversi:**
- una **variabile** mai assegnata non ha un valore noto: **X**;
- una **net** senza driver è un filo scollegato: **Z**.

Se in simulazione compare X o Z su un segnale, di solito è un registro non inizializzato o un filo non collegato. Sono i «casi eccezionali» dell'appunto di [[Lez007_Verilog01.pdf#page=24]].

🧩 **Perché i tipi a driver multipli non si usano in RTL:** `tri`, `wand`, `wor` descrivono fili pilotati da più sorgenti, come i bus a tre stati. Sono dettagli del livello elettrico; nel livello RTL ogni segnale ha un solo driver ([[livelli-di-astrazione]]).

**Esempi dei tipi della tabella** (🧩; 📚 IEEE 1364):
```verilog
// solo simulazione (testbench)
integer i;                     // intero con segno, per contatori e cicli
real    t_ritardo = 2.5;       // numero reale
time    t;                     // istante della simulazione
initial begin
  for (i = 0; i < 4; i = i + 1) #10;   // ciclo nel testbench
  t = $time;                           // legge il tempo attuale (40)
end

// per i segnali RTL
reg  [7:0] conteggio;          // variabile: registro o logica in un blocco procedurale
wire [7:0] somma;              // net: filo pilotato da un assign o da un'istanza

// MAI in RTL: livello elettrico
supply0 gnd;                   // net fissa a 0 (massa)
supply1 vdd;                   // net fissa a 1 (alimentazione)
tri     linea_bus;             // net con più driver (bus a tre stati)
```

### La dichiarazione di un segnale
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=30]] – [[Lez007_Verilog01.pdf#page=36]]

```
<direction> <type> <arithmetic> <vector range> <name> <array range>
```

| Campo | Valori | Significato | Esempio (🧩) |
|---|---|---|---|
| **direction** [[Lez007_Verilog01.pdf#page=31]] | `input` / `output` / `inout` | `input`: **assegnamento vietato**. `output`: **lettura vietata**. `inout`: lettura e assegnamento permessi. **Solo per le porte I/O** | `input [7:0] a;` si legge e basta · `output [7:0] y;` si assegna · `inout [7:0] bus;` pin bidirezionale |
| **type** [[Lez007_Verilog01.pdf#page=32]] | `reg` / `wire` / omesso | se omesso **equivale a `wire`** | `input a;` = `input wire a;` · `output reg q;` uscita di tipo variabile |
| **arithmetic** [[Lez007_Verilog01.pdf#page=33]] | `signed` / omesso | `signed`: **complemento a 2**; omesso: **unsigned** | gli stessi bit `4'b1111`: `wire [3:0] u` vale 15, `wire signed [3:0] s` vale −1 (= −8+4+2+1) |
| **vector range** [[Lez007_Verilog01.pdf#page=34]] | `[MSB:LSB]` / omesso | omesso: **un solo bit**. Altrimenti un vettore, i cui bit sono indicizzati con interi da MSB a LSB | `wire c;` 1 bit · `wire [7:0] d;` 8 bit, d[7] il più significativo · con d = 8'b1000_0001, d[7] = 1 e d[0] = 1 |
| **name** [[Lez007_Verilog01.pdf#page=35]] | stringa | non può iniziare con `$` né con un numero; niente spazi; case-sensitive | validi: `segnale_1`, `_x`, `A1` · non validi: `1segnale`, `$x`, `mio segnale` · `clk` e `Clk` sono due segnali diversi |
| **array range** [[Lez007_Verilog01.pdf#page=36]] | `[MSB:LSB]` / omesso | per le **memorie**; da evitare per i segnali semplici; «more in future lessons» | `reg [7:0] mem [0:255];` 256 parole da 8 bit = 2048 bit · `mem[3]` è la parola di indirizzo 3 |

✍️ Appunti di [[Lez007_Verilog01.pdf#page=36]] (da verificare): `signed` → «complemento a 2»; omesso → «numero naturale».

> 📚 Fonte esterna (standard IEEE 1364): nello standard la lettura di una porta `output` dentro il modulo è ammessa. 🧩 La regola della slide «reading forbidden» va presa come **buona pratica**: per riusare il valore di un'uscita conviene usare un segnale interno e assegnarlo all'uscita.

**Esempi dei campi della dichiarazione** (🧩):
```verilog
// direction
input  [7:0] dato_in;          // si legge, non si assegna
output [7:0] dato_out;         // si assegna (buona pratica: non si legge)
inout  [7:0] bus;              // si legge e si assegna: per pin bidirezionali

// type: omesso = wire
input  a;                      // equivale a: input wire a;
output reg q;                  // uscita di tipo variabile (stile Verilog-2001)

// arithmetic: stessi bit, significato diverso
wire        [3:0] u = 4'b1111; // unsigned: vale 15
wire signed [3:0] s = 4'b1111; // signed (complemento a 2): vale -1
wire c1, c2;
assign c1 = (u < 0);           // 0: 15 non è minore di 0
assign c2 = (s < 0);           // 1: -1 è minore di 0
```
Calcolo: 1111 in complemento a 2 vale $-2^3 + 2^2 + 2^1 + 2^0 = -8 + 4 + 2 + 1 = -1$.

**Il vettore** ([[Lez007_Verilog01.pdf#page=34]]):
- MSB può essere **minore o maggiore** di LSB.
- **Buona pratica:** LSB = 0 e MSB > 0, cioè `[N-1:0]`.
- **Nota:** il bit con indice MSB è **sempre** il più significativo, qualunque siano i valori di MSB e LSB.

🧩 **Esempio:** `wire [15:0] B1;` è un vettore di 16 bit, B1[15] il più significativo e B1[0] il meno significativo. Con `wire [0:15] X;` il più significativo sarebbe X[0]: è lecito ma va evitato, per non confondersi.

**Esempi di nomi** (🧩, regole di [[Lez007_Verilog01.pdf#page=35]]):
```verilog
wire segnale_1, _interno, A1;  // validi
// wire 1segnale;              // NON valido: inizia con un numero
// wire $x;                    // NON valido: inizia con $
// wire mio segnale;           // NON valido: contiene uno spazio
wire Clk, clk;                 // validi ma DIVERSI (case-sensitive)
```

**Esempio di array** (🧩; le slide rimandano alle prossime lezioni):
```verilog
reg [7:0] mem [0:255];         // memoria: 256 parole (array range [0:255]) da 8 bit (vector range [7:0])
wire [7:0] parola;
assign parola = mem[3];        // legge la parola di indirizzo 3
```
Il **vector range** dice quanti bit ha un elemento, l'**array range** quanti elementi ci sono.

![[lez007-verilog-p34-vector-range.png]]
*Figura di [[Lez007_Verilog01.pdf#page=34]]: lo schema dei campi della dichiarazione, con le note sul vector range.*

### L'esempio dichiarato
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=37]]

```verilog
module myModule ( A,B,c,zero,invert,m ,Z);
input signed [15:0] A, B;      // porte: 16 bit, complemento a 2
input zero, invert, c, m;      // porte: 1 bit, wire (tipo omesso), unsigned
output [15:0] Z;               // porta d'uscita: 16 bit, wire, unsigned
wire [15:0] B1;                // segnale interno: niente direzione
wire signed [15:0] S, T;       // segnali interni con segno
```
🧩 I commenti sono miei. Si legge campo per campo:
- `input signed [15:0] A` = direzione input, tipo omesso (quindi wire), aritmetica signed, vettore 15..0, nome A, nessun array;
- i segnali interni non hanno direzione, come detto a [[Lez007_Verilog01.pdf#page=15]].

![[lez007-verilog-p37-dichiarazione-segnali-esempio.png]]
*Figura di [[Lez007_Verilog01.pdf#page=37]]: lo schema dei campi, il codice di myModule e lo schema del blocco aritmetico.*

### Stringhe
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=38]]

- Verilog **non ha un tipo stringa esplicito**.
- Una stringa si memorizza in una variabile `reg` con un **numero opportuno di bit**.
- Le **virgolette** `" "` delimitano la stringa.

```verilog
// this is a string with 4 characters
reg [4*8:1] myString;
myString = "abcd";
```

#### Derivazione — quanti bit e quale contenuto
**Fonte:** [[Lez007_Verilog01.pdf#page=38]] (esempio senza calcolo)
> 🧩 Derivazione mia

$$
\begin{aligned}
\text{bit} &= 4 \text{ caratteri} \times 8\ \text{bit/carattere} = 32 && \text{1 carattere ASCII = 8 bit} \\
[4\cdot8:1] &= [32:1] && \text{indici da 32 a 1: } 32-1+1 = 32 \text{ bit}
\end{aligned}
$$
📚 Codici ASCII: a = 0x61, b = 0x62, c = 0x63, d = 0x64. Il primo carattere va nei bit più significativi, quindi `myString` = 0x61626364: myString[32:25] = 0x61 ('a'), …, myString[8:1] = 0x64 ('d').
**Sanity check:** 4 byte = 32 bit, coerente con il range.

> 🎯 Esame: i 4 valori logici; variabili e net, e quando usare `reg` e `wire`; perché `integer`/`real` non sono sintetizzabili; i campi della dichiarazione; `signed` e complemento a 2; `[MSB:LSB]`.

## Perché importa

Una dichiarazione Verilog fissa tre proprietà dell'hardware: quanti fili sono (`[15:0]`), come si interpretano i numeri (`signed`) e se un segnale è un collegamento (`wire`) o un elemento che tiene un valore (`reg`). Sbagliarle cambia il circuito sintetizzato.

Gli array e le memorie, annunciati a p.36, sono trattati nella parte 3: [[array-e-memorie-verilog]].

## Connessioni

- [[modulo-verilog]]: dove stanno le dichiarazioni.
- [[module-items-verilog]]: a una net si assegna un driver con `assign`; le variabili si assegnano nella descrizione procedurale.
- [[latch-e-flip-flop]]: la variabile «tiene lo stato del registro/flip-flop» ([[Lez007_Verilog01.pdf#page=25]]).
- [[numeri-e-operatori-verilog]]: `signed` cambia il significato di operatori e shift.

## Fonti

- [[verilog-parte-1]]
- [[Lez007_Verilog01.pdf#page=23]] – [[Lez007_Verilog01.pdf#page=38]]

_Aggiornato: 2026-10-06 — creazione da ingest Lez007_Verilog01.pdf_
_Aggiornato: 2026-10-07 — esempi di codice per ogni definizione_
_Aggiornato: 2026-10-07 — colonna di esempi nelle tabelle_
_Aggiornato: 2026-10-07 — collegamenti e integrazioni dalla Lez007_Verilog02 (parte 2)_
_Aggiornato: 2026-10-08 — collegamenti alla Lez007_Verilog03 (parte 3)_
