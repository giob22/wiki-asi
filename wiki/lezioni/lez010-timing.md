---
tipo: lezione
file_raw: "Lez010-timing.pdf"
lezione: 14
pagine: "1-44"
---

# Lezione 14 — Temporizzazione dei sistemi sequenziali

> PDF: [[Lez010-timing.pdf]]. Il numero di pagina del PDF coincide con quello stampato sulle slide. Le annotazioni a mano sulle slide sono marcate ✍️ e vanno verificate.

La lezione risponde a una domanda: **quanto può essere breve il periodo del clock** di un sistema sequenziale sincrono, e **che cosa deve valere** perché i registri memorizzino i dati giusti.
- I tre **parametri di timing** di un flip-flop: setup, hold, clock-to-q.
- I **vincoli di setup e di hold** su un cammino registro → logica → registro.
- Il **pipelining**, che accorcia il periodo aggiungendo registri.
- Le **non idealità del clock**: **skew** e **jitter**, e come cambiano i due vincoli.

---

## 1. I parametri di timing di un flip-flop (pp. 2–4)

Idealmente un flip-flop **memorizza istantaneamente** il dato presente sull'ingresso $D$ in corrispondenza del **fronte attivo** (salita o discesa) del clock. In pratica servono tre grandezze:

| Parametro | Simbolo | Definizione |
|---|---|---|
| **Tempo di setup** | $t_s$ | il dato $D$ deve essere **stabile con un certo anticipo prima del fronte** del clock: è il **tempo minimo richiesto** (p.2) |
| **Tempo di hold** | $t_h$ | il dato $D$ deve restare **stabile anche per un certo intervallo dopo il fronte**: è il **tempo minimo necessario** (p.3) |
| **Ritardo clock-to-q** | $t_q$ | il dato in uscita **non cambia subito** al fronte del clock, ma **solo dopo un certo ritardo** (p.4) |

![[lez010-timing-p2-setup.png]]
*p.2: CLK, il dato D stabile attorno al fronte (setup prima, hold dopo) e l'uscita Q che cambia dopo $t_{c2q}$.*

![[lez010-timing-p3-hold.png]]
*p.3: setup e hold insieme.*

![[lez010-timing-p4-clock-to-q.png]]
*p.4: i tre parametri.*

Ricapitolando, **un flip-flop si caratterizza con tre parametri: tempo di setup, tempo di hold, ritardo clock-to-q**.

---

## 2. Sistemi sequenziali (pp. 5–7)

### La macchina a stati finiti (p.5)
Le **macchine a stati finiti** forniscono un modo **sistematico** per progettare **sistemi sequenziali sincroni**, data una specifica funzionale.
- I **registri** memorizzano i segnali di **stato corrente**.
- Un **sistema combinatorio**, a partire dallo stato corrente e dagli ingressi, produce le **uscite** e lo **stato futuro**, che prende il posto dello stato corrente al fronte di clock successivo.
- **Moore:** le uscite dipendono **solo dallo stato corrente**. **Mealy:** dipendono **sia dallo stato corrente sia dagli ingressi primari** (→ [[lez007-verilog-05]]).

![[lez010-timing-p5-fsm-schema.png]]
*p.5: logica combinatoria con registri in retroazione ($n$ bit di stato).*

### L'architettura pipelined (p.6)
In un sistema **pipelined** i dati **fluiscono da un registro al successivo**, dopo essere stati elaborati da **blocchi combinatori**.

![[lez010-timing-p6-pipelined.png]]
*p.6: la catena R₁ → logica → R₂ → logica → R₃ con un solo clock.*

✍️ Appunto di p.6: «architettura pipelined».

### Il cammino sincrono (p.7)
In **entrambi i casi** (FSM e pipeline) **i dati percorrono un cammino che parte dall'uscita $Q$ di un registro, attraversa un sistema combinatorio e termina sull'ingresso $D$ di un altro registro** (nella FSM è lo stesso registro, a cui il cammino ritorna).

✍️ Appunti di p.7: sotto $R_1$ «lancia il dato», sotto $R_2$ «riceve il dato».

![[lez010-timing-p7-cammino-sincrono.png]]
*p.7: il cammino dei dati nella FSM e nella pipeline (in rosso).*

---

