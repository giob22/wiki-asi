---
tipo: concetto
importanza_esame: bassa
prerequisiti: ["system-task-verilog", "controllo-di-flusso-verilog"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=42", "Lez007_Verilog03.pdf#page=43", "Lez007_Verilog03.pdf#page=44", "Lez007_Verilog03.pdf#page=45", "Lez007_Verilog03.pdf#page=46", "Lez007_Verilog03.pdf#page=47", "Lez007_Verilog03.pdf#page=48", "Lez007_Verilog03.pdf#page=49", "Lez007_Verilog03.pdf#page=50", "Lez007_Verilog03.pdf#page=51", "Lez007_Verilog03.pdf#page=52", "Lez007_Verilog03.pdf#page=53", "Lez007_Verilog03.pdf#page=54", "Lez007_Verilog03.pdf#page=55", "Lez007_Verilog03.pdf#page=56", "Lez007_Verilog03.pdf#page=57", "Lez007_Verilog03.pdf#page=58", "Lez007_Verilog03.pdf#page=59", "Lez007_Verilog03.pdf#page=60", "Lez007_Verilog03.pdf#page=61"]
---

# Lavorare con i file in Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=42]], [[Lez007_Verilog03.pdf#page=43]]

I testbench possono **leggere** i vettori di test da file e **scrivere** i risultati su file.
- **`$fopen`** apre un file, **`$fclose`** lo chiude.
- All'apertura si dichiara il tipo di operazioni ammesse: **lettura**, **scrittura**, **aggiornamento** (lettura e scrittura).
- Aprendo un file si crea un **descrittore di file** (*file descriptor*, **fd**), **unico** per ogni file aperto.
- Per ogni fd viene memorizzata una **posizione**: il byte del file dove avverrà la prossima lettura o scrittura.
- Verilog tiene una **tabella di 32 elementi** con i file aperti in **scrittura**. La tabella permette **operazioni multicanale**: si accede a più file con **una sola** scrittura.
- **STDOUT** è sempre aperto e occupa la **prima** posizione della tabella multicanale.
- La posizione di un file nella tabella multicanale si chiama **descrittore multicanale** (*multichannel descriptor*, **mcd**).

| Descrittore | Com'è fatto ([[Lez007_Verilog03.pdf#page=43]]) | Esempio (🧩) |
|---|---|---|
| **fd** (file descriptor) | valore a **32 bit**. Tre file predefiniti e già aperti: **STDIN**, **STDOUT**, **STDERR**, con fd 32'h8000_0000, 32'h8000_0001, 32'h8000_0002 | `$fdisplay(32'h8000_0001, "ciao");` scrive sul terminale (STDOUT) |
| **mcd** (multichannel descriptor) | variabile a **32 bit**: **ogni bit** indica un file della tabella multicanale. L'**LSB** è **STDOUT**. I file con il bit a 1 vengono usati nell'operazione | mcd = 32'b...0101 → si scrive su STDOUT (bit 0) e sul file in posizione 2 |

> ⚠️ La slide dice «the MSB of the fd is always 0», ma i suoi stessi esempi di fd (32'h**8**000_0000…) hanno MSB = 1. 📚 Nello standard IEEE 1364-2005 il **bit 31 di un fd è sempre a 1**: è proprio ciò che distingue un fd da un mcd, il cui bit 31 è 0.

## Formule

### Aprire e chiudere
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=44]] – [[Lez007_Verilog03.pdf#page=46]]

```verilog
my_fd  = $fopen("filename", type);   // restituisce un fd
my_mcd = $fopen("filename");          // senza type: restituisce un mcd, file aperto in scrittura
```
- `$fopen` restituisce l'fd, che si memorizza in una variabile a 32 bit (`my_fd`).
- `"filename"` è una stringa, o un `reg` che la contiene, con il nome del file.
- `type` è una stringa, o un `reg`, che dice come aprirlo:

| type | Note | Esempio (🧩) |
|---|---|---|
| `"r"` | apre in **lettura** | leggere i vettori di test da `ingressi.txt` |
| `"w"` | **tronca** a lunghezza zero, o crea, in **scrittura** | riscrivere ogni volta `risultati.txt` da capo |
| `"a"` | **append**: scrive in fondo al file (EOF), o lo crea | aggiungere righe a un log di più simulazioni |
| `"r+"` | **aggiornamento** (lettura e scrittura) | leggere e correggere un file |
| `"w+"` | tronca o crea, per aggiornamento | — |
| `"a+"` | append, apre o crea per aggiornamento in fondo | — |

- **Se il file non si può aprire, l'fd restituito è zero** ([[Lez007_Verilog03.pdf#page=45]]).
- **Senza `type`** `$fopen` restituisce il **descrittore multicanale**. my_mcd dev'essere una variabile a 32 bit con **un solo bit a 1**, che indica la posizione data al file nella tabella; il file è aperto in **scrittura**.
- **`$fclose(my_fd)`** chiude il file indicato dall'fd; **`$fclose(my_mcd)`** chiude **tutti** i file indicati dal mcd.
- **`$feof(my_fd)`** controlla se si è arrivati **alla fine** del file, cioè se la posizione è uguale al numero di byte del file.

```verilog
module tb;
  integer fd;                        // serve un integer o un reg a 32 bit per l'fd
  initial
    begin
      fd = $fopen("myFile.txt", "r");
      while (! $feof(fd) )
        // read something from file
      $fclose(fd);                   // $fclose sull'fd
    end
