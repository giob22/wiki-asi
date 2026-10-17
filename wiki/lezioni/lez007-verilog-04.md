---
tipo: lezione
file_raw: "Lez007_Verilog04.pdf"
lezione: 10
pagine: "1-29"
---

# Lezione 10 — Verilog (parte 4)

> PDF: [[Lez007_Verilog04.pdf]]. Le slide non sono numerate: i numeri sono le pagine del PDF. Annotazioni a mano sulle pp. 3, 5, 6, 16, 17; la p.29 è una pagina di appunti a mano (✍️, da verificare).

La quarta parte su Verilog presenta:
- gli **assegnamenti continui procedurali** (`assign`-`deassign`, `force`-`release`), utili in simulazione;
- i **ritardi** sulle istruzioni, sugli assegnamenti e sulle net, con cui si modellano i ritardi delle celle;
- le **descrizioni riconfigurabili**: un solo codice Verilog che produce gerarchie diverse, con le **direttive di compilazione**, i **parametri** e i costrutti **generate**.

---

## 1. Assegnamento continuo procedurale (p.2)

Verilog ha due modi per eseguire un **assegnamento continuo dentro una procedura**:
- **non si usano per descrivere circuiti**, ma possono servire in **simulazione**;
- **`assign` – `deassign`:** si applica alle **variabili**. Si usa quando più procedure concorrenti assegnano la stessa variabile;
- **`force` – `release`:** si applica sia alle **variabili** sia alle **net**. È utile soprattutto quando bisogna cambiare il valore di una **net** dentro una procedura (normalmente a una net non si può assegnare un valore in una procedura);
- entrambi i metodi **scavalcano** gli altri assegnamenti, finché l'assegnamento continuo procedurale resta attivo.

---

## 2. assign – deassign (p.3)

Dentro una procedura si può eseguire un assegnamento continuo su una **variabile**. **Ogni altro assegnamento** fatto a quella variabile in qualunque altra procedura viene **scavalcato** dall'assegnamento continuo, **finché non si esegue un `deassign`**.

Esempio: un flip-flop D con reset e set asincroni.
```verilog
module dff (d, ck, q, arst, aset);
input d, ck, arst, aset;
output reg q;

always @ (posedge ck)
begin
  q <= d;                  // funzionamento normale: campiona d sul fronte
end

always @ (arst or aset)
begin
  if (arst)
    assign q = 1'b0;       // reset: forza q a 0
  else if (aset)
    assign q = 1'b1;       // set: forza q a 1
  else
    deassign q;            // né reset né set: q torna al primo always
end
endmodule
```
Come funziona:
- il primo `always` è il registro: sul fronte di salita copia d in q;
- il secondo `always` si risveglia quando cambiano arst o aset:
  - se arst = 1, `assign q = 1'b0` tiene q a 0. Finché resta attivo, i fronti di clock **non hanno effetto**: l'assegnamento del primo `always` è scavalcato;
  - lo stesso con aset = 1 e q a 1;
  - quando entrambi tornano a 0, `deassign q` **stacca** l'assegnamento continuo, e q torna a essere aggiornato dal clock.

✍️ Appunti sul codice: accanto ad `assign q = 1'b1` «faccio l'override, devo fare il deassign»; accanto a `deassign q` «stacco l'ultimo driver».

![[lez007d-verilog-p3-assign-deassign.png]]
*p.3: il codice e le forme d'onda in EPWave. Fra 10 e 20 ns aset forza q a 1; dopo il deassign q torna a seguire d sul fronte di clock.*

---

## 3. force – release (p.4)

- **`force`** si applica a **variabili e net**, dentro una procedura. **Scavalca ogni altro assegnamento** al segnale, finché non si esegue **`release`**.
- `force` ha **priorità** sull'assegnamento continuo procedurale fatto con `assign`-`deassign`.

```verilog
`timescale 1ns/1ps
module forceTB;
reg a;  wire b;
assign b = ~a;              // normalmente b è l'inverso di a
initial
begin
  $monitor("[%0dns] a: %b, b: %b", $time, a, b);
  #10; a = 1'b0;
  #10; force b = a;         // da qui b segue a, non più ~a
  #10; a = 1'b1;
  #10; a = 1'b0;
  #10; release b;           // b torna a essere ~a
  #10;
  $finish;
