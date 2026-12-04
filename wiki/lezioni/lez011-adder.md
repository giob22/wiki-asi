---
tipo: lezione
file_raw: "Lez011-adder.pdf"
lezione: 15
pagine: "1-67"
---

# Lezione 15 — Addizionatori (circuiti aritmetici)

> PDF: [[Lez011-adder.pdf]]. Il PDF contiene **slide** e **pagine di appunti scritti a mano** (✍️, da verificare sulla grafia): sono a mano le pp. 2–6 e 17, più le annotazioni a penna su alcune slide (pp. 28, 29, 43, 45, 46). **Qui si usano sempre i numeri di pagina del PDF.** Il numero stampato sulle slide è la pagina del PDF meno 5 fino a p.16 (p.7 = slide 2) e meno 6 da p.18 in poi (p.18 = slide 12).

La lezione affronta **quanto può essere veloce un addizionatore a $N$ bit**. Il **carry ripple** ha un ritardo proporzionale a $N$, perché il riporto attraversa un full-adder dopo l'altro. Le architetture della lezione riducono il ritardo, ciascuna con un prezzo in area:
- **carry select** e **carry skip**: ritardo proporzionale a $\sqrt N$;
- **carry lookahead** nella forma **parallel prefix**: ritardo proporzionale a $\log_2 N$;
- gli addizionatori **multi-operando** con la tecnica **carry-save**, per sommare più di due numeri.

Nelle slide i ritardi sono $t_a$ (full-adder) e $t_m$ (multiplexer); negli appunti a mano gli stessi si chiamano $T_{FA}$ e $T_{MUX}$ (o $T_M$). Il numero totale di bit è $N$ (o $n$), il numero di bit per blocco $M$, il numero di blocchi $P$, con $N = P\cdot M$.

**Argomenti dichiarati a p.7 (slide 2).** Addizionatori: carry ripple (ritardo $\propto N$), carry select ($\propto\sqrt N$), carry skip ($\propto\sqrt N$), carry lookahead ($\propto\log N$), multi-operando (carry-save). Moltiplicatori: a matrice (*array multipliers*) carry-ripple e carry-save, pipelined, veloci ad albero (Wallace, Dadda). **I moltiplicatori non sono trattati in questo PDF**: sono nella Lezione 16, [[lez012-multiplier]].

---

## 1. Il carry ripple, il termine di paragone (pp. 2 e 6)

✍️ Appunti di p.2. Il carry ripple è una catena di full-adder: $A=\{a_3,a_2,a_1,a_0\}$, $B=\{b_3,b_2,b_1,b_0\}$, il riporto $c_i$ esce da un FA ed entra nel successivo, le somme $s_i$ escono da ciascun FA.

![[lez011-adder-p2-appunti-carry-ripple-e-carry-select.png]]
*p.2: appunti a mano su carry ripple e carry select.*

L'autore lo usa **«come termine di paragone per diverse architetture»** e annota: **non esiste l'ottimo, dipende dal progetto**. Per un adder a $N$ bit scrive tre grandezze:

| Grandezza | Formula | Commento negli appunti |
|---|---|---|
| ritardo | $t_p = N\,T_{FA}$ | «non è male, ma esiste sicuramente un'architettura più scalabile» |
| area | $A = N\,A_{FA}$ | $N$ volte l'area del singolo FA: **buona, perché scala linearmente con l'informazione** |
| potenza | $P \simeq N\,P_{FA}$ | «dobbiamo portare in conto anche la dissipazione delle interconnessioni» |

> ❓ Negli appunti il numero di bit è scritto con una lettera che somiglia a una $m$ in tutte le formule; nel contesto (carry ripple a $N$ bit) è il numero totale di bit, che qui si indica con $N$.

---

## 2. Adder a selezione del riporto, carry select (pp. 8–13)

### La struttura (p.9, slide 4)

L'addizionatore a $N$ bit è diviso in $P$ **blocchi** da $M$ bit, con $N = P\cdot M$. Esempio della slide: $N=16$, $P=4$ blocchi da $M=4$ bit.
- Il **primo blocco** è un adder carry-ripple a $M=4$ bit.
- Ogni **blocco successivo** contiene **due adder carry-ripple** da $M$ bit, uno con $C_{in}=1$ e uno con $C_{in}=0$ (nel disegno, il «1» e la massa), più dei **multiplexer**.
- Il multiplexer sceglie, in base al **riporto uscente dal blocco precedente**, quale dei due risultati è quello giusto: somme e riporto uscente.

![[lez011-adder-p9-carry-select-struttura.png]]
*p.9: $N=16$ in quattro blocchi da 4 bit; i blocchi dopo il primo hanno due adder (uno con $C_{in}=1$, uno con $C_{in}=0$) e i mux.*

I due adder di ogni blocco **calcolano in parallelo** al blocco precedente, perché non aspettano nessun riporto: partono entrambi all'istante 0 con un riporto in ingresso fissato.

### Il ritardo (pp. 10–11, slide 5–6)

Con $t_a$ e $t_m$ i ritardi del full-adder e del multiplexer:
- il riporto in uscita dal **primo blocco** è pronto al tempo $M\,t_a$ (attraversa $M$ full-adder);
- le **somme e il riporto in uscita dal secondo blocco** sono pronti al tempo $M\,t_a + t_m$: i due adder del blocco hanno finito a $M\,t_a$, il select (cioè il riporto del primo blocco) arriva a $M\,t_a$ e il mux aggiunge $t_m$;
- le somme e il riporto del **terzo blocco** sono pronti a $(M\,t_a + t_m) + t_m = M\,t_a + 2\,t_m$: i dati del blocco erano pronti a $M\,t_a$, ma il select arriva solo a $M\,t_a + t_m$.

![[lez011-adder-p10-carry-select-ritardo.png]]
*p.10: i tempi di disponibilità blocco per blocco.*

Il ritardo massimo si ha per la **somma e il riporto dell'ultimo blocco**:

> 🧮 $$T = M\,t_a + (P-1)\,t_m$$

![[lez011-adder-p11-carry-select-cammino-critico.png]]
*p.11: il cammino critico (in verde) attraversa un solo carry-ripple da $M$ bit e poi i $P-1$ multiplexer.*

### Ottimizzazione di $M$ e $P$ (pp. 12–13, slide 7–8)

**Domanda:** dato $N$, quali $M$ e $P$ minimizzano $T$? Si sostituisce $M = N/P$ e si deriva rispetto a $P$.

> 📄 Fonte: derivazione sulla slide di p.12. Qui scritta passo per passo.

$$
\begin{aligned}
t(p) &= \frac{n}{p}\,t_a + (p-1)\,t_m && \text{sostituzione } M=n/p\\
\frac{dt}{dp} &= -\frac{n\,t_a}{p^2} + t_m = 0 && \text{derivata}\\
p^* &= \sqrt{\frac{n\,t_a}{t_m}} \;\Rightarrow\; m^* = \frac{n}{p^*} = \sqrt{\frac{n\,t_m}{t_a}} && \text{punto stazionario}\\
t^* &= m^*t_a + (p^*-1)t_m = \sqrt{n\,t_a t_m} - t_m + \sqrt{n\,t_a t_m} = 2\sqrt{n\,t_a t_m} - t_m && \text{perché } m^*t_a = p^*t_m = \sqrt{n\,t_a t_m}
\end{aligned}
$$

> 🧩 Derivazione mia: la derivata seconda $2\,n\,t_a/p^3$ è positiva, quindi il punto stazionario è un **minimo**.

Il ritardo è **proporzionale alla radice di $N$**. Il miglioramento rispetto al carry ripple è **sensibile quando $N$ è sufficientemente elevato**.

**Esempio (p.13):** $t_m = t_a/2$, $n=32$.
$$p^*=\sqrt{\frac{32\,t_a}{t_a/2}}=\sqrt{64}=8,\qquad m^*=\frac{32}{8}=4,\qquad t^*=2\sqrt{32\cdot t_a\cdot\tfrac{t_a}{2}}-\tfrac{t_a}{2}=2\cdot4\,t_a-0.5\,t_a=7.5\,t_a$$
Il carry ripple a 32 bit ha ritardo $32\,t_a$: il miglioramento è **di un fattore circa 4** ($32/7.5\approx4.3$).

