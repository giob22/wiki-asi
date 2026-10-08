---
tipo: concetto
importanza_esame: media
prerequisiti: ["descrizione-procedurale-verilog", "modello-di-esecuzione-verilog"]
fonti_pdf: ["Lez007_Verilog02.pdf#page=16", "Lez007_Verilog02.pdf#page=34", "Lez007_Verilog02.pdf#page=35", "Lez007_Verilog02.pdf#page=36", "Lez007_Verilog02.pdf#page=37", "Lez007_Verilog02.pdf#page=38", "Lez007_Verilog02.pdf#page=39"]
---

# System task di stampa: $display, $write, $strobe, $monitor

## Definizione

> 📄 Fonte: [[Lez007_Verilog02.pdf#page=34]]

Verilog fornisce **4 system task** per dare informazioni **mentre la simulazione è in corso**: **`$display`**, **`$write`**, **`$strobe`**, **`$monitor`**.
- L'informazione viene **stampata sul terminale del simulatore**.
- Si chiamano **dentro un blocco procedurale** ([[descrizione-procedurale-verilog]]).
- Bisogna fornire una **lista di argomenti**; ogni argomento è un'**espressione** o una **stringa fra virgolette**.

Altri system task elencati a [[Lez007_Verilog02.pdf#page=16]]:
- controllo della simulazione: `$stop`, `$finish`;
- accesso ai file: `$fopen`, `$fclose`, `$dumpfile`, …;
- matematici: `$sin`, `$cos`, `$random`, ….

Tutti iniziano con `$` e servono alla **simulazione**, non diventano hardware.

## Formule

### Le specifiche di formato
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=35]], [[Lez007_Verilog02.pdf#page=36]]

- Il carattere **`%`** dentro la stringa introduce una **specifica di formato** per un'espressione che segue nella lista degli argomenti.
- Per **ogni specifica** nella stringa deve seguire **un'espressione** nella lista.
- Quando la stringa viene stampata, il **valore dell'espressione sostituisce** la specifica.

| Argomento | Descrizione | Esempio (🧩) con A = 8'd200 |
|---|---|---|
| `%h` o `%H` | esadecimale | `$display("%h", A);` → `c8` |
| `%d` o `%D` | decimale | `$display("%d", A);` → `200` |
| `%o` o `%O` | ottale | `$display("%o", A);` → `310` |
| `%b` o `%B` | binario | `$display("%b", A);` → `11001000` |
| `%c` o `%C` | carattere ASCII | `$display("%c", 8'd65);` → `A` |
| `%m` o `%M` | nome gerarchico; **non richiede argomenti** | `$display("%m");` dentro l'istanza `dut` di `tb` → `tb.dut` |
| `%s` o `%S` | stringa | `$display("%s", "ciao");` → `ciao` |
| `%e` o `%E` | **solo per espressioni reali**: formato esponenziale | `$display("%e", 1500.0);` → `1.500000e+03` |
| `%f` o `%F` | **solo per espressioni reali**: formato decimale | `$display("%f", 2.5);` → `2.500000` |
| `%g` o `%G` | **solo per espressioni reali**: decimale o esponenziale, il **più corto** | `$display("%g", 10.123);` → `10.123` |

Calcoli: 200 = 12·16 + 8 → `c8`; 200 = 3·64 + 1·8 + 0 → `310`; 200 = 128 + 64 + 8 → `11001000`; 65 è il codice ASCII di `A`.

### I caratteri speciali
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=37]]

| Argomento | Descrizione | Esempio (🧩) |
|---|---|---|
| `\n` | va a capo | `$write("a\nb");` stampa `a` e `b` su due righe |
| `\t` | tabulazione | `$display("A\tB");` → `A` e `B` separati da un tab |
| `\\` | il carattere `\` | `$display("C:\\dir");` → `C:\dir` |
| `\"` | il carattere `"` | `$display("\"ok\"");` → `"ok"` |
| `%%` | il carattere `%` | `$display("100%%");` → `100%` |

## Spiegazione

### Le quattro task a confronto
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=38]]

| Task | Comportamento | Esempio (🧩): `A = 0; $xxx("%b", A); A = 1;` nello stesso istante |
|---|---|---|
| **`$display`** | **aggiunge un a capo** alla fine. Il valore delle espressioni viene **valutato subito**, quando la task viene chiamata | stampa `0` e va a capo |
| **`$write`** | **non aggiunge l'a capo**; valutazione **immediata** | stampa `0`; la stampa successiva continua sulla stessa riga |
| **`$strobe`** | valuta le espressioni quando **tutti gli eventi dell'istante corrente** sono già stati eseguiti | stampa `1`: legge A a fine istante |
| **`$monitor`** | crea un **monitor continuo** sulle espressioni: stampa la stringa **ogni volta che una delle espressioni cambia valore**, tranne se l'espressione contiene `$time`, `$stime` o `$realtime` | stampa `1` a fine istante, e poi di nuovo a ogni cambiamento di A |

🧩 Collegamento con il [[modello-di-esecuzione-verilog]]: `$display` e `$write` vengono eseguite dalla coda attiva, nel punto in cui si trovano. `$strobe` e `$monitor` stanno nella **coda monitor**, che viene svuotata **per ultima**, quando il circuito è stabile in quell'istante.

### L'esempio di p.35
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=35]]

```verilog
`timescale 1ns/1ps
module myTB();
  reg A;
  initial
  begin
    A = 1'b1;
    $display("A value is %b", A);   // stampa: A value is 1
    #10;
    A = 1'b0;
    $display("A value is %b", A);   // stampa: A value is 0  (a t = 10 ns)
  end
endmodule
```
Le stampe sono quelle che ci si aspetta, ricavate da me (🧩).

### L'esempio di p.39: display, strobe e monitor vedono valori diversi
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=39]]

