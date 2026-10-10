---
tipo: concetto
importanza_esame: alta
prerequisiti: ["invertitore-cmos", "alpha-power-law"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=4", "Lez004-Richiami CMOS.pdf#page=7", "Lez004-Richiami CMOS.pdf#page=21"]
---

# Ritardo di propagazione

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=4]]

- Si definisce un **livello di riferimento** $(V_{OH}+V_{OL})/2$, cioè **$V_{DD}/2$** in CMOS.
- Il ritardo di propagazione va dall'istante in cui **l'ingresso** attraversa il riferimento all'istante in cui **l'uscita** raggiunge lo stesso livello.
- Una porta ha ritardi diversi per le due commutazioni dell'uscita, quindi si definiscono $t_{pLH}$ (uscita 0 → 1) e $t_{pHL}$ (uscita 1 → 0), e:
$$t_p = \frac{t_{pLH} + t_{pHL}}{2}$$

![[lez004-cmos-p4-ritardo-definizioni.png]]
*Figura di p.4: le definizioni di $t_{pHL}$ e $t_{pLH}$ sulle forme d'onda.*

## Formule

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=5]] – [[Lez004-Richiami CMOS.pdf#page=7]]

- Uscita 0 → 1: la capacità si **carica attraverso il PMOS**; l'NMOS è interdetto.
- Uscita 1 → 0: la capacità si **scarica attraverso l'NMOS**; il PMOS è interdetto.

Si stima il ritardo supponendo che il MOS in conduzione resti **in saturazione**. Trascurando il termine $(1+\lambda V_{SD})$, la corrente è **costante**:
$$I_P = B_P\,(V_{DD} - |V_{TP}|)^{\alpha_P} = \text{cost.}$$

Dalla legge del condensatore $i = C\,dv/dt$, con corrente costante e $\Delta V = V_{DD}/2$:

> 🧮 Formula chiave:
> $$t_{pLH} \simeq C\,\frac{V_{DD}/2}{B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}},\qquad t_{pHL} \simeq C\,\frac{V_{DD}/2}{B_N\,(V_{DD}-V_{TN})^{\alpha_N}}$$

![[lez004-cmos-p5-carica-scarica.png]]
*Figura di p.5: carica attraverso il PMOS e scarica attraverso l'NMOS.*

## Spiegazione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=21]]

Le stime analitiche hanno un limite. In un esempio a due stadi la simulazione mostra il **secondo stadio più lento** del primo, al contrario del calcolo. Il secondo stadio è pilotato da un ingresso **non ideale**, con tempi di salita e discesa non trascurabili, e questo **aumenta sensibilmente il ritardo**. Si vedrà più avanti come i tool tengono conto di questo effetto ([[tempi-di-salita-e-discesa]]).

![[lez004-cmos-p21-simulazione-due-stadi.png]]
*Figura di p.21: simulazione dei due stadi.*

> 🎯 Esame: definizione di $t_p$; stima a corrente costante; perché gli ingressi lenti aumentano il ritardo.

## Connessioni

- [[modello-switch-level]], [[tempi-di-salita-e-discesa]], [[alpha-power-law]]

## Fonti

- [[richiami-logiche-cmos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