## 3. I vincoli di temporizzazione (pp. 8–12)

### Il sistema di riferimento (p.8)
Per discutere i vincoli si fa riferimento, **senza perdita di generalità**, a un sistema pipelined: $R_1$ → logica combinatoria → $R_2$, con il clock che arriva a $R_1$ al tempo $t_{CLK1}$ e a $R_2$ a $t_{CLK2}$. Chiamiamo $x$ l'uscita di $R_1$ e $y$ l'uscita della logica (ingresso di $R_2$). I parametri che caratterizzano il sistema:
- $t_q$, $t_s$, $t_h$: dei **registri**;
- $t_{c,min}$, $t_{c,max}$: **ritardo minimo e massimo** del sistema combinatorio;
- $T$: **periodo del clock**.

✍️ Appunto di p.8: sono valori «aleatori anche loro» (lettura incerta).

![[lez010-timing-p8-timing-constraints.png]]
*p.8: il sistema di riferimento.*

Per una **corretta temporizzazione** devono essere soddisfatti **i vincoli sul tempo di setup e sul tempo di hold per tutti i registri** del sistema (p.9). ✍️ «Devo rispettare due vincoli per far funzionare il circuito: tempo di hold e setup» (p.10).

### Il vincolo di setup (p.10)
Si suppone che i registri siano attivi sul **fronte di discesa** del clock.
- All'$n$-esimo fronte il dato di ingresso viene memorizzato in $R_1$, la cui uscita $x$ è disponibile **dopo $t_q$**.
- Il sistema combinatorio inizia la sua elaborazione e l'uscita $y$ si **assesta dopo $t_{c,max}$**.
- Perché $y$ sia memorizzato correttamente in $R_2$ all'$(n+1)$-esimo fronte, deve valere il vincolo di setup su $R_2$.

**Derivazione.** Il dato arriva a $R_2$ al tempo $t_q + t_{c,max}$ dal fronte $n$, e deve esserci **già $t_s$ prima** del fronte $n+1$, che arriva al tempo $T$:
$$
\begin{aligned}
t_q + t_{c,max} + t_s &\le T && \text{tempo di arrivo + setup} \le \text{istante del fronte } n+1
\end{aligned}
$$

> 🧮 $$T \ge t_q + t_{c,max} + t_s$$

✍️ Appunto di p.10: vale **in assenza di skew e jitter** (sezioni 6–10).

![[lez010-timing-p10-vincolo-setup.png]]
*p.10: il vincolo di setup, con $y_n$ e $y_{n+1}$.*

### Il vincolo di hold (p.11)
Quando giunge l'$n$-esimo fronte, l'uscita $y$ **comincia a variare** dopo il ritardo clock-to-q di $R_1$ **e** dopo $t_{c,min}$. Per rispettare l'hold, **$y$ deve restare stabile dopo il fronte $n$-esimo per un tempo non inferiore a $t_h$**: il nuovo dato non deve arrivare troppo presto.

> 🧮 $$t_q + t_{c,min} \ge t_h$$

![[lez010-timing-p11-vincolo-hold.png]]
*p.11: il vincolo di hold, con il dato $y_n$ che deve restare stabile.*

### Riepilogo e commenti (p.12)

| | Vincolo di setup | Vincolo di hold |
|---|---|---|
| Formula | $T \ge t_q + t_{c,max} + t_s$ | $t_q + t_{c,min} \ge t_h$ |
| Dipende da | il **massimo** ritardo del sistema combinatorio | il **minimo** ritardo; **non dipende dal periodo** |
| Effetto | **determina la massima frequenza di clock** | se violato, il circuito non funziona a nessuna frequenza |

- La **figura di merito del registro** è la somma **setup + clock-to-q**.
- Se per ogni registro $t_q > t_h$ il vincolo di hold **sembra automaticamente verificato**; la slide anticipa che **questa condizione non è in generale sufficiente** (si vedrà con lo skew, sezione 8).