**Prezzo da pagare:** l'**area** è circa **doppia** rispetto a un carry ripple (due adder per ogni blocco, tranne il primo).

✍️ Appunti di p.2 (parte bassa) e p.3 (in alto), gli stessi risultati con le sigle $T_{FA}$ e $T_M$:
- **1 mux:** $t_p = m\,T_{FA} + T_M$ (etichetta rossa «1 m»); **2 mux** (etichetta «2 m»): $t_p = m\,T_{FA} + 2\,T_M$, perché «sommo solo il $t_p$ dei multiplexer» (i due adder del blocco sono già pronti).
- Con $n$ il numero di bit da sommare, $p$ il numero di stadi e $m$ il numero di bit per stadio, $n = p\cdot m$ e $t_p = m\,T_{FA} + (p-1)\,T_M \simeq \dfrac{n}{p}\,T_{FA} + (p-1)\,T_M$.
- Derivando: $\dfrac{\partial t_p}{\partial p} = -\dfrac{n}{p^2}T_{FA} + T_M = 0\Rightarrow p^2 = \dfrac{n\,T_{FA}}{T_M}$, quindi $p_{opt} = \sqrt{\dfrac{n\,T_{FA}}{T_M}}$ e $m_{opt} = \dfrac{n}{p_{opt}} = \sqrt{\dfrac{n\,T_M}{T_{FA}}}$.
- ✍️ p.3: «posso calcolare il ritardo complessivo» $t_{p,opt} = \sqrt{\dfrac{n\,T_M}{T_{FA}}}\,T_{FA} + (p-1)\,T_M = \sqrt{n\,T_M T_{FA}} - T_M + \sqrt{n\,T_M T_{FA}} = 2\sqrt{n\,T_{FA}T_M} - T_M$.

---

## 3. Carry select migliorato, blocchi di dimensioni diverse (pp. 14–17 e appunti pp. 4, 17)

### L'idea (pp. 14–15, slide 9–10)

Si riduce ancora il ritardo **eliminando il vincolo che tutti i blocchi abbiano la stessa dimensione**. Esempio con $t_m = t_a = 1$ e tutti i blocchi da 4 bit.

![[lez011-adder-p14-select-migliorato-struttura-iniziale.png]]
*p.14: la struttura iniziale, tutti i blocchi da 4 bit.*

- Il segnale $C_8$ è disponibile al **tempo 5**. Tutti i segnali (select e i due adder) giungono **contemporaneamente** al mux che fornisce $C_8$.
- Si considera il multiplexer che genera $C_{12}$: il **select** è disponibile al tempo 5, mentre gli **altri due ingressi**, prodotti dai due adder carry-ripple, sono disponibili al **tempo 4**.
- **È possibile portare il terzo blocco da 4 a 5 bit senza peggiorare il ritardo**: un bit in più costa un $t_a$ ai dati, che passano da 4 a 5, proprio quando arriva il select.

![[lez011-adder-p15-select-migliorato-terzo-blocco.png]]
*p.15: il terzo blocco è da $m+1$ bit, con i tempi 4→5 sui dati.*

### Lunghezze ottimali (p.16, slide 11)

Per $t_m = t_a$ le lunghezze ottimali dei blocchi sono $m,\ m,\ m+1,\ m+2,\ m+3,\ \dots$ **In generale il numero di bit aggiuntivi per ogni blocco, a partire dal terzo, è dato da $t_m/t_a$.**

**Esempio (p.16):** adder da 64 bit con $t_m = t_a$.
- Soluzione iniziale: $p^*=m^*=8$, ritardo $= 8\,t_a + 7\,t_m = 15\,t_a$.
- Suddivisione ottimizzata: **$7,\ 7,\ 8,\ 9,\ 10,\ 11,\ 12$** (somma $64$, bastano 7 stadi). Ritardo $=7\,t_a + 6\,t_m = 13\,t_a$.

