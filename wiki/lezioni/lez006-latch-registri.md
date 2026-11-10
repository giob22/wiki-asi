---
tipo: lezione
file_raw: "Lez006-latch-registri.pdf"
lezione: 6
pagine: "1-44"
---

# Lezione 6 — Latch e registri

> PDF: [[Lez006-latch-registri.pdf]]. Le **pp. 2–6 sono appunti a mano** inseriti nel PDF; da p.7 in poi la pagina del PDF vale **numero di slide + 5**. Nei titoli si usa la pagina del PDF. Gli appunti possono contenere errori di trascrizione: le parti dubbie sono segnate con ✍️.

La lezione spiega come si costruiscono gli elementi di memoria dei circuiti sincroni:
- latch e flip-flop, e la loro differenza;
- il latch statico e il flip-flop master-slave, con i loro tempi caratteristici (setup, hold, clock-to-q);
- reset, caricamento condizionale e problemi del clock;
- architetture più avanzate: latch SRAM, SRIS, sense-amplifier, latch impulsati.

---

## 1. Perché servono i registri (appunti p.2)

- «Siamo interessati a capire **come si realizzano i flip-flop**.» L'obiettivo è un circuito in cui **Q segue DATA quando il clock assume un certo valore**, e **Q mantiene l'ultimo valore** assunto.
- Schema tipico di un circuito sincrono: **REG 1 → logica combinatoria → REG 2**, con lo stesso clock sui due registri.
- L'uscita di un registro è **indipendente dagli ingressi tranne nell'istante di campionamento**, che è **determinato dal clock**. Fra un campionamento e il successivo, la logica combinatoria ha il tempo di calcolare il nuovo valore.
- Il **flip-flop è un circuito edge-triggered**: campiona sul **fronte** del clock. **Da non confondere con il latch**: il D-latch **segue D** per tutto l'intervallo in cui CK = 1.

![[lez006-appunti-p2-obiettivo-reg-comb.png]]
*Appunti p.2: il blocco flip-flop e lo schema REG 1 – COMB – REG 2 con il clock comune.*

![[lez006-appunti-p2-ff-vs-latch.png]]
*Appunti p.2: il flip-flop campiona sui fronti; il latch segue D mentre CK = 1.*

---

## 2. D-latch e flip-flop (pp. 7–10)

### Il D-latch (pp. 7–8)
- Ha due ingressi, il **dato D** e il **clock ck**, e un'uscita **Q**.
- **Il latch è sensibile al livello del clock.**
- Quando il clock è **attivo** (per esempio ck = 1), il valore di D viene **riportato su Q**: è la fase di **trasparenza**, in cui l'uscita segue l'ingresso.
- Quando il clock **non è attivo** (ck = 0), D **non modifica** Q: è la fase di **memorizzazione**. Il latch conserva l'ultimo valore di D acquisito durante la trasparenza.
- Esistono latch trasparenti sul **livello alto** del clock e latch trasparenti sul **livello basso**.

![[lez006-latch-p7-d-latch.png]]
*p.7: il D-latch.*

![[lez006-latch-p8-d-latch-timing.png]]
*p.8: latch trasparente sul livello alto. Con ck = 1 Q segue D; con ck = 0 Q resta fermo.*

### Il flip-flop (pp. 9–10)
- Per i sistemi sequenziali si usano i **flip-flop**, o **registri**. Anche il flip-flop ha gli ingressi D e ck e l'uscita Q.
- **Il flip-flop è sensibile al fronte** di commutazione del clock: il valore di D viene memorizzato **sul fronte di salita** (o di discesa).
- **Un flip-flop non è mai trasparente.**

Perché nei sistemi sincroni si usano i flip-flop: con un latch trasparente, per tutta la fase attiva un dato può attraversare il registro e la logica a valle e arrivare al registro successivo nello stesso ciclo. Il flip-flop invece «fotografa» D in un solo istante, e ogni stadio avanza esattamente di un passo per fronte.