end
endmodule
```
Risultato:
```
[0ns] a: x, b: x
[10ns] a: 0, b: 1
[20ns] a: 0, b: 0
[30ns] a: 1, b: 1
[40ns] a: 0, b: 0
[50ns] a: 0, b: 1
```
Riga per riga:
- **0 ns:** a non è ancora assegnato, quindi a = x e b = ~x = x.
- **10 ns:** a = 0, quindi b = ~a = 1.
- **20 ns:** `force b = a`. b è una **net** pilotata da `assign b = ~a`, ma il force la scavalca: b = a = 0.
- **30 ns e 40 ns:** il force è **continuo**: b segue a anche quando a cambia (1, poi 0).
- **50 ns:** `release b`. Il force si stacca e b torna al suo driver normale: b = ~a = 1.

![[lez007d-verilog-p4-force-release.png]]
*p.4: force-release.*

---

## 4. Istruzioni con controllo del tempo (pp. 5–8)

### Ritardo all'inizio di un'istruzione (p.5)
Ogni istruzione procedurale si può controllare nel tempo mettendo **all'inizio** un ritardo `#delay` oppure un evento `@(event)`. Esempi, dentro una procedura:
```verilog
#10 myVar = 1'b0;               // aspetta 10, poi assegna
@(posedge clk) q <= d;          // aspetta il fronte, poi assegna
@(event) begin <statement list> end
```
- L'esecuzione di **tutta l'istruzione**, o di tutto il blocco sequenziale, viene **ritardata** secondo il controllo del tempo.
- È utile soprattutto negli **assegnamenti**: permette di modellare le **celle standard** tenendo conto del loro **ritardo di propagazione**, e facilita la **simulazione post-sintesi**.

✍️ Appunti: «controllo di ritardo come parte dello statement»; il blocco `begin … end` è «visto come un unico statement».

### Ritardo dentro l'assegnamento (intra-assignment) (p.6)
Oltre al ritardo davanti all'assegnamento, Verilog permette il ritardo **sul lato destro** dell'assegnamento:
```verilog
#10 myvar = expression;    // time controlled assign
myvar = #10 expression;    // intra-assignment
```
- **Primo caso:** l'espressione si calcola **quando myvar va aggiornata**, cioè **dopo** il ritardo.
- **Secondo caso:** l'espressione si calcola **quando la procedura raggiunge l'istruzione**, cioè **prima** del ritardo. Il valore calcolato viene assegnato dopo il ritardo.
- I due assegnamenti **trattano i glitch in modo diverso**: nel primo un ingresso che cambia durante il ritardo influenza il risultato, nel secondo no.

✍️ Appunti: con questi ritardi «posso modellare il ritardo delle porte logiche»; nell'intra-assignment «l'espressione è calcolata subito, ma l'assegnazione è ritardata».

### Esempio: due registri con clock-to-q (p.7)
Due registri campionano lo stesso d. Il loro ritardo clock-to-q di 2 ns è modellato in due modi: con il ritardo davanti per q1, con l'intra-assignment per q2.
```verilog
`timescale 1ns/1ps
module timeassignTB;
reg [7:0] d, q1, q2;
reg ck = 1'b0;

always @ (posedge ck)
begin
  #2 q1 <= d;              // aspetta 2 ns, poi legge d
end

always @ (posedge ck)
begin
  q2 <= #2 d;              // legge d subito, lo assegna dopo 2 ns
end

always
begin
  #5; ck = ~ck;            // clock di periodo 10 ns: fronti di salita a 5, 15, …
end

initial
begin
  $monitor("[%0dns] ck: %b, d: %d, q1: %d, q2: %d", $time, ck, d, q1, q2);
  d = 8'd10; #10;
  #4; d = 8'd20; #2; d = 8'd30; #10;
  $finish;
