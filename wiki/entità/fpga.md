---
tipo: entità
categoria: dispositivo
---

# FPGA (Field-Programmable Gate Array)

## Cos'è

> 📄 Fonte: [[Lez001-introduzione.pdf#page=41]], [[Lez001-introduzione.pdf#page=42]]

Una FPGA è un **circuito già realizzato**, il cui funzionamento si **personalizza programmando** i **blocchi logici** e le **interconnessioni** fra i blocchi.
- Esistono famiglie con **milioni di porte equivalenti**, a **centinaia di MHz**.
- Contengono anche microprocessori, memorie e blocchi aritmetici dedicati.

| Programmazione | Come | Esempi |
|---|---|---|
| **Riprogrammabile** (la maggior parte) | celle di memoria, caricate in fase di programmazione | Xilinx, Intel (ex Altera) |
| **Non volatile** | tecnologia flash: conserva la programmazione senza alimentazione | Microsemi |
| **Programmabile una volta** | antifusibili | — |

![[lez001-intro-p41-fpga-virtex.png]]
*Figura di p.41: die della Xilinx Virtex-II Pro, con logica programmabile, memorie, moltiplicatori, un PowerPC e gli I/O.*

## Pregi e difetti

> 📄 Fonte: [[Lez001-introduzione.pdf#page=43]]

**Pregi:**
- prodotte su larga scala, quindi i **costi fissi** pesano pochissimo;
- CAD gratuiti o economici.

**Difetti:**
- **area usata in modo inefficiente:** servono i dispositivi che rendono programmabili celle e interconnessioni, e parte delle risorse resta inutilizzata;
- **velocità limitata:** le interconnessioni programmabili introducono un ritardo molto significativo;
- **potenza** elevata, per lo stesso motivo.

Si usano quindi quando il **volume è limitato** e/o non servono prestazioni particolarmente elevate.

## Link ai concetti correlati

- [[tecniche-di-implementazione]], [[structured-asic]], [[costi-dei-circuiti-integrati]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
