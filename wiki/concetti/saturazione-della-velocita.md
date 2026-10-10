---
tipo: concetto
importanza_esame: alta
prerequisiti: ["degradazione-della-mobilita"]
fonti_pdf: ["Lez003-MOS.pdf#page=15", "Lez003-MOS.pdf#page=18"]
---

# Saturazione della velocità

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=15]], [[Lez003-MOS.pdf#page=16]]

È il primo fenomeno di degradazione della mobilità: $\mu$ **diminuisce al crescere di $V_{DS}$**. Quando il campo $E$ cresce, la relazione lineare $|v| = \mu E$ smette di valere: la velocità dei portatori **tende a saturare**.

![[lez003-mos-p16-velocita-vs-campo.png]]
*Figura di p.16: velocità in funzione del campo. Zona lineare, poi saturazione a $v = v_{sat}$.*

## Formule

> 📄 Fonte: [[Lez003-MOS.pdf#page=17]]

Modello molto semplificato: la velocità è proporzionale al campo fino a un **campo critico $E_c$**, poi resta costante.

> 🧮 Formula chiave:
> $$v = \begin{cases}\mu E & E < E_c\\ v_{sat} & E \ge E_c\end{cases}$$

![[lez003-mos-p17-velocita-spezzata.png]]
*Figura di p.17: il modello a spezzata.*

## Spiegazione

> 📄 Fonte: [[Lez003-MOS.pdf#page=18]]

- Poiché $E \approx V_{DS}/L$, il campo critico si raggiunge quando $V_{DS}$ arriva a un valore **$V_{sat}$**.
- Per $V_{DS} < V_{sat}$ la corrente in triodo è **la stessa** del modello semplificato.
- Per $V_{DS} > V_{sat}$ il campo supera quello critico: la velocità satura, e con essa la corrente.
- **$V_{sat}$ è tanto più piccola quanto più $L$ è piccola.**

**Risultato:** $I_D$ satura **prima** di quanto preveda il modello semplificato, cioè a $V_{DS} = V_{sat}$ invece che a $V_{DS} = V_{GS}-V_T$.

> 🎯 Esame: modello a spezzata; $V_{sat}$ e sua dipendenza da $L$; perché la corrente satura prima.

## Connessioni

- [[degradazione-della-mobilita]], [[effetti-di-canale-corto]], [[alpha-power-law]] ($\alpha = 1$ = velocità saturata)

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