end
endmodule
```
Risultato:
```
[0ns] ck: 0, d: 10, q1: x, q2: x
[5ns] ck: 1, d: 10, q1: x, q2: x
[7ns] ck: 1, d: 10, q1: 10, q2: 10
[10ns] ck: 0, d: 10, q1: 10, q2: 10
[14ns] ck: 0, d: 20, q1: 10, q2: 10
[15ns] ck: 1, d: 20, q1: 10, q2: 10
[16ns] ck: 1, d: 30, q1: 10, q2: 10
[17ns] ck: 1, d: 30, q1: 30, q2: 20
```
Cosa succede:
- **fronte a 5 ns:** d vale 10 e non cambia; tutti e due i registri danno 10 a 7 ns;
- **fronte a 15 ns:** d vale **20** (cambiato a 14 ns), ma a 16 ns diventa **30**:
  - **q2** ha letto d **sul fronte** (20) e lo assegna a 17 ns: **q2 = 20, il valore giusto**;
  - **q1** aspetta 2 ns e legge d **a 17 ns**, quando vale già 30: **q1 = 30, il valore sbagliato**.

**q2 campiona il valore corretto di d; q1 campiona il valore che d ha nel momento dell'aggiornamento.** Per modellare il clock-to-q di un registro si usa quindi l'intra-assignment.

![[lez007d-verilog-p7-q1-q2-ritardi.png]]
*p.7: i due registri e il risultato.*

### Ritardi fuori dalle procedure (p.8)
Il controllo del tempo si usa anche **fuori dalle procedure**:
- nell'**assegnamento continuo** di una net: `assign #1 c = a;`;
- nella **dichiarazione di una net**: `wire #1 b;`. Ogni driver di b arriva con 1 ns di ritardo.

```verilog
`timescale 1ns/1ps
module timeassign2TB;
reg a;
wire #1 b;                 // ritardo nella dichiarazione della net
wire c;
assign b = a;
assign #1 c = a;           // ritardo nell'assegnamento continuo
initial
begin
  $monitor("[%0dns] a: %b, b: %b, c: %b", $time, a, b, c);
  a = 1'b0; #10;
  a = 1'b1; #10;
  a = 1'b0; #10;
  a = 1'b1; #10;
  #10;
  $finish;
end
endmodule
```
Risultato:
```
[0ns] a: 0, b: x, c: x
[1ns] a: 0, b: 0, c: 0
[10ns] a: 1, b: 0, c: 0
[11ns] a: 1, b: 1, c: 1
[20ns] a: 0, b: 1, c: 1
[21ns] a: 0, b: 0, c: 0
[30ns] a: 1, b: 0, c: 0
[31ns] a: 1, b: 1, c: 1
```
b e c si comportano allo stesso modo: seguono a con **1 ns di ritardo**. Nel primo nanosecondo valgono x, perché il valore di a non è ancora arrivato.

---

## 5. Descrizioni riconfigurabili (p.9)

Una **sola descrizione Verilog** può creare **gerarchie diverse**. Serve a:
- adattare la descrizione a **usi diversi**, per esempio sintesi o simulazione;
- adattarla ad **applicazioni diverse**: per esempio la stessa descrizione per una CPU single-core o multi-core;
- aumentare il **riuso** del codice e ridurre le **duplicazioni**.

Ci sono due modi:
1. le **direttive di compilazione**: `` `define ``, `` `undef ``, `` `ifdef ``, `` `ifndef ``, `` `else ``, `` `elsif ``, `` `endif ``;
2. i **parametri** e i costrutti **generate**.

---

## 6. Direttive di compilazione (pp. 10–15)

### `define e `undef (p.10)
`` `define `` e `` `undef `` **creano e cancellano una macro** di sostituzione del testo:
```
`define macro_identifier (arg1, arg2, …) macro_text
```
- `macro_identifier` è una stringa senza spazi; `macro_text` è una stringa.
- **Dal punto del file in cui si incontra `` `define ``**, e fino al corrispondente `` `undef ``, ogni volta che compare `` `macro_identifier `` nella descrizione viene **sostituito** dal testo `macro_text`.
- `arg1`, `arg2`, … sono **parametri formali**: vengono sostituiti nelle loro posizioni dentro `macro_text`.
- La lista degli argomenti e `macro_text` sono **opzionali**.

### Esempio: la macro max (p.11)
La stringa «max» definisce un blocco combinatorio che calcola il **massimo fra due vettori**:
```verilog
`timescale 1ns/1ps
`define max(in1,in2) (in1>in2) ? in1 : in2
module defTB;
  reg [7:0] a, b, m;
  assign m = `max(a,b);      // diventa: assign m = (a>b) ? a : b;
  initial
    begin
      $monitor("a: %d, b: %d, m: %d", a, b, m);
      a = 8'd10; b = 8'd14;
      #10;
      a = 8'd22;
      #10;
      a = 8'd2;
      #10;
      $finish;
    end
endmodule
`undef max
```
Risultato:
```
a: 10, b: 14, m: 14
a: 22, b: 14, m: 22
a: 2, b: 14, m: 14
```
Il compilatore sostituisce `` `max(a,b) `` con `(a>b) ? a : b` prima di compilare. Dopo `` `undef max `` la macro non esiste più.

