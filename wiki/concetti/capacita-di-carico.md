---
tipo: concetto
importanza_esame: alta
prerequisiti: ["transistore-mos"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=13"]
---

# Capacità di carico

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=13]]

La capacità di carico di una porta (il **driver**) si divide in due parti:
- **$C_W$**: la capacità delle **interconnessioni** che partono dal driver. Dipende dalla lunghezza dei collegamenti, dai livelli di metal usati, ecc.;
- **$C_G$**: la capacità delle **porte pilotate** dal driver (il fan-out).

## Formule

> 🧮 Formula chiave:
> $$C_G = \sum_i W_i L_i C'_{ox}$$

La somma si estende a **tutti i MOS pilotati** dal driver.

![[lez004-cmos-p13-capacita-carico.png]]
*Figura di p.13: il driver con il carico dei fili $C_W$ e delle porte pilotate $C_G$.*

> 🎯 Esame: le due componenti del carico e la formula di $C_G$.

## Connessioni

- [[modello-switch-level]], [[wireload-model]] (stima di $C_W$ in sintesi), [[electrical-effort]]

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
