---
tipo: concetto
importanza_esame: media
prerequisiti: ["descrizione-procedurale-verilog", "controllo-di-flusso-verilog"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=18", "Lez007_Verilog03.pdf#page=19", "Lez007_Verilog03.pdf#page=20", "Lez007_Verilog03.pdf#page=21", "Lez007_Verilog03.pdf#page=22", "Lez007_Verilog03.pdf#page=23", "Lez007_Verilog03.pdf#page=24", "Lez007_Verilog03.pdf#page=25", "Lez007_Verilog03.pdf#page=26", "Lez007_Verilog03.pdf#page=27", "Lez007_Verilog03.pdf#page=28"]
---

# Task e funzioni in Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=18]]

**Task** e **funzioni** permettono di eseguire procedure comuni da **più punti** di una descrizione, e di **spezzare procedure grandi** in parti più piccole, più facili da leggere e da correggere. Come in un linguaggio di programmazione, hanno **argomenti d'ingresso e d'uscita**.

**Le regole che li distinguono:**

| | **Funzione** | **Task** | Esempio (🧩) |
|---|---|---|---|
| Tempo | si esegue **in una sola unità di tempo di simulazione** | può contenere **istruzioni di controllo del tempo** | in una funzione `#10` non è ammesso; in un task sì |
| Chi può chiamare chi | **non può** attivare un task | può attivare altri **task e funzioni** | un task di prova può chiamare `parita(x)`; una funzione non può chiamare `prova(...)` |
| Argomenti | **almeno un input**; **nessun output né inout** | **zero o più** argomenti, di **qualunque** tipo | `function f (input [7:0] a)` · `task t (input a, output b)` |
| Valore restituito | restituisce **un solo valore**: si usa come **operando** nelle espressioni | **non** restituisce valori | `y = f(a) + 1;` è lecito; `y = t(a);` no |

## Spiegazione

### I task: sintassi
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=19]]

Due forme di dichiarazione:
```
task [ automatic ] <task name> (<port list>);    task [ automatic ] <task name>;
  <declaration>                                    <port list>
  <statement or sequential block>                  <declaration>
endtask                                            <statement or sequential block>
                                                 endtask
```
- **`automatic`** è una parola chiave **opzionale** (vedi sotto).
- La lista delle porte si può mettere **nel corpo** del task.
- Ogni porta può essere **input**, **output** o **inout**.
- La sezione `<declaration>` dichiara **variabili locali, parametri**, ecc.
- Il blocco sequenziale sta fra **`begin`** ed **`end`**.

