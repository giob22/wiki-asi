---
tipo: lezione
file_raw: "Lez007_Verilog03.pdf"
lezione: 9
pagine: "1-66"
---

# Lezione 9 — Verilog (parte 3)

> PDF: [[Lez007_Verilog03.pdf]]. Le slide non sono numerate: i numeri sono le pagine del PDF. Appunti a mano (✍️, da verificare) alle pp. 7 e 10.

La terza parte su Verilog completa le istruzioni delle procedure e gli strumenti per i testbench:
- **controllo di flusso**: if-else, case, casez, casex e cicli. Il tema centrale è **quando if e case descrivono logica combinatoria e quando una memoria**;
- **task e funzioni**;
- **fork-join** e blocchi con nome;
- **funzioni di sistema**: tempo, conversioni, controllo, numeri casuali, matematica;
- **file**: aprire, scrivere, leggere, spostarsi;
- **array e memorie**.

---

## 1. Controllo di flusso (p.2)

Verilog ha:
- istruzioni **condizionali**: `if-else`;
- decisioni **a più vie**: `case`, `casez`, `casex`;
- **cicli**: `forever`, `repeat`, `while`, `for`.

**Questi costrutti si usano solo dentro le procedure** (`initial`, `always`).

---

## 2. if-else (pp. 3–4)

### Sintassi (p.3)
```
if (<expression 1>)
  <statement or sequential block>
else if (<expression 2>)
  <statement or sequential block>
else
  <statement or sequential block>
```
- Le parti `else if` ed `else` si possono **omettere**.
- Le espressioni contengono net, variabili, costanti e operatori.
- Il risultato di un'espressione si valuta come **vero o falso**. È **vero** se il vettore risultato è **diverso da zero** e **non contiene x né z**.
- Si esegue **un solo** blocco: quello della **prima** espressione vera.
- Un **blocco sequenziale** è una lista di istruzioni racchiuse fra `begin` ed `end`:
```verilog
begin
  statement 1
  statement 2
  …
end
```

![[lez007c-verilog-p3-if-else.png]]
*p.3: sintassi dell'if-else.*

### if-else e logica combinatoria (p.4)
- Nella forma completa il costrutto è una **decisione a più vie**, equivalente al `case`.
- Si può usare per descrivere **logica combinatoria**, per esempio la **tabella di verità** di una funzione booleana, **solo se le espressioni coprono tutti i casi possibili**. Altrimenti si descrive una **memoria**: nei casi non coperti l'uscita non viene assegnata, e quindi conserva il valore precedente.
- I bit di un vettore possono valere anche **x** o **z**, quindi le espressioni dovrebbero coprire anche questi valori.
- **Il ramo `else` garantisce che tutti i casi siano considerati.**

L'esempio della slide è una **porta NAND** con ingressi A, B e uscita C. In Verilog:
```verilog
always @ (A or B)
  if (A & B) C <= 1'b0;
  else       C <= 1'b1;     // l'else copre tutti gli altri casi, compresi x e z
```
Senza l'`else`, quando A & B è falso C non verrebbe assegnata: C ricorderebbe il valore precedente, e il circuito avrebbe memoria.

![[lez007c-verilog-p4-if-else-comb.png]]
*p.4: if-else e logica combinatoria, con la NAND.*

---

## 3. Il modello del registro (p.5)

Un registro si descrive **sempre** con questa sintassi. `arst` è il reset **asincrono**, `rst` il reset **sincrono**:
```verilog
module myModule (D, clk, Q, rst, arst);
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
Le regole:
- **il reset sincrono non è nella lista degli eventi**: deve agire solo sul fronte del clock, quindi non deve far partire la procedura da solo;
- **`arst` si valuta per primo**: ha la **priorità massima**, così il registro resta resettato anche se arriva un fronte di clock;
- se la prima condizione `if (arst)` è falsa, la procedura **è partita per il fronte del clock**: si può controllare il reset sincrono;
- si usa l'**assegnamento non bloccante** per evitare le race.

![[lez007c-verilog-p5-registro-reset.png]]
*p.5: il modello del registro.*

---

## 4. Il case (pp. 6–9)

Il `case` è una **decisione a più vie**: verifica se un'espressione coincide con una fra più espressioni, e sceglie il ramo corrispondente.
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
- **`endcase`** chiude il costrutto (p.6).
- I blocchi sono **rami di esecuzione mutuamente esclusivi**: se ne esegue **uno solo** (p.6).
- Una **value list** è una lista di espressioni separate da virgole, per esempio `8'd0, 8'd1 :`. Le espressioni della lista sono **in OR**: il ramo si esegue se **almeno un** valore coincide con la case expression (p.7).
- Le value list si controllano **nell'ordine in cui sono scritte**: la **prima** che coincide decide l'unico blocco eseguito (p.8).
- Quando si descrive un circuito si usano nelle value list **espressioni semplici**, di solito **costanti** (p.8).
- La case expression e le value list possono contenere bit **x** o **z**. Il case si può quindi usare per **controllare** se un segnale ha bit sconosciuti (x) o flottanti (z) (p.9).
- Il **`default`** è **opzionale**, e si esegue quando nessuna value list coincide (p.9).

✍️ Appunto di p.7 sul default: «assicura che non ci siano memorie nel circuito sintetizzato».

![[lez007c-verilog-p7-case-default.png]]
*p.7: il case, con l'appunto a mano sul default.*

---

## 5. Il decoder (p.10)

La parola `ctrl` a **4 bit** va decodificata su un bus `mybus` di **8 fili**: il filo corrispondente al valore di ctrl va forzato a **1**, gli altri a **0**.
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
- Il decoder si potrebbe descrivere anche con l'**operatore condizionale** (`?:`) dentro un continuous assign, ma il `case` è **più chiaro**.
- Grazie al **default**, la procedura descrive un **blocco combinatorio**: l'uscita `mybus` è **definita per ogni possibile ingresso**. Il default copre i valori di ctrl da 7 a 15, che danno tutti 1000_0000.
- **Non si usa memoria.**
- **Lo stesso codice si può usare per una ROM**: a ogni indirizzo (ctrl) corrisponde un contenuto fisso (mybus).

✍️ Appunti di p.10: «utilizzato per la memoria», «non è una memoria». Cioè: il codice descrive una ROM, ma il circuito non ha elementi di memoria, perché è combinatorio.

![[lez007c-verilog-p10-decoder.png]]
*p.10: il decoder.*

---

## 6. Case e logica combinatoria (pp. 11–12)

### Un case che NON è combinatorio (p.11)
```verilog
module myCircuit (A, Y);
input A;
output [1:0] reg Y;
always @ (A)
begin
  case (A)
    1'b0:    Y[0] <= 1'b1;
    default  Y[1] <= 1'b1;
  endcase
