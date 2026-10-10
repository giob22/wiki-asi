---
tipo: concetto
importanza_esame: alta
prerequisiti: ["transistore-mos", "alpha-power-law"]
fonti_pdf: ["Lez003-MOS.pdf#page=29", "Lez003-MOS.pdf#page=32"]
---

# PMOS

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=29]], [[Lez003-MOS.pdf#page=30]]

- Source e drain sono di **tipo P** dentro un **substrato N**.
- Il body si collega al **potenziale più alto** (l'alimentazione positiva), così le giunzioni sono in inversa.
- Il dispositivo conduce quando $V_{GS} < -V_{TP}$ ($V_{TP}$ inteso come modulo). La corrente va **dal source verso il drain**.

![[lez003-mos-p29-pmos-struttura.png]]
*Figura di p.29: struttura del PMOS.*

![[lez003-mos-p30-pmos-simboli.png]]
*Figura di p.30: simboli del PMOS. Nel corso si usano quelli semplificati.*

## Formule

> 📄 Fonte: [[Lez003-MOS.pdf#page=31]], [[Lez003-MOS.pdf#page=32]]

Si usano le stesse equazioni dell'NMOS, con queste sostituzioni:
- $V_{SG}$ al posto di $V_{GS}$;
- $V_{SD}$ al posto di $V_{DS}$;
- $|V_{TP}|$ al posto di $V_T$.

La corrente $i_D$ è positiva quando **esce dal drain**.

> 🧮 Formula chiave:
> $$
> I_D = \begin{cases}
> 0 & V_{SG} < |V_{TP}|\\[3pt]
> I_{sat} = B_p\,(V_{SG}-|V_{TP}|)^{\alpha_p}\,(1+\lambda_pV_{SD}) & V_{SG} > |V_{TP}|;\ V_{SD} > V_{SD,satp}\\[3pt]
> I_{sat}\left[2\dfrac{V_{SD}}{V_{SD,satp}} - \left(\dfrac{V_{SD}}{V_{SD,satp}}\right)^2\right] & V_{SG} > |V_{TP}|;\ V_{SD} < V_{SD,satp}
> \end{cases}
> $$
> $$V_{SD,satp} = D_p\,(V_{SG}-|V_{TP}|)^{\alpha_p/2}$$

> ⚠️ A p.32 la condizione di triodo è scritta $V_{SG} < |V_{TP}|$: quella corretta è $V_{SG} > |V_{TP}|$.

![[lez003-mos-p31-pmos-convenzioni.png]]
*Figura di p.31: tensioni e verso della corrente del PMOS.*

> 🎯 Esame: struttura e body del PMOS; le sostituzioni per usare le equazioni dell'NMOS.

## Connessioni

- [[transistore-mos]], [[alpha-power-law]], [[invertitore-cmos]]

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta_
