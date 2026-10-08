---
tipo: concetto
importanza_esame: media
prerequisiti: ["tipi-di-dato-verilog", "controllo-di-flusso-verilog"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=62", "Lez007_Verilog03.pdf#page=63", "Lez007_Verilog03.pdf#page=64", "Lez007_Verilog03.pdf#page=65", "Lez007_Verilog03.pdf#page=66", "Lez007_Verilog01.pdf#page=36"]
---

# Array e memorie in Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=62]]

Gli **array** raggruppano elementi dello stesso tipo in oggetti **multidimensionali**: è l'«array range» annunciato nella parte 1 ([[tipi-di-dato-verilog]], [[Lez007_Verilog01.pdf#page=36]]).
- Ogni dimensione è rappresentata da un **intervallo di indirizzi**.
- Gli intervalli si scrivono **dopo** il nome dell'identificatore.
- Gli indici nella dichiarazione devono essere **espressioni intere costanti**, positive, negative o zero.

| Dichiarazione | Note | Esempio d'uso (🧩) |
|---|---|---|
| `reg x [1:10];` | array di **10** elementi, ognuno un `reg` da **1 bit** | `x[3] = 1'b1;` |
| `wire [0:7] y[5:0];` | array di **6** elementi, ognuno un `wire` da **8 bit** | `assign y[0] = 8'hFF;` |
| `reg [31:0] x [127:0];` | array di **128** elementi, ognuno un `reg` da **32 bit** | totale 128 × 32 = 4096 bit |

🧩 **Come si legge:** l'intervallo **prima** del nome è la larghezza di ogni elemento (vector range); quello **dopo** il nome è il numero di elementi (array range).

## Formule

### Assegnare gli elementi
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=63]]

- **Si può assegnare un valore a un singolo elemento** con un solo assegnamento, ma **non** a dimensioni complete o parziali dell'array.
- Dimensioni complete o parziali **non** si possono usare nemmeno come valore in un'espressione.
- Per assegnare un elemento serve **un indice per ogni dimensione**, e l'indice può essere un'espressione.

```verilog
reg [7:0] myArray [1:10][1:128];   // array bidimensionale: 10 × 128 elementi da 8 bit

myArray[1][64] = 8'd10;    // un solo elemento: lecito
myArray[1][33:34] = 0;     // ILLEGALE: assegnamento a una parte di una dimensione
```

🧩 Per riempire più elementi si usa un ciclo:
```verilog
integer i;
for (i = 1; i <= 128; i = i + 1)
  myArray[1][i] = 8'd0;    // un elemento alla volta
```
Dimensione totale (🧩): 10 × 128 = 1280 elementi × 8 bit = 10240 bit.

## Spiegazione

### Le memorie
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=64]]

- Un array **monodimensionale** di `reg` si chiama anche **memoria**.
- Le memorie servono a modellare **ROM** (memorie di sola lettura), **RAM** (memorie ad accesso casuale) e **register file**.
- Ogni `reg` dell'array è un **elemento** o **parola** (*word*), indirizzato da un **solo indice**.
- Due task caricano il contenuto di una memoria da un file: **`$readmemb`** (valori binari) e **`$readmemh`** (valori esadecimali).
- I file letti sono di **testo** e possono contenere solo:
  - commenti;
  - spazi;
  - valori binari o esadecimali, in cui sono ammessi **x** e **z**, e `_` come separatore di cifre.

> **NOTA della slide:**
> - Le **ROM** si possono **sintetizzare** da un file RTL. La descrizione in **«stile decoder»**, basata sul `case`, è però **riconosciuta meglio** dal programma di sintesi, perché il contenuto della ROM non può cambiare.
> - Una **RAM** di solito **non** si può sintetizzare da una descrizione RTL.

🧩 **Perché.**
- Una ROM in stile decoder è una **funzione combinatoria** fissa, indirizzo → dato, come il decoder di p.10 ([[controllo-di-flusso-verilog]]). È la nota a mano «non è una memoria».
- Una RAM vera è un blocco costruito apposta, con celle SRAM ([[latch-sram]]) e circuiti di lettura. Nel flusso di progetto si inserisce come **macro/IP**, non come celle standard ([[floorplanning]], [[system-on-chip-e-ip]]).