> 🧩 Derivazione mia (verifica dell'esempio): il riporto del primo blocco è pronto a 7; ogni mux aggiunge 1, quindi il select del blocco $j$ ($j\ge2$) arriva a $7 + (j-2)$ e i dati del blocco con $m_j$ bit sono pronti a $m_j$. Si ha attesa nulla se $m_j \le 7 + (j-2)$: dimensioni $7,7,8,9,10,11,12$. Il riporto finale esce a $7 + 6 = 13$.

> 🧩 Regola generale (derivata dai ragionamenti degli appunti, v. sotto): con $m_1$ i bit del primo blocco, il select del blocco $j\ge2$ arriva a $m_1t_a + (j-2)\,t_m$ e i dati sono pronti a $m_j t_a$; quindi, con bit interi,
> $$m_j = m_1 + \Big\lfloor (j-2)\,\frac{t_m}{t_a}\Big\rfloor$$
> Il secondo blocco, che ha il select al tempo $m_1t_a$, **non** può essere più grande del primo.

### ✍️ Il rapporto con i tempi di propagazione (pp. 4 e 17)

✍️ p.4: «Queste architetture possono essere migliorate sfruttando il ritardo dei MUX». Nel disegno, il segnale cerchiato in rosso (il select del secondo multiplexer) **arriva più in ritardo rispetto ai due ingressi del MUX**. Annotazioni in blu: «se $T_{FA}/T_{MUX}=1$ ⇒ posso aggiungere 1 bit» (a lato: «se $<1$ allora ne posso aggiungere 2»); «se $T_{FA} > T_{MUX}$ posso aggiungere un bit dopo diversi stadi».

![[lez011-adder-p4-appunti-miglioramento-select-e-skip.png]]
*p.4: il miglioramento del carry select (in alto) e l'analogo per il carry skip (in basso), con la distribuzione triangolare delle dimensioni.*

✍️ p.17 formalizza il ragionamento:
- «$T_{FA}/T_{MUX}$ mi permette di capire **quanti bit posso allungare uno stadio**»; $T_{MUX}$ è il «tempo di propagazione attraverso i MUX fino allo stadio in esame».
- «Ogni bit in più nell'addizionatore di uno stadio comporta un ritardo di $T_{FA}$ per gli ingressi del MUX dello stesso stadio. Quindi se il segnale di selezione del MUX arriva con un ritardo pari a quello di un $T_{MUX}$ ⇒ posso aggiungere un bit agli adder degli stadi successivi.»
- «Rispetto ai tempi di propagazione» si valuta $\dfrac{i\,T_{MUX}}{T_{FA}}$, **dove $i$ è lo stadio $i$-esimo**:

| $\dfrac{i\,T_{MUX}}{T_{FA}}$ | Cosa si può fare |
|---|---|
| $> 1$ | posso **sicuramente** aggiungere un bit agli adder dello stadio $i$-esimo |
| $< 1$ | **non** posso aggiungere bit allo stadio $i$-esimo: il select arriva **prima** dei dati del mux |
| $= 1$ | posso aggiungere **1 singolo bit** allo stadio $i$-esimo |

- «Quando aggiungo un bit allo stadio $i$-esimo, allora questa aggiunta è possibile per tutti gli stadi successivi.»

![[lez011-adder-p17-appunti-rapporto-tmux-tfa.png]]
*p.17: il rapporto $i\,T_{MUX}/T_{FA}$ e la regola per aggiungere bit allo stadio $i$.*

> 🧩 Lettura mia: $i$ conta quanti multiplexer ha già attraversato il select rispetto al riporto del primo blocco, quindi il primo stadio con margine (il terzo blocco, il mux cerchiato in rosso) ha $i=1$. Il margine accumulato è $i\,t_m$ e un full-adder in più costa $t_a$: il numero di bit aggiunti allo stadio $i$ rispetto al primo blocco è $\lfloor i\,t_m/t_a\rfloor$, in accordo con la regola generale di sopra. Con $t_m=t_a$ ogni stadio ha un bit in più del precedente.
> ❓ La slide a p.16 dice che i bit aggiuntivi per blocco sono $t_m/t_a$, gli appunti scrivono il rapporto invertito ($T_{FA}/T_{MUX}$ in un caso, $i\,T_{MUX}/T_{FA}$ nell'altro): le due letture coincidono solo con $i\,T_{MUX}/T_{FA}$, che è quella usata qui.

---

## 4. Generazione e propagazione del carry (pp. 19–21)

### Il full-adder con $p$ e $g$ (p.19, slide 13)

Si osserva la tabella di verità di un full-adder (ingressi $a, b, C_{in}$; uscita $C_{out}$) accanto a due nuovi segnali:
- $p = a\oplus b$ è il segnale di **propagazione** del riporto;
- $g = a\cdot b$ è il segnale di **generazione** del riporto.

![[lez011-adder-p19-full-adder-p-g.png]]
*p.19: tabella di verità con le colonne $p=a\oplus b$ e $g=a\cdot b$.*

Il riporto uscente è 1 se è attivo il segnale di generazione (**indipendentemente dal riporto entrante**) e inoltre se è attivo il segnale di propagazione **ed** il riporto entrante è 1:

> 🧮 $$C_{out} = p\,C_{in} + g\qquad\text{con}\qquad p\cdot g = 0$$

Perché $p\cdot g=0$: $p=1$ vuol dire $a\ne b$, $g=1$ vuol dire $a=b=1$; i due casi si escludono.

✍️ p.3: $g_i = a_i b_i$, $p_i = a_i\oplus b_i$, «l'and fra questi due è sempre zero». ✍️ p.5: $g_i=A_iB_i$ è il **carry** e **è un half-adder**; $p_i = A_i\oplus B_i$ è la **somma** (della coppia di bit).

### Il riporto in funzione di $g$ e $p$ (p.20, slide 14)

Si usa la relazione ricorsivamente, in un addizionatore a $N$ bit:
$$
\begin{aligned}
C_1 &= g_0 + p_0C_{in}\\
C_2 &= g_1 + p_1C_1 = g_1 + p_1g_0 + p_1p_0C_{in}\\
C_3 &= g_2 + p_2C_2 = g_2 + p_2g_1 + p_2p_1g_0 + p_2p_1p_0C_{in}\\
&\;\;\vdots
\end{aligned}
$$
Si riscrive $C_3$ in modo sintetico (con $[2:0]$ i bit da 2 a 0):

> 🧮 $$C_3 = G_{[2:0]} + P_{[2:0]}\,C_{in},\quad G_{[2:0]} = g_2 + p_2g_1 + p_2p_1g_0,\quad P_{[2:0]} = p_2p_1p_0$$

- $G_{[2:0]}$ è il **block generate** nei bit $2..0$: il riporto è stato **generato** da qualche bit del blocco e **propagato** fino all'uscita.
- $P_{[2:0]}$ è il **block propagate**: **tutti** i bit del blocco propagano.
- Poiché $g_i\cdot p_i=0$, risulta anche $G_{[2:0]}\cdot P_{[2:0]}=0$.

✍️ Appunti di p.3 sulla stessa formula, con $C_0$ al posto di $C_{in}$: $G_{[2:0]}$ «mi dice se il carry si è generato fra 0 e 2 e si è propagato», $P_{[2:0]}$ «mi dice che il carry si è propagato dall'inizio»; $G+P\,C_0$: «l'and fra questi è sempre zero ⇒ non possono mai essere contemporaneamente 1».

### Quando il riporto di un blocco dipende dal riporto entrante (p.21, slide 15)

Si considerano i bit da 0 a 2 come un unico blocco. Il riporto prodotto sarà 1 se:
- il carry **si genera nel blocco** ($G_{[2:0]}=1$), oppure
- il carry in ingresso è alto **ed** il carry **si propaga attraverso il blocco** ($P_{[2:0]}=1$).

**Nota importante:** il riporto prodotto dal blocco **dipende dal riporto entrante se e solo se $P_{[2:0]}=1$**; in questo caso il riporto uscente **coincide** con il riporto entrante. Se $P_{[2:0]}=0$ il riporto del blocco potrà essere 0 oppure 1, ma **non dipenderà** dal valore di $C_{in}$.

---

## 5. Carry skip adder (pp. 22–31)

### L'idea (p.22, slide 16)

Il riporto prodotto da un blocco dipende dal riporto entrante se e solo se $P_{[i:0]}=1$, e in questo caso **coincide** con il riporto entrante. Dunque **se $P_{[i:0]}=1$ non è necessario attendere** che il riporto venga calcolato dentro il blocco: **si può riportare subito il riporto entrante all'uscita del blocco**. Questa osservazione è alla base dell'adder carry-skip.

### La struttura (p.23, slide 17)

Come per il carry select, l'addizionatore a $N$ bit è diviso in $P$ blocchi da $M$ bit, $N=P\cdot M$.
- **Ogni blocco, anche il primo**, è composto da un adder a propagazione del riporto e da un multiplexer.
- Ogni blocco deve inoltre **valutare il segnale di block propagate $P$**.
- In uscita il mux fornisce il **riporto di ingresso** (se $P=1$) oppure il **carry calcolato dall'adder a propagazione del riporto** (se $P=0$).

![[lez011-adder-p23-carry-skip-struttura.png]]
*p.23: quattro blocchi da 4 bit con i segnali $P_{[3:0]}$, $P_{[7:4]}$, $P_{[11:8]}$ che pilotano i mux.*

✍️ Appunti di p.3: lo schema a mano è una catena di blocchi «$m$ adder» con uscite CARRY e il segnale di propagazione $G_p$; ogni mux sceglie fra il carry dell'adder e il riporto entrante. L'autore ricava $t_p = 2\,m\,T_{FA} + (p-1)\,T_M = \dfrac{2n}{p}\,T_{FA} + (p-1)\,T_M$ e scrive che è **identica al risultato precedente** (la formula del carry select), con $2n/p$ al posto di $n/p$. Annota anche «se $G$ è zero devo aspettare il carry» (❓ scritto $G$, ma per il contesto è il segnale di propagazione di blocco: se il blocco non propaga, il mux prende il carry calcolato dall'adder) e che i blocchi **sono molto semplici ⇒ interconnessioni corte, locali**.

![[lez011-adder-p3-appunti-carry-skip.png]]
*p.3: appunti a mano su $p_{opt}$ del carry select, su generazione e propagazione e sul carry skip.*

### I ritardi di $C_{12}$ nei diversi casi (pp. 24–28, slide 18–22)

Si considera la struttura a quattro blocchi e ci si chiede dopo quanto tempo è disponibile $C_{12}$. Il risultato dipende dai valori dei segnali di propagazione.

![[lez011-adder-p24-carry-skip-caso1.png]]
*p.24: la configurazione con cui si discutono i quattro casi.*

| Caso | Segnali | Ragionamento | Ritardo max |
|---|---|---|---|
| **1** (p.24) | $P_{[11:8]}=0$ | $C_{12}$ **non** è funzione di $C_8$ (nessuna propagazione dal secondo al terzo stadio). Caso peggiore: il riporto si genera nel **primo bit del terzo stadio** e si propaga attraverso tutti gli altri full-adder del terzo stadio fino all'uscita | $4t_a + t_m$ (in generale $M t_a + t_m$) |
| **2** (p.25) | $P_{[11:8]}=1$ e $P_{[7:4]}=0$ | $C_{12}=C_8$, mentre $C_8$ **non dipende** da $C_4$. Caso peggiore: il riporto si genera nel primo bit del **secondo** stadio, si propaga in tutto il secondo stadio, attraversa **due mux** fino a $C_{12}$ | $4t_a + 2t_m$ (in generale $Mt_a + 2t_m$) |
| **3** (p.26) | $P_{[11:8]}=1$, $P_{[7:4]}=1$, $P_{[3:0]}=0$ | $C_{12}=C_8$, $C_8=C_4$, $C_4$ non dipende da $C_{in}$. Caso peggiore: il riporto si genera nel primo bit del **primo** stadio, si propaga in tutto il primo stadio, attraversa **tre mux** fino a $C_{12}$ | $4t_a + 3t_m$ |
| **4** (p.27) | $P_{[11:8]}=P_{[7:4]}=P_{[3:0]}=1$ | $C_{12}=C_8=C_4=C_{in}$. **Era la condizione peggiore per il carry ripple**; nel carry skip $C_{in}$ attraversa **tre mux** fino a $C_{12}$ | $3t_m$ |

La slide di **p.28 (slide 22)** riassume tutti gli otto casi in una tabella. Le colonne vanno **lette da sinistra a destra come $P_{[11:8]}$, $P_{[7:4]}$, $P_{[3:0]}$**:

| $P_{[11:8]}$ | $P_{[7:4]}$ | $P_{[3:0]}$ | Ritardo di $C_{12}$ |
|---|---|---|---|
| 0 | 0 | 0 | $m\,t_a + t_m$ |
| 0 | 0 | 1 | $m\,t_a + t_m$ |
| 0 | 1 | 0 | $m\,t_a + t_m$ |
| 0 | 1 | 1 | $m\,t_a + t_m$ |
| 1 | 0 | 0 | $m\,t_a + 2\,t_m$ |
| 1 | 0 | 1 | $m\,t_a + 2\,t_m$ |
| 1 | 1 | 0 | $m\,t_a + 3\,t_m$ ← **caso peggiore** ✍️ |
| 1 | 1 | 1 | $3\,t_m$ |

![[lez011-adder-p28-carry-skip-tabella-c12.png]]
*p.28: la tabella dei ritardi di $C_{12}$ per le otto combinazioni dei segnali di propagazione.*

✍️ Sulla tabella l'autore riscrive i valori con $m=4$: $(4t_a + t_m)$ per le prime quattro righe e $(4t_a+2t_m)$ per le righe 5–6, e segna con una freccia «caso peggiore» la riga $m\,t_a + 3\,t_m$.

> 🧩 Come si legge la tabella. Se $P_{[11:8]}=0$ il terzo blocco **non propaga**: $C_{12}$ non dipende dai blocchi precedenti, e il ritardo è quello del riporto generato **dentro** il terzo blocco più il suo mux, $m\,t_a + t_m$, **qualunque** siano $P_{[7:4]}$ e $P_{[3:0]}$. Per questo le prime quattro righe, tra cui la configurazione $011$ ($P_{[11:8]}=0$, $P_{[7:4]}=1$, $P_{[3:0]}=1$), hanno lo stesso ritardo. Il termine $3\,t_m$ senza $t_a$ compare **solo** quando tutti e tre i blocchi propagano ($111$): in quel caso nessun riporto nasce dentro i blocchi e $C_{in}$ passa solo dai tre mux.

### Il cammino critico (p.29, slide 23)

- Cammino critico per $C_{12}$: $4t_a + 3t_m$ (il riporto parte dal primo bit del primo blocco, attraversa tutto il primo blocco e poi i tre mux).
- Cammino critico per $S_{15}$: $4t_a + 3t_m + 4t_a$, perché dopo $C_{12}$ il riporto deve attraversare il quarto blocco per produrre l'ultima somma.
- **In generale:**

> 🧮 $$\text{Cammino critico} = 2M\,t_a + (P-1)\,t_m\qquad(\text{carry select: } M\,t_a + (P-1)\,t_m)$$

![[lez011-adder-p29-carry-skip-cammino-critico.png]]
*p.29: il cammino critico (in verde) per $S_{15}$ e l'annotazione a penna sul riporto dell'ultimo blocco.*

✍️ Annotazione a penna sulla slide: il ritardo del riporto dell'ultimo mux «invece può essere $4T_A + 4T_m$ se $P_{[12:15]}=0$; invece è $4T_m$ se $P_{[12:15]}=1$ e tutti gli altri restano ad 1» (❓ prima parola della frase poco leggibile).

### Ottimizzazione di $M$ e $P$ (p.30, slide 24)

Con $T = 2M\,t_a + (P-1)\,t_m$ e $M=N/P$: 

> 📄 Fonte: derivazione sulla slide di p.30. Qui passo per passo.

$$
\begin{aligned}
t &= 2\frac{n}{p}\,t_a + (p-1)\,t_m\\
\frac{dt}{dp} &= -\frac{2n\,t_a}{p^2} + t_m = 0 \;\Rightarrow\; p^* = \sqrt{\frac{2n\,t_a}{t_m}} \;\Rightarrow\; m^* = \frac{n}{p^*} = \sqrt{\frac{n\,t_m}{2\,t_a}}\\
t^* &= 2\,m^*t_a + (p^*-1)\,t_m = \sqrt{2n\,t_at_m} - t_m + \sqrt{2n\,t_at_m} = 2\sqrt{2n\,t_at_m} - t_m
\end{aligned}
$$
(perché $2m^*t_a = 2\sqrt{n\,t_mt_a/2}=\sqrt{2n\,t_at_m}$ e $p^*t_m=\sqrt{2n\,t_at_m}$).

### Confronto con il carry select (p.31, slide 25)

- Carry skip: $t^* = 2\sqrt{2n\,t_at_m} - t_m$. Carry select: $t^* = 2\sqrt{n\,t_at_m} - t_m$.
- In entrambi i circuiti il ritardo è **proporzionale alla radice di $N$**.
- Il carry skip è **leggermente più lento**. 🧩 Nelle formule il termine dominante ha un fattore $\sqrt2$ in più.
- Il carry skip è **più semplice** di un carry select, quindi ha **minore area**.

✍️ p.6, la tabella riassuntiva dell'autore (v. §9): il carry skip ha area $A\simeq N\,A_{FA}$ e potenza $P\simeq N\,P_{FA}$, contro il doppio del carry select.

---

## 6. False path e ridondanza (pp. 32–33)

### Il cammino falso (p.32, slide 26)

**Cammino falso (false path):** non è possibile individuare un insieme di ingressi che consenta a un segnale di propagarsi attraverso il cammino stesso.

![[lez011-adder-p32-false-path.png]]
*p.32: il cammino verde attraversa i quattro blocchi.*

Il cammino verde in figura è un false path: il cammino prevede, **per ogni blocco, $BP=0$ e, contemporaneamente, il riporto uscente funzione del riporto entrante**. Le due condizioni **non possono verificarsi insieme**, perché $BP\cdot BG = 0$ (propagate e generate di blocco si escludono).

> 🧩 Conseguenza (mia): il cammino che attraversa tutti i full-adder di tutti i blocchi sembrerebbe il più lungo, ma non può mai essere attivato; il ritardo che conta è quello dei cammini veri, calcolati nel §5.

### Circuito ridondante (p.33, slide 27)

- Se i segnali di block propagate $BP$ sono **stuck-at-0**, l'addizionatore diventa un **circuito a propagazione del riporto** che, sebbene più lento, **realizza comunque la stessa funzione logica**.
- In questo caso la **ridondanza logica** è introdotta **appositamente per migliorare le prestazioni**.
- Per **agevolare il testing** è necessario modificare il circuito, rendendo ad esempio **«visibili» in uscita i segnali $BP$**.

---

## 7. Carry skip migliorato, blocchi di dimensioni diverse (pp. 34–43 e appunti pp. 4 e 43)

**L'obiettivo.** Con blocchi tutti uguali, l'adder carry skip ha un ritardo fissato dalle dimensioni dei blocchi. Si vuole **far entrare più bit nello stesso ritardo** (oppure, a parità di bit, usare meno blocchi e quindi meno multiplexer). Per decidere **quali blocchi si possono allargare senza peggiorare il ritardo** bisogna sapere **a quale istante è pronto ogni segnale**. Questo è lo scopo delle tabelle di pp. 34–42. Qui prima si spiega **come si calcolano gli istanti**, poi si leggono le tabelle, poi si ricava la regola.

### 7.1 Come si calcola l'istante in cui è pronto ogni segnale (pp. 34–35, slide 28–29)

**L'esempio di partenza.** $N=16$ bit in **quattro blocchi da 4 bit**, con $t_m = t_a = 1$ (l'unità di tempo è il ritardo di un full-adder). Ogni blocco è un adder ripple più un mux. Il tempo si misura da $t=0$, quando sono presenti gli ingressi e $C_{in}$. Il segnale di block propagate $BP$ di ogni blocco si considera già pronto (le slide non contano il tempo per calcolarlo).

![[lez011-adder-p34-carry-skip-tabella-ritardi.png]]
*p.34: in cerchio, gli istanti a cui sono pronti i riporti ($C_4=5$, $C_8=6$, $C_{12}=7$) e i bit di somma più lenti di ogni blocco ($S_7=9$, $S_{11}=10$, $S_{15}=11$); sotto, la tabella dei ritardi.*

> 🧩 Le due regole che servono (le ricavo dai casi di pp. 24–28 e dalle slide 28–29):
> 1. **Bit di somma.** In un blocco il riporto entrante attraversa i full-adder uno dopo l'altro. Il bit in posizione $j$ del blocco ($j=1$ è il primo bit) è pronto a
> $$t(S) = (\text{istante in cui arriva il riporto entrante nel blocco}) + j\cdot t_a$$
> 2. **Riporto uscente da un blocco** (quello che esce dal mux). Nel caso peggiore è il maggiore fra due percorsi: se $P=1$ il riporto entrante **salta** il blocco ($\text{riporto entrante} + t_m$); se $P=0$ il riporto si genera **dentro** il blocco, nel caso peggiore nel primo bit, e attraversa tutti gli $m$ full-adder partendo dall'istante 0 ($m\,t_a + t_m$). Quindi
> $$C_{out} = \max\big(\text{riporto entrante},\ m\,t_a\big) + t_m$$

**Applicazione, blocco per blocco:**
- **Blocco 1** (riporto entrante $C_{in}$, a $t=0$). Le somme $S_0..S_3$ sono pronte a $1,2,3,4$. Il riporto del ripple è pronto a 4, il mux aggiunge 1: $C_4=\max(0,4)+1=5$.
- **Blocco 2** (riporto entrante $C_4$, a 5). $S_4..S_7$ a $6,7,8,9$. Riporto uscente: $C_8=\max(5,4)+1=6$.
- **Blocco 3** (riporto entrante $C_8$, a 6). $S_8..S_{11}$ a $7,8,9,10$. $C_{12}=\max(6,4)+1=7$.
- **Blocco 4** (riporto entrante $C_{12}$, a 7). $S_{12}..S_{15}$ a $8,9,10,11$.

La stessa informazione, **una riga per blocco**:

| Blocco | Bit di somma | Riporto entrante pronto a | Istanti dei 4 bit di somma | Riporto uscente (dopo il mux) |
|---|---|---|---|---|
| 1 | $S_0\dots S_3$ | 0 ($C_{in}$) | 1, 2, 3, 4 | $C_4=5$ |
| 2 | $S_4\dots S_7$ | 5 | 6, 7, 8, 9 | $C_8=6$ |
| 3 | $S_8\dots S_{11}$ | 6 | 7, 8, 9, 10 | $C_{12}=7$ |
| 4 | $S_{12}\dots S_{15}$ | 7 | 8, 9, 10, 11 | — |

Il **ritardo massimo è 11**, per $S_{15}$ (la slide: «il ritardo max è 11 per il bit $S_{15}$; $S_{11}$ ha ritardo 10 ed $S_7$ ha ritardo 9»).

**La tabella della slide (p.34) è la stessa informazione, ordinata per tempo.** Come si legge:
- **ogni riga** è un **istante** («Ritardo 11», «Ritardo 10», … fino a «Ritardo 7»; sotto ci sono i puntini perché i bit pronti prima di 7 non servono alla discussione) e le celle della riga dicono **quali bit di somma sono pronti proprio a quell'istante**;
- **le tre colonne** sono i **blocchi 4, 3 e 2, da sinistra a destra** (cioè in ordine inverso: la prima colonna contiene i bit più alti $S_{12}..S_{15}$, la seconda $S_8..S_{11}$, la terza $S_4..S_7$); il blocco 1 non compare perché i suoi bit sono pronti a 4 o prima;
- una cella vuota vuol dire che quel blocco non ha un bit pronto in quell'istante.

| Istante | Blocco 4 | Blocco 3 | Blocco 2 |
|---|---|---|---|
| 11 | $S_{15}$ | | |
| 10 | $S_{14}$ | $S_{11}$ | |
| 9 | $S_{13}$ | $S_{10}$ | $S_7$ |
| 8 | $S_{12}$ | $S_9$ | $S_6$ |
| 7 | | $S_8$ | $S_5$ |

Perché serve: la riga più bassa occupata da un blocco è il suo **primo** bit di somma e la riga più alta occupata è il suo **ultimo**. Ad esempio il blocco 2 va da 7 ($S_5$; $S_4$ è a 6, sotto la tabella) a 9 ($S_7$); il blocco 4 da 8 a 11. La distanza fra l'ultimo bit di un blocco e l'istante massimo (11) è il **margine** del blocco, cioè quanto tempo ha prima di diventare critico: blocco 2, $11-9=2$; blocco 3, $11-10=1$; blocco 4, $11-11=0$.

### 7.2 Da che cosa dipende il ritardo massimo

Il cammino critico è: ripple nel **primo** blocco, poi **un mux per ogni blocco** (i $P-1$ mux in cui il riporto salta), poi ripple nell'**ultimo** blocco:

> 🧮 $$T = m_1\,t_a + (P-1)\,t_m + m_P\,t_a$$

con $m_1$ e $m_P$ i bit del primo e dell'ultimo blocco. Nell'esempio: $4 + 3 + 4 = 11$. Per blocchi uguali è la formula $2M\,t_a+(P-1)\,t_m$ di p.29. ✍️ Sulla slide di p.43 l'autore scrive lo stesso, nel caso peggiore: «$P_0=0,\ P_1=P_2=\dots=1$ ⇒ $t = m\,T_A + (p-1)\,T_M + m\,T_A$» (ritardo della somma).

**Osservazione chiave:** nella formula **non compaiono i blocchi centrali**. Finché un blocco centrale non diventa lui stesso critico, si può **allargare senza aumentare $T$**. Allargare i blocchi centrali permette di usare **meno blocchi** per lo stesso $N$, cioè un $P$ più piccolo e un termine $(P-1)\,t_m$ più piccolo, **tenendo piccoli il primo e l'ultimo**.

### 7.3 Quanto può crescere un blocco centrale: due condizioni

> 🧩 Derivazione mia (spiega le tabelle delle slide). Sia $t_{in}$ l'istante in cui arriva il riporto entrante nel blocco $k$ e $m_k$ i suoi bit.

- **Condizione A: il riporto generato dentro il blocco non deve arrivare dopo quello che salta.** Il riporto interno è pronto a $m_k\,t_a$ (parte da 0). Il riporto che salta è pronto a $t_{in}$. Se $m_k\,t_a > t_{in}$ il riporto uscente diventa $m_k t_a + t_m$, **più tardi di prima**, e fa slittare **tutti** i blocchi dopo. Quindi: $\;m_k\,t_a \le t_{in}$.
- **Condizione B: l'ultima somma del blocco non deve superare il ritardo massimo.** L'ultimo bit di somma è pronto a $t_{in} + m_k\,t_a$. Quindi: $\;t_{in} + m_k\,t_a \le T$.

**Verifica sull'esempio** ($T=11$):

| Blocco | $t_{in}$ | Condizione A: $m_k \le t_{in}/t_a$ | Condizione B: $m_k \le T - t_{in}$ | Massimo $m_k$ | Oggi ha |
|---|---|---|---|---|---|
| 2 | 5 | $m_2\le 5$ | $m_2\le 11-5=6$ | **5** | 4 |
| 3 | 6 | $m_3\le 6$ | $m_3\le 11-6=5$ | **5** | 4 |
| 4 (ultimo) | 7 | $m_4\le 7$ | $m_4\le 11-7=4$ | **4** | 4 |

Quindi il secondo e il terzo blocco possono avere **1 bit in più**, l'ultimo no. Il **primo** blocco non ha un riporto entrante che arrivi in ritardo ($t_{in}=0$, nessun margine) e **tutto ciò che segue dipende da lui**: allargarlo ritarda tutto.

**Perché la dimensione sale e poi scende.** Ogni mux aggiunge $t_m$ all'istante di arrivo del riporto: $t_{in}$ **cresce** di $t_m$ da un blocco al successivo. La condizione A concede **più** bit ai blocchi più lontani (il riporto interno ha più tempo prima di essere «raggiunto» da quello che salta). La condizione B concede **meno** bit ai blocchi più lontani (resta meno tempo fino a $T$). Il limite vero è il più stretto dei due: prima vince A e i blocchi crescono, poi vince B e decrescono.

### 7.4 Le sei modifiche delle slide (pp. 36–42, slide 30–36)

Le slide partono dalla struttura $4,4,4,4$ e modificano **un solo blocco per volta**; ogni slide riporta la tabella dei ritardi e dice se la modifica conviene. La tabella seguente mette insieme, con le formule del §7.1, gli stessi risultati. **Le colonne sono:** la modifica; $t_{in}$ = istante in cui arriva il riporto entrante nel blocco modificato; «ultimo bit» = $t_{in} + m$ = istante dell'ultimo bit di somma del blocco modificato; «riporto uscente» = $\max(t_{in},m)+1$, da confrontare con il valore originale; ritardo massimo risultante, da confrontare con 11.

| Modifica (slide) | $t_{in}$ | Ultimo bit del blocco | Riporto uscente (prima → dopo) | Ritardo massimo | Conviene? |
|---|---|---|---|---|---|
| **primo** blocco da 5 bit (p.36) | 0 | 5 | $C$: $5\to 6$, e quindi $+1$ a tutto ciò che segue | 12 (le uscite dei blocchi 2–4 slittano di 1: «tutte le uscite a partire da $S_5$») | no |
| **ultimo** blocco da 5 bit (p.37) | 7 | $7+5=12$ | — (è l'ultimo) | 12, perché $S_{15}$ (la nuova uscita più lenta) slitta | no |
| **secondo** blocco da 5 bit (p.38) | 5 | $5+5=10$ | $C_8$: $\max(5,5)+1=6\to 6$ (invariato) | 11 | **sì** |
| **secondo** blocco da 6 bit (p.39) | 5 | $5+6=11$ | $C_8$: $\max(5,6)+1=7$ ($6\to7$) | 12: $C_8$ slitta e con lui $C_{12}$ ($8$) ed $S_{15}$ | no |
| **terzo** blocco da 5 bit (p.40) | 6 | $6+5=11$ | $C_{12}$: $\max(6,5)+1=7\to7$ (invariato) | 11 | **sì** |
| **terzo** blocco da 6 bit (p.41) | 6 | $6+6=12$ | $C_{12}$: $\max(6,6)+1=7$ (invariato) | 12, per l'ultimo bit del terzo blocco | no |

I **tempi delle nuove uscite** che le slide citano coincidono: la prima modifica che conviene (p.38) aggiunge un'uscita pronta a 10; la seconda (p.39) due uscite pronte a 10 e 11; la terza (p.40) una a 11; la quarta (p.41) due a 11 e 12.

**Come si leggono le righe delle due modifiche «no» sul secondo e sul terzo blocco.** Sul secondo blocco il guaio è il **riporto** (condizione A: 6 bit > $t_{in}=5$), anche se l'ultimo bit andrebbe bene (11). Sul terzo blocco è l'**ultimo bit** (condizione B: $6+6=12>11$), anche se il riporto non cambia.

![[lez011-adder-p38-carry-skip-secondo-blocco-un-bit.png]]
*p.38: il secondo blocco da 5 bit; la nuova uscita arriva al tempo 10 e $C_8$ resta a 6.*

**Conclusione di p.42 (slide 36):** si può aumentare **di un bit** il secondo e il terzo blocco, senza aumentare il ritardo. Il risultato è $4,5,5,4$: **18 bit con ritardo 11**, invece di 16.

### 7.5 La distribuzione ottima (p.43, slide 37)

Le due condizioni, scritte per il blocco $k$ ($2\le k\le P-1$) con $\tau = t_m/t_a$, e con $t_{in}(k)=m_1t_a+(k-1)\,t_m$ (perché ogni mux aggiunge $t_m$ e $C_4$ esce a $m_1 t_a + t_m$), danno:

> 🧩 $$m_k \le m_1 + (k-1)\,\tau\quad(\text{A}),\qquad m_k \le m_P + (P-k)\,\tau\quad(\text{B}),\qquad\text{quindi}\quad m_k=\min\big(m_1+(k-1)\tau,\ m_P+(P-k)\tau\big)$$

(La B segue da $t_{in}(k)+m_kt_a\le T=(m_1+m_P)t_a+(P-1)t_m$.) Il minimo fra una retta crescente e una decrescente è una **forma a triangolo**, con **le due pendenze uguali a $\tau=t_m/t_a$**: è esattamente il grafico della slide.

![[lez011-adder-p43-carry-skip-distribuzione-blocchi.png]]
*p.43: sull'asse orizzontale il blocco ($p$), su quello verticale il numero di bit del blocco ($m$); il primo e l'ultimo blocco stanno al livello tratteggiato, i blocchi centrali salgono e poi scendono, con una pendenza che dipende da $t_m/t_a$.*

Quindi: **i blocchi di dimensione massima sono quelli al centro**, e **non si possono aumentare il primo e l'ultimo** (la slide: «è possibile aumentare le dimensioni dei blocchi compresi fra il secondo ed il penultimo»).

> 🧩 Esempio numerico (mio). $t_m=t_a$ ($\tau=1$), $m_1=m_P=4$, $P=6$ blocchi. Le dimensioni sono $m_k=\min(4+(k-1),\ 4+(6-k))$ per $k=2..5$: $\;5,\ 6,\ 6,\ 5$. La struttura $4,5,6,6,5,4$ somma **30 bit** con $T=(4+4)\,t_a+5\,t_m=13$. Con blocchi tutti uguali da 4 bit servirebbero 8 blocchi per coprire 30 bit, con $T=2\cdot4+7=15$ (e l'ottimo continuo di p.30 per $N=30$ è $2\sqrt{2\cdot30}-1\approx14.5$).

✍️ p.4 (parte bassa): «una cosa analoga possiamo fare per le carry skip. Non posso aumentare il numero di bit degli stadi esterni; invece posso pensare di aumentare i bit negli stadi centrali», con il disegno di un triangolo.

---

## 8. Adder parallel prefix (pp. 44–61)

### Il calcolo di tutti i riporti in parallelo (pp. 45–46, slide 39–40)

Gli adder parallel prefix **calcolano la somma con un tempo proporzionale a $\log_2 N$**. Si procede a calcolare **in parallelo tutti i riporti**, con le equazioni di propagazione/generazione già viste:
$$
\begin{aligned}
C_1 &= g_0 + p_0C_{in}\\
C_2 &= g_1 + p_1C_1 = g_1 + p_1g_0 + p_1p_0C_{in}\\
C_3 &= g_2 + p_2C_2 = g_2 + p_2\big(g_1 + p_1(g_0 + p_0C_{in})\big)\\
C_4 &= g_3 + p_3C_3 = g_3 + p_3\Big(g_2 + p_2\big(g_1 + p_1(g_0 + p_0C_{in})\big)\Big)
\end{aligned}
$$
Noti i riporti, le uscite di somma si ottengono come $S_i = p_i\oplus c_i$ (la slide annota a penna $p_i = a\oplus b$).

A p.46 si introducono i block-generate e block-propagate: $C_2 = G_{1:0} + P_{1:0}C_{in}$, $C_3 = G_{2:0} + P_{2:0}C_{in}$, $C_4 = G_{3:0} + P_{3:0}C_{in}$. ✍️ Sulla slide l'autore annota, sotto i termini di $C_2$, «generato nel bit 0 e propagato nel bit 1», con le sigle $G_{[1:0]}$ e $P_{[1:0]}$ (❓ grafia). **D'ora in poi si assume, per semplicità, $C_{in}=0$**, quindi:
$$C_1 = g_0,\quad C_2 = G_{1:0},\quad C_3 = G_{2:0},\quad C_4 = G_{3:0},\qquad S_i = p_i\oplus c_i = p_i\oplus G_{i-1:0}$$

### Struttura di base: tre blocchi (pp. 47–49, slide 41–43)

1. Il **primo blocco** calcola i segnali di generazione e propagazione per tutti i bit: $g_i = a_i\,b_i$, $p_i = a_i\oplus b_i$, $i=0..N-1$ (nella figura di p.48, la **Bitwise PG Logic**; ogni coppia $(g_i,p_i)$ è un **half-adder**, p.49).
2. Il **secondo** è dedicato al **calcolo veloce dei riporti** (**Group PG Logic**).
3. Il **terzo** calcola le somme come $S_i = p_i\oplus c_i$ (**Sum Logic**).

> **Il blocco critico è il calcolo veloce dei riporti.**

![[lez011-adder-p48-parallel-prefix-tre-blocchi.png]]
*p.48: i tre blocchi per un adder a 4 bit: Bitwise PG Logic, Group PG Logic (riporti $C_1=G_{0:0}$, $C_2=G_{1:0}$, $C_3=G_{2:0}$), Sum Logic.*

![[lez011-adder-p49-parallel-prefix-half-adder.png]]
*p.49: il calcolo di $p_i$ e $g_i$ è un half-adder (porta NAND per $g_i$, porta OR e NAND per $p_i$, con inverter in uscita).*

### Il problema delle porte complesse (pp. 50–51, slide 44–45)

Si possono calcolare in parallelo tutti i riporti **implementando direttamente le equazioni**. **Il problema è la complessità delle porte logiche**, che risulteranno **lente** (**logical effort molto elevato**). La slide propone un esercizio: «Provate a disegnare la porta CMOS che implementa $G_{6:0}$».

Il problema del calcolo dei riporti appartiene alla classe più generale dei problemi noti come **parallel prefix** (p.51).

### Il problema parallel-prefix e l'operatore associativo (pp. 52–55, slide 46–49)

**Il problema** (p.52, slide 46, in inglese): dati gli ingressi $x_0, x_1, \dots, x_{k-1}$ e un **operatore associativo, ma non necessariamente commutativo**, $+$, calcolare
$$x_0,\quad x_0 + x_1,\quad x_0 + x_1 + x_2,\quad\dots,\quad x_0 + x_1 + \dots + x_{k-1}$$
La **proprietà associativa** è $(a+b)+c = a+(b+c)$.

**I riporti come parallel prefix** (p.53, slide 47). Ingressi: le coppie $(g_0,p_0), (g_1,p_1),\dots,(g_{k-1},p_{k-1})$. L'operatore $\Diamond$ combina due coppie. Si calcolano $(g_{[0,0]},p_{[0,0]})=(g_0,p_0)$, $(g_{[0,1]},p_{[0,1]})=(g_1,p_1)\Diamond(g_0,p_0)$, $\dots$, fino a $(g_{[0,k-1]},p_{[0,k-1]})$.
- $g_{[0,k-1]}$ è il **block generate** dei bit fra 0 e $k-1$: **corrisponde al riporto $C_k$ se $C_{in}=0$**.
- $p_{[0,k-1]}$ è il **block propagate** dei bit fra 0 e $k-1$.

![[lez011-adder-p53-parallel-prefix-operatore.png]]
*p.53: l'operatore $\Diamond$ e il calcolo dei prefissi $(g_{[0,k]},p_{[0,k]})$.*

**Il calcolo con due blocchi** (p.54, slide 48): $\;g' = g_1 + p_1g_0,\;\; p' = p_0\,p_1$; poi con il terzo ingresso
$$g = g_2 + p_2\,g' = g_2 + p_2g_1 + p_2p_1g_0 = G_{2:0},\qquad p = p'\,p_2 = p_0p_1p_2 = P_{2:0}$$

**L'operatore è associativo** (p.55, slide 49): si applica l'operatore in due ordini.
- Prima a $(g_0,p_0),(g_1,p_1)$ e poi a $(g_2,p_2)$: $g = g_2 + p_2g' = g_2 + p_2g_1 + p_2p_1g_0$, $p = p'p_2 = p_0p_1p_2$.
- Prima a $(g_1,p_1),(g_2,p_2)$ e poi a $(g_0,p_0)$: $g'' = g_2 + p_2g_1$, $p''=p_2p_1$, poi $g = g'' + p''g_0 = g_2 + p_2g_1 + p_2p_1g_0$, $p = p_0\,p''= p_0p_1p_2$.

**Il risultato è identico: l'operatore è effettivamente associativo, sebbene non sia commutativo.**

![[lez011-adder-p55-parallel-prefix-associativita.png]]
*p.55: le due parentesizzazioni portano allo stesso $(g,p)$.*

> 🧩 Notazione dell'operatore. La slide di p.53 scrive $(g,p)=(g',p')\Diamond(g'',p'')=(g''+g'\cdot p'',\ p'\cdot p'')$. Per ottenere $g_1 + p_1g_0$ da $(g_1,p_1)\Diamond(g_0,p_0)$, come fa il calcolo di p.54, il **primo** argomento deve essere la coppia **più significativa**. Scrivendo l'operatore con il primo argomento più significativo: $(g_{hi},p_{hi})\Diamond(g_{lo},p_{lo}) = (g_{hi} + p_{hi}\,g_{lo},\ p_{hi}\,p_{lo})$. Il disegno della cella a p.53 mette a sinistra l'ingresso $(g'',p'')$ e a destra $(g',p')$, coerente con questa lettura.
> ❓ La scrittura della slide scambia gli apici rispetto a questa convenzione; il calcolo svolto a p.54 e a p.55 è comunque quello giusto.

### Le soluzioni del problema parallel-prefix (pp. 56–58, slide 50–52)

1. **Ripple** (p.56): si calcolano tutte le uscite necessarie con **soli tre blocchi** ($N-1$ operatori in cascata). Topologia più semplice **ma più lenta**, $T\propto N$.
2. **Albero** (p.57): $T\propto\log_2 N$, ma **manca un'uscita** ($A_0\Diamond A_1\Diamond A_2$ non compare).
3. **Albero completo** (p.58): tutte le uscite, $T\propto\log_2 N$.

![[lez011-adder-p56-parallel-prefix-ripple.png]]
*p.56: soluzione ripple, tre blocchi in cascata.*

![[lez011-adder-p58-parallel-prefix-albero-completo.png]]
*p.58: topologia ad albero completa; in arancione le celle che completano le uscite mancanti.*

### Gli adder di Sklansky e di Kogge-Stone (pp. 59–61, slide 53–55)

- **Sklansky** (pp. 59–60): per $N=8$ gli ingressi $0..7$ producono le uscite $0\text{-}1, 0\text{-}2, \dots, 0\text{-}7$. **Vantaggi: $T_p\propto\log N$ e layout regolare.** A p.60 la stessa struttura è disegnata con una **notazione semplificata** (cerchi al posto delle celle).
- **Kogge-Stone** (p.61): «struttura velocissima: **max fanout = 2**». La figura mostra 16 ingressi (15…0) e 4 stadi (stage 1–4) che producono le uscite in cima.

![[lez011-adder-p59-sklansky.png]]
*p.59: Sklansky a 8 ingressi, in arancione le celle aggiunte rispetto all'albero completo.*

![[lez011-adder-p61-kogge-stone.png]]
*p.61: Kogge-Stone a 16 ingressi, con stage 1–4.*

✍️ **Appunti di p.5** sul parallel prefix. L'autore parte da
$$C_4 = g_3 + g_2p_3 + g_1p_2p_3 + g_0p_1p_2p_3 + p_0p_1p_2p_3C_0$$
(così scritto nel foglio) e osserva che la stessa espressione si può scrivere come
$$C_4 = g_3 + p_3\Big(g_2 + p_2\big(g_1 + p_1(g_0 + p_0C_0)\big)\Big),$$
in cui ogni parentesi è una **«singola operazione»** $g + p\cdot c$ (disegnata come una catena di caselle $\times$): è come il **carry ripple, ma in modo migliore**, perché non richiede il calcolo del full-adder. «Vogliamo arrivare a questo» introduce il disegno di una struttura **ad albero**.
✍️ «Consideriamo $(a\,R\,b)\,R\,c$»: se $R$ **non gode della proprietà associativa**, si è **costretti al ripple**, perché l'una dipende dall'altra; se **gode della proprietà** ($(a\,R\,b)\,R\,(c\,R\,d)$, ❓ lettere poco leggibili) si possono **strutturare le uscite ad albero**.

![[lez011-adder-p5-appunti-parallel-prefix.png]]
*p.5: appunti a mano sul parallel prefix.*

---

## 9. Confronto fra gli adder (pp. 62 e 6)

**Slide di p.62 (slide 56):**
- **Carry ripple** (ritardo $\propto N$): $N$ full-adder. Layout semplice e regolare: usato **quando non è necessaria elevata velocità**.
- **Carry select** (ritardo $\propto\sqrt N$): area circa **doppia** rispetto al carry ripple.
- **Carry skip** (ritardo $\propto\sqrt N$): poco più lento di un carry select, **occupa meno area**.
- **Carry lookahead** (ritardo $\propto\log N$): strutture adoperate nei sistemi VLSI, **parallel-prefix con celle base molto semplici e veloci**. **Kogge-Stone: fast CLA** (fan-out minimo per ogni cella). **Elevata occupazione di area, scarsa regolarità del layout.**

✍️ **Tabella riassuntiva di p.6** (formule dell'autore, con $m$ per il numero di bit):

| | Carry ripple | Carry select | Carry skip |
|---|---|---|---|
| ritardo | $t_p = m\,T_{FA}$ | $t_p = 2\sqrt{m\,T_{FA}T_M} - T_M$ | $t_p = 2\sqrt{2\,m\,T_{FA}T_M} - T_M$ |
| area | $A = m\,A_{FA}$ | $A\simeq(p-1)\,2m\,A_{FA}\simeq 2m\,A_{FA}$ | $A\simeq m\,A_{FA}$ |
| potenza | $P\simeq m\,P_{FA}$ | $P\simeq 2m\,P_{FA}$ | $P\simeq m\,P_{FA}$ |

Annotazione sul carry select: la potenza **dipende proporzionalmente dall'area occupata**.

![[lez011-adder-p6-appunti-confronto-adder.png]]
*p.6: la tabella di confronto a mano.*

> ❓ Nella formula dell'area del carry select il primo $m$ è il numero di bit **per blocco**, il secondo e quelli nelle altre colonne sono il numero totale di bit ($m=N$ nelle altre formule della tabella): $(p-1)\cdot2M\simeq 2N$.

---

## 10. Addizionatori multi-operando e carry-save (pp. 63–67)

### Sommare quattro numeri (pp. 63–65, slide 57–59)

Si deve calcolare $Y = A + B + C + D$.
- **Approccio più semplice:** tre adder in cascata, $Y=(((A+B)+C)+D)$ (p.63).
- **Con tre adder carry-ripple** (p.64): il cammino critico **attraversa 8 full-adder** (per parole da 4 bit); **ci sono più cammini con il ritardo massimo**. **Sostituendo uno solo degli addizionatori con una topologia veloce non si ottiene un miglioramento evidente del ritardo.**
- **Si sfrutta l'associatività:** $Y=(A+B)+(C+D)$ (p.65): le due somme di coppia sono in parallelo. Sono comunque **necessari tre addizionatori, e devono essere tutti e tre veloci** se si vuole velocizzare il calcolo di $Y$.

![[lez011-adder-p64-multi-operando-cammino-critico.png]]
*p.64: tre adder carry-ripple in cascata, con due cammini critici (verde e blu) da 8 full-adder.*

![[lez011-adder-p65-multi-operando-associativita.png]]
*p.65: $Y=(A+B)+(C+D)$.*

### Carry-save (pp. 66–67, slide 60–61)

Vengono sommati **contemporaneamente tutti i bit di peso omologo** di $A$, $B$, $C$, ottenendo un bit somma con lo stesso peso e un **bit di riporto di peso maggiore**.
- Il bit di riporto **NON SI PROPAGA**: viene invece sommato con altri bit di peso omologo di $D$, oppure con il risultato delle somme di $A$, $B$, $C$.
- È necessario un **addizionatore finale** (**Vector Merging Adder, VMA**) per ottenere la somma complessiva.

![[lez011-adder-p66-carry-save.png]]
*p.66: la matrice di full-adder (due righe) e il VMA finale che produce $y_5\dots y_0$.*

Il ritardo è:

> 🧮 $$\text{Ritardo} = 2\,t_a + T_{VMA}$$

Utilizzando **un unico VMA veloce** si può ridurre il ritardo complessivo.

> 🧩 Perché $2\,t_a$: le due righe di full-adder lavorano su **tutti i bit in parallelo** e senza propagare nessun riporto, quindi ciascuna costa un solo $t_a$; il costo di propagazione compare **una sola volta**, nel VMA. Rispetto ai tre adder in cascata, uno solo di essi deve essere veloce.

---

## Domande aperte

- ❓ Notazione dell'operatore $\Diamond$ a p.53: apici scambiati rispetto al calcolo di p.54 (v. §8).
- ❓ Negli appunti, $m$ e $n$ sono scritti in modo simile e il rapporto dei tempi compare in due forme ($T_{FA}/T_{MUX}$ a p.17 in alto, $i\,T_{MUX}/T_{FA}$ più sotto): v. §3.
- ❓ Annotazione a p.3 «se $G$ è zero devo aspettare Carry»: lettura data nel §5.
- Esercizio proposto a p.50: disegnare la porta CMOS che implementa $G_{6:0}$ (non svolto nelle slide).
- I **moltiplicatori** elencati a p.7 non compaiono in questo PDF: sono trattati in [[lez012-multiplier]] (Lezione 16).
- Il carry-skip con il segnale BP bloccato a 0 è un esempio di circuito ridondante (non testabile): vedi [[lez014-testing]] (Lezione 17).

---

## Per l'esame

- **Carry select:** struttura (due adder per blocco, mux), il ritardo $T = M t_a + (P-1) t_m$ e come si ricava, $p^*$, $m^*$, $t^* = 2\sqrt{n\,t_at_m} - t_m$; l'esempio $n=32$, $t_m=t_a/2$ ($7.5\,t_a$); il prezzo in area.
- **Carry select migliorato:** perché il terzo blocco può avere un bit in più; dimensioni $m,m,m+1,m+2,\dots$; esempio dei 64 bit ($15\,t_a\to13\,t_a$); il rapporto $t_m/t_a$ e la regola $\lfloor i\,t_m/t_a\rfloor$.
- **$p$ e $g$:** $C_{out}=g+p\,C_{in}$, $p\cdot g=0$, block generate e block propagate, quando il riporto di un blocco dipende da $C_{in}$.
- **Carry skip:** idea, struttura, la tabella dei ritardi di $C_{12}$ (otto casi), caso peggiore $M t_a + (P-1)t_m$ per il riporto e $2Mt_a + (P-1)t_m$ per la somma, ottimo $p^*,m^*,t^*$, confronto con il carry select.
- **False path** e ridondanza logica del carry skip (testing).
- **Carry skip migliorato:** come si calcola l'istante di ogni segnale (regole sui bit di somma e sul riporto uscente), la formula $T=m_1t_a+(P-1)t_m+m_Pt_a$ e perché i blocchi centrali non compaiono, le due condizioni A e B, perché primo e ultimo blocco non crescono e secondo e terzo sì di un bit (struttura $4,5,5,4$), la distribuzione triangolare con pendenza $t_m/t_a$.
- **Parallel prefix:** i tre blocchi, l'operatore $\Diamond$ e la sua associatività, perché la forma ad albero dà $\log_2N$; Sklansky (layout regolare) e Kogge-Stone (fanout 2, area elevata).
- **Confronto** dei quattro adder (ritardo, area, regolarità) e carry-save per più operandi: ritardo $2\,t_a + T_{VMA}$.

_Aggiornato: 2026-11-29 — ingest di Lez011-adder.pdf_
_Aggiornato: 2026-11-30 — riscritto il §7 (carry skip migliorato) con le regole dei tempi, il significato di righe e colonne delle tabelle e le condizioni A e B_
