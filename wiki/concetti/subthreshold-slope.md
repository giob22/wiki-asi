---
tipo: concetto
importanza_esame: alta
prerequisiti: ["conduzione-sottosoglia"]
fonti_pdf: ["Lez003-MOS.pdf#page=43", "Lez003-MOS.pdf#page=46"]
---

# Subthreshold slope e rapporto $I_{D0}/I_{OFF}$

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=43]]

La **subthreshold slope** $S$ è l'**aumento di $V_{GS}$** che serve per **moltiplicare per 10** la corrente sottosoglia.

## Formule

> 📄 Fonte: [[Lez003-MOS.pdf#page=43]], [[Lez003-MOS.pdf#page=44]]

Come la ricava la slide: si prende $I'_D$ a $V_{GS} = V^*$ e $I''_D$ a $V_{GS} = V^* + S$. Per definizione $I''_D/I'_D = e^{S/(nV_{th})} = 10$, quindi:

> 🧮 Formula chiave:
> $$S = nV_{th}\ln(10) \approx 60\,n\ \text{mV}\quad\text{(a temperatura ambiente)}$$

In un processo CMOS standard $n \approx 1.7$, quindi **$S \approx 100$ mV**.

Sostituendo $nV_{th} = S/\ln(10)$ nella corrente sottosoglia si passa alla base 10:

> 🧮 Formula chiave:
> $$I_D \approx I_{D0}\,10^{\frac{V_{GS}-V_T}{S}},\qquad I_{OFF} = I_{D0}\,10^{\frac{-V_T}{S}},\qquad \frac{I_{D0}}{I_{OFF}} = 10^{\frac{V_T}{S}}$$

![[lez003-mos-p43-subthreshold-slope.png]]
*Figura di p.43: la pendenza sottosoglia nel grafico semi-logaritmico.*

## Spiegazione

> 📄 Fonte: [[Lez003-MOS.pdf#page=45]], [[Lez003-MOS.pdf#page=46]]

- $I_{D0}/I_{OFF}$ stima il rapporto fra la corrente in **conduzione** e quella in **interdizione**. Deve essere **il più grande possibile**, perché il MOS approssimi bene un interruttore.
- **Esempio** della slide, con $V_{T0}$ = 250 mV:
  - $S$ = 100 mV dà $I_{D0}/I_{OFF} = 10^{2.5} \approx 330$ (il valore esatto è 316);
  - $S$ = 70 mV dà $I_{D0}/I_{OFF} = 10^{3.57} \approx 3700$.
- **Ridurre $S$ è molto importante** per limitare il leakage a parità di corrente in conduzione.

![[lez003-mos-p45-id0-ioff.png]]
*Figura di p.45: $I_{D0}$ e $I_{OFF}$ nel grafico semi-logaritmico.*

> 🎯 Esame: definizione di $S$; $S = nV_{th}\ln 10 \approx 100$ mV; $I_{D0}/I_{OFF} = 10^{V_T/S}$ con l'esempio.

## Connessioni

- [[conduzione-sottosoglia]], [[rapporto-id0-ioff]], [[utb-soi]] e [[finfet]] (riducono $S$)

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