**ROM in stile decoder** (🧩, lo schema di p.10):
```verilog
always @ (addr)
  case (addr)
    2'd0:    dato <= 8'h3C;
    2'd1:    dato <= 8'hA5;
    2'd2:    dato <= 8'h0F;
    default  dato <= 8'h00;   // ogni indirizzo ha il suo dato: tabella costante
  endcase
```

### $readmemb e $readmemh
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=65]]

```verilog
$readmemb ( "file_name" , memory_name , start_addr , finish_addr ) ;
$readmemh ( "file_name" , memory_name , start_addr , finish_addr ) ;
```
- Il **primo valore** letto dal file va nella posizione **start_addr** della memoria `memory_name`.
- I valori successivi riempiono gli elementi seguenti, **fino alla parola finish_addr**.
- start_addr e finish_addr sono **opzionali**. Se mancano, il primo valore va nella **prima** posizione della memoria e si legge **tutto** il file, finché la memoria è piena o il file finisce.
- Il file può contenere una stringa che fissa l'**indirizzo di partenza** dei valori successivi: **`@hh..h`**, con un numero qualsiasi di cifre esadecimali.

### L'esempio di p.66
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=66]]

File `myfile.txt`:
```
//first address unspecified
/* the address will be defined by
the readmem "start address" argument */
01
02
03
@07 //address of the next word is 7
07 08 09 0a 0b 0c
@10 //address 16
10 11 12 13 14
```
Testbench:
```verilog
module memreadTB;
reg [7:0] myMem [1:128];
integer i;
initial
begin
  //open file
  $readmemh("myfile.txt", myMem, 3, 16);
  for (i=1; i<22; i = i + 1)
    $display("address: %d, value: %d", i, myMem[i]);
  $finish;
end
endmodule
```
Risultato (indirizzo: valore): 1: x · 2: x · 3: 1 · 4: 2 · 5: 3 · 6: x · 7: 7 · 8: 8 · 9: 9 · 10: 10 · 11: 11 · 12: 12 · 13: x · 14: x · 15: x · 16: 16 · 17–21: x.

#### Derivazione — perché ogni valore finisce lì
> 🧩 Passaggi miei, ricostruiti dal file e dagli argomenti (3, 16)

1. Il file non dà un indirizzo iniziale, quindi si parte da **start_addr = 3**: 01, 02, 03 → indirizzi **3, 4, 5**.
2. `@07`: si salta all'indirizzo **7**. 07, 08, 09, 0a, 0b, 0c → indirizzi **7…12**. In decimale 0a = 10, 0b = 11, 0c = 12.
3. `@10`: **10 esadecimale = 16**. Il valore 10 (esadecimale) va all'indirizzo **16**, e in decimale vale 16.
4. 11, 12, 13, 14 andrebbero agli indirizzi 17…20, **oltre finish_addr = 16**: non vengono scritti.
5. Gli indirizzi mai scritti (1, 2, 6, 13–15, 17–21) restano **x**, il valore iniziale di un `reg`.

![[figura-verilog3-readmemh.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_verilog3.py`): la memoria dagli indirizzi 1 a 21. Colori per gruppo di valori: 01–03 dal start_addr, i valori dopo @07, il valore dopo @10. In grigio gli indirizzi rimasti x; segnati start_addr = 3 e finish_addr = 16.*

> 🎯 Esame: dichiarazione e uso degli array (un elemento alla volta); cos'è una memoria in Verilog; perché la ROM «stile decoder» si sintetizza bene e la RAM no; ricostruire il contenuto della memoria dopo un `$readmemh`.

## Perché importa

Nei testbench le memorie caricate da file contengono vettori di test o il contenuto di una ROM. Nel circuito la ROM diventa logica combinatoria, mentre le RAM sono macroblocchi a parte del floorplan ([[floorplanning]]).

## Connessioni

- [[tipi-di-dato-verilog]]: l'array range della dichiarazione.
- [[controllo-di-flusso-verilog]]: il decoder e la ROM in stile case.
- [[file-in-verilog]]: le altre funzioni di lettura dei file.
- [[funzioni-di-sistema-verilog]]: `$clog2` per i bit d'indirizzo.
- [[latch-sram]]: la cella di una RAM vera.

## Fonti

- [[verilog-parte-3]]
- [[Lez007_Verilog03.pdf#page=62]] – [[Lez007_Verilog03.pdf#page=66]]

_Aggiornato: 2026-10-08 — creazione da ingest Lez007_Verilog03.pdf_