end
endmodule
```
- Quando A vale 0, l'LSB di Y va a 1. Quando A vale 1, l'MSB di Y va a 1.
- Secondo la case expression, l'**ingresso** è A.
- I segnali modificati dal case sono Y[1] e Y[0]: sono le **uscite** del circuito.
- Il primo ramo non definisce Y[1], il secondo non definisce Y[0]. **In quel ramo Y[1] conserva il valore precedente: il circuito ha memoria.**

Esempio: con A = 0, 1, 0 si ottiene Y = x1, poi 11, poi ancora 11. Una volta a 1, nessuno dei due bit torna mai a 0.

> ⚠️ La slide dichiara `output [1:0] reg Y;`: la sintassi corretta è `output reg [1:0] Y;`.

![[figura-verilog3-case-memoria.svg]]
*🧩 La sequenza A = 0, 1, 0: Y resta 11.*

### Quando il case è combinatorio (p.12)
In generale il case descrive un circuito **combinatorio** quando:
1. la case expression contiene **tutti gli ingressi** del circuito;
2. la case expression **non usa posedge né negedge**;
3. i segnali modificati dal case sono le **uscite** del circuito;
4. il valore di **tutte le uscite** è definito **per ogni possibile valore** della case expression.

Il significato delle quattro regole:
- un circuito combinatorio calcola le uscite **solo dagli ingressi attuali**, in ogni istante;
- con un fronte (regola 2) l'uscita cambierebbe solo sul fronte, e fra un fronte e l'altro ricorderebbe il valore: sarebbe un registro;
- se un segnale scritto dal case fosse anche letto dal case (regola 3), il suo nuovo valore dipenderebbe da quello vecchio: sarebbe una memoria;
- se in qualche caso un'uscita non fosse assegnata (regola 4), conserverebbe il valore precedente, come nel circuito di p.11.

![[lez007c-verilog-p12-case-comb-regole.png]]
*p.12: le quattro condizioni.*

---

## 7. Il case nel testbench e il priority encoder (pp. 13–16)

### Controllare un segnale nel testbench (p.13)
Nel testbench il case serve a **controllare lo stato** di un segnale:
```verilog
module myTB ();
reg myInput;
wire generatedSignal;
myCircuit myLabel (.i(myInput), .o(generatedSignal));
initial
begin
  /*
  Some code to provide values for myInput
  */
  case (generatedSignal)
    1'bx:    $display("signal is unknown");
    1'bz:    $display("signal is floating");
    default  $display("signal is %b", generatedSignal);
  endcase
end
endmodule
```
- Il modulo `myCircuit` calcola `generatedSignal` in funzione di `myInput`; `i` e `o` sono le sue porte di ingresso e uscita.
- Il testbench verifica lo stato di `generatedSignal`: sconosciuto (x), flottante (z) oppure un valore valido.

### Il priority encoder (p.14)
**La case expression può essere una costante.**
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
    default
      $display("error detected");
  endcase
end
endmodule
```
- È un **priority encoder**: dice qual è il primo bit a 1 del bus.
- **Almeno un bit del bus deve essere alto.**
- Il valore 1'b1 si confronta con **ogni bit del bus** nell'ordine (la **priorità**) dato dalle value list: mybus[0] ha la priorità più alta.

| mybus | Primo bit a 1 | ctrl |
|---|---|---|
| xx1 | mybus[0] | 00 |
| x10 | mybus[1] | 01 |
| 100 | mybus[2] | 10 |
| 000 | nessuno | default: «error detected» |

Con mybus = 000 il default stampa un messaggio ma **non assegna ctrl**: per la regola 4 di p.12, in un circuito sintetizzato questo descriverebbe una memoria.

### casez e casex (pp. 15–16)
- I **do-not-care** sono bit dell'ingresso che **non servono** a calcolare l'uscita.
- Nel priority encoder, quando l'LSB di mybus vale 1 l'uscita non dipende dagli altri bit: **mybus[2] e mybus[1] sono do-not-care**.
- Verilog gestisce i do-not-care con i costrutti **`casez`** e **`casex`**, che hanno la **stessa sintassi** del case:
  - **`casez`** considera **do-not-care** ogni bit **z**, nella case expression e nelle value list;
  - **`casex`** considera **do-not-care** ogni bit **z o x**;
  - nelle value list si può usare il simbolo **`?`** al posto di z.

Il priority encoder con casez (p.16):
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
    default
      $display("error detected");
  endcase
end
endmodule
```
- `3'b??1`: basta che l'LSB sia 1, gli altri bit non contano;
- `3'b?10`: mybus[1] = 1 e mybus[0] = 0, il bit 2 non conta;
- `3'b100`: solo il bit 2 è a 1.

![[figura-verilog3-decoder-encoder.svg]]
*🧩 Le tabelle complete del decoder e del priority encoder.*

---

## 8. I cicli (p.17)

Verilog ha **4 tipi di ciclo**:

| Sintassi | Comportamento |
|---|---|
| `forever <sequential block>` | esegue l'istruzione o il blocco **di continuo** |
| `repeat (expression) <sequential block>` | esegue il blocco un **numero fisso** di volte. Se l'espressione vale x o z, vale **zero** |
| `while (expression) <sequential block>` | esegue il blocco **finché** l'espressione diventa falsa |
| `for (<init assign>; expression; <loop assign>) <sequential block>` | esegue il blocco in 3 passi: 1) esegue l'assegnamento iniziale; 2) se l'espressione è vera esegue il blocco, altrimenti esce; 3) esegue l'assegnamento di ciclo e torna al passo 2 |

![[lez007c-verilog-p17-cicli.png]]
*p.17: i quattro cicli.*

---

## 9. Task e funzioni (pp. 18–28)

### Che cosa sono (p.18)
- Task e funzioni permettono di **eseguire procedure comuni** da più punti di una descrizione.
- Permettono anche di **spezzare** procedure lunghe in parti più piccole, più facili da leggere e da correggere.
- Come in un linguaggio di programmazione, hanno **argomenti d'ingresso e d'uscita**.

