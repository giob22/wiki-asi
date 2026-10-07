---
tipo: esercizio
argomento: "Verilog: istanze, timescale, fronti, bloccante/non bloccante, modello di esecuzione, output dei system task"
difficoltà: media
---

# Verilog: simulazione, assegnamenti, modello di esecuzione

## Metodo

**A. Prevedere un registro descritto in Verilog** ([[assegnamento-bloccante-e-non-bloccante]])
1. Individua gli `always @(posedge clk)`: ognuno descrive dei registri.
2. Con **`<=`**, tutti i lati destri si leggono con i valori di **prima** del fronte; gli aggiornamenti arrivano tutti insieme alla fine dell'istante.
3. Con **`=`**, le variabili cambiano subito. Nello stesso blocco le righe successive leggono i valori nuovi; in blocchi diversi il risultato dipende dall'ordine, ed è una *race*.

**B. Prevedere l'output di un testbench** ([[modello-di-esecuzione-verilog]], [[system-task-verilog]])
1. Calcola i tempi con `` `timescale `` (unità, poi arrotondamento alla precisione).
2. In ogni istante: `$display`/`$write` leggono **subito**; `$strobe`/`$monitor` leggono **a fine istante**.
3. `$monitor` stampa di nuovo solo quando cambia un'espressione, esclusi i tempi.

**C. Fronti** ([[descrizione-procedurale-verilog]]): posedge = verso l'alto (0→1, 0→x, 0→z, x→1, z→1); negedge = verso il basso. Conta solo il bit meno significativo.

## Formule usate

- `` `timescale unità/precisione ``: ritardo = numero × unità, arrotondato alla precisione — [[direttive-di-compilazione-verilog]] ([[Lez007_Verilog02.pdf#page=9]])
- Ordine delle code: attivi → inattivi → non bloccanti → monitor → tempo successivo — [[modello-di-esecuzione-verilog]] ([[Lez007_Verilog02.pdf#page=33]])

## Casi svolti

### Caso 1 — Istanza di b_op per posizione e per nome
**Traccia** ([[Lez007_Verilog02.pdf#page=4]], [[Lez007_Verilog02.pdf#page=5]]): `module b_op (myB, myZ, myI, Y);`. Istanziarlo in `myModule` collegando B, zero, invert, B1.

1. **Per posizione:** l'ordine è quello della dichiarazione di `b_op`, cioè myB, myZ, myI, Y. Quindi `b_op inst1 (B, zero, invert, B1);`.
2. **Per nome:** `b_op inst1 (.myB(B), .myZ(zero), .myI(invert), .Y(B1));`. Dentro il punto c'è il **nome della porta nel modulo istanziato**, fra parentesi il **nome del segnale nel modulo corrente**.
3. **Rischio della connessione posizionale** (🧩): se qualcuno riscrive `module b_op (myZ, myB, myI, Y);`, la riga per posizione collega B a myZ e zero a myB **senza errori**. Quella per nome continua a funzionare.

**Risultato:** le due istanze della slide sono equivalenti, ma solo quella per nome è robusta.

### Caso 2 — Un ritardo con `timescale
**Traccia** (🧩 su [[Lez007_Verilog02.pdf#page=9]] e [[Lez007_Verilog02.pdf#page=39]]): con `` `timescale 1ns/1ps ``, in che istante avviene `A = 1` dopo `#10.1234;`? E con `` `timescale 10ns/1ns `` e `#2.37`?

1. 10.1234 × 1 ns = 10.1234 ns = 10123.4 ps → arrotondato a 1 ps → **10.123 ns**.
2. 2.37 × 10 ns = 23.7 ns → arrotondato a 1 ns → **24 ns**.

### Caso 3 — Fronti con x e z
**Traccia** ([[Lez007_Verilog02.pdf#page=14]]): `always @(posedge clk)` scatta in questi passaggi di clk? 0→1, x→1, 1→x, 0→z, z→x.

| Passaggio | Fronte | Scatta posedge? |
|---|---|---|
| 0 → 1 | posedge | sì |
| x → 1 | posedge | sì |
| 1 → x | negedge | no |
| 0 → z | posedge | sì |
| z → x | nessun fronte | no |

### Caso 4 — Registro a scorrimento: = contro <=
**Traccia** ([[Lez007_Verilog02.pdf#page=21]] – [[Lez007_Verilog02.pdf#page=25]]): I campionato sui fronti vale 0, 1, 1, 0, 0. Q1 e Y partono da X. Trovare Q1 e Y dopo ogni fronte nelle due versioni.

| Fronte | I | Q1 (=) | Y (=) | Q1 (<=) | Y (<=) |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | X |
| 2 | 1 | 1 | 1 | 1 | 0 |
| 3 | 1 | 1 | 1 | 1 | 1 |
| 4 | 0 | 0 | 0 | 0 | 1 |
| 5 | 0 | 0 | 0 | 0 | 0 |

- **Bloccante:** Y = Q1 = I a ogni fronte, cioè un solo registro.
- **Non bloccante:** Y al fronte k vale Q1 al fronte k−1, cioè due registri. Al fronte 1 Y prende il vecchio Q1 = X.

Forme d'onda in [[assegnamento-bloccante-e-non-bloccante]].

### Caso 5 — Scambio di due variabili
**Traccia** (🧩): a = 1 e b = 0. Che valori hanno dopo `a = b; b = a;` e dopo `a <= b; b <= a;`?

1. **Bloccante:** a = b → a = 0; poi b = a legge il **nuovo** a → b = 0. Risultato **a = 0, b = 0**: il valore 1 è perso.
2. **Non bloccante:** i lati destri si leggono prima di ogni aggiornamento (b = 0, a = 1); poi a ← 0, b ← 1. Risultato **a = 0, b = 1**: uno scambio, come due registri che si passano il dato.

### Caso 6 — L'output di $display, $strobe, $monitor
**Traccia** ([[Lez007_Verilog02.pdf#page=39]]): prevedere l'output del testbench di p.39.

Svolgimento completo in [[system-task-verilog]]. Il punto chiave: a t = 10.123 la `$display` legge A **prima** di `A = 1'b1` e stampa 0; `$monitor` e `$strobe` leggono a fine istante e stampano 1. A 20.123 non c'è stampa, perché cambia solo `$realtime`; a 30.123 il monitor stampa A = 0.

### Caso 7 — La race di p.40 e come eliminarla
**Traccia** ([[Lez007_Verilog02.pdf#page=40]]): `assign p = q;` e, in un `initial`, `q = 1; #1; q = 0; $display(p);`. Cosa stampa?

1. A t = 1, `q = 0` genera la rivalutazione di `assign p = q` nella coda inattiva, mentre `$display(p)` è già in esecuzione nella coda attiva.
2. L'ordine fra le due non è garantito, quindi la stampa è **0 o 1**: è una race.
3. **Correzione** (🧩): `q = 0; #1; $display(p);` stampa 0, oppure `$strobe(p);`, che legge a fine istante.

## Trappole

- **`=` nei registri:** il registro a scorrimento diventa un solo flip-flop; in procedure diverse il risultato dipende dall'ordine.
- **`always` senza controllo del tempo:** gira all'infinito nello stesso istante.
- **Lista degli eventi incompleta** in un `always` combinatorio: la procedura non riparte, e l'uscita «memorizza».
- **Connessione posizionale** con l'ordine sbagliato: nessun errore, circuito sbagliato.
- **`` `timescale `` mancante in alcuni moduli:** è un errore. Se manca del tutto, unità e precisione dipendono dal simulatore.
- **`$display` subito dopo un cambiamento:** legge valori non ancora stabili; meglio `#` o `$strobe`.
- **`$monitor` e i tempi:** non stampa quando cambia solo `$realtime`.

## Fonti

- [[verilog-parte-2]]
- [[Lez007_Verilog02.pdf#page=4]], [[Lez007_Verilog02.pdf#page=5]], [[Lez007_Verilog02.pdf#page=9]], [[Lez007_Verilog02.pdf#page=14]], [[Lez007_Verilog02.pdf#page=21]] – [[Lez007_Verilog02.pdf#page=25]], [[Lez007_Verilog02.pdf#page=39]], [[Lez007_Verilog02.pdf#page=40]]

_Aggiornato: 2026-10-07 — creazione da ingest Lez007_Verilog02.pdf_