endmodule
```

## Spiegazione

### Scrivere su file
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=47]] – [[Lez007_Verilog03.pdf#page=49]]

- **`$fdisplay`, `$fwrite`, `$fstrobe`, `$fmonitor`** funzionano come `$display`, `$write`, `$strobe`, `$monitor` ([[system-task-verilog]]). La differenza è che il **primo argomento** è l'fd o il mcd: `$fdisplay(my_fd, "this string will be written");`.
- I descrittori multicanale permettono procedure di monitoraggio complesse, e di **registrare i risultati in più file insieme**.

```verilog
`timescale 1ns/1ps
module fileWrite();
integer f1, f2, both, withterminal;
initial
begin
  f1 = $fopen("file1.txt");             // mcd
  if (f1 == 0)
    begin
      $display("can't open f1");
      $finish;
    end
  f2 = $fopen("file2.txt");             // mcd
  if (f2 == 0)
    begin
      $display("can't open f2");
      $finish;
    end
  both = f1 | f2;                        // mcd per scrivere nei due file
  withterminal = 1 | both;               // più STDOUT (bit 0)
  $fdisplay(both,"this will be written in the two files");
  $fdisplay(withterminal,"this will also be written in the terminal");
end
endmodule
```

#### Derivazione — i bit dei descrittori multicanale
> 🧩 Esempio mio, con valori tipici: i bit esatti dipendono dal simulatore

