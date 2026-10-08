---
tipo: concetto
importanza_esame: media
prerequisiti: ["verilog", "progettazione-gerarchica"]
fonti_pdf: ["Lez007_Verilog01.pdf#page=5", "Lez007_Verilog01.pdf#page=9"]
---

# Struttura di un progetto Verilog: file, container, gerarchia

## Definizione

> 📄 Fonte: [[Lez007_Verilog01.pdf#page=5]] – [[Lez007_Verilog01.pdf#page=7]]

- Un progetto è fatto di **più file**, anche misti Verilog/SystemVerilog, **collegati** con **direttive di compilazione** o **script**.
- Si tengono **separate** le strutture **sintetizzabili** (per la sintesi) da quelle **non sintetizzabili** (per la simulazione).
- Ogni file è una lista di **container**, ognuno preceduto da eventuali direttive (che iniziano con `` ` ``, ASCII 96):

| Container | Linguaggio | Sintetizzabile? |
|---|---|---|
| `module` | Verilog | può esserlo |
| `program` | SystemVerilog | no |
| `interface` | SystemVerilog | di solito sì |

✍️ Appunti di p.5: due tipi di file (sintesi; simulazione/verifica/testing); per collegarli gli script danno «un'organizzazione migliore» delle direttive.

## Spiegazione

### Progettazione gerarchica
> 📄 Fonte: [[Lez007_Verilog01.pdf#page=8]], [[Lez007_Verilog01.pdf#page=9]]

- La gerarchia serve a **progettare e verificare** più facilmente ([[progettazione-gerarchica]]).
- È **indipendente dai file**: un modulo ne contiene un altro **istanziandolo** ([[module-items-verilog]]).
- **Top-level del circuito:** tutto ciò che contiene dev'essere sintetizzabile. **Top-level della simulazione:** il **testbench**, che contiene il circuito e lo pilota.
- Regole: container sintetizzabili e non in **file distinti**; **niente inclusioni annidate** (è il testbench o lo script a includere **tutti** i file); definire sempre il top-level; un testbench per ogni modulo da verificare.

![[lez007-verilog-p8-progettazione-gerarchica.png]]
*Figura di p.8: module 1 è il testbench (top-level della simulazione), module 2 è il top-level del circuito, che contiene module 3 e 4.*

> ⚠️ ✍️ L'appunto di p.8 dice «5 tipi di container ⇒ noi utilizzeremo solo il Module». Le slide ne nominano **3**. Probabilmente il «5» viene dai **5 tipi di module item** di p.40. Nel corso si usa solo `module`.

**Inclusioni annidate**, esempio (🧩): se `myModule.v` contiene `` `include "b_op.v" `` e anche il testbench include `b_op.v`, il modulo `b_op` viene compilato due volte, e il compilatore dà errore. Va incluso tutto **una sola volta**, nel testbench:
```verilog
// tb_myModule.sv
`include "b_op.v"
`include "myModule.v"
module tb_myModule; ... endmodule
```

> 🎯 Esame: file e container; gerarchia indipendente dai file; top-level del circuito e testbench.

## Perché importa

È la [[progettazione-gerarchica]] della Lez002 scritta in codice.

## Connessioni

- [[modulo-verilog]], [[module-items-verilog]], [[direttive-di-compilazione-verilog]]

## Fonti

- [[verilog-parte-1]]

_Aggiornato: 2026-10-08 — riscritta in forma compatta_