Le regole che distinguono task e funzioni:

| | Funzione | Task |
|---|---|---|
| Tempo | si esegue in **una sola unità** di tempo di simulazione | può contenere **istruzioni di controllo del tempo** (`#`, `@`) |
| Chiamate | **non può** attivare un task | può attivare altri task e funzioni |
| Argomenti | **almeno un input**; **nessun output né inout** | zero o più argomenti, di **qualunque** tipo |
| Ritorno | restituisce **un solo valore**: si usa come operando nelle espressioni | **non** restituisce valori |

### Dichiarare un task (p.19)
Due forme:
```
task [ automatic ] <task name> (<port list>);
  <declaration>
  <statement or sequential block>
endtask

task [ automatic ] <task name>;
  <port list>
  <declaration>
  <statement or sequential block>
endtask
```
- `automatic` è una parola chiave **opzionale** (spiegata a p.25).
- La lista delle porte si può mettere **fra parentesi** oppure **nel corpo** del task.
- Ogni porta è **input**, **output** o **inout**.
- La sezione di **dichiarazione** serve per variabili locali, parametri, ecc.
- Il blocco sequenziale è racchiuso fra `begin` ed `end`.

### Esempio (p.20)
Lo stesso task nelle due forme:
```verilog
task my_task;                   // porte nel corpo
  input a, b;
  inout c;
  output d, e;
  begin
    d = a ^ c;
    e = b & c;
    c = (a) ? 1'b1 : 1'b0;
  end
endtask

task my_task (input a, b, inout c, output d, e);    // porte fra parentesi
  begin
    d = a ^ c;
    e = b & c;
    c = (a) ? 1'b1 : 1'b0;
  end
endtask
```
- Dentro il task gli **input** si possono solo **leggere**, gli **output** solo **scrivere**.
- Gli input vengono **letti all'inizio** dell'esecuzione.
- Gli output vengono **scritti alla fine** dell'esecuzione: per questo sono sicuri **solo gli assegnamenti bloccanti**.

### Usare un task (pp. 21–24)
```verilog
`timescale 1ns/1ps
module myTB();
  task my_task (input a, b, inout c, output d, e);
    begin
      d = a ^ c;
      e = b & c;
      c = (a) ? 1'b1 : 1'b0;
    end
  endtask
  reg myA, myB, myC;
  reg myD, myE;
  initial
  begin
    myA = 1'b1;
    myB = 1'b0;
    myC = 1'b1;
    $display("A: %b, B: %b, C: %b, D: %b, E: %b", myA, myB, myC, myD, myE);
    my_task (myA, myB, myC, myD, myE);
    $display("A: %b, B: %b, C: %b, D: %b, E: %b", myA, myB, myC, myD, myE);
    #10;
    myA = 1'b0;
    my_task (myA, myB, myC, myD, myE);
    $display("A: %b, B: %b, C: %b, D: %b, E: %b", myA, myB, myC, myD, myE);
  end
endmodule
```
- Il task è **dichiarato nel modulo** e **attivato dentro una procedura** (p.22).
- Gli argomenti si passano **nello stesso ordine** della dichiarazione del task (p.23).

Risultato della simulazione (p.24):
```
A: 1, B: 0, C: 1, D: x, E: x
A: 1, B: 0, C: 1, D: 0, E: 0
A: 0, B: 0, C: 0, D: 1, E: 0
```
Riga per riga:
1. Prima della chiamata myD e myE non sono mai stati assegnati: valgono x.
2. Prima chiamata, con a = 1, b = 0, c = 1: d = 1 ^ 1 = 0, e = 0 & 1 = 0, c = 1 (perché a = 1).
3. Seconda chiamata, con a = 0, b = 0, c = 1: d = 0 ^ 1 = **1** (c è letto all'inizio, quando vale ancora 1), e = 0 & 1 = 0, c = 0 (perché a = 0).

![[lez007c-verilog-p24-task-risultato.png]]
*p.24: il risultato della simulazione.*

### Task statici e automatic (p.25)
- I task sono **statici**: tutti gli elementi dichiarati sono allocati **una volta sola**, e sono **condivisi** fra tutte le esecuzioni del task che girano contemporaneamente.
- La parola chiave **`automatic`** dichiara un task **rientrante**: gli elementi dichiarati sono allocati **dinamicamente** per ogni esecuzione concorrente.

### Dichiarare una funzione (pp. 26–27)
Due forme, come per i task:
```
function [ automatic ] <f-declaration> (<input list>);
  <declaration>
  <statement or sequential block>
endfunction

function [ automatic ] <f-declaration>;
  <input list>
  <declaration>
  <statement or sequential block>
endfunction
```
- `automatic` ha lo stesso significato che nei task.
- La lista degli ingressi si può mettere nel corpo.
- Ogni porta può essere **SOLO un input**.
- La sezione di dichiarazione serve per le variabili locali.
- Il blocco sequenziale è racchiuso fra `begin` ed `end`.
- **`<f-declaration>` dichiara implicitamente l'uscita** della funzione, e segue la sintassi della dichiarazione di una variabile (p.27). Il valore si restituisce **assegnandolo al nome della funzione**.

### Esempi di funzioni (p.28)
```verilog
function [7:0] getbyte (input [15:0] address);
begin
  /* code to extract byte from memory */
  getbyte = result_expression;
end
endfunction

function automatic integer factorial;
input [31:0] operand;
integer i;
if (operand >= 2)
  factorial = factorial (operand - 1) * operand;
else
  factorial = 1;
endfunction
```
- `getbyte` restituisce un valore a 8 bit, dichiarato da `[7:0]`.
- `factorial` restituisce un `integer` ed è **ricorsiva**: chiama sé stessa. Per esempio factorial(4) = factorial(3)·4 = … = 24. Deve essere **automatic**: le chiamate annidate sono attive tutte insieme, e ognuna ha bisogno del **suo** `operand`.

---

## 10. fork-join e blocchi (pp. 29–34)

### fork-join (p.29)
```
fork
  <variables and parameters declaration>
  <parallel block>
