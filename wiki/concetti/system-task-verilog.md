---
tipo: concetto
importanza_esame: media
prerequisiti: ["modello-di-esecuzione-verilog"]
fonti_pdf: ["Lez007_Verilog02.pdf#page=34", "Lez007_Verilog02.pdf#page=39"]
---

# System task di stampa: $display, $write, $strobe, $monitor

## Definizione

> 📄 Fonte: [[Lez007_Verilog02.pdf#page=34]] – [[Lez007_Verilog02.pdf#page=37]]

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

## Spiegazione

### Le quattro task
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=38]]

| Task | Comportamento |
|---|---|
| `$display` | va a capo alla fine; valuta le espressioni **subito** |
| `$write` | come `$display` ma **senza** a capo |
| `$strobe` | valuta quando **tutti gli eventi dell'istante** sono stati eseguiti |
| `$monitor` | **monitor continuo**: stampa ogni volta che un'espressione cambia, salvo `$time`, `$stime`, `$realtime` |

### L'esempio di p.39
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=39]]

```verilog
`timescale 1ns/1ps
module myTB();
  reg A;
  initial begin
    A = 0;
    #10.1234;
    $display("[display] time: %g A: %b", $realtime(), A);
    $monitor("[monitor] time: %g A: %b", $realtime(), A);
    $strobe("[strobe] time: %g A: %b", $realtime(), A);
    A = 1'b1;
    #10; #10;
    A = 1'b0;
    #10;
    $display("time: %g - fine simulazione", $realtime());
    $finish();
  end
endmodule
```
Output: `[display] 10.123 A: 0` · `[monitor] 10.123 A: 1` · `[strobe] 10.123 A: 1` · `[monitor] 30.123 A: 0` · `time: 40.123 - fine simulazione`.

**Display e strobe vedono valori diversi; monitor non reagisce ai cambiamenti di $realtime.** Perché (🧩):
1. `#10.1234` diventa 10.123 ns ([[direttive-di-compilazione-verilog]]).
2. `$display` legge A **prima** di `A = 1`, quindi stampa 0.
3. `$strobe` e `$monitor` leggono a fine istante, nella coda monitor, quindi stampano 1.
4. A 20.123 non cambia A, quindi non c'è stampa; a 30.123 sì.

![[figura-verilog2-display-strobe-monitor.svg]]
*🧩 Figura mia: la forma d'onda di A e i punti in cui stampa ogni task.*

> 🎯 Esame: le 4 task; i formati; prevedere l'output di p.39.

## Connessioni

- [[modello-di-esecuzione-verilog]]: la coda monitor.
- [[file-in-verilog]]: le versioni su file (`$fdisplay`…). [[funzioni-di-sistema-verilog]]: `$finish`, `$realtime`.

## Fonti

- [[verilog-parte-2]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
