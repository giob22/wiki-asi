---
tipo: entità
categoria: architettura
---

# ASIC e approccio full-custom

## Cos'è un ASIC

> 📄 Fonte: [[Lez001-introduzione.pdf#page=44]], [[Lez001-introduzione.pdf#page=45]]

Quando i **volumi di produzione sono elevati**, o servono le **massime prestazioni** o la **massima efficienza energetica**, si sviluppano circuiti integrati progettati per la specifica applicazione: gli **ASIC** (*Application-Specific Integrated Circuit*). Un ASIC è un circuito **«fatto su misura»**, quindi un circuito **custom**.
- Se un ASIC è progettato per essere usato da **più clienti** che lo includono nei loro prodotti, si parla di **ASSP** (*Application-Specific Standard Product*).
- Gli ASIC si dividono in **full-custom** e **cell-based** ([[Lez001-introduzione.pdf#page=53]], [[Lez001-introduzione.pdf#page=54]]).

## L'approccio full-custom

> 📄 Fonte: [[Lez001-introduzione.pdf#page=54]]

- Le **parti più critiche** del sistema si progettano **manualmente a livello layout**, agendo cioè sulla **geometria delle singole maschere** per ottimizzare i singoli dispositivi e le loro interconnessioni ([[fabbricazione-cmos]]).
- Il progettista ha il **massimo grado di libertà**, con la possibilità di ottimizzare al meglio le prestazioni: **compattezza, velocità e potenza dissipata**.
- **Il prezzo da pagare è un elevato tempo di progetto.**
- Si usa solo con **volumi di produzione elevatissimi** e **necessità di ottimizzazione estrema**: per esempio i **circuiti aritmetici dei microprocessori** ad alte prestazioni e le **memorie**.
- Anche i **circuiti analogici** e a **radiofrequenza** si realizzano full-custom.

![[lez001-intro-p55-intel-4004-custom.png]]
*Figura di [[Lez001-introduzione.pdf#page=55]]: «The Custom Approach»: il die dell'Intel 4004, con layout interamente disegnato a mano ([[intel-4004]]).*

🧩 Collegamento con il corso: le tecniche delle Lez004–Lez006 (dimensionamento dei transistori, logical effort, celle carry/sum ottimizzate, latch e registri a livello transistore) sono proprio gli strumenti del progetto full-custom e della progettazione delle celle di libreria ([[dimensionamento-porte-complesse]], [[logical-effort]], [[full-adder]], [[latch-sram]]).

> 🧩 **Esempio concreto** ([[esempio-guidato-dal-codice-al-chip]]).
> - **Full-custom:** il riporto del full-adder si disegna come una sola porta complessa, 5 NMOS ($2W_o$) e 5 PMOS ($4W_o$) più l'invertitore, scegliendo la posizione e la dimensione di ogni rettangolo ([[Lez004-Richiami CMOS.pdf#page=32]]).
> - **Cell-based:** lo stesso riporto si otterrebbe collegando celle già pronte, per esempio 3 NAND2 + 1 NAND3, cioè 18 MOS invece di 12.

## Confronto con il cell-based

| | Full-custom | Cell-based |
|---|---|---|
| Elemento atomico | rettangolo del layout | cella di libreria ([[celle-standard]]) |
| Libertà di progetto | massima | limitata alle celle disponibili |
| Prestazioni | massime | molto buone |
| Tempo di progetto | molto elevato | molto più breve (CAD automatici) |
| Uso | parti critiche, memorie, analogico/RF | tecnica digitale prevalente |

## Link ai concetti correlati

- [[tecniche-di-implementazione]], [[celle-standard]], [[system-on-chip-e-ip]], [[intel-4004]], [[livelli-di-astrazione]]

## Fonti

- [[introduzione-al-corso]]
- [[Lez001-introduzione.pdf#page=44]], [[Lez001-introduzione.pdf#page=45]], [[Lez001-introduzione.pdf#page=53]], [[Lez001-introduzione.pdf#page=54]], [[Lez001-introduzione.pdf#page=55]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001-introduzione.pdf_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
