---
tipo: concetto
importanza_esame: alta
prerequisiti: ["conduzione-sottosoglia"]
fonti_pdf: ["Lez003-MOS.pdf#page=41", "Lez003-MOS.pdf#page=43", "Lez003-MOS.pdf#page=44", "Lez003-MOS.pdf#page=45", "Lez003-MOS.pdf#page=46"]
---

# Subthreshold slope $S$ e rapporto $I_{D0}/I_{OFF}$

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=43]]

Sotto soglia la corrente aumenta **esponenzialmente** con $V_{GS}$ ([[conduzione-sottosoglia]]). La **pendenza sottosoglia** (*subthreshold slope*, $S$) è **l'aumento da dare a $V_{GS}$ per moltiplicare per 10 la $I_D$**. Si misura in mV/decade, spesso scritti solo "mV".

![[lez003-mos-p43-subthreshold-slope.png]]
*Figura di [[Lez003-MOS.pdf#page=43]]: il grafico semilog di [[Lez003-MOS.pdf#page=41]] in piccolo, con $S$ = 100 mV/decade, e la derivazione di $S$ (riportata sotto).*

## Formule

> 🧮 Formula chiave ([[Lez003-MOS.pdf#page=43]]):
> $$S = nV_{th}\ln(10)\qquad\Longrightarrow\qquad S\approx 60\,n\ [\text{mV}]\ \text{a temperatura ambiente}$$
> In un processo CMOS standard $n\approx1.7$, quindi **$S\approx100$ mV**.

> 🧮 Formula chiave — corrente sottosoglia in base 10 ([[Lez003-MOS.pdf#page=44]]):
> $$I_D \approx I_{D0}\,10^{\frac{V_{GS}-V_T}{S}},\qquad I_{OFF} = I_{D0}\,10^{\frac{-V_T}{S}},\qquad I_{D0} = I_{OFF}\,10^{\frac{V_T}{S}}$$

> 🧮 Formula chiave ([[Lez003-MOS.pdf#page=45]]):
> $$\frac{I_{D0}}{I_{OFF}} = 10^{\frac{V_T}{S}}$$

- $n$ adimensionale (1–2), $V_{th}$ tensione termica [V], $S$ [V/decade], $V_T$ [V], correnti in A.

## Derivazioni

### Derivazione — $S = nV_{th}\ln10$
**Fonte:** [[Lez003-MOS.pdf#page=43]]
**Si parte da:** $I_D \approx I_{D0}\,e^{(V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB})/(nV_{th})}$ ([[Lez003-MOS.pdf#page=40]]), valutata in due punti che distano $S$.

$$
\begin{aligned}
V_{GS} = V^*:&\quad I_D' = I_{D0}\,e^{\frac{V^*-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}} && \text{primo punto}\\
V_{GS} = V^*+S:&\quad I_D'' = I_{D0}\,e^{\frac{V^*+S-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}} && \text{secondo punto}\\
\frac{I_D''}{I_D'} &= e^{\frac{S}{nV_{th}}} && \text{rapporto: tutti gli altri termini si semplificano}\\
e^{\frac{S}{nV_{th}}} &= 10 && \text{definizione di } S \text{ (×10)}\\
\frac{S}{nV_{th}} &= \ln10 \;\Rightarrow\; S = nV_{th}\ln(10) && \text{logaritmo naturale di entrambi i membri}
\end{aligned}
$$
**Osservazione:** $S$ **non dipende** da $V^*$ (è la stessa in ogni punto della retta semilog), né da $I_{D0}$, $V_{TO}$, $V_{DS}$, $V_{SB}$. Dipende solo da $n$ e dalla temperatura (tramite $V_{th}$).

### Derivazione — $S\approx60n$ mV e $S\approx100$ mV
**Fonte:** [[Lez003-MOS.pdf#page=43]] («$V_{th}$ = 25 mV e quindi $S\approx60n$»)
$$
\begin{aligned}
\ln10 &= 2.3026 &&\\
S &= n\cdot25\ \text{mV}\cdot2.3026 = 57.6\,n\ \text{mV} \approx 60\,n\ \text{mV} && V_{th} = 25\ \text{mV (valore della slide)}\\
S &= n\cdot26\ \text{mV}\cdot2.3026 = 59.9\,n\ \text{mV} && V_{th} = 26\ \text{mV (valore di p.39)}\\
S\big|_{n=1.7} &= 1.7\cdot57.6 = 97.9\ \text{mV} \;\;(1.7\cdot59.9 = 101.8\ \text{mV}) \approx 100\ \text{mV} &&
\end{aligned}
$$
**Risultato:** $S\approx100$ mV/decade per un CMOS standard ✓ con p.43 e con la figura di p.41. Con 26 mV i "60n" diventano quasi esatti.
**Limite ideale** (🧩 mio): $n\ge1$, quindi $S\ge nV_{th}\ln10\approx60$ mV/decade a temperatura ambiente. Nessun MOS convenzionale può scendere sotto questo valore; si può solo avvicinare $n$ a 1.

### Derivazione — Passaggio alla base 10
**Fonte:** [[Lez003-MOS.pdf#page=44]]
**Si parte da:** $nV_{th} = S/\ln10$ (inverto la formula di $S$)
$$
\begin{aligned}
I_D &\approx I_{D0}\,e^{\frac{V_{GS}-V_T}{nV_{th}}} && \text{p.39, fattore in parentesi} \approx 1\\
&= I_{D0}\,e^{\ln(10)\cdot\frac{V_{GS}-V_T}{S}} && nV_{th} = S/\ln10\\
&= I_{D0}\left(e^{\ln10}\right)^{\frac{V_{GS}-V_T}{S}} = I_{D0}\,10^{\frac{V_{GS}-V_T}{S}} && e^{a\,b} = (e^a)^b,\ e^{\ln10} = 10\\
I_{OFF} &= I_D\big|_{V_{GS}=0} = I_{D0}\,10^{\frac{-V_T}{S}} && \text{definizione di } I_{OFF}\\
I_{D0} &= I_{OFF}\,10^{\frac{V_T}{S}} && \text{moltiplico per } 10^{V_T/S}
\end{aligned}
$$
**Lettura:** $V_T/S$ è il **numero di decadi** di cui la corrente scende passando da $V_{GS} = V_T$ a $V_{GS} = 0$. È una forma molto comoda per i conti a mente.

### Derivazione — Coerenza con la figura di p.45
> 🧩 Derivazione mia

Nella figura di [[Lez003-MOS.pdf#page=45]] si leggono $I_{D0}\approx10\,\mu$A (a $V_{GS} = V_T\approx0.3$ V) e $I_{OFF}\approx10$ nA, con $S$ = 100 mV/decade:
$$\frac{I_{D0}}{I_{OFF}} = 10^{0.3/0.1} = 10^3 = \frac{10\,\mu\text{A}}{10\,\text{nA}}\ ✓$$
Tre decadi in 300 mV: i numeri della figura sono coerenti con la formula.

## Spiegazione

![[lez003-mos-p45-id0-ioff.png]]
*Figura di [[Lez003-MOS.pdf#page=45]]: grafico semilog con le frecce rosse su $I_{D0}$ (circa 10 µA, livello della curva in corrispondenza di $V_t$, linea tratteggiata orizzontale) e su $I_{OFF}$ (circa 10 nA, valore a $V_{gs} = 0$). Tra i due c'è il tratto rettilineo di pendenza $S$.*

- **Significato di $I_{D0}/I_{OFF}$** ([[Lez003-MOS.pdf#page=45]]): è una **stima del rapporto tra la corrente del dispositivo in conduzione e quella in interdizione**. Dovrebbe essere **il più grande possibile**, per approssimare al meglio un **interruttore**.
- 🧩 Perché è solo una "stima": $I_{D0}$ è la corrente alla soglia. Quella vera in conduzione ($V_{GS} = V_{DD}$) è più grande, ma il rapporto cattura il punto essenziale: **quante decadi separano acceso e spento**.
- **Due leve** per aumentare il rapporto $10^{V_T/S}$: alzare $V_T$, che però riduce la corrente in conduzione (quindi la velocità) a parità di $V_{DD}$, oppure **ridurre $S$**. Da qui la conclusione dell'esempio.

### Esempio della slide

> 📄 Fonte: [[Lez003-MOS.pdf#page=46]] — svolgimento completo in [[rapporto-id0-ioff]]

Dispositivo con $V_{T0}$ = 250 mV e $S$ = 100 mV. Si trascura per semplicità l'effetto di $V_{DS}$ sulla soglia (niente DIBL) e il source è allo stesso potenziale del substrato ($V_{SB}=0$):
- $I_{D0}/I_{OFF} = 10^{V_T/S} = 10^{2.5}\simeq330$ (slide);
- con **$S$ = 70 mV**: $I_{D0}/I_{OFF} = 10^{3.57}\simeq3700$.

**Ridurre la subthreshold slope $S$ è molto importante per limitare le correnti di leakage, a parità di corrente in conduzione.**

> ⚠️ Arrotondamento della slide: $10^{2.5} = 316.2$, non 330. Il valore della slide è approssimato per eccesso di circa il 4 %. Il secondo valore è corretto: $250/70 = 3.571$ e $10^{3.571} = 3728\approx3700$.

![[grafico-id0-ioff-vs-s.svg]]
*🧩 Grafico mio di $I_{D0}/I_{OFF} = 10^{V_T/S}$ ([[Lez003-MOS.pdf#page=45]]) con $V_T$ = 250 mV, in scala logaritmica. I due punti sono i casi dell'esempio di [[Lez003-MOS.pdf#page=46]]: 316 a 100 mV e 3728 a 70 mV. Passare da 100 a 70 mV/decade migliora il rapporto di quasi 12 volte. La linea tratteggiata a 60 mV è il limite $n = 1$ a temperatura ambiente: nessun MOS convenzionale va più a sinistra.*

**Come si riduce $S$ in pratica:** migliorando il controllo del gate sul canale. È ciò che fanno i dispositivi [[utb-soi]] («il subthreshold slope in particolare si riduce», [[Lez003-MOS.pdf#page=52]]) e [[finfet]].

> 🎯 Esame: definire $S$; derivare $S = nV_{th}\ln10$; calcolare $S$ per $n = 1.7$; passare alla base 10; ricavare $I_{D0}/I_{OFF} = 10^{V_T/S}$ e rifare l'esempio numerico; dire perché conviene ridurre $S$.

## Perché importa

$S$ è il parametro che misura quanto il MOS è "buono come interruttore". A parità di $V_T$ fissa quante decadi di leakage si guadagnano. Con $V_T$ piccole, imposte dalle basse tensioni di alimentazione, è decisiva per la potenza statica.

## Connessioni

- [[conduzione-sottosoglia]]: formula di partenza.
- [[dipendenza-dalla-temperatura]]: $V_{th}\propto T$ ⇒ $S$ cresce con $T$ (🧩 mio).
- [[utb-soi]], [[finfet]], [[gaafet]]: dispositivi con $S$ più piccola.
- [[rapporto-id0-ioff]]: esercizio sull'esempio di p.46.

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=41]], [[Lez003-MOS.pdf#page=43]], [[Lez003-MOS.pdf#page=44]], [[Lez003-MOS.pdf#page=45]], [[Lez003-MOS.pdf#page=46]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
