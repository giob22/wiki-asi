---
tipo: entità
categoria: architettura
---

# ASIC e approccio full-custom

## Cos'è un ASIC

> 📄 Fonte: [[Lez001-introduzione.pdf#page=45]]

Con **volumi elevati**, o quando servono le **massime prestazioni** o la **massima efficienza energetica**, si progettano circuiti integrati per la specifica applicazione: gli **ASIC** (*Application-Specific Integrated Circuit*). Sono circuiti **custom**, «fatti su misura».

Un ASIC progettato per **più clienti**, che lo includono nei loro prodotti, si chiama **ASSP** (*Application-Specific Standard Product*).

## Full-custom

> 📄 Fonte: [[Lez001-introduzione.pdf#page=54]], [[Lez001-introduzione.pdf#page=55]]

Gli ASIC si dividono in **full-custom** e **cell-based** ([[celle-standard]]).

Nel full-custom:
- le **parti più critiche** si progettano **a mano a livello layout**, agendo sulla geometria delle maschere;
- il progettista ha il **massimo grado di libertà**, e può ottimizzare al massimo compattezza, velocità e potenza;
- il prezzo è un **elevato tempo di progetto**.

Si usa solo con **volumi elevatissimi** e necessità di **ottimizzazione estrema**: circuiti aritmetici dei microprocessori ad alte prestazioni, memorie. Anche i circuiti **analogici** e a **radiofrequenza** sono full-custom.

![[lez001-intro-p55-intel-4004-custom.png]]
*Figura di p.55: «The Custom Approach», l'Intel 4004 ([[intel-4004]]).*

## Link ai concetti correlati

- [[tecniche-di-implementazione]], [[celle-standard]], [[system-on-chip-e-ip]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
