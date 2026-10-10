---
tipo: lezione
file_raw: "Lez007_Verilog02.pdf"
lezione: 8
pagine: "1-40"
---

# Lezione 8 — Verilog (parte 2)

> PDF: [[Lez007_Verilog02.pdf]]. Le slide non sono numerate: i numeri sono le pagine del PDF.

La seconda parte su Verilog spiega le direttive di compilazione, le procedure (initial, always), la differenza fra assegnamento bloccante e non bloccante, il modello di esecuzione del simulatore con le sue code di eventi, e le system task di stampa. Le regole di istanza dei moduli (pp. 2–5) sono riportate nella [[lez007-verilog-01|Lezione 7]], insieme agli altri module item. Chiude il codice del neurone mostrato a fine lezione.

---

## Direttive di compilazione: `include e `timescale (pp. 6–10)

- Le direttive iniziano con l'**accento grave** `` ` `` (ASCII 0x60), diverso dall'apostrofo `'` (0x27) dei numeri.
- **Portata:** valgono dal punto in cui vengono lette, **in tutti i file successivi**, finché un'altra direttiva non le sostituisce.
- Elenco: `` `begin_keywords ``, `` `celldefine ``, `` `default_nettype ``, `` `define ``, `` `else ``, `` `elsif ``, `` `end_keywords ``, `` `endcelldefine ``, `` `endif ``, `` `ifdef ``, `` `ifndef ``, `` `include ``, `` `line ``, `` `nounconnected_drive ``, `` `pragma ``, `` `resetall ``, `` `timescale ``, `` `unconnected_drive ``, `` `undef ``.
- Per le simulazioni semplici servono **`` `include ``** e **`` `timescale ``**. `` `timescale `` agisce sulle istruzioni delle procedure.

### `include

Inserisce **tutto il contenuto** di un file al posto della direttiva. Serve per definizioni comuni e task, e migliora organizzazione e manutenzione del codice.
```verilog
`include "parts/count.v"
`include "fileB"
```

### `timescale

```
`timescale time_unit / time_precision
```
- **time_unit:** l'unità dei tempi e dei ritardi.
- **time_precision:** come si **arrotondano** i ritardi.
- Valori ammessi: 1, 10 o 100 seguiti da s, ms, us, ns, ps, fs.
- Vale per i moduli che seguono, fino al prossimo `` `timescale ``.
- Senza `` `timescale `` (o dopo `` `resetall ``) unità e precisione dipendono dal simulatore. È un **errore** se solo alcuni moduli lo hanno.
- La precisione **più piccola** di tutto il progetto fissa quella della simulazione.

**Esempio** (🧩, dalla simulazione di p.39): con `` `timescale 1ns/1ps ``, `#10.1234` vale 10.1234 ns, cioè 10123.4 ps, arrotondato alla precisione di 1 ps: **10.123 ns**.

> 🎯 Esame: `` ` `` contro `'`; portata di una direttiva; `` `include ``; unità e precisione di `` `timescale ``.

---

## Descrizione procedurale: initial, always, always @ (pp. 11–18)

Una procedura è una **sequenza ordinata di istruzioni**, come nei linguaggi di programmazione. A differenza di quelli:
- **non si può chiamare**;
- **l'intera procedura è concorrente** con gli altri module item.

| Tipo | Uso | Note |
|---|---|---|
| `initial` | simulazione | eseguita **una sola volta**, all'inizio |
| `always` | simulazione | **ricomincia** appena finisce (per es. `always #5 clk = ~clk;`) |
| `always @ (lista eventi)` | **descrizione dell'hardware** | eseguita sugli **eventi** dei segnali |

Tutte e tre usano la stessa sintassi (`begin … end`) e gli stessi tipi di istruzioni.

### La lista degli eventi

- Eventi separati da `or` oppure da `,`: `always @ (A or posedge B or negedge C)`.
- Un'**espressione** scatta quando **cambia valore**.
- `posedge` / `negedge` scattano su un **fronte del bit meno significativo**:

| Da \ A | 0 | 1 | x | z |
|---|---|---|---|---|
| **0** | — | posedge | posedge | posedge |
| **1** | negedge | — | negedge | negedge |
| **x** | negedge | posedge | — | — |
| **z** | negedge | posedge | — | — |

🧩 In pratica: posedge = qualunque passaggio «verso l'alto», negedge = «verso il basso».

`always @` serve **sia per la logica combinatoria sia per quella sequenziale**:
```verilog
always @ (A or B)        // combinatoria: tutti gli ingressi nella lista (una NAND)
  C <= ~(A & B);

always @ (posedge clk)   // sequenziale: solo il fronte del clock (un flip-flop D)
  Q <= D;
```

### Istruzioni e controllo del tempo

Le istruzioni più usate:
- controllo del tempo;
- assegnamento di valore;
- controllo di flusso (if, case, cicli: [[lez007-verilog-03|Lezione 9]]);
- task e funzioni ([[lez007-verilog-03|Lezione 9]]);
- system task: stampa, `$stop`/`$finish`, file, matematica ([[lez007-verilog-03|Lezione 9]]);
- controllo dei thread: `fork`/`join` ([[lez007-verilog-03|Lezione 9]]).

**Il controllo del tempo** può fermare la procedura in due modi:
- **`#<espressione>;`** ferma la procedura per un tempo:
  - l'espressione è sempre unsigned;
  - x e z valgono 0;
  - l'unità è quella di `` `timescale ``;
- **`@(<eventi>);`** la ferma fino a un evento, con le stesse regole della lista di `always @`.

```verilog
initial begin
  statement1;
  #10;               // pausa di 10 unità di tempo
  @(posedge clk);    // poi aspetta il fronte di salita
  statement2;
end
```

> 🎯 Esame: i tre tipi di procedura; lista degli eventi e fronti con x/z; `always @` combinatorio e sequenziale; `#` e `@`.

---

## Assegnamento bloccante (=) e non bloccante (<=) (pp. 19–25, 40)

Nelle procedure si usa solo l'**assegnamento di valore**: a sinistra una **variabile**, a destra un'espressione. Gli altri tipi di assegnamento ammessi da Verilog sono cattiva pratica.

| | **Bloccante `=`** | **Non bloccante `<=`** |
|---|---|---|
| Quando cambia la variabile | **subito** | il nuovo valore si calcola subito, l'aggiornamento avviene **dopo** |
| Per descrivere circuiti | **non adatto** | **da usare sempre** |

### Il registro a scorrimento

Il circuito voluto sono due flip-flop in cascata, I → Q1 → Y.

**Con il bloccante:**
```verilog
always @ (posedge clk)
begin
  Q1 = I;      // Q1 aggiornato subito
  Y  = Q1;     // Y prende il Q1 appena aggiornato
end
```
Il primo flip-flop campiona il valore di **prima** del fronte, il secondo quello di **dopo**: Y = Q1, cioè **un solo registro**.

Con due procedure separate va **peggio**:
- le procedure sono concorrenti e il loro ordine di esecuzione è **sconosciuto**;
- il risultato dipende dall'ordine.

L'assegnamento bloccante genera eventi che cambiano lo stato. Per descrivere un circuito sincrono bisogna invece **programmare** la valutazione degli effetti degli eventi.

**Con il non bloccante:**
```verilog
always @ (posedge clk) Q1 <= I;
always @ (posedge clk) Y  <= Q1;
```
I nuovi valori di Q1 e Y vengono **calcolati** ma non aggiornati subito: Y riceve il Q1 di **prima** del fronte, in qualunque ordine. Sono **due registri**.

![[figura-verilog2-shiftreg-bloccante-vs-non.svg]]
*🧩 Figura mia: gli stessi ingressi nelle due versioni. Con `=` Q1 e Y coincidono, con `<=` Y è Q1 ritardato di un ciclo.*

### Buone pratiche