> ⚠️ Nel codice della slide `m` è dichiarato `reg` ma è assegnato con `assign`. In Verilog un assegnamento continuo richiede una net (`wire m`); SystemVerilog invece lo accetta.

![[lez007d-verilog-p11-define-max.png]]
*p.11: la macro max.*

### Compilazione condizionale (p.12)
`` `ifdef ``, `` `ifndef ``, `` `else ``, `` `elsif ``, `` `endif `` servono a **includere o no alcune righe** del codice durante la compilazione.
- **`` `ifdef ``** controlla se una macro è **definita**. Se lo è, le righe che seguono vengono incluse nella gerarchia. Se non lo è e c'è un `` `else ``, viene compilato il codice dell'`` `else ``.
- **`` `ifndef ``** fa il contrario: se la macro **non** è definita include le righe che seguono; se è definita e c'è un `` `else ``, compila quello.
- **`` `endif ``** chiude la parte opzionale aperta da `` `ifdef `` o `` `ifndef ``.

### Esempio: codice di debug (pp. 13–14)
Si aggiunge alla descrizione di una porta del codice **non sintetizzabile**, che si attiva **solo quando si vuole fare il debug** del circuito.

Il file `myNand.v`:
```verilog
module myNand(a, b, y);
  input a, b;
  output y;

  assign y = a ^ b;

  `ifdef debug
  always @ (a or b)
    begin
      casez ( {a, b} )
        2'b?x, 2'bx? : $display("[%0dns]: a or b is undefined", $time);
      endcase
    end
  `endif

endmodule
```
Il testbench:
```verilog
`timescale 1ns/1ps
`define debug
`include "myNand.v"
`undef debug
module ifdefTB;
  reg a, b;
  wire y;
  myNand andLabel ( .a(a), .b(b), .y(y) );
  initial
    begin
      a = 1'b1; b = 1'b0;
      #10;
      a = 1'b0;
      #10;
      a = 1'bx;
      #10;
      a = 1'b0;
      b = 1'bx;
      #10;
      $finish;
    end
endmodule
```
Risultato:
```
[20ns]: a or b is undefined
[30ns]: a or b is undefined
```
Come funziona:
- il testbench **definisce** la macro `debug`, poi **include** `myNand.v`: il blocco fra `` `ifdef debug `` e `` `endif `` viene compilato;
- quel blocco è un `always` con un `casez`: le value list `2'b?x` e `2'bx?` riconoscono un bit **x** in a o in b (il `?` vale «qualunque»);
- a 20 ns a = x, a 30 ns b = x: in entrambi i casi il messaggio viene stampato. A 0 e 10 ns gli ingressi sono validi, quindi niente stampa;
- senza `` `define debug `` il blocco non viene compilato: il circuito resta solo `assign y = …`, sintetizzabile.

> ⚠️ Il modulo si chiama `myNand` e l'istanza `andLabel`, ma il codice calcola `a ^ b`, cioè uno **XOR**. Per l'esempio non conta: serve a mostrare l'`` `ifdef ``.

![[lez007d-verilog-p14-ifdef-debug.png]]
*p.14: il codice di debug e il risultato.*

### L'ordine conta (p.15)
**Attenzione:** l'ordine delle direttive è importante. Se si **include il file prima** di `` `define debug ``, quando il compilatore legge `myNand.v` la macro non esiste ancora, e il codice di debug **non** viene incluso.

---

## 7. Parametri dei moduli (pp. 16–21)

### Che cosa sono (p.16)
- Quando si dichiara un modulo, si possono specificare dei **parametri**.
- I parametri **non sono né variabili né net**: sono **costanti**, il cui valore si può scegliere quando il modulo viene **usato nella gerarchia** del progetto.
- Il valore si specifica nell'**istanza** del modulo.
- Un parametro può essere un **vettore**, con un intervallo, oppure uno **scalare** di un tipo predefinito.
- Ogni parametro si dichiara con un **valore di default**.
- Se il tipo non è indicato, si **deduce dal valore di default**.

✍️ Appunti: parametri e generate sono il metodo da utilizzare per rendere il circuito modificabile; sono **preferibili** rispetto alle direttive di compilazione.

