---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-mos-primo-ordine"]
fonti_pdf: ["Lez003-MOS.pdf#page=13", "Lez003-MOS.pdf#page=14", "Lez003-MOS.pdf#page=19"]
---

# Degradazione della mobilità

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=13]], [[Lez003-MOS.pdf#page=14]]

In conduzione la corrente del MOS dipende dal fattore
$$K = C'_{ox}\,\frac{W}{L}\,\mu$$

$\mu$ è la **mobilità**: lega la velocità media $v$ dei portatori (elettroni nell'NMOS, lacune nel PMOS) al campo elettrico fra drain e source:
$$|v| = \mu\cdot E, \qquad E \approx \frac{V_{DS}}{L}$$

**$\mu$ non è costante.** Due fenomeni la riducono rispetto al modello del primo ordine:
1. $\mu$ diminuisce al crescere di **$V_{DS}$** → [[saturazione-della-velocita]];
2. $\mu$ diminuisce al crescere di **$V_{GS}$** → qui sotto.

## Spiegazione

> 📄 Fonte: [[Lez003-MOS.pdf#page=19]]

**Secondo fenomeno.** Aumentando $V_{GS}$ cresce il campo che **attrae i portatori verso l'interfaccia** fra canale e ossido. Questo ostacola il loro moto da source a drain e ne riduce la velocità media.

Conseguenze:
- la corrente cresce **meno** con $V_{GS}$ di quanto preveda il modello semplificato;
- in saturazione $I_D$ dipende in modo **quasi lineare** da $V_{GS}$, non quadratico.

> 🎯 Esame: cos'è la mobilità; i due fenomeni che la riducono e il loro effetto sulle caratteristiche.

## Connessioni

- [[saturazione-della-velocita]], [[effetti-di-canale-corto]], [[alpha-power-law]], [[strained-silicon]], [[dipendenza-dalla-temperatura]]

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
