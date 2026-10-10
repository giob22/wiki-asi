---
tipo: entità
categoria: architettura
---

# Structured ASIC (ASIC semicustom)

## Cos'è

> 📄 Fonte: [[Lez001-introduzione.pdf#page=59]], [[Lez001-introduzione.pdf#page=60]]

- **Il problema:** a parità di tecnologia un ASIC è più veloce di una FPGA, occupa meno area e consuma meno. Si stima **un ordine di grandezza** in area e potenza. Però costa di più in **costi non ricorrenti** e **tempi di prototipazione**.
- **L'idea:** coniugare i vantaggi di FPGA e ASIC partendo da **master wafer**, lotti di wafer in cui sono stati fatti solo **alcuni dei passi di processo**.

Come funziona:
- I master wafer sono **tutti uguali** e prodotti su larga scala. Contengono **celle primitive** (porte, memorie, blocchi aritmetici) **non collegate fra loro**: uno schema regolare e prefabbricato, il ***logic fabric***.
- Il chip si **personalizza** con pochi passi tecnologici aggiuntivi, che realizzano le **interconnessioni metalliche** fra le celle.
- Si usano **pochi livelli di metal** e le relative via, quindi è molto più semplice che fabbricare un ASIC da zero.
- I master esistono in **dimensioni diverse**, fino a milioni di gate equivalenti.

🧩 In pratica il chip esiste già, con le celle già piazzate: il progetto sceglie quali celle usare e disegna solo i fili che le collegano.

## Come si usa nel corso

È la via di mezzo fra FPGA e ASIC cell-based ([[tecniche-di-implementazione]]). Ha costi non ricorrenti ridotti e un prototipo in 6–9 mesi, ma prestazioni inferiori agli standard cell ([[Lez001-introduzione.pdf#page=63]]).

## Link ai concetti correlati

- [[fpga]], [[celle-standard]], [[costi-dei-circuiti-integrati]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
