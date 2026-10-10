---
tipo: concetto
importanza_esame: alta
prerequisiti: ["transistore-mos"]
fonti_pdf: ["Lez003-MOS.pdf#page=7", "Lez003-MOS.pdf#page=8"]
---

# Modello semplificato del MOS (primo ordine, *level 1*)

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=7]]

Il modello del primo ordine descrive la corrente di drain di un **NMOS** con **tre regioni di funzionamento**: interdizione, triodo e pinch-off. Vale per dispositivi a **canale lungo** ($L > 1$ µm, [[Lez003-MOS.pdf#page=9]]).

## Formule

> 📄 Fonte: [[Lez003-MOS.pdf#page=7]]

> 🧮 Formula chiave:
> $$
> I_D = \begin{cases}
> 0 & V_{GS} < V_T \quad \text{(interdizione)}\\[4pt]
> K_n\left[(V_{GS}-V_T)\,V_{DS} - \tfrac12 V_{DS}^2\right] & V_{GS} > V_T;\ V_{DS} < V_{GS}-V_T \quad \text{(triodo)}\\[4pt]
> \tfrac12 K_n (V_{GS}-V_T)^2 & V_{GS} > V_T;\ V_{DS} > V_{GS}-V_T \quad \text{(pinch-off)}
> \end{cases}
> $$
> $$K_n = K'_n\,\frac{W}{L}, \qquad K'_n = \mu_n C'_{ox} = \mu_n\,\frac{\varepsilon_{ox}}{t_{ox}}$$

- $K_n$: fattore di corrente (A/V²);
- $\mu_n$: mobilità degli elettroni;
- $C'_{ox}$: capacità di gate per unità di area.

**Effetto di substrato:** la soglia **cresce con $V_{SB}$**. La dipendenza reale è più complessa, ma si approssima come lineare:
$$V_T \approx V_{TO} + k_\gamma\,V_{SB}$$

## Spiegazione

> 📄 Fonte: [[Lez003-MOS.pdf#page=8]]

Le caratteristiche del modello semplificato mostrano tre cose:
1. **netta separazione** fra triodo e pinch-off;
2. in pinch-off $I_D$ cresce **quadraticamente** con $V_{GS}$;
3. corrente **trascurabile** in interdizione.

Nei dispositivi a canale corto nessuna delle tre è vera ([[effetti-di-canale-corto]]).

![[lez003-mos-p8-level1-caratteristiche.png]]
*Figura di p.8: caratteristiche $I_D$–$V_{DS}$ del level 1. La curva tratteggiata $V_{DS} = V_{GS}-V_T$ separa triodo e saturazione; i livelli crescono con il quadrato di $V_{GS}-V_T$.*

> 🎯 Esame: le tre regioni con le condizioni; effetto body; cosa prevede il modello e perché non vale per i dispositivi attuali.

## Connessioni

- [[transistore-mos]], [[effetti-di-canale-corto]], [[alpha-power-law]] (lo contiene come caso particolare), [[pmos]]

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