![[lez006-latch-p10-flip-flop-timing.png]]
*p.10: flip-flop attivo sul fronte di salita. Q cambia solo sui fronti di salita, con il valore che D ha in quell'istante.*

---

## 3. Il latch statico (p.11 e appunti p.3)

### Il bistabile (appunti p.3)
Due invertitori in anello, con l'uscita del secondo riportata all'ingresso del primo, formano un **bistabile**:
- ha **due stati stabili**: **0 logico** e **1 logico**;
- ha un **terzo stato, instabile**.

**Analisi grafica.** Si disegnano sullo stesso grafico due vincoli:
- la caratteristica dei **due invertitori in cascata**, $V_o$ in funzione di $V_i$;
- la retta **$V_o = V_i$**, imposta dal filo che chiude l'anello.

I punti in cui il circuito può stare devono soddisfare **entrambi** i vincoli: sono le **tre intersezioni**. Due sono gli stati stabili (0 e 1), la terza è un punto intermedio.

**Perché il punto intermedio è instabile.** Lì la curva è molto ripida (il guadagno dei due invertitori è maggiore di 1): un piccolo disturbo, dopo aver fatto il giro dell'anello, torna **amplificato**, e il circuito scivola verso 0 o verso 1. Agli estremi invece la curva è piatta e i disturbi si smorzano.

Se il circuito si trova nel punto intermedio è **metastabile**: l'uscita **non è né zero né uno**, cosa che **non ha senso in logica digitale**. Prima o poi ne esce, ma non si sa quanto tempo impiega.

![[lez006-appunti-p3-bistabile.png]]
*Appunti p.3: il bistabile e l'analisi grafica con le tre intersezioni.*

### Due modi di costruire un latch (appunti p.3)
**I) Latch dinamico.** Una **porta di trasmissione** (un NMOS e un PMOS in parallelo, comandati da CK e $\overline{CK}$) seguita da una capacità sul nodo Q.
- Con CK = 1 la porta conduce, Q segue D e la capacità si carica (trasparenza).
- Con CK = 0 la porta è spenta e Q resta affidato alla carica sulla capacità (memorizzazione).
- È lo stesso principio delle **memorie DRAM**, ma è un'**architettura non robusta**: è un circuito **dinamico**, nessun driver tiene il nodo Q, che è **flottante**. Q **potrebbe scaricarsi per le correnti di leakage**.

> ✍️ Negli appunti questo schema è intitolato «porta NMOS», ma il disegno è una porta di trasmissione con NMOS e PMOS in parallelo.

![[lez006-appunti-p3-latch-dinamico.png]]
*Appunti p.3: il latch dinamico a porta di trasmissione, con il nodo flottante.*

**II) Meccanismo di feedback.** Si usa il bistabile, che tiene il dato da solo. Però lo stato si deve poter **modificare a piacimento**: bisogna **agire sulla retroazione**, cioè **tagliarla** quando si scrive e richiuderla quando si memorizza.

Nota degli appunti: «non si crea una cella con ingresso diretto sul source o drain; si preferisce una capacità prima». Il dato entra nel **gate di un invertitore**, non direttamente nella diffusione della porta di trasmissione.

![[lez006-appunti-p3-latch-feedback-tg.png]]
*Appunti p.3: il latch con la retroazione interrotta da una porta di trasmissione.*

### Il latch statico a porte di trasmissione (p.11)
Il circuito **si riconfigura** in due modi a seconda del clock:
- **trasparenza:** la porta di trasmissione d'ingresso conduce e quella di retroazione è aperta. D passa attraverso gli invertitori fino a Q;
- **memorizzazione:** la porta d'ingresso è aperta e quella di retroazione conduce. I due invertitori formano un **bistabile** che tiene il dato.

Le porte di trasmissione usano un NMOS e un PMOS in parallelo, comandati da ck e $\overline{ck}$, così trasmettono bene sia lo 0 sia l'1.

![[lez006-latch-p11-latch-statico.png]]
*p.11: il latch statico e le sue due configurazioni.*

---

## 4. Il flip-flop master-slave (pp. 12–13)

