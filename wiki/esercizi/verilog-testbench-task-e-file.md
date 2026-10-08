---
tipo: esercizio
argomento: "Verilog: prevedere l'output di testbench con task, fork-join, cicli, funzioni di sistema, file e memorie"
difficoltà: media
---

# Verilog: testbench con task, fork-join, file e memorie

## Metodo

1. **Task:** gli input si leggono **all'inizio**, gli output si scrivono **alla fine**; gli argomenti si passano nell'ordine della dichiarazione ([[task-e-funzioni-verilog]]).
2. **fork-join:** tutti i rami partono allo **stesso tempo**; il join aspetta il **più lento** ([[fork-join-e-blocchi-verilog]]).
3. **Tempi:** si sommano i `#` dentro un blocco sequenziale; in un fork ogni ramo conta da solo.
4. **File e memorie:** si segue la posizione nel file e l'indirizzo corrente; `@hh` cambia l'indirizzo, e finish_addr ferma la lettura ([[file-in-verilog]], [[array-e-memorie-verilog]]).

## Formule usate

- `$random % b` ∈ [−b+1, b−1]; `{$random} % b` ∈ [0, b−1] — [[funzioni-di-sistema-verilog]] ([[Lez007_Verilog03.pdf#page=39]])
- `$clog2(x)` = ⌈log₂ x⌉ — [[funzioni-di-sistema-verilog]] ([[Lez007_Verilog03.pdf#page=41]])

## Casi svolti

### Caso 1 — Il task my_task
**Traccia** ([[Lez007_Verilog03.pdf#page=21]] – [[Lez007_Verilog03.pdf#page=24]]): prevedere le tre stampe.

| Momento | Calcolo | A B C D E |
|---|---|---|
| prima stampa | D, E mai assegnati | 1 0 1 x x |
| 1ª chiamata | d = 1^1 = 0; e = 0&1 = 0; c = a ? 1 : 0 = 1 | 1 0 1 0 0 |
| 2ª chiamata, myA = 0 | d = 0^1 = 1 (c vecchio = 1); e = 0&1 = 0; c = 0 | 0 0 0 1 0 |

Coincide con l'output della slide. Dettagli in [[task-e-funzioni-verilog]].

### Caso 2 — fork-join con due figli
**Traccia** ([[Lez007_Verilog03.pdf#page=30]], [[Lez007_Verilog03.pdf#page=31]]): `delay_childs(1, 2)` e `delay_childs(2, 1)` in un fork.
1. Partono entrambi a 0 ns.
2. Il figlio 2 aspetta 1 ns e stampa a **1 ns**; il figlio 1 aspetta 2 ns e stampa a **2 ns**.
3. Il join esce quando finisce l'ultimo, a **2 ns**.

**Variante** (🧩): con un `begin … end` al posto del `fork … join`, il figlio 1 stampa a 2 ns, il figlio 2 a 2 + 1 = 3 ns, e l'uscita è a 3 ns.

### Caso 3 — Blocchi annidati che aspettano il clock
**Traccia** ([[Lez007_Verilog03.pdf#page=34]]): clk = 0, sale a 10 ns e scende a 20 ns. I due rami del fork aspettano `@(negedge clk)` e `@(posedge clk)`.

**Risultato:** «posedge» a 10 ns, «negedge» a 20 ns, uscita dal fork a 20 ns.

### Caso 4 — Intervalli di $random
**Traccia** ([[Lez007_Verilog03.pdf#page=39]]): che valori dà `$random % 6`? E `{$random} % 6`? Come si genera un indirizzo casuale per una memoria di 100 parole?
1. `$random % 6` → da −5 a 5.
2. `{$random} % 6` → da 0 a 5.
3. (🧩) `addr = {$random} % 100;` → da 0 a 99. Servono `$clog2(100)` = **7** bit, perché $2^6 = 64 < 100 \le 128 = 2^7$.

### Caso 5 — Leggere un file con $fscanf
**Traccia** ([[Lez007_Verilog03.pdf#page=54]], [[Lez007_Verilog03.pdf#page=55]]): file «10 1 / 0 15 / 11 3», `reg [3:0] a, b`, formato `"%d %d\n"`.

| Riga | nvals | a | b |
|---|---|---|---|
| 10 1 | 2 | 1010 | 0001 |
| 0 15 | 2 | 0000 | 1111 |
| 11 3 | 2 | 1011 | 0011 |

**Trappola** (🧩): con `reg [3:0]` un valore come 20 non entra in 4 bit: si tengono i 4 bit bassi, 20 = 1_0100 → 0100 = 4.

### Caso 6 — $readmemh con indirizzi nel file
**Traccia** ([[Lez007_Verilog03.pdf#page=66]]): ricostruire `myMem` dopo `$readmemh("myfile.txt", myMem, 3, 16)`.

- 01, 02, 03 → indirizzi 3, 4, 5;
- @07 → 07…0c agli indirizzi 7…12;
- @10 (= 16) → 10 all'indirizzo 16;
- 11…14 sono oltre il 16 e vengono ignorati;
- il resto vale x.

Figura e passaggi in [[array-e-memorie-verilog]].

### Caso 7 — Scrivere in due file e sul terminale
**Traccia** ([[Lez007_Verilog03.pdf#page=48]]): con f1 = mcd del primo file e f2 = mcd del secondo, dove scrivono `$fdisplay(both, …)` e `$fdisplay(withterminal, …)`?

1. both = f1 | f2: un bit a 1 per ognuno dei due file → la riga va in entrambi i file.
2. withterminal = 1 | both: si aggiunge il bit 0, cioè STDOUT → la riga va nei due file **e** sul terminale.

## Trappole

- **Task con `<=` sulle uscite:** il valore restituito è quello vecchio. Nei task si usa `=`.
- **Task chiamati in parallelo senza `automatic`:** condividono le variabili.
- **fork e begin confusi:** nel fork i ritardi non si sommano.
- **`$random % b` senza `{}`:** dà anche valori negativi.
- **`$fopen` fallito:** l'fd vale 0. Va controllato prima di leggere.
- **`@10` in un file per `$readmemh`:** è esadecimale, cioè 16.

## Fonti

- [[verilog-parte-3]]
- [[Lez007_Verilog03.pdf#page=21]] – [[Lez007_Verilog03.pdf#page=24]], [[Lez007_Verilog03.pdf#page=30]], [[Lez007_Verilog03.pdf#page=31]], [[Lez007_Verilog03.pdf#page=34]], [[Lez007_Verilog03.pdf#page=39]], [[Lez007_Verilog03.pdf#page=48]], [[Lez007_Verilog03.pdf#page=54]], [[Lez007_Verilog03.pdf#page=55]], [[Lez007_Verilog03.pdf#page=66]]

_Aggiornato: 2026-10-08 — creazione da ingest Lez007_Verilog03.pdf_
