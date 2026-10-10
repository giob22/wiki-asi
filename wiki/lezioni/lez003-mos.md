---
tipo: lezione
file_raw: "Lez003-MOS.pdf"
lezione: 3
pagine: "1-57"
---

# Lezione 3 — Caratteristiche e modelli per il transistore MOS

> PDF: [[Lez003-MOS.pdf]]. Il numero stampato sulle slide coincide con la pagina del PDF.

I circuiti digitali sono realizzati in **logica CMOS**: per valutarne le prestazioni bisogna conoscere le caratteristiche di NMOS e PMOS. La lezione:
- richiama il modello del primo ordine del MOS;
- mostra perché quel modello non vale per i dispositivi attuali (effetti di canale corto) e introduce un modello più adatto, l'**α-power law**;
- studia il MOS **spento**, che non è mai del tutto spento (correnti di leakage);
- presenta le nuove generazioni di dispositivi.

Lo scopo non è studiare la fisica dei modelli, ma usarli in modo semplice (p.2).

---

## 1. Il transistore MOS (pp. 3–6)

### Struttura dell'NMOS (p.3)
- **Source** e **drain** sono due regioni di **tipo N** dentro un **substrato di tipo P**.
- Fra source e drain c'è il **canale**. Sopra il canale c'è un sottile strato di **ossido** isolante, e sopra l'ossido il **gate**.
- Il substrato, o **body**, si collega al **nodo a potenziale più basso** del circuito. Così le giunzioni fra source/drain (N) e substrato (P) sono sempre **polarizzate in inversa**, e non conducono.
- Il dispositivo **conduce quando $V_{GS} > V_T$**, dove $V_T$ è la **tensione di soglia**.

![[lez003-mos-p3-nmos-struttura.png]]
*p.3: l'NMOS, con source e drain $n^+$, il canale di lunghezza $L$ e larghezza $W$, l'ossido e il gate.*

> ⚠️ La slide scrive che in conduzione «la corrente fluisce dal source verso il drain». Questo vale per gli **elettroni**, che nell'NMOS vanno da source a drain. La **corrente convenzionale** va nel verso opposto, **da drain a source**, come indica la freccia del simbolo.

### Simboli (p.4)
- Nel corso si usano i **simboli semplificati** a tre terminali (G, D, S). La freccia sul source indica il verso della corrente.
- Il simbolo con il quarto terminale (il body) non si usa, per non appesantire gli schemi.

![[lez003-mos-p4-nmos-simboli.png]]
*p.4: i simboli dell'NMOS.*

> ⚠️ A p.4 la slide giustifica l'omissione del body dicendo che «B è collegato all'alimentazione positiva». È la frase della slide del PMOS copiata: per l'NMOS il body va al potenziale **più basso**, come detto a p.3.

### Geometria (p.5)
- I parametri geometrici principali sono la **lunghezza di canale $L$** (la distanza fra source e drain, nella direzione della corrente) e la **larghezza di canale $W$** (perpendicolare alla corrente).
- In logica CMOS **tutti i dispositivi hanno la $L$ minima** consentita dalla tecnologia, perché riducendo $L$ **migliorano tutti** i parametri: velocità, area, potenza.
- **$W$ è il grado di libertà del progettista.**

![[lez003-mos-p5-struttura-l-w.png]]
*p.5: $L$ e $W$.*

### Capacità di gate (p.6)
Gate e canale formano un **condensatore a facce piane e parallele**: un'armatura è il gate, l'altra il canale, il dielettrico è l'ossido. L'area delle armature è $W \cdot L$, la loro distanza è lo spessore dell'ossido $t_{ox}$. Come per ogni condensatore piano, $C = \varepsilon \cdot \text{area}/\text{distanza}$:

> 🧮 $$C_G = \varepsilon_{ox}\,\frac{W L}{t_{ox}} = W L\, C'_{ox},\qquad C'_{ox} = \frac{\varepsilon_{ox}}{t_{ox}}$$

- $\varepsilon_{ox}$: costante dielettrica dell'ossido di gate;
- $t_{ox}$: spessore dell'ossido;
- $C'_{ox}$: capacità di gate **per unità di area** (F/m²). Dipende solo dalla tecnologia, mentre $WL$ dipende dal progetto.

