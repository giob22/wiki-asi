---
tipo: concetto
importanza_esame: bassa
prerequisiti: ["system-task-verilog"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=35", "Lez007_Verilog03.pdf#page=36", "Lez007_Verilog03.pdf#page=37", "Lez007_Verilog03.pdf#page=38", "Lez007_Verilog03.pdf#page=39", "Lez007_Verilog03.pdf#page=40", "Lez007_Verilog03.pdf#page=41"]
---

# Funzioni di sistema in Verilog: tempo, conversioni, controllo, numeri casuali, matematica

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=35]] – [[Lez007_Verilog03.pdf#page=41]]

Oltre ai task di stampa ([[system-task-verilog]]), Verilog fornisce **funzioni e task di sistema**, tutti con il prefisso `$`, per la **simulazione**:
- leggere il tempo;
- convertire valori;
- fermare la simulazione;
- generare numeri casuali;
- fare calcoli matematici.

**Come ogni altra funzione, si possono usare come operandi dentro un'espressione** ([[Lez007_Verilog03.pdf#page=35]]).

## Formule

### Tempo di simulazione
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=35]]

| Funzione | Note | Esempio (🧩) con `` `timescale 1ns/1ps `` a t = 10.123 ns |
|---|---|---|
| **`$time`** | intero a **64 bit**, scalato all'unità di `` `timescale `` del modulo che la chiama | `$time` → **10** (arrotondato all'unità di 1 ns) |
| **`$stime`** | intero **senza segno a 32 bit**, scalato come `$time`. Se il tempo non sta in 32 bit, restituisce i **32 bit bassi** | `$stime` → **10** |
| **`$realtime`** | numero **reale**, scalato come `$time` | `$realtime` → **10.123** (l'esempio di [[Lez007_Verilog02.pdf#page=39]], [[system-task-verilog]]) |

### Conversioni
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=36]]

| Funzione | Note | Esempio (🧩) |
|---|---|---|
| **`$rtoi(real_val)`** | da reale a intero, **troncando**: 123.45 diventa 123 | `$rtoi(-2.7)` → −2 (si tronca verso lo zero) |
| **`$itor(int_val)`** | da intero a reale: 123 diventa 123.0 | `$itor(5) / 2` → 2.5 invece di 2 |
| **`$realtobits(real_val)`** | da reale alla sua rappresentazione **IEEE 754 a 64 bit** (un vettore), per passare un reale attraverso le porte di un modulo | `$realtobits(1.0)` → 64'h3FF0_0000_0000_0000 |
| **`$bitstoreal(bit_val)`** | l'inverso di `$realtobits` | `$bitstoreal(64'h3FF0_0000_0000_0000)` → 1.0 |
| **`$signed(expression)`** | restituisce un valore **signed** con la stessa dimensione e lo stesso valore | `$signed(4'b1111)` → −1 |
| **`$unsigned(expression)`** | restituisce un valore **unsigned** con la stessa dimensione e lo stesso valore | `$unsigned(4'sb1111)` → 15 |

🧩 `$signed` e `$unsigned` non cambiano i bit, cambiano solo come vengono letti. Servono, per esempio, a far fare a un `>>>` lo shift aritmetico su un segnale dichiarato senza segno ([[numeri-e-operatori-verilog]]).
📚 Valore IEEE 754 di 1.0: segno 0, esponente 1023 = 0x3FF, mantissa 0, quindi 0x3FF0000000000000.

### Controllo della simulazione
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=37]]

| Task | Note | Esempio (🧩) |
|---|---|---|
| **`$finish(int_val)`** | fa **uscire** il simulatore e restituisce il controllo al sistema operativo. L'argomento (0, 1 o 2) decide i messaggi diagnostici stampati prima del prompt: **0** niente; **1** tempo di simulazione e posizione; **2** come 1 più memoria e tempo di CPU usati | `$finish(1);` → «Simulation complete via $finish(1) at time 40123 PS», come nel log di [[Lez007_Verilog02.pdf#page=39]] |
| **`$stop(int_val)`** | **sospende** la simulazione; l'argomento si usa come in `$finish`. Nei simulatori interattivi permette di usare comandi del simulatore sullo stato corrente del progetto | `if (errore) $stop;` → ci si ferma per ispezionare i segnali |

