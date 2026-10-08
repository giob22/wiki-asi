---
tipo: concetto
importanza_esame: alta
prerequisiti: ["descrizione-procedurale-verilog", "assegnamento-bloccante-e-non-bloccante"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=2", "Lez007_Verilog03.pdf#page=3", "Lez007_Verilog03.pdf#page=4", "Lez007_Verilog03.pdf#page=5", "Lez007_Verilog03.pdf#page=6", "Lez007_Verilog03.pdf#page=7", "Lez007_Verilog03.pdf#page=8", "Lez007_Verilog03.pdf#page=9", "Lez007_Verilog03.pdf#page=10", "Lez007_Verilog03.pdf#page=11", "Lez007_Verilog03.pdf#page=12", "Lez007_Verilog03.pdf#page=13", "Lez007_Verilog03.pdf#page=14", "Lez007_Verilog03.pdf#page=15", "Lez007_Verilog03.pdf#page=16", "Lez007_Verilog03.pdf#page=17"]
---

# Controllo di flusso in Verilog: if-else, case, casez, casex, cicli

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=2]]

Verilog ha:
- **istruzioni condizionali**: `if-else`;
- **decisioni a più vie**: `case`, `casez`, `casex`;
- **cicli**: `forever`, `repeat`, `while`, `for`.

**Questi costrutti si usano solo dentro le procedure** ([[descrizione-procedurale-verilog]]).

```verilog
always @ (sel or a or b)
  if (sel) y <= a;        // giusto: if dentro una procedura
  else     y <= b;

// if (sel) assign y = a;  // SBAGLIATO: un if fuori da una procedura non esiste
```

## Spiegazione