### I task: esempi e passaggio degli argomenti
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=20]] – [[Lez007_Verilog03.pdf#page=24]]

Lo stesso task nelle due forme:
```verilog
task my_task;                         task my_task (input a, b, inout c, output d,e);
  input a, b;                           begin
  inout c;                                d = a ^ c;
  output d,e;                             e = b & c;
  begin                                   c = (a) ? 1'b1 : 1'b0;
    d = a ^ c;                          end
    e = b & c;                        endtask
    c = (a) ? 1'b1 : 1'b0;
  end
endtask
```

Regole ([[Lez007_Verilog03.pdf#page=20]]):
- dentro il task gli **input si possono solo leggere** e gli **output solo scrivere**;
- gli **input vengono letti all'inizio** dell'esecuzione;
- gli **output vengono scritti alla fine** dell'esecuzione: **sono sicuri solo gli assegnamenti bloccanti**.

🧩 **Perché solo il bloccante.** Il valore delle uscite viene copiato nelle variabili del chiamante quando il task finisce. Con `<=` l'aggiornamento sarebbe ancora nella coda non bloccante ([[modello-di-esecuzione-verilog]]): il task finirebbe prima che la variabile locale abbia il valore nuovo, e verrebbe copiato il valore vecchio.

**Uso nel testbench:**
```verilog
`timescale 1ns/1ps
module myTB();
task my_task (input a, b, inout c, output d,e);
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
- Il task è **dichiarato nel modulo** e **attivato dentro una procedura** ([[Lez007_Verilog03.pdf#page=22]]).
- Gli argomenti vengono passati **nello stesso ordine della dichiarazione** del task ([[Lez007_Verilog03.pdf#page=23]]).

Risultato della simulazione ([[Lez007_Verilog03.pdf#page=24]]):
```
A: 1, B: 0, C: 1, D: x, E: x
A: 1, B: 0, C: 1, D: 0, E: 0
A: 0, B: 0, C: 0, D: 1, E: 0
```

#### Derivazione — perché proprio questi valori
> 🧩 Passaggi miei

| Riga | Calcolo | A | B | C | D | E |
|---|---|---|---|---|---|---|
| 1ª stampa | D, E mai assegnati → x | 1 | 0 | 1 | x | x |
| 1ª chiamata | d = a ^ c = 1 ^ 1 = 0 · e = b & c = 0 & 1 = 0 · c = a ? 1 : 0 = 1 | 1 | 0 | 1 | 0 | 0 |
| 2ª chiamata (myA = 0) | d = 0 ^ 1 = **1** (c letto all'**inizio**, vale ancora 1) · e = 0 & 1 = 0 · c = a ? 1 : 0 = **0** | 0 | 0 | 0 | 1 | 0 |

Nella seconda chiamata d usa il **vecchio** c (1), perché gli input si leggono all'inizio. Il nuovo c (0) viene restituito al chiamante solo alla fine, come inout.

### Task statici e automatic
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=25]]

- I task sono **statici**: tutti gli elementi dichiarati sono allocati **staticamente**, e sono **condivisi** fra tutte le esecuzioni del task attive nello stesso momento.
- La parola chiave **`automatic`** dichiara un task **rientrante**: gli elementi dichiarati vengono allocati **dinamicamente** per **ogni** esecuzione concorrente.

🧩 **Esempio:** due chiamate dello stesso task partono insieme in un `fork`. Senza `automatic` condividono le stesse variabili d'ingresso, e la seconda sovrascrive la prima: alla fine entrambe vedono gli stessi valori. Con `automatic` ognuna ha le sue copie. È il caso di [[fork-join-e-blocchi-verilog]].

### Le funzioni
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=26]], [[Lez007_Verilog03.pdf#page=27]]

```
function [ automatic ] <f-declaration> (<input list>);    function [ automatic ] <f-declaration>;
  <declaration>                                             <input list>
  <statement or sequential block>                           <declaration>
endfunction                                                 <statement or sequential block>
                                                          endfunction
```
- `automatic` ha **lo stesso significato** che nei task.
- La lista degli input può stare **nel corpo** della funzione.
- **Ogni porta può essere SOLO un input.**
- `<declaration>` dichiara le variabili locali; il blocco sta fra `begin` ed `end`.
- **`<f-declaration>` dichiara implicitamente l'argomento d'uscita** della funzione, e segue la **sintassi della dichiarazione di una variabile** ([[Lez007_Verilog03.pdf#page=27]]). Il valore si restituisce assegnandolo al **nome** della funzione.

**Esempi** ([[Lez007_Verilog03.pdf#page=28]]):
```verilog
function [7:0] getbyte(input [15:0] address);
begin
  /* code to extract byte from memory */
  getbyte = result_expression;     // il valore restituito: si assegna al nome
end
endfunction

function automatic integer factorial;
input [31:0] operand;
integer i;
if (operand >= 2)
  factorial = factorial (operand - 1) * operand;   // ricorsione: serve automatic
else
  factorial = 1;
endfunction
```

#### Derivazione — factorial(4)
> 🧩 Passaggi miei

$$
\begin{aligned}
\text{factorial}(4) &= \text{factorial}(3)\cdot 4 && 4 \ge 2\\
\text{factorial}(3) &= \text{factorial}(2)\cdot 3 && 3 \ge 2\\
\text{factorial}(2) &= \text{factorial}(1)\cdot 2 && 2 \ge 2\\
\text{factorial}(1) &= 1 && 1 < 2\\
\Rightarrow \text{factorial}(4) &= 1\cdot2\cdot3\cdot4 = 24
\end{aligned}
$$
Le quattro chiamate sono attive **contemporaneamente**, una dentro l'altra. Ognuna ha bisogno del **suo** `operand`, ed è il motivo per cui la funzione ricorsiva dev'essere `automatic`.

**Una funzione semplice nel circuito** (🧩): la parità come funzione, usata in un `assign`:
```verilog
function parita (input [7:0] x);
  parita = ^x;              // XOR di riduzione
endfunction

assign p = parita(dato);    // dato = 8'b1011_0000 → tre 1 → p = 1
```
📚 Le funzioni senza ritardi descrivono pura logica combinatoria e di solito sono sintetizzabili. I task con `#` e `$display` servono solo ai testbench (vedi anche la nota di [[Lez007_Verilog01.pdf#page=20]] in [[modulo-verilog]]).

> 🎯 Esame: le 4 differenze fra task e funzione; come si passano gli argomenti a un task (input letti all'inizio, output scritti alla fine); a cosa serve `automatic`; come restituisce il valore una funzione.

## Perché importa

I task sono il modo di scrivere testbench ordinati, per esempio «applica un vettore e controlla il risultato». Le funzioni permettono di riusare pezzi di logica combinatoria e di calcolare costanti, come `$clog2` ([[funzioni-di-sistema-verilog]]).

## Connessioni

- [[descrizione-procedurale-verilog]]: task e funzioni si chiamano dalle procedure.
- [[fork-join-e-blocchi-verilog]]: task `automatic` eseguiti in parallelo.
- [[modello-di-esecuzione-verilog]]: perché nei task è sicuro solo `=`.
- [[modulo-verilog]]: dove si dichiarano, nella sezione `<task/functions/variables>`.

## Fonti

- [[verilog-parte-3]]
- [[Lez007_Verilog03.pdf#page=18]] – [[Lez007_Verilog03.pdf#page=28]]

_Aggiornato: 2026-10-08 — creazione da ingest Lez007_Verilog03.pdf_