- **Usare sempre il non bloccante per descrivere circuiti.** Il bloccante va bene negli `initial` e nelle procedure non sintetizzabili.
- In simulazione, dare gli ingressi e controllare le uscite **quando il circuito è stabile**.

> ⚠️ L'esempio di p.19 scrive un invertitore come `B = ~A;` (bloccante), mentre p.40 chiede di usare sempre `<=`: nel corso conviene seguire p.40.

> 🎯 Esame: `=` e `<=`; perché il registro a scorrimento con `=` diventa un solo flip-flop; quale usare dove.

---

## Il modello di esecuzione di Verilog (pp. 26–33, 40)

Verilog descrive l'esecuzione con 3 oggetti:
- **update event:** cambia un segnale o il tempo di simulazione;
- **evaluation event:** un aggiornamento richiede di **rivalutare un processo**;
- **processo:** moduli, continuous assign, blocchi procedurali. Sono sensibili ai segnali (moduli, `assign`, `always @`) o al tempo (`initial`, `always`).

### Le 4 code

Gli eventi stanno in **code non ordinate**. Per ogni tempo di simulazione il simulatore ha:

| Coda | Contiene |
|---|---|
| **attivi** | gli eventi in esecuzione |
| **inattivi** | i nuovi eventi generati durante l'esecuzione |
| **non bloccanti** | gli aggiornamenti dei `<=`: il nuovo valore è calcolato, ma la variabile **tiene il vecchio** finché non tocca a questa coda |
| **monitor** | eventi creati da alcune istruzioni, di solito system task (`$monitor`, `$strobe`) |

**Ordine di esecuzione:**
1. si eseguono gli eventi **attivi**; quelli nuovi vanno negli **inattivi**;
2. attivi vuoti → gli inattivi passano negli attivi, e si riparte;
3. attivi e inattivi vuoti → si eseguono i **non bloccanti** (che possono generare nuovi eventi attivi);
4. per ultimi i **monitor**;
5. tutte le code vuote → si passa al **tempo successivo**. Un `#10` crea le code di un altro tempo di simulazione.

![[figura-verilog2-code-eventi.svg]]
*🧩 Figura mia: le 4 code e la traccia del registro a scorrimento con `<=`. I lati destri vengono letti tutti prima degli aggiornamenti, per questo Y riceve il Q1 di prima del fronte.*

### Race condition

```verilog
assign p = q;
initial begin
  q = 1;
  #1;
  q = 0;
  $display(p);    // valore imprevedibile
end
```
`q = 0` e `$display(p)` generano due eventi di valutazione concorrenti: non si sa se `$display` legga p prima o dopo l'aggiornamento di `assign`. 🧩 Rimedio: leggere quando il circuito è stabile, per esempio con `#1` prima della stampa oppure con `$strobe`.

> 🎯 Esame: eventi e processi; le 4 code e il loro ordine; perché `<=` non dipende dall'ordine; race condition.

---

## System task di stampa: $display, $write, $strobe, $monitor (pp. 34–39)

Quattro task stampano informazioni sul terminale del simulatore **durante la simulazione**. Si chiamano dentro un blocco procedurale, con argomenti che sono espressioni o stringhe. Nella stringa, `%` introduce un formato, sostituito dal valore dell'espressione corrispondente.

```verilog
A = 1'b1;
$display("A value is %b", A);    // stampa: A value is 1
```

| Formato | Significato | Formato | Significato |
|---|---|---|---|
| `%h` | esadecimale | `%c` | carattere ASCII |
| `%d` | decimale | `%m` | nome gerarchico (senza argomento) |
| `%o` | ottale | `%s` | stringa |
| `%b` | binario | `%e`, `%f`, `%g` | solo reali: esponenziale, decimale, il più corto |

Caratteri speciali: `\n` (a capo), `\t` (tab), `\\`, `\"`, `%%`.

### Le quattro task

