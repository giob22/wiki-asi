---
tipo: concetto
importanza_esame: media
prerequisiti: ["ritardo-di-propagazione"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=21", "Lez004-Richiami CMOS.pdf#page=22"]
---

# Tempi di salita e di discesa

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=22]]

- **Tempo di discesa $t_{FALL}$:** il tempo che il segnale impiega a passare dal **90 %** al **10 %** del valore massimo.
- **Tempo di salita $t_{RISE}$:** il tempo per passare dal **10 %** al **90 %**.

![[lez004-cmos-p22-tempi-salita-discesa.png]]
*Figura di p.22: $t_{FALL}$ e $t_{RISE}$ fra il 10 % e il 90 % di $V_{DD}$.*

## Spiegazione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=21]]

Un ingresso con tempi di salita e discesa non trascurabili **aumenta sensibilmente il ritardo** della porta rispetto alla stima analitica, che suppone un ingresso ideale. I tool di analisi dei ritardi ne tengono conto ([[celle-standard]]: il termine in $T$ della tabella NAND3).

> 🎯 Esame: definizioni; effetto di un ingresso lento sul ritardo.

## Connessioni

- [[ritardo-di-propagazione]], [[celle-standard]]

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
