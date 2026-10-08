---
tipo: concetto
importanza_esame: bassa
prerequisiti: ["system-task-verilog"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=42", "Lez007_Verilog03.pdf#page=61"]
---

# Lavorare con i file in Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=42]] – [[Lez007_Verilog03.pdf#page=46]]

- `$fopen` apre un file in lettura, scrittura o aggiornamento e crea un **descrittore** unico; `$fclose` lo chiude. Ogni descrittore memorizza la **posizione** della prossima operazione.
- **fd** (*file descriptor*): valore a 32 bit. STDIN, STDOUT e STDERR sono già aperti, con fd 32'h8000_0000, …_0001, …_0002.
- **mcd** (*multichannel descriptor*): 32 bit, ognuno corrispondente a un file aperto in **scrittura**. Il bit 0 è STDOUT. Con più bit a 1 si scrive in più file con una sola operazione.

> ⚠️ La slide p.43 dice che l'MSB dell'fd è sempre 0, ma i suoi fd di esempio hanno MSB = 1. Nello standard IEEE 1364 il bit 31 dell'fd vale sempre **1**, e distingue l'fd da un mcd.

```verilog
my_fd  = $fopen("filename", "r");   // tipi: "r", "w", "a", "r+", "w+", "a+"; fd = 0 se fallisce
my_mcd = $fopen("filename");        // senza tipo: mcd, file aperto in scrittura
$fclose(my_fd);
while (! $feof(my_fd)) …            // fine del file
```

| Tipo | Significato |
|---|---|
| `"r"` | lettura |
| `"w"` | tronca o crea, in scrittura |
| `"a"` | aggiunge in fondo, o crea |
| `"r+"`, `"w+"`, `"a+"` | come sopra, in aggiornamento (lettura e scrittura) |

## Spiegazione

### Scrivere
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=47]] – [[Lez007_Verilog03.pdf#page=49]]

- `$fdisplay`, `$fwrite`, `$fstrobe`, `$fmonitor` sono come le task di stampa ([[system-task-verilog]]), ma il primo argomento è un fd o un mcd.
- Con i mcd si scrive in più file insieme:
```verilog
f1 = $fopen("file1.txt");  f2 = $fopen("file2.txt");   // mcd
both = f1 | f2;                  // OR dei bit: i due file
withterminal = 1 | both;         // più il bit 0: STDOUT
$fdisplay(both, "this will be written in the two files");
```
- `$swrite(reg, ...)` e `$sformat(reg, formato, ...)` scrivono una stringa formattata in un `reg`.

### Leggere
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=50]] – [[Lez007_Verilog03.pdf#page=59]]

- **`code = $fscanf(fd, format, args);`** legge dati formattati. `code` = numero di valori assegnati.
- **Il formato:**
  - uno spazio corrisponde a uno o più spazi del file;
  - `\\`, `\"` e `%%` sono caratteri speciali;
  - il testo normale va trovato uguale nel file;
  - gli specificatori hanno la forma `%*<n><tipo>`: `*` salta il valore, `n` è il numero massimo di caratteri, il tipo è b, o, d, h/x, f/e/g, c, s (oppure u per il percorso gerarchico).
- **`$sscanf(str, format, args)`** fa lo stesso su una stringa. La slide p.56 scrive «$sscanf» dove intende «$fscanf».
- **`$fgetc(fd)`** legge un byte; **`$fgets(str, fd)`** legge una riga; **`$fread(reg, fd)`** legge da un file binario.

Esempio (p.54–55): file «10 1 / 0 15 / 11 3», con `reg [3:0] a, b`.
```verilog
while (! $feof(fd)) begin
  nvals = $fscanf(fd, "%d %d\n", a, b);
  $display("read %d values, a: %b, b: %b", nvals, a, b);
end
```
Output: `a: 1010, b: 0001` · `a: 0000, b: 1111` · `a: 1011, b: 0011`.

Nell'esempio di p.58–59 il file contiene righe di commento che iniziano con `#`:
1. `$fgets` legge le righe e salta quelle che iniziano con `#`;
2. `$sscanf` estrae i due numeri da ogni riga rimasta.

### Posizione, flush, errori
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=60]], [[Lez007_Verilog03.pdf#page=61]]

- **Posizione nel file:**
  - `$ftell(fd)` dà la posizione corrente, in byte;
  - `$fseek(fd, offset, op)` la sposta: op 0 = dall'inizio, 1 = dalla posizione corrente, 2 = dalla fine;
  - `$rewind(fd)` equivale a `$fseek(fd, 0, 0)`.
- **Flush:** `$fflush` scrive i dati ancora nel buffer.
- **Errori:** `$ferror(fd, str)` dà il codice e la descrizione dell'ultimo errore, oppure 0.

> 🎯 Esame: fd e mcd; tipi di apertura; scrivere in più file; `$fscanf` e il suo valore di ritorno.

## Connessioni

- [[system-task-verilog]], [[array-e-memorie-verilog]]

## Fonti

- [[verilog-parte-3]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