join
```
- Un **blocco parallelo** è simile a un blocco sequenziale, ma **tutte le istruzioni si eseguono in modo concorrente**.
- Ogni istruzione **inizia allo stesso tempo** di simulazione.
- Se si avviano più **task** insieme, hanno tutti lo stesso tempo di partenza.
- Le istruzioni dopo **`join`** restano **ferme** finché tutte le istruzioni del blocco parallelo non sono state eseguite.

Per confronto: in `begin #5 a = 1; #10 b = 1; end` b cambia a 15; in `fork #5 a = 1; #10 b = 1; join` b cambia a 10, perché i due ritardi partono insieme.

![[animazione-fork-join-vs-begin-end.svg]]
*🧩 Animazione: il cursore rosso è il tempo di simulazione.*
- *In `begin…end` il `#10` parte solo quando finisce il `#5`, quindi b = 1 a 15 ns.*
- *In `fork…join` i due ritardi partono entrambi a 0 ns: a = 1 a 5 ns, b = 1 a 10 ns.*
- *Il `join` lascia proseguire solo a 10 ns, quando è finito il ramo più lento.*

### Esempio (pp. 30–31)
```verilog
`timescale 1ns/1ps
module forkTest();
  task automatic delay_childs;
    input integer myNum;
    input time myDel;
    begin
      #myDel;
      $display("%fns: terminated child # %d\n", $realtime(), myNum);
    end
  endtask
  initial
    begin
      fork
        delay_childs(.myNum(1), .myDel(2));
        delay_childs(.myNum(2), .myDel(1));
      join
      $display("%fns: exit from fork\n", $realtime());
    end
endmodule
```
- Le 2 istanze di `delay_childs` **partono allo stesso tempo**.
- Il task è **automatic**, altrimenti le due istanze vedrebbero gli **stessi** valori d'ingresso: con un task statico, la seconda chiamata sovrascriverebbe myNum e myDel della prima.
- La prima istanza dura **2 ns**, la seconda **1 ns**.

Risultato (p.31):
```
1.000000ns: terminated child # 2
2.000000ns: terminated child # 1
2.000000ns: exit from fork
```
Il figlio 2 finisce per primo; il `join` aspetta il più lento, quindi l'uscita dal fork è a 2 ns.

![[lez007c-verilog-p31-fork-join-risultato.png]]
*p.31: il risultato.*

### Blocchi con nome (p.32)
- Blocchi sequenziali e paralleli sono **molto simili**, ed entrambi possono avere un **nome**.
- Il nome permette di avere **variabili locali**, parametri, ecc.
- Un blocco con nome può essere l'**argomento** di alcuni task e funzioni.
- Il nome si aggiunge scrivendo **`: nome`** dopo `begin` (blocco sequenziale) o dopo `fork` (blocco parallelo).

### disable (p.33)
Il comando **`disable`** ferma l'esecuzione di un **blocco con nome**:
```verilog
begin : block_name
  rega = regb;
  disable block_name;
  regc = rega;     // questa istruzione non viene mai eseguita
end
```
Si può usare anche per fermare un **task**, come un «return»:
```verilog
task proc_a;
begin
  // some code
  if (a == 0)
    disable proc_a;   // esce se la condizione è vera
end
endtask
```

### Blocchi annidati (p.34)
Blocchi sequenziali e paralleli si possono **annidare in qualunque ordine**.
```verilog
`timescale 1ns/1ps
module nestedBlocks();
  reg clk = 1'b0;
  initial
    begin
      fork
        @(negedge clk)
          begin
            $display("%fns: negedge clk triggered\n", $realtime());
          end
        @(posedge clk)
          begin
            $display("%fns: posedge clk triggered\n", $realtime());
          end
      join
      $display("%fns: exit from fork\n", $realtime());
    end

  initial
    begin
      #10;
      clk = 1'b1;
      #10;
      clk = 1'b0;
    end
endmodule
```
- Un **blocco parallelo** è annidato nel blocco sequenziale del primo `initial`.
- **Due blocchi sequenziali** sono annidati nel blocco parallelo, ed eseguiti in modo concorrente: uno aspetta il fronte di discesa, l'altro quello di salita.
- Il secondo `initial` porta clk a 1 a 10 ns e a 0 a 20 ns.

Risultato:
```
10.000000ns: posedge clk triggered
20.000000ns: negedge clk triggered
20.000000ns: exit from fork
```

![[figura-verilog3-fork-join.svg]]
*🧩 I rami dei due esempi nel tempo.*

---

## 11. Funzioni di sistema (pp. 35–41)

### Tempo di simulazione (p.35)

| Funzione | Cosa restituisce |
|---|---|
| `$time` | un intero a **64 bit**, scalato all'unità di `` `timescale `` del modulo che la chiama |
| `$stime` | un intero **unsigned a 32 bit**, scalato allo stesso modo. Se il tempo non sta in 32 bit, restituisce i 32 bit bassi |
| `$realtime` | un numero **reale**, scalato come `$time` |

Come ogni funzione, si possono usare come **operandi** in un'espressione.

### Conversioni (p.36)

| Funzione | Cosa fa |
|---|---|
| `$rtoi(real_val)` | da reale a intero, **troncando**: 123.45 diventa 123 |
| `$itor(int_val)` | da intero a reale: 123 diventa 123.0 |
| `$realtobits(real_val)` | da reale alla sua rappresentazione a **64 bit** secondo lo standard **IEEE 754**; serve a passare valori reali attraverso le porte dei moduli |
| `$bitstoreal(bit_val)` | l'inverso: dai 64 bit al reale |
| `$signed(expression)` | lo stesso valore, con la stessa dimensione, **con segno** |
| `$unsigned(expression)` | lo stesso valore, con la stessa dimensione, **senza segno** |

### Controllo della simulazione (p.37)

| Task | Cosa fa |
|---|---|
| `$finish(int_val)` | fa **uscire** il simulatore e restituisce il controllo al sistema operativo. L'argomento sceglie i messaggi: **0** niente; **1** tempo di simulazione e posizione; **2** come 1, più memoria e tempo di CPU usati |
| `$stop(int_val)` | **sospende** la simulazione; l'argomento ha lo stesso significato. Nei simulatori interattivi permette di dare comandi propri del simulatore sullo stato corrente |

### Numeri casuali (pp. 38–40)
Verilog ha dei generatori di numeri **pseudo-casuali**, che restituiscono **interi**. Nei testbench servono a generare ingressi di prova senza scriverli a mano. Sono «pseudo» perché la sequenza è calcolata da un algoritmo a partire da un valore iniziale, il **seed**: non è davvero casuale, ed è proprio questo che la rende ripetibile.

