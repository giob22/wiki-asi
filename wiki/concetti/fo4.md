---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-switch-level", "capacita-di-carico"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=18", "Lez004-Richiami CMOS.pdf#page=19"]
---

# FO4

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=18]]

Il **FO4** è il ritardo di un invertitore che ha come fan-out **4 invertitori identici**. Si usa come stima sintetica dei ritardi di una tecnologia.

Il carico visto dal driver è:
$$C_L = 4\,C_{go}$$
con $C_{go}$ = capacità d'ingresso di ogni invertitore.

![[lez004-cmos-p18-fo4.png]]
*Figura di p.18: un invertitore che pilota quattro invertitori uguali.*

## Spiegazione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=19]]

Con i dati dell'esempio ($R_N$ = 7.1 kΩ, $C_{go}$ = 0.36 fF):
$$C_L = 4 \times 0.36\ \text{fF} = 1.44\ \text{fF},\qquad FO4 = t_p \simeq 0.69 \times 7.1\ \text{k}\Omega \times 1.44\ \text{fF} \simeq 7.1\ \text{ps}$$

- **Il FO4 non dipende da $W_o$.** Allargando tutti i dispositivi $R_N$ diminuisce, ma $C_L$ aumenta dello stesso fattore: il ritardo resta uguale. **È un parametro caratteristico della tecnologia.**
- Nelle tecnologie attuali il ritardo di una porta è **molto ridotto**: una decina di ps.

> 🎯 Esame: definizione del FO4; perché non dipende da $W_o$.

## Connessioni

- [[ritardo-switch-level]], [[electrical-effort]] ($t_{p0}$ e FO4 nella Lez005)

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
