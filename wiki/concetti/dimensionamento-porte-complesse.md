---
tipo: concetto
importanza_esame: alta
prerequisiti: ["porte-cmos-complesse", "dimensionamento-dei-dispositivi"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=25", "Lez004-Richiami CMOS.pdf#page=28"]
---

# Dimensionamento delle porte CMOS complesse

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=25]]

Si vuole una porta con una **resistenza equivalente $R$** data, uguale a quella dell'invertitore di riferimento. Si guarda il **caso peggiore**: in ogni rete, il cammino conduttivo con **più dispositivi in serie** deve avere resistenza $R$.

## Spiegazione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=25]] – [[Lez004-Richiami CMOS.pdf#page=28]]

Esempio: $Y = \overline{A + B + CD}$.

**Pull-down:**
- il cammino con più MOS in serie passa per i MOS comandati da **C e D**, quindi ognuno ha **$R/2$**, così la serie dà $R$;
- gli NMOS di **A e B** hanno resistenza **$R$**.

**Pull-up:**
- ci sono due cammini con **tre PMOS in serie**, A-B-C e A-B-D;
- ogni PMOS ha **$R/3$**.

**Dalle resistenze alle larghezze:** $R$ è inversamente proporzionale a $W$, e un PMOS deve essere circa **il doppio** di un NMOS per avere la stessa resistenza.

| MOS | Resistenza | $W$ (gate 1x) |
|---|---|---|
| NMOS A, B | $R$ | $W_o$ |
| NMOS C, D | $R/2$ | $2W_o$ |
| PMOS A, B, C, D | $R/3$ | $6W_o$ |

Le versioni **2x** e **4x** si ottengono moltiplicando tutte le $W$ per 2 e per 4.

![[lez004-cmos-p27-dimensionamento-w.png]]
*Figura di p.27: le resistenze e le larghezze della gate 1x.*

![[lez004-cmos-p28-gate-1x-2x-4x.png]]
*Figura di p.28: gate 1x, 2x e 4x.*

> 🎯 Esame: dimensionare una porta complessa sul cammino peggiore.

## Connessioni

- [[porte-cmos-complesse]], [[sintesi-dimensionamento-porte-cmos]], [[logical-effort]]

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
