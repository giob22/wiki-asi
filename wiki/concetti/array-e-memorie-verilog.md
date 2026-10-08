---
tipo: concetto
importanza_esame: media
prerequisiti: ["tipi-di-dato-verilog"]
fonti_pdf: ["Lez007_Verilog03.pdf#page=62", "Lez007_Verilog03.pdf#page=66"]
---

# Array e memorie in Verilog

## Definizione

> 📄 Fonte: [[Lez007_Verilog03.pdf#page=62]], [[Lez007_Verilog03.pdf#page=63]]

Gli **array** raggruppano elementi in oggetti multidimensionali. L'intervallo di ogni dimensione si scrive **dopo** il nome, con indici costanti interi.

| Dichiarazione | Significato |
|---|---|
| `reg x [1:10];` | 10 elementi da 1 bit |
| `wire [0:7] y[5:0];` | 6 elementi da 8 bit |
| `reg [31:0] x [127:0];` | 128 elementi da 32 bit |

Si assegna **un elemento alla volta**, con un indice per ogni dimensione. Non si possono assegnare né usare dimensioni intere o parti di dimensione:
```verilog
reg [7:0] myArray [1:10][1:128];
myArray[1][64] = 8'd10;     // lecito
myArray[1][33:34] = 0;      // illegale
```

## Spiegazione

### Memorie
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=64]], [[Lez007_Verilog03.pdf#page=65]]

- Un array **monodimensionale di `reg`** è una **memoria**: modella ROM, RAM e register file. Ogni elemento è una **parola**.
- **`$readmemb`** (valori binari) e **`$readmemh`** (valori esadecimali) caricano la memoria da un file di testo. Il file contiene commenti, spazi e valori, con x, z e `_` ammessi.
```verilog
$readmemh("file_name", memory_name, start_addr, finish_addr);
```
- Il primo valore va in `start_addr`, i successivi a seguire, fino a `finish_addr`. I due indirizzi sono opzionali: se mancano, si riempie dall'inizio finché ci sono valori o spazio.
- Nel file, **`@hh…h`** (esadecimale) fissa l'indirizzo dei valori successivi.
- **NOTA della slide:** le **ROM** si sintetizzano, e la descrizione in **«stile decoder»** con `case` è riconosciuta meglio ([[controllo-di-flusso-verilog]]). Le **RAM** di solito **non** si sintetizzano da RTL.

### Esempio
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=66]]

Il file contiene `01 02 03`, poi `@07` seguito da `07 08 09 0a 0b 0c`, poi `@10` seguito da `10 11 12 13 14`.
```verilog
reg [7:0] myMem [1:128];
$readmemh("myfile.txt", myMem, 3, 16);
```
Risultato:
- 01, 02, 03 → indirizzi **3, 4, 5**;
- @07 → **7…12** (0a = 10, 0b = 11, 0c = 12);
- @10, cioè **16** → il valore 0x10 = 16 va all'indirizzo 16;
- 11…14 sono oltre `finish_addr` e vengono ignorati;
- tutti gli altri indirizzi restano **x**.

![[figura-verilog3-readmemh.svg]]
*🧩 Figura mia: la memoria dagli indirizzi 1 a 21 dopo il `$readmemh`.*

> 🎯 Esame: dichiarare e usare gli array; memoria; ROM sintetizzabile e RAM no; ricostruire una memoria dopo `$readmemh`.

## Connessioni

- [[tipi-di-dato-verilog]], [[file-in-verilog]], [[floorplanning]] (le RAM sono macroblocchi)

## Fonti

- [[verilog-parte-3]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