#### $random (p.38)
```verilog
integer seed, x;
seed = 5;              // il seed deve essere una variabile
x = $random(seed);     // un nuovo numero casuale; seed viene aggiornato
x = $random;           // senza argomento: il simulatore usa un seed interno
```
- **Il risultato** è un intero **con segno a 32 bit**. I valori sono **uniformi** su tutto l'intervallo degli interi a 32 bit, da LONG_MIN (il minimo, negativo) a LONG_MAX (il massimo, positivo). La slide scrive per refuso «LOG_MIN».
- **Il seed** è un argomento **inout** e **opzionale**:
  - la funzione lo **legge** per calcolare il numero, e poi ci **scrive** il seed nuovo. Così la chiamata successiva dà un numero diverso;
  - proprio perché ci deve scrivere, il seed deve essere una **variabile**: un `integer`, un `reg` o un `time`. **Non può essere una costante**: `$random(5)` dà errore.

#### Quanti bit restano: la dimensione della variabile
Il risultato di `$random` è a 32 bit, ma quando lo si assegna a una variabile **prende la dimensione di quella variabile**. Se la variabile è più stretta, si tengono solo i **bit meno significativi** e gli altri si perdono:

```verilog
reg        [3:0] r4;      // 4 bit senza segno
reg signed [3:0] s4;      // 4 bit con segno
reg              b1;      // 1 bit

r4 = $random(seed);       // 4 bit bassi: un valore da 0 a 15
s4 = $random(seed);       // 4 bit bassi letti in complemento a 2: da -8 a 7
b1 = $random(seed);       // solo il bit 0: 0 oppure 1
```

È il modo più semplice per avere un numero casuale **su un numero di bit preciso**: per esempio un ingresso casuale per un circuito a 8 bit si genera con `reg [7:0] din; din = $random(seed);`. I bit bassi sono uniformi come il numero intero, quindi anche il valore troncato è uniforme.

#### Cambiare l'intervallo con % e {} (p.39)
Spesso serve un numero in un intervallo preciso, per esempio da 0 a 5. Si usano l'operatore **modulo** `%` e la **concatenazione** `{}`:

| Espressione | Intervallo (b > 0) | Perché |
|---|---|---|
| `$random % b` | da **−(b−1)** a **b−1** | `$random` è con segno, e in Verilog il resto di `%` ha il **segno del primo operando**: se il numero casuale è negativo, anche il resto lo è |
| `{$random} % b` | da **0** a **b−1** | il risultato di una concatenazione è sempre **unsigned**: le graffe trasformano il numero in un positivo a 32 bit, e il resto non può più essere negativo |

Esempio con b = 6:
```verilog
x = $random(seed) % 6;      // un valore da -5 a 5
x = {$random(seed)} % 6;    // un valore da 0 a 5, come un dado da 0 a 5
```
Per un intervallo che non parte da 0 basta sommare: `1 + {$random(seed)} % 6` dà un valore da 1 a 6.

#### Le altre distribuzioni (p.40)
`$random` dà valori **uniformi**. Per avere valori con altre distribuzioni di probabilità ci sono queste funzioni:

| Funzione | Distribuzione |
|---|---|
| `$dist_uniform(seed, start, end)` | uniforme fra start ed end |
| `$dist_normal(seed, mean, standard_deviation)` | normale (gaussiana) con media e deviazione standard date |
| `$dist_exponential(seed, mean)` | esponenziale con la media data |
| `$dist_poisson(seed, mean)` | di Poisson con la media data |
| `$dist_chi_square(seed, degree_of_freedom)` | chi-quadro con i gradi di libertà dati |
| `$dist_t(seed, degree_of_freedom)` | t di Student con i gradi di libertà dati |
| `$dist_erlang(seed, k_stage, mean)` | di Erlang con k_stage stadi e la media data |

- **Tutti gli argomenti sono interi**, e anche il risultato è un intero.
- mean, degree_of_freedom e k_stage devono essere **maggiori di 0**.
- Il seed funziona come in `$random`: è una variabile, e viene aggiornato a ogni chiamata.

#### Ripetibilità (p.40)
Queste funzioni restituiscono **sempre lo stesso valore a parità di seed**. Se si rilancia la simulazione con lo stesso seed iniziale, si ottiene **la stessa sequenza** di numeri.

È una scelta voluta: se un test casuale trova un errore, rilanciando la simulazione l'errore si ripresenta identico, e lo si può cercare. Per provare sequenze diverse basta cambiare il seed iniziale.
```verilog
seed = 10;  a = $random(seed);  b = $random(seed);   // una certa coppia di valori
seed = 10;  c = $random(seed);  d = $random(seed);   // c = a e d = b: stessa sequenza
seed = 11;  e = $random(seed);                       // seed diverso: sequenza diversa
```

### Funzioni matematiche (p.41)

| Funzione | Note |
|---|---|
| `$clog2(x)` | ingresso intero o vettore, uscita intera: **⌈log₂ x⌉** (per esempio i bit d'indirizzo di una memoria) |
| `$ln(x)`, `$log10(x)`, `$exp(x)`, `$sqrt(x)` | ingresso e uscita reali |
| `$pow(x,y)` | $x^y$, reali |
| `$floor(x)`, `$ceil(x)` | reali |
| `$sin`, `$cos`, `$tan`, `$asin`, `$acos`, `$atan` | reali |
| `$atan2(x,y)` | arcotangente di x/y, reali |
| `$hypot(x,y)` | $\sqrt{x^2 + y^2}$, reali |
| `$sinh`, `$cosh`, `$tanh`, `$asinh`, `$acosh`, `$atanh` | reali |

---

## 12. Lavorare con i file (pp. 42–61)

### Descrittori e tabella multicanale (pp. 42–43)
- **`$fopen`** apre un file, **`$fclose`** lo chiude.
- Quando si apre un file si dichiara il tipo di operazioni: **lettura**, **scrittura** o **aggiornamento** (lettura e scrittura).
- All'apertura si crea un **descrittore**, unico per ogni file aperto.
- Per ogni descrittore si memorizza una **posizione**: il byte del file dove avverrà la prossima lettura o scrittura.
- Verilog tiene una **tabella di 32 elementi** con le informazioni dei file aperti **in scrittura**. La tabella permette operazioni **multicanale**: scrivere su più file con una sola operazione.
- **STDOUT** è sempre aperto e occupa la **prima posizione** della tabella.
- La posizione di un file nella tabella si chiama **multichannel descriptor**.

Per operare su un file serve il suo **file descriptor** o il suo **multichannel descriptor**:
- **file descriptor (fd):** un valore a **32 bit**. Ci sono 3 file predefiniti, già aperti: **STDIN, STDOUT, STDERR**, con fd 32'h8000_0000, 32'h8000_0001 e 32'h8000_0002;
- **multichannel descriptor (mcd):** una variabile a **32 bit**. Ogni bit corrisponde a un file della tabella multicanale, e l'**LSB** corrisponde a **STDOUT**. Quando un bit vale 1, il file corrispondente viene usato nell'operazione.

> ⚠️ La slide dice che l'MSB dell'fd vale sempre 0, ma gli fd predefiniti che elenca hanno l'MSB a 1 (32'h8000_…). Nello standard Verilog l'MSB dell'fd vale 1, ed è proprio ciò che distingue un fd da un mcd.