### Dichiarazione (p.17)
```verilog
module mymodule (<I/O ports>);
parameter msb = 7;                  // msb è la costante 7
parameter e = 25, f = 9;            // due costanti
parameter r = 5.7;                  // r è un parametro real
parameter byte_size = 8,
          byte_mask = byte_size - 1;
parameter average_delay = (r + f) / 2;
parameter signed [3:0] mux_selector = 0;
parameter real r1 = 3.5e17;
parameter p1 = 13'h7e;
parameter [31:0] dec_const = 1'b1;  // valore convertito a 32 bit
parameter newconst = 3'h4;          // intervallo implicito [2:0]
parameter newconst2 = 4;            // intervallo implicito di almeno [31:0]
// some code here
endmodule
```
- Un parametro si può definire con un'espressione di altri parametri (`byte_mask`, `average_delay`).
- Il tipo si può indicare (`signed [3:0]`, `real`, `[31:0]`) oppure lasciare dedurre: 5.7 è un `real`, `3'h4` è largo 3 bit, `4` è un intero di almeno 32 bit.

✍️ Appunto: «il tipo del parametro è dedotto dal valore di default» (cerchiato `real` accanto a 5.7).

### Uso: un registro parametrico (p.18)
- Una volta dichiarato, il valore di un parametro **non si può cambiare** con nessuna istruzione.
- Il parametro si usa come **qualunque altra costante** dentro il modulo in cui è dichiarato.

Esempio: un registro con il **numero di bit** come parametro, di default **8**:
```verilog
module myRegister ( D, clk, Q, arst, rst );
parameter nbit = 8;
input [nbit-1:0] D;
output reg [nbit-1:0] Q;
input clk, arst, rst;
always @ (posedge clk or posedge arst)
begin
  if (arst)
    Q <= {(nbit){1'b0}};      // nbit zeri
  else if (rst)
    Q <= {(nbit){1'b0}};
  else
    Q <= D;
end
endmodule
```
È il modello del registro della [[lez007-verilog-03|Lezione 9]], con la larghezza parametrica. Il reset usa la replica `{(nbit){1'b0}}`, che dà sempre il numero giusto di zeri.

### Scegliere il valore nell'istanza (pp. 19–20)
Il valore effettivo si sceglie quando il modulo viene **istanziato**:
```
<module name> #(<parameter definition>) <instance name> (<port connection>)
```
La sintassi per i parametri è **la stessa del collegamento delle porte**:
```verilog
myModule #(.par1(value1), .par2(value2)) myInstance (.in1(in1), .in2(in2), .y(y));
```

**Esempio (p.20):** il testbench del registro, con **16 bit** invece degli 8 di default.
```verilog
`timescale 1ns/1ps
`include "myRegister.v"
module parregTB;
  reg [15:0] d;
  reg clk = 1'b0;
  reg arst, rst;
  wire [15:0] Q;

  myRegister #(.nbit(16)) regLabel ( .D(d), .clk(clk),
                                     .Q(Q), .arst(arst), .rst(rst) );

  always
    begin
      #5;
      clk = ~clk;
    end

  initial
    begin
      $monitor("[%0dns] d: %0d, q: %0d", $time, d, Q);
      arst = 1'b0; rst = 1'b0;
      #10; arst = 1'b1;
      #10; arst = 1'b0; d = 16'd5;
      #10; d = 16'd2;
      #10; d = 16'd1;
      #10; d = 16'd2;
      #10;
      $finish;
    end
endmodule
```
Risultato:
```
[0ns] d: x, q: x
[10ns] d: x, q: 0
[20ns] d: 5, q: 0
[25ns] d: 5, q: 5
[30ns] d: 2, q: 5
[35ns] d: 2, q: 2
[40ns] d: 1, q: 2
[45ns] d: 1, q: 1
[50ns] d: 2, q: 1
[55ns] d: 2, q: 2
```
- A **10 ns** arst sale e q va a 0 **subito**, senza aspettare il clock: è il reset asincrono.
- Al fronte di **15 ns** arst è ancora alto, quindi q resta 0.
- Da **20 ns** arst è basso: a ogni fronte di salita (25, 35, 45, 55 ns) q prende il valore di d.

![[lez007d-verilog-p20-registro-16bit.png]]
*p.20: il testbench con nbit = 16.*

### Parametri derivati e localparam (p.21)
- Il default di un parametro si può calcolare **da un altro parametro**:
```verilog
parameter p1 = 8;
parameter p2 = p1 * 2;
```
  Per calcolare p2 si usa il valore **effettivo** di p1, non il suo default: se l'istanza mette p1 = 4, allora p2 = 8.