- Un flip-flop si realizza mettendo **in cascata due latch**, trasparenti sui **livelli opposti** del clock: è la configurazione **master-slave**.
- Il primo latch (**master**) è trasparente con ck = 0, il secondo (**slave**) con ck = 1.

Come funziona:
- **ck = 0:** il master è trasparente e segue D; lo slave memorizza e tiene fermo Q;
- **fronte di salita:** il master si chiude e congela il valore che D aveva in quell'istante; lo slave diventa trasparente e lo porta su Q;
- **ck = 1:** il master è chiuso, quindi le variazioni di D non arrivano a Q.

In nessun momento esiste un cammino trasparente da D a Q: **l'uscita cambia solo sul fronte**.

Negli appunti (p.2): due D-latch in cascata danno un «flip-flop che campiona sul fronte di salita», con **due stadi, memorizzazione e trasparenza**. Questa configurazione si può usare **con qualunque latch**: è l'«**approccio master-slave**».

![[lez006-latch-p12-master-slave.png]]
*p.12: due latch in cascata.*

![[lez006-latch-p13-master-slave-tg.png]]
*p.13: il master-slave a porte di trasmissione. Le porte T1–T4: T1 all'ingresso del master, T2 nella retroazione del master, T3 all'ingresso dello slave, T4 nella retroazione dello slave.*

---

## 5. I parametri di timing di un flip-flop (pp. 14–16 e appunti p.3)

Idealmente un flip-flop memorizza **istantaneamente** il valore di D sul fronte attivo del clock. In pratica servono tre parametri:

| Parametro | Definizione |
|---|---|
| **Tempo di setup $t_s$** (p.14) | il tempo minimo per cui D deve essere **stabile prima** del fronte del clock |
| **Tempo di hold $t_h$** (p.15) | il tempo minimo per cui D deve restare **stabile dopo** il fronte |
| **Ritardo clock-to-q $t_q$** (p.16) | il ritardo con cui l'uscita **cambia dopo** il fronte |

Negli appunti (p.3) sono le «**3 metriche**»:
- $t_{setup}$ e $t_{hold}$ sono termini che caratterizzano il **funzionamento corretto**. Se non si rispettano, il latch può finire nello stato **metastabile**;
- $t_q$ (detto anche $t_{cq}$) è il ritardo con cui la variazione dell'uscita diventa osservabile: è un **termine di prestazioni**.

![[lez006-latch-p16-clock-to-q.png]]
*p.16: $t_s$, $t_h$ e $t_q$ attorno al fronte del clock.*

![[lez006-appunti-p3-metriche-timing.png]]
*Appunti p.3: le tre metriche.*

---

## 6. Stima dei tempi del master-slave (pp. 17–21 e appunti p.4)

Si stimano $t_s$, $t_h$ e $t_q$ del master-slave a porte di trasmissione con due ipotesi semplificative (p.17):
- tutti gli invertitori hanno lo stesso ritardo $t_i$;
- tutte le porte di trasmissione hanno lo stesso ritardo $t_m$.

### Setup (p.18)
Prima del fronte di salita il dato deve essere stabile abbastanza a lungo da avere **lo stesso valore logico ai due capi della porta T2** (la retroazione del master). Così, quando sul fronte T1 si apre e T2 si chiude, il master tiene il valore giusto.

