---
tipo: concetto
importanza_esame: alta
prerequisiti: ["invertitore-cmos", "alpha-power-law", "pmos"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=4", "Lez004-Richiami CMOS.pdf#page=5", "Lez004-Richiami CMOS.pdf#page=6", "Lez004-Richiami CMOS.pdf#page=7", "Lez004-Richiami CMOS.pdf#page=21"]
---

# Ritardo di propagazione

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=4]]

Il **ritardo di propagazione** si definisce su un **diagramma temporale** che riporta l'andamento tipico delle tensioni di ingresso e di uscita durante una commutazione.
- Si fissa un **livello di riferimento** pari a $(V_{OH}+V_{OL})/2$, cioè **$V_{DD}/2$ in logica CMOS** (perché $V_{OH} = V_{DD}$, $V_{OL} = 0$: [[invertitore-cmos]]).
- Il ritardo si misura **dall'istante in cui l'ingresso attraversa il livello di riferimento all'istante in cui l'uscita raggiunge lo stesso livello**.
- Una porta risponde in generale con **ritardi diversi** per le commutazioni $0\to1$ e $1\to0$ dell'uscita. Si introducono quindi **due ritardi**:
  - $t_{pLH}$: uscita da basso ad alto (Low → High);
  - $t_{pHL}$: uscita da alto a basso (High → Low).

> 🧮 Formula chiave ([[Lez004-Richiami CMOS.pdf#page=4]]):
> $$t_p = \frac{t_{pLH}+t_{pHL}}{2}$$

![[lez004-cmos-p4-ritardo-definizioni.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=4]]: sopra $V_{in}(t)$, sotto $V_{out}(t)$ di un invertitore, con i livelli 0, $V_{DD}/2$, $V_{DD}$ tratteggiati. Quando l'ingresso sale e attraversa $V_{DD}/2$, l'uscita scende e attraversa $V_{DD}/2$ più tardi: l'intervallo è $t_{pHL}$. Quando l'ingresso scende, l'uscita risale: l'intervallo è $t_{pLH}$. Le due frecce rosse hanno lunghezze diverse: i due ritardi non sono uguali in generale.*

## Formule

### Chi carica e chi scarica il carico
> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=5]]

- **Transizione basso → alto dell'uscita ($t_{pLH}$):** la capacità di uscita $C_L$ **si carica attraverso il PMOS**, mentre **l'NMOS è interdetto**.
- **Transizione alto → basso ($t_{pHL}$):** $C_L$ **si scarica attraverso l'NMOS**, mentre **il PMOS è interdetto**.

![[lez004-cmos-p5-carica-scarica.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=5]]. Sinistra ($t_{pLH}$): invertitore con $C_L$ in uscita e ingresso a gradino in discesa; accanto il circuito equivalente, con solo $M_P$ (gate a massa) che porta la corrente $i$ verso $C_L$, la cui tensione $v$ sale. Destra ($t_{pHL}$): ingresso a gradino in salita; nel circuito equivalente $M_N$ (gate a $V_{DD}$) scarica $C_L$ con corrente $i_n$ verso massa.*

### Stima a corrente costante
> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=6]], [[Lez004-Richiami CMOS.pdf#page=7]]

Si assume che **i dispositivi in conduzione siano in saturazione** durante la carica/scarica. La figura di p.6 ripete il circuito di sinistra di p.5 (invertitore con $C_L$ e circuito equivalente con il solo $M_P$). Per $t_{pLH}$ la corrente è quella del PMOS ([[pmos]], [[alpha-power-law]]):
$$I_P = I_{sat} = B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}\,(1+\lambda V_{SD})$$
**Trascurando, per semplicità, il termine $(1+\lambda V_{SD})$:**
$$I_P\approx B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P} = \text{costante}$$