- Un parametro si può dichiarare **locale**:
```verilog
localparam p3 = p1 * 3;
```
  Un `localparam` **non si può cambiare** con l'istanza del modulo: dipende solo dagli altri parametri.

---

## 8. Il costrutto generate (pp. 22–23)

### Che cos'è (p.22)
- I parametri sono molto utili **insieme ai costrutti generate**. Un generate serve a istanziare dei «**generate block**» nella gerarchia **in modo condizionale** oppure **più volte**.
- Un **generate block** è un insieme di uno o più **module item** (assegnamenti continui, procedure, istanze…), che può contenere anche altri generate.
- I generate permettono ai **valori dei parametri** di cambiare la **struttura** della gerarchia. Permettono anche di descrivere in modo compatto i moduli con **struttura ripetitiva**, e rendono possibile l'**istanza ricorsiva** di moduli.
- Ci sono due tipi di generate:
  - **loop:** istanziano **più volte** lo stesso generate block;
  - **condizionali** (`if`-generate e `case`-generate): istanziano **al più uno** fra più generate block alternativi.
- Un generate contiene condizioni, alternative di case e cicli, con una sintassi simile a quella delle istruzioni procedurali. Però **non vengono eseguiti durante la simulazione**: si valutano durante l'**elaborazione**, e il risultato è fissato **prima** che inizi la simulazione (o la sintesi). Per questo **tutte le espressioni di un generate devono essere costanti**, note al momento dell'elaborazione.

### Dove si mette (p.23)
Il generate cambia la struttura del modulo così:
```
module <name> ( <I/O ports list> );
<parameters declaration>
<I/O ports declaration>
<internal signals declaration>
<task/functions/variables>
<module item 1>
<module item 2>
generate
  <module item 3>
  <module item 4>
endgenerate
endmodule
```
I module item 3 e 4, a seconda dei parametri, possono essere **aggiunti o no** alla gerarchia (generate condizionale) oppure **istanziati più volte** (generate loop).

![[lez007d-verilog-p23-generate-modulo.png]]
*p.23: il modulo senza e con il generate.*

---

## 9. Loop generate (pp. 24–26)

### Le regole (p.24)
- Un loop generate istanzia un generate block **più volte**, con una sintassi simile al ciclo `for`.
- L'indice del ciclo deve essere di tipo **`genvar`**, dichiarato **prima** di usarlo.
- Il genvar si usa come un intero durante l'**elaborazione**, per valutare il ciclo, ma **non esiste durante la simulazione**. Non si può usare fuori da un loop generate.
- Il corpo del ciclo va racchiuso in un blocco **`begin`-`end` con nome**, scritto `: <labelname>` vicino al `begin`.

### Esempio: l'addizionatore ripple-carry (pp. 25–26)
Si vuole progettare un **addizionatore carry-ripple** con dei full-adder in cascata, come nella figura. Il **numero di bit** è un **parametro**, scelto quando si crea la gerarchia. La gerarchia si descrive con un **loop generate**.

![[lez007d-verilog-p25-ripple-carry-schema.png]]
*p.25: la cascata di full-adder. Il riporto c(i) entra nello stadio i e c(i+1) esce verso lo stadio successivo; c(0) = 0.*

Il modulo `myAdder.v`:
```verilog
module myAdder(A, B, S);
  parameter nbit = 8;
  input  [nbit-1 : 0] A, B;
  output [nbit-1 : 0] S;

  wire [nbit-1 : -1] cout;          // riporti: cout[-1] è il riporto entrante

  assign cout[-1] = 1'b0;           // c(0) = 0

  genvar i;
  generate
    for (i = 0; i < nbit; i = i + 1)
      begin : forgenerate
        myFA myLabel ( .a(A[i]), .b(B[i]), .ci(cout[i-1]),
                       .co(cout[i]), .s(S[i]) );
      end
  endgenerate

endmodule
```
Il testbench:
```verilog
`timescale 1ns/1ps
`include "myAdder.v"
`include "myFA.v"
module forgenerateTB;
  reg  [15:0] A, B;
  wire [15:0] Sum;

  myAdder #(.nbit(16)) myLabel ( .A(A), .B(B), .S(Sum) );

  initial
    begin
      $monitor("[%0dns] A: %0d, B: %0d, Sum: %0d", $time, A, B, Sum);
      A = 16'd2;  B = 16'd5;   #10;
      A = 16'd4;  B = 16'd128; #10;
      A = 16'd25; B = 16'd50;  #10;
      A = 16'd31; B = 16'd65;  #10;
      $finish;
    end
