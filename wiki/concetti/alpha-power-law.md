---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-mos-primo-ordine", "saturazione-della-velocita", "degradazione-della-mobilita", "dibl"]
fonti_pdf: ["Lez003-MOS.pdf#page=24", "Lez003-MOS.pdf#page=25", "Lez003-MOS.pdf#page=26", "Lez003-MOS.pdf#page=27", "Lez003-MOS.pdf#page=28"]
---

# α-power law

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=24]]

L'**α-power law** è un **modello empirico** che permette di trattare **in modo semplificato gli effetti di canale corto** ([[effetti-di-canale-corto]]). Si ottiene in due passi:
1. **riscrivere** il [[modello-mos-primo-ordine]] in una forma equivalente, in funzione di $I_{sat}$ e $V_{DS,sat}$;
2. **generalizzare** quella forma introducendo parametri ($B$, $\alpha$, $D$, $\lambda$) da adattare alle caratteristiche misurate.

## Formule

### Passo 1 — Riscrittura del modello del primo ordine

> 📄 Fonte: [[Lez003-MOS.pdf#page=24]]

$$
I_D = \begin{cases}
0 & V_{GS} < V_T \quad\text{(interdizione)}\\[3pt]
I_{sat} = \tfrac12K(V_{GS}-V_T)^2 & V_{GS} > V_T;\ V_{DS} > V_{DS,sat}\quad\text{(pinch-off)}\\[3pt]
I_{sat}\left[2\left(\dfrac{V_{DS}}{V_{DS,sat}}\right) - \left(\dfrac{V_{DS}}{V_{DS,sat}}\right)^2\right] & V_{GS} > V_T;\ V_{DS} < V_{DS,sat}\quad\text{(triodo)}
\end{cases}
\qquad V_{DS,sat} = V_{GS}-V_T
$$
**Benché scritte in modo diverso, queste equazioni corrispondono esattamente a quelle del modello del primo ordine** (verifica sotto).

### Passo 2 — Generalizzazione

> 📄 Fonte: [[Lez003-MOS.pdf#page=25]]

$$
I_D = \begin{cases}
0 & V_{GS} < V_T\\[3pt]
I_{sat} = B\,(V_{GS}-V_T)^{\alpha} & V_{GS} > V_T;\ V_{DS} > V_{DS,sat}\quad\text{(saturazione)}\\[3pt]
I_{sat}\left[2\dfrac{V_{DS}}{V_{DS,sat}} - \left(\dfrac{V_{DS}}{V_{DS,sat}}\right)^2\right] & V_{GS} > V_T;\ V_{DS} < V_{DS,sat}\quad\text{(triodo)}
\end{cases}
\qquad V_{DS,sat} = D\,(V_{GS}-V_T)^{\alpha/2}
$$
- **$B$, $\alpha$, $D$** sono i **parametri del modello**, oltre alla tensione di soglia $V_T$.
- **Per $\alpha = 2$, $B = K/2$, $D = 1$ il modello coincide con quello del primo ordine.**
- **Per $\alpha = 1$** il modello riproduce un comportamento simile a quello che si ottiene ipotizzando la **condizione di velocità saturata**: la corrente di saturazione dipende **linearmente** da $V_{GS}-V_T$ ([[saturazione-della-velocita]]).

### Modello finale (con il termine correttivo per il DIBL)

> 📄 Fonte: [[Lez003-MOS.pdf#page=26]]

In generale $1 \le \alpha \le 2$, con **$\alpha$ che tende a 1 al diminuire della lunghezza del canale**. Il modello si completa con un **termine correttivo $(1+\lambda V_{DS})$** che tiene conto della **crescita della corrente in regione di saturazione**, dovuta principalmente al [[dibl]]:

> 🧮 Formula chiave — α-power law ([[Lez003-MOS.pdf#page=26]]):
> $$
> I_D = \begin{cases}
> 0 & V_{GS} < V_T\\[3pt]
> I_{sat} = B\,(V_{GS}-V_T)^{\alpha}\,(1+\lambda V_{DS}) & V_{GS} > V_T;\ V_{DS} > V_{DS,sat}\\[3pt]
> I_{sat}\left[2\dfrac{V_{DS}}{V_{DS,sat}} - \left(\dfrac{V_{DS}}{V_{DS,sat}}\right)^2\right] & V_{GS} > V_T;\ V_{DS} < V_{DS,sat}
> \end{cases}
> \qquad V_{DS,sat} = D\,(V_{GS}-V_T)^{\alpha/2}
> $$

| Parametro | Significato | Unità |
|---|---|---|
| $V_T$ | tensione di soglia | V |
| $\alpha$ | esponente, $1\le\alpha\le2$: 2 = canale lungo, 1 = velocità saturata | adimensionale |
| $B$ | fattore di corrente, $\propto W/L$ ([[Lez003-MOS.pdf#page=28]]) | A/V$^\alpha$ |
| $D$ | fattore di scala di $V_{DS,sat}$ | V$^{1-\alpha/2}$ |
| $\lambda$ | crescita relativa di $I_{sat}$ con $V_{DS}$ (DIBL) | V⁻¹ |

> 📌 Le slide non dicono se il fattore $(1+\lambda V_{DS})$ vada applicato anche in triodo, dove compare $I_{sat}$. Nei grafici di questa pagina l'ho applicato in entrambe le regioni, valutato al $V_{DS}$ corrente: così $I_D$ è continua in $V_{DS}=V_{DS,sat}$ (🧩 scelta mia).

## Derivazioni

### Derivazione — La riscrittura di p.24 è identica al level 1
**Fonte:** [[Lez003-MOS.pdf#page=24]] («corrispondono esattamente», senza passaggi)
**Si parte da:** triodo riscritto, con $I_{sat} = \tfrac12K V_{ov}^2$ e $V_{DS,sat} = V_{ov} = V_{GS}-V_T$

$$
\begin{aligned}
I_D &= I_{sat}\left[2\frac{V_{DS}}{V_{ov}} - \frac{V_{DS}^2}{V_{ov}^2}\right] && \text{forma di p.24}\\
    &= \tfrac12KV_{ov}^2\cdot\frac{2V_{ov}V_{DS} - V_{DS}^2}{V_{ov}^2} && \text{denominatore comune } V_{ov}^2\\
    &= \tfrac12K\,(2V_{ov}V_{DS} - V_{DS}^2) && \text{semplifico } V_{ov}^2\\
    &= K\left[(V_{GS}-V_T)V_{DS} - \tfrac12V_{DS}^2\right] && \text{raccolgo } \tfrac12\cdot2 = 1 ✓\ \text{(triodo di p.7)}
\end{aligned}
$$
Il pinch-off $I_{sat} = \tfrac12K(V_{GS}-V_T)^2$ e le condizioni $V_{DS}\gtrless V_{GS}-V_T$ sono identiche per costruzione ✓.

### Derivazione — Il triodo generalizzato si raccorda con la saturazione
> 🧩 Derivazione mia: spiega perché la forma "$2x-x^2$" è comoda.

Con $x = V_{DS}/V_{DS,sat}$ la parte di triodo è $I_{sat}\,f(x)$ con $f(x) = 2x - x^2$:
$$f(0) = 0,\qquad f(1) = 2-1 = 1,\qquad f'(x) = 2-2x \Rightarrow f'(1) = 0$$
In $V_{DS} = V_{DS,sat}$ ($x = 1$) la corrente vale esattamente $I_{sat}$ e ha tangente orizzontale: raccordo continuo e liscio **per qualunque** $B$, $\alpha$, $D$. La forma della parte di triodo è sempre una parabola; i parametri fissano solo **dove** finisce ($V_{DS,sat}$) e **quanto** vale lì ($I_{sat}$).

### Derivazione — Caso $\alpha=2$, $B=K/2$, $D=1$
**Fonte:** [[Lez003-MOS.pdf#page=25]] (affermato)
$$
I_{sat} = \tfrac K2(V_{GS}-V_T)^2,\qquad V_{DS,sat} = 1\cdot(V_{GS}-V_T)^{2/2} = V_{GS}-V_T
$$
Sono esattamente le grandezze della riscrittura di p.24, quindi del level 1 ✓ (con $\lambda = 0$).

### Derivazione — Caso $\alpha=1$
**Fonte:** [[Lez003-MOS.pdf#page=25]] (affermato)
$$I_{sat} = B\,(V_{GS}-V_T)^1,\qquad V_{DS,sat} = D\,(V_{GS}-V_T)^{1/2}$$
$I_{sat}$ è lineare in $V_{GS}-V_T$, come nella condizione di velocità saturata ($I_D\approx WC'_{ox}(V_{GS}-V_T)v_{sat}$, derivata in [[saturazione-della-velocita]]). Confrontando le due espressioni, $B \approx W C'_{ox} v_{sat}$ in quel limite (🧩 derivazione mia).

### Derivazione — $B$ proporzionale a $W$
**Fonte:** [[Lez003-MOS.pdf#page=28]]
**Si parte da:** $I_{sat} = B(V_{GS}-V_T)^\alpha(1+\lambda V_{DS})$
1. La corrente di saturazione è **proporzionale al parametro $B$**.
2. Come nel level 1 (dove $K\propto W/L$, [[Lez003-MOS.pdf#page=7]]), $B$ è **proporzionale a $W/L$**. 🧩 Il motivo: due dispositivi identici in parallelo equivalgono a un dispositivo con $W$ doppia e portano il doppio della corrente.
3. **$L$ assume il valore minimo della tecnologia** ed è la stessa per tutti i dispositivi del circuito ([[transistore-mos]]), quindi $1/L$ è una costante.
4. ⇒ **$B$ è proporzionale alla larghezza di canale $W$ del dispositivo.**

**Conseguenza pratica** (🧩 mia): noti i parametri di un dispositivo di riferimento, un dispositivo con larghezza $W'$ ha $B' = B\cdot W'/W$, a parità di $\alpha$, $D$, $\lambda$, $V_T$. Con il fit di p.27 ($W$ = 450 nm), un NMOS da $W'$ = 900 nm ha $B' = 1.18\cdot10^{-3}$ A/V$^{1.16}$.

### Derivazione — Verifica numerica del fit di p.27
> 🧩 Derivazione mia con i parametri di [[Lez003-MOS.pdf#page=27]]: $V_T = 0.36$ V, $\alpha = 1.16$, $B = 5.9\cdot10^{-4}$, $D = 0.50$, $\lambda = 0.76$ V⁻¹. Punto: $V_{GS} = 1.0$ V.

$$
\begin{aligned}
V_{GS}-V_T &= 1.0 - 0.36 = 0.64\ \text{V} && \\
(0.64)^{1.16} &= e^{1.16\ln0.64} = e^{1.16\cdot(-0.4463)} = e^{-0.5177} = 0.596 && \\
V_{DS,sat} &= 0.50\cdot(0.64)^{0.58} = 0.50\cdot0.772 = 0.386\ \text{V} && \alpha/2 = 0.58\\
B(V_{GS}-V_T)^\alpha &= 5.9\cdot10^{-4}\cdot0.596 = 3.52\cdot10^{-4}\ \text{A} = 352\ \mu\text{A} && \text{senza DIBL}\\
I_{sat}(V_{DS}=0.386) &= 352\cdot(1+0.76\cdot0.386) = 352\cdot1.293 = 455\ \mu\text{A} && \text{inizio saturazione}\\
I_{sat}(V_{DS}=1.0) &= 352\cdot(1+0.76) = 352\cdot1.76 = 619\ \mu\text{A} && \text{fine asse}
\end{aligned}
$$
**Sanity check:** in figura la curva $V_{GS}$ = 1.0 V passa per circa $4.5$–$4.7\cdot10^{-4}$ A intorno a $V_{DS}$ = 0.4 V e arriva a circa $5.9$–$6.2\cdot10^{-4}$ A (curva / asterischi) a $V_{DS}$ = 1 V ✓. Stessi calcoli per 0.9 V e 0.8 V: 508 µA e 401 µA a $V_{DS}$ = 1 V, con salti di 111 e 107 µA, quasi uguali: l'equispaziatura di p.20.
**Ipotesi:** fattore $(1+\lambda V_{DS})$ applicato anche in triodo (vedi nota sopra).

## Spiegazione

![[lez003-mos-p27-alpha-power-fit.png]]
*Figura di [[Lez003-MOS.pdf#page=27]]: dispositivo $L$ = 45 nm, $W$ = 450 nm; $I_D$ (scala $\times10^{-4}$ A, fino a 6) in funzione di $V_{DS}$ (0–1 V), curve per diverse $V_{GS}$ (etichettate 1.0, 0.9, 0.8 V). Gli **asterischi** sono le caratteristiche del dispositivo reale, le **linee continue** il modello α-power con i parametri a destra: $V_T$ = 0.36, $\alpha$ = 1.16, $B$ = 5.9E-4, $D$ = 0.50, $\lambda$ = 0.76. L'accordo è buono su tutta la famiglia di curve. La lettura "asterischi = dati, linee = modello" è mia: la slide non ha legenda.*

![[grafico-alpha-power-id-vds.svg]]
*🧩 Grafico mio ricalcolato dalle formule di [[Lez003-MOS.pdf#page=26]] con i parametri di p.27, per $V_{GS}$ da 0.5 a 1.0 V. Punti arancioni: il luogo $V_{DS} = V_{DS,sat}$, dove finisce il triodo. Sta sotto 0.4 V per tutte le curve, molto prima di $V_{GS}-V_T$ ([[saturazione-della-velocita]]). Tratteggio: $V_{GS}$ = 1.0 V con $\lambda = 0$: senza il termine di DIBL la saturazione sarebbe piatta.*

**Il valore $\alpha = 1.16$** del dispositivo da 45 nm conferma che a queste dimensioni il comportamento è già molto vicino alla velocità saturata ($\alpha = 1$).

**Cosa rappresenta ciascun parametro** (sintesi mia di pp. 25–28):
- $\alpha$ → quanto è "quadratica" la dipendenza da $V_{GS}$ ([[degradazione-della-mobilita]], [[saturazione-della-velocita]]);
- $D$ e $\alpha/2$ → dove inizia la saturazione ($V_{DS,sat}$ anticipata);
- $\lambda$ → quanto sale la corrente in saturazione ([[dibl]]);
- $B$ → la "taglia" del dispositivo ($\propto W$).

> 🎯 Esame: scrivere le equazioni finali; dire per quali parametri si torna al primo ordine e cosa significa $\alpha = 1$; indicare il range di $\alpha$ e come varia con $L$; spiegare il termine $(1+\lambda V_{DS})$ e perché $B\propto W$.

## Perché importa

È il modello "di lavoro" per i dispositivi attuali: semplice come il level 1 ma adattabile alle caratteristiche reali. Poiché $B\propto W$, dimensionare un dispositivo significa scegliere $W$ per ottenere la corrente (e quindi la velocità) voluta.

## Connessioni

- [[modello-mos-primo-ordine]]: caso particolare $\alpha=2$, $B=K/2$, $D=1$, $\lambda=0$.
- [[saturazione-della-velocita]]: $\alpha\to1$ e $V_{DS,sat}$ anticipata.
- [[degradazione-della-mobilita]]: dipendenza meno che quadratica da $V_{GS}$.
- [[dibl]]: termine $(1+\lambda V_{DS})$.
- [[pmos]]: stesse equazioni con parametri $B_p$, $\alpha_p$, $D_p$, $\lambda_p$.
- [[transistore-mos]]: $L$ minima, $W$ grado di libertà.
- [[ritardo-di-propagazione]]: $I_{sat}$ con $|V_{GS}| = V_{DD}$ dà la stima a corrente costante del ritardo ([[Lez004-Richiami CMOS.pdf#page=6]]).
- [[modello-switch-level]]: $R = V_{DD}/(1.4\,I_{sat})$; da $B\propto W$ segue $R\propto1/W$ ([[Lez004-Richiami CMOS.pdf#page=10]]).

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=24]], [[Lez003-MOS.pdf#page=25]], [[Lez003-MOS.pdf#page=26]], [[Lez003-MOS.pdf#page=27]], [[Lez003-MOS.pdf#page=28]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
_Aggiornato: 2026-09-24 — collegamenti alla Lez004 (logiche CMOS)_
