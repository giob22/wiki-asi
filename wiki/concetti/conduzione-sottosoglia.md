---
tipo: concetto
importanza_esame: alta
prerequisiti: ["correnti-di-leakage", "dibl"]
fonti_pdf: ["Lez003-MOS.pdf#page=39", "Lez003-MOS.pdf#page=42"]
---

# Conduzione sottosoglia e corrente di OFF

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=39]]

In **debole inversione** (sotto soglia) la corrente del MOS vale:

> 🧮 Formula chiave:
> $$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_T}{nV_{th}}}\left(1-e^{\frac{-V_{DS}}{V_{th}}}\right)$$

- $V_T$: tensione di soglia;
- $V_{th} = kT/q$: **tensione termica**, 26 mV a temperatura ambiente;
- $n$: costante fra **1 e 2**;
- $I_{D0}$: corrente con $V_{GS} = V_T$ e $V_{DS} \gg V_{th}$.

## Formule

> 📄 Fonte: [[Lez003-MOS.pdf#page=40]], [[Lez003-MOS.pdf#page=42]]

Considerando il **DIBL** e l'**effetto body**, con $V_T = V_{TO} - \eta V_{DS} + k_\gamma V_{SB}$:
$$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}\left(1-e^{\frac{-V_{DS}}{V_{th}}}\right)$$

Se $V_{DS}$ supera un centinaio di mV, il termine in parentesi è circa 1:

> 🧮 Formula chiave:
> $$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}$$

La corrente a **$V_{GS} = 0$** si chiama **corrente di OFF**:

> 🧮 Formula chiave:
> $$I_{OFF} \approx I_{D0}\,e^{\frac{-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}$$

## Spiegazione

> 📄 Fonte: [[Lez003-MOS.pdf#page=41]], [[Lez003-MOS.pdf#page=42]]

- In scala semi-logaritmica si vede che **sotto soglia la corrente cresce esponenzialmente** con $V_{GS}$.
- La **subthreshold slope** $S$ è l'aumento di $V_{GS}$ che serve per moltiplicare $I_D$ per 10 ([[subthreshold-slope]]).
- **La $I_{OFF}$ provoca una dissipazione di potenza statica non trascurabile.**

![[lez003-mos-p41-sottosoglia-semilog.png]]
*Figura di p.41: $I_D$ in funzione di $V_{GS}$ in scala semi-logaritmica.*

![[lez003-mos-p42-ioff-inverter.png]]
*Figura di p.42: la corrente di OFF, che scorre anche con il MOS spento.*

> 🎯 Esame: la formula della corrente sottosoglia; $I_{OFF}$ e potenza statica; effetto di DIBL ed effetto body.

## Connessioni

- [[subthreshold-slope]], [[correnti-di-leakage]], [[dibl]], [[dipendenza-dalla-temperatura]]

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