### Numeri casuali
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=38]] – [[Lez007_Verilog03.pdf#page=40]]

**`$random(seed)`** è il generatore pseudo-casuale più usato.
- Restituisce un **intero con segno** casuale a ogni chiamata.
- Il **seed** è un parametro inout **opzionale**: un `integer`, un `reg` o una variabile `time`, **non una costante**. A ogni chiamata viene calcolato un nuovo valore del seed.
- La sequenza è **uniforme** nell'intervallo da LONG_MIN a LONG_MAX, cioè dal minimo (negativo) al massimo (positivo) di un intero a 32 bit.

**Cambiare l'intervallo** con il modulo `%` e la concatenazione `{}` ([[Lez007_Verilog03.pdf#page=39]]):

| Espressione | Intervallo (b > 0) | Esempio (🧩) con b = 10 |
|---|---|---|
| `$random % b` | **[−b+1, b−1]** | numeri da −9 a 9 |
| `{$random} % b` | **[0, b−1]** | numeri da 0 a 9 |

🧩 **Perché.**
- `$random` è signed, e il resto di un numero negativo è negativo: −27 % 10 = −7.
- La concatenazione `{ }` produce un vettore **unsigned**, quindi il numero diventa positivo e il resto sta fra 0 e b−1. Per esempio, il valore unsigned di −27 su 32 bit è 4294967269, e 4294967269 % 10 = 9.

Altre distribuzioni ([[Lez007_Verilog03.pdf#page=40]]): `$dist_uniform(seed, start, end)`, `$dist_normal(seed, mean, standard_deviation)`, `$dist_exponential(seed, mean)`, `$dist_poisson(seed, mean)`, `$dist_chi_square(seed, degree_of_freedom)`, `$dist_t(seed, degree_of_freedom)`, `$dist_erlang(seed, k_stage, mean)`.
- Forniscono le tipiche **distribuzioni di probabilità**. **Tutti gli argomenti sono interi**; mean, degree_of_freedom e k_stage devono essere **maggiori di 0**.
- **Con lo stesso seed restituiscono sempre lo stesso valore**: la simulazione è **ripetibile**, e il debug più facile.

```verilog
integer seed = 7;
reg [7:0] a;
initial repeat (5) begin
  a = {$random(seed)} % 256;    // 5 valori casuali da 0 a 255, sempre gli stessi con seed = 7
  #10;
end
```

### Funzioni matematiche
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=41]]

| Funzione | Note | Esempio (🧩) |
|---|---|---|
| **`$clog2(x)`** | ingresso intero o vettore, uscita **intera**: **⌈log₂ x⌉** | `$clog2(8)` = 3 · `$clog2(9)` = 4 · `$clog2(256)` = 8 |
| `$ln(x)`, `$log10(x)`, `$exp(x)`, `$sqrt(x)` | ingresso e uscita **reali** | `$sqrt(2.0)` = 1.414… |
| `$pow(x,y)` | x**y, reali | `$pow(2.0, 10.0)` = 1024.0 |
| `$floor(x)`, `$ceil(x)` | reali | `$floor(2.7)` = 2.0 · `$ceil(2.1)` = 3.0 |
| `$sin`, `$cos`, `$tan`, `$asin`, `$acos`, `$atan` | reali, in radianti | `$sin(0.0)` = 0.0 |
| `$atan2(x,y)` | arcotangente di x/y, reali | `$atan2(1.0, 1.0)` = 0.785… (π/4) |
| `$hypot(x,y)` | √(x² + y²), reali | `$hypot(3.0, 4.0)` = 5.0 |
| `$sinh`, `$cosh`, `$tanh`, `$asinh`, `$acosh`, `$atanh` | reali | `$tanh(0.0)` = 0.0 |

🧩 **`$clog2` è quella che si usa davvero nell'RTL:** calcola quanti bit servono per un indirizzo o un contatore, in funzione di un parametro.
```verilog
parameter PAROLE = 256;
reg  [7:0] mem [0:PAROLE-1];
wire [$clog2(PAROLE)-1:0] addr;    // $clog2(256) = 8 → addr a 8 bit
```
Calcolo: con 256 parole servono 8 bit, perché $2^8 = 256$. Con 300 parole, $\lceil \log_2 300 \rceil = 9$, perché $2^8 = 256 < 300 \le 512 = 2^9$.

> 🎯 Esame: differenza fra `$time` e `$realtime`; `$finish` e `$stop`; intervalli di `$random % b` e `{$random} % b`; a cosa serve `$clog2`.

## Perché importa

Sono gli strumenti dei testbench:
- stimoli casuali e ripetibili, grazie al seed;
- controllo dei tempi;
- fine della simulazione con un messaggio diagnostico.

`$clog2`, `$signed` e `$unsigned` compaiono anche nel codice sintetizzabile.

## Connessioni

- [[system-task-verilog]]: i task di stampa.
- [[direttive-di-compilazione-verilog]]: `` `timescale `` per le funzioni di tempo.
- [[numeri-e-operatori-verilog]]: `%`, concatenazione, signed e unsigned.
- [[array-e-memorie-verilog]]: `$clog2` per gli indirizzi.

## Fonti

- [[verilog-parte-3]]
- [[Lez007_Verilog03.pdf#page=35]] – [[Lez007_Verilog03.pdf#page=41]]

_Aggiornato: 2026-10-08 — creazione da ingest Lez007_Verilog03.pdf_