| Task | Comportamento |
|---|---|
| `$display` | va a capo alla fine; valuta le espressioni **subito** |
| `$write` | come `$display` ma **senza** a capo |
| `$strobe` | valuta quando **tutti gli eventi dell'istante** sono stati eseguiti |
| `$monitor` | **monitor continuo**: stampa ogni volta che un'espressione cambia, salvo `$time`, `$stime`, `$realtime` |

### L'esempio di p.39

```verilog
`timescale 1ns/1ps
module myTB;
  reg A;
  initial begin
    A = 0;
    #10.1234;
    $display("[display] time: %g A: %b", $realtime, A);
    $monitor("[monitor] time: %g A: %b", $realtime, A);
    $strobe("[strobe] time: %g A: %b", $realtime, A);
    A = 1'b1;
    #10; #10;
    A = 1'b0;
    #10;
    $display("time: %g - fine simulazione", $realtime);
    $finish;
  end
endmodule
```
Output: `[display] 10.123 A: 0` · `[monitor] 10.123 A: 1` · `[strobe] 10.123 A: 1` · `[monitor] 30.123 A: 0` · `time: 40.123 - fine simulazione`.

**Display e strobe vedono valori diversi; monitor non reagisce ai cambiamenti di $realtime.** Perché (🧩):
1. `#10.1234` diventa 10.123 ns.
2. `$display` legge A **prima** di `A = 1`, quindi stampa 0.
3. `$strobe` e `$monitor` leggono a fine istante, nella coda monitor, quindi stampano 1.
4. A 20.123 non cambia A, quindi non c'è stampa; a 30.123 sì.

![[figura-verilog2-display-strobe-monitor.svg]]
*🧩 Figura mia: la forma d'onda di A e i punti in cui stampa ogni task.*

> 🎯 Esame: le 4 task; i formati; prevedere l'output di p.39.

---

## Verilog: simulazione e assegnamenti (esercizi)

### Metodo
1. **Registri descritti con `<=`:** i lati destri si leggono con i valori di **prima** del fronte. **Con `=`:** le variabili cambiano subito.
2. **Tempi:** numero × unità di `` `timescale ``, arrotondato alla precisione.
3. **Fronti:** posedge = verso l'alto, negedge = verso il basso; conta solo il bit meno significativo.

### Caso 1 — Registro a scorrimento con = e con <=
**Traccia:** I campionato sui fronti vale 0, 1, 1, 0. Q1 e Y partono da X.

| Fronte | I | Q1 (=) | Y (=) | Q1 (<=) | Y (<=) |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | X |
| 2 | 1 | 1 | 1 | 1 | 0 |
| 3 | 1 | 1 | 1 | 1 | 1 |
| 4 | 0 | 0 | 0 | 0 | 1 |

Con `=` Y è uguale a Q1: un solo registro. Con `<=` Y è Q1 ritardato di un ciclo: due registri.

### Caso 2 — Ritardi e fronti
- Con `` `timescale 10ns/1ns `` e `#2.37`: 2.37 × 10 ns = 23.7 ns, arrotondato alla precisione di 1 ns: **24 ns**.
- `posedge clk` scatta per 0→1, x→1, 0→z; non scatta per 1→x (che è negedge) né per z→x (nessun fronte).

### Caso 3 — La race di p.40
**Traccia:** con `assign p = q;` e `q = 1; #1; q = 0; $display(p);` la stampa può valere 0 o 1. **Correzione:** `q = 0; #1; $display(p);` stampa sempre 0.

### Trappole
- `=` per descrivere registri.
- `always` senza `#` né `@`: ciclo infinito nello stesso istante.
- Lista degli eventi incompleta in un `always` combinatorio.
- Istanza collegata per posizione con l'ordine delle porte sbagliato.

---

## Datapath in Verilog: quanti bit servono (il neurone) (codice di fine lezione)

### Metodo
- **Prodotto** n × m bit → **n + m** bit. **Somma** di due numeri a n bit → **n + 1** bit.
- In virgola fissa i bit frazionari si **sommano** nel prodotto. Scartare k bit bassi = dividere per $2^k$.