![[lez003-mos-p6-capacita-gate.png]]
*p.6: il condensatore fra gate e canale.*

---

## 2. Il modello del primo ordine (pp. 7–9)

### Le equazioni (p.7)
Il modello semplificato (*level 1*) descrive la corrente di un NMOS con **tre regioni** di funzionamento:

> 🧮 $$
> I_D = \begin{cases}
> 0 & V_{GS} < V_T \quad \text{(interdizione)}\\[4pt]
> K_n\left[(V_{GS}-V_T)\,V_{DS} - \tfrac12 V_{DS}^2\right] & V_{GS} > V_T;\ V_{DS} < V_{GS}-V_T \quad \text{(triodo)}\\[4pt]
> \tfrac12 K_n (V_{GS}-V_T)^2 & V_{GS} > V_T;\ V_{DS} > V_{GS}-V_T \quad \text{(pinch-off)}
> \end{cases}
> $$
> $$K_n = K'_n\,\frac{W}{L},\qquad K'_n = \mu_n C'_{ox} = \mu_n\,\frac{\varepsilon_{ox}}{t_{ox}}$$

- $K_n$ è il **fattore di corrente** (A/V²): cresce con $W/L$;
- $K'_n$ dipende solo dalla tecnologia;
- $\mu_n$ è la **mobilità** degli elettroni (sezione 4).

**Perché il confine fra triodo e pinch-off è $V_{DS} = V_{GS}-V_T$.** L'espressione di triodo è una parabola in $V_{DS}$. Il suo massimo si trova esattamente a $V_{DS} = V_{GS}-V_T$, e lì vale $\tfrac12 K_n(V_{GS}-V_T)^2$, cioè la corrente di pinch-off. Oltre quel punto il modello tiene la corrente costante al valore massimo: le due espressioni si raccordano senza salti.

**Effetto di substrato (body effect).** La soglia dipende dalla tensione fra source e substrato, e **cresce quando $V_{SB}$ cresce**. La dipendenza vera è più complessa, ma si approssima con una retta:
$$V_T \approx V_{TO} + k_\gamma\,V_{SB}$$
dove $V_{TO}$ è la soglia con $V_{SB} = 0$.

### Cosa prevede il modello (p.8)
Le caratteristiche del modello semplificato mostrano tre cose:
1. **netta separazione** fra triodo e pinch-off: la corrente diventa costante appena $V_{DS}$ supera $V_{GS}-V_T$;
2. in pinch-off $I_D$ cresce **quadraticamente** con $V_{GS}$: a passi uguali di $V_{GS}$ le curve si allontanano sempre di più;
3. corrente **trascurabile** in interdizione.

![[lez003-mos-p8-level1-caratteristiche.png]]
*p.8: le caratteristiche $I_D$–$V_{DS}$ del level 1. La curva tratteggiata $V_{DS} = V_{GS}-V_T$ separa la zona resistiva (triodo) da quella di saturazione.*

### Il modello non vale per i dispositivi attuali (p.9)
Le caratteristiche di un dispositivo attuale sono **molto diverse** da quelle del primo ordine. Le differenze sono tanto maggiori quanto **più piccola è $L$**:
- il primo ordine vale per dispositivi a **canale lungo**, con $L > 1$ µm;
- i dispositivi attuali hanno $L$ di **decine di nm** o meno.

![[lez003-mos-p9-iv-45nm.png]]
*p.9: caratteristiche di un NMOS da 45 nm, $V_{DD}$ = 1.1 V. La transizione fra triodo e saturazione è graduale, la corrente in saturazione continua a crescere con $V_{DS}$, e le curve sono quasi equispaziate.*

---

## 3. Gli effetti di canale corto (pp. 10–12)

Per capire i limiti del primo ordine bisogna conoscere i fenomeni dei dispositivi «a canale corto» e il loro effetto sulle caratteristiche **in conduzione**. I più importanti sono tre:
1. la **saturazione della velocità** dei portatori;
2. la **dipendenza della mobilità da $V_{GS}$**;
3. il **DIBL** (*Drain Induced Barrier Lowering*).