endmodule
```
Risultato:
```
[0ns] A: 2, B: 5, Sum: 7
[10ns] A: 4, B: 128, Sum: 132
[20ns] A: 25, B: 50, Sum: 75
[30ns] A: 31, B: 65, Sum: 96
```
Come funziona:
- il vettore dei riporti va da **−1** a nbit−1. Così lo stadio i riceve `cout[i-1]` ed emette `cout[i]`, e per i = 0 il riporto entrante è `cout[-1]`, fissato a 0;
- durante l'elaborazione il ciclo crea **nbit copie** del full-adder `myFA`, ognuna con i suoi bit A[i], B[i], S[i]. Ogni copia sta nel blocco con nome `forgenerate`, quindi ha un nome gerarchico distinto (la copia i è `forgenerate[i].myLabel`);
- il testbench istanzia l'addizionatore a **16 bit** cambiando solo il parametro: il codice di `myAdder` è lo stesso;
- il riporto finale `cout[nbit-1]` non esce dal modulo: la somma ha nbit bit.

Il modulo `myFA` (in `myFA.v`) è il full-adder, con ingressi a, b, ci e uscite s, co; nella slide non è mostrato.

![[lez007d-verilog-p26-loop-generate-adder.png]]
*p.26: il codice in EDA Playground e il risultato della simulazione.*

---

## 10. Conditional generate (pp. 27–28)

- I generate condizionali, **if-generate** e **case-generate**, scelgono **al più un** generate block fra più alternative, in base a **espressioni costanti** valutate durante l'elaborazione.
- Il blocco scelto, se c'è, viene **istanziato** nella gerarchia.
- La sintassi è simile a quella dell'**if-else** e del **case**.
- I module item vanno racchiusi in un blocco `begin`-`end` **con nome**, scritto `: <labelname>` vicino al `begin`.

```verilog
generate                              generate
  if (<condition1>)                     case (<expression>)
  begin : lbl1                            <value 1> :
    // codice da aggiungere                begin : lbl1
  end                                        // codice da aggiungere
  else if (<condition2>)                   end
  begin : lbl2                            <value 2> :
    // codice da aggiungere                begin : lbl2
  end                                        // codice da aggiungere
  else                                     end
  begin : lbl3                            default :
    // codice da aggiungere                begin : lbl3
  end                                        // codice da aggiungere
endgenerate                                end
                                        endcase
                                      endgenerate
