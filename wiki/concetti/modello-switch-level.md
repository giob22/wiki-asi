---
tipo: concetto
importanza_esame: alta
prerequisiti: ["ritardo-di-propagazione", "alpha-power-law"]
fonti_pdf: ["Lez004-Richiami CMOS.pdf#page=8", "Lez004-Richiami CMOS.pdf#page=9", "Lez004-Richiami CMOS.pdf#page=10", "Lez004-Richiami CMOS.pdf#page=11"]
---

# Modello "switch-level" (MOS come resistenza + interruttore)

## Definizione

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=8]]

Per **semplificare notevolmente lo studio dei ritardi di propagazione** si considera ogni MOS come la **serie di una resistenza equivalente e di un interruttore**: $R_N$ per l'NMOS, $R_P$ per il PMOS. L'interruttore è chiuso quando il MOS conduce e aperto quando è interdetto.

![[lez004-cmos-p8-switch-level.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=8]]: a sinistra il simbolo NMOS ⇒ resistenza $R_N$ in serie a un interruttore; a destra il simbolo PMOS (con il pallino sul gate) ⇒ resistenza $R_P$ in serie a un interruttore. La slide chiude con la domanda: «Come possiamo valutare i ritardi in questo modello "switch-level"?»*

## Formule

> 🧮 Formula chiave — ritardi ([[Lez004-Richiami CMOS.pdf#page=9]], [[Lez004-Richiami CMOS.pdf#page=10]]):
> $$t_{pLH} = 0.69\,R_P\,C\qquad\qquad t_{pHL} = 0.69\,R_N\,C$$

> 🧮 Formula chiave — resistenze equivalenti ([[Lez004-Richiami CMOS.pdf#page=10]]):
> $$R_P = \frac{t_{pLH}}{0.69\,C}\simeq\frac{V_{DD}}{1.4\,B_P(V_{DD}-|V_{TP}|)^{\alpha_P}} = \frac{V_{DD}}{1.4\,I_{satp}}\qquad R_N = \frac{t_{pHL}}{0.69\,C}\simeq\frac{V_{DD}}{1.4\,B_N(V_{DD}-V_{TN})^{\alpha_N}} = \frac{V_{DD}}{1.4\,I_{satn}}$$

| Simbolo | Significato | Unità |
|---|---|---|
| $R_P$, $R_N$ | resistenze equivalenti di PMOS e NMOS in conduzione | Ω |
| $C$ | capacità di carico | F |
| $I_{satp}$, $I_{satn}$ | correnti di saturazione con $\lvert V_{GS}\rvert = V_{DD}$ (senza λ) | A |
| 0.69 | $\ln2$ | — |
| 1.4 | $2\cdot0.69 = 1.38$ arrotondato | — |

> ℹ️ In [[Lez004-Richiami CMOS.pdf#page=10]] il denominatore di $R_N$ è scritto con «$V_T$»: è la soglia dell'NMOS, $V_{TN}$, come nella formula di $t_{pHL}$ della stessa slide.

**Conclusione della lezione** ([[Lez004-Richiami CMOS.pdf#page=10]], [[Lez004-Richiami CMOS.pdf#page=11]]): **le $R$ sono inversamente proporzionali a $B$, e quindi a $W/L$.** In definitiva, **per la stima analitica dei ritardi di propagazione si possono assimilare i MOS a resistenze, i cui valori sono inversamente proporzionali alle $W/L$ dei dispositivi.**

## Derivazioni

### Derivazione — Carica RC: $t_{pLH} = R_PC\ln2 = 0.69R_PC$
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=9]] (la soluzione $v_O(t)$ è data senza passaggi)
**Si parte da:** transizione basso → alto. Il PMOS acceso diventa $R_P$ verso $V_{DD}$, l'NMOS spento un interruttore aperto; resta un circuito RC con $v_O(0) = 0$.

![[lez004-cmos-p9-rc-carica.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=9]]: invertitore con $C_L$ e circuito con solo $M_P$ (gate a massa) ⇒ circuito equivalente: $V_{DD}$ – resistenza $R_P$ – nodo $v_O$ – condensatore $C$ verso massa.*

$$
\begin{aligned}
C\frac{dv_O}{dt} &= \frac{V_{DD}-v_O}{R_P} && \text{KCL: corrente in } R_P = \text{corrente in } C \quad(🧩)\\
\frac{dv_O}{V_{DD}-v_O} &= \frac{dt}{R_PC} && \text{separo le variabili}\quad(🧩)\\
-\ln\frac{V_{DD}-v_O}{V_{DD}} &= \frac{t}{R_PC} && \text{integro da } 0 \text{ (con } v_O = 0\text{) a } t\quad(🧩)\\
v_O(t) &= V_{DD}\left(1-e^{-t/R_PC}\right) && \text{esponenziale, p.9}\\
v_O(t_{pLH}) &= V_{DD}\left(1-e^{-t_{pLH}/R_PC}\right) = \frac{V_{DD}}{2} && \text{definizione di } t_{pLH}\text{ (ingresso a gradino in } t=0)\\
e^{-t_{pLH}/R_PC} &= \frac12 && \text{divido per } V_{DD}\text{, isolo l'esponenziale}\\
t_{pLH} &= R_PC\,\ln2 = 0.693\,R_PC\approx0.69\,R_PC && \text{logaritmo naturale di entrambi i membri}
\end{aligned}
$$
> ℹ️ Nella slide «$\log(2)$» è il **logaritmo naturale**: $\ln2 = 0.6931$, mentre $\log_{10}2 = 0.301$ non darebbe 0.69.

**$t_{pHL}$** (🧩, simmetrico): scarica da $V_{DD}$ attraverso $R_N$, $v_O(t) = V_{DD}e^{-t/R_NC}$; ponendo $v_O = V_{DD}/2$ si ottiene $e^{-t_{pHL}/R_NC} = 1/2$, quindi $t_{pHL} = 0.69R_NC$.
**Sanity check:** $R\cdot C$ ha le dimensioni di un tempo (Ω·F = s) ✓. $t_p < RC$ perché $V_{DD}/2$ è raggiunto prima della costante di tempo (a $t = RC$ si è al 63 %) ✓.
**Ipotesi:** ingresso a gradino ideale; $R$ costante durante il transitorio; nessuna corrente nel MOS spento.

![[grafico-rc-carica-scarica.svg]]
*🧩 Grafico mio dalle formule di [[Lez004-Richiami CMOS.pdf#page=9]]: carica (blu) e scarica (arancio) normalizzate, asse dei tempi in unità di $RC$. Le due curve attraversano $V_{DD}/2$ a $t = \ln2\cdot RC = 0.693\,RC$. La freccia mostra anche il tempo di salita 10 %→90 % dello stesso transitorio, $RC\ln9\approx2.2\,RC$ ([[tempi-di-salita-e-discesa]]).*

### Derivazione — $R_P = V_{DD}/(1.4\,I_{satp})$
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=10]] («utilizzando le due relazioni appena ottenute e quelle derivate in precedenza con il modello α-power»)
**Si parte da:** $t_{pLH} = 0.69R_PC$ (switch-level) e $t_{pLH}\simeq C\,(V_{DD}/2)/[B_P(V_{DD}-|V_{TP}|)^{\alpha_P}]$ ([[ritardo-di-propagazione]], p.7). Le due stime devono dare lo stesso ritardo.

$$
\begin{aligned}
R_P &= \frac{t_{pLH}}{0.69\,C} && \text{inverto } t_{pLH} = 0.69R_PC\\
    &\simeq \frac{1}{0.69\,C}\cdot C\,\frac{V_{DD}/2}{B_P(V_{DD}-|V_{TP}|)^{\alpha_P}} && \text{sostituisco } t_{pLH}\text{ α-power}\\
    &= \frac{V_{DD}}{2\cdot0.69\,B_P(V_{DD}-|V_{TP}|)^{\alpha_P}} && C \text{ si semplifica; } \tfrac{1}{2}\text{ al denominatore}\\
    &= \frac{V_{DD}}{1.38\,B_P(V_{DD}-|V_{TP}|)^{\alpha_P}} \approx \frac{V_{DD}}{1.4\,B_P(V_{DD}-|V_{TP}|)^{\alpha_P}} && 2\cdot0.69 = 1.38\approx1.4\\
    &= \frac{V_{DD}}{1.4\,I_{satp}} && I_{satp} = B_P(V_{DD}-|V_{TP}|)^{\alpha_P}
\end{aligned}
$$
Allo stesso modo $R_N = V_{DD}/(1.4\,I_{satn})$.

**Osservazioni** (🧩):
- **$C$ si semplifica**: $R$ è una proprietà del **solo dispositivo** (e di $V_{DD}$), non del carico. Per questo ha senso associare a ogni MOS una resistenza fissa.
- **Arrotondamento**: 1.4 invece di 1.38 introduce un errore dell'1.4 % su $R$.
- $R\approx V_{DD}/(1.4\,I_{sat})$ è circa la metà del rapporto $V_{DD}/I_{sat}$: è una resistenza "media" scelta perché il transitorio RC arrivi a $V_{DD}/2$ nello stesso tempo della carica a corrente costante (grafico nella pagina [[ritardo-di-propagazione]]).

**Numeri** ([[Lez004-Richiami CMOS.pdf#page=16]]): $V_{DD}$ = 1 V, $I_{satn}$ = 100 µA ⇒ $R_N = 1/(1.4\cdot10^{-4}) = 7143\ \Omega\approx7.1$ kΩ (svolto in [[ritardo-switch-level]]).

### Derivazione — $R\propto 1/(W/L)$
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=10]]
$$
R = \frac{V_{DD}}{1.4\,B(V_{DD}-|V_T|)^\alpha},\qquad B\propto\frac WL\ \Longrightarrow\ R\propto\frac{1}{B}\propto\frac{L}{W}
$$
($B\propto W/L$: [[Lez003-MOS.pdf#page=28]].)
Con $L$ fissata al minimo della tecnologia ([[dimensionamento-dei-dispositivi]]), **$R\propto1/W$**: un MOS largo $kW$ ha resistenza $R/k$ (🧩, è la regola usata in tutti gli esempi successivi).

## Spiegazione

- Il modello trasforma il calcolo del ritardo in un **problema RC**: basta conoscere $R$ del cammino che conduce e $C$ del nodo.
- Le resistenze si combinano con le regole di serie/parallelo. Nelle [[porte-cmos-complesse]] si valuta il **caso peggiore** (cammino con più MOS in serie e un solo ramo acceso: [[dimensionamento-porte-complesse]]).
- Il valore 0.69 viene dall'esponenziale. La $R$ equivalente, invece, viene tarata sulla corrente di saturazione: i due modelli concordano **per costruzione** sul ritardo a $V_{DD}/2$, non sulla forma d'onda.

> 🎯 Esame: disegnare il modello; ricavare $t_{pLH} = 0.69R_PC$ dall'esponenziale; ricavare $R = V_{DD}/(1.4\,I_{sat})$ confrontando con la stima a corrente costante; spiegare perché $R\propto L/W$.

## Perché importa

È lo strumento di calcolo di tutta la lezione: simmetria dell'invertitore ([[invertitore-cmos]]), dimensionamento ([[dimensionamento-dei-dispositivi]], [[dimensionamento-porte-complesse]]), esempi numerici ([[ritardo-switch-level]]) e [[fo4]].

## Connessioni

- [[ritardo-di-propagazione]]: definizioni e stima a corrente costante da cui si ricava $R$.
- [[alpha-power-law]]: fornisce $I_{sat}$, e $B\propto W$ dà $R\propto1/W$.
- [[capacita-di-carico]]: la $C$ del prodotto $RC$.
- [[tempi-di-salita-e-discesa]]: lo stesso transitorio RC dà $t_{RISE}\approx2.2RC$.
- [[electrical-effort]]: $t_p = 0.69R_oC_L$ riscritto come $t_{p0}h$; con il metodo a effort $R$ non serve più esplicitamente ([[Lez005-effort.pdf#page=3]], [[lezione5_appunti_a_mano.pdf#page=1]]).

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=8]], [[Lez004-Richiami CMOS.pdf#page=9]], [[Lez004-Richiami CMOS.pdf#page=10]], [[Lez004-Richiami CMOS.pdf#page=11]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-09-28 — collegamenti alla Lez005 (electrical & logical effort)_
