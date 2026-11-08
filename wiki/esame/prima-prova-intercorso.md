---
tipo: esercizio
argomento: prima prova intercorso — esercitazione del 05/11/2026 (porte complesse, effort, interconnessioni, ripetitori)
difficoltà: media
---

# Prima prova intercorso — esercitazione del 05/11/2026

Questa pagina spiega uno ad uno gli esercizi dell'esercitazione del 05/11/2026, che sono i contenuti della prima prova intercorso. Fonte: i tuoi appunti manoscritti ✍️ (PDF `Architettura Dei Sistemi Integrati.pdf`, 2 pagine, scaricato in Downloads). Ogni esercizio riporta in alto la porzione degli appunti da cui è tratto.

> 📄 Fonte: appunti manoscritti ✍️, pp. 1–2. Il disegno iniziale della lezione del 03/11/2026 (chip con memoria, processore e PLL, «clock fast / clock lento») precede l'esercitazione e **non** è trattato qui.

Convenzioni usate: ✍️ = dato letto dagli appunti (da verificare sulla grafia), 🧩 = passaggio che ho espanso io, ❓ = punto della grafia o dei dati non sicuro. I concetti di partenza sono in [[lez004-richiami-cmos]], [[lez005-effort]], [[lez005-appunti-a-mano]] e [[ripasso-porte-ritardi-memorie-interconnessioni]] (§20–22, che riassume la Lezione 8 sulle interconnessioni).

---

## Le tipologie di esercizio

| # | Tipologia | Esercizio | Cosa si chiede | Strumenti |
|---|---|---|---|---|
| A | **Dimensionamento di una porta complessa** e logical effort dei suoi ingressi | Es. 1 | larghezze dei MOS; $g$ di ogni ingresso; come collegare i MOS per favorire un ingresso | resistenza equivalente uguale a quella dell'invertitore di riferimento, caso peggiore; $g = C_{in}/C_{go}$ |
| B | **Ritardo di un cammino** con il metodo dell'effort (anche con fili e percorsi multipli) | Es. 2 | $t_p$ da ingresso a carico | $t_p = t_{p0}\,g\,h$, $t_{p0} = 0.69\,R_oC_{go}$ |
| C | **Ritardo di una rete di interconnessioni ramificata** | Es. 3 | $R_i$ e $C_i$ dei segmenti, circuito equivalente, ritardo con Elmore; anche domande «inverse» | $R = R_\square\,L/W$, $C = c\,L$, modello a π, Elmore |
| D | **Dimensionamento ottimo di un cammino** (con tre varianti) | Es. 4 | $F$, $f_{opt}$, taglia delle celle; poi dimensionamento bloccato, interconnessione + buffer, percorsi multipli | $F = G\,H$, $f_{opt} = F^{1/n}$ |
| E | **Convenienza dei ripetitori** (repeater) su una linea lunga | Es. 5 | se conviene inserire un ripetitore, anche con una diramazione corta | $\tfrac12R_TC_T > 2\,R_{driver}C_L$ |

I tipi A e B richiedono il metodo dell'effort; C ed E richiedono il modello dei fili; D combina i due (e nelle sue varianti compaiono sia i fili sia le diramazioni).

---

## Esercizio 1 — Dimensionamento di una porta complessa (tipologia A) ✍️ p.1

![[prova-intercorso-p1-es1.png]]
*Appunti, p.1: la porta $Y_3$, il suo schema a MOS e il «esempio di domanda».*

**Traccia (dagli appunti).** Si considera la porta
$$Y_3 = \overline{(A_3 + B_3)\cdot(C_3 + D_3)}$$
(una porta AND-OR-INVERT con due somme in prodotto, cioè un OAI22). I MOS sono dimensionati come segue: **4$W_o$** i PMOS e **2$W_o$** gli NMOS. Si chiede il logical effort dei quattro ingressi, e come collegare i MOS «per privilegiare $C_3$».

### Costruzione delle due reti
La porta è completa: la rete di pull-down (NMOS) e quella di pull-up (PMOS) sono duali.

- **Pull-down:** l'uscita è 0 quando $(A+B)(C+D) = 1$. Ogni somma è un **parallelo** di due NMOS, e il prodotto è la **serie** dei due gruppi: $(A\parallel B)$ in serie a $(C\parallel D)$. È lo schema disegnato in basso negli appunti.
- **Pull-up:** per dualità, ogni **parallelo** diventa una **serie**: $(A \text{ serie } B)$ in parallelo a $(C \text{ serie } D)$. È lo schema in alto.

### Derivazione — dimensionamento
**Si parte da:** il criterio di [[lez004-richiami-cmos]] (Lez004 pp. 25–28): la porta deve avere, nel **caso peggiore**, la stessa resistenza equivalente $R_o$ dell'invertitore di riferimento (NMOS $W_o$, PMOS $2W_o$), e $R \propto 1/W$.

