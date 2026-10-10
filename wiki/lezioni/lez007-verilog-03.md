---
tipo: lezione
file_raw: "Lez007_Verilog03.pdf"
lezione: 9
pagine: "1-66"
---

# Lezione 9 — Verilog (parte 3)

> PDF: [[Lez007_Verilog03.pdf]]. Le slide non sono numerate: i numeri sono le pagine del PDF.

La terza parte su Verilog completa le istruzioni delle procedure e gli strumenti per i testbench: controllo di flusso (con il tema centrale di quando if e case descrivono logica combinatoria e quando una memoria), task e funzioni, fork-join, funzioni di sistema, file, array e memorie. Appunti a mano (✍️) alle pp. 7 e 10.

---

## Controllo di flusso: if-else, case, casez, casex, cicli (pp. 2–17)

Condizionali (`if-else`), decisioni a più vie (`case`, `casez`, `casex`) e cicli (`forever`, `repeat`, `while`, `for`). **Si usano solo dentro le procedure.**

### if-else

```
if (<expr 1>) <istruzione o blocco begin…end>
else if (<expr 2>) <…>
else <…>
```
- `else if` ed `else` si possono omettere.
- Un'espressione è **vera** se il risultato è diverso da zero e **senza x né z**.
- Si esegue **un solo** blocco: quello della prima espressione vera.
- È **logica combinatoria** solo se le espressioni **coprono tutti i casi**, compresi x e z; **altrimenti descrive una memoria**. L'**else** garantisce la copertura.

```verilog
always @ (A or B)
  if (A & B) C <= 1'b0;
  else       C <= 1'b1;     // NAND: senza else, C conserverebbe il valore → memoria
```

### Il modello del registro

Un registro si descrive **sempre** così (arst = reset asincrono, rst = reset sincrono):
```verilog
always @ (posedge clk or posedge arst)
begin
  if (arst)        Q <= 8'd0;
  else if (rst)    Q <= 8'd0;
  else             Q <= D;
end
```
- Il reset **sincrono non è nella lista degli eventi**.
- `arst` si valuta **per primo**: ha priorità e tiene il registro resettato anche su un fronte di clock.
- Se `arst` è falso, la procedura è partita per il clock, e si può controllare `rst`.
- Si usa `<=` per evitare le race.

È la versione Verilog di [[lez006-latch-registri|Lezione 6]].

### case

```
case (<case expression>)
  <value list 1> : <istruzione o blocco>
  <value list 2> : <istruzione o blocco>
  default        : <istruzione o blocco>
endcase
```
- I rami sono **mutuamente esclusivi**: se ne esegue uno solo.
- Una **value list** è una lista di espressioni separate da virgole (`8'd0, 8'd1 :`), in **OR** fra loro.
- Le liste si controllano **in ordine**: vince la **prima** che coincide.
- Nei circuiti si usano **costanti** nelle liste. Espressione e liste possono contenere **x** e **z**.
- **`default`** è opzionale: si esegue se nessuna lista coincide.

✍️ Appunto di p.7 sul default: «assicura che non ci siano memorie nel circuito sintetizzato».

### Decoder, case combinatorio, case con memoria

```verilog
module myDecoder (ctrl, mybus);          // ctrl a 4 bit → un solo filo a 1 su 8
input [3:0] ctrl;
output reg [7:0] mybus;
always @ (ctrl)
  case (ctrl)
    4'd0:    mybus <= 8'b0000_0001;
    4'd1:    mybus <= 8'b0000_0010;
    …
    4'd6:    mybus <= 8'b0100_0000;
    default  mybus <= 8'b1000_0000;      // ctrl da 7 a 15
  endcase
endmodule
```
- Con il **default** l'uscita è definita per **ogni** ingresso: è un **blocco combinatorio**, senza memoria.
- Lo stesso codice può fare da **ROM**. ✍️ Appunto: «non è una memoria».

**Questo invece NON è combinatorio**:
```verilog
always @ (A)
  case (A)
    1'b0:    Y[0] <= 1'b1;
    default  Y[1] <= 1'b1;      // nessun ramo assegna tutte le uscite → Y ricorda
  endcase
```
![[figura-verilog3-case-memoria.svg]]
*🧩 Figura mia: dopo il primo A = 1, Y resta 11 per sempre.*