![[lez007c-verilog-p43-descrittori.png]]
*p.43: fd e mcd.*

### Aprire un file (pp. 44–45)
```verilog
my_fd = $fopen("filename", type);
```
- `$fopen` restituisce l'fd, da salvare in una variabile a 32 bit.
- `"filename"` è una stringa, o un reg che contiene la stringa, con il nome del file.
- `type` è una stringa, o un reg, che dice come aprire il file:

| type | Significato |
|---|---|
| `"r"` | apre in **lettura** |
| `"w"` | **tronca** a lunghezza zero, o crea, in **scrittura** |
| `"a"` | **append**: apre in scrittura alla fine del file, o lo crea |
| `"r+"` | **aggiornamento** (lettura e scrittura) |
| `"w+"` | tronca o crea, in aggiornamento |
| `"a+"` | append: apre o crea in aggiornamento, alla fine del file |

- **Se il file non si può aprire, `$fopen` restituisce 0.**
- **Se `type` non è indicato, `$fopen` restituisce il multichannel descriptor:**
```verilog
my_mcd = $fopen("filename");
```
  - my_mcd deve essere una variabile a 32 bit;
  - ha **un solo bit a 1**, che indica la posizione del file nella tabella multicanale;
  - il file è aperto **in scrittura**.

### Chiudere un file e fine del file (p.46)
- **`$fclose`** chiude il file indicato da un fd, oppure **tutti** i file indicati da un mcd:
```verilog
$fclose(my_fd);
$fclose(my_mcd);
```
- **`$feof(my_fd)`** dice se il file è arrivato alla **fine**: la posizione è uguale al numero di byte del file.

```verilog
module tb;
  integer fd;          // per l'fd serve un integer o un reg a 32 bit
  initial
    begin
      fd = $fopen("myFile.txt", "r");
      while (! $feof(fd))
        // read something from file
      $fclose(fd);     // $fclose si applica all'fd
    end
endmodule
```

### Scrivere su file (pp. 47–49)
- **`$fdisplay`, `$fwrite`, `$fstrobe`, `$fmonitor`** funzionano come `$display`, `$write`, `$strobe`, `$monitor`, ma il **primo argomento** è il file descriptor o il multichannel descriptor:
```verilog
$fdisplay(my_fd, "this string will be written");
```
- Con i multichannel descriptor si costruiscono procedure di monitoraggio complesse, che **registrano i risultati della simulazione su più file insieme**.

**Esempio multicanale (p.48):**
```verilog
`timescale 1ns/1ps
module fileWrite();
integer f1, f2, both, withterminal;
initial
begin
  f1 = $fopen("file1.txt");
  if (f1 == 0)
  begin
    $display("can't open f1");
    $finish;
  end
  f2 = $fopen("file2.txt");
  if (f2 == 0)
  begin
    $display("can't open f2");
    $finish;
  end
  both = f1 | f2;
  withterminal = 1 | both;
  $fdisplay(both, "this will be written in the two files");
  $fdisplay(withterminal, "this will also be written in the terminal");
end
endmodule
```
- **f1 e f2** sono multichannel descriptor (`$fopen` senza type). Ognuno ha un solo bit a 1, diverso dall'altro.
- **both = f1 | f2** ha a 1 entrambi i bit: è un mcd che scrive **su tutti e due i file**.
- **withterminal = 1 | both** aggiunge il bit 0, cioè STDOUT: scrive sui due file **e sul terminale**.
- Prima di usare un mcd si controlla che l'apertura sia riuscita (valore diverso da 0).

![[lez007c-verilog-p48-multicanale.png]]
*p.48: l'esempio multicanale.*

**Stringhe formattate (p.49):** **`$swrite`** e **`$sformat`** creano stringhe complesse e le salvano in una variabile reg, che è il **primo argomento**.
- `$swrite` funziona come `$write`, ma scrive nel reg invece che sul terminale:
```verilog
$swrite(myString, "the value of a is %d", a);
```
- `$sformat` interpreta **sempre e solo il secondo argomento** come stringa di formato. Questo argomento può essere un **reg** che contiene il formato: così il formato stesso si può costruire assegnando un valore a un reg.

### Leggere dati formattati: $fscanf (pp. 50–53)
```verilog
integer code;
code = $fscanf(fd, format, args);
```
- `fd` è il descrittore di un file aperto in **lettura** o **aggiornamento**;
- `args` è la lista delle **variabili** in cui mettere i valori letti;
- `code` è il **numero di elementi assegnati** con successo;
- `format` descrive com'è formattato il file: è una stringa, o un reg che contiene una stringa.

`$fscanf` legge il file **finché il file segue il formato**. Il formato contiene quattro tipi di elementi (p.51):
- **spazi bianchi:** spazi, tab (`\t`) e a capo (`\n`). **Uno** spazio bianco nel formato corrisponde a **uno o più** spazi bianchi consecutivi nel file;
- **caratteri speciali:** `\\` (il carattere \), `\"` (il carattere "), `%%` (il carattere %);
- **testo normale:** stringhe che non sono spazi, caratteri speciali né specificatori. Va trovato **uguale** nel file;
- **specificatori di conversione:** iniziano con `%` e indicano la parte del file da usare per aggiornare le variabili di args.