---

## 4. La degradazione della mobilità (pp. 13–14)

Quando il MOS conduce, la corrente dipende dal fattore
$$K = C'_{ox}\,\frac{W}{L}\,\mu$$

$\mu$ è la **mobilità**: lega la **velocità media** $v$ dei portatori (elettroni nell'NMOS, lacune nel PMOS) al **campo elettrico** $E$ fra drain e source:
$$|v| = \mu\cdot E,\qquad E \approx \frac{V_{DS}}{L}$$

Nel modello del primo ordine $\mu$ è costante. In realtà **non lo è**: due fenomeni la **riducono**:
1. $\mu$ diminuisce quando cresce **$V_{DS}$** → saturazione della velocità (sezione 5);
2. $\mu$ diminuisce quando cresce **$V_{GS}$** → sezione 6.

Si noti che $E \approx V_{DS}/L$: a parità di tensione, **più $L$ è piccola, più il campo è intenso**. Nei dispositivi corti i campi sono quindi molto più forti che in quelli lunghi.

---

## 5. La saturazione della velocità (pp. 15–18)

### Il fenomeno (pp. 15–16)
Quando il campo $E$ cresce, la relazione lineare $|v| = \mu E$ smette di valere: la velocità dei portatori **non è più proporzionale al campo**, ma **tende a saturare** a un valore massimo $v_{sat}$.

![[lez003-mos-p16-velocita-vs-campo.png]]
*p.16: la velocità in funzione del campo. Prima una zona lineare, poi la saturazione a $v = v_{sat}$.*

### Il modello semplificato (p.17)
Si suppone che la velocità sia proporzionale al campo fino a un **campo critico $E_c$**, e poi resti costante:

> 🧮 $$v = \begin{cases}\mu E & E < E_c\\ v_{sat} & E \ge E_c\end{cases}$$

![[lez003-mos-p17-velocita-spezzata.png]]
*p.17: il modello a spezzata.*

### L'effetto sulla corrente (p.18)
- Poiché $E \approx V_{DS}/L$, il campo raggiunge il valore critico quando $V_{DS}$ raggiunge un certo valore **$V_{sat}$**.
- Per $V_{DS} < V_{sat}$ la corrente in triodo è **la stessa** del modello semplificato.
- Per $V_{DS} > V_{sat}$ il campo supera quello critico: la velocità dei portatori satura, e **con essa la corrente**.
- **$V_{sat}$ è tanto più piccola quanto più $L$ è piccola**, perché il campo medio è $V_{DS}/L$.

**Risultato:** $I_D$ **satura prima** di quanto preveda il modello semplificato: a $V_{DS} = V_{sat}$ invece che a $V_{DS} = V_{GS}-V_T$.

---

## 6. La mobilità che cala con $V_{GS}$ (pp. 19–21)

### Il fenomeno (p.19)
- Aumentando $V_{GS}$ aumenta il campo elettrico **verticale** che attrae i portatori verso l'**interfaccia fra canale e ossido**.
- Lì i portatori si muovono peggio: il loro moto da source a drain è ostacolato, e la velocità media diminuisce.
- **Conseguenza:** la corrente cresce **meno** con $V_{GS}$ di quanto preveda il modello semplificato. In saturazione $I_D$ dipende da $V_{GS}$ in modo **quasi lineare**, non quadratico.

### Le due osservazioni sul dispositivo da 45 nm (pp. 20–21)
Sulle caratteristiche reali ($L$ = 45 nm, $W$ = 450 nm):
- le curve **saturano prima** di $V_{GS}-V_T$, anche se in questo esempio la saturazione è poco evidente: è l'effetto della saturazione della velocità;
- le curve sono **quasi equispaziate**: a passi uguali di $V_{GS}$ corrispondono salti di corrente quasi uguali, quindi in saturazione **la corrente cresce quasi linearmente con $V_{GS}$**.

![[lez003-mos-p20-limitazioni-canale-lungo.png]]
*p.20: le curve per $V_{GS}$ = 0.8, 0.9, 1.0 V; le frecce rosse fra curve consecutive hanno lunghezza circa uguale.*

![[lez003-mos-p21-id-vgs-lungo-vs-corto.png]]
*p.21: $I_D$ in funzione di $V_{GS}$, con il MOS in saturazione. Canale lungo: andamento quadratico. Canale corto: andamento circa lineare.*

---

## 7. Il DIBL (pp. 22–23)

Nei dispositivi a canale corto **la tensione fra drain e source modifica la soglia**: $V_T$ **diminuisce** quando $V_{DS}$ cresce. Il fenomeno si chiama **Drain Induced Barrier Lowering** e si modella così:

> 🧮 $$V_T \approx V_{TO} - \eta\,V_{DS}$$

**Conseguenza:** in «saturazione» la corrente **non è affatto costante**. Al crescere di $V_{DS}$ la soglia scende, quindi $V_{GS}-V_T$ aumenta, e con esso la corrente.

![[lez003-mos-p22-dibl-vt-vds.png]]
*p.22: la soglia in funzione di $V_{DS}$.*

![[lez003-mos-p23-dibl-id-vds.png]]
*p.23: dispositivo da 45 nm. La corrente cresce sensibilmente con $V_{DS}$ anche in saturazione, per il DIBL.*

---

## 8. Il modello α-power law (pp. 24–28)

È un **modello empirico**: non viene dalla fisica, ma riproduce le caratteristiche reali con pochi parametri. Si costruisce in tre passi.

### Passo 1: il primo ordine riscritto (p.24)
Il modello del primo ordine si può riscrivere in questa forma, **del tutto equivalente**:
$$
I_D = \begin{cases}
0 & V_{GS} < V_T\\[3pt]
I_{sat} = \tfrac{K}{2}(V_{GS}-V_T)^2 & V_{DS} > V_{DS,sat}\\[3pt]
I_{sat}\left[2\dfrac{V_{DS}}{V_{DS,sat}} - \left(\dfrac{V_{DS}}{V_{DS,sat}}\right)^2\right] & V_{DS} < V_{DS,sat}
\end{cases}
\qquad V_{DS,sat} = V_{GS}-V_T
$$

Verifica della regione di triodo: sostituendo $I_{sat}$ e $V_{DS,sat}$,
$$\tfrac{K}{2}(V_{GS}-V_T)^2\left[\frac{2V_{DS}}{V_{GS}-V_T} - \frac{V_{DS}^2}{(V_{GS}-V_T)^2}\right] = K\left[(V_{GS}-V_T)V_{DS} - \tfrac12V_{DS}^2\right]$$
cioè proprio l'espressione di triodo del primo ordine.

### Passo 2: la generalizzazione (p.25)
Si sostituiscono due espressioni:
- $I_{sat} = B\,(V_{GS}-V_T)^{\alpha}$;
- $V_{DS,sat} = D\,(V_{GS}-V_T)^{\alpha/2}$.

$B$, $\alpha$, $D$, insieme a $V_T$, sono i **parametri del modello**:
- con **$\alpha = 2$, $B = K/2$, $D = 1$** si ritrova esattamente il **primo ordine**;
- con **$\alpha = 1$** il comportamento è quello della **velocità saturata**: la corrente di saturazione dipende **linearmente** da $V_{GS}-V_T$.

### Passo 3: le equazioni finali (p.26)
- In generale **$1 \le \alpha \le 2$**, e **$\alpha$ tende a 1 quando $L$ diminuisce**.
- Si aggiunge il termine correttivo **$(1+\lambda V_{DS})$**, che descrive la crescita della corrente in saturazione, dovuta soprattutto al **DIBL**.

> 🧮 $$
> I_D = \begin{cases}
> 0 & V_{GS} < V_T \quad\text{(interdizione)}\\[3pt]
> I_{sat} = B\,(V_{GS}-V_T)^{\alpha}\,(1+\lambda V_{DS}) & V_{GS} > V_T;\ V_{DS} > V_{DS,sat} \quad\text{(saturazione)}\\[3pt]
> I_{sat}\left[2\dfrac{V_{DS}}{V_{DS,sat}} - \left(\dfrac{V_{DS}}{V_{DS,sat}}\right)^2\right] & V_{GS} > V_T;\ V_{DS} < V_{DS,sat} \quad\text{(triodo)}
> \end{cases}
> \qquad V_{DS,sat} = D\,(V_{GS}-V_T)^{\alpha/2}
> $$

Ogni parametro corrisponde a un effetto di canale corto:
- $\alpha < 2$: dipendenza quasi lineare da $V_{GS}$ (saturazione della velocità e mobilità che cala con $V_{GS}$);
- $V_{DS,sat} < V_{GS}-V_T$: saturazione anticipata;
- $\lambda$: corrente crescente in saturazione (DIBL).

### Il fit sul dispositivo da 45 nm (p.27)
Con $L$ = 45 nm e $W$ = 450 nm i parametri sono:

| $V_T$ | $\alpha$ | $B$ | $D$ | $\lambda$ |
|---|---|---|---|---|
| 0.36 V | 1.16 | 5.9E-4 | 0.50 | 0.76 |

$\alpha$ = 1.16 è già vicino a 1: il dispositivo è fortemente a canale corto.

![[lez003-mos-p27-alpha-power-fit.png]]
*p.27: il modello (linee) sovrapposto al dispositivo (asterischi).*

### $B$ è proporzionale a $W$ (p.28)
La corrente di saturazione è proporzionale a $B$, quindi $B$ è proporzionale a $W/L$. Poiché $L$ è la minima della tecnologia, **uguale per tutti** i dispositivi, **$B$ è proporzionale alla larghezza $W$**. Raddoppiare $W$ raddoppia la corrente.

---

## 9. Il PMOS (pp. 29–32)

### Struttura (pp. 29–30)
- Source e drain sono di **tipo P** dentro un **substrato N**.
- Il body si collega al **nodo a potenziale più alto** (l'alimentazione positiva), così le giunzioni restano in inversa.
- Il dispositivo conduce quando $V_{GS} < -V_{TP}$ (con $V_{TP}$ inteso come modulo), cioè quando il gate è abbastanza **più basso** del source. La corrente va **dal source verso il drain**.

![[lez003-mos-p29-pmos-struttura.png]]
*p.29: il PMOS.*

![[lez003-mos-p30-pmos-simboli.png]]
*p.30: i simboli del PMOS; nel corso si usano quelli semplificati.*

### Le equazioni (pp. 31–32)
Si usano le stesse equazioni dell'NMOS, con queste sostituzioni:
- $V_{SG}$ al posto di $V_{GS}$;
- $V_{SD}$ al posto di $V_{DS}$;
- $|V_{TP}|$ al posto di $V_T$.

La corrente $i_D$ è positiva quando **esce dal drain**. Così tutte le grandezze del PMOS in conduzione sono positive, come per l'NMOS.

> 🧮 $$
> I_D = \begin{cases}
> 0 & V_{SG} < |V_{TP}|\\[3pt]
> I_{sat} = B_p\,(V_{SG}-|V_{TP}|)^{\alpha_p}\,(1+\lambda_pV_{SD}) & V_{SG} > |V_{TP}|;\ V_{SD} > V_{SD,satp}\\[3pt]
> I_{sat}\left[2\dfrac{V_{SD}}{V_{SD,satp}} - \left(\dfrac{V_{SD}}{V_{SD,satp}}\right)^2\right] & V_{SG} > |V_{TP}|;\ V_{SD} < V_{SD,satp}
> \end{cases}
> \qquad V_{SD,satp} = D_p\,(V_{SG}-|V_{TP}|)^{\alpha_p/2}
> $$

> ⚠️ A p.32 la condizione di triodo è scritta «$V_{SG} < |V_{TP}|$»: quella corretta è $V_{SG} > |V_{TP}|$, come nella riga della saturazione.

![[lez003-mos-p31-pmos-convenzioni.png]]
*p.31: tensioni e verso della corrente del PMOS.*

---

## 10. La temperatura (p.33)

Quando la temperatura aumenta ci sono **due fenomeni contrastanti**:
1. **mobilità e velocità** dei portatori **diminuiscono**: la corrente di saturazione **diminuisce**;
2. la **soglia** $V_T$ **diminuisce**: la corrente di saturazione **aumenta**.

A seconda della tecnologia prevale l'uno o l'altro:
- se prevale il primo, il caso **più critico** per la velocità del circuito è la **temperatura massima** di funzionamento;
- se prevale il secondo, è la **temperatura minima**.

**Nelle ultime generazioni tende a prevalere il secondo.**

---

## 11. Le correnti di leakage (pp. 34–38)

In un MOS **interdetto** la corrente **non è nulla**: passano delle **correnti di perdita**, o *leakage*. I meccanismi sono tre:

| Meccanismo | Descrizione |
|---|---|
| **$I_1$ — giunzioni** (p.36) | le giunzioni source-substrato e drain-substrato sono diodi **polarizzati in inversa**, in cui passa comunque una debole corrente inversa. In genere **trascurabile** |
| **$I_3$ — gate** (p.37) | il gate è isolato dall'ossido, ma passa comunque corrente per **effetto tunnel**. Cresce **esponenzialmente** quando $t_{ox}$ diminuisce, e diventa apprezzabile nelle tecnologie più spinte |
| **$I_2$ — sottosoglia** (p.38) | la corrente fra drain e source **non si azzera** quando $V_{GS}$ scende sotto $V_T$. **È la componente predominante** nelle tecnologie attuali |

![[lez003-mos-p35-leakage-meccanismi.png]]
*p.35: i tre meccanismi di leakage in un NMOS.*

**Perché la corrente di gate è un problema.** Il fattore di corrente vale $K_p \propto \varepsilon_{ox}/t_{ox}$: per avere più corrente si tende a **ridurre $t_{ox}$**, ma così cresce il tunneling. Nei processi più avanzati si usano ossidi con **costante dielettrica elevata**: aumentano $K_p$ **senza** ridurre $t_{ox}$.

---

## 12. La conduzione sottosoglia (pp. 39–42)

### La corrente sottosoglia (p.39)
In **debole inversione**, cioè sotto soglia, la corrente vale:

> 🧮 $$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_T}{nV_{th}}}\left(1-e^{\frac{-V_{DS}}{V_{th}}}\right)$$

