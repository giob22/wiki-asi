---
tipo: concetto
importanza_esame: media
prerequisiti: ["struttura-progetto-verilog"]
fonti_pdf: ["Lez007_Verilog02.pdf#page=6", "Lez007_Verilog02.pdf#page=7", "Lez007_Verilog02.pdf#page=8", "Lez007_Verilog02.pdf#page=9", "Lez007_Verilog02.pdf#page=10", "Lez007_Verilog01.pdf#page=7"]
---

# Direttive di compilazione in Verilog: `include e `timescale

## Definizione

> 📄 Fonte: [[Lez007_Verilog02.pdf#page=6]], [[Lez007_Verilog02.pdf#page=7]]

- Tutte le **direttive di compilazione** sono precedute dal carattere **`` ` ``**, l'**accento grave** (*grave accent*, codice **ASCII 0x60**). È diverso dall'**apostrofo** `'` (ASCII 0x27), che si usa nei numeri come `8'hFF`.
- **Portata:** una direttiva vale **dal punto in cui viene letta**, **in tutti i file elaborati dopo**, finché **un'altra direttiva non la sostituisce** o finché la compilazione non finisce.
- Elenco completo:

  `` `begin_keywords ``, `` `celldefine ``, `` `default_nettype ``, `` `define ``, `` `else ``, `` `elsif ``, `` `end_keywords ``, `` `endcelldefine ``, `` `endif ``, `` `ifdef ``, `` `ifndef ``, `` `include ``, `` `line ``, `` `nounconnected_drive ``, `` `pragma ``, `` `resetall ``, `` `timescale ``, `` `unconnected_drive ``, `` `undef ``.

- **Per le simulazioni semplici servono `` `include `` e `` `timescale ``.** `` `timescale `` agisce sulle istruzioni delle **descrizioni procedurali** ([[Lez007_Verilog02.pdf#page=7]], [[descrizione-procedurale-verilog]]).

🧩 **Calcolo:** 0x60 = 6·16 = 96, cioè il valore «ASCII 96» della parte 1 ([[Lez007_Verilog01.pdf#page=7]]). 0x27 = 2·16 + 7 = 39.

```verilog
`timescale 1ns/1ps        // accento grave: è una direttiva
assign y = 8'hFF;         // apostrofo: fa parte del numero
```

![[lez007b-verilog-p6-direttive.png]]
*Figura di [[Lez007_Verilog02.pdf#page=6]]: la definizione delle direttive e il loro elenco.*

## Formule

> 📄 Fonte: [[Lez007_Verilog02.pdf#page=9]], [[Lez007_Verilog02.pdf#page=10]]

```
`timescale time_unit / time_precision
```

| Campo | Significato | Valori ammessi | Esempio (🧩) |
|---|---|---|---|
| **time_unit** [[Lez007_Verilog02.pdf#page=9]] | unità di misura dei **tempi** e dei **ritardi** | numero: **1, 10, 100**; unità: **s, ms, us, ns, ps, fs** | con `1ns`, `#10` vale 10 ns; con `10ns`, `#10` vale 100 ns |
| **time_precision** [[Lez007_Verilog02.pdf#page=9]] | come vengono **arrotondati** i ritardi prima di usarli in simulazione | stessi valori | con precisione `1ps`, `#10.1234` (ns) diventa 10.123 ns |

| Stringa | Significato |
|---|---|
| s | secondo |
| ms | millisecondo |
| us | microsecondo |
| ns | nanosecondo |
| ps | picosecondo |
| fs | femtosecondo |

## Derivazioni

### Derivazione — l'arrotondamento di #10.1234
**Fonte:** [[Lez007_Verilog02.pdf#page=39]] (con `` `timescale 1ns/1ps `` e `#10.1234;` l'output stampa `time: 10.123`, senza spiegazione)
> 🧩 Derivazione mia

$$
\begin{aligned}
\#10.1234 &\rightarrow 10.1234 \times 1\ \text{ns} = 10.1234\ \text{ns} && \text{time\_unit} = 1\ \text{ns}\\
&= 10\,123.4\ \text{ps} && 1\ \text{ns} = 1000\ \text{ps}\\
&\rightarrow 10\,123\ \text{ps} = 10.123\ \text{ns} && \text{arrotondo a multipli di time\_precision} = 1\ \text{ps}
\end{aligned}
$$

**Sanity check:** la simulazione della slide termina a «40123 PS», cioè 10.123 + 10 + 10 + 10 = 40.123 ns ✓.
**Ipotesi:** un solo `` `timescale `` nel progetto.

## Spiegazione

### `include
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=8]]

- Inserisce **tutto il contenuto** di un file sorgente in un altro file durante la compilazione. Il risultato è lo stesso che si avrebbe se il contenuto del file incluso fosse scritto al posto della direttiva.
- Si usa per includere **definizioni globali** o di uso comune e **task**, senza racchiudere codice ripetuto dentro un modulo.
- Vantaggi:
  - è parte integrante della **gestione della configurazione**;
  - migliora l'**organizzazione** delle descrizioni Verilog;
  - ne facilita la **manutenzione**.

```verilog
`include "parts/count.v"     // percorso relativo con una cartella
`include "fileB"             // il nome del file non deve per forza finire in .v
```

🧩 Collegamento con la parte 1: l'inclusione va fatta in **un solo punto**, il testbench o lo script, evitando le inclusioni annidate ([[struttura-progetto-verilog]], [[Lez007_Verilog01.pdf#page=9]]).

### `timescale
> 📄 Fonte: [[Lez007_Verilog02.pdf#page=9]]

- Specifica l'**unità di misura** dei tempi e dei ritardi e il **grado di precisione** dei ritardi in **tutti i moduli che seguono** la direttiva, fino al `` `timescale `` successivo.
- **Senza `` `timescale ``**, o dopo un `` `resetall ``, unità e precisione **dipendono dal simulatore**.
- È un **errore** se alcuni moduli hanno un `` `timescale `` e altri no.
- La **precisione più piccola** fra tutti i `` `timescale `` del progetto determina la precisione dell'unità di tempo della **simulazione**.

**Esempio** (🧩):
```verilog
`timescale 10ns/1ns
module tb;
  reg a;
  initial begin
    a = 0;
    #2.37 a = 1;      // 2.37 × 10 ns = 23.7 ns → arrotondato a 24 ns (precisione 1 ns)
    #5    a = 0;      // + 5 × 10 ns = 50 ns → a = 0 al tempo 74 ns
  end
endmodule
```

![[lez007b-verilog-p10-timescale-unita.png]]
*Figura di [[Lez007_Verilog02.pdf#page=10]]: unità e precisione sono un numero (1, 10 o 100) seguito da una stringa (s, ms, us, ns, ps, fs).*

### Le altre direttive
> 📚 Fonte esterna (IEEE 1364): significato delle più usate, che le slide si limitano a elencare

| Direttiva | A cosa serve | Esempio |
|---|---|---|
| `` `define `` / `` `undef `` | definisce / cancella una **macro** | `` `define N 16 `` poi `` [`N-1:0] `` = `[15:0]` |
| `` `ifdef ``, `` `ifndef ``, `` `else ``, `` `elsif ``, `` `endif `` | **compilazione condizionale** | `` `ifdef SIMULAZIONE $display("ok"); `endif `` compila la stampa solo se `SIMULAZIONE` è definita |
| `` `default_nettype `` | tipo delle net dichiarate **implicitamente** | `` `default_nettype none `` vieta le dichiarazioni implicite ([[modulo-verilog]]) |
| `` `resetall `` | riporta tutte le direttive ai valori di default | anche `` `timescale `` torna a quello del simulatore |
| `` `celldefine `` / `` `endcelldefine `` | marca un modulo come **cella di libreria** | usato nei modelli Verilog delle celle standard ([[celle-standard]]) |

> 🎯 Esame: differenza fra `` ` `` e `'`; portata di una direttiva; a cosa servono `` `include `` e `` `timescale ``; calcolare un ritardo con unità e precisione dati.

## Perché importa

Senza `` `timescale `` i `#ritardo` del testbench non hanno un'unità definita, e i risultati cambiano da un simulatore all'altro. Senza un uso ordinato di `` `include `` i file del progetto finiscono compilati due volte.

## Connessioni

- [[struttura-progetto-verilog]]: le direttive collegano i file; regola delle inclusioni.
- [[descrizione-procedurale-verilog]]: `` `timescale `` dà l'unità ai ritardi `#`.
- [[system-task-verilog]]: i tempi stampati con `$realtime` dipendono da `` `timescale ``.

## Fonti

- [[verilog-parte-2]]
- [[Lez007_Verilog02.pdf#page=6]] – [[Lez007_Verilog02.pdf#page=10]], [[Lez007_Verilog02.pdf#page=39]]

_Aggiornato: 2026-10-07 — creazione da ingest Lez007_Verilog02.pdf_