**Esempio (pp. 51–52):**
```verilog
code = $fscanf(fd, "searched value is %d", var1);
```
- Ci si aspetta che il file inizi con il testo «searched value is »,
- seguito da un numero in **decimale**, che va scritto in var1.
- Quando `$fscanf` arriva al carattere del file che corrisponde all'ultimo carattere del formato, esce, e la posizione dell'fd si aggiorna al **primo byte non letto**.

**La forma generale di uno specificatore (p.53):**
```
%*<decimal value><type>
```
- **`*`** (opzionale): il valore trovato nel file **non** va usato per aggiornare le variabili, cioè viene saltato;
- **`<decimal value>`** (opzionale): il **numero massimo di caratteri** del file che rappresentano il valore;
- **`<type>`**: il tipo di dato da leggere:
  - `b` binario, `o` ottale, `d` decimale, `h` o `x` esadecimale;
  - `f`, `e` o `g` virgola mobile;
  - `c` un carattere;
  - `s` una stringa senza spazi bianchi;
  - `u`: nella variabile si scrive il **percorso gerarchico** corrente, e non si legge niente dal file.

![[lez007c-verilog-p53-fscanf-specificatori.png]]
*p.53: gli specificatori.*

### Esempio di $fscanf (pp. 54–55)
Si legge il file `formattedFile.txt`: **3 righe**, ognuna con **2 valori decimali** separati da spazi e terminata da un a capo.
```verilog
`timescale 1ns/1ps
module fscanf_tb();
  integer fd, nvals;
  reg [3:0] a, b;
  initial
    begin
      fd = $fopen("formattedFile.txt", "r");
      if (fd == 0)
        begin
          $display("can't open file");
          $finish;
        end
      while (! $feof(fd))
        begin
          nvals = $fscanf(fd, "%d %d\n", a, b);
          $display("read %d values, a: %b, b: %b", nvals, a, b);
        end
    end
endmodule
```
Il file contiene le righe «10 1», «0 15», «11 3». Risultato:
```
read 2 values, a: 1010, b: 0001
read 2 values, a: 0000, b: 1111
read 2 values, a: 1011, b: 0011
```
A ogni giro `$fscanf` legge due decimali e li assegna (nvals = 2); a e b sono stampati in binario su 4 bit: 10 = 1010, 1 = 0001, 15 = 1111, 11 = 1011, 3 = 0011.

![[lez007c-verilog-p55-fscanf-risultato.png]]
*p.55: il file e il risultato.*

### Leggere da una stringa e altre letture (pp. 56–57)
- **`$sscanf`** legge dati formattati da una **stringa** invece che da un file:
```verilog
integer code;
code = $sscanf(str, format, args);
```
  Funziona **esattamente come `$fscanf`**, ma il primo argomento è una stringa.

  > ⚠️ La slide scrive «Similar to $sscanf…»: intende «come $fscanf».
- **`c = $fgetc(fd);`** legge **un byte** da un file di testo.
- **`code = $fgets(str, fd);`**
  - `str` è un reg;
  - legge caratteri dal file finché `str` è **pieno**, oppure si incontra un **a capo**, oppure si arriva alla **fine del file**;
  - `code` è il numero di byte letti, oppure 0 in caso di errore.
- **`code = $fread(myreg, fd);`** legge da un **file binario** e mette il contenuto in myreg; code è il numero di byte letti.

### Esempio con commenti nel file (pp. 58–59)
Un file più complesso, letto con `$fgets` e `$sscanf`. Il file contiene due valori decimali per riga, ma **alcune righe sono commenti**: iniziano con `#` e non vanno lette.

Il file `myfile.txt`:
```
#this is a comment
1 10
4 5
#this is another comment
6 7
2 8
#this is a final comment
```
Il codice:
```verilog
`timescale 1ns/1ps
module fscanfTB2;
  integer myfd, nv, stop;
  reg [3:0] a, b;
  reg [1 : 8*50] myStr;          // stringa di 50 caratteri

  initial
    begin
      //open file
      myfd = $fopen("myfile.txt", "r");
      if (! myfd)
        $finish;

      //loop on the file
      while ( ! $feof(myfd) )
        begin
          stop = 0;
          //search for comments
          while (stop == 0)
            begin
              nv = $fgets(myStr, myfd);
              if ((myStr[1 : 8] != "#") || (nv == 0))
                stop = 1;
            end
          // the file is either finished or
          // the current line does not contain comments
          nv = $sscanf(myStr, "%d %d\n", a, b);
          if (nv > 0)
            $display("read %d values, a: %b, b: %b", nv, a, b);
        end

      $fclose(myfd);
      $finish;
    end
endmodule
```
Come funziona:
1. il ciclo esterno gira finché il file non è finito;
2. il ciclo interno legge **una riga alla volta** con `$fgets`, e si ferma quando trova una riga che **non inizia con `#`** (myStr[1:8] è il primo carattere) oppure quando non legge più niente (nv = 0);
3. a quel punto la riga è di dati, oppure il file è finito: `$sscanf` estrae i due numeri dalla stringa, e se ne ha letti si stampa.

Risultato:
```
read 2 values, a: 0001, b: 1010
read 2 values, a: 0100, b: 0101
read 2 values, a: 0110, b: 0111
read 2 values, a: 0010, b: 1000
```
Sono le quattro righe di dati (1 10, 4 5, 6 7, 2 8); le righe di commento sono state saltate.

![[lez007c-verilog-p58-fgets-sscanf.png]]
*p.58: il codice e il file.*

### Spostarsi nel file (p.60)
Si può scegliere la **posizione** del file in cui avverrà la prossima lettura o scrittura. A seconda del simulatore, può essere necessario che il file sia aperto **in aggiornamento**.
- **`myInteger = $ftell(fd);`** restituisce la **posizione corrente**, in byte.
- **`code = $fseek(fd, offset, operation);`** sposta la posizione:
  - operation **0**: la posizione diventa **offset**;
  - operation **1**: posizione corrente **più** offset;
  - operation **2**: **fine del file** più offset;
  - code vale **−1** in caso di errore, **0** altrimenti.
- **`code = $rewind(fd);`** equivale a `$fseek(fd, 0, 0)`: torna all'inizio.

