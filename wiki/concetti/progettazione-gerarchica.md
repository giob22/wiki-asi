---
tipo: concetto
importanza_esame: media
prerequisiti: ["livelli-di-astrazione"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=18", "Lez002-TecnicheDiProgetto.pdf#page=19"]
---

# Progettazione gerarchica

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=18]]

A **ogni livello di astrazione** si usa la progettazione gerarchica: ogni elemento del progetto si **divide ricorsivamente** in elementi più semplici, fino ad arrivare a elementi **«atomici»** di ridotta complessità.

## Spiegazione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=19]]

Esempio a livello RTL:
1. il microcontrollore contiene un'**ALU**;
2. l'ALU è divisa in **3 sottoblocchi**: un blocco aritmetico (*Aritm*), un blocco booleano (*bool*) e un multiplexer (*mode*) che sceglie fra le due uscite;
3. il blocco aritmetico si divide in un **moltiplicatore**, un **addizionatore** e un **ulteriore blocco combinatorio** (*b_op*, che prepara il secondo operando), più un multiplexer (*m*).

![[lez002-progetto-p19-progettazione-gerarchica.png]]
*Figura di p.19: microcontrollore → ALU → blocco aritmetico.*

💡 Il blocco *Aritm* è lo stesso esempio usato per spiegare il modulo Verilog ([[modulo-verilog]], [[Lez007_Verilog01.pdf#page=12]]): in Verilog la gerarchia si scrive con le istanze di moduli.

> 🎯 Esame: cos'è la progettazione gerarchica, con un esempio.

## Connessioni

- [[livelli-di-astrazione]], [[system-on-chip-e-ip]], [[module-items-verilog]]

## Fonti

- [[tecniche-di-progetto-vlsi]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
