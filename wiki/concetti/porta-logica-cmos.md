---
tipo: concetto
importanza_esame: alta
prerequisiti: ["transistore-mos", "pmos"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=2"]
---

# Porta logica CMOS

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=2]]

Una porta CMOS contiene due reti:
- una **rete di pull-up** di **PMOS**, che si attiva quando l'uscita deve andare a **1**;
- una **rete di pull-down** di **NMOS**, che si attiva quando l'uscita deve andare a **0**.

**Per ogni combinazione degli ingressi conduce una e una sola delle due reti**, offrendo un cammino verso l'alimentazione o verso massa; l'altra è interdetta. Questo garantisce che:
- l'uscita sia **$V_{DD}$ oppure 0**;
- la **potenza statica sia minima**.

**Ogni ingresso pilota sia la rete di pull-up sia quella di pull-down.**

![[lez004-cmos-p2-porta-cmos-pun-pdn.png]]
*Figura di p.2: la porta CMOS con rete di pull-up (PMOS) e rete di pull-down (NMOS).*

> 🎯 Esame: struttura della porta CMOS e perché conduce una sola rete alla volta.

## Connessioni

- [[invertitore-cmos]], [[porte-cmos-complesse]]

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