### Flush ed errori (p.61)
- **`$fflush(fd)`, `$fflush(mcd)`, `$fflush()`** scrivono sul file i dati ancora nel **buffer**. Senza argomento il flush vale per **tutti** i file aperti.
- **`errno = $ferror(fd, str);`**
  - scrive in `str` una **descrizione testuale** dell'errore dell'ultima operazione sui file. `str` deve essere largo **almeno 640 bit**;
  - restituisce il **codice d'errore** in errno;
  - se l'ultima operazione non ha dato errori, restituisce **0** e svuota `str`.

---

## 13. Array e memorie (pp. 62–66)

### Array (pp. 62–63)
- Gli **array** raggruppano elementi del tipo dichiarato in oggetti **multidimensionali**.
- Ogni dimensione è rappresentata da un **intervallo di indirizzi**, scritto **dopo** il nome.
- Gli indici dell'intervallo devono essere **espressioni costanti intere**, e possono essere positivi, negativi o zero.

| Dichiarazione | Significato |
|---|---|
| `reg x [1:10];` | array di 10 elementi, ognuno un reg da 1 bit |
| `wire [0:7] y[5:0];` | array di 6 elementi, ognuno un wire da 8 bit |
| `reg [31:0] x [127:0];` | array di 128 elementi, ognuno un reg da 32 bit |

L'intervallo **prima** del nome è la larghezza di ogni elemento; quello **dopo** è il numero di elementi.

**Assegnamento (p.63):**
- si può assegnare un valore a **un elemento** con un solo assegnamento;
- **non** si possono assegnare dimensioni intere o parti di una dimensione, né usarle come valore in un'espressione;
- per assegnare un elemento serve **un indice per ogni dimensione**. L'indice può essere un'espressione.

```verilog
reg [7:0] myArray [1:10][1:128];
myArray[1][64] = 8'd10;     // si assegna un solo elemento dell'array
myArray[1][33:34] = 0;      // illegale: assegnamento di una parte della dimensione
```

### Memorie (pp. 64–65)
- Un array **monodimensionale** di elementi di tipo **reg** si chiama anche **memoria**.
- Le memorie servono a modellare **ROM**, **RAM** e **register file**.
- Ogni reg dell'array si chiama **elemento** o **parola** (*word*), e si indirizza con **un solo indice**.
- Verilog ha due task per **caricare** il contenuto di una memoria da un file:
  - **`$readmemb`** per valori **binari**;
  - **`$readmemh`** per valori **esadecimali**.
- Entrambe leggono file di testo, che possono contenere solo **commenti**, **spazi bianchi** e valori binari o esadecimali. Sono ammessi **x** e **z**, e `_` come separatore di cifre.

> **NOTA della slide:** le **ROM** si possono sintetizzare da un file RTL. La descrizione in **«stile decoder»**, con il `case`, è però riconosciuta meglio dal sintetizzatore, perché il contenuto della ROM non può cambiare. Una **RAM** di solito **non** si può sintetizzare da una descrizione RTL.

**Sintassi (p.65):**
```verilog
$readmemb("file_name", memory_name, start_addr, finish_addr);
$readmemh("file_name", memory_name, start_addr, finish_addr);
```
- Il **primo valore** letto dal file va nella posizione **start_addr** della memoria.
- I valori successivi riempiono gli elementi seguenti, **fino alla parola finish_addr**.
- start_addr e finish_addr sono **opzionali**. Se mancano, il primo valore va nella prima posizione della memoria, e il file si legge tutto, finché la memoria è piena o il file finisce.
- Il file può contenere una stringa che fissa l'**indirizzo dei valori successivi**:
```
@hh..h
```
  dove h è una cifra **esadecimale**; si può usare un numero qualsiasi di cifre.

### Esempio (p.66)
Il file `myfile.txt`:
```
//first address unspecified
/* the address will be defined by
the readmem "start address" argument */
01
02
03
@07 //address of the next word is 7
07 08 09 0a 0b 0c
@10 //address 16
10 11 12 13 14
```
Il testbench:
```verilog
module memreadTB;
  reg [7:0] myMem [1:128];
  integer i;
  initial
    begin
      //open file
      $readmemh("myfile.txt", myMem, 3, 16);
      for (i = 1; i < 22; i = i + 1)
        $display("address: %d, value: %d", i, myMem[i]);
      $finish;
    end
endmodule
```
Risultato:

| Indirizzo | Valore | Perché |
|---|---|---|
| 1, 2 | x | prima di start_addr |
| 3, 4, 5 | 1, 2, 3 | i primi tre valori, a partire da start_addr = 3 |
| 6 | x | `@07` salta l'indirizzo 6 |
| 7–12 | 7, 8, 9, 10, 11, 12 | da `@07`; 0a, 0b, 0c in esadecimale valgono 10, 11, 12 |
| 13, 14, 15 | x | `@10` salta questi indirizzi |
| 16 | 16 | `@10` è esadecimale, cioè l'indirizzo 16; il valore 10₁₆ vale 16 |
| 17–21 | x | finish_addr = 16: i valori 11, 12, 13, 14 del file non vengono caricati |

![[lez007c-verilog-p66-readmem-risultato.png]]
*p.66: il file, il testbench e il risultato.*

---

## Domande da esame

- Quando if-else e case descrivono logica combinatoria e quando una memoria; le quattro regole di p.12.
- Il modello del registro con reset asincrono e sincrono: perché rst non è nella lista degli eventi e perché arst si valuta per primo.
- case, casez, casex: value list, ordine, default, do-not-care; decoder e priority encoder.
- I quattro cicli.
- Task e funzioni: le quattro differenze; dichiarazione; input letti all'inizio e output scritti alla fine; prevedere l'output di my_task; task statici e automatic; la funzione ricorsiva.
- fork-join: quando si esce dal join; perché il task deve essere automatic; blocchi con nome e disable; blocchi annidati.
- Funzioni di tempo e di conversione; $finish e $stop; intervalli di $random e {$random}; ripetibilità del seed; $clog2.
- File: fd e mcd; tipi di apertura; scrivere su più file; $fscanf e il formato; $fgets e $sscanf; $fseek.
- Array e memorie; ROM e RAM nella sintesi; ricostruire il contenuto di una memoria dopo $readmemh.

_Aggiornato: 2026-10-16 — revisione completa sul PDF: aggiunti tutti i codici e gli esempi delle slide_