> 🧮 Formula chiave ([[Lez004-Richiami CMOS.pdf#page=7]]):
> $$t_{pLH}\simeq C\,\frac{V_{DD}/2}{B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}}\qquad\qquad t_{pHL}\simeq C\,\frac{V_{DD}/2}{B_N\,(V_{DD}-V_{TN})^{\alpha_N}}$$

| Simbolo | Significato | Unità |
|---|---|---|
| $C$ | capacità di carico complessiva ($C_L$, [[capacita-di-carico]]) | F |
| $V_{DD}$ | alimentazione | V |
| $B_P$, $B_N$ | fattori di corrente α-power, $\propto W/L$ | A/V$^\alpha$ |
| $V_{TN}$, $\lvert V_{TP}\rvert$ | soglie (modulo per il PMOS) | V |
| $\alpha_P$, $\alpha_N$ | esponenti α-power | — |
| $\lambda$ | coefficiente del termine di DIBL | V⁻¹ |

## Derivazioni

### Derivazione — $t_{pLH}$ a corrente costante
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=6]] (catena compressa: $I_p = C\,\Delta V/\Delta T \Rightarrow \Delta T = C\,\Delta V/I_p$)
**Si parte da:** legge del condensatore $i = C\,dv/dt$ e $I_{sat}$ della [[alpha-power-law]] ([[Lez003-MOS.pdf#page=32]] per il PMOS)

1. **Tensioni sul PMOS** (🧩 esplicitate da me). Ingresso ideale a gradino da $V_{DD}$ a 0: $V_{SG} = V_{DD}-0 = V_{DD}$. Uscita che parte da 0: $V_{SD} = V_{DD}-v_O$.
2. **Saturazione.** All'inizio $V_{SD} = V_{DD}$, molto più di $V_{SD,sat}$. Il PMOS resta in saturazione finché $v_O < V_{DD}-V_{SD,sat}$. L'ipotesi della slide copre quindi il tratto da 0 a $V_{DD}/2$ se $V_{SD,sat}\lesssim V_{DD}/2$ (🧩: nel fit di [[Lez003-MOS.pdf#page=27]] $V_{DS,sat}\approx0.39$ V con $V_{DD}$ = 1 V, quindi al limite).
3. **Corrente costante** (λ trascurato):

$$
\begin{aligned}
i &= C\,\frac{dv}{dt} && \text{legge del condensatore}\\
\frac{dv}{dt} &= \frac{I_P}{C} = \text{cost.} && i = I_P \text{ costante}\\
v_O(t) &= \frac{I_P}{C}\,t && \text{integro con } v_O(0) = 0 \text{: rampa lineare}\\
I_P &= C\,\frac{\Delta V}{\Delta T}\ \Rightarrow\ \Delta T = C\,\frac{\Delta V}{I_P} && \text{rapporto incrementale (esatto per la rampa)}\\
t_{pLH} &= C\,\frac{V_{DD}/2}{I_P} && \Delta V = V_{DD}/2-0,\ \Delta T = t_{pLH}\\
        &\simeq C\,\frac{V_{DD}/2}{B_P(V_{DD}-|V_{TP}|)^{\alpha_P}} && \text{sostituisco } I_P
\end{aligned}
$$
4. **$t_{pHL}$** per simmetria: ingresso da 0 a $V_{DD}$ ⇒ $V_{GS,N} = V_{DD}$; l'uscita scende da $V_{DD}$ a $V_{DD}/2$, quindi $|\Delta V| = V_{DD}/2$, con corrente $I_N\approx B_N(V_{DD}-V_{TN})^{\alpha_N}$.

**Controllo dimensionale:** $\dfrac{\text{F}\cdot\text{V}}{\text{A}} = \dfrac{\text{C}}{\text{A}} = \text{s}$ ✓.
**Sanity check** (🧩, con i numeri di [[Lez004-Richiami CMOS.pdf#page=16]]–[[Lez004-Richiami CMOS.pdf#page=17]]): $C$ = 4 fF, $V_{DD}$ = 1 V, $I_{sat}$ = 100 µA ⇒ $t_p = 4\cdot10^{-15}\cdot0.5/10^{-4} = 20$ ps, praticamente il 19.6 ps del [[modello-switch-level]] (che è costruito per dare lo stesso valore).
**Ipotesi:** ingresso a gradino ideale; MOS in conduzione in saturazione per tutta la semi-escursione; $(1+\lambda V_{SD})\approx1$; l'altro MOS perfettamente interdetto; $C$ costante.
**Se cadono** (🧩): con $\lambda\ne0$ la corrente vera è un po' più grande (fattore $\ge1$), quindi il ritardo vero è un po' più piccolo. Con un ingresso lento il MOS non è subito pienamente acceso e l'altro non è subito spento, quindi il ritardo **aumenta** (esattamente ciò che mostra la simulazione di p.21, sotto).

![[grafico-corrente-costante-vs-rc.svg]]
*🧩 Grafico mio. Linea tratteggiata arancione: carica a corrente costante $I_{sat}$ (formula di [[Lez004-Richiami CMOS.pdf#page=6]]), una rampa che raggiunge $V_{DD}/2$ in $t = C(V_{DD}/2)/I_{sat}$. Linea blu: carica esponenziale del [[modello-switch-level]] con $R = V_{DD}/(1.38\,I_{sat})$ ([[Lez004-Richiami CMOS.pdf#page=10]]). Le due curve si incrociano esattamente a $V_{DD}/2$: la $R$ equivalente è scelta proprio per dare lo stesso ritardo.*

## Spiegazione

### Limiti della stima analitica
> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=21]]

In un esempio a due stadi ([[ritardo-switch-level]], caso 4) la stima dà $t_{p1}\approx24.7$ ps e $t_{p2}\approx19.6$ ps. **La simulazione mostra invece che il ritardo del secondo stadio è maggiore del primo**, in contrasto con i calcoli semplificati. Il motivo: **il secondo stadio è pilotato da un segnale di ingresso non ideale, con tempi di salita e di discesa non trascurabili** ([[tempi-di-salita-e-discesa]]). Questo **aumenta sensibilmente il ritardo** rispetto alla stima analitica, che suppone un ingresso a gradino.
**Più avanti nel corso si vedrà come i tool di valutazione dei ritardi dei sistemi digitali tengono conto di questo fenomeno** (p.21).

![[lez004-cmos-p21-simulazione-due-stadi.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=21]]: simulazione (asse tempi 0–900 ps, tensioni −0.1…1.1 V) della catena invertitore 1x ($C_1$ = 4 fF) → invertitore 3x ($C_2$ = 12 fF). V(in) (rosso scuro) è un gradino quasi ideale; V(out1) (blu) scende con una rampa arrotondata; V(out2) (rosso) sale più tardi. A 0.5 V la freccia blu misura $t_{p1}$ e la freccia rossa, più lunga, $t_{p2}$. Intorno a 510 ps c'è la transizione opposta. 🧩 Lettura mia dalla griglia (±3 ps): $t_{p1}\approx28$ ps, $t_{p2}\approx39$ ps, contro i 24.7 e 19.6 ps stimati.*

> 💡 Connessione: il primo stadio ha un ingresso quasi a gradino e la stima regge (errore ~15 %). Il secondo stadio riceve la rampa lenta di out1 e la stima sbaglia di circa un fattore 2.

> 🎯 Esame: definire $t_{pLH}$, $t_{pHL}$, $t_p$ e il livello di riferimento; dire quale MOS carica e quale scarica; ricavare $t_{pLH}\simeq C(V_{DD}/2)/I_{sat}$ con le ipotesi; spiegare perché la stima sottostima il ritardo di uno stadio pilotato da un segnale lento.

## Perché importa

Il ritardo delle porte determina la velocità dei sistemi digitali. Le formule mostrano le leve di progetto: più corrente ($B\propto W$, cioè dispositivi più larghi), meno capacità, $V_{DD}$ più alta rispetto alle soglie.

## Connessioni

- [[alpha-power-law]], [[pmos]]: forniscono $I_{sat}$ di NMOS e PMOS.
- [[modello-switch-level]]: stessa stima riscritta come $0.69\,RC$.
- [[capacita-di-carico]]: cosa entra in $C$.
- [[tempi-di-salita-e-discesa]]: effetto della pendenza dell'ingresso.
- [[fo4]]: ritardo di riferimento della tecnologia.
- [[electrical-effort]], [[ritardo-su-un-cammino]]: la Lez005 riscrive la stima come $t_{p0}\,g\,h$ e la estende ai cammini.

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=4]], [[Lez004-Richiami CMOS.pdf#page=5]], [[Lez004-Richiami CMOS.pdf#page=6]], [[Lez004-Richiami CMOS.pdf#page=7]], [[Lez004-Richiami CMOS.pdf#page=21]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-09-28 — collegamenti alla Lez005 (electrical & logical effort)_