$$
\begin{aligned}
f1 &= \texttt{32'b0010} && \text{posizione 1 della tabella (la 0 è STDOUT)}\\
f2 &= \texttt{32'b0100} && \text{posizione 2}\\
\text{both} &= f1 \,|\, f2 = \texttt{32'b0110} && \text{OR bit per bit: i due file}\\
\text{withterminal} &= 1 \,|\, \text{both} = \texttt{32'b0111} && \text{il bit 0 aggiunge STDOUT}
\end{aligned}
$$
Ogni bit a 1 è un file in cui scrivere, quindi l'**OR** dei descrittori dà «scrivi in tutti questi file».

**Stringhe formattate** ([[Lez007_Verilog03.pdf#page=49]]):
- **`$swrite`** e **`$sformat`** creano stringhe e le salvano in una variabile `reg`, che è il **primo argomento**.
- `$swrite` funziona come `$write`, salvo il primo argomento.
- `$sformat` interpreta come stringa di formato **sempre e solo il secondo argomento**, che può anche essere un `reg`: così la stringa di formato si può costruire con un assegnamento.

```verilog
reg [8*40:1] myString;
integer a = 5;
initial $swrite(myString, "the value of a is %d", a);   // myString = "the value of a is          5"
```

### Leggere da file: $fscanf
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=50]] – [[Lez007_Verilog03.pdf#page=53]]

```verilog
integer code;
code = $fscanf( fd, format, args);
```
- **fd**: un file aperto con `$fopen` in lettura o aggiornamento.
- **args**: le variabili in cui mettere i risultati.
- **code**: il **numero di elementi assegnati** con successo.
- **format**: com'è formattato il file, una stringa o un `reg`.

**Regole di format** ([[Lez007_Verilog03.pdf#page=51]]):
- `$fscanf` legge il file **finché segue** il formato.
- Il formato contiene spazi, caratteri speciali, caratteri non-spazio e specificatori di conversione.
- **Spazi:** spazio, tab (`\t`), a capo (`\n`). **Uno spazio** nel formato corrisponde a **uno o più** spazi consecutivi nel file.
- **Caratteri speciali:** `\\` per `\`, `\"` per `"`, `%%` per `%`.
- **Caratteri non-spazio:** stringhe normali, da trovare uguali nel file.
- **Specificatori di conversione:** iniziano con `%` e dicono quale parte del file usare per aggiornare le variabili.

**Esempio** ([[Lez007_Verilog03.pdf#page=51]], [[Lez007_Verilog03.pdf#page=52]]): `code = $fscanf(fd, "searched value is %d", var1);`
- ci si aspetta che il file inizi con la stringa «searched value is », seguita da un valore decimale da scrivere in var1;
- quando `$fscanf` raggiunge il carattere del file che corrisponde all'**ultimo** carattere del formato, la funzione esce, e la posizione dell'fd passa al **primo byte non letto**.

🧩 Con il file «searched value is 42 …», var1 = 42 e code = 1.

**Forma generale di uno specificatore** ([[Lez007_Verilog03.pdf#page=53]]): `%*<decimal value><type>`

| Parte | Significato | Esempio (🧩) |
|---|---|---|
| `*` (opzionale) | il valore letto dal file **non** aggiorna nessuna variabile: si salta | `"%*d %d"` su «7 9» → si salta 7, si legge 9 |
| `<decimal value>` (opzionale) | **numero massimo di caratteri** del file usati per il valore | `"%2d"` su «12345» → legge 12 |
| `<type>` | tipo da leggere: **b** binario, **o** ottale, **d** decimale, **h** o **x** esadecimale, **f**, **e** o **g** virgola mobile, **c** un carattere, **s** una stringa senza spazi. Con **u** si scrive nella variabile il **percorso gerarchico** corrente e non si legge nulla dal file | `"%h"` su «ff» → 255 |

**L'esempio di p.54–55:** il file `formattedFile.txt` ha **3 righe**, ognuna con **2 valori decimali** separati da spazi e terminata da un a capo.
```
10 1
0 15
11 3
```
```verilog
`timescale 1ns/1ps
module fscanf_tb();
  integer fd, nvals;
  reg [3:0] a, b;
  initial
    begin
      fd = $fopen("formattedFile.txt","r");
      if (fd == 0)
        begin
          $display("can't open file");
          $finish;
        end
      while(! $feof(fd))
        begin
          nvals = $fscanf(fd, "%d %d\n", a, b);
          $display("read %d values, a: %b, b: %b", nvals, a, b);
        end
    end
endmodule
```
Risultato:
```
read 2 values, a: 1010, b: 0001
read 2 values, a: 0000, b: 1111
read 2 values, a: 1011, b: 0011
```
🧩 Ogni riga dà 2 valori (nvals = 2), stampati in binario a 4 bit: 10 = 1010, 1 = 0001; 0 = 0000, 15 = 1111; 11 = 1011, 3 = 0011.

### Leggere da una stringa e altre funzioni di lettura
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=56]], [[Lez007_Verilog03.pdf#page=57]]

| Funzione | Cosa fa | Esempio (🧩) |
|---|---|---|
| `code = $sscanf(str, format, args);` | come `$fscanf`, ma il primo argomento è una **stringa** al posto del file | `$sscanf("4 5", "%d %d", a, b)` → a = 4, b = 5, code = 2 |
| `c = $fgetc(fd);` | legge **un byte** da un file di testo | file «AB» → c = 65 (`'A'`) |
| `code = $fgets(str, fd);` | `str` è un `reg`. Legge caratteri finché `str` è pieno, arriva un a capo o finisce il file. code = byte letti, 0 se c'è un errore | legge una riga intera, poi la si analizza con `$sscanf` |
| `code = $fread(myreg, fd)` | legge da un file **binario** e mette il contenuto in myreg; code = byte letti | `reg [31:0] w; $fread(w, fd);` → 4 byte |

> ℹ️ La slide p.56 inizia con «Similar to $sscanf…»: si intende «Similar to **$fscanf**».

**L'esempio di p.58–59:** un file più complesso, analizzato con `$fgets` e `$sscanf`. Contiene dati, 2 valori decimali per riga, e righe di **commento** che iniziano con `#` e non vanno analizzate.
```
#this is a comment
1 10
4 5
#this is another comment
6 7
2 8
#this is a final comment
```
```verilog
`timescale 1ns/1ps
module fscanfTB2;
  integer myfd, nv, stop;
  reg [3:0] a, b;
  reg [1 : 8*50] myStr;

  initial
    begin
      //open file
      myfd = $fopen("myfile.txt", "r");
      if (! myfd)
        $finish;

      //loop on the file
      while ( ! $feof(myfd) )
        begin
          stop = 0;
          //search for comments
          while (stop == 0)
            begin
              nv = $fgets(myStr,myfd);
              if ((myStr[1 : 8] != "#") || (nv == 0))
                stop = 1;
            end
          // the file is either finished or
          // the current line does not contain comments
          nv = $sscanf(myStr, "%d %d\n", a, b);
          if (nv > 0)
            $display("read %d values, a: %b, b: %b", nv, a, b);
        end

      $fclose(myfd);
      $finish;
    end
endmodule
```
Risultato ([[Lez007_Verilog03.pdf#page=59]]): `a: 0001, b: 1010` · `a: 0100, b: 0101` · `a: 0110, b: 0111` · `a: 0010, b: 1000`.

🧩 Come funziona:
1. `myStr` è un `reg [1:400]`, cioè 50 caratteri da 8 bit. `myStr[1:8]` è il **primo carattere** della riga.
2. Il ciclo interno legge righe con `$fgets` **finché** trova una riga che non inizia con `#`, oppure la fine del file.
3. `$sscanf` estrae i due numeri dalla riga. Le 3 righe di commento vengono saltate, e restano 4 righe di dati, quindi 4 stampe: 1 = 0001, 10 = 1010, e così via.

![[lez007c-verilog-p58-fgets-sscanf.png]]
*Figura di [[Lez007_Verilog03.pdf#page=58]]: il testbench e il file `myfile.txt` in EDA Playground.*

### Posizione nel file, flush ed errori
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=60]], [[Lez007_Verilog03.pdf#page=61]]

Verilog permette di impostare la **posizione corrente**, cioè dove avverrà la prossima lettura o scrittura. A seconda del simulatore il file dev'essere aperto in **aggiornamento**.

| Funzione | Cosa fa | Esempio (🧩) |
|---|---|---|
| `myInteger = $ftell(fd);` | restituisce la posizione corrente, in **byte** | dopo aver letto «10 1\n» → 5 |
| `code = $fseek(fd, offset, operation);` | sposta la posizione: operation **0** = offset dall'inizio, **1** = dalla posizione corrente, **2** = dalla fine del file. code = −1 se c'è un errore, 0 altrimenti | `$fseek(fd, 0, 2)` → va alla fine del file |
| `code = $rewind(fd);` | equivale a `$fseek(fd, 0, 0)` | rilegge il file da capo |
| `$fflush(fd)`, `$fflush(mcd)`, `$fflush()` | scrive nel file ogni valore ancora in **buffer**; senza argomenti agisce su tutti i file aperti | prima di un `$stop`, per vedere il log aggiornato |
| `errno = $ferror(fd, str);` | scrive in `str` (almeno **640 bit**) una descrizione dell'ultimo errore di I/O e ne restituisce il codice; **0** se l'ultima operazione è andata bene, e `str` viene svuotata | `if ($ferror(fd, msg)) $display("%s", msg);` |

> 🎯 Esame: fd e mcd; tipi di apertura; come si scrive in più file insieme; `$fscanf` e il suo valore di ritorno; leggere un file fino alla fine con `$feof`.

## Perché importa

Con i file un testbench può applicare **migliaia di vettori di test** preparati da un altro programma, per esempio dal modello comportamentale in C o MATLAB della Lez002 ([[livelli-di-astrazione]]), e salvare le uscite per confrontarle.

## Connessioni

- [[system-task-verilog]]: `$fdisplay` e simili sono le versioni su file delle task di stampa.
- [[controllo-di-flusso-verilog]]: i cicli `while` per leggere i file.
- [[array-e-memorie-verilog]]: `$readmemb` e `$readmemh` caricano una memoria intera da file.
- [[tipi-di-dato-verilog]]: le stringhe nei `reg`.

## Fonti

- [[verilog-parte-3]]
- [[Lez007_Verilog03.pdf#page=42]] – [[Lez007_Verilog03.pdf#page=61]]

_Aggiornato: 2026-10-08 — creazione da ingest Lez007_Verilog03.pdf_
