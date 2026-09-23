---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-mos-primo-ordine", "effetti-di-canale-corto"]
fonti_pdf: ["Lez003-MOS.pdf#page=22", "Lez003-MOS.pdf#page=23"]
---

# Drain Induced Barrier Lowering (DIBL)

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=22]]

Nei dispositivi a canale corto **la tensione tra Drain e Source altera la tensione di soglia**, che **decresce al crescere di $V_{DS}$**. Il fenomeno si chiama **Drain Induced Barrier Lowering (DIBL)**: abbassamento della barriera indotto dal drain.

## Formule

> 🧮 Formula chiave ([[Lez003-MOS.pdf#page=22]]):
> $$V_T \approx V_{TO} - \eta\,V_{DS}$$

- $V_{TO}$: soglia per $V_{DS}\to0$ (e $V_{SB}=0$) [V];
- $\eta$: coefficiente di DIBL, adimensionale (V/V), positivo. Il suo valore **non** è dato nelle slide;
- modello **lineare** approssimato.

Combinato con l'effetto di substrato ([[modello-mos-primo-ordine]], [[Lez003-MOS.pdf#page=7]]) dà la soglia usata nella [[conduzione-sottosoglia]] ([[Lez003-MOS.pdf#page=40]]):
$$V_T \approx V_{TO} - \eta V_{DS} + k_\gamma V_{SB}$$

![[lez003-mos-p22-dibl-vt-vds.png]]
*Figura di [[Lez003-MOS.pdf#page=22]]: $V_T$ in funzione di $V_{DS}$, una retta leggermente decrescente.*

## Derivazioni

### Derivazione — Effetto del DIBL sulla corrente di saturazione
> 🧩 Derivazione mia: rende quantitativa l'affermazione qualitativa di [[Lez003-MOS.pdf#page=22]].

Si parte dal pinch-off del level 1, $I_{sat} = \tfrac12K(V_{GS}-V_T)^2$, con $V_T = V_{TO}-\eta V_{DS}$:
$$
\begin{aligned}
I_{sat}(V_{DS}) &= \tfrac12K\,(V_{GS}-V_{TO}+\eta V_{DS})^2 && \text{sostituisco } V_T\\
\frac{\partial I_{sat}}{\partial V_{DS}} &= K\,\eta\,(V_{GS}-V_{TO}+\eta V_{DS}) > 0 && \text{derivo}
\end{aligned}
$$
La derivata è positiva: in "saturazione" la corrente **cresce** con $V_{DS}$, invece di restare costante come nel modello del primo ordine. Per $\eta V_{DS}\ll V_{GS}-V_{TO}$ la crescita è circa lineare in $V_{DS}$. È ciò che l'[[alpha-power-law]] cattura con il fattore $(1+\lambda V_{DS})$ ([[Lez003-MOS.pdf#page=26]]).
**Ipotesi:** DIBL lineare; nessun altro effetto dipendente da $V_{DS}$ in saturazione.

## Spiegazione

> 📄 Fonte: [[Lez003-MOS.pdf#page=22]], [[Lez003-MOS.pdf#page=23]]

- **Conseguenza principale:** a causa del DIBL, **in "saturazione" la corrente di drain è tutt'altro che costante**: cresce all'aumentare di $V_{DS}$ per la riduzione della soglia ([[Lez003-MOS.pdf#page=22]]).

![[lez003-mos-p23-dibl-id-vds.png]]
*Figura di [[Lez003-MOS.pdf#page=23]]: caratteristiche del dispositivo $L$ = 45 nm, $W$ = 450 nm ($V_{GS}$ = 1.0, 0.9, 0.8 V etichettate). Il segmento rosso sulla curva $V_{GS}$ = 0.8 V (tratto orizzontale + tratto verticale) evidenzia la pendenza: **«La $I_D$ aumenta sensibilmente al crescere di $V_{DS}$, a causa della riduzione della tensione di soglia dovuta al DIBL»**.*

![[grafico-alpha-power-id-vds.svg]]
*🧩 Grafico mio dall'[[alpha-power-law]] con i parametri di [[Lez003-MOS.pdf#page=27]]. La curva tratteggiata è $V_{GS}$ = 1.0 V con $\lambda = 0$, cioè senza la correzione per il DIBL: dopo $V_{DS,sat}$ sarebbe piatta a 352 µA. Con $\lambda = 0.76$ V⁻¹ la stessa curva sale fino a 619 µA a $V_{DS}$ = 1 V, un aumento del 76 % ($1+\lambda\cdot1$ V = 1.76).*

- **Perché nel canale corto:** 🧩 intuizione mia. La soglia è la tensione di gate che serve a "abbassare la barriera" tra source e canale. In un canale lungo la controlla solo il gate. Quando source e drain sono vicini, anche il campo del drain arriva alla zona del source e aiuta ad abbassare la barriera, quindi serve meno $V_{GS}$ e la soglia effettiva cala. Più corto il canale, più forte l'effetto.
- **Effetto sul leakage:** poiché $V_T$ scende con $V_{DS}$, e con $V_{DS}$ alto (tipicamente $V_{DD}$ sul MOS spento), anche la corrente sottosoglia e la $I_{OFF}$ aumentano **esponenzialmente** ([[conduzione-sottosoglia]], [[Lez003-MOS.pdf#page=40]], [[Lez003-MOS.pdf#page=42]]).

> 🎯 Esame: definire il DIBL, scrivere $V_T\approx V_{TO}-\eta V_{DS}$, spiegarne i due effetti: $I_D$ crescente in saturazione, e $I_{OFF}$ maggiore.

## Perché importa

È la causa principale della pendenza delle caratteristiche in saturazione, cioè della bassa resistenza di uscita. Entra nel modello di corrente ($\lambda$) e nel modello di leakage (termine $+\eta V_{DS}$ all'esponente).

## Connessioni

- [[effetti-di-canale-corto]]: terzo fenomeno della lista di [[Lez003-MOS.pdf#page=12]].
- [[alpha-power-law]]: termine correttivo $(1+\lambda V_{DS})$ «dovuto principalmente al DIBL».
- [[conduzione-sottosoglia]]: $+\eta V_{DS}$ nell'esponente.
- [[modello-mos-primo-ordine]]: effetto di substrato, l'altra dipendenza lineare della soglia.

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=22]], [[Lez003-MOS.pdf#page=23]], [[Lez003-MOS.pdf#page=26]], [[Lez003-MOS.pdf#page=40]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