### Casi svolti
### Caso 1 — Il neurone
Il codice del docente, con i refusi originali:
```verilog
module neurone(ck, arst, I1, I2, Y);
  input clk, arst;
  input signed [7:0] I1, I2;
  output reg [9:0] Y;
  wire signed [7:0] C1,C2;
  wire signed [15:0] outM1, outM2;
  wire signed [16:0] outs;
  wire signed [9:0] inReg;

  assign outs = outM1 +outM2;
  assign outM1 = I1*C1;
  assign outM2 = I2*C2;
  assign inReg = outs[16 -:10];

  always @ (posedge clk or posedge arts)
    if (arts) Y <= {(10){1'd0}};
    else      Y <= inReg;
endmodule
```
![[lez007b-verilog-neurone-codice-prof.png]]

**Cosa fa:** $Y \leftarrow I_1C_1 + I_2C_2$, cioè due moltiplicatori, un sommatore e un registro a 10 bit con reset asincrono.

**Perché 8 → 16 → 17 → 10 bit:**
1. **Prodotto:** (−128)·(−128) = 16384 = 2¹⁴, che non sta in 15 bit signed ma sta in **16**.
2. **Somma:** 16384 + 16384 = 32768 = 2¹⁵, che non sta in 16 bit signed ma sta in **17**.
3. **Uscita:** si leggono gli ingressi in virgola fissa **Q1.7**, cioè valore = intero/128. Allora:
   - i prodotti sono Q2.14;
   - la somma è Q3.14;
   - togliendo 7 bit (÷128) si torna a **7 bit frazionari** come gli ingressi, e restano **3 bit interi**: **Q3.7, 10 bit**.

   I 3 bit interi servono perché il risultato può arrivare a ±2.

**Esempio:** I1 = 0.5 (64), C1 = 0.75 (96), I2 = −0.25 (−32), C2 = 0.5 (64).
- outM1 = 6144 e outM2 = −2048, quindi outs = 4096;
- inReg = 4096/128 = 32, e 32/128 = **0.25**, cioè proprio 0.5·0.75 − 0.25·0.5.

**Caso peggiore:** tutti i valori a −1. Allora outs = 32768, inReg = 256, cioè 2.0: 256 non sta in 8 bit, ma sta in 10.

![[figura-verilog2-neurone-bit.svg]]
*🧩 Figura mia: larghezza di ogni bus e i 7 bit scartati.*

**Errori del codice:**
- `ck` invece di `clk`;
- `arts` invece di `arst`;
- `C1` e `C2` senza driver: vanno resi ingressi (o costanti).

### Caso 2 — Il testbench del neurone (correzione)
Errori trovati in simulazione:
- `wire` assegnati in un `initial`: servono `reg`;
- `8'd0.1`: i numeri con base non accettano decimali; in Q1.7, 0.1 si scrive 0.1·128 ≈ `8'sd13`;
- clock con un solo fronte.

```verilog
`timescale 1ns/1ps
module neurone_tb;
  reg clk1, arst1;
  reg signed [7:0] A, B, W1, W2;
  wire [9:0] Y1;
  neurone n(.clk(clk1), .arst(arst1), .I1(A), .I2(B), .C1(W1), .C2(W2), .Y(Y1));
  always #5 clk1 = ~clk1;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars;      // per vedere le forme d'onda in EPWave
    clk1 = 0; arst1 = 1;
    A = 8'sd64; B = 8'sd32; W1 = 8'sd13; W2 = 8'sd26;    // 0.5, 0.25, ≈0.1, ≈0.2
    #12 arst1 = 0;
    @(posedge clk1); #1;
    $display("Y = %d -> %f", $signed(Y1), $signed(Y1) / 128.0);   // Y = 13 -> 0.101562
    $finish;
  end
endmodule
```

### Trappole
- Risultati intermedi troppo stretti: si perde il prodotto o si va in overflow.
- `signed` dimenticato.
- `[16 -: 10]` (10 bit) confuso con `[16:10]` (7 bit).

_Aggiornato: 2026-10-10 — file unico per il PDF_