Contando gli elementi attraversati da D fino a quel punto (l'invertitore d'ingresso, T1, i due invertitori dell'anello):

> 🧮 $$t_s = 3\,t_i + t_m$$

![[lez006-latch-p18-ms-setup-percorso.png]]
*p.18: il percorso del setup.*

### Clock-to-q (p.19)
Sul fronte di salita il dato, già presente nel master, deve attraversare **T3 e l'invertitore** dello slave per raggiungere Q:

> 🧮 $$t_q = t_i + t_m$$

![[lez006-latch-p19-ms-clock-q-percorso.png]]
*p.19: il percorso del clock-to-q.*

### Hold (p.20)
Sul fronte del clock **T1 si interdice**: il master non guarda più l'ingresso. Non è quindi necessario che il dato resti al valore precedente dopo il fronte:

> 🧮 $$t_h = 0$$

Gli appunti (p.4) aggiungono: l'**invertitore d'ingresso «fa da guardia» per il $t_h$**. Introduce un ritardo che permette di dire $t_h = 0$, e protegge da variazioni o rumori grazie al suo ritardo di commutazione: una variazione di D appena dopo il fronte impiega $t_i$ ad arrivare a T1, che nel frattempo si è spento.

![[lez006-latch-p20-ms-hold.png]]
*p.20: sul fronte T1 si apre.*

### Riepilogo (p.21)

| Parametro | Valore |
|---|---|
| Setup | $t_s = 3\,t_i + t_m$ |
| Clock-to-q | $t_q = t_i + t_m$ |
| Hold | $t_h = 0$ |

- Il **ritardo complessivo** del flip-flop è **$t_s + t_q$**, e **non è affatto trascurabile**, in particolare il setup. Il motivo: in un ciclo il dato parte dal registro 1 dopo $t_q$, attraversa la logica, e deve arrivare al registro 2 almeno $t_s$ prima del fronte successivo. Il periodo di clock deve quindi contenere $t_q + t_{logica} + t_s$.
- Si osserva che **$t_q > t_h$**. È una condizione **favorevole**: permette di realizzare **registri a scorrimento** senza difficoltà. In un registro a scorrimento l'uscita di un flip-flop entra direttamente nel successivo. Sul fronte, il secondo flip-flop deve tenere il suo D stabile per $t_h$, mentre il primo cambia la sua uscita solo dopo $t_q$. Se $t_q > t_h$, il dato vecchio resta stabile abbastanza a lungo.

![[lez006-appunti-p4-ff-percorsi-ts-tq.png]]
*Appunti p.4: i percorsi di $t_s$ e $t_q$, il tempo a disposizione della logica combinatoria, e due flip-flop in cascata con $t_q > t_h$.*

---

## 7. Reset sincrono e asincrono (pp. 22–24)

Il **reset** porta il registro in uno **stato predefinito**, Q = 0.
- **Reset sincrono:** il comando non ha effetto subito, ma sul **successivo fronte attivo** del clock. Non richiede di cambiare l'architettura interna del flip-flop: basta mettere una porta logica davanti a D che forza 0 quando il reset è attivo.
- **Reset asincrono:** porta Q = 0 **subito, indipendentemente dal clock**.

![[lez006-latch-p22-reset-sincrono.png]]
*p.22: reset sincrono con una porta davanti a D.*

**Il reset asincrono richiede di modificare la struttura interna del registro (p.23).** Con D = Q = 0 i nodi interni hanno valori ben precisi. Per fare il reset bisogna:
- **spezzare gli anelli di retroazione**;
- **portare i nodi interni** ai valori che avrebbero con D = Q = 0.

**Soluzione (p.24):** alcuni invertitori dell'anello si sostituiscono con **porte NOR**, che hanno il reset come secondo ingresso. Quando il reset è alto le NOR portano i loro nodi a 0, **indipendentemente dal clock**.

![[lez006-latch-p23-reset-asincrono-nodi.png]]
*p.23: lo stato dei nodi interni con D = Q = 0.*

![[lez006-latch-p24-reset-asincrono-nor.png]]
*p.24: le NOR forzano i nodi a 0 quando il reset è alto.*

---

## 8. Caricamento condizionale (pp. 25–26)

Spesso serve un segnale di abilitazione, **enable**, che fa caricare il registro solo quando è attivo.

**Soluzione intuitiva: il clock gating (p.25).** Si mette una porta AND fra il clock e l'enable. **Richiede particolare attenzione:**
- il registro può acquisire i dati in corrispondenza delle **commutazioni di en**, invece che del clock;
- la porta introduce un **ritardo sul clock** (*clock skew*), che può compromettere il funzionamento di un sistema sequenziale;
- il clock gating è però utile per **ridurre la dissipazione di potenza**: sarà studiato in quel contesto.

![[lez006-latch-p25-clock-gating.png]]
*p.25: il clock gating.*

**Soluzione semplice e robusta (p.26):** un **multiplexer davanti a D**, comandato da enable. Con enable = 1 il registro riceve il nuovo dato; con enable = 0 riceve la propria uscita Q e quindi la mantiene. Il clock arriva al registro senza modifiche.

![[lez006-latch-p26-enable-mux.png]]
*p.26: il multiplexer davanti a D.*

---

## 9. Il clock overlap (pp. 27–28 e appunti p.4)

Il flip-flop a porte di trasmissione usa **ck e $\overline{ck}$**. Il segnale negato è generato da un invertitore, quindi è un po' in ritardo: i due segnali **si sovrappongono** per un breve tempo.
- **Overlap 1-1:** ck e $\overline{ck}$ sono entrambi alti, e **tutti gli NMOS** delle porte di trasmissione conducono contemporaneamente.
- **Overlap 0-0:** sono entrambi bassi, e **tutti i PMOS** conducono contemporaneamente.

In entrambi i casi master e slave possono essere trasparenti insieme, e il dato può attraversare tutto il flip-flop. **L'overlap va minimizzato**, e il flip-flop va simulato con cura in tutte le condizioni operative.

Negli appunti (p.4): nelle zone di overlap «tutti gli NMOS sono in conduzione»; «per evitare questi problemi: **true single phase** flip-flop», cioè un flip-flop che usa un solo clock, senza il negato.

![[lez006-latch-p27-clock-overlap.png]]
*p.27: l'overlap fra ck e $\overline{ck}$.*

![[lez006-appunti-p4-overlap-tspc.png]]
*Appunti p.4: l'overlap e il rimedio TSPC.*

**I limiti dei flip-flop a porte di trasmissione (p.28):**
- **tempo di setup elevato**;
- **carico capacitivo elevato sul clock**: il clock pilota i gate di tutte le porte di trasmissione;
- **clock overlap**.

Per questo esistono altre architetture: **SRAM-based**, **sense-amplifier**, **latch pulsati**.

---

## 10. Latch e registri SRAM (pp. 29–33 e appunti p.5)

### Il latch SRAM (p.29)
Un bistabile a cui si aggiungono due **reti di NMOS in serie**, comandate da clk e da D (o $\overline D$), che possono forzare i nodi a 0.
- **clk = 0:** le reti sono spente e il circuito è un **bistabile** (memorizzazione).
- **clk = 1:**
  - se **D = 0**, la rete di quel lato porta $Q$ a 0, e di conseguenza $\overline Q = 1$;
  - se **D = 1**, al contrario: $Q = 1$, $\overline Q = 0$.

Non c'è nessuna porta di trasmissione: la retroazione non si taglia, si **sovrasta**.

![[lez006-latch-p29-sram-latch.png]]
*p.29: il latch SRAM.*

### Il dimensionamento a rapporto (p.30)
- Situazione iniziale: clk = 0, Q = 0, $\overline Q = 1$. Si attiva il clock con D = 1.
- La serie dei due NMOS (clk e D) vuole portare $\overline Q$ a 0, ma il **PMOS dell'invertitore** che tiene $\overline Q$ alto è ancora acceso e si oppone.
- Perché la scrittura riesca, **il PMOS deve essere «debole»** rispetto alla serie dei due NMOS.

È una **logica a rapporto**: il risultato dipende dal **rapporto** fra le forze di due reti che conducono insieme. Nella logica CMOS normale, invece, le due reti non conducono mai insieme.

![[lez006-latch-p30-sram-rapporto.png]]
*p.30: il conflitto fra il PMOS e la serie degli NMOS.*

Negli appunti (p.5):
- sul nodo c'è un **conflitto**: «questo ramo cerca di scaricare»; per capire chi vince «confrontiamo le $I_{sat}$»;
- «funziona se D e CK li faccio **grandi** rispetto al PMOS sopra»;
- **il problema è la logica a rapporto:** bisogna rendere deboli i MOS di pull-up, e questo **rallenta** il circuito.

![[lez006-appunti-p5-sram-rapporto.png]]
*Appunti p.5: il conflitto e il problema della logica a rapporto.*

### Varianti (pp. 31–33)
- **Single-transistor-clocked (p.31):** un solo transistore comandato dal clock, condiviso dai due lati. Durante l'**overlap fra D e $\overline D$** (quando cambiano, per un istante sono entrambi alti) il latch **può diventare metastabile**.
- **Latch SRAM duale (p.32):** trasparente per clk = **0**, memorizza per clk = 1. In trasparenza, con D = 1 si ha Q = 1 e $\overline Q$ = 0. Il dimensionamento a rapporto si inverte: gli **NMOS degli invertitori** devono essere deboli rispetto alla serie di due **PMOS**, che devono quindi avere $W/L$ **molto elevati**.
- **Registro SRAM-based (p.33):** latch normale e latch duale in master-slave. **Non richiede di invertire il clock**: è un *True Single-Phase Clocking* (**TSPC**), e quindi non ha il problema dell'overlap.

![[lez006-latch-p32-sram-duale.png]]
*p.32: il latch SRAM duale.*

![[lez006-latch-p33-registro-sram-tspc.png]]
*p.33: il registro SRAM-based TSPC.*

---

## 11. Il latch SRIS (pp. 34–37 e appunti p.5)

**SRIS** sta per *SRAM Ratio Insensitive*: un latch SRAM che **non dipende dal rapporto** delle dimensioni.

**L'idea (p.34):** al latch SRAM si aggiunge una **rete in serie all'alimentazione**, fatta da due PMOS comandati da D e $\overline D$ e da un PMOS comandato da clk che collega i due lati. Negli appunti: si basa sullo **staccare l'alimentazione** al lato che va scritto. Così non c'è conflitto, e il latch **funziona ugualmente ma non ha logica a rapporto**.

![[lez006-latch-p34-sris.png]]
*p.34: il latch SRIS; in rosa la rete aggiunta verso l'alimentazione.*

**Trasparenza, clk = 1 (p.35):**
- se **D = 0**, la rete NMOS porta Q a 0;
- in questa fase il PMOS che alimenta quel lato è **spento**: nessuno si oppone alla scrittura;
- la situazione è analoga per D = 1.

![[lez006-latch-p35-sris-trasparenza.png]]
*p.35: la scrittura senza conflitto.*

**Memorizzazione, clk = 0 (p.36):**
- il bistabile è **correttamente alimentato**;
- il PMOS comandato dal clock conduce, e conduce anche **uno** dei due PMOS comandati da D e $\overline D$. Attraverso il PMOS di clock, l'alimentazione raggiunge entrambi i lati.

Negli appunti: senza il PMOS di clock «si ha un problema in memorizzazione», perché il pull-up «è in funzione di D e $\overline D$», e D intanto può cambiare.

![[lez006-latch-p36-sris-memorizzazione.png]]
*p.36: in memorizzazione il bistabile è alimentato.*

![[lez006-appunti-p5-sris.png]]
*Appunti p.5: il SRIS e il problema in memorizzazione.*

**Registro SRIS (p.37):** si ottiene in configurazione **master-slave**, usando un latch SRIS **duale** (trasparente per clk = 0).

### Logica embedded (p.38)
Nei latch si può **inserire logica**: per esempio un latch con una funzione AND/NAND incorporata, che memorizza direttamente il risultato.

![[lez006-latch-p38-logica-embedded.png]]
*p.38: latch con logica embedded.*

---

## 12. Il registro sense-amplifier (pp. 39–42 e appunti p.6)

**Struttura (p.39):** due stadi in cascata:
1. un **sense-amplifier**, che produce i segnali $\bar S$ e $\bar R$ (con la sbarra: sono gli ingressi **attivi bassi** del latch a NAND, [[Lez006-latch-registri.pdf#page=39]]);
2. un **latch SR** fatto con due porte **NAND**, che li memorizza.

![[lez006-latch-p39-sense-amplifier.png]]
*p.39: il registro sense-amplifier.*

**clk = 0, precarica (p.40):**
- i due PMOS del sense-amplifier conducono e portano **$\bar S$ e $\bar R$ a 1**;
- il latch SR a NAND, con entrambi gli ingressi a 1, è in **memorizzazione**: tiene l'uscita precedente.

![[lez006-latch-p40-sa-precarica.png]]
*p.40: la precarica.*

**Fronte clk 0 → 1, valutazione (p.41):**
- all'inizio $\bar S$ e $\bar R$ valgono entrambi 1;
- se **D = 1**, $\bar S$ va a 0 mentre $\bar R$ resta a 1, e il latch SR scrive il nuovo valore (con gli ingressi attivi bassi, $\bar S=0$ imposta $Q=1$);
- l'NMOS pilotato da $\bar S$ si spegne: **ogni successiva commutazione di D non altera più lo stato** del sense-amplifier, fino alla prossima precarica.

![[lez006-latch-p41-sa-valutazione.png]]
*p.41: la valutazione.*

**Caratteristiche (p.42):**
- **non segue l'architettura dei due latch in cascata**, ma è comunque **edge-triggered**. Il secondo stadio è un latch, ma il primo non lo è: il sense-amplifier non è trasparente per una fase del clock, decide **una sola volta**, sul fronte di salita, e poi si blocca fino alla precarica successiva;
- è un circuito **molto veloce**: il **tempo di setup è molto piccolo**;
- il **ritardo clock-to-q** si può migliorare sostituendo il latch a due NAND con un circuito più efficace.

Negli appunti (p.6) la pagina titola «**strong arm**», con la foto della lavagna.

![[lez006-appunti-p6-strong-arm-lavagna.png]]
*Appunti p.6: «strong arm».*

---

## 13. I latch impulsati (pp. 43–44)

**L'idea (p.43):**
- invece della configurazione master-slave, un flip-flop si può realizzare con **un solo latch**;
- il clock passa attraverso un blocco che, in corrispondenza dei **fronti attivi**, genera un **brevissimo impulso**. Durante l'impulso il latch è trasparente e acquisisce l'ingresso;
- idealmente la finestra di trasparenza dovrebbe avere **durata infinitesima**, per catturare D esattamente sul fronte. In pratica l'impulso deve durare abbastanza da far funzionare correttamente il latch.

![[lez006-latch-p43-latch-impulsati.png]]
*p.43: il latch impulsato.*

**Latch SRAM impulsato (p.44):** dopo il fronte di salita del clock c'è una breve **finestra di trasparenza**, lunga quanto il **ritardo di tre invertitori**. Il generatore di impulsi è una catena di tre invertitori: per quel tempo il clock e la sua versione ritardata e negata sono entrambi alti.

![[lez006-latch-p44-sram-latch-pulsati.png]]
*p.44: la finestra di trasparenza di tre invertitori.*

---

## Domande da esame

- Differenza fra latch e flip-flop; trasparenza e memorizzazione.
- Bistabile: due stati stabili e uno instabile, analisi grafica, metastabilità.
- Latch dinamico e latch statico; perché si taglia la retroazione.
- Master-slave: come funziona e perché è edge-triggered.
- Setup, hold, clock-to-q; ricavarli per il master-slave ($t_s = 3t_i + t_m$, $t_q = t_i + t_m$, $t_h = 0$); perché $t_s + t_q$ è il ritardo complessivo e perché $t_q > t_h$ è favorevole.
- Reset sincrono e asincrono; caricamento condizionale; clock gating e i suoi rischi.
- Clock overlap e limiti dei flip-flop a porte di trasmissione.
- Latch SRAM e logica a rapporto; latch duale; TSPC; latch SRIS.
- Registro sense-amplifier: precarica, valutazione, perché è edge-triggered pur non essendo un master-slave.
- Latch impulsati.

_Aggiornato: 2026-10-10 — file unico per il PDF_
