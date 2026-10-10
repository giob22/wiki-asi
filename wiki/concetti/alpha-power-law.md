---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-mos-primo-ordine", "effetti-di-canale-corto"]
fonti_pdf: ["Lez003-MOS.pdf#page=24", "Lez003-MOS.pdf#page=28"]
---

# Modello α-power law

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=24]]

È un **modello empirico** che tratta in modo semplice gli effetti di canale corto. Si costruisce in tre passi.

## Formule

### 1. Il primo ordine riscritto
> 📄 Fonte: [[Lez003-MOS.pdf#page=24]]

Il modello del primo ordine si può riscrivere così, con risultati identici:
$$
I_D = \begin{cases}
0 & V_{GS} < V_T\\[3pt]
I_{sat} = \tfrac{K}{2}(V_{GS}-V_T)^2 & V_{DS} > V_{DS,sat}\\[3pt]
I_{sat}\left[2\dfrac{V_{DS}}{V_{DS,sat}} - \left(\dfrac{V_{DS}}{V_{DS,sat}}\right)^2\right] & V_{DS} < V_{DS,sat}
\end{cases}
\qquad V_{DS,sat} = V_{GS}-V_T
$$

### 2. La generalizzazione
> 📄 Fonte: [[Lez003-MOS.pdf#page=25]]

Si sostituisce:
- $I_{sat} = B\,(V_{GS}-V_T)^{\alpha}$;
- $V_{DS,sat} = D\,(V_{GS}-V_T)^{\alpha/2}$.

$B$, $\alpha$, $D$ (oltre a $V_T$) sono **parametri del modello**:
- con $\alpha = 2$, $B = K/2$, $D = 1$ si ritrova il **primo ordine**;
- con $\alpha = 1$ il comportamento è quello della **velocità saturata**: $I_{sat}$ dipende **linearmente** da $V_{GS}-V_T$.

### 3. Le equazioni finali
> 📄 Fonte: [[Lez003-MOS.pdf#page=26]]

In generale **$1 \le \alpha \le 2$**, con **$\alpha \to 1$ quando $L$ diminuisce**. Si aggiunge il termine $(1+\lambda V_{DS})$, che descrive la crescita della corrente in saturazione, dovuta soprattutto al **DIBL**.

> 🧮 Formula chiave:
> $$
> I_D = \begin{cases}
> 0 & V_{GS} < V_T\\[3pt]
> I_{sat} = B\,(V_{GS}-V_T)^{\alpha}\,(1+\lambda V_{DS}) & V_{GS} > V_T;\ V_{DS} > V_{DS,sat}\\[3pt]
> I_{sat}\left[2\dfrac{V_{DS}}{V_{DS,sat}} - \left(\dfrac{V_{DS}}{V_{DS,sat}}\right)^2\right] & V_{GS} > V_T;\ V_{DS} < V_{DS,sat}
> \end{cases}
> \qquad V_{DS,sat} = D\,(V_{GS}-V_T)^{\alpha/2}
> $$

## Spiegazione

### Fit sul dispositivo da 45 nm
> 📄 Fonte: [[Lez003-MOS.pdf#page=27]]

Con $L$ = 45 nm e $W$ = 450 nm i parametri sono: $V_T$ = 0.36 V, $\alpha$ = 1.16, $B$ = 5.9E-4, $D$ = 0.50, $\lambda$ = 0.76.

![[lez003-mos-p27-alpha-power-fit.png]]
*Figura di p.27: il modello (linee) sovrapposto al dispositivo (asterischi).*

### $B$ è proporzionale a $W$
> 📄 Fonte: [[Lez003-MOS.pdf#page=28]]

La corrente di saturazione è proporzionale a $B$, quindi $B$ è proporzionale a $W/L$. Poiché $L$ è la minima e uguale per tutti, **$B$ è proporzionale alla larghezza $W$** del dispositivo.

> 🎯 Esame: le equazioni; significato di $B$, $\alpha$, $D$, $\lambda$; casi $\alpha = 2$ e $\alpha = 1$; $B \propto W$.

## Connessioni

- [[modello-mos-primo-ordine]], [[saturazione-della-velocita]], [[dibl]], [[pmos]], [[modello-switch-level]] (la resistenza equivalente si ricava da questo modello)

## Fonti

- [[caratteristiche-modelli-mos]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