$$
\begin{aligned}
\text{NMOS:}\quad & \text{cammino peggiore} = 2\text{ NMOS in serie} \;\Rightarrow\; R_{N} = \tfrac{R_o}{2} \;\Rightarrow\; W_N = 2\,W_o && \text{(un NMOS di riferimento ha } W_o\text{)}\\
\text{PMOS:}\quad & \text{cammino peggiore} = 2\text{ PMOS in serie} \;\Rightarrow\; R_{P} = \tfrac{R_o}{2} \;\Rightarrow\; W_P = 2\cdot 2W_o = 4\,W_o && \text{(un PMOS di riferimento ha } 2W_o\text{)}
\end{aligned}
$$

**Ipotesi:** $L$ minima per tutti, mobilità del PMOS pari a metà di quella dell'NMOS (da cui il $2W_o$ di partenza del PMOS).

### Derivazione — logical effort $g$
**Si parte da:** $g = C_{in}/C_{go}$ con $C_{go} = 3\,C'_{ox}W_oL$ (Lez005 p.7, vedi [[lez005-effort]]). La capacità d'ingresso di un ingresso è la somma dei gate dei MOS che esso pilota.

$$
\begin{aligned}
C_{in,A} &= C'_{ox}L\,(W_N + W_P) && \text{l'ingresso } A \text{ pilota un NMOS e un PMOS}\\
&= C'_{ox}L\,(2W_o + 4W_o) = 6\,C'_{ox}W_oL && \text{sostituisco le larghezze}\\
g_A &= \frac{6\,C'_{ox}W_oL}{3\,C'_{ox}W_oL} = 2 && \text{divido per } C_{go}
\end{aligned}
$$

Per simmetria della struttura vale lo stesso per $B$, $C$ e $D$:
$$g_{A_3} = g_{B_3} = g_{C_3} = g_{D_3} = 2$$
(così scrivono gli appunti). **Sanity check:** un OAI22 ha due MOS in serie sia nel pull-up sia nel pull-down, quindi è «più pesante» di una NAND2 ($g = 4/3$) e di una NOR2 ($g = 5/3$), coerente con $g = 2$.

### La «domanda esempio»: come collego i MOS per privilegiare $C_3$?
Gli appunti riportano la domanda (in giallo) e accanto disegnano una coppia di MOS, un PMOS $2W_o$ sopra e un NMOS $W_o$ sotto, con i gate collegati a un unico filo. ❓ La risposta non è scritta e il disegno somiglia all'invertitore di riferimento: non è chiaro come vada letto.

> 🧩 Ipotesi di lettura (da confermare con il docente): «privilegiare $C_3$» vuol dire rendere $C_3$ l'ingresso **più veloce**. In una pila di MOS in serie conviene collegare all'ingresso privilegiato il MOS **più vicino all'uscita** (e non quello vicino a massa o all'alimentazione), perché quando quell'ingresso commuta per ultimo i nodi interni della pila sono già carichi o scarichi e deve muoversi solo la capacità d'uscita. Il disegno di fianco potrebbe servire a ricordare la porta di riferimento con cui si confronta la resistenza.

**Cosa tenere a mente per la prova:** è una domanda a risposta ragionata sul dimensionamento e sull'ordine dei MOS, non un calcolo.

---

## Esercizio 2 — Ritardo di propagazione di un cammino (tipologia B) ✍️ p.1

![[prova-intercorso-p1-es2.png]]
*Appunti, p.1: il cammino X → inverter 12× → $Y_1$ → $Y_2$ → $Y_3$ → $C_L$, con il percorso parallelo (giallo) e le interconnessioni.*

**Traccia (dagli appunti).** Il segnale parte da $X$, attraversa un invertitore **12×**, poi tre porte $Y_1$, $Y_2$, $Y_3$ tutte **3×**, e carica $C_L$.

| Dato ✍️ | Valore |
|---|---|
| ritardo intrinseco | $t_{p0} = 2.1\ \text{ps}$ ❓ (la cifra è poco leggibile; un ingrandimento a 800 dpi fa leggere più probabilmente **2.7** o 2.9: in questa grafia il «7» e il «9» sono simili) |
| carico finale | $C_L = 6\,C_{go}$ |
| nodi | $B_1$ = ingresso $B$ di $Y_1$; $A_2$ = ingresso $A$ di $Y_2$; $D_3$ = ingresso $D$ di $Y_3$ |

Sul nodo $A_2$ è disegnato anche un invertitore **1×**, con una linea gialla tratteggiata e la nota «potrebbero esserci percorsi multipli».

### Il ritardo del cammino
Il ritardo totale è la somma dei ritardi degli stadi attraversati (Lez005 p.15, vedi [[lez005-effort]]):
$$t_{p,X\to C_L} = t_{p,inv} + t_{p,Y_1} + t_{p,Y_2} + t_{p,Y_3}$$

### Derivazione — ritardo del primo stadio (l'invertitore)
**Si parte da:** $t_p = t_{p0}\,g\,h$ con $h = C_{carico}/C_{in}$ (Lez005 p.7).

