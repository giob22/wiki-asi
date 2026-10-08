---
tipo: concetto
importanza_esame: alta
prerequisiti: ["module-items-verilog", "tipi-di-dato-verilog"]
fonti_pdf: ["Lez007_Verilog02.pdf#page=11", "Lez007_Verilog02.pdf#page=12", "Lez007_Verilog02.pdf#page=13", "Lez007_Verilog02.pdf#page=14", "Lez007_Verilog02.pdf#page=15", "Lez007_Verilog02.pdf#page=16", "Lez007_Verilog02.pdf#page=17", "Lez007_Verilog02.pdf#page=18"]
---

# Descrizione procedurale in Verilog: initial, always, always @

## Definizione

> 📄 Fonte: [[Lez007_Verilog02.pdf#page=11]]

La **descrizione procedurale** è il module item che descrive una **sequenza di istruzioni** ([[module-items-verilog]]).

| | Simile alle procedure dei linguaggi di programmazione | Diversa dalle procedure dei linguaggi di programmazione |
|---|---|---|
| Cosa | è una **sequenza di istruzioni** con **esecuzione ordinata** | **non si può chiamare**; **l'intera procedura è concorrente** con gli altri module item |
| Esempio (🧩) | `begin a <= 1; #10; a <= 0; end`: prima a = 1, poi dopo 10 unità a = 0, in quest'ordine | nessuna riga «chiama» un `always`: parte da solo quando arriva un suo evento, in parallelo con gli `assign` e con gli altri `always` |

Ci sono **3 tipi** di procedura: `initial`, `always` e `always @`.

## Formule

### I tre tipi di procedura
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=12]]