**Il case è combinatorio quando**:
1. la case expression contiene **tutti gli ingressi**;
2. non usa **posedge** né **negedge**;
3. i segnali modificati sono le **uscite**;
4. **tutte le uscite** sono definite **per ogni valore** della case expression.

### case nel testbench e priority encoder

Nel testbench il case riconosce i valori sconosciuti e flottanti:
```verilog
case (generatedSignal)
  1'bx:    $display("signal is unknown");
  1'bz:    $display("signal is floating");
  default  $display("signal is %b", generatedSignal);
endcase
```
La case expression può essere una **costante**. È il caso del **priority encoder**, in cui almeno un bit di mybus è a 1, e vince il primo bit a 1 nell'ordine delle liste:
```verilog
case (1'b1)
  mybus[0]: ctrl <= 2'b00;
  mybus[1]: ctrl <= 2'b01;
  mybus[2]: ctrl <= 2'b10;
  default   $display("error detected");
endcase
```

### casez e casex

I **do-not-care** sono bit che non servono a calcolare l'uscita. Nel priority encoder, se mybus[0] = 1 gli altri bit non contano.
- **`casez`**: i bit **z** sono do-not-care. Il simbolo `?` si usa al posto di z.
- **`casex`**: i bit **z e x** sono do-not-care.

```verilog
casez (mybus)
  3'b??1:  ctrl <= 2'b00;
  3'b?10:  ctrl <= 2'b01;
  3'b100:  ctrl <= 2'b10;
  default  $display("error detected");
endcase
```
![[figura-verilog3-decoder-encoder.svg]]
*🧩 Figura mia: la tabella completa del decoder e del priority encoder.*

🧩 Con mybus = 000 il default non assegna `ctrl`. Per la regola di p.12 sarebbe una memoria: in un circuito il default deve assegnare un valore.

### Cicli

| Ciclo | Comportamento |
|---|---|
| `forever <blocco>` | ripete per sempre (per es. `forever #5 clk = ~clk;`) |
| `repeat (n) <blocco>` | ripete n volte; se n è x o z, zero volte |
| `while (expr) <blocco>` | ripete finché expr è vera |
| `for (init; expr; step) <blocco>` | esegue init; finché expr è vera esegue il blocco e poi step |

> 🎯 Esame: quando if e case sono combinatori e quando descrivono memoria; il modello del registro; case, casez, casex; i cicli.

---

## Task e funzioni in Verilog (pp. 18–28)

Task e funzioni eseguono procedure comuni da più punti e spezzano procedure lunghe. Hanno argomenti d'ingresso e d'uscita.

| | Funzione | Task |
|---|---|---|
| Tempo | si esegue in **una** unità di tempo | può contenere **controlli del tempo** (`#`, `@`) |
| Chiamate | **non** può attivare un task | può attivare task e funzioni |
| Argomenti | almeno un **input**; **nessun output né inout** | zero o più, di **qualunque** tipo |
| Ritorno | **un** valore: si usa nelle espressioni | nessun valore |

### Task

```verilog
task my_task (input a, b, inout c, output d,e);   // oppure le porte nel corpo
  begin
    d = a ^ c;
    e = b & c;
    c = (a) ? 1'b1 : 1'b0;
  end
endtask
```
- Gli **input** si possono solo leggere, gli **output** solo scrivere.
- Gli input vengono **letti all'inizio**, gli output **scritti alla fine**: per questo sono sicuri **solo gli assegnamenti bloccanti**.
- Il task si dichiara **nel modulo** e si attiva **dentro una procedura**. Gli argomenti si passano **nell'ordine della dichiarazione**: `my_task(myA, myB, myC, myD, myE);`.

Esempio della slide: myA = 1, myB = 0, myC = 1, poi due chiamate (la seconda con myA = 0). Risultato:
```
A: 1, B: 0, C: 1, D: x, E: x      // prima della chiamata
A: 1, B: 0, C: 1, D: 0, E: 0      // d = 1^1 = 0, e = 0&1 = 0, c = 1
A: 0, B: 0, C: 0, D: 1, E: 0      // d = 0^1 = 1 (c letto all'inizio), c = 0
```