### if-else
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=3]], [[Lez007_Verilog03.pdf#page=4]]

```
if (<expression 1>)
  <statement or sequential block>
else if (<expression 2>)
  <statement or sequential block>
else
  <statement or sequential block>
```

| Regola | Esempio (🧩) |
|---|---|
| Le parti `else if` ed `else` **si possono omettere** [[Lez007_Verilog03.pdf#page=3]] | `if (en) q <= d;` senza else |
| Le espressioni contengono **net, variabili, costanti e operandi** [[Lez007_Verilog03.pdf#page=3]] | `if (a & b)`, `if (count == 4'd9)` |
| Il risultato è **vero se è un vettore diverso da zero, senza x e senza z** [[Lez007_Verilog03.pdf#page=3]] | `if (4'b0100)` → vero · `if (4'b0000)` → falso · `if (4'b00x0)` → **non** vero: si va all'else |
| Si esegue **un solo blocco**, quello della **prima** espressione vera [[Lez007_Verilog03.pdf#page=3]] | con a = 1 e b = 1, `if (a) y <= 1; else if (b) y <= 2;` dà y = 1 |
| Un **blocco sequenziale** è una lista di istruzioni fra `begin` ed `end` [[Lez007_Verilog03.pdf#page=3]] | `if (a) begin x <= 1; y <= 0; end` |
| Nella forma completa è una **decisione a più vie**, equivalente al `case` [[Lez007_Verilog03.pdf#page=4]] | `if (s==0) … else if (s==1) … else …` ≡ `case (s) 0: … 1: … default: … endcase` |

**Logica combinatoria o memoria** ([[Lez007_Verilog03.pdf#page=4]]):
- un `if-else` descrive **logica combinatoria**, per esempio la tabella di verità di una funzione booleana, **solo se le espressioni coprono tutti i casi possibili**. **Altrimenti si descrive una memoria**;
- i bit di un vettore possono valere anche **x** o **z**, quindi le espressioni dovrebbero considerare anche questi valori;
- **il ramo `else` garantisce che tutti i casi siano considerati**.

```verilog
// la NAND di p.4, combinatoria: ogni caso porta a un valore di C
always @ (A or B)
  if (A & B) C <= 1'b0;
  else       C <= 1'b1;   // l'else copre tutto il resto, comprese x e z

// la stessa senza else: con A & B = 0 C non viene assegnata e conserva il valore → memoria
always @ (A or B)
  if (A & B) C <= 1'b0;
```

### Il modello di un registro
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=5]]

**La descrizione di un registro va fatta sempre con questa sintassi.** arst è il **reset asincrono**, rst il **reset sincrono**.

```verilog
module myModule ( D,clk,Q,rst,arst);
input [7:0] D;
output reg [7:0] Q;
input clk, rst, arst;

always @ (posedge clk or posedge arst)
begin
  if (arst)
    Q <= 8'd0;
  else if (rst)
    Q <= 8'd0;
  else
    Q <= D;
end

endmodule
```

| Regola della slide | Perché (🧩) | Esempio (🧩) |
|---|---|---|
| Il **reset sincrono non è nella lista degli eventi** | deve agire **solo sul fronte del clock**, come qualunque dato | rst = 1 a metà ciclo: Q non cambia finché non arriva il fronte, poi va a 0 |
| **arst va valutato per primo**, con priorità massima, per **tenere il registro resettato anche su un fronte di clock** | se arst è attivo, il registro deve restare a 0 qualunque cosa succeda al clock | arst = 1 e arriva un fronte di clk: entra comunque nel ramo `if (arst)`, Q = 0 |
| Se `if (arst)` è falso, la procedura è stata attivata **dal clock**, quindi si può controllare il reset sincrono | gli eventi sono solo due: posedge arst o posedge clk | arst = 0, rst = 1, fronte di clk → Q = 0; arst = 0, rst = 0 → Q = D |
| Si usa il **non bloccante** per evitare le race | [[assegnamento-bloccante-e-non-bloccante]] | — |

È la versione Verilog del reset sincrono e asincrono della Lez006 ([[reset-sincrono-e-asincrono]]).

![[lez007c-verilog-p5-registro-reset.png]]
*Figura di [[Lez007_Verilog03.pdf#page=5]]: il modello del registro a 8 bit con reset asincrono e sincrono.*

### case
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=6]] – [[Lez007_Verilog03.pdf#page=9]]

Il `case` è una **decisione a più vie**: controlla se un'espressione coincide con una fra più altre e sceglie il ramo di conseguenza.

```
case (<case expression>)
  <value list 1> :
      <statement or sequential block>
  <value list 2> :
      <statement or sequential block>
  default
      <statement or sequential block>
endcase
```

| Regola | Esempio (🧩) con `case (s)`, s a 2 bit |
|---|---|
| `endcase` chiude l'istruzione [[Lez007_Verilog03.pdf#page=6]] | `case (s) … endcase` |
| I rami sono **mutuamente esclusivi**: **se ne esegue uno solo** [[Lez007_Verilog03.pdf#page=6]] | con s = 2 si esegue solo il ramo `2'd2:` |
| La **value list** è una lista di espressioni **separate da virgole**, per esempio `8'd0, 8'd1 :` [[Lez007_Verilog03.pdf#page=7]] | `2'd0, 2'd3: y <= 1;` |
| Le espressioni della lista sono **in OR**: il ramo si esegue se **almeno un** valore coincide [[Lez007_Verilog03.pdf#page=7]] | con quella riga, s = 0 oppure s = 3 danno y = 1 |
| Le liste si controllano **nell'ordine in cui sono scritte**: la **prima** che coincide sceglie l'unico blocco eseguito [[Lez007_Verilog03.pdf#page=8]] | `2'd1: y <= 5; 2'd1: y <= 7;` → con s = 1, y = 5 (la seconda riga non si raggiunge mai) |
| Per descrivere un circuito si usano **espressioni semplici, di solito costanti**, nelle liste [[Lez007_Verilog03.pdf#page=8]] | `2'd0:`, `2'd1:` invece di `a+b:` |
| Espressione e liste possono contenere bit **x** o **z**: il case serve anche a controllare segnali **sconosciuti** (x) o **flottanti** (z) [[Lez007_Verilog03.pdf#page=9]] | `1'bx: $display("sconosciuto");` |
| **`default` è opzionale** e si esegue quando **nessuna** lista coincide [[Lez007_Verilog03.pdf#page=9]] | `default: y <= 0;` per s = 1 se gli altri rami sono 0, 2, 3 |

✍️ Appunti di [[Lez007_Verilog03.pdf#page=7]] (da verificare), con il ramo `default` cerchiato: «assicura che non ci siano memorie nel circuito sintetizzato». 🧩 Corretto: è lo stesso ruolo dell'`else` nell'if.

![[lez007c-verilog-p7-case-default.png]]
*Figura di [[Lez007_Verilog03.pdf#page=7]]: la sintassi del case con il ramo default cerchiato e l'annotazione a mano.*

### Il decoder
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=10]]

Una parola **ctrl** di 4 bit va decodificata su un bus di 8 fili: il filo corrispondente al valore di ctrl va a **1**, gli altri a **0**.

```verilog
module myDecoder (ctrl, mybus);
input [3:0] ctrl;
output reg [7:0] mybus;

always @ (ctrl)
begin
  case (ctrl)
    4'd0:    mybus <= 8'b0000_0001;
    4'd1:    mybus <= 8'b0000_0010;
    4'd2:    mybus <= 8'b0000_0100;
    4'd3:    mybus <= 8'b0000_1000;
    4'd4:    mybus <= 8'b0001_0000;
    4'd5:    mybus <= 8'b0010_0000;
    4'd6:    mybus <= 8'b0100_0000;
    default  mybus <= 8'b1000_0000;
  endcase
end
endmodule
```

- Lo stesso decoder si potrebbe scrivere con l'**operatore condizionale** `?:` in un continuous assign. Il **case** però dà una descrizione **più chiara**.
- **Con il ramo `default`** la procedura descrive un **blocco combinatorio**: l'uscita (mybus) è definita **per ogni possibile ingresso** (ctrl), quindi **non si usa memoria**.
- **Lo stesso codice si può usare per una ROM.**

✍️ Appunti di [[Lez007_Verilog03.pdf#page=10]] (da verificare): accanto a `begin`, «utilizzato per le memorie ROM»; sotto «ROM», «non è una memoria». 🧩 Le due note sono coerenti. La «ROM» descritta così è una **tabella costante**: ogni indirizzo dà sempre la stessa parola. In hardware è logica combinatoria, non un elemento che memorizza, come spiega anche la nota di [[Lez007_Verilog03.pdf#page=64]] ([[array-e-memorie-verilog]]).

**Il calcolo** (🧩): ctrl da 7 a 15 (9 valori) finisce nel `default` → `1000_0000`. Il decoder è quindi «3 → 8» per i valori 0…7, e i valori da 8 a 15 si comportano come il 7.

![[figura-verilog3-decoder-encoder.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_verilog3.py`).*
- *A sinistra la tabella del decoder per tutti i 16 valori di ctrl: in azzurro quelli che cadono nel default.*
- *A destra il priority encoder con `casez`: per ogni valore di mybus il pattern che vince e l'uscita.*
- *La riga rossa (000) è il caso in cui il default non assegna `ctrl`.*

### case e logica combinatoria
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=11]], [[Lez007_Verilog03.pdf#page=12]]

**Questo codice NON descrive logica combinatoria:**
```verilog
module myCircuit (A, Y);
input A;
output reg [1:0] Y;          // la slide scrive "output [1:0] reg Y;" (refuso)
always @ (A)
begin
  case (A)
    1'b0:    Y[0] <= 1'b1;
    default  Y[1] <= 1'b1;
  endcase
end
endmodule
```
- Con A = 0 l'LSB di Y vale 1; con A = 1 l'MSB di Y vale 1.
- Secondo la case expression l'**ingresso** è A. I segnali modificati dal case sono Y[1] e Y[0], quindi sono le **uscite**.
- Il primo ramo **non definisce Y[1]**, e il default non definisce Y[0]: **Y[1] conserva il valore precedente, quindi il circuito ha memoria**.

![[figura-verilog3-case-memoria.svg]]
*🧩 Figura mia: il codice applicato a una sequenza di A. Dopo il primo A = 1, Y resta a 11 per sempre: nessun ramo rimette un bit a 0, e il circuito «ricorda».*

**Il case descrive un circuito combinatorio quando** ([[Lez007_Verilog03.pdf#page=12]]):

| Condizione | Esempio che la rispetta (🧩) | Esempio che la viola (🧩) |
|---|---|---|
| la case expression **contiene tutti gli ingressi** del circuito | `case ({a, b})` per una funzione di a e b | `case (a)` ma l'uscita usa anche b |
| la case expression **non usa posedge e negedge** | `always @ (ctrl) case (ctrl)` | `always @(posedge clk) case (s)` → registri |
| i segnali modificati dal case **sono le uscite** del circuito | ogni ramo assegna `y` | un ramo assegna una variabile interna di appoggio non usata come uscita |
| i valori di **tutte le uscite** sono definiti **per ogni valore** della case expression | ogni ramo, compreso il default, assegna **tutte** le uscite | il codice di p.11, dove ogni ramo assegna un solo bit di Y |

**Versione combinatoria** del codice di p.11 (🧩):
```verilog
case (A)
  1'b0:    Y <= 2'b01;   // entrambe le uscite definite in ogni ramo
  default  Y <= 2'b10;
endcase
```

### case nel testbench e case con espressione costante
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=13]], [[Lez007_Verilog03.pdf#page=14]]

**Controllare un segnale nel testbench:** il modulo `myCircuit` calcola `generatedSignal` in funzione di `myInput`; `i` e `o` sono le sue porte. Il testbench ne verifica lo stato.
```verilog
module myTB ();
reg myInput;
wire generatedSignal;
myCircuit myLabel (.i(myInput), .o( generatedSignal ));
initial
begin
  /* Some code to provide values for myInput */
  case (generatedSignal)
    1'bx:    $display("signal is unknown");
    1'bz:    $display("signal is floating");
    default  $display("signal is %b",generatedSignal);
  endcase
end
endmodule
```
🧩 Con un `if (generatedSignal == 1'bx)` non funzionerebbe: `==` con un x dà risultato x, cioè falso ([[numeri-e-operatori-verilog]]). 📚 Il `case` confronta bit per bit **anche x e z**, come `===`, ed è per questo che riconosce i segnali sconosciuti e flottanti.

**La case expression può essere una costante:** il **priority encoder**.
```verilog
module priEncoder (ctrl, mybus);
output reg [1:0] ctrl;
input [2:0] mybus;
always @ (mybus)
begin
  case (1'b1)
    mybus[0]:  ctrl <= 2'b00;
    mybus[1]:  ctrl <= 2'b01;
    mybus[2]:  ctrl <= 2'b10;
    default    $display("error detected");
  endcase
end
endmodule
```
- **Almeno un bit** del bus deve essere alto.
- Il valore `1'b1` viene confrontato con **ogni bit** del bus, **nell'ordine (priorità)** dato dalle liste: vince il primo bit a 1, partendo da mybus[0].

**Esempio** (🧩): mybus = 3'b110. mybus[0] = 0 non coincide; mybus[1] = 1 coincide → ctrl = 01. mybus[2] = 1 non viene nemmeno guardato, perché ha priorità più bassa.
> ⚠️ 🧩 Con mybus = 000 il `default` stampa un errore ma **non assegna ctrl**, che quindi conserva il valore precedente. Per la regola di p.12 questo è un circuito **con memoria**, e `$display` non è sintetizzabile. Per un circuito si scriverebbe `default: ctrl <= 2'b00;`.

### casez e casex: i do-not-care
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=15]], [[Lez007_Verilog03.pdf#page=16]]

- I **do-not-care** (*don't care*) si usano quando alcuni bit d'ingresso **non servono** per calcolare l'uscita.
- Nel priority encoder, quando l'LSB di mybus è 1, l'uscita **non dipende** dagli altri bit: mybus[2] e mybus[1] sono do-not-care.
- Verilog li supporta con **`casex`** e **`casez`**, che hanno la **stessa sintassi** del case.

| Costrutto | Bit trattati come do-not-care | Esempio (🧩) |
|---|---|---|
| **`casez`** | ogni **z**, nella case expression e nelle liste | `3'b??1:` coincide con 001, 011, 101, 111 |
| **`casex`** | ogni **z** o **x**, nella case expression e nelle liste | `3'bx10:` coincide con 010 e 110 |
| simbolo **`?`** | si può usare **al posto di z** nelle liste | `3'b?10` = `3'bz10` |

```verilog
module priEncoder (ctrl, mybus);
output reg [1:0] ctrl;
input [2:0] mybus;
always @ (mybus)
begin
  casez (mybus)
    3'b??1:  ctrl <= 2'b00;
    3'b?10:  ctrl <= 2'b01;
    3'b100:  ctrl <= 2'b10;
    default  $display("error detected");
  endcase
end
endmodule
```
🧩 È lo stesso priority encoder di p.14, scritto «sul valore» invece che «sui bit». La tabella completa è nella figura sopra.
📚 `casex` tratta come do-not-care anche le **x arrivate dal segnale**: un ingresso sconosciuto può allora far scattare un ramo per errore. Per questo nei circuiti si preferisce `casez`.

### I cicli
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=17]]

| Sintassi | Note | Esempio (🧩) |
|---|---|---|
| **`forever`** `<sequential block>` | esegue un'istruzione o un blocco **all'infinito** | `forever #5 clk = ~clk;` → clock di periodo 10 |
| **`repeat (expression)`** `<sequential block>` | esegue un **numero fisso** di volte. Se l'espressione vale x o z, vale **zero** | `repeat (3) @(posedge clk);` → aspetta 3 fronti |
| **`while (expression)`** `<sequential block>` | esegue **finché l'espressione non diventa falsa** | `while (!$feof(fd)) …` → legge un file fino alla fine ([[file-in-verilog]]) |
| **`for (<init assign>; expression; <loop assign>)`** `<sequential block>` | tre passi: 1) esegue l'init assign; 2) se l'espressione è vera esegue il blocco, altrimenti esce; 3) esegue il loop assign e torna al passo 2 | `for (i = 0; i < 4; i = i + 1) $display(i);` → stampa 0, 1, 2, 3 |

🧩 Traccia del `for`: i = 0 → 0 < 4 vero → stampa 0 → i = 1 → … → i = 4 → 4 < 4 falso → esce. Quattro iterazioni.

> 🎯 Esame:
> - quando if e case descrivono logica combinatoria e quando una memoria; il ruolo di else e default; le 4 condizioni di p.12;
> - il modello del registro;
> - case, casez, casex; il priority encoder;
> - i 4 cicli.

## Perché importa

Il problema della «memoria non voluta» è il più frequente nel codice RTL: un if senza else o un case senza default fa sì che la sintesi inserisca un **latch** ([[latch-e-flip-flop]]) dove si voleva una porta. Il modello del registro di p.5 è il modo standard di descrivere i flip-flop della Lez006 ([[reset-sincrono-e-asincrono]]).

## Connessioni

- [[descrizione-procedurale-verilog]]: i costrutti si usano solo nelle procedure.
- [[assegnamento-bloccante-e-non-bloccante]]: `<=` nei registri.
- [[reset-sincrono-e-asincrono]]: il registro con arst e rst.
- [[numeri-e-operatori-verilog]]: condizionale `?:`, valori booleani dei vettori, `==` contro `===`.
- [[array-e-memorie-verilog]]: la ROM in «stile decoder».
- [[porte-cmos-complesse]], [[celle-standard]]: ciò in cui la sintesi trasforma decoder ed encoder.

## Fonti

- [[verilog-parte-3]]
- [[Lez007_Verilog03.pdf#page=2]] – [[Lez007_Verilog03.pdf#page=17]]

_Aggiornato: 2026-10-08 — creazione da ingest Lez007_Verilog03.pdf_
