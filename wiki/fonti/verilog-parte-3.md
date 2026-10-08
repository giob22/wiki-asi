---
tipo: fonte
titolo: "Verilog — parte 3: controllo di flusso, registri, task e funzioni, fork-join, funzioni di sistema, file, array e memorie"
file_raw: "Lez007_Verilog03.pdf"
pagine: "1-66"
data_ingest: 2026-10-08
formato: slide-pdf
argomenti: [if-else, case, casez, casex, default, decoder, priority encoder, do-not-care, logica combinatoria vs memoria, registro con reset sincrono e asincrono, cicli forever repeat while for, task, function, automatic, fork-join, blocchi con nome, disable, funzioni di sistema, $time, $stime, $realtime, conversioni, $finish, $stop, $random, distribuzioni, funzioni matematiche, $clog2, file, descrittori, multicanale, $fopen, $fclose, $feof, $fdisplay, $swrite, $sformat, $fscanf, $sscanf, $fgets, $fgetc, $fread, $fseek, $ftell, $rewind, $fflush, $ferror, array, memorie, $readmemb, $readmemh]
---

# Verilog — parte 3 — Lez007_Verilog03.pdf

## Sommario

Terza lezione su [[verilog]] ([[Lez007_Verilog03.pdf#page=1]]). Completa le istruzioni usabili nelle procedure e gli strumenti per i testbench.

- **Controllo di flusso:** `if-else`, `case`, `casez`, `casex` e i quattro cicli. Il tema centrale è **quando un `if` o un `case` descrive logica combinatoria e quando descrive una memoria**: tutte le uscite devono essere definite per tutti i casi, e `else`/`default` lo garantiscono. Esempi: decoder, priority encoder, il **modello di registro** con reset asincrono e sincrono ([[controllo-di-flusso-verilog]]).
- **Task e funzioni:** differenze, sintassi, passaggio degli argomenti, `automatic` ([[task-e-funzioni-verilog]]).
- **fork-join**, blocchi con nome, `disable`, blocchi annidati ([[fork-join-e-blocchi-verilog]]).
- **Funzioni di sistema:**
  - tempo, conversione, controllo della simulazione;
  - numeri casuali e distribuzioni;
  - funzioni matematiche, fra cui `$clog2`.

  Vedi [[funzioni-di-sistema-verilog]].
- **File:**
  - descrittori e descrittori multicanale;
  - apertura, chiusura, scrittura, lettura formattata, posizionamento.

  Vedi [[file-in-verilog]].
- **Array e memorie:** `$readmemb` e `$readmemh`; ROM sintetizzabili contro RAM ([[array-e-memorie-verilog]]).

## Punti chiave

1. if-else, case, casez, casex e i cicli si usano solo dentro le procedure ([[Lez007_Verilog03.pdf#page=2]]).
2. if-else: un'espressione è vera se il risultato è non zero, non x, non z; si esegue un solo blocco. Descrive logica combinatoria solo se copre tutti i casi, altrimenti una memoria; l'`else` garantisce la copertura ([[Lez007_Verilog03.pdf#page=3]], [[Lez007_Verilog03.pdf#page=4]]).
3. Il registro si descrive sempre con `always @(posedge clk or posedge arst)`: priorità al reset asincrono, poi quello sincrono, con assegnamento non bloccante ([[Lez007_Verilog03.pdf#page=5]]).
4. case:
   - rami mutuamente esclusivi, se ne esegue uno solo;
   - le liste di valori sono in OR e vengono controllate in ordine;
   - i valori possono contenere x e z;
   - `default` è opzionale ([[Lez007_Verilog03.pdf#page=6]] – [[Lez007_Verilog03.pdf#page=9]]).
5. Il decoder 4→8 con `default` è combinatorio e può fare da ROM ([[Lez007_Verilog03.pdf#page=10]]). Un case che non assegna tutte le uscite descrive memoria ([[Lez007_Verilog03.pdf#page=11]]). Le quattro condizioni per un case combinatorio ([[Lez007_Verilog03.pdf#page=12]]).
6. case nel testbench per riconoscere x e z ([[Lez007_Verilog03.pdf#page=13]]). Case con espressione costante: priority encoder ([[Lez007_Verilog03.pdf#page=14]]).
7. Do-not-care: casez tratta z, e `?`, come indifferenti; casex tratta come indifferenti sia z sia x ([[Lez007_Verilog03.pdf#page=15]], [[Lez007_Verilog03.pdf#page=16]]).
8. Cicli: forever, repeat, while, for ([[Lez007_Verilog03.pdf#page=17]]).
9. Task e funzioni: 4 regole che li distinguono; sintassi; esempi con l'output del simulatore; task statici e `automatic` ([[Lez007_Verilog03.pdf#page=18]] – [[Lez007_Verilog03.pdf#page=28]]).
10. fork-join: blocco parallelo; il join aspetta tutti i rami. Blocchi con nome, `disable`, annidamento ([[Lez007_Verilog03.pdf#page=29]] – [[Lez007_Verilog03.pdf#page=34]]).
11. Funzioni di sistema: `$time`, `$stime`, `$realtime`; conversioni; `$finish`, `$stop`; `$random` e distribuzioni; funzioni matematiche ([[Lez007_Verilog03.pdf#page=35]] – [[Lez007_Verilog03.pdf#page=41]]).
12. File: fd e mcd, `$fopen`, `$fclose`, `$feof`, `$fdisplay`…, `$swrite`/`$sformat`, `$fscanf`/`$sscanf`, `$fgetc`/`$fgets`/`$fread`, `$ftell`/`$fseek`/`$rewind`, `$fflush`/`$ferror` ([[Lez007_Verilog03.pdf#page=42]] – [[Lez007_Verilog03.pdf#page=61]]).
13. Array multidimensionali; si assegna solo un elemento alla volta. La memoria è un array monodimensionale di `reg`, caricabile con `$readmemb`/`$readmemh` ([[Lez007_Verilog03.pdf#page=62]] – [[Lez007_Verilog03.pdf#page=66]]).

## Concetti introdotti

- [[controllo-di-flusso-verilog]]
- [[task-e-funzioni-verilog]]
- [[fork-join-e-blocchi-verilog]]
- [[funzioni-di-sistema-verilog]]
- [[file-in-verilog]]
- [[array-e-memorie-verilog]]
- Aggiornati: [[reset-sincrono-e-asincrono]] (il modello Verilog del registro), [[descrizione-procedurale-verilog]], [[system-task-verilog]], [[tipi-di-dato-verilog]], [[modulo-verilog]], [[verilog]]
- Esercizi: [[verilog-case-e-circuiti-combinatori]], [[verilog-testbench-task-e-file]]

## Numerazione delle pagine e appunti

- Le slide non sono numerate: si usa il numero di pagina del PDF.
- Nel wiki questa lezione è la **Lezione 9**.
- **Appunti a mano** (✍️, da verificare) a [[Lez007_Verilog03.pdf#page=7]] e [[Lez007_Verilog03.pdf#page=10]].
- Le pp. 54–55, 58–59 e 66 contengono schermate di file e di EDA Playground.

## Figure estratte

43 immagini in `raw/assets/lez007c-verilog-pN-*.png`.

Figure mie (🧩), generate con `output/grafici/genera_figure_verilog3.py`:
- decoder e priority encoder;
- case che descrive una memoria;
- fork-join e blocchi annidati;
- mappa della memoria con `$readmemh`.

## Refusi e incongruenze rilevati

> ℹ️ [[Lez007_Verilog03.pdf#page=11]]: `output [1:0] reg Y;` → l'ordine corretto è `output reg [1:0] Y;`.

> ⚠️ [[Lez007_Verilog03.pdf#page=43]]: «The MSB of the fd is always 0». Gli stessi descrittori predefiniti della slide (32'h8000_0000…) hanno MSB = **1**. 📚 Nello standard IEEE 1364-2005 il bit 31 di un fd è **sempre a 1**, ed è quello che lo distingue da un descrittore multicanale ([[file-in-verilog]]).

> ℹ️ [[Lez007_Verilog03.pdf#page=56]]: «Similar to $sscanf Verilog provides…» → «Similar to **$fscanf**».

> ℹ️ [[Lez007_Verilog03.pdf#page=4]]: «trueth» → «truth»; [[Lez007_Verilog03.pdf#page=38]]: «(LOG_MIN, LONG_MAX)» → «LONG_MIN»; [[Lez007_Verilog03.pdf#page=47]]: «multichanned» → «multichannel».

> ℹ️ [[Lez007_Verilog03.pdf#page=14]], [[Lez007_Verilog03.pdf#page=16]]: nel priority encoder il ramo `default` stampa un errore ma **non assegna `ctrl`**. In un circuito sintetizzato questo descriverebbe una memoria, come spiega la stessa lezione a p.11 ([[controllo-di-flusso-verilog]]).

## Domande aperte

- `automatic` nei task: la slide di p.19 rimanda a «more on this later», e la spiegazione arriva a p.25.
- Generate: ancora non trattato.

## Domande da esame

- Quando if e case descrivono logica combinatoria e quando una memoria; il ruolo di `else`/`default`; le 4 condizioni di p.12.
- Il modello del registro con reset asincrono e sincrono: perché arst è nella lista degli eventi e rst no.
- case, casez, casex: differenze, do-not-care, priority encoder.
- Task e funzioni: le 4 differenze; `automatic`.
- fork-join: quando si esce dal join.
- Range di `$random % b` e di `{$random} % b`.
- `$readmemh`: dove finiscono i valori dato un file con `@indirizzo`.

_Aggiornato: 2026-10-08 — ingest iniziale; revisione di copertura totale vs PDF (testo, figure, appunti)_