**Task statici e automatic**:
- i task sono **statici**: le variabili dichiarate sono **condivise** fra tutte le esecuzioni contemporanee;
- con **`automatic`** il task è **rientrante**, e ogni esecuzione ha le sue copie.

### Funzioni

- Le porte sono **solo input**.
- L'intestazione `function [range] nome` dichiara implicitamente l'**uscita**: il valore si restituisce assegnandolo al nome.

```verilog
function [7:0] getbyte(input [15:0] address);
begin
  getbyte = result_expression;
end
endfunction

function automatic integer factorial;        // ricorsiva: serve automatic
input [31:0] operand;
if (operand >= 2) factorial = factorial (operand - 1) * operand;
else              factorial = 1;
endfunction
```
🧩 factorial(4) = 4·3·2·1 = 24. Le chiamate sono annidate, e ognuna ha bisogno del suo `operand`: per questo serve `automatic`.

> 🎯 Esame: le 4 differenze; argomenti dei task (input all'inizio, output alla fine); `automatic`.

---

## fork-join, blocchi con nome e disable (pp. 29–34)

```
fork
  <dichiarazioni>
  <blocco parallelo>
join
```
- Nel **blocco parallelo** tutte le istruzioni partono **allo stesso tempo** di simulazione, anche se sono task.
- Le istruzioni dopo il **`join`** aspettano che **tutto** il blocco sia finito.

🧩 `fork #5 a = 1; #10 b = 1; join` cambia a a 5 e b a 10. Con `begin … end` b cambierebbe a 15.

### Esempio

```verilog
`timescale 1ns/1ps
module forkTest;
  task automatic delay_childs;
    input integer myNum;
    input time myDel;
    begin
      #myDel;
      $display("%fns: terminated child # %d\n",$realtime,myNum);
    end
  endtask
  initial begin
    fork
      delay_childs(.myNum(1),.myDel(2));
      delay_childs(.myNum(2),.myDel(1));
    join
    $display("%fns: exit from fork\n",$realtime);
  end
endmodule
```
Output: `1.000000ns: terminated child # 2` · `2.000000ns: terminated child # 1` · `2.000000ns: exit from fork`.
- Le due istanze partono insieme; la prima dura 2 ns, la seconda 1 ns.
- Il task è **automatic**, altrimenti le due chiamate vedrebbero gli stessi ingressi.

![[figura-verilog3-fork-join.svg]]
*🧩 Figura mia: i rami del fork-join e dei blocchi annidati di p.34 nel tempo.*

### Blocchi con nome, disable, annidamento

- Un blocco può avere un **nome**, scritto `: nome` dopo `begin` o `fork`. Così può avere variabili locali e fare da argomento di task e funzioni.
- **`disable nome;`** ferma un blocco con nome, o un task:
```verilog
begin : block_name
  rega = regb;
  disable block_name;
  regc = rega;          // non viene mai eseguita
end
```
- Blocchi sequenziali e paralleli si possono **annidare** in qualunque ordine. Nell'esempio di p.34 un `fork` contiene due blocchi che aspettano `@(negedge clk)` e `@(posedge clk)`. Con clk che sale a 10 ns e scende a 20 ns, l'output è: posedge a 10 ns, negedge a 20 ns, uscita dal fork a 20 ns.

> 🎯 Esame: fork-join contro begin-end; quando si esce dal join; perché serve automatic; disable.

---

## Funzioni di sistema: tempo, conversioni, controllo, numeri casuali, matematica (pp. 35–41)

Funzioni e task con il prefisso `$`, per la simulazione. Le funzioni si usano come operandi nelle espressioni.

| Gruppo | Funzioni |
|---|---|
| **Tempo** | `$time`: intero a 64 bit · `$stime`: unsigned a 32 bit (i 32 bit bassi) · `$realtime`: reale. Tutte scalate all'unità di `` `timescale `` del modulo |
| **Conversioni** | `$rtoi` (reale → intero, troncando: 123.45 → 123) · `$itor` (123 → 123.0) · `$realtobits` / `$bitstoreal` (reale ↔ 64 bit IEEE 754) · `$signed` / `$unsigned` (stessi bit, interpretazione diversa) |
| **Controllo** | `$finish(n)`: esce dal simulatore; n = 0 nessun messaggio, 1 tempo e posizione, 2 anche memoria e CPU · `$stop(n)`: sospende la simulazione (simulatori interattivi) |

### Numeri casuali

- **`$random(seed)`** restituisce un intero con segno a 32 bit, uniforme. Il seed è opzionale ed è una variabile (non una costante), aggiornata a ogni chiamata.
- **`$random % b`** sta in [−b+1, b−1]; **`{$random} % b`** sta in [0, b−1], perché la concatenazione rende il numero unsigned.
- Distribuzioni: `$dist_uniform`, `$dist_normal`, `$dist_exponential`, `$dist_poisson`, `$dist_chi_square`, `$dist_t`, `$dist_erlang`. Gli argomenti sono interi; mean, gradi di libertà e k_stage devono essere > 0.
- **Lo stesso seed dà sempre gli stessi valori:** la simulazione è ripetibile.

### Funzioni matematiche

- **`$clog2(x)`**: ⌈log₂ x⌉, con ingresso e uscita interi. Per esempio `$clog2(256)` = 8, cioè i bit d'indirizzo di una memoria da 256 parole.
- Con ingresso e uscita **reali**:
  - `$ln`, `$log10`, `$exp`, `$sqrt`, `$pow(x,y)`, `$floor`, `$ceil`;
  - funzioni trigonometriche e iperboliche e le loro inverse;
  - `$atan2(x,y)`, `$hypot(x,y)` = √(x² + y²).

> 🎯 Esame: `$time` e `$realtime`; `$finish` e `$stop`; intervalli di `$random`; `$clog2`.

---

## Lavorare con i file in Verilog (pp. 42–61)

- `$fopen` apre un file in lettura, scrittura o aggiornamento e crea un **descrittore** unico; `$fclose` lo chiude. Ogni descrittore memorizza la **posizione** della prossima operazione.
- **fd** (*file descriptor*): valore a 32 bit. STDIN, STDOUT e STDERR sono già aperti, con fd 32'h8000_0000, …_0001, …_0002.
- **mcd** (*multichannel descriptor*): 32 bit, ognuno corrispondente a un file aperto in **scrittura**. Il bit 0 è STDOUT. Con più bit a 1 si scrive in più file con una sola operazione.

> ⚠️ La slide p.43 dice che l'MSB dell'fd è sempre 0, ma i suoi fd di esempio hanno MSB = 1. Nello standard IEEE 1364 il bit 31 dell'fd vale sempre **1**, e distingue l'fd da un mcd.

```verilog
my_fd  = $fopen("filename", "r");   // tipi: "r", "w", "a", "r+", "w+", "a+"; fd = 0 se fallisce
my_mcd = $fopen("filename");        // senza tipo: mcd, file aperto in scrittura
$fclose(my_fd);
while (! $feof(my_fd)) …            // fine del file
```

| Tipo | Significato |
|---|---|
| `"r"` | lettura |
| `"w"` | tronca o crea, in scrittura |
| `"a"` | aggiunge in fondo, o crea |
| `"r+"`, `"w+"`, `"a+"` | come sopra, in aggiornamento (lettura e scrittura) |

### Scrivere

- `$fdisplay`, `$fwrite`, `$fstrobe`, `$fmonitor` sono come le task di stampa ([[lez007-verilog-02|Lezione 8]]), ma il primo argomento è un fd o un mcd.
- Con i mcd si scrive in più file insieme:
```verilog
f1 = $fopen("file1.txt");  f2 = $fopen("file2.txt");   // mcd
both = f1 | f2;                  // OR dei bit: i due file
withterminal = 1 | both;         // più il bit 0: STDOUT
$fdisplay(both, "this will be written in the two files");
```
- `$swrite(reg, ...)` e `$sformat(reg, formato, ...)` scrivono una stringa formattata in un `reg`.

### Leggere

- **`code = $fscanf(fd, format, args);`** legge dati formattati. `code` = numero di valori assegnati.
- **Il formato:**
  - uno spazio corrisponde a uno o più spazi del file;
  - `\\`, `\"` e `%%` sono caratteri speciali;
  - il testo normale va trovato uguale nel file;
  - gli specificatori hanno la forma `%*<n><tipo>`: `*` salta il valore, `n` è il numero massimo di caratteri, il tipo è b, o, d, h/x, f/e/g, c, s (oppure u per il percorso gerarchico).
- **`$sscanf(str, format, args)`** fa lo stesso su una stringa. La slide p.56 scrive «$sscanf» dove intende «$fscanf».
- **`$fgetc(fd)`** legge un byte; **`$fgets(str, fd)`** legge una riga; **`$fread(reg, fd)`** legge da un file binario.

Esempio (p.54–55): file «10 1 / 0 15 / 11 3», con `reg [3:0] a, b`.
```verilog
while (! $feof(fd)) begin
  nvals = $fscanf(fd, "%d %d\n", a, b);
  $display("read %d values, a: %b, b: %b", nvals, a, b);
end
```
Output: `a: 1010, b: 0001` · `a: 0000, b: 1111` · `a: 1011, b: 0011`.

Nell'esempio di p.58–59 il file contiene righe di commento che iniziano con `#`:
1. `$fgets` legge le righe e salta quelle che iniziano con `#`;
2. `$sscanf` estrae i due numeri da ogni riga rimasta.

### Posizione, flush, errori

- **Posizione nel file:**
  - `$ftell(fd)` dà la posizione corrente, in byte;
  - `$fseek(fd, offset, op)` la sposta: op 0 = dall'inizio, 1 = dalla posizione corrente, 2 = dalla fine;
  - `$rewind(fd)` equivale a `$fseek(fd, 0, 0)`.
- **Flush:** `$fflush` scrive i dati ancora nel buffer.
- **Errori:** `$ferror(fd, str)` dà il codice e la descrizione dell'ultimo errore, oppure 0.

> 🎯 Esame: fd e mcd; tipi di apertura; scrivere in più file; `$fscanf` e il suo valore di ritorno.

---

## Array e memorie in Verilog (pp. 62–66)

Gli **array** raggruppano elementi in oggetti multidimensionali. L'intervallo di ogni dimensione si scrive **dopo** il nome, con indici costanti interi.

| Dichiarazione | Significato |
|---|---|
| `reg x [1:10];` | 10 elementi da 1 bit |
| `wire [0:7] y[5:0];` | 6 elementi da 8 bit |
| `reg [31:0] x [127:0];` | 128 elementi da 32 bit |

Si assegna **un elemento alla volta**, con un indice per ogni dimensione. Non si possono assegnare né usare dimensioni intere o parti di dimensione:
```verilog
reg [7:0] myArray [1:10][1:128];
myArray[1][64] = 8'd10;     // lecito
myArray[1][33:34] = 0;      // illegale
```

### Memorie

- Un array **monodimensionale di `reg`** è una **memoria**: modella ROM, RAM e register file. Ogni elemento è una **parola**.
- **`$readmemb`** (valori binari) e **`$readmemh`** (valori esadecimali) caricano la memoria da un file di testo. Il file contiene commenti, spazi e valori, con x, z e `_` ammessi.
```verilog
$readmemh("file_name", memory_name, start_addr, finish_addr);
```
- Il primo valore va in `start_addr`, i successivi a seguire, fino a `finish_addr`. I due indirizzi sono opzionali: se mancano, si riempie dall'inizio finché ci sono valori o spazio.
- Nel file, **`@hh…h`** (esadecimale) fissa l'indirizzo dei valori successivi.
- **NOTA della slide:** le **ROM** si sintetizzano, e la descrizione in **«stile decoder»** con `case` è riconosciuta meglio. Le **RAM** di solito **non** si sintetizzano da RTL.

### Esempio

Il file contiene `01 02 03`, poi `@07` seguito da `07 08 09 0a 0b 0c`, poi `@10` seguito da `10 11 12 13 14`.
```verilog
reg [7:0] myMem [1:128];
$readmemh("myfile.txt", myMem, 3, 16);
```
Risultato:
- 01, 02, 03 → indirizzi **3, 4, 5**;
- @07 → **7…12** (0a = 10, 0b = 11, 0c = 12);
- @10, cioè **16** → il valore 0x10 = 16 va all'indirizzo 16;
- 11…14 sono oltre `finish_addr` e vengono ignorati;
- tutti gli altri indirizzi restano **x**.

![[figura-verilog3-readmemh.svg]]
*🧩 Figura mia: la memoria dagli indirizzi 1 a 21 dopo il `$readmemh`.*

> 🎯 Esame: dichiarare e usare gli array; memoria; ROM sintetizzabile e RAM no; ricostruire una memoria dopo `$readmemh`.

---

## Verilog: if, case e circuiti combinatori (esercizi)

### Metodo
1. **Ingressi:** tutti nella lista degli eventi o nella case expression.
2. **Copertura:** ogni ramo, con `else`/`default`, assegna **tutte** le uscite? Se no, c'è memoria.
3. **Registri:** sempre il modello `always @(posedge clk or posedge arst)` con `if (arst) … else if (rst) … else …` e `<=`.

### Casi svolti
### Caso 1 — Decoder
ctrl = 3 → ramo `4'd3` → 0000_1000. ctrl = 7 o 12 → `default` → 1000_0000. Il circuito è combinatorio, perché il default copre i valori da 7 a 15.

### Caso 2 — Il case di p.11 ha memoria
Sequenza A = 0, 1, 0 → Y = x1, poi 11, poi ancora **11** (invece di 01). Nessun ramo rimette i bit a 0.
**Correzione:** `1'b0: Y <= 2'b01; default: Y <= 2'b10;`.

### Caso 3 — Priority encoder (pp. 14–16)

| mybus | Vince | ctrl |
|---|---|---|
| 101 | `mybus[0]` / `3'b??1` | 00 |
| 110 | `mybus[1]` / `3'b?10` | 01 |
| 100 | `mybus[2]` / `3'b100` | 10 |
| 000 | default (errore) | non assegnato → memoria |

### Caso 4 — Registro con reset

| Evento | arst | rst | Q dopo |
|---|---|---|---|
| posedge arst a metà ciclo | 1 | — | 0, subito |
| posedge clk | 0 | 1 | 0, sul fronte |
| rst = 1 senza fronte | 0 | 1 | invariato |
| posedge clk | 0 | 0 | D |

### Trappole
- if senza else, case senza default: latch non voluto.
- Un ramo che assegna solo una parte delle uscite.
- rst nella lista degli eventi (diventerebbe asincrono); arst valutato dopo rst.

---

## Verilog: testbench con task, fork-join, file e memorie (esercizi)

### Metodo
- **Task:** input letti all'inizio, output scritti alla fine.
- **fork-join:** i rami partono insieme; il join aspetta il più lento.
- **`$readmemh`:** si segue l'indirizzo corrente; `@hh` è esadecimale; ci si ferma a finish_addr.

### Caso 1 — Il task my_task (pp. 21–24)
- 1ª chiamata (a = 1, b = 0, c = 1): d = 1^1 = 0, e = 0&1 = 0, c = 1.
- 2ª chiamata (a = 0): d = 0^1 = **1**, perché c è letto all'inizio e vale ancora 1; poi c = 0.

### Caso 2 — fork-join (pp. 30–31)
I due figli partono a 0 ns. Il figlio 2 (ritardo 1) stampa a **1 ns**, il figlio 1 (ritardo 2) a **2 ns**; il join esce a **2 ns**. Con `begin…end` le uscite sarebbero a 2, 3 e 3 ns.

### Caso 3 — Intervalli di $random (p.39)
`$random % 6` va da −5 a 5; `{$random} % 6` da 0 a 5.

### Caso 4 — $readmemh (p.66)
Con `start_addr` = 3 e `finish_addr` = 16:
- 01–03 → indirizzi 3–5;
- @07 → indirizzi 7–12;
- @10 → indirizzo 16;
- il resto vale x.

### Trappole
- `<=` sulle uscite di un task: si restituisce il valore vecchio.
- Task chiamati in parallelo senza `automatic`.
- `$random % b` senza `{}` dà anche valori negativi.
- `$fopen` fallito restituisce fd = 0: va controllato.

_Aggiornato: 2026-10-10 — file unico per il PDF_