- $V_T$: tensione di soglia;
- $V_{th} = kT/q$: **tensione termica**, 26 mV a temperatura ambiente;
- $n$: una costante fra **1 e 2**;
- $I_{D0}$: la corrente che scorre quando $V_{GS} = V_T$ e $V_{DS} \gg V_{th}$.

### Con DIBL ed effetto body (p.40)
La soglia dipende da $V_{DS}$ (DIBL) e da $V_{SB}$ (effetto body): $V_T = V_{TO} - \eta V_{DS} + k_\gamma V_{SB}$. Sostituendo:
$$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}\left(1-e^{\frac{-V_{DS}}{V_{th}}}\right)$$

Se $V_{DS}$ supera un **centinaio di mV**, il termine in parentesi vale circa 1: per esempio con 100 mV, $e^{-100/26} \approx 0.02$. Quindi:

> 🧮 $$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}$$

### L'andamento esponenziale (p.41)
- In un grafico **semi-logaritmico** si vede che sotto soglia **la corrente cresce esponenzialmente** con $V_{GS}$: è una retta.
- La **pendenza sottosoglia** (*subthreshold slope*, $S$) è l'**aumento di $V_{GS}$** che serve per **moltiplicare per 10** la corrente.

![[lez003-mos-p41-sottosoglia-semilog.png]]
*p.41: $I_D$ in funzione di $V_{GS}$ in scala semi-logaritmica.*