| Tipo | Usato per | Note | Esempio (🧩) |
|---|---|---|---|
| **`initial`** [[Lez007_Verilog02.pdf#page=12]] | **simulazione** | eseguita **una volta (e una sola)**, all'**inizio** della simulazione | `initial begin a = 0; #10 a = 1; end` → a = 0 a t = 0, a = 1 a t = 10, poi la procedura termina |
| **`always`** [[Lez007_Verilog02.pdf#page=12]] | **simulazione** | **ricomincia** appena l'esecuzione termina | `always #5 clk = ~clk;` → clk si inverte ogni 5 unità: un clock con periodo 10 |
| **`always @ (lista eventi)`** [[Lez007_Verilog02.pdf#page=12]] | **descrizione dell'hardware** | eseguita sugli **eventi dei segnali** | `always @(posedge clk) q <= d;` → un flip-flop D |

**Usano la stessa sintassi e struttura** e ammettono gli **stessi tipi di istruzioni**:
```verilog
initial            always             always @ (A)
begin              begin              begin
  statement 1;       statement 1;       statement 1;
  statement 2;       statement 2;       statement 2;
end                end                end
```

🧩 **Attenzione:** un `always` senza controllo del tempo (senza `#` né `@`) ricomincia all'infinito **nello stesso istante** e blocca il simulatore. Per questo il clock del testbench si scrive `always #5 clk = ~clk;`.

![[lez007b-verilog-p12-tipi-di-procedure.png]]
*Figura di [[Lez007_Verilog02.pdf#page=12]]: la tabella dei tre tipi di procedura e lo stesso modulo scritto con `initial`, `always` e `always @ (A)`.*

### La lista degli eventi di always @
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=13]], [[Lez007_Verilog02.pdf#page=14]]

- Gli eventi sono separati da **`or`** oppure da **`,`**: `<event 1> or <event 2> or <event 3>` equivale a `<event 1> , <event 2> , <event 3>`.
- Ogni evento è:
  - **un'espressione**: scatta **ogni volta che l'espressione cambia valore**;
  - **`posedge`** seguito da un'espressione, oppure **`negedge`** seguito da un'espressione: scatta su un **fronte del bit meno significativo** dell'espressione, secondo la tabella sotto.
- La procedura viene eseguita **quando scatta uno qualsiasi** degli eventi.

```verilog
always @ (A or posedge B or negedge C)   // la slide
always @ (A, posedge B, negedge C)       // equivalente, con le virgole
```

| Da \ A | 0 | 1 | x | z |
|---|---|---|---|---|
| **0** | nessun fronte | posedge | posedge | posedge |
| **1** | negedge | nessun fronte | negedge | negedge |
| **x** | negedge | posedge | nessun fronte | nessun fronte |
| **z** | negedge | posedge | nessun fronte | nessun fronte |

🧩 **La regola dietro la tabella:** è un **posedge** ogni passaggio «verso l'alto» (da 0 a qualunque cosa diversa da 0, oppure da x/z a 1). È un **negedge** ogni passaggio «verso il basso» (da 1 a qualunque cosa diversa da 1, oppure da x/z a 0). Fra x e z non c'è fronte.

**Esempi** (🧩):
- clk passa da 0 a 1 → `posedge clk` ✓;
- clk passa da x a 1, per esempio al primo fronte quando clk non era inizializzato → `posedge clk` ✓;
- clk passa da 0 a x → anche questo è un `posedge`.
- `posedge bus` con `bus` a 4 bit guarda **solo bus[0]**: se bus passa da 0110 a 0111, bus[0] va da 0 a 1 → posedge.

![[lez007b-verilog-p14-tabella-fronti.png]]
*Figura di [[Lez007_Verilog02.pdf#page=14]]: la tabella che stabilisce, per ogni passaggio fra 0, 1, x, z, se c'è un posedge, un negedge o nessun fronte.*

## Spiegazione

### always @ per logica combinatoria e sequenziale
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=15]]

`always @` si usa **sia per la logica combinatoria sia per quella sequenziale**. Cambia solo la lista degli eventi.

| Logica | Lista degli eventi | Esempio della slide | Codice completo (🧩) |
|---|---|---|---|
| **combinatoria** | **tutti gli ingressi**: la procedura si riesegue appena uno cambia | una NAND con ingressi A, B e uscita C: `always @ (A or B)` | `always @ (A or B) C <= ~(A & B);` → A = 1, B = 1 dà C = 0; appena B va a 0, C diventa 1 |
| **sequenziale** | **solo il fronte del clock** | un flip-flop D, clk → Q: `always @ (posedge clk)` | `always @ (posedge clk) Q <= D;` → Q cambia solo sui fronti di salita, poi tiene il valore |

🧩 **Perché la lista è così importante.** Se nella NAND si dimenticasse B (`always @ (A)`), la procedura non ripartirebbe quando cambia B: C resterebbe al valore vecchio, cioè **memorizzerebbe**, come un latch. In simulazione il circuito non sarebbe più una NAND.
📚 Verilog-2001 ammette `always @(*)`: la lista contiene da sola tutti i segnali letti nella procedura.

![[lez007b-verilog-p15-always-comb-e-seq.png]]
*Figura di [[Lez007_Verilog02.pdf#page=15]]: a sinistra una NAND descritta con `always @ (A or B)`, a destra un flip-flop D descritto con `always @ (posedge clk)`.*

### I tipi di istruzioni
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=16]]

Verilog ha molti tipi di istruzioni; la tabella mostra le più usate, e il corso si concentra su quelle utili per l'**RTL** e la **simulazione**.

| Tipo [[Lez007_Verilog02.pdf#page=16]] | Note | Esempio (🧩) |
|---|---|---|
| **Time control** | può essere **controllo di ritardo** o **di evento** | `#10;` aspetta 10 unità · `@(posedge clk);` aspetta il fronte |
| **Value assignment** | **bloccante** o **non bloccante** | `a = b;` · `q <= d;` ([[assegnamento-bloccante-e-non-bloccante]]) |
| **Flow control** | if-else, ciclo for, ciclo while, forever, repeat, case | `if (sel) y <= a; else y <= b;` → un mux ([[controllo-di-flusso-verilog]]) |
| **Task/functions execution** | definiti dall'utente | `prova(8'd3, 8'd4);` chiama un task del testbench ([[task-e-funzioni-verilog]]) |
| **System tasks: display** | `$display`, `$write`, `$strobe`, `$monitor` | `$display("A = %b", A);` stampa `A = 1` ([[system-task-verilog]]) |
| **System tasks: simulation control** | `$stop`, `$finish` | `$finish;` termina la simulazione ([[funzioni-di-sistema-verilog]]) |
| **System tasks: file access** | `$fopen`, `$fclose`, `$dumpfile`, ecc. | `$dumpfile("onde.vcd");` salva le forme d'onda su file ([[file-in-verilog]]) |
| **System tasks: math** | `$sin`, `$cos`, `$random`, ecc. | `a = $random;` valore casuale per i vettori di test ([[funzioni-di-sistema-verilog]]) |
| **Thread control** | `fork`, `join` | `fork #5 a = 1; #10 b = 1; join` → i due rami partono insieme ([[fork-join-e-blocchi-verilog]]) |

### Controllo del tempo: il ritardo
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=17]]

`#<expression>;` **ferma l'esecuzione** della procedura per il tempo indicato dall'espressione.
- L'espressione è **sempre considerata unsigned**.
- **X o Z** valgono come ritardo **0**.
- L'**unità di tempo** è quella della direttiva **`` `timescale ``** ([[direttive-di-compilazione-verilog]]).

```verilog
`timescale 1ns/1ps
initial
begin
  statement 1;     // eseguita a t = 0
  #10;             // pausa di 10 ns
  statement 2;     // eseguita a t = 10 ns
end
```

### Controllo del tempo: l'evento
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=18]]

`@(<events list>);` **ferma la procedura finché non scatta un evento**. La lista segue le stesse regole di `always @`, e si possono usare `posedge` e `negedge`.

```verilog
initial
begin
  statement 1;
  @(posedge clk);  // aspetta il prossimo fronte di salita di clk
  statement 2;     // eseguita subito dopo quel fronte
end
```
🧩 Esempio d'uso in un testbench: `@(posedge clk); d <= 1;` cambia l'ingresso esattamente dopo un fronte, quando il circuito ha già campionato il valore precedente. È la buona pratica di [[Lez007_Verilog02.pdf#page=40]]: dare ingressi nuovi e controllare le uscite quando il circuito è stabile.

> 🎯 Esame: i tre tipi di procedura e a cosa servono; la lista degli eventi e i fronti con x e z; `always @` combinatorio e sequenziale; ritardo `#` ed evento `@`.

## Perché importa

`always @ (posedge clk)` è l'**unico modo** per descrivere i registri ([[Lez007_Verilog01.pdf#page=40]]), cioè i flip-flop della Lez006 ([[latch-e-flip-flop]]). `initial`, `always` e i ritardi sono invece gli strumenti dei testbench.

## Connessioni

- [[module-items-verilog]]: la descrizione procedurale è uno dei 5 item.
- [[assegnamento-bloccante-e-non-bloccante]]: come si assegnano i valori dentro le procedure.
- [[modello-di-esecuzione-verilog]]: perché le procedure sono concorrenti e come il simulatore le ordina.
- [[direttive-di-compilazione-verilog]]: `` `timescale `` per i ritardi.
- [[parametri-di-timing-flip-flop]]: il flip-flop sensibile al fronte descritto da `always @(posedge clk)`.

## Fonti

- [[verilog-parte-2]]
- [[Lez007_Verilog02.pdf#page=11]] – [[Lez007_Verilog02.pdf#page=18]]

_Aggiornato: 2026-10-07 — creazione da ingest Lez007_Verilog02.pdf_
_Aggiornato: 2026-10-08 — collegamenti alla Lez007_Verilog03 (parte 3)_