✍️ Appunti di p.12:
- setup: «vincolo prestazionale»; «grado di libertà → posso aumentare il periodo» (un'altra annotazione vicino a $t_s$ è illeggibile);
- hold: «**vincolo più importante**»; «se non aggiustato non è superabile» (non si risolve cambiando il periodo, perché non dipende da $T$).

![[lez010-timing-p12-setup-hold-riepilogo.png]]
*p.12: i due vincoli a confronto, con gli appunti.*

---

## 4. Il pipelining (pp. 13–18)

### Perché (p.13)
- La frequenza di clock è **limitata dal massimo ritardo** nel cammino fra un registro e il successivo.
- In molte applicazioni si può **aumentare la frequenza aggiungendo registri**, che **«spezzano»** il cammino riducendone il ritardo massimo.
- I registri di pipelining **modificano il comportamento** del sistema: si possono introdurre solo se queste modifiche sono accettabili (**latenza**, sotto).

### L'esempio (pp. 14–16)
Si vuole calcolare il **logaritmo del valore assoluto della somma di due ingressi** $a$ e $b$, con registri in ingresso e in uscita. Siano $t_{c,max1}$, $t_{c,max2}$, $t_{c,max3}$ i ritardi massimi dell'**addizionatore**, del **valore assoluto** e del **logaritmo**.

**Senza pipelining:** i tre blocchi stanno in un solo cammino:
$$T = t_q + t_s + t_{c,max1} + t_{c,max2} + t_{c,max3}$$

![[lez010-timing-p14-pipelining-esempio.png]]
*p.14: il sistema senza pipelining.*

**Con due registri di pipelining** (in arancione, uno dopo l'addizionatore e uno dopo il valore assoluto) il cammino più lungo è quello del blocco più lento:
$$T_{pipe} = t_q + t_s + \max(t_{c,max1},\,t_{c,max2},\,t_{c,max3})$$

![[lez010-timing-p15-pipelining-registri.png]]
*p.15: il sistema con i due registri aggiunti.*

**Quanto si guadagna (p.16).** Il pipelining **riduce il periodo** (aumenta la frequenza). Il miglioramento è **massimo se i tre ritardi sono uguali**: ponendo $t_{c,max1} = t_{c,max2} = t_{c,max3} = t_c$,
$$T = t_q + t_s + 3\,t_c,\qquad T_{pipe} = t_q + t_s + t_c$$
e la parte combinatoria si riduce a un terzo. In generale il pipelining è **tanto più efficace quanto più sono bilanciati i ritardi fra gli stadi**. Non si riduce mai oltre $t_q + t_s$.

✍️ Appunto di p.16: «il problema di questa tecnica è la **latenza**; a regime il circuito ha **un'uscita a ogni clock**».

### La latenza (pp. 17–18)
L'introduzione dei registri di pipelining **modifica il funzionamento** introducendo una **latenza**: il **primo dato di uscita** è disponibile **dopo un numero maggiore di cicli di clock** (**latenza iniziale**); poi si ottiene **un'uscita a ogni colpo di clock**. La slide di p.17 mostra la pipeline con la tabella (ancora vuota) «Clock Period – Adder – Absolute Value – Logarithm»: a ogni periodo ciascuno stadio lavora su un dato diverso.

![[lez010-timing-p17-pipelining-latenza.png]]
*p.17: i registri di pipeline e la tabella degli stadi.*

La tecnica è **molto efficace** quando:
- serve una **frequenza di clock elevata**;
- si possono introdurre i registri **bilanciando i ritardi** degli stadi;
- si può **accettare la latenza**.

---

## 5. Esempio: pipelining di un addizionatore carry ripple (pp. 19–21)

L'addizionatore a **4 bit** è una cascata di quattro celle (somma + riporto) da $A_0,B_0,C_{in}$ a $S_0$…$S_3$ e al riporto in uscita. Lo schema si ridisegna **in diagonale** per evidenziare la **cascata** (p.19, ✍️ «si può fare ogni volta che posso rappresentare il percorso dei dati da sinistra verso destra»).

![[lez010-timing-p19-adder-cascata.png]]
*p.19: lo stesso addizionatore, ridisegnato in modo da vedere la cascata delle celle.*

**Due stadi di pipeline (p.20).** Si inseriscono registri sulle linee tratteggiate azzurre: **ogni punto nero è un registro** e **tutti hanno il clock in comune**. Ogni stadio contiene **due celle**, e il cammino più lungo attraversa il riporto della prima e la somma della seconda:
$$T_{min} = t_s + t_q + (t_{p,sum} + t_{p,carry})$$

![[lez010-timing-p20-adder-pipeline-due-stadi.png]]
*p.20: i registri (punti neri) inseriti nell'addizionatore.*

**Tre livelli di pipeline (p.21).** I registri sono così fitti che ogni stadio contiene **una sola cella**, e il cammino più lungo è il maggiore fra somma e riporto:
$$T_{min} = t_s + t_q + \max\left(t_{p,sum},\,t_{p,carry}\right)$$

![[lez010-timing-p21-adder-pipeline-tre-livelli.png]]
*p.21: un registro ogni cella.*

---

## 6. Le non idealità del clock (pp. 22–29)

Il clock è la **«base dei tempi»**: con i suoi fronti scandisce il susseguirsi degli eventi. **Idealmente** giunge **simultaneamente a tutti i registri** e ha **un periodo $T$ ben definito** (p.23). Nella pratica ci sono due non idealità:

| Non idealità | Cosa è |
|---|---|
| **Clock skew** | il ritardo del sistema di distribuzione fa sì che il clock **non giunga simultaneamente** a tutti i registri |
| **Clock jitter** | il periodo non è perfettamente costante: c'è **un'incertezza temporale fra due fronti consecutivi** |

Le cause: ritardi di **interconnessioni e buffer** (skew), variabilità della **frequenza** e fluttuazione dei ritardi (jitter) (p.24).

![[lez010-timing-p24-skew-jitter-forme-donda.png]]
*p.24: skew (spostamento fra i clock di due registri) e jitter (incertezza sul fronte).*

### Cause dello skew (pp. 25–26)
Il **clock skew** è la **differenza dei tempi di arrivo del fronte del clock a due registri**, posti in due punti diversi del chip. Le tre componenti (→ [[lez009-clock]]):
- **sistematico:** ritardi **non bilanciati** di interconnessioni e buffer: fattore **deterministico**, **minimizzabile in progetto**;
- **componente casuale:** **tolleranze** dei parametri delle linee e dei dispositivi dei buffer;
- **componente di drift:** variazioni di **temperatura** del chip, che sbilanciano i ritardi.

### Il jitter (pp. 27–28)
Il periodo non è costante: ha un **valore medio $T$** cui si somma una **componente aleatoria a media nulla** (il **jitter**).

**Cause:**
- **jitter del generatore di clock**;
- **rapide variazioni dei ritardi dei buffer**, dovute a fluttuazioni della tensione di alimentazione.

✍️ Appunti di p.28:
- cause: «cross talk»; «PLL è un circuito ⇒ ha un suo jitter»; «variazioni di tensione»; «temperatura ⇒ cambia molto lentamente, ma in alcuni casi la variazione potrebbe essere veloce»;
- «**skew** ⇒ qualcosa che posso sapere; **jitter** ⇒ non ho controllo».

![[lez010-timing-p28-cause-jitter.png]]
*p.28: le cause del jitter, con gli appunti.*

### Le incertezze (p.29)
Skew e jitter rappresentano, **cumulativamente**, delle **incertezze sui tempi di arrivo del clock** e vanno **portati in conto** per garantire una corretta temporizzazione.

---

## 7. Skew positivo e negativo (pp. 30–33)

**Skew positivo (p.30).** Si considera un sistema pipelined con skew determinato da un ritardo sulla linea di distribuzione. Se il clock è **distribuito nello stesso verso in cui fluiscono i dati** da un registro al successivo (con un ritardo — *delay* — fra un registro e l'altro), si ha **skew positivo**.

✍️ Appunto di p.30: «andiamo male con il tempo di hold».

![[lez010-timing-p30-skew-positivo.png]]
*p.30: $t_{CLK1} < t_{CLK2} < t_{CLK3}$: il clock segue i dati.*

**Skew negativo (p.31).** È il caso **duale**: il clock è distribuito **in verso opposto** al flusso dei dati.

![[lez010-timing-p31-skew-negativo.png]]
*p.31: il clock arriva prima ai registri a valle.*

**Il caso generale (pp. 32–33).** In generale la distribuzione **non segue il flusso dei dati**: il clock arriva a ogni registro dopo un ritardo diverso ($\Delta_1$, $\Delta_2$, $\Delta_3$ nella figura). **Non importa il ritardo assoluto** fra il generatore del clock e il singolo registro, ma il **ritardo relativo fra due registri**, dei quali **uno «lancia» l'elaborazione e l'altro «riceve» il risultato**.

**Definizione.** Fra due registri c'è **skew positivo** se il clock giunge **in anticipo al registro che lancia** l'elaborazione e **in ritardo a quello che riceve** il risultato.
- Se $\Delta_2 > \Delta_1$: skew positivo fra $R_1$ ed $R_2$, con $\Delta = \Delta_2 - \Delta_1 > 0$.
- Se $\Delta_3 < \Delta_2$: skew negativo fra $R_2$ ed $R_3$, con $\Delta = \Delta_3 - \Delta_2 < 0$.

![[lez010-timing-p32-skew-generale.png]]
*p.32: tre registri, ognuno con il suo ritardo di clock.*

---

## 8. L'effetto dello skew sul timing (pp. 34–39)

Si considera **skew positivo $\Delta$** fra due registri: il clock del registro che riceve è $ck' = ck$ ritardato di $\Delta$. I risultati **valgono anche per skew negativo**, ricordando che allora $\Delta$ è un valore **negativo** (p.34).

### Effetto sul setup (p.35)
Il clock giunge **in anticipo** al registro che lancia e **in ritardo** a quello che riceve: c'è **un tempo maggiore per catturare** il risultato. Il fronte di cattura arriva al tempo $T + \Delta$ invece che a $T$:
$$
\begin{aligned}
T + \Delta &> t_q + t_{c,max} + t_s && \text{il dato deve esserci prima della cattura, ritardata di }\Delta\\
\Rightarrow\ T &> t_q + t_{c,max} + t_s - \Delta && \text{porto }\Delta\text{ a destra}
\end{aligned}
$$
**Vincolo di setup meno stringente: migliori prestazioni.**

![[lez010-timing-p35-skew-effetto-setup.png]]
*p.35: lancio al fronte $n$, cattura al fronte $n+1$ di $ck'$, ritardato di $\Delta$.*

### Effetto sull'hold (p.36)
Il clock giunge in anticipo al registro che lancia: il **fronte rispetto al quale si valuta l'hold è spostato in avanti** di $\Delta$. Il nuovo dato $w$ arriva a $t_q + t_{c,min}$ e deve arrivare **dopo** $\Delta + t_h$:
$$
\begin{aligned}
t_q + t_{c,min} &> \Delta + t_h && \text{il dato non deve arrivare prima della fine dell'hold}\\
\Rightarrow\ \Delta &< t_q + t_{c,min} - t_h && \text{isolo }\Delta
\end{aligned}
$$
**Vincolo sul tempo di hold più stringente.**

![[lez010-timing-p36-skew-effetto-hold.png]]
*p.36: l'istante dal quale valutare l'hold è spostato in avanti.*

### In sintesi (p.37)
$$T > t_q + t_{c,max} + t_s - \Delta\qquad\qquad t_q + t_{c,min} - \Delta > t_h$$
- **Skew positivo ($\Delta > 0$):** **benefico per le prestazioni** (si può aumentare la frequenza, sebbene di poco), ma **pericoloso per il funzionamento** (vincolo di hold).
- **Skew negativo ($\Delta < 0$):** **peggiora di poco le prestazioni**, ma rende il sistema **più immune** ai problemi di hold.
- **Rispetto a un sistema senza skew, l'effetto del ritardo sul clock è equivalente a una variazione di $t_q$:**
$$t_q \Longrightarrow t_q - \Delta$$

Sostituendo $t_q - \Delta$ a $t_q$ nei due vincoli senza skew si ritrovano le due disuguaglianze di sopra.

![[lez010-timing-p37-skew-effetto-timing.png]]
*p.37: le due disuguaglianze con skew.*

### Non si può mantenere lo skew sempre dello stesso segno (pp. 38–39)
La figura di p.38 mostra una pipeline **con retroazione** (dall'uscita del logaritmo ai registri d'ingresso): il clock, ritardato con $\Delta$ crescenti verso destra, dà **skew positivo** fra i registri in cascata, ma sull'**anello di ritorno** il clock va nel verso opposto ai dati: **skew negativo**.

🧩 Su un anello la somma degli skew è zero: $(\Delta_2-\Delta_1) + (\Delta_3-\Delta_2) + (\Delta_1-\Delta_3) = 0$. Se qualche coppia ha skew positivo, almeno una ha skew negativo.

Conseguenza (p.39): avendo in alcuni casi skew positivo e in altri negativo, **in pratica il clock skew**:
- **peggiora le prestazioni** (vincolo di setup);
- **rende più critico il vincolo di hold**.

![[lez010-timing-p38-skew-non-sempre-positivo.png]]
*p.38: skew positivo lungo la cascata, negativo sul ritorno.*

---

## 9. L'effetto del jitter (p.40)

**Non sapendo quando il periodo del clock sarà maggiore del valore nominale e quando minore**, si hanno **entrambi i problemi** evidenziati per lo skew: **peggiora le prestazioni** e **rende più critico il vincolo di setup**.

## 10. L'effetto combinato di skew e jitter (pp. 41–43)

Entrambi i fenomeni modificano l'**istante di arrivo del clock** rispetto al caso ideale e **congiurano per rendere più complesso il soddisfacimento** dei vincoli di setup e di hold (p.41).

### Sul setup (p.42)
Nella figura il clock ideale ha il fronte a $T_J$ di distanza dal fronte reale, per ciascuno dei due registri. Il tempo a disposizione per elaborare si riduce di **$\Delta$** (skew) e **$2T_J$** (uno per il fronte di lancio, in ritardo, e uno per il fronte di cattura, in anticipo):
$$
\begin{aligned}
t_q + t_{c,max} + t_s &< T - 2T_J - \Delta && \text{tempo disponibile} = T - \Delta - 2T_J\\
\Rightarrow\ T &> t_q + t_{c,max} + t_s + \Delta + 2T_J && \text{porto a sinistra}
\end{aligned}
$$

![[lez010-timing-p42-skew-jitter-setup.png]]
*p.42: la finestra di tempo $T - \Delta - 2T_J$.*

### Sull'hold (p.43)
Il fronte rispetto al quale valutare l'hold si sposta in avanti di **$\Delta + 2T_J$**; il dato deve restare stabile dopo quell'istante, con un margine pari a $t_h$:
$$t_q + t_{c,min} > t_H + 2T_J + \Delta$$

![[lez010-timing-p43-skew-jitter-hold.png]]
*p.43: il dato deve essere stabile dopo l'istante $\Delta + 2T_J$.*

> 🧩 Nelle figure di p.42 e p.43 il registro che riceve ha il clock anticipato di $\Delta$ (caso peggiore per il setup) e ritardato di $\Delta$ (caso peggiore per l'hold): nelle due formule $\Delta$ è quindi lo skew preso **nel verso sfavorevole** a ciascun vincolo.

---

## 11. Conclusioni (p.44)

La **massima frequenza di clock** è limitata da: **ritardo dei registri**, **ritardo combinatoriale massimo**, **skew** e **jitter**.

> 🧮 $$T > t_q + t_{C,max} + t_S + \Delta + 2T_J$$

Il **vincolo sul tempo di hold** è:

> 🧮 $$t_q + t_{C,min} > t_H + 2T_J + \Delta$$

| Simbolo | Significato |
|---|---|
| $T$ | periodo del clock |
| $t_q$ | ritardo clock-to-q |
| $t_S$, $t_H$ | tempi di setup e di hold |
| $t_{C,max}$, $t_{C,min}$ | ritardo massimo e minimo della logica combinatoria |
| $\Delta$ | skew |
| $T_J$ | jitter |

---

## Per l'esame

- Definire $t_s$, $t_h$, $t_q$ e **ricavare** i vincoli $T \ge t_q + t_{c,max} + t_s$ e $t_q + t_{c,min} \ge t_h$; perché l'hold non dipende da $T$.
- **Pipelining:** formule di $T$ e $T_{pipe}$, quando il guadagno è massimo, la latenza; l'esempio dell'addizionatore carry ripple.
- **Skew e jitter:** definizioni, cause, differenza fra le due (skew prevedibile, jitter no).
- Skew **positivo e negativo**: effetti su setup e hold, e perché $t_q \to t_q - \Delta$.
- Ricavare i vincoli **con skew e jitter** (pp. 42–44).

_Aggiornato: 2026-11-03 — ingest di Lez010-timing.pdf_
