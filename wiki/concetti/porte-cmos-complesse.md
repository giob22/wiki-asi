---
tipo: concetto
importanza_esame: alta
prerequisiti: ["porta-logica-cmos"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=23", "Lez004-Richiami CMOS.pdf#page=24"]
---

# Porte CMOS complesse

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=23]]

In CMOS si realizzano in modo efficace porte che calcolano funzioni **AND-OR-INVERT** (AOI) oppure **OR-AND-INVERT** (OAI). Lo schema si ottiene **per ispezione della funzione logica**:

| | Operatore AND | Operatore OR |
|---|---|---|
| **Pull-down** (NMOS) | **serie** di due sottoreti | **parallelo** di due sottoreti |
| **Pull-up** (PMOS) | **parallelo** di due sottoreti | **serie** di due sottoreti |

Si procede iterativamente fino a blocchi comandati da **un solo segnale**, che diventano un singolo NMOS (o PMOS).

## Spiegazione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=24]]

Esempio: $Y = \overline{A + BCD}$.
- **Pull-down:** NMOS A **in parallelo** alla serie B–C–D.
- **Pull-up:** PMOS A **in serie** al parallelo B ‖ C ‖ D.

![[lez004-cmos-p24-porta-complessa-esempio.png]]
*Figura di p.24: costruzione della porta complessa.*

> 🎯 Esame: le regole serie/parallelo per pull-down e pull-up; ricavare lo schema da una funzione.

## Connessioni

- [[dimensionamento-porte-complesse]], [[full-adder]], [[sintesi-dimensionamento-porte-cmos]]

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
