---
tipo: concetto
importanza_esame: alta
prerequisiti: ["transistore-mos", "alpha-power-law"]
fonti_pdf: ["Lez003-MOS.pdf#page=29", "Lez003-MOS.pdf#page=30", "Lez003-MOS.pdf#page=31", "Lez003-MOS.pdf#page=32"]
---

# PMOS

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=29]]

Il **MOS a canale P (PMOS)** è il complementare dell'NMOS ([[transistore-mos]]):
- **Source e Drain sono di tipo P** (nella figura $p^+$), **all'interno di un substrato N**;
- **nei circuiti integrati il substrato dei PMOS si collega al nodo a potenziale più alto** del circuito, cioè al morsetto di **alimentazione positiva**, per **polarizzare inversamente le giunzioni**;
- il dispositivo **conduce quando $V_{GS} < -V_{TP}$** e **la corrente fluisce dal source verso il drain**.

![[lez003-mos-p29-pmos-struttura.png]]
*Figura di [[Lez003-MOS.pdf#page=29]]: sezione del PMOS. Source (a massa), Gate e Drain; regioni $p^+$ di source e drain nel substrato di tipo n (*n-type substrate*), canale di lunghezza $L$, contatto di Body. I simboli di diodo alle giunzioni $p^+$/n ricordano che sono giunzioni pn da tenere in inversa. Sono indicate le correnti $i_S$, $i_G$, $i_D$, $i_B$ e le tensioni $v_G<0$, $v_D<0$ (con source a massa), $v_B>0$.*

> 🧩 Derivazione mia — perché il body va al potenziale più alto: nel PMOS le giunzioni sono p (S/D) su n (substrato). Per tenerle in inversa il lato n deve stare a potenziale **non inferiore** al lato p. Con il substrato collegato alla tensione più alta del circuito, questo vale per qualunque tensione di S e D. È la situazione speculare dell'NMOS.

> 📌 Segno della soglia: la condizione di p.29, $V_{GS} < -V_{TP}$, torna se $V_{TP}$ indica il **modulo** della soglia. Nelle slide successive ([[Lez003-MOS.pdf#page=31]]) si scrive infatti esplicitamente $|V_{TP}|$: la condizione equivale a $V_{SG} > |V_{TP}|$ (🧩 mia: moltiplico per −1 e uso $V_{SG} = -V_{GS}$).

## Simboli circuitali

> 📄 Fonte: [[Lez003-MOS.pdf#page=30]]

![[lez003-mos-p30-pmos-simboli.png]]
*Figura di [[Lez003-MOS.pdf#page=30]]: simbolo a 4 terminali (S in alto, G, B, D in basso) e due simboli semplificati. Uno ha la freccia sul source, che punta **verso l'interno**: la corrente entra dal source. L'altro ha il **cerchietto sul gate**: il dispositivo si accende con gate "basso".*

- Il simbolo a 4 terminali evidenzia il substrato ma **non si usa nel corso**, per non appesantire gli schemi: sappiamo già che **B è collegato all'alimentazione positiva**.
- Nei simboli semplificati **la freccia evidenzia il verso della corrente**.
- Convenzione di disegno (dalla figura): nel PMOS il **source è in alto**, verso l'alimentazione.

## Formule

### Sostituzioni rispetto all'NMOS

> 📄 Fonte: [[Lez003-MOS.pdf#page=31]]

Si usano equazioni **formalmente uguali** a quelle dell'NMOS, a patto di sostituire:

| PMOS | al posto di (NMOS) |
|---|---|
| $v_{SG}$ | $v_{GS}$ |
| $v_{SD}$ | $v_{DS}$ |
| $\lvert V_{TP}\rvert$ | $V_T$ |

**La corrente $i_D$ si assume positiva quando esce dal Drain.**

![[lez003-mos-p31-pmos-convenzioni.png]]
*Figura di [[Lez003-MOS.pdf#page=31]]: PMOS con $V_{SG}$ (freccia rossa tra gate e source) e $V_{SD}$ (tra drain e source) entrambe positive in conduzione; $i_G = 0$; $i_S = i_D$ (la corrente che entra dal source esce dal drain, verso il basso).*

### Modello α-power per il PMOS

> 📄 Fonte: [[Lez003-MOS.pdf#page=32]]

> 🧮 Formula chiave ([[Lez003-MOS.pdf#page=32]]):
> $$
> I_D = \begin{cases}
> 0 & V_{SG} < |V_{TP}| \quad\text{(interdizione)}\\[3pt]
> I_{sat} = B_p\,(V_{SG}-|V_{TP}|)^{\alpha_p}\,(1+\lambda_pV_{SD}) & V_{SG} > |V_{TP}|;\ V_{SD} > V_{SD,satp}\quad\text{(saturazione)}\\[3pt]
> I_{sat}\left[2\dfrac{V_{SD}}{V_{SD,satp}} - \left(\dfrac{V_{SD}}{V_{SD,satp}}\right)^2\right] & V_{SG} > |V_{TP}|;\ V_{SD} < V_{SD,satp}\quad\text{(triodo)}
> \end{cases}
> $$
> $$V_{SD,satp} = D_p\,(V_{SG}-|V_{TP}|)^{\alpha_p/2}$$

$B_p$, $\alpha_p$, $D_p$, $\lambda_p$, $|V_{TP}|$ sono i parametri del PMOS, in generale diversi da quelli dell'NMOS (stesse unità: vedi [[alpha-power-law]]).

> ⚠️ Refuso in [[Lez003-MOS.pdf#page=32]]: la condizione del **triodo** è scritta «$V_{sg} < |V_{Tp}|$», che è la condizione di interdizione. Corretto: **$V_{SG} > |V_{TP}|$** (il dispositivo deve essere acceso), come nel ramo di saturazione.

## Derivazioni

### Derivazione — Dalle equazioni NMOS a quelle PMOS
**Fonte:** [[Lez003-MOS.pdf#page=31]] → [[Lez003-MOS.pdf#page=32]]
Si prende il modello finale NMOS di [[Lez003-MOS.pdf#page=26]] e si applicano le tre sostituzioni:
$$
\begin{aligned}
V_{GS}-V_T &\;\to\; V_{SG}-|V_{TP}| && \text{sostituzioni di p.31}\\
V_{DS} &\;\to\; V_{SD} &&\\
B,\alpha,D,\lambda &\;\to\; B_p,\alpha_p,D_p,\lambda_p && \text{parametri propri del PMOS}
\end{aligned}
$$
Per esempio, la condizione di conduzione $V_{GS}>V_T$ diventa $V_{SG}>|V_{TP}|$, e $V_{DS,sat} = D(V_{GS}-V_T)^{\alpha/2}$ diventa $V_{SD,satp} = D_p(V_{SG}-|V_{TP}|)^{\alpha_p/2}$ ✓ con p.32.
**Perché funziona:** nel PMOS in conduzione le tensioni $V_{GS}$ e $V_{DS}$ sono **negative**. Usando $V_{SG} = -V_{GS}$ e $V_{SD} = -V_{DS}$ tutte le grandezze tornano positive, e con $i_D$ positiva uscente dal drain anche la corrente è positiva. Le formule hanno quindi la stessa forma di quelle NMOS (🧩 mia).

## Spiegazione

- Nel PMOS i portatori sono **lacune** ([[Lez003-MOS.pdf#page=13]]) e la corrente convenzionale va davvero **dal source al drain**, dall'alto verso il basso nei disegni.
- In logica CMOS il PMOS sta tra l'uscita e l'alimentazione (source a $V_{DD}$), l'NMOS tra l'uscita e massa: si vede nel circuito di [[Lez003-MOS.pdf#page=42]] ([[conduzione-sottosoglia]]).

> 🎯 Esame: struttura del PMOS e collegamento del body; condizione di conduzione; le tre sostituzioni; convenzione su $i_D$; scrivere l'α-power per il PMOS.

## Perché importa

I circuiti CMOS usano **coppie** NMOS/PMOS ([[Lez003-MOS.pdf#page=2]]): per valutarne le prestazioni servono entrambi i modelli.

## Connessioni

- [[transistore-mos]]: NMOS, struttura speculare.
- [[alpha-power-law]]: modello NMOS da cui si ottiene quello PMOS.
- [[strained-silicon]]: per il PMOS si usa compressione (SiGe), per l'NMOS trazione.
- [[conduzione-sottosoglia]]: inverter CMOS e $I_{OFF}$.
- [[invertitore-cmos]]: per la minore mobilità delle lacune il PMOS ha $W/L$ circa doppio per avere $R_P\approx R_N$ ([[Lez004-Richiami CMOS.pdf#page=12]]).
- [[ritardo-di-propagazione]]: il PMOS carica il carico durante $t_{pLH}$ ([[Lez004-Richiami CMOS.pdf#page=5]]).

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=29]], [[Lez003-MOS.pdf#page=30]], [[Lez003-MOS.pdf#page=31]], [[Lez003-MOS.pdf#page=32]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
_Aggiornato: 2026-09-24 — collegamenti alla Lez004 (logiche CMOS)_