```
A differenza dell'if e del case nelle procedure, qui la condizione non sceglie **quale istruzione eseguire** durante la simulazione: sceglie **quale hardware esiste** nel circuito.

### Esempio di if-generate: registro con reset sincrono o asincrono
> 🧩 Esempio mio: le slide danno solo la sintassi.

Un registro in cui un parametro, `ASYNC`, decide che tipo di reset costruire:
```verilog
module myReg (D, clk, rst, Q);
  parameter nbit  = 8;
  parameter ASYNC = 1;               // 1: reset asincrono, 0: reset sincrono
  input  [nbit-1:0] D;
  input  clk, rst;
  output reg [nbit-1:0] Q;

  generate
    if (ASYNC)
      begin : rst_asincrono          // rst nella lista degli eventi
        always @ (posedge clk or posedge rst)
          if (rst) Q <= {(nbit){1'b0}};
          else     Q <= D;
      end
    else
      begin : rst_sincrono           // rst controllato solo sul fronte
        always @ (posedge clk)
          if (rst) Q <= {(nbit){1'b0}};
          else     Q <= D;
      end
  endgenerate
endmodule
```
Come funziona:
- `ASYNC` è un parametro, quindi una **costante**: il suo valore è noto durante l'elaborazione, come richiede il generate;
- in ogni istanza **esiste uno solo** dei due `always`. L'altro non viene proprio creato: non è un `if` che si valuta a ogni fronte;
- i nomi dei blocchi (`rst_asincrono`, `rst_sincrono`) entrano nel nome gerarchico, per esempio `r_async.rst_asincrono`.

Lo stesso modulo dà due circuiti diversi, scelti nell'istanza:
```verilog
`timescale 1ns/1ps
module myRegTB;
  reg  [3:0] d;
  reg  clk = 1'b0, rst;
  wire [3:0] qa, qs;

  myReg #(.nbit(4), .ASYNC(1)) r_async (.D(d), .clk(clk), .rst(rst), .Q(qa));
  myReg #(.nbit(4), .ASYNC(0)) r_sync  (.D(d), .clk(clk), .rst(rst), .Q(qs));

  always #5 clk = ~clk;               // fronti di salita a 5, 15, 25 ns

  initial begin
    $monitor("[%0dns] rst: %b, qa: %0d, qs: %0d", $time, rst, qa, qs);
    d = 4'd9;  rst = 1'b0;
    #12 rst = 1'b1;                   // 12 ns: fra due fronti
    #6  rst = 1'b0;                   // 18 ns
    #12 $finish;                      // 30 ns
  end
endmodule
```
Output atteso, ricavato seguendo il codice:
```
[0ns] rst: 0, qa: x, qs: x
[5ns] rst: 0, qa: 9, qs: 9
[12ns] rst: 1, qa: 0, qs: 9
[15ns] rst: 1, qa: 0, qs: 0
[18ns] rst: 0, qa: 0, qs: 0
[25ns] rst: 0, qa: 9, qs: 9
```
- A **12 ns** rst sale fra due fronti: il registro **asincrono** (qa) va a 0 **subito**, quello **sincrono** (qs) resta a 9.
- Al fronte di **15 ns** anche qs va a 0.
- Al fronte di **25 ns** rst è tornato a 0, e entrambi riprendono d.

---

## 11. Esercizio dagli appunti: AND di N bit con un albero (p.29)

✍️ La p.29 contiene appunti a mano su un esercizio:
- si vuole calcolare **A = a₀ ∧ a₁ ∧ a₂ ∧ …**, l'AND di tutti i bit di un vettore di cui **non si conosce in anticipo il numero di bit** (sarà un parametro);
- una **catena** di porte AND in cascata funziona, ma ha un **problema di propagazione**: il ritardo cresce con il numero di bit;
- si può invece **sfruttare il parallelismo con un albero**: AND a due a due, poi AND dei risultati, e così via. Il numero di livelli cresce come log₂ N;
- **come ragionare per sintetizzare:** parto dalla **base dell'albero** e salgo verso la radice;
- l'albero, con i nodi numerati, «devo codificarlo con un **loop generate**».

![[lez007d-verilog-p29-appunti-albero-and.png]]
*Appunti p.29: la catena di AND, l'albero, e i nodi numerati da codificare con un loop generate.*

**Una soluzione** (🧩, non è nelle slide). Si numerano i nodi come negli appunti: le **foglie** 0…N−1 sono i bit d'ingresso; ogni nuovo nodo N+k è l'AND dei nodi 2k e 2k+1; la **radice** è il nodo 2N−2.
```verilog
module andTree (a, y);
  parameter N = 8;
  input  [N-1:0] a;
  output y;

  wire [2*N-2:0] t;             // N foglie + (N-1) nodi interni
  assign t[N-1:0] = a;          // le foglie sono i bit d'ingresso

  genvar k;
  generate
    for (k = 0; k < N-1; k = k + 1)
      begin : nodo
        assign t[N+k] = t[2*k] & t[2*k+1];
      end
  endgenerate

  assign y = t[2*N-2];          // la radice
endmodule
```
Con N = 8:
- primo livello: t8 = t0 & t1, t9 = t2 & t3, t10 = t4 & t5, t11 = t6 & t7;
- secondo livello: t12 = t8 & t9, t13 = t10 & t11;
- radice: t14 = t12 & t13.

Le porte sono 7 (N − 1) e i livelli 3 (log₂ 8), contro i 7 livelli della catena.

---

## Domande da esame

- assign-deassign e force-release: a cosa servono, su cosa si applicano, chi ha la priorità; prevedere l'output di forceTB.
- Ritardo davanti all'assegnamento e ritardo intra-assignment: quando si calcola l'espressione; perché q1 e q2 dell'esempio danno valori diversi; quale si usa per il clock-to-q.
- Ritardi su assign continui e dichiarazioni di net.
- Descrizioni riconfigurabili: perché e con quali strumenti.
- `define/`undef con argomenti; `ifdef/`ifndef/`else/`endif; perché l'ordine di `define e `include conta.
- Parametri: dichiarazione, tipo dedotto dal default, valore scelto nell'istanza con #( ), parametri derivati, localparam.
- Generate: elaborazione e costanti; loop generate con genvar e blocco con nome; l'addizionatore ripple-carry parametrico; if-generate e case-generate.

_Aggiornato: 2026-10-17 — ingest iniziale_
