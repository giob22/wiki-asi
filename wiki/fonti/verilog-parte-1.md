---
tipo: fonte
titolo: "Verilog — parte 1: struttura del progetto, moduli, tipi di dato, operatori"
file_raw: "Lez007_Verilog01.pdf"
pagine: "1-59"
data_ingest: 2026-10-06
formato: slide-pdf
argomenti: [Verilog, SystemVerilog, storia, struttura del progetto, container, module, program, interface, direttive di compilazione, progettazione gerarchica, testbench, top-level, sintetizzabile, porte I/O, parametri, segnali interni, task e funzioni, module item, istruzioni concorrenti, commenti, case sensitivity, dichiarazione implicita, valori 0 1 X Z, variabili, net, reg, wire, dichiarazione dei segnali, signed, vettori, MSB LSB, array, stringhe, continuous assign, istanza di modulo, descrizione procedurale, generate, numeri, operatori, riduzione, bitwise, uguaglianza, condizionale, concatenazione, replica, bit-select, part-select, shift, EDA Playground]
---

# Verilog — parte 1 — Lez007_Verilog01.pdf

## Sommario

Prima lezione sul linguaggio **Verilog** ([[Lez007_Verilog01.pdf#page=1]]), il linguaggio di descrizione dell'hardware (HDL) con cui si scrive il livello **RTL** del flusso di progetto ([[livelli-di-astrazione]], [[flusso-di-progetto-semicustom]]).

- **Storia e standard:** dal linguaggio proprietario del 1984 a IEEE 1364; SystemVerilog lo estende con costrutti soprattutto per la verifica ed è lo standard attuale (IEEE 1800-2017). Verilog è (quasi) sempre sintetizzabile ([[verilog]]).
- **Organizzazione del progetto:**
  - più file `.v` e `.sv`, collegati da direttive di compilazione o script;
  - ogni file è una lista di **container**: `module`, `program`, `interface`;
  - la **gerarchia** è indipendente dai file;
  - il **top-level del circuito** dev'essere tutto sintetizzabile, il **testbench** è il top-level della simulazione ([[struttura-progetto-verilog]]).
- **Il modulo:**
  - struttura di riferimento: porte, parametri, segnali interni, task/funzioni, **module item**;
  - gli item sono **istruzioni concorrenti**, il loro ordine non cambia il circuito;
  - commenti, formato libero, sensibilità a maiuscole/minuscole ([[modulo-verilog]]).
  - L'esempio è il blocco aritmetico dell'ALU della Lez002 ([[progettazione-gerarchica]]).
- **Tipi di dato:**
  - ogni bit vale 0, 1, X o Z;
  - due famiglie: **variabili** (memorizzano un valore, `reg`) e **net** (connessioni pilotate da un driver, `wire`);
  - tabella dei tipi, sintassi completa della dichiarazione dei segnali, stringhe ([[tipi-di-dato-verilog]]).
- **Module item:**
  - continuous assign, istanza di modulo, descrizione procedurale, gate/UDP, generate;
  - il **continuous assign** in dettaglio ([[module-items-verilog]]).
- **Numeri e operatori** ([[numeri-e-operatori-verilog]]):
  - formato `<segno><size>'<base><cifre>`;
  - operatori aritmetici, relazionali, logici, di riduzione, bitwise, di uguaglianza, condizionale, concatenazione/replica, selezione di bit e di parti, shift.
- **In aula (foto di [[Lez007_Verilog01.pdf#page=59]]):** demo su **EDA Playground** con un modulo `LU` e il suo testbench, e un errore di compilazione ([[eda-playground]], [[verilog-modulo-e-testbench]]).

## Punti chiave

1. Verilog nasce nel 1984 (Gateway Design Automation) per verifica e documentazione formale dei circuiti; è standard IEEE 1364 dal 1995; nel 2009 confluisce in SystemVerilog (IEEE 1800) ([[Lez007_Verilog01.pdf#page=3]]).
2. SystemVerilog include Verilog; Verilog è (quasi) sempre sintetizzabile, le estensioni SV servono (di solito) a verifica o definizioni di sistema. Estensioni `.v` e `.sv` ([[Lez007_Verilog01.pdf#page=4]]).
3. Un progetto è fatto di più file, misti Verilog/SV, collegati da direttive di compilazione o script. Va tenuto separato il codice sintetizzabile da quello non sintetizzabile ([[Lez007_Verilog01.pdf#page=5]], [[Lez007_Verilog01.pdf#page=6]]).
4. Ogni file è una lista di container: `module` (può essere sintetizzabile), `program` (non sintetizzabile), `interface` (di solito sintetizzabile). Le direttive di compilazione iniziano con l'apice inverso, ASCII 96 ([[Lez007_Verilog01.pdf#page=7]]).
5. La gerarchia serve a progettare e verificare più facilmente ed è indipendente dall'organizzazione in file. Il top-level del circuito dev'essere tutto sintetizzabile; il testbench è il top-level della simulazione ([[Lez007_Verilog01.pdf#page=8]], [[Lez007_Verilog01.pdf#page=9]]).
6. Struttura del modulo: `module <nome> (<porte>);`, poi dichiarazioni di parametri, porte, segnali interni, task/funzioni/variabili, i module item e `endmodule`, senza `;` finale ([[Lez007_Verilog01.pdf#page=10]], [[Lez007_Verilog01.pdf#page=11]]).
7. I module item sono istruzioni concorrenti: l'ordine in cui si scrivono non deve cambiare il circuito ([[Lez007_Verilog01.pdf#page=18]]).
8. I parametri cambiano numero di bit, livelli di pipeline, uso selettivo di item, e si possono cambiare quando il modulo viene istanziato. Task e funzioni sono di solito non sintetizzabili ([[Lez007_Verilog01.pdf#page=19]], [[Lez007_Verilog01.pdf#page=20]]).
9. Commenti come in C; formato libero; dichiarazione implicita dei segnali; il linguaggio distingue maiuscole e minuscole ([[Lez007_Verilog01.pdf#page=21]], [[Lez007_Verilog01.pdf#page=22]]).
10. Valori 0, 1, X, Z per ogni bit. Variabili: memorizzano, si assegna solo un valore. Net: connessioni fisiche, non memorizzano, richiedono un driver, si assegna solo un driver ([[Lez007_Verilog01.pdf#page=24]], [[Lez007_Verilog01.pdf#page=25]]).
11. Tabella dei tipi: `integer`, `real`, `time`, `realtime` solo per la simulazione; `tri`, `supply0/1`, `tri0/1`, `wand`/`wor`… mai per l'RTL; per i segnali solo `reg` e `wire` ([[Lez007_Verilog01.pdf#page=26]] – [[Lez007_Verilog01.pdf#page=29]]).
12. Dichiarazione: `<direzione> <tipo> <aritmetica> <range> <nome> <array>`, con le regole su porte, `signed`, `[MSB:LSB]`, nomi e array ([[Lez007_Verilog01.pdf#page=30]] – [[Lez007_Verilog01.pdf#page=37]]).
13. Non esiste un tipo stringa: una stringa si memorizza in un `reg` con 8 bit per carattere ([[Lez007_Verilog01.pdf#page=38]]).
14. I cinque tipi di module item. Il continuous assign è il metodo da preferire, solo per la logica combinatoria; la descrizione procedurale è l'unico item per i registri ([[Lez007_Verilog01.pdf#page=39]] – [[Lez007_Verilog01.pdf#page=45]]).
15. `assign netname = expression;`: assegna un driver a una net. Esempio: `assign T = A * B;` ([[Lez007_Verilog01.pdf#page=46]], [[Lez007_Verilog01.pdf#page=47]]).
16. Numeri `<segno><size>'<base><cifre>`. Esempio: `-8'h1a` = `-8'b0001_1010` = `-8'd26` ([[Lez007_Verilog01.pdf#page=48]], [[Lez007_Verilog01.pdf#page=49]]).
17. Operatori: categorie e tabelle dei simboli ([[Lez007_Verilog01.pdf#page=50]] – [[Lez007_Verilog01.pdf#page=59]]).

## Concetti introdotti

- [[verilog]] (entità: linguaggio)
- [[struttura-progetto-verilog]]
- [[modulo-verilog]]
- [[tipi-di-dato-verilog]]
- [[module-items-verilog]]
- [[numeri-e-operatori-verilog]]
- [[eda-playground]] (entità: strumento)
- Esercizi: [[verilog-modulo-e-testbench]]

## Numerazione delle pagine e appunti

- Le slide **non sono numerate**: nel wiki si usa il numero di pagina del PDF.
- Le **pp. 2 e 13** sono **pagine di appunti a mano** (✍️) inserite nel PDF.
- Altre annotazioni a mano sono sopra le slide alle [[Lez007_Verilog01.pdf#page=3]], [[Lez007_Verilog01.pdf#page=5]], 8, 12, 14, 18, 20, 24, 25, 28, 36, 40, 46, 47, 48, 49.
- La [[Lez007_Verilog01.pdf#page=59]] contiene una **foto** della lavagna proiettata durante la demo su EDA Playground.

> ⚠️ Gli appunti a mano sono dello studente e **potrebbero contenere errori**: nel wiki sono riportati come ✍️, con il riferimento alla pagina, e confrontati con le slide. Dove non tornano è indicato.

## Figure estratte

16 immagini in `raw/assets/lez007-verilog-pN-*.png`: pp. 2 (appunti), 5, 7, 8, 12, 19, 26, 34, 37, 40, 46, 49, 55, 57, 58 e la foto di [[Lez007_Verilog01.pdf#page=59]].

Figure mie (🧩), generate con `output/grafici/genera_figure_verilog.py`:
- `figura-verilog-modulo-e-schema.svg`
- `figura-verilog-valori-e-tipi.svg`
- `figura-verilog-numeri.svg`
- `figura-verilog-operatori.svg`

## Refusi e incongruenze rilevati

> ℹ️ [[Lez007_Verilog01.pdf#page=46]]: nella lista delle porte `module myModule ( A,B,c,zero,invert,m );` manca **Z**, che però è dichiarata `output [15:0] Z;`. A [[Lez007_Verilog01.pdf#page=37]] la lista contiene Z: è la versione corretta.

> ℹ️ [[Lez007_Verilog01.pdf#page=56]], [[Lez007_Verilog01.pdf#page=57]]: la lista delle porte è `( A,Y)` ma il modulo dichiara e assegna **Z**: va letto `( A,Z)`.

> ℹ️ [[Lez007_Verilog01.pdf#page=3]]: «systemVerilog» con la s minuscola; il nome è SystemVerilog (come a [[Lez007_Verilog01.pdf#page=4]]).

## Domande aperte

- ✍️ [[Lez007_Verilog01.pdf#page=8]]: «5 tipi di container». Le slide ne nominano tre (`module`, `program`, `interface`, [[Lez007_Verilog01.pdf#page=7]]). 📚 Lo standard SystemVerilog ne prevede 7 (`module`, `program`, `interface`, `checker`, `package`, `primitive`, `config`); il solo Verilog ne ha 3 (`module`, `primitive`, `config`). Nessuno standard ne conta 5. Origine più probabile: i **5 tipi di module item** della tabella di [[Lez007_Verilog01.pdf#page=40]], attribuiti per errore ai container (in alternativa, i 5 container della figura di p.8). Vedi [[struttura-progetto-verilog]]. All'esame conviene la versione delle slide: 3 tipi.
- ✍️ [[Lez007_Verilog01.pdf#page=40]]: la nota sulla descrizione procedurale («viola il funzionamento combinatorio») è chiarita in [[module-items-verilog]]. Il modello di scrittura è sequenziale, ma la descrizione procedurale serve per registri, logica combinatoria e testbench.
- La descrizione procedurale, i generate e gli array sono rimandati a «future lessons» ([[Lez007_Verilog01.pdf#page=36]], [[Lez007_Verilog01.pdf#page=45]]).

## Domande da esame

- Differenze fra Verilog e SystemVerilog; che cosa vuol dire «sintetizzabile».
- Come si organizza un progetto: file, container, gerarchia, top-level del circuito, testbench.
- Struttura di un modulo; perché i module item sono istruzioni concorrenti.
- Variabili e net: differenze, quando usare `reg` e `wire`; i 4 valori logici.
- Sintassi della dichiarazione di un segnale; significato di `signed` e di `[MSB:LSB]`.
- Tipi di module item; continuous assign.
- Rappresentazione dei numeri (`-8'h1a`); operatori di riduzione, bitwise, logici; `==` contro `===`; part-select; shift logico e aritmetico.

_Aggiornato: 2026-10-06 — ingest iniziale; revisione di copertura totale vs PDF (testo, figure, appunti)_
_Aggiornato: 2026-10-07 — verificato il numero di container (standard IEEE 1800)_
_Aggiornato: 2026-10-07 — ipotesi sull'origine dell'appunto «5 tipi di container»_
_Aggiornato: 2026-10-07 — «5 tipi»: probabilmente i 5 tipi di module item (p.40)_
_Aggiornato: 2026-10-07 — chiarito il dubbio di p.40_
