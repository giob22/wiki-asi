---
tipo: concetto
importanza_esame: media
prerequisiti: ["livelli-di-astrazione"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=18", "Lez002-TecnicheDiProgetto.pdf#page=19"]
---

# Progettazione gerarchica

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=18]]

A **ogni livello di astrazione** si usano tecniche di **progettazione gerarchica**: **ogni elemento del progetto viene ricorsivamente suddiviso in elementi più semplici**, fino ad arrivare a elementi **«atomici»** di ridotta complessità.

## Spiegazione

### Esempio a livello RTL
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=19]]

1. Il **microcontrollore** ([[livelli-di-astrazione]]) contiene un'**unità logico-aritmetica (ALU)**.
2. L'ALU è **divisa in 3 sottoblocchi**: un blocco **aritmetico** (*Aritm*), un blocco **booleano** (*bool*) e un **multiplexer** comandato da *mode* che sceglie fra le due uscite (Z dall'aritmetico, W dal booleano).
3. Il blocco aritmetico è a sua volta decomposto in un **moltiplicatore** (A·B → T), un **addizionatore** (A + B1 + c → S) e un **ulteriore blocco combinatorio** (*b_op*, che prepara il secondo operando B1 con i comandi *zero* e *invert*), più un multiplexer comandato da *m* che sceglie fra prodotto e somma.

![[lez002-progetto-p19-progettazione-gerarchica.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=19]]: a sinistra il microcontrollore con l'ALU (arancione); una freccia porta allo schema dell'ALU (blocchi Aritm e bool, ingressi A e B a 16 bit, comandi zero, invert, c, m, f0–f3, mux comandato da mode); una seconda freccia porta all'interno di Aritm (moltiplicatore, sommatore, blocco b_op, mux comandato da m).*

🧩 **A cosa serve:**
- **dividere la complessità**: ogni blocco si progetta e si verifica separatamente;
- **riuso**: un blocco (per esempio il sommatore) si usa in più punti, e può essere una IP ([[system-on-chip-e-ip]]);
- **gli elementi atomici** sono, a livello gate, le celle della libreria ([[celle-standard]]); a livello transistor, i singoli MOS.

Nel corso la stessa idea compare in piccolo: l'addizionatore ripple-carry è una cascata di full-adder, ogni full-adder è fatto di una cella carry e una cella sum, ogni cella è una porta complessa di transistori ([[addizionatore-ripple-carry]], [[full-adder]]).

> 🧩 **Esempio concreto** ([[esempio-guidato-dal-codice-al-chip]]). L'albero è ALU → sommatore → full-adder → riporto → transistori. Il riporto registrato è una foglia: si progetta e si verifica da solo, con i suoi 8 vettori di test, e poi si istanzia tante volte quanti sono i bit del sommatore.

> 💡 Connessione con la Lez007: il blocco **Aritm** di questa pagina è l'esempio usato per spiegare il modulo Verilog ([[Lez007_Verilog01.pdf#page=12]]). In Verilog diventa `module myModule`: il sotto-blocco `b_op` si definisce come modulo in un altro file e si usa come **istanza**. La gerarchia si scrive con le istanze, indipendentemente da come sono divisi i file ([[modulo-verilog]], [[module-items-verilog]], [[struttura-progetto-verilog]]).

> 🎯 Esame: cos'è la progettazione gerarchica e un esempio.

## Connessioni

- [[livelli-di-astrazione]], [[system-on-chip-e-ip]], [[full-adder]]

## Fonti

- [[tecniche-di-progetto-vlsi]]
- [[Lez002-TecnicheDiProgetto.pdf#page=18]], [[Lez002-TecnicheDiProgetto.pdf#page=19]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez002-TecnicheDiProgetto.pdf_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
_Aggiornato: 2026-10-06 — collegamenti alla Lez007 (Verilog)_
