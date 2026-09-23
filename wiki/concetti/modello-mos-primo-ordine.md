---
tipo: concetto
importanza_esame: alta
prerequisiti: ["transistore-mos"]
fonti_pdf: ["Lez003-MOS.pdf#page=7", "Lez003-MOS.pdf#page=8"]
---

# Modello semplificato del MOS (primo ordine, *level 1*)

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=7]]

Il **modello del primo ordine** (detto *level 1*, dal nome del livello di modello nei simulatori SPICE) descrive la corrente di drain $I_D$ di un **MOS a canale N** in funzione di $V_{GS}$ e $V_{DS}$ con tre **regioni di funzionamento**: **interdizione**, **triodo** e **pinch-off** (saturazione). Vale per dispositivi **a canale lungo**, con $L > 1\,\mu\text{m}$ ([[Lez003-MOS.pdf#page=9]]).

## Formule

> 🧮 Formula chiave — modello level 1 ([[Lez003-MOS.pdf#page=7]]):
> $$
> I_D = \begin{cases}
> 0 & V_{GS} < V_T \quad \text{(interdizione)}\\[4pt]
> K_n\left[(V_{GS}-V_T)\,V_{DS} - \tfrac12 V_{DS}^2\right] & V_{GS} > V_T;\ V_{DS} < V_{GS}-V_T \quad \text{(triodo)}\\[4pt]
> \tfrac12 K_n (V_{GS}-V_T)^2 & V_{GS} > V_T;\ V_{DS} > V_{GS}-V_T \quad \text{(pinch-off)}
> \end{cases}
> $$
> $$K_n = K'_n\,\frac{W}{L}, \qquad K'_n = \mu_n C'_{ox} = \mu_n\,\frac{\varepsilon_{ox}}{t_{ox}}$$

| Simbolo | Significato | Unità |
|---|---|---|
| $I_D$ | corrente di drain | A |
| $V_{GS}, V_{DS}$ | tensioni gate-source e drain-source | V |
| $V_T$ | tensione di soglia | V |
| $K_n$ | fattore di corrente (o di guadagno) del dispositivo | A/V² |
| $K'_n$ | parametro di transconduttanza di processo: dipende solo dalla tecnologia | A/V² |
| $\mu_n$ | mobilità degli elettroni ([[degradazione-della-mobilita]]) | m²/(V·s) |
| $C'_{ox}$ | capacità di gate per unità di area ([[transistore-mos]]) | F/m² |
| $W/L$ | rapporto d'aspetto | adimensionale |

> 📌 La stessa grandezza compare in [[Lez003-MOS.pdf#page=13]] come $K = C'_{ox}\,(W/L)\,\mu$: è la stessa formula con i fattori in un altro ordine.

### Effetto di substrato (body effect)

> 📄 Fonte: [[Lez003-MOS.pdf#page=7]]

La soglia **dipende dalla tensione tra source e substrato** e **cresce all'aumentare di $V_{SB}$**: è l'**effetto di substrato**. La dipendenza effettiva è più complessa, ma si modella in modo approssimato come lineare:
$$V_T \approx V_{TO} + k_\gamma\,V_{SB}$$
- $V_{TO}$ è la soglia con $V_{SB} = 0$ [V];
- $k_\gamma$ è un coefficiente adimensionale (V/V).

Nella [[conduzione-sottosoglia]] questa dipendenza ricompare insieme al [[dibl]] ([[Lez003-MOS.pdf#page=40]]).

## Derivazioni

### Derivazione — Il confine triodo/pinch-off è $V_{DS} = V_{GS}-V_T$ e le due espressioni si raccordano
**Fonte:** [[Lez003-MOS.pdf#page=7]] (regioni date senza giustificazione)
**Si parte da:** l'espressione di triodo, con $V_{ov} \triangleq V_{GS}-V_T$ (tensione di *overdrive*, notazione mia)

$$
\begin{aligned}
I_D^{tri}(V_{DS}) &= K_n\left[V_{ov}V_{DS} - \tfrac12V_{DS}^2\right] && \text{triodo} \\
\frac{\partial I_D^{tri}}{\partial V_{DS}} &= K_n\,(V_{ov} - V_{DS}) && \text{derivo rispetto a } V_{DS}\\
&= 0 \iff V_{DS} = V_{ov} && \text{massimo della parabola} \\
I_D^{tri}(V_{ov}) &= K_n\left[V_{ov}^2 - \tfrac12V_{ov}^2\right] = \tfrac12K_nV_{ov}^2 && \text{sostituisco } V_{DS}=V_{ov}
\end{aligned}
$$

**Risultato:** in $V_{DS} = V_{GS}-V_T$ la parabola di triodo raggiunge il **massimo**, e il valore del massimo è **esattamente** la corrente di pinch-off $\tfrac12K_n(V_{GS}-V_T)^2$. Oltre quel punto il modello "congela" la corrente al valore massimo. Così $I_D$ è continua e ha derivata continua.
**Luogo dei punti di confine:** sostituendo $V_{ov} = V_{DS}$ si ottiene $I_D = \tfrac12K_nV_{DS}^2$, una parabola nel piano $(V_{DS}, I_D)$. È la curva «$V_{DS} = V_{GS}-V_T$» disegnata in [[Lez003-MOS.pdf#page=8]].
**Ipotesi:** modello del primo ordine, cioè nessuna dipendenza di $I_D$ da $V_{DS}$ in pinch-off.

### Derivazione — Stima di $V_T$ e $K_n$ dalla figura di p.8
> 🧩 Derivazione mia: serve solo a generare il grafico qui sotto con gli stessi numeri della slide. I valori sono **letti a occhio** dalla figura, quindi approssimati.

Correnti di pinch-off lette in [[Lez003-MOS.pdf#page=8]]: $\approx 5.4\cdot10^{-4}$ A ($V_{GS} = 2.5$ V), $3.2\cdot10^{-4}$ A (2.0 V), $1.55\cdot10^{-4}$ A (1.5 V), $0.45\cdot10^{-4}$ A (1.0 V).
$$
\begin{aligned}
\frac{I_D(2.5)}{I_D(1.5)} &= \left(\frac{2.5-V_T}{1.5-V_T}\right)^2 \approx \frac{5.4}{1.55} = 3.48 && \text{pinch-off quadratico}\\
\frac{2.5-V_T}{1.5-V_T} &\approx \sqrt{3.48} = 1.866 && \\
V_T &\approx \frac{1.866\cdot1.5-2.5}{1.866-1} = \frac{0.299}{0.866} \approx 0.35\ \text{V} && \text{risolvo in } V_T\\
K_n &= \frac{2\,I_D(2.5)}{(2.5-V_T)^2} \approx \frac{2\cdot5.4\cdot10^{-4}}{2.15^2} \approx 2.34\cdot10^{-4}\ \text{A/V}^2 && \text{inverto il pinch-off}
\end{aligned}
$$
**Verifica sulle altre curve:** $\tfrac12K_n(V_{GS}-V_T)^2$ dà 49 µA (1.0 V), 155 µA (1.5 V), 319 µA (2.0 V), 541 µA (2.5 V), contro circa 45, 155, 320, 540 µA letti in figura ✓.

## Spiegazione

![[lez003-mos-p8-level1-caratteristiche.png]]
*Figura di [[Lez003-MOS.pdf#page=8]]: caratteristiche $I_D$–$V_{DS}$ del modello level 1 per $V_{GS}$ = 1.0, 1.5, 2.0, 2.5 V ($I_D$ fino a $6\cdot10^{-4}$ A, $V_{DS}$ fino a 2.5 V). La curva tratteggiata $V_{DS} = V_{GS}-V_T$ separa la zona **Resistive** (triodo, a sinistra) dalla zona **Saturation** (a destra). La parentesi «Quadratic Relationship» indica che i livelli di saturazione crescono con il quadrato di $V_{GS}-V_T$: le curve si allontanano sempre di più salendo.*

![[grafico-level1-id-vds.svg]]
*🧩 Grafico mio, dalle formule di [[Lez003-MOS.pdf#page=7]] con $V_T\approx0.35$ V e $K_n\approx234$ µA/V² stimati dalla figura di p.8. La zona ombreggiata è il **pinch-off**. I punti arancioni stanno sulla parabola di confine $I_D = \tfrac12K_nV_{DS}^2$ e segnano, per ciascuna curva, il massimo della parabola di triodo, da cui la corrente prosegue piatta. A passi uguali di $V_{GS}$ (0.5 V) corrispondono salti di corrente sempre più grandi (≈105, 164, 222 µA): è la dipendenza quadratica.*

Cosa evidenziano le caratteristiche del modello semplificato ([[Lez003-MOS.pdf#page=8]]):
1. **netta separazione tra triodo e pinch-off**: la corrente diventa esattamente costante appena $V_{DS}$ supera $V_{GS}-V_T$;
2. **in pinch-off $I_D$ cresce quadraticamente con $V_{GS}$**;
3. **corrente trascurabile in interdizione** (nel modello è esattamente zero).

Nei dispositivi reali a canale corto **nessuna** delle tre proprietà regge. La saturazione arriva prima e non è piatta ([[saturazione-della-velocita]], [[dibl]]), la dipendenza da $V_{GS}$ è quasi lineare ([[degradazione-della-mobilita]]), la corrente in interdizione non è nulla ([[conduzione-sottosoglia]]). Vedi [[effetti-di-canale-corto]].

**Triodo come resistore.** Per $V_{DS}\ll V_{GS}-V_T$ il termine $\tfrac12V_{DS}^2$ è trascurabile e $I_D\approx K_n(V_{GS}-V_T)V_{DS}$: il MOS si comporta come una resistenza $R_{on} = 1/[K_n(V_{GS}-V_T)]$ comandata da $V_{GS}$ (🧩 derivazione mia, primo ordine in $V_{DS}$). Da qui l'etichetta «Resistive» della figura.

> 🎯 Esame: scrivere le tre regioni con le condizioni; far vedere che le due espressioni si raccordano in $V_{DS} = V_{GS}-V_T$; elencare cosa il modello prevede e perché non vale per i dispositivi attuali.

## Perché importa

È il riferimento con cui si confronta tutto il resto della lezione. L'[[alpha-power-law]] è costruita **riscrivendo** questo modello ([[Lez003-MOS.pdf#page=24]]) e poi generalizzandolo. Il modello del primo ordine è il suo caso particolare con $\alpha = 2$, $B = K/2$, $D = 1$.

## Connessioni

- [[transistore-mos]]: significato di $W$, $L$, $C'_{ox}$.
- [[degradazione-della-mobilita]]: $\mu$ non è costante, quindi $K$ non è costante.
- [[saturazione-della-velocita]]: la saturazione arriva per $V_{DS} = V_{sat} < V_{GS}-V_T$.
- [[alpha-power-law]]: generalizzazione empirica che contiene questo modello come caso particolare.
- [[pmos]]: stesse equazioni con le sostituzioni $V_{SG}$, $V_{SD}$, $|V_{TP}|$.

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=7]], [[Lez003-MOS.pdf#page=8]], [[Lez003-MOS.pdf#page=13]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