### La corrente di OFF (p.42)
La corrente che passa con **$V_{GS} = 0$**, cioè con il MOS spento, si chiama **corrente di OFF**:

> 🧮 $$I_{OFF} \approx I_{D0}\,e^{\frac{-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}$$

**La $I_{OFF}$ provoca una dissipazione di potenza statica non trascurabile**: scorre sempre, anche quando il circuito non commuta.

![[lez003-mos-p42-ioff-inverter.png]]
*p.42: la corrente di OFF scorre anche con il MOS spento.*

---

## 13. La subthreshold slope (pp. 43–46)

### Quanto vale $S$ (p.43)
Si prendono due punti della retta sottosoglia:
- a $V_{GS} = V^*$ la corrente è $I'_D = I_{D0}\,e^{(V^* - V_T)/(nV_{th})}$;
- a $V_{GS} = V^* + S$ la corrente è $I''_D = I_{D0}\,e^{(V^* + S - V_T)/(nV_{th})}$.

Il rapporto vale $I''_D/I'_D = e^{S/(nV_{th})}$. Per definizione di $S$ deve valere 10, quindi $S/(nV_{th}) = \ln(10)$:

> 🧮 $$S = nV_{th}\ln(10) \approx 60\,n\ \text{mV}\quad\text{(a temperatura ambiente)}$$

Il conto: $V_{th} \approx 25$ mV e $\ln 10 \approx 2.3$, quindi $25 \times 2.3 \approx 60$ mV. In un processo CMOS standard **$n \approx 1.7$**, quindi **$S \approx 100$ mV**: servono circa 100 mV di $V_{GS}$ per moltiplicare la corrente per 10.

![[lez003-mos-p43-subthreshold-slope.png]]
*p.43: la pendenza sottosoglia nel grafico semi-logaritmico.*

### La corrente in base 10 (p.44)
Da $S = nV_{th}\ln 10$ si ricava $nV_{th} = S/\ln 10$. Sostituendo nell'esponente:
$$I_D \approx I_{D0}\,e^{\frac{(V_{GS}-V_T)\ln 10}{S}} = I_{D0}\,10^{\frac{V_{GS}-V_T}{S}}$$

Con $V_{GS} = 0$ si ottiene la corrente di OFF, e da questa $I_{D0}$:

> 🧮 $$I_{OFF} = I_{D0}\,10^{\frac{-V_T}{S}},\qquad I_{D0} = I_{OFF}\,10^{\frac{V_T}{S}}$$

### Il rapporto $I_{D0}/I_{OFF}$ (pp. 45–46)
> 🧮 $$\frac{I_{D0}}{I_{OFF}} = 10^{\frac{V_T}{S}}$$

- È una stima del rapporto fra la corrente con il dispositivo **acceso** e quella con il dispositivo **spento**.
- Deve essere **il più grande possibile**, perché il MOS si comporti come un buon interruttore.

**Esempio (p.46):** $V_{T0}$ = 250 mV, $S$ = 100 mV. Si trascura l'effetto di $V_{DS}$ sulla soglia e si suppone il source allo stesso potenziale del substrato.
- $V_T/S = 2.5$, quindi $I_{D0}/I_{OFF} = 10^{2.5} \approx 330$ (il valore esatto è 316).
- Se $S$ = 70 mV: $V_T/S = 3.57$, quindi $I_{D0}/I_{OFF} = 10^{3.57} \approx 3700$.

Ridurre $S$ di 30 mV aumenta il rapporto di più di 10 volte. **Ridurre la subthreshold slope è molto importante** per limitare il leakage a parità di corrente in conduzione.

![[lez003-mos-p45-id0-ioff.png]]
*p.45: $I_{D0}$ e $I_{OFF}$ nel grafico semi-logaritmico.*

### Effetti termici (p.47)
$$I_{OFF} = I_{D0}\,e^{\frac{-V_T}{nV_{th}}}$$

Quando la temperatura sale, $I_{OFF}$ **aumenta esponenzialmente**, per due motivi:
- $V_{th}$ è proporzionale alla temperatura assoluta, quindi l'esponente $-V_T/(nV_{th})$ diventa meno negativo;
- la soglia $V_T$ diminuisce con la temperatura.

---

## 14. Le nuove generazioni di MOS (pp. 48–57)

Sono state sviluppate per tre scopi:
- migliorare le caratteristiche;
- contenere la corrente di leakage;
- migliorare il **controllo della corrente da parte del gate**.

### Strained silicon (p.49)
Per **aumentare la mobilità** dei portatori nel canale si inducono **stress meccanici** nel cristallo di silicio:
- nell'**NMOS** si crea una **trazione** nel canale, con un film di materiale che circonda il gate;
- nel **PMOS** si crea una **compressione** nel canale, impiantando **silicio-germanio** nelle regioni di source e drain.

![[lez003-mos-p49-strained-silicon.png]]
*p.49: trazione nell'NMOS e compressione nel PMOS.*

### UTB SOI (pp. 50–52)
- Nei MOS **ultra thin body** (UTB) il canale è **sottilissimo** (pochi nm) ed è cresciuto **su uno strato isolante di ossido**: è la tecnologia **SOI**, *Silicon On Insulator*.
- Con il SOI **si azzera il leakage delle giunzioni** con il substrato, perché sotto il canale c'è isolante.
- Quando il dispositivo è spento, il sottile strato di silicio del canale è **completamente svuotato** di portatori (*fully-depleted SOI*).
- Questo, insieme allo spessore ridottissimo del canale, **migliora il controllo del gate** sulla corrente e **riduce il leakage**. In particolare **diminuisce la subthreshold slope**.

![[lez003-mos-p50-bulk-vs-soi.png]]
*p.50: dispositivo bulk e dispositivo SOI.*

![[lez003-mos-p52-utb-subthreshold.png]]
*p.52: il SOI migliora la pendenza sottosoglia.*

### FinFET (pp. 53–55)
- Il canale è **ruotato di 90°** rispetto al MOS tradizionale e forma una **«pinna»** (*fin*), circondata dal gate **su tre lati**.
- In conduzione la corrente scorre lungo i **tre lati** della pinna avvolti dal gate; per questo il dispositivo si chiama anche **trigate**.
- La larghezza di canale è la somma dei tre lati:
$$W = 2W_1 + W_2$$
  dove $W_1$ è l'altezza della pinna (due lati) e $W_2$ il suo spessore (il lato in alto).
- La lunghezza di canale coincide con la **lunghezza della pinna**.
- **In un singolo FinFET $W$ è fissata dalla tecnologia.** Per avere una $W$ maggiore si collegano **due o più dispositivi in parallelo**.

![[lez003-mos-p53-evoluzione-finfet.png]]
*p.53: dal MOS tradizionale all'UTB al FinFET.*

![[lez003-mos-p55-finfet-larghezza.png]]
*p.55: $W = 2W_1 + W_2$.*

### Oltre il FinFET (pp. 56–57)
- La pinna è **divisa in più strati sovrapposti**. Ognuno è un transistore «elementare» **circondato dal gate su quattro lati**, così il gate controlla la corrente in modo ancora più efficace.
- **Cronologia dei nodi:**
  - l'ultimo nodo con dispositivi **planari** è stato il **28 nm**;
  - dai **16 nm** in poi le tecnologie sono **FinFET**;
  - il nodo attuale (2026) è il **GAAFET** (*Gate All Around*) a **2 nm**, basato su **nanosheet** o **nanowire**.

![[lez003-mos-p56-nanosheet.png]]
*p.56: la pinna divisa in nanosheet.*

---

## Domande da esame

- Struttura del MOS e collegamento del body (NMOS e PMOS); perché $L$ minima; capacità di gate.
- Modello del primo ordine: regioni, condizioni, effetto body; cosa prevede e perché non vale per i dispositivi attuali.
- Gli effetti di canale corto e come cambiano le caratteristiche.
- Saturazione della velocità: modello a spezzata, $V_{sat}$ e dipendenza da $L$.
- Mobilità che cala con $V_{GS}$: meccanismo ed effetto.
- DIBL: definizione, modello, effetti su $I_D$ e $I_{OFF}$.
- α-power law: come si costruisce, significato dei parametri, casi $\alpha = 2$ e $\alpha = 1$, $B \propto W$.
- PMOS: sostituzioni e convenzioni.
- Temperatura: effetti su $I_{sat}$ e su $I_{OFF}$.
- Leakage: i tre meccanismi, quale domina, ossidi ad alta costante dielettrica.
- Sottosoglia, $I_{OFF}$ e potenza statica; ricavare $S = nV_{th}\ln 10$ e $I_{D0}/I_{OFF} = 10^{V_T/S}$; l'esempio numerico.
- Strained silicon, UTB SOI, FinFET, GAAFET.

_Aggiornato: 2026-10-10 — file unico per il PDF_