$$
\begin{aligned}
t_{p,inv} &= t_{p0}\,g_{inv}\,h_{inv} && \text{definizione}\\
&= t_{p0}\cdot 1\cdot \frac{C_{in,Y_1}}{C_{in,inv}} && g_{inv}=1;\ \text{il carico è l'ingresso di } Y_1\\
&= t_{p0}\cdot\frac{g_{Y_1}\cdot 3\,C_{go}}{12\,C_{go}} && C_{in,Y_1} = g_{Y_1}\cdot 3\,C_{go} \text{ (porta 3×)},\ C_{in,inv} = 12\,C_{go}\\
&= t_{p0}\,\frac{g_{Y_1}}{4}
\end{aligned}
$$
È proprio la formula scritta negli appunti, con $g_{Y_1}$ al numeratore e $12\,C_{go}$ al denominatore.

### Derivazione — gli stadi $3\times$ (🧩 mia semplificazione)
Per una porta $3\times$ vale $C_{in} = 3\,g\,C_{go}$, quindi
$$f = g\,h = g\cdot\frac{C_{carico}}{3\,g\,C_{go}} = \frac{C_{carico}}{3\,C_{go}}$$
cioè **l'effort di uno stadio 3× dipende solo dal carico e non dal proprio $g$**. Si ottiene:

$$
\begin{aligned}
f_{Y_1} &= \frac{C_{in,Y_2}\,[+\,C_{go}]}{3\,C_{go}} = g_{Y_2}\,\Bigl[+\tfrac13\Bigr] && \text{il termine tra parentesi c'è solo se l'invertitore 1× è collegato a } A_2\\
f_{Y_2} &= \frac{C_{in,Y_3}}{3\,C_{go}} = g_{Y_3} && \text{il carico è l'ingresso } D_3 \text{ di } Y_3\\
f_{Y_3} &= \frac{6\,C_{go}}{3\,C_{go}} = 2 && \text{carico } C_L = 6C_{go}\\
\end{aligned}
$$
$$t_{p,X\to C_L} = t_{p0}\left[\frac{g_{Y_1}}{4} + g_{Y_2} + \Bigl(\tfrac13\Bigr) + g_{Y_3} + 2\right]$$

I valori di $g_{Y_1}$, $g_{Y_2}$, $g_{Y_3}$ non sono dati negli appunti: dipendono dal tipo di porta (tabella di Lez005 p.8). 🧩 Il nome del nodo $D_3$ coincide con un ingresso della porta dell'Es. 1 (dove $g_D = 2$); se $Y_3$ fosse quella porta, l'ultimo stadio varrebbe $t_{p0}\,g\,h = 2\,t_{p0}$ comunque, perché $f_{Y_3} = 2$ non dipende da $g$.

**Sanity check:** per un cammino di 4 stadi con effort dell'ordine di 1–2 per stadio ci si aspetta un ritardo di pochi $t_{p0}$, quindi di alcuni ps: coerente con $t_{p0} \approx 2$ ps.

### Le due complicazioni segnalate negli appunti

**1. Percorsi multipli** (nota gialla: «potrebbero esserci percorsi multipli»). L'invertitore 1× collegato al nodo $A_2$ è una **diramazione**: la sua capacità d'ingresso $C_{go}$ si somma al carico di $Y_1$ (il termine $+\tfrac13$ sopra) e crea un secondo cammino fino a $D_3$. Il ritardo del cammino complessivo è quello del **cammino più lento** tra i due, cioè il percorso critico (vedi l'Es. 4, variante «percorsi multipli»).

**2. Interconnessioni** («potrebbero esserci le interconnessioni», con $C_{w,Y_1}$ sul filo tra l'invertitore e $Y_1$). Se il filo è corto e la sua resistenza è trascurabile rispetto a quella del driver, basta **sommare la sua capacità al carico**:
$$h_{inv} = \frac{C_{in,Y_1} + C_{w,Y_1}}{12\,C_{go}}$$
(è il trattamento della Lezione 8, esempio 1, riportato in [[ripasso-porte-ritardi-memorie-interconnessioni]] §21). Se il filo è lungo si passa ai metodi dell'Es. 3 e ci serve la resistenza del driver. Gli appunti la ricavano dal ritardo intrinseco:
$$
\begin{aligned}
t_{p0} &= 0.69\,R_o\,C_{go} && \text{definizione di ritardo intrinseco (Lez005 p.4)}\\
R_o &= \frac{t_{p0}}{0.69\,C_{go}} && \text{«so la resistenza del driver»}
\end{aligned}
$$
dove $R_o$ è la resistenza dell'invertitore di riferimento. 🧩 Per l'invertitore 12× la resistenza è $R_o/12$, perché $R \propto 1/W$.

**Ipotesi:** ingressi con commutazione istantanea, capacità parassite interne alle porte trascurate (Lez005 pp. 11–12), $g$ dei pin come da tabella.

---

## Esercizio 3 — Rete di interconnessioni con diramazioni (tipologia C) ✍️ p.1

![[prova-intercorso-p1-es3.png]]
*Appunti, p.1: la rete $L_1, L_2, L_3$ e il suo circuito equivalente.*

**Traccia (dagli appunti).** La porta $Y_1$ (**3×**) pilota un filo $L_1$ che si divide in un ramo $L_2$ verso la porta $Y_2$ (**3×**, con carico $C_L$) e un ramo $L_3$ verso un invertitore **1×**.

| Dato ✍️ | Valore |
|---|---|
| resistenza di strato | $R_\square = 0.1\ \Omega/\text{□}$ |
| capacità per unità di lunghezza | $c_{unit} = 0.1\ \text{fF/}\mu\text{m}$ ❓ |
| lunghezze | $L_1 = 10$, $L_2 = 100$, $L_3 = 300$ (scritte «mm», ma vedi sotto) |
| larghezza del filo | $W_{metal} = 50$ ❓ |
| resistenza del driver | $R_o/3 = 3.3\ \text{k}\Omega$ (quindi $R_o = 10\ \text{k}\Omega$, driver $Y_1$ da 3×) |

> ❓ **Unità.** Dal calcolo di $R_1$ negli appunti (sotto) si ricava che la larghezza va letta come **50 nm** e le lunghezze in **µm** ($L_1 = 10\ \mu\text{m} = 10\,000\ \text{nm}$): è la scala della Lezione 8, dove $W = 40$ nm. Anche $c_{unit}$ andrebbe letta per µm. Rileggi gli appunti per confermarlo.

### Passo 1 — $R_i$ e $C_i$ di ogni segmento
**Si parte da:** $R = R_\square\,L/W$ (Lez008 p.19) e $C = c_{unit}\,L$.

$$
\begin{aligned}
R_1 &= R_\square\,\frac{L_1}{W} = R_\square\,\frac{10\,000\ \text{nm}}{50\ \text{nm}} = R_\square\cdot 200 = 0.1\cdot 200 = 20\ \Omega && \text{200 quadrati, come negli appunti}\\
R_2 &= R_\square\,\frac{100\ \mu\text{m}}{50\ \text{nm}} = 0.1\cdot 2000 = 200\ \Omega && 🧩 \text{ stesso calcolo, } L_2 = 10\,L_1\\
R_3 &= R_\square\,\frac{300\ \mu\text{m}}{50\ \text{nm}} = 0.1\cdot 6000 = 600\ \Omega && 🧩 \text{ stesso calcolo, } L_3 = 30\,L_1
\end{aligned}
$$

Per le capacità, con $c_{unit} = 0.1\ \text{fF/}\mu\text{m}$:
$$C_1 = 0.1\ \tfrac{\text{fF}}{\mu\text{m}}\cdot 10\ \mu\text{m} = 1\ \text{fF},\qquad C_2 = 10\ \text{fF},\qquad C_3 = 30\ \text{fF}\quad 🧩$$

> ❓ Gli appunti scrivono $C_1 = 0.1\,\text{fF/}\mu\text{m}\cdot 10\,\mu\text{m} = $ **10 fF**, che non torna con il prodotto (0.1 × 10 = 1). Può essere una svista del risultato, oppure $c_{unit}$ è 1 fF/µm. Con $c_{unit} = 1$ fF/µm si avrebbero $C_1 = 10$ fF, $C_2 = 100$ fF, $C_3 = 300$ fF. Va verificato sulla traccia originale.

### Passo 2 — Quali resistenze contano
Il driver ha $R_{DR} = R_o/3 = 3.3\ \text{k}\Omega$, mentre $R_1 = 20\ \Omega$:
$$\frac{R_1}{R_{DR}} = \frac{20\ \Omega}{3300\ \Omega} \approx 0.6\,\% \ll 20\,\%$$
quindi **$R_1$ si trascura** («si trascura», in arancione negli appunti). La soglia del 20 % è quella della Lezione 8 p.38 (vedi [[ripasso-porte-ritardi-memorie-interconnessioni]] §20). $R_2$ e $R_3$ valgono 200 e 600 Ω: sono **confrontabili** con $R_{DR}$ e si mantengono.

### Passo 3 — Il circuito equivalente
Ogni segmento si sostituisce con un **modello a π**: la resistenza $R_i$ al centro e **metà** della capacità $C_i/2$ a ciascun estremo. Nota blu negli appunti: «conviene il modello a π quasi sempre». 🧩 Perché: con il π i condensatori cadono sui **nodi estremi** (il giunto e i carichi), dove si sommano senza introdurre nodi interni.

Il circuito disegnato è:

- il driver $R_{DR}$ con $C_1/2$ in uscita;
- ($R_1$ trascurata) il **giunto**, con $C_1/2$ del primo segmento, $C_2/2$ e $C_3/2$ dei due rami;
- ramo 2: $R_2$, poi $C_2/2$ e il carico $C_{go}\cdot g_{Y_2}\cdot 3$ (ingresso della porta $Y_2$ da 3×, $C_{in,Y_2} = 3\,g_{Y_2}\,C_{go}$);
- ramo 3: $R_3$, poi $C_3/2$ e $C_{go}$ (ingresso dell'invertitore 1×).

### Passo 4 — Calcolo con l'Elmore delay
**Si parte da:** $\tau_i = \sum_k C_k\,R_{k,i}$ e $t_{p,i} \approx 0.69\,\tau_i$, con $R_{k,i}$ la **resistenza in comune** tra il cammino dal nodo $k$ e quello dal nodo $i$ fino all'ingresso (Lez008 pp. 25–27, [[ripasso-porte-ritardi-memorie-interconnessioni]] §20).

🧩 Per l'uscita all'ingresso di $Y_2$ (nodo di fine del ramo 2):

$$
\begin{aligned}
\tau_{Y_2} &= R_{DR}\Bigl(\tfrac{C_1}{2} + \tfrac{C_1}{2} + \tfrac{C_2}{2} + \tfrac{C_3}{2}\Bigr) + (R_{DR}+R_2)\Bigl(\tfrac{C_2}{2} + C_{in,Y_2}\Bigr) + R_{DR}\Bigl(\tfrac{C_3}{2} + C_{go}\Bigr) && \text{una riga per nodo: la } R \text{ in comune con } Y_2\\
&= R_{DR}\,\bigl(C_1 + C_2 + C_3 + C_{in,Y_2} + C_{go}\bigr) + R_2\Bigl(\tfrac{C_2}{2} + C_{in,Y_2}\Bigr) && \text{raccolgo } R_{DR}\ (R_1 \text{ trascurata})
\end{aligned}
$$
$$t_{p,Y_2} \approx 0.69\,\tau_{Y_2}$$

Sostituendo i valori ($R_{DR} = 3.3$ kΩ, $R_2 = 200\ \Omega$, $C_i$ come sopra, $C_{go}$ e $g_{Y_2}$ della traccia) si ottiene il ritardo fino a $Y_2$. 🧩 Il primo termine è molto più grande del secondo: il ritardo è dominato dalla **capacità totale vista dal driver**, come negli esempi della Lezione 8.

Per l'invertitore 1× vale lo stesso schema con il termine di ramo $R_3\,(C_3/2 + C_{go})$. **Ipotesi:** modello di Elmore a un solo polo, $R_1$ trascurata, nessun accoppiamento tra le linee.

### Cosa può essere chiesto (nota negli appunti)
- «**Possono esserci domande di ragionamento inverso**, ad es. trova la lunghezza $L_2$ tale che…»: si scrive $\tau$ o $t_p$ in funzione di $L_2$ (dato che $R_2 \propto L_2$ e $C_2 \propto L_2$, $\tau$ cresce con $L_2$ e il termine $R_2C_2/2$ con $L_2^2$) e si risolve per $L_2$ imponendo il vincolo del testo.

> 🧩 In formula, con $R_1$ trascurata e $C_{in,Y_2}=3\,g_{Y_2}C_{go}$, il ritardo è un **polinomio di secondo grado in $L_2$**:
> $$\tau_{Y_2}(L_2)=\underbrace{\frac{R_\square c_{unit}}{2W}}_{a}L_2^2+\underbrace{\Bigl(R_{DR}\,c_{unit}+\frac{R_\square\,C_{in,Y_2}}{W}\Bigr)}_{b}L_2+\underbrace{R_{DR}\,\bigl(C_1+C_3+C_{in,Y_2}+C_{go}\bigr)}_{c_0}$$
> (il termine in $L_2^2$ è $R_2C_2/2$, quelli lineari vengono da $R_{DR}C_2$ e da $R_2C_{in,Y_2}$). Se il testo fissa $\tau_{target}$ (o $t_p=0.69\,\tau$), si risolve $aL_2^2+bL_2+c_0-\tau_{target}=0$ e si tiene la radice positiva.
- «**Anche qui possono esserci diramazioni**» (nota arancione): il metodo non cambia, si aggiungono rami e si mantiene la regola della resistenza in comune.

**Procedura da ricordare** (negli appunti): calcolo $R_i$ e $C_i$ → circuito equivalente → considerazioni e semplificazioni → calcolo con Elmore.

---

## Esercizio 4 — Dimensionamento ottimo di un cammino (tipologia D) ✍️ p.1

![[prova-intercorso-p1-es4.png]]
*Appunti, p.1: la catena di full-adder con il calcolo di $F$ e le tre varianti.*

**Traccia (dagli appunti).** Un segnale $X$ attraversa un invertitore **5×** (dimensione fissa), poi **4 full-adder** in cascata (lungo il percorso del riporto), poi un invertitore **10×** che costituisce il carico.

| Dato ✍️ | Valore |
|---|---|
| logical effort dell'ingresso di riporto | $g_{C_{in}} = 2$ |
| capacità iniziale | $C_{iniziale} = 5\,C_{go}$ (invertitore 5×) |
| capacità finale | $C_{finale} = 10\,C_{go}$ (invertitore 10×) |

### Derivazione — effort complessivo $F$
**Si parte da:** $F = G\,H = \prod_i g_i \cdot \dfrac{C_{finale}}{C_{iniziale}}$ (Lez005 pp. 18–22, [[lez005-effort]]).

$$
\begin{aligned}
G &= g_{inv}\cdot\prod_{k=1}^{4} g_{C_{in}} = 1\cdot 2^4 = 2^4 && \text{4 full-adder con } g_{C_{in}}=2;\ \text{l'invertitore ha } g=1\\
H &= \frac{C_{finale}}{C_{iniziale}} = \frac{10\,C_{go}}{5\,C_{go}} = 2 && \text{carico finale su capacità d'ingresso del cammino}\\
F &= G\,H = 2^4\cdot 2 = 2^5 = 32 && \text{negli appunti: «}2^4\cdot 2 = 2^5\text{»}
\end{aligned}
$$

### Derivazione — effort per stadio
**Si parte da:** $f_{opt} = F^{1/n}$ (Lez005 p.24: minimo della somma a prodotto fisso).

Il numero di stadi è $n = 5$: l'invertitore 5× più i 4 full-adder. L'invertitore 10× **non si conta** (nota gialla «non si considera per $n$») perché è il **carico**, già incluso in $C_{finale}$.

$$f_{opt} = F^{1/5} = \sqrt[5]{2^5} = 2 \qquad \text{(sanity check: } 2^5 = 32 \text{ e } 2\cdot2\cdot2\cdot2\cdot2 = 32\text{)}$$

### Derivazione — taglia dei full-adder
Ogni stadio ha $f = 2$. Per il primo stadio, l'invertitore ($g = 1$):
$$h_{inv} = \frac{f}{g} = 2 \;\Rightarrow\; C_{in,FA_1} = h_{inv}\cdot C_{in,inv} = 2\cdot 5\,C_{go} = 10\,C_{go}$$
Gli appunti lo scrivono come $C_{in,FA_1} = 2\,C_{go}\cdot 5$ e lo uguagliano alla capacità d'ingresso del full-adder di riferimento (1×) per la taglia (*size*):
$$
\begin{aligned}
C_{in,FA_1} = 2\,C_{go}\cdot 5 &= C_{in,FA}\cdot C_{go}\cdot \text{size} && C_{in,FA} \text{ = capacità del FA 1× in unità di } C_{go}\\
\text{size} &= \frac{10}{C_{in,FA}}
\end{aligned}
$$
🧩 Il full-adder 1× ha, sull'ingresso di riporto, $g_{C_{in}} = 2$ cioè $C_{in,FA} = 2\,C_{go}$, quindi **size = 10/2 = 5**: i full-adder sono tutti **5×**. 🧩 Verifica: ogni FA pilota il successivo con $h = C_{in,FA_{k+1}}/C_{in,FA_k} = 1$, quindi $f = g\,h = 2\cdot1 = 2$ ✓; l'ultimo FA pilota $10\,C_{go}$ su una propria capacità di $10\,C_{go}$, $h = 1$, $f = 2$ ✓. Ritardo del cammino: $T_p = t_{p0}\sum f = 5\cdot 2\,t_{p0} = 10\,t_{p0}$ (nel modello senza parassiti).

**Ipotesi:** nessuna diramazione, $g_{C_{in}} = 2$ costante, fili trascurabili, taglie libere (varianti sotto).

### Variante 1 — Dimensionamento bloccato
Nel disegno delle «variazioni possibili» sono presenti cinque full-adder $D_1,\dots,D_5$ (più un sesto con carico $C_L$) e il terzo, $D_3$, è evidenziato con linee rosse tratteggiate e la scritta **«dimensionamento bloccato»**. Negli appunti: «in caso di dimensionamento bloccato bisogna considerare i **sotto-percorsi**».

Se una cella ha taglia fissa, la sua capacità d'ingresso è un dato e **il cammino si spezza** in due parti da ottimizzare separatamente: la prima da $X$ fino all'ingresso di $D_3$, la seconda dall'uscita di $D_3$ fino a $C_L$. 🧩 Per ciascun sotto-percorso $k$ si ripete la procedura precedente con i **propri** $G_k$, $H_k$ e $n_k$, prendendo come $C_{finale}$ e $C_{iniziale}$ le capacità d'ingresso delle celle bloccate:
$$f_{opt,k} = F_k^{1/n_k},\qquad F_k = G_k\,H_k$$
Gli effort per stadio non sono più uguali fra tutti gli stadi, ma solo all'interno di ogni sotto-percorso.

### Variante 2 — Interconnessione che finisce su un buffer
Negli appunti: «potrebbe anche capitare il caso: percorso da ottimizzare → interconnessione che finisce su un **buffer** → percorso da ottimizzare».

Il buffer interrompe la continuità elettrica: il filo ha il suo ritardo (calcolato con i metodi dell'Es. 3) e **il percorso si spezza ancora in due** da ottimizzare separatamente, con la capacità del filo e del buffer che entra nel carico del primo tratto. 🧩 È lo stesso ragionamento dei sotto-percorsi della variante 1, applicato a un filo.

### Variante 3 — Percorsi multipli
Ripetendo la catena (invertitore 5×, quattro FA, invertitore 10×), il disegno aggiunge una **seconda strada**: dall'uscita dell'invertitore 5× parte un invertitore che rientra all'ingresso del quarto FA. Nota rossa: **«non vale più la produttoria»**, cioè la formula $F = \prod g_i\cdot C_{fin}/C_{in}$ non si può usare direttamente, perché c'è una diramazione e $H$ dipende dal dimensionamento (Lez005, sezione sul ripple-carry).

Cosa si fa (dagli appunti):

- **si ragiona sul percorso critico**, quello che «pesa di più sul ritardo»;
- l'invertitore del percorso parallelo va **confrontato con la rete di full-adder**:
  - se il suo ritardo è **maggiore** di quello della rete di full-adder, «si è sbagliato qualcosa»: il cammino critico non è più quello dei FA;
  - se ha **lo stesso ritardo** della rete di full-adder, **si ha meno glitching**.

🧩 Spiegazione del glitching: i due cammini si ricongiungono sullo stesso ingresso. Se arrivano a tempi molto diversi, l'uscita può commutare due volte (un impulso spurio) prima di assestarsi; se i ritardi sono bilanciati i due segnali arrivano insieme e l'impulso spurio non si forma.

---

## Esercizio 5 — Convenienza dei ripetitori (tipologia E) ✍️ p.2

![[prova-intercorso-p2-es5.png]]
*Appunti, p.2: il caso base e il caso particolare, con i dati e la condizione sui repeater.*

**Traccia (dagli appunti).** Due casi.

- **Caso base:** un invertitore 10× pilota, attraverso un filo di lunghezza $L_1$, un altro invertitore 10×.
- **Caso particolare:** lo stesso circuito con, in fondo al filo, una **diramazione** $L_2$ verso un invertitore **1×**. Nota arancione: la resistenza di $L_2$ è **trascurabile se $L_1 \gg L_2$**.

| Dato ✍️ | Valore |
|---|---|
| capacità dell'invertitore di riferimento | $C_{go} = 0.3\ \text{fF}$ |
| resistenza di strato | $R_\square = 0.1\ \Omega/\text{□}$ |
| capacità lineare | $c_{unit} = 0.1\ \text{fF}/\mu\text{m}$ ❓ |
| resistenza del driver | $R_{inv,driver} = 10\ \text{k}\Omega$ ❓ (è la resistenza dell'invertitore di riferimento: un 10× ha $R_o/10$) |
| larghezza del filo | $W_{metal} = 50$ ❓ (50 nm, come nell'Es. 3) |
| lunghezze | $L_1 = 500$, $L_2 = 2$ (µm ❓) |

### La condizione sul ripetitore
Gli appunti scrivono la condizione per la quale **conviene aggiungere repeater**:
$$\frac{R_T\,C_T}{2} > 2\,R_{DR}\,C_{in,inv}$$

Derivazione completa: Lez008 pp. 55–57 ([[ripasso-porte-ritardi-memorie-interconnessioni]] §22). Dimezzando la linea con un ripetitore uguale al driver, la differenza tra il ritardo finale e quello iniziale è:
$$\tau_{fin} - \tau_{in} = R_{driver}C_L - \frac{R_TC_T}{4}$$
Il ripetitore conviene se questa differenza è negativa:
$$R_{driver}C_L < \frac{R_TC_T}{4} \;\Longleftrightarrow\; \frac12\,R_TC_T > 2\,R_{driver}C_L$$
In parole: **il ritardo intrinseco della linea deve superare il doppio del ritardo del solo driver sul carico**. Qui $C_L = C_{in,inv}$, l'ingresso dell'invertitore ricevente.

### Calcolo — caso base 🧩
$$
\begin{aligned}
R_T &= R_\square\,\frac{L_1}{W} = 0.1\cdot\frac{500\ \mu\text{m}}{50\ \text{nm}} = 0.1\cdot 10^4 = 1000\ \Omega && \text{10 000 quadrati}\\
C_T &= c_{unit}\,L_1 = 0.1\ \tfrac{\text{fF}}{\mu\text{m}}\cdot 500\ \mu\text{m} = 50\ \text{fF}\\
\tfrac12 R_TC_T &= \tfrac12\cdot 1000\ \Omega\cdot 50\ \text{fF} = 25\ \text{ps} && 1\ \text{k}\Omega\cdot 50\ \text{fF} = 50\ \text{ps},\ \text{poi dimezzo}\\[4pt]
R_{DR} &= \frac{R_o}{10} = \frac{10\ \text{k}\Omega}{10} = 1\ \text{k}\Omega && \text{inverter 10×}\\
C_{in,inv} &= 10\,C_{go} = 10\cdot 0.3\ \text{fF} = 3\ \text{fF}\\
2\,R_{DR}\,C_{in,inv} &= 2\cdot 1\ \text{k}\Omega\cdot 3\ \text{fF} = 6\ \text{ps}
\end{aligned}
$$
$$25\ \text{ps} > 6\ \text{ps} \;\Rightarrow\; \text{conviene aggiungere un ripetitore}$$

### Calcolo — caso particolare 🧩
Il ramo $L_2 = 2\ \mu\text{m} \ll L_1$ ha resistenza trascurabile ($R_\square\cdot 2\ \mu\text{m}/50\ \text{nm} = 4\ \Omega$), ma la sua **capacità** è in fondo alla linea:
$$C_b = c_{unit}\,L_2 + C_{in,1\times} = 0.2\ \text{fF} + 0.3\ \text{fF} = 0.5\ \text{fF}$$
Se la si somma al carico nel criterio, $2\,R_{DR}(C_{in,inv}+C_b)=2\cdot1\ \text{k}\Omega\cdot3.5\ \text{fF}=7\ \text{ps}<25\ \text{ps}$: la conclusione non cambia. 🧩 Attenzione però: $C_b$ sta solo **in fondo**, mentre il ripetitore ha ancora ingresso $C_{in,inv}=3\ \text{fF}$. Con Elmore stadio per stadio il guadagno di un ripetitore è $\tfrac{R_TC_T}{4}+\tfrac{R_TC_b}{2}-R_{DR}C_{in,inv}=12.5+0.25-3=9.75\ \text{ps}$ (caso base $9.5\ \text{ps}$): la diramazione **aumenta** leggermente la convenienza, non la riduce. **Sanity check:** l'ordine di grandezza (decine di ps contro pochi ps) è quello degli esempi della Lezione 8 (p.60).

> ❓ Il valore di $R_{inv,driver}$ negli appunti non è chiaro: se fosse la resistenza del **driver 10×** stesso (10 kΩ), allora $2R_{DR}C_{in,inv} = 60$ ps $> 25$ ps e il ripetitore **non** converrebbe. Il risultato dipende da questa lettura, quindi va verificata sulla traccia.

🧩 **Numero ottimo di ripetitori** (non nelle note): $K^* = \sqrt{R_TC_T/(2R_{DR}C_L)}$ (Lez008 p.59). Con i numeri del caso base: $K^* = \sqrt{1000\cdot 50\,\text{fF}/(2\cdot 1000\cdot 3\,\text{fF})} = \sqrt{8.3} \approx 2.9 \to 3$.

**Ipotesi:** modello a una sola linea distribuita, ripetitori uguali al driver, $R_T$ che non è trascurabile rispetto a $R_{DR}$ ($1000\ \Omega$ contro $1000\ \Omega$).

---

## Cosa ricordare per la prova

1. **Porta complessa:** cammino peggiore in serie → larghezza moltiplicata per il numero di MOS in serie (partendo da $W_o$ per gli NMOS e $2W_o$ per i PMOS); $g$ = somma delle larghezze dei gate dell'ingresso diviso $3W_o$.
2. **Ritardo di un cammino:** $t_p = t_{p0}\,g\,h$ per stadio; $t_{p0} = 0.69\,R_oC_{go}$; fili corti → si somma la capacità al carico, fili lunghi → Elmore.
3. **Fili:** $R = R_\square L/W$, $C = c\,L$, modello a π, $R$ trascurabile se $\lesssim 20\,\%$ di $R_{driver}$.
4. **Ottimo:** $F = G\,H$, $f_{opt} = F^{1/n}$ con $n$ = stadi del cammino (carico escluso); con celle bloccate o buffer si spezza il cammino; con percorsi multipli non vale più il prodotto e si ragiona sul cammino critico.
5. **Ripetitore:** $\tfrac12R_TC_T > 2R_{driver}C_L$.

## Da verificare sulle tracce originali

- Es. 1: risposta alla domanda «come collego i MOS per privilegiare $C_3$».
- Es. 2: valore di $t_{p0}$ (2.1 o 2.7 ps) e tipo di porte $Y_1$, $Y_2$, $Y_3$ (servono i $g$).
- Es. 3: unità (µm / nm) e valore di $c_{unit}$ (il 10 fF di $C_1$ non torna con 0.1 × 10).
- Es. 5: significato di $R_{inv,driver}$ e unità di $W$, $L_1$, $L_2$.

_Aggiornato: 2026-11-05 — creata la pagina sulla prima prova intercorso_
_Aggiornato: 2026-11-05 — aggiunta la formula quadratica per le domande inverse dell'Es. 3 e la rilettura di $t_{p0}$ dell'Es. 2_