```verilog
`timescale 1ns/1ps
module myTB();
  reg A;
  initial
    begin
      A = 0;
      #10.1234;
      $display("[display] time: %g A: %b", $realtime(), A);
      $monitor("[monitor] time: %g A: %b", $realtime(), A);
      $strobe("[strobe] time: %g A: %b", $realtime(), A);
      A = 1'b1;
      #10;
      #10;
      A = 1'b0;
      #10;
      $display("time: %g - fine simulazione", $realtime());
      $finish();
    end
endmodule
```

Output del simulatore, nella schermata della slide:
```
[display] time: 10.123 A: 0
[monitor] time: 10.123 A: 1
[strobe] time: 10.123 A: 1
[monitor] time: 30.123 A: 0
time: 40.123 - fine simulazione
Simulation complete via $finish(1) at time 40123 PS + 0
```

Le due osservazioni della slide:
- **display e strobe vedono due valori diversi** di A;
- **monitor non reagisce ai cambiamenti di $realtime.**

#### Derivazione — perché l'output è proprio questo
> 🧩 Passaggi miei, con il [[modello-di-esecuzione-verilog]] e la [[direttive-di-compilazione-verilog]]

1. `#10.1234` con `` `timescale 1ns/1ps `` viene arrotondato alla precisione di 1 ps: **10.123 ns**.
2. A t = 10.123 la `$display` legge A **subito**: A vale ancora 0 → `[display] ... A: 0`.
3. `$monitor` e `$strobe` vengono messe nella coda monitor. Poi `A = 1'b1` aggiorna A.
4. A fine istante si svuota la coda monitor: entrambe leggono **A = 1** → `[monitor] ... A: 1` e `[strobe] ... A: 1`.
5. A t = 20.123 non cambia nulla di stampabile: cambia solo `$realtime`, che il monitor ignora → **nessuna stampa**.
6. A t = 30.123, `A = 1'b0` cambia A → `[monitor] time: 30.123 A: 0`.
7. A t = 40.123: la `$display` finale e `$finish`. In picosecondi: 10.123 + 10 + 10 + 10 = 40.123 ns = **40123 ps**, come nel log.

![[figura-verilog2-display-strobe-monitor.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_verilog2.py`): la forma d'onda di A e i punti in cui ogni task stampa. Sotto, l'ordine degli eventi dentro l'istante 10.123 ns.*

![[lez007b-verilog-p39-strobe-monitor-esempio.png]]
*Figura di [[Lez007_Verilog02.pdf#page=39]]: il codice del testbench e l'output del simulatore. Il prompt `xcelium>` indica il simulatore Cadence Xcelium (📚).*

> ℹ️ Nell'output la riga `[monitor]` compare prima di `[strobe]`, anche se `$strobe` è stata chiamata dopo: le due stampe sono nella stessa coda monitor, che è **non ordinata** ([[Lez007_Verilog02.pdf#page=27]]).

> 🎯 Esame: le 4 task e le differenze; le specifiche di formato; prevedere l'output di un testbench con `$display`, `$strobe`, `$monitor`.

## Perché importa

I testbench controllano i risultati con queste stampe. Usare `$display` nel momento sbagliato produce letture «a metà istante», le race di [[modello-di-esecuzione-verilog]]. `$strobe`, o un `#` prima della `$display`, legge il circuito quando è stabile, come chiede la buona pratica di [[Lez007_Verilog02.pdf#page=40]].

Le versioni su file (`$fdisplay`, `$fwrite`, `$fstrobe`, `$fmonitor`) sono in [[file-in-verilog]]. Tempo, `$finish`/`$stop`, numeri casuali e funzioni matematiche sono in [[funzioni-di-sistema-verilog]] (Lez007_Verilog03).

## Connessioni

- [[modello-di-esecuzione-verilog]]: coda monitor; `$display` contro `$strobe`.
- [[descrizione-procedurale-verilog]]: le task si chiamano nelle procedure; i tipi di istruzioni.
- [[direttive-di-compilazione-verilog]]: l'unità dei tempi stampati.
- [[verilog-modulo-e-testbench]], [[verilog-simulazione-e-assegnamenti]]: testbench d'esempio.

## Fonti

- [[verilog-parte-2]]
- [[Lez007_Verilog02.pdf#page=16]], [[Lez007_Verilog02.pdf#page=34]] – [[Lez007_Verilog02.pdf#page=39]]

_Aggiornato: 2026-10-07 — creazione da ingest Lez007_Verilog02.pdf_
_Aggiornato: 2026-10-08 — collegamenti alla Lez007_Verilog03 (parte 3)_
