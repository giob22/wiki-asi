---
tipo: lezione
file_raw: "Lez014-testing.pdf"
lezione: 17
pagine: "1-95"
---

# Lezione 17 — Testing

> PDF: [[Lez014-testing.pdf]] (95 pagine, con appunti a mano del docente in blu). Fino a p.92 il numero di pagina del PDF coincide con quello stampato sulle slide. **La p.93 è una pagina di quaderno (a mano) senza numero di slide**: da p.94 in poi il numero stampato è quindi di una unità più basso (p.94 = slide 93, p.95 = slide 94). In questa lezione le pagine citate sono sempre quelle del PDF. Le figure estratte sono in `raw/assets/lez014-testing-p*`.

La lezione risponde a una domanda: **come si scoprono i chip difettosi dopo la fabbricazione**, ora che si sa quanto costano e perché si rompono ([[lez001-introduzione]]). Il percorso delle slide è:

1. **perché si testa** e quanto costa non farlo (la regola del 10);
2. **sistemi combinatori:** il test esaustivo è esponenziale, quindi si usano *modelli di guasto* (stuck-at-0/1) e si cercano pochi vettori di test con l'algoritmo *manifestazione → propagazione → consistenza*; i circuiti ridondanti non sono testabili; controllabilità e osservabilità; il test IDDQ;
3. **sistemi sequenziali:** la tecnica di **scan**, che riduce il test di una macchina a stati al test della sola parte combinatoria;
4. **BIST** (built-in self test): il chip si testa da solo con un generatore pseudo-casuale (**LFSR**) e un **signature analyzer**; la probabilità di **aliasing**.

**Simboli.** $n$ è il numero di ingressi di un sistema combinatorio, $K$ il numero dei suoi nodi interni; S-0 e S-1 (nelle figure di p.44 SA0 e SA1) sono i guasti *stuck-at-0* e *stuck-at-1*; $N$ nelle slide del «Test Example» (pp.44–49) è il **numero di vettori che evidenziano il guasto**; $f$ è la frequenza con cui si applicano i vettori ($T=1/f$); $N$ nelle slide dello scan e dell'LFSR (pp.71–95) è il numero di elementi del registro; $L$ e $R$ nell'aliasing (p.92, 94) sono la lunghezza in bit della sequenza d'ingresso e quella del registro di firma. I vettori di test dell'esempio di pp.29–43 si scrivono nell'ordine $(d,c,b,a)$, quelli del «Test Example» di pp.44–49 nell'ordine $\{A_3A_2A_1A_0\}$.

✍️ Appunti a mano di p.1: «15:30 Venerdì 28» (data e ora della lezione).

---

## 1. Perché si testa (pp. 2–10)

### Necessità del testing (p.2, slide 2)

- Un sistema integrato è realizzato con una **sequenza di processi tecnologici complessi**.
- C'è una **probabilità non trascurabile** che il chip realizzato sia difettoso, per imperfezioni (difetti) dei processi.
- Il rispetto delle regole di progetto a livello di layout **riduce, ma non elimina** la possibilità che il circuito sia difettoso.

### Difetti e resa (p.3, slide 3)

![[lez014-testing-p3-resa-difetti-wafer.png]]
*p.3: lo stesso wafer diviso in chip piccoli (molti) o grandi (pochi); i punti blu sono i difetti. Con i chip grandi lo stesso numero di difetti rovina una frazione molto più alta dei chip.*

La **resa del processo** è la frazione di chip buoni:

$$
Y=\frac{\text{n. di chip buoni per wafer}}{\text{n. totale di chip per wafer}}\times100\%
$$

La resa **decresce al crescere dell'area $A$ del chip**:

> 🧮 $$Y\approx e^{-AD}$$

dove $A$ è l'area del chip e $D$ la densità di difetti per unità di area (cm⁻², vedi [[lez001-introduzione]]). $AD$ è il numero medio di difetti per chip.

> 🧩 Con la formula $Y\approx e^{-AD}$ il risultato è una frazione, non una percentuale: va moltiplicata per $100\%$ per confrontarla con la prima definizione di $Y$.

### Che cos'è il testing (p.4, slide 4)

- Il testing serve a **individuare e scartare i chip difettosi**.
- Si cercano i difetti indotti dalla tecnologia costruttiva (difetti «tecnologici»); si dà **per scontato che non ci siano errori logici di progetto**.
- Le macchine di testing verificano i chip **prima dell'incapsulamento**: scartare un chip incapsulato costa di più perché si perde anche il package.
- Le macchine di testing sono estremamente complicate e costose, quindi è importante **ridurre il tempo di testing**, così che un singolo macchinario testi quanti più chip possibile.

✍️ Appunti a mano di p.4: «più tardi ci accorgiamo dei difetti, più costa la riparazione» (lettura del primo rigo non del tutto certa).

### Difficoltà: il tester (p.5, slide 5)

![[lez014-testing-p5-tester-industriale.png]]
*p.5: un tester industriale (armadio «tester», «test head», «console»).*

I tester di produzione sono molto costosi: si deve **minimizzare il tempo passato sul tester**.

### Si può evitare il testing? La regola del 10 (pp.6–8, slide 6–8)

- Il testing è **assolutamente indispensabile**. È inoltre necessario individuare i circuiti difettosi **quanto prima possibile** durante la realizzazione di un sistema complesso.
- Che cosa accade se un difetto non viene individuato precocemente? **Regola del 10:**
  - se un chip difettoso viene scartato subito si ha una perdita $x$;
  - se non viene individuato, è usato per realizzare una **scheda**; al test della scheda questa risulta difettosa e va scartata, con una perdita $10\,x$;
  - se il guasto non viene individuato nemmeno al test della scheda, la scheda entra in un **sistema più complesso**; al test del sistema si scopre il malfunzionamento e il sistema è scartato con una perdita $100\,x$;
  - se non viene scoperto nemmeno al test del sistema, questo è **distribuito agli utenti**; quando il malfunzionamento si manifesta bisogna sostituire il sistema «sul campo», con costi ancora maggiori: $1000\,x$.
- Conclusione: **un accurato testing iniziale riduce i costi complessivi**, ed è economicamente vantaggioso investire cifre considerevoli nei macchinari per il testing dei chip.

> 🧩 Riassunto in tabella (perdita rispetto a $x$):
>
> | Livello in cui si scopre il guasto | Perdita |
> |---|---|
> | chip (test del chip) | $x$ |
> | scheda | $10\,x$ |
> | sistema | $100\,x$ |
> | campo (utente) | $1000\,x$ |
>
> Ogni livello ha un fattore $10$ sul precedente: è il motivo del nome «regola del 10».

### Tutti i chip testati sono privi di guasti? (p.9, slide 9)

- Un testing **esaustivo**, che assicuri al $100\%$ che il chip sia privo di difetti, è impossibile oppure richiede un tempo di testing così elevato da renderlo svantaggioso.
- In pratica si **accetta una probabilità (molto bassa)** che un chip difettoso superi il testing.

✍️ Appunti a mano di p.9: «non puntiamo a un testing esaustivo; ci interessa che la probabilità del difetto sia bassa».

### Difficoltà del testing e Design for Testability (p.10, slide 10)

- **(a)** I sistemi da testare sono estremamente complessi (milioni di transistor, milioni di interconnessioni, vie di collegamento ecc.): se uno solo di questi elementi è guasto, **l'intero chip è difettoso**.
- **(b)** **Non è possibile accedere agli elementi interni** del circuito: si devono sfruttare solo i terminali di ingresso/uscita, in numero estremamente ridotto rispetto agli elementi da testare.
- Non si può progettare un sistema disinteressandosi del testing per affrontarlo a progetto completato. **Design for testability:** già in fase di progetto vanno considerati tutti gli accorgimenti che semplificano il testing.

✍️ Appunti a mano di p.10: «sfrutto logiche messe apposta per testare i circuiti ⇒ il testing è talmente importante che incide fortemente sulla progettazione» (lettura approssimata).

---

## 2. Test dei sistemi combinatori (pp. 11–63)

### Il testing esaustivo (pp.11–12, slide 12)

![[lez014-testing-p12-testing-esaustivo.png]]

Un sistema combinatorio ha $n$ ingressi e $m$ uscite. Il testing esaustivo applica **tutte le possibili combinazioni degli ingressi** e controlla che le uscite siano quelle attese. Problemi:

- con $n$ ingressi i vettori sono $2^n$; se si applicano con periodo $T=1/f$, la durata cresce **esponenzialmente** con $n$:

$$
t_{test}=T\cdot 2^{n}=\frac{2^{n}}{f}
$$

- serve una **memoria molto capiente** per memorizzare i valori attesi delle uscite;
- la tecnica è utilizzabile **solo per $n$ molto piccolo**.

✍️ Appunti a mano di p.12: «$T$: tempo per il singolo vettore»; «quello che a noi interessa in realtà sono le transizioni di stato».

> 🧩 Ordini di grandezza, con $f=1\,\text{GHz}$ ($T=1\,\text{ns}$):
> $$n=32:\ t_{test}=2^{32}\ \text{ns}=4.29\ \text{s}\qquad n=48:\ 2^{48}\ \text{ns}=2.8\cdot10^{5}\ \text{s}\approx3.3\ \text{giorni}\qquad n=64:\ 2^{64}\ \text{ns}=1.84\cdot10^{10}\ \text{s}\approx585\ \text{anni}$$
> (calcolo: $2^{64}\,\text{ns}/3.156\cdot10^{16}\,\text{ns/anno}$). Ogni ingresso in più **raddoppia** il tempo.

### I modelli di guasto (pp.13–17, slide 13–17)

Se $n$ è elevato bisogna abbandonare il test esaustivo e passare a una tecnica che **tiene conto della struttura interna** del sistema. Si definiscono, innanzitutto, i **possibili guasti** (modelli di guasto); si identificano poi i **vettori di test** che consentono di evidenziare se il circuito ha uno dei guasti possibili.

✍️ Appunti a mano di p.13: «descrivere delle ipotesi di guasto».

**Stuck-at-0 (p.14).** Un nodo all'interno del circuito è **cortocircuitato a massa**: il suo livello logico è sempre basso. È un modello **idealizzato**, come tutti gli altri: non serve un cortocircuito ideale verso massa. In pratica porta in conto la condizione in cui, per imperfezioni tecnologiche, si è creato un collegamento con **resistenza equivalente molto bassa** fra l'uscita della porta (una NAND nella figura) e la linea di massa.

![[lez014-testing-p14-stuck-at-0.png]]
*p.14: simbolo di una NAND con l'uscita collegata a massa, e il layout in cui due linee si avvicinano.*

✍️ Appunti a mano di p.14: «cortocircuito → molto probabile perché le linee di GND corrono per tutto il chip»; «nel microscopico è più accentuato questo fenomeno → tunneling»; «assottigliamento dell'ossido: le linee si avvicinano e permettono il tunneling».

**Stuck-at-1 (p.15).** Un nodo è **cortocircuitato all'alimentazione**: il livello logico corrispondente è sempre alto.

![[lez014-testing-p15-stuck-at-1-layout.png]]
*p.15: i due modelli sul layout; SA1 e SA0 sono i punti evidenziati in rosso (in alto verso l'alimentazione, in basso verso massa).*

**Stuck-OFF (p.16).** Un transistore è **sempre in interdizione**, indipendentemente dalla $V_{GS}$ applicata (per esempio perché, per impurità nell'ossido, la tensione di soglia del transistore è effettivamente maggiore della tensione di alimentazione).

✍️ Appunti a mano di p.16: «motivo: quantità nella regione di canale del drogante molto bassa».

**Stuck-ON (p.17).** Un transistore è **sempre in conduzione**, indipendentemente dalla $V_{GS}$ (per esempio perché la tensione di soglia è negativa, oppure perché si è creato un collegamento indesiderato fra source e drain).

![[lez014-testing-p17-stuck-on-bridge.png]]
*p.17: layout di un transistore (poly sopra n-diffusione) e il «corto circuito» fra S e D.*

✍️ Appunti a mano di p.17: «drogante troppo elevato ⇒ ho sempre conduzione fra source e drain»; «polisilicio è troppo in basso» (lettura incerta).

**Bridge (p.17).** Un **corto circuito fra due nodi** del circuito logico.

> 🧩 Esempio (lo stesso circuito di p.63): $P=a\cdot b$ (AND) e $Q=b+c$ (OR) sono due nodi distinti, e un bridge li collega con un filo. Se $P=Q$ le due porte «vogliono» lo stesso livello e il guasto non si nota. Se $P\neq Q$ una porta spinge il filo a 1 e l'altra a 0 (**conflitto**), e il livello risultante dipende dalla forza relativa dei due driver; spesso lo si modella come **wired-AND** (vince lo 0) o **wired-OR** (vince l'1). Con $(c,b,a)=(0,1,0)$ si ha $P=0$, $Q=1$ e $y=\overline{P\cdot Q}=1$ nel circuito sano. Con wired-OR diventa $P=Q=1$ e $y=0$: il guasto si vede in uscita. Con wired-AND diventa $P=Q=0$ e $y=1$: l'uscita non cambia. In entrambi i casi il conflitto fa passare corrente fra $V_{dd}$ e massa, ed è ciò che sfrutta il test IDDQ (p.63).

### Come si comporta un sistema con un guasto (pp.18–21, slide 18–21)

Domanda delle slide: come può un guasto alterare il funzionamento di un sistema combinatorio? Si prende una **NOR** con un guasto **stuck-off**: l'NMOS pilotato da $a$ è sempre in interdizione.

![[lez014-testing-p18-nor-stuck-off.png]]
*p.18: la NOR con l'NMOS di $a$ sempre spento («OFF»), annotato a mano «non scorre» (corrente) e «già 0» (uscita).*

✍️ Appunti a mano di p.18: «coprire la presenza dell'errore non è banale ⇒ può dipendere dagli stati e non dalle uscite» (lettura approssimata); «il circuito da combinatorio è diventato sequenziale». Su p.19: «il problema non sono gli ingressi ⇒ i possibili modi dell'interno del chip».

**Che cosa fa la NOR guasta (p.19).** A causa delle **capacità parassite** del circuito, l'uscita del circuito guasto è zero se:

- l'ingresso $b$ è alto, oppure
- l'ingresso $a$ è alto e **precedentemente** l'uscita $y$ era zero.

$$
y=\overline{\,b+a\,\overline{y_{n-1}}\,}
$$

dove $y_{n-1}$ è l'uscita al passo precedente. Il guasto ha trasformato il sistema **da combinatorio a sequenziale**: la presenza di memoria nel circuito guasto può rendere estremamente arduo il testing.

![[lez014-testing-p19-nor-stuck-off-sequenziale.png]]

> 🧩 Perché vale la formula. Con l'NMOS di $a$ sempre spento, il pull-down passa solo dall'NMOS di $b$; il pull-up è la serie dei due PMOS.
>
> | $b$ | $a$ | Pull-up (PMOS in serie) | Pull-down (solo NMOS di $b$) | Uscita $y$ |
> |---|---|---|---|---|
> | 1 | x | spento ($b=1$) | acceso | $0$ |
> | 0 | 0 | acceso | spento | $1$ |
> | 0 | 1 | spento ($a=1$) | spento (NMOS di $a$ guasto) | **nodo flottante: conserva $y_{n-1}$** |
>
> Sostituendo: $b=0,\ a=1\Rightarrow y=\overline{0+1\cdot\overline{y_{n-1}}}=y_{n-1}$ ✔; $b=1\Rightarrow y=0$ ✔; $b=0,\ a=0\Rightarrow y=\overline{0}=1$ ✔.

**Test esaustivo che non basta (p.20).** Con i 4 ingressi applicati nell'ordine della tabella, l'uscita è la stessa di una NOR sana e il guasto **non viene evidenziato**:

| $a$ | $b$ | $y$ |
|---|---|---|
| 1 | 1 | 0 |
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 0 | 0 | 1 |

> Non è detto che un testing esaustivo riesca a individuare al $100\%$ un guasto in un sistema combinatorio!

**La sequenza che lo evidenzia (p.21).** Bisogna portare dapprima $y$ a $1$ e poi applicare $a=1,\ b=0$:

| $a$ | $b$ | $y$ (con guasto) | $y$ (NOR sana) |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 1 | 0 | **1** ← guasto | 0 |
| 1 | 1 | 0 | 0 |
| 0 | 1 | 0 | 0 |

> 🧩 Con la sequenza $00\to10$ il circuito guasto mantiene $y=1$, la NOR sana darebbe $0$: differenza visibile all'uscita. Conta quindi **l'ordine** dei vettori, non solo l'insieme: è l'effetto della memoria introdotta dal guasto.

### Le ipotesi semplificative (pp.22–25, slide 22–25)

Si considerano solo **alcuni** dei guasti possibili e si cercano i vettori per quella classe ristretta.

**Ipotesi 1 (p.22).** Si considerano **solo guasti stuck-at-0 e stuck-at-1**, non gli altri tipi (che sarebbe molto più arduo individuare). L'ipotesi è basata su motivazioni empiriche: l'esperienza dimostra che un sistema che supera il test in questa ipotesi è, con altissima probabilità, effettivamente privo di difetti.

**Quanti sono i guasti in queste ipotesi? (p.23).** Siano $K$ i nodi interni; per ognuno i casi sono tre: bloccato a 0, bloccato a 1, **non bloccato**. Complessivamente $3^{K}$ casi: complessità **esponenziale** (l'esponente $K$ è il numero dei nodi interni, estremamente elevato).

**Ipotesi 2: guasto singolo (p.24).** Si hanno due soli casi: il circuito è funzionante (OK), oppure è guasto con **un solo guasto** stuck-0 o stuck-1. È un'ipotesi molto restrittiva: non possono esserci due guasti contemporanei. I casi sono **$1+2K$** (uno per il circuito OK, $K$ per un nodo stuck-0, $K$ per un nodo stuck-1): il problema è **lineare in $K$**.

✍️ Appunti a mano di p.24: «se ho un guasto, allora non ho nessun altro guasto all'interno del circuito».

**Perché è accettabile (p.25).** Anche questa ipotesi è basata su motivazioni empiriche: un sistema che supera il test in questa ipotesi è con altissima probabilità privo di difetti. Inoltre in pratica la probabilità che il sistema abbia un guasto è limitata, quindi quella di averne due o più contemporaneamente è ancora più piccola. In ogni caso si **accetta** che un sistema con guasti non considerati superi il test anche se non funzionante.

> 🧩 Con $K=3$ nodi: $3^{K}=27$ combinazioni contro $1+2K=7$. Per $K=100$ si passa da $3^{100}\approx5\cdot10^{47}$ a $201$ casi.

### Alcune definizioni (p.26, slide 26)

- **Vettori di test:** l'insieme degli ingressi applicati al sistema per evidenziare i possibili guasti. ✍️ «per minimo di vettori da fornire all'ingresso del circuito».
- **Copertura dei guasti (fault coverage)** dei vettori di test: la **percentuale di guasti singoli S-0 o S-1 individuati** con i vettori di test. È una misura della «bontà» dei vettori.
- In fase di definizione dei vettori il fault coverage è **la specifica da soddisfare**; è comune avere $99.9\%$ o $100\%$. Un fault coverage del $100\%$ richiede vettori che individuano **tutti** i guasti singoli S-0 o S-1.

### Simulazione di guasto (pp.27–28, slide 27–28)

La **fault simulation** è una tecnica di simulazione che permette di trovare il fault coverage dei vettori di test (✍️ «in fase di simulazione o direttamente sul chip»). Operazioni:

1. si simula con i vettori di test il **circuito corretto**, memorizzando la sequenza delle uscite (**uscite attese**);
2. si fanno **$2K$ simulazioni**, in cui ciascun nodo è di volta in volta bloccato a 0 oppure a 1;
3. per la $j$-esima simulazione si confrontano le uscite con quelle attese: se differiscono, **il guasto $j$-esimo è individuato** dal vettore di test.

È molto dispendiosa in tempo di calcolo (si simula il circuito molte volte). Spesso, per ridurre i tempi, non si considerano tutti i nodi: si sceglie **a caso un campione** di $K_c<K$ nodi e si valuta il fault coverage su quel campione.

### L'algoritmo per trovare i vettori di test: l'esempio (pp.29–43)

#### Il circuito e i casi da considerare (p.29, slide 29)

![[lez014-testing-p29-circuito-esempio-guasti.png]]
*p.29: il circuito dell'esempio e la tabella dei 7 casi (OK; $e$, $f$, $g$ ciascuno S-0 o S-1). Le slide 30–38 e 43 ripropongono lo stesso circuito senza modifiche.*

Il circuito ha quattro ingressi $a,b,c,d$ e uscita $y$:

$$
e=\overline a,\qquad f=b+c,\qquad g=e\cdot f,\qquad y=g\cdot d
$$

I guasti considerati sono i guasti singoli stuck-0 (S-0) e stuck-1 (S-1) dei tre nodi $e,f,g$: $K=3$, casi $=2K+1=7$ (la tabella elenca OK, $g$ S-0, $g$ S-1, $f$ S-0, $f$ S-1, $e$ S-0, $e$ S-1).

✍️ Appunti a mano di p.29: «supponiamo siano sicuramente funzionanti» (le linee degli ingressi primari $a,b,c,d$).

#### Primo passo: manifestazione del guasto (p.30, slide 30)

Si considera il guasto **$g$ stuck-0**. Per rilevarlo, gli ingressi $a,b,c,d$ devono essere tali da portare **$g=1$ nel circuito privo di guasti**: se applicassimo ingressi che comunque (anche nel sistema funzionante) portano $g$ a 0, non potremmo mai accorgerci del guasto $g$: S-0.

✍️ Appunti a mano di p.30: «problema della controllabilità del sistema» (la manifestazione) e «problema che riguarda l'osservabilità del sistema» (la propagazione).

#### Secondo passo: propagazione del guasto (pp.31–32, slide 31–32)

Bisogna far sì che gli effetti del guasto siano **visibili all'uscita** del circuito (✍️ «portando le uscite in uno stato la cui uscita dipende esattamente da $g$»). Nell'esempio è necessario porre $d=1$: con $d=0$ l'uscita $y$ sarebbe comunque $0$ qualunque sia $g$, e il guasto non sarebbe visibile.

**Regole di propagazione attraverso una porta (p.32):**

- attraverso una **OR/NOR**: gli altri ingressi della porta devono essere $0$ (valore di **non controllo**);
- attraverso una **AND/NAND**: gli altri ingressi devono essere $1$ (valore di non controllo).

![[lez014-testing-p32-propagazione-porte.png]]
*p.32: il segnale $x$ che attraversa una OR (altro ingresso a 0) e una AND (altro ingresso a 1).*

#### Terzo passo: consistenza (p.33, slide 33)

Bisogna **trovare gli ingressi primari** che consentano **sia la manifestazione sia la propagazione** del guasto.

#### Guasto $g$ S-0 (pp.34–35, slide 34–35)

- manifestazione: $g=1$; propagazione: $d=1$.
- consistenza: la condizione $d=1$ è già un vincolo sugli ingressi primari. Per avere $g=1$ deve essere $e=1$ ed inoltre $f=1$. Per avere $e=1$ deve essere $a=0$. Per avere $f=1$ deve essere $b=1$ e/o $c=1$.
- **Vettori di test** $(d,c,b,a)=(1,1,1,0),\ (1,0,1,0),\ (1,1,0,0)$.

Ci sono **3 distinti vettori** di ingresso che evidenziano il guasto. Per esempio, applicando $(d,c,b,a)=(1,0,1,0)$ l'uscita $y$ **in assenza di guasto** vale $1$, **con il guasto** ($g$ S-0) vale $0$.

> 🧩 Verifica con $(d,c,b,a)=(1,0,1,0)$: $e=\overline a=1$, $f=b+c=1$, $g=e f=1$, $y=g d=1$. Con $g$ bloccato a 0: $y=0\cdot d=0$ ✔.

#### Guasto $g$ S-1 (pp.36–37, slide 36–37)

- manifestazione: $g=0$; propagazione: $d=1$.
- consistenza: $d=1$ è già un vincolo. Per avere $g=0$ deve essere $e=0$ **oppure** $f=0$; per avere $e=0$ deve essere $a=1$; per avere $f=0$ deve essere $b=0$ ed inoltre $c=0$.
- **Vettori di test** $(d,c,b,a)=(1,-,-,1),\ (1,0,0,-)$, dove il trattino è una condizione *don't care*.

Ci sono **5 distinti vettori**: $(1,0,0,1);\ (1,0,1,1);\ (1,1,0,1);\ (1,1,1,1);\ (1,0,0,0)$. Il guasto $g$ S-1 è **più facilmente testabile** del guasto $g$ S-0 (5 vettori contro 3).

> 🧩 Dove nascono i 5: con $a=1$ ($e=0$) restano liberi $b,c$: $(1,c,b,1)$, 4 combinazioni; con $b=c=0$ e $a$ libero restano $(1,0,0,1)$ (già contato) e $(1,0,0,0)$: totale $4+1=5$.

#### Guasto $f$ S-1 (p.38, slide 38)

- manifestazione: $f=0$; propagazione: $e=1$ ed inoltre $d=1$ (per attraversare la AND di $g$ serve $e=1$, per la AND di $y$ serve $d=1$).
- consistenza: $d=1$ è già un vincolo; $e=1\Rightarrow a=0$; $f=0\Rightarrow b=0$ ed inoltre $c=0$.
- **Un solo vettore** di test: $(d,c,b,a)=(1,0,0,0)$.

#### Tutti i guasti e la sequenza minima (pp.39–43, slide 39–43)

Si procede analogamente per gli altri guasti. La tabella di p.39 elenca i vettori che evidenziano ciascun guasto (ordine $d\,c\,b\,a$):

| Guasto | Vettori $(d\,c\,b\,a)$ |
|---|---|
| $g$ S-0 | (1 1 1 0); (1 0 1 0); (1 1 0 0) |
| $g$ S-1 | (1 0 0 1); (1 0 1 1); (1 1 0 1); (1 1 1 1); (1 0 0 0) |
| $f$ S-0 | (1 1 0 0); (1 0 1 0); (1 1 1 0) |
| $f$ S-1 | (1 0 0 0) |
| $e$ S-0 | (1 1 0 0); (1 0 1 0); (1 1 1 0) |
| $e$ S-1 | (1 1 0 1); (1 0 1 1); (1 1 1 1) |

> 🧩 Le righe $f$ S-0, $e$ S-0, $e$ S-1 non sono derivate nelle slide. Con le stesse tre regole:
> - **$f$ S-0:** manifestazione $f=1\Rightarrow b+c=1$; propagazione attraverso $g$: $e=1\Rightarrow a=0$; attraverso $y$: $d=1$. Vettori: $a=0$, $d=1$, $(c,b)\in\{01,10,11\}$, cioè gli stessi 3 di $g$ S-0 ✔.
> - **$e$ S-0:** manifestazione $e=1\Rightarrow a=0$; propagazione: $f=1$ (altro ingresso della AND di $g$) e $d=1$: ancora gli stessi 3 ✔.
> - **$e$ S-1:** manifestazione $e=0\Rightarrow a=1$; propagazione: $f=1\Rightarrow b+c\ge1$, $d=1$: $(1,0,1,1),(1,1,0,1),(1,1,1,1)$ ✔.

Si cerca la **sequenza di lunghezza minima** che individua tutti i guasti considerati.

1. **(p.40)** Bisogna inserire obbligatoriamente $(1,0,0,0)$, altrimenti non si copre $f$ S-1; questo ingresso copre anche $g$ S-1.
2. **(p.41)** Restano 4 guasti ($g$ S-0, $f$ S-0, $e$ S-0, $e$ S-1) e nessun vettore li copre tutti insieme. I tre guasti $g$ S-0, $f$ S-0, $e$ S-0 sono però individuati **esattamente dagli stessi vettori**: se ne sceglie uno arbitrariamente, per esempio $(1,1,1,0)$.
3. **(p.42)** Resta $e$ S-1, per cui si sceglie arbitrariamente uno dei tre ingressi possibili, per esempio $(1,1,1,1)$.

![[lez014-testing-p41-copertura-parziale.png]]
*p.41: le righe barrate sono già coperte da $(1,0,0,0)$.*

**Risultato (p.43):** per il $100\%$ di fault coverage (guasto singolo stuck-0 o stuck-1) bastano **tre soli vettori**:

$$
(d,c,b,a)=(1,0,0,0),\quad(1,1,1,0),\quad(1,1,1,1)
$$

> 🧩 Verifica numerica dei tre vettori (uscita $y$ senza guasto e con i guasti che il vettore evidenzia):
>
> | Vettore $(d,c,b,a)$ | $e$ | $f$ | $g$ | $y$ sano | Guasti evidenziati: $y$ con guasto |
> |---|---|---|---|---|---|
> | (1,0,0,0) | 1 | 0 | 0 | $0$ | $f$ S-1: $f=1\Rightarrow g=1\Rightarrow y=1$; $g$ S-1: $y=1$ |
> | (1,1,1,0) | 1 | 1 | 1 | $1$ | $g$ S-0, $f$ S-0 ($g=0$), $e$ S-0 ($g=0$): $y=0$ |
> | (1,1,1,1) | 0 | 1 | 0 | $0$ | $e$ S-1: $e=1\Rightarrow g=1\Rightarrow y=1$ |
>
> **Perché non si può fare con meno di 3:** $(1,0,0,0)$ è l'unico vettore per $f$ S-1; i guasti $g$ S-0, $f$ S-0, $e$ S-0 richiedono $a=0$, mentre $e$ S-1 richiede $a=1$: due gruppi che non hanno vettori in comune, quindi servono almeno due vettori diversi dal primo. Totale minimo $1+2=3$.

### Un secondo esempio: «Test Example» (pp.44–49)

#### Il circuito e i guasti (pp.44–47, slide 44–47)

Il circuito ha ingressi $A_3,A_2,A_1,A_0$, nodi interni $n_1,n_2,n_3$ e uscita $Y$:

$$
n_1=\overline{A_3A_2},\qquad n_2=\overline{A_1},\qquad n_3=\overline{n_2+A_0},\qquad Y=\overline{n_1\,n_3}
$$

I vettori sono scritti come $\{A_3A_2A_1A_0\}$ e $N$ è il **numero di vettori che evidenziano** quel guasto. I nodi sono 8 ($A_3,A_2,A_1,A_0,n_1,n_2,n_3,Y$), quindi i guasti sono 16.

![[lez014-testing-p44-esempio-circuito-a3-a2.png]]
*p.44: il circuito del «Test Example»; le slide 45–47 lo riportano uguale accanto ai guasti elencati nella tabella.*

| Guasto | Vettori $\{A_3A_2A_1A_0\}$ | $N$ |
|---|---|---|
| $A_3$ SA1 | 0110 | 1 |
| $A_3$ SA0 | 1110 | 1 |
| $A_2$ SA1 | 1010 | 1 |
| $A_2$ SA0 | 1110 | 1 |
| $A_1$ SA1 | 0000; 0100; 1000 | 3 |
| $A_1$ SA0 | 0010; 0110; 1010 | 3 |
| $A_0$ SA1 | 0010; 0110; 1010 | 3 |
| $A_0$ SA0 | 0011; 0111; 1011 | 3 |
| $n_1$ SA1 | 1110 | 1 |
| $n_1$ SA0 | 0010; 0110; 1010 | 3 |
| $n_2$ SA1 | 0010; 0110; 1010 | 3 |
| $n_2$ SA0 | 0000; 0100; 1000 | 3 |
| $n_3$ SA0 | 0010; 0110; 1010 | 3 |
| $n_3$ SA1 | 0001; 0101; 1001; 0011; 0111; 1011; 0000; 0100; 1000 | 9 |
| $Y$ SA0 | 1100; 1101; 1110; 1111; 0001; 0011; 0101; 0111; 1001; 1011; 0010; 0110; 1010 (come scritto sulla slide, v. ⚠️ sotto) | 13 |
| $Y$ SA1 | 0010; 0110; 1010 | 3 |

> 🧩 Come si ottengono i numeri della tabella. Il circuito ha la forma chiusa
> $$Y=\overline{n_1n_3}=\overline{n_1}+\overline{n_3}=A_3A_2+\overline{A_1}+A_0,\qquad n_3=A_1\overline{A_0}$$
> perché $n_3=\overline{\overline{A_1}+A_0}=A_1\overline{A_0}$. Per attraversare la NAND finale l'altro ingresso deve valere $1$; per cambiare il valore di un nodo basta applicare il vettore in cui il nodo vale l'opposto del guasto:
> - **$n_3$ SA0:** serve $n_3=1\Rightarrow A_1=1,A_0=0$, e per propagare $n_1=1\Rightarrow A_3A_2\ne11$ (3 scelte): $N=3$ (0010, 0110, 1010) ✔.
> - **$n_3$ SA1:** serve $n_3=0\Rightarrow(A_1,A_0)\ne(1,0)$ (3 scelte) e $n_1=1$ (3 scelte): $N=3\cdot3=9$ ✔.
> - **$Y$ SA1:** $Y=0\iff n_1=n_3=1$, quindi $A_3A_2\ne11$ e $(A_1,A_0)=(1,0)$: $N=3$ ✔. **$Y$ SA0:** $Y=1$ per i restanti $16-3=13$ vettori ✔.
> - **$A_3$ SA1:** $A_3=0$ e $A_2=1$ (così $n_1$ cambia da 1 a 0), $n_3=1$: $A_1A_0=10$, $N=1$ (0110). Analogamente $A_2$ SA1 → 1010; $A_3$ SA0 e $A_2$ SA0 → 1110.
> - **$A_1$ SA1:** il guasto cambia $n_2$ da 1 a 0, quindi $n_3$ cambia solo se $A_0=0$ (da 0 a 1); con $A_1=0$ e $n_1=1$: $A_1A_0=00$, $A_3A_2\ne11$: 0000, 0100, 1000 ✔. **$A_1$ SA0:** $A_1=1$, $A_0=0$, $A_3A_2\ne11$: 0010, 0110, 1010 ✔.
> - **$A_0$ SA1:** $A_0=0$, $n_2=0$ ($A_1=1$) e $n_1=1$: 0010, 0110, 1010; **$A_0$ SA0:** $A_0=1$, $n_2=0$ e $n_1=1$: 0011, 0111, 1011 ✔.
> - **$n_1$ SA1:** $n_1=0\Rightarrow A_3=A_2=1$ con $n_3=1$: 1110, $N=1$ ✔. **$n_1$ SA0:** $n_1=1$ e $n_3=1$: 0010, 0110, 1010 ✔. **$n_2$:** $n_2$ SA1 cambia $n_3$ se $A_0=0$; $n_2$ SA0 se $A_0=0$ e $n_2=1$ ($A_1=0$); entrambi con $n_1=1$ ✔.

> ⚠️ Contraddizione: nella slide di p.47 (e nelle pp.48–49) l'elenco di $Y$ SA0 comprende $\{0010\}\{0110\}\{1010\}$ e non $\{0000\}\{0100\}\{1000\}$. Ma con $(A_1,A_0)=(1,0)$ si ha $n_3=1$ e $n_1=1$, quindi $Y=0$ e il guasto SA0 non si vede; i 9 vettori con $Y=1$ e $n_3=0$ sono gli stessi di $n_3$ SA1, cioè **$\{0000\}\{0100\}\{1000\}$** (oltre ai sei con $A_1A_0\in\{01,11\}$). È molto probabilmente un refuso (copiato da $Y$ SA1). Non cambia il risultato finale perché $Y$ SA0 è comunque coperto da $\{1110\}$.

#### Selezione della sequenza (pp.48–49, slide 48–49)

![[lez014-testing-p49-esempio-selezione-vettori.png]]
*p.49: i vettori colorati sono quelli scelti; le righe barrate sono i guasti già coperti dai vettori colorati.*

Si scelgono i vettori che coprono più guasti (ogni colore sulla slide è un vettore, e le righe barrate sono i guasti che quel vettore copre). L'insieme finale dei **vettori di test** è

$$
\{0110\},\ \{1110\},\ \{1010\},\ \{1000\},\ \{1011\}
$$

> 🧩 Controllo di copertura dei 16 guasti con questi 5 vettori (dalla tabella sopra):
>
> | Vettore | Guasti che evidenzia |
> |---|---|
> | 0110 | $A_3$ SA1, $A_1$ SA0, $A_0$ SA1, $n_1$ SA0, $n_2$ SA1, $n_3$ SA0, $Y$ SA1 |
> | 1110 | $A_3$ SA0, $A_2$ SA0, $n_1$ SA1, $Y$ SA0 |
> | 1010 | $A_2$ SA1 |
> | 1000 | $A_1$ SA1, $n_2$ SA0, $n_3$ SA1 |
> | 1011 | $A_0$ SA0 |
>
> $7+4+1+3+1=16$ guasti: ognuno compare una volta nella tabella (può essere coperto anche da altri vettori della sequenza). Il fault coverage è $16/16=100\%$.

### Circuiti ridondanti (pp.50–52, slide 50–52)

#### Un guasto non testabile (p.50, slide 50)

![[lez014-testing-p50-circuito-ridondante.png]]
*p.50: il circuito di pp.29–43 con un inverter in più (cerchiato in rosso) che pilota il nodo $h$ (ingresso aggiuntivo della AND finale).*

Si aggiunge un invertitore che pilota il nodo $h=\overline e$, e la AND finale diventa $y=g\cdot h\cdot d$. Si considera il guasto $f$ **stuck-1**:

- manifestazione: $f=0$;
- propagazione: $e=1$, $d=1$ e $h=1$;
- consistenza: la condizione $e=1$ è **incompatibile** con $h=1$ (perché $h=\overline e$).

Il guasto $f$ stuck-1 **non è testabile**.

✍️ Appunti a mano di p.50: «non soddisfacibile ⇒ quindi non posso rilevarlo»; «in genere i vettori di test non sono compatibili con le condizioni di guasto quando è presente logica ridondante»; «solitamente c'è ridondanza in dispositivi che operano in ambienti ostili».

#### Test di circuiti ridondanti (p.51, slide 51)

- Si può dimostrare che **un circuito è testabile se e solo se è non ridondante**.
- L'aggiunta dell'invertitore ha reso il circuito ridondante: l'uscita $y$ è **identicamente $0$**:
  - se $e=1\Rightarrow h=0$ e quindi $y=0$;
  - se $e=0\Rightarrow g=0$ e quindi $y=0$.
- Si può inoltre dimostrare che se un circuito **non** è ridondante, si può sempre trovare un insieme di vettori di test che garantisce il $100\%$ della copertura dei guasti.
- È buona norma cercare di **evitare le logiche ridondanti**.

> 🧩 Perché $y\equiv0$: $y=g\,h\,d=(e f)(\overline e)\,d=f\,d\,(e\,\overline e)=0$ qualunque siano $a,b,c,d$. Una porta che non cambia mai l'uscita rende ogni guasto *sul suo ramo* non osservabile: è il motivo per cui $f$ S-1 non si può evidenziare.

> 🧩 Che cosa vuol dire «ridondante». Senza l'inverter la funzione sarebbe $y=e\,f\,d=\overline a\,(b+c)\,d$; con l'inverter è la costante $0$. L'inverter **cambia** quindi la funzione, e rispetto a $y\equiv0$ tutta la logica a monte è inutile (basterebbe un filo a massa). Il guasto $f$ S-1 non è testabile perché il circuito guasto realizza **la stessa funzione** del circuito sano: con $f=1$ si ha $y=1\cdot\overline e\cdot e\cdot d=0$, ancora $\equiv0$. Definizione operativa: **un guasto è non testabile se il circuito guasto realizza la stessa funzione del circuito sano** (nessun vettore dà uscite diverse), e un circuito è ridondante se ha almeno un guasto così. Non tutti i guasti di p.51 lo sono: $h$ S-1 trasforma $y\equiv0$ in $y=e\,f\,d$, che vale $1$ per $a=0,\ f=1,\ d=1$, quindi si vede. Nel carry-skip di p.52 la funzione è la somma e $BP$ S-0 la lascia invariata (cambiano solo i tempi).

#### Esempio: il carry-skip (p.52, slide 52)

![[lez014-testing-p52-carry-skip-ridondante.png]]

- Se i segnali di **block propagate** $BP$ sono stuck-at-0, l'addizionatore diviene un circuito a propagazione del riporto che, sebbene più lento, realizza **comunque la stessa funzione logica**.
- In questo caso la ridondanza logica è introdotta **appositamente per migliorare le prestazioni** (vedi [[lez011-adder]]).
- Per agevolare il testing è necessario **modificare il circuito**, rendendo per esempio «visibili» in uscita i segnali $BP$.

### Controllabilità e osservabilità (pp.53–55, slide 53–55)

Si ha un sistema combinatorio costituito dalla **cascata di due blocchi** $A\to B$, con $n$ bit fra un blocco e l'altro.

![[lez014-testing-p53-controllabilita-osservabilita.png]]

- **Blocco A:** la fase di **propagazione** dei guasti può risultare difficoltosa: le uscite di $A$ non sono visibili direttamente dall'esterno, ma devono prima propagarsi attraverso $B$. **L'osservabilità del blocco A è scarsa.**
- **Blocco B:** la fase di **manifestazione** può risultare difficoltosa: gli ingressi di $B$ non sono accessibili direttamente dall'esterno, ma devono prima propagarsi attraverso $A$. **La controllabilità del blocco B è scarsa.**

#### Migliorare controllabilità e osservabilità (p.54, slide 54)

Per semplificare il testing può servire **hardware ad hoc** che migliori controllabilità o osservabilità dei sottosistemi (✍️ «Design for testability ⇒ modifico l'architettura per la testabilità»).

![[lez014-testing-p54-multiplexer-di-test.png]]

- il multiplexer pilotato da $t_1$ migliora la **controllabilità** (e quindi semplifica il testing) del blocco $B$;
- il multiplexer pilotato da $t_2$ migliora l'**osservabilità** del blocco $A$.

#### Due modalità di funzionamento (p.55, slide 55)

- **Test-mode:** $t_1=1,\ t_2=0$: test del blocco $B$; $t_1=0,\ t_2=1$: test del blocco $A$; $t_1=1,\ t_2=1$: test dei multiplexer.
- **Normal-mode:** $t_1=0,\ t_2=0$.
- **Prezzo da pagare:** aumento dell'hardware (che si trova **sul cammino critico**, v. [[lez010-timing]]) e aumento del numero di pin di ingresso/uscita.

### Il test IDDQ (pp.56–63, slide 56–63)

#### Idea (pp.56–57, slide 57)

![[lez014-testing-p57-iddq-schema.png]]
*p.57: il circuito sotto test alimentato da $V_{dd}$ con un amperometro in serie.*

- Non si controlla il funzionamento **logico** del circuito.
- Si basa sull'osservazione che in **logica CMOS l'assorbimento di corrente in condizioni stazionarie è nullo**. Quindi se un circuito CMOS assorbe corrente in condizioni stazionarie si può dedurre che è guasto.

> 🧩 Perché uno stuck-at fa passare corrente. Fisicamente uno stuck-at è un nodo collegato a massa (S-0) o a $V_{dd}$ (S-1) da un cammino a bassa resistenza, ma il nodo ha ancora il suo driver. Se il driver vuole lo stesso livello del guasto non c'è contrasto e la corrente è nulla: **con quel vettore il guasto è invisibile**. Se il driver vuole il livello opposto si forma un cammino $V_{dd}\to$ pull-up acceso $\to$ nodo $\to$ guasto $\to$ massa (o il simmetrico) e scorre corrente anche a regime. Esempio di p.59: invertitore con uscita bloccata a 0; con $a=0$ il PMOS è acceso e il guasto lo contrasta, con $a=1$ no. Per questo i vettori IDDQ devono imporre al nodo il valore **opposto** a quello del guasto, cioè la manifestazione; come a p.62, non serve altro.

#### Vantaggi (p.58, slide 58)

- Con IDDQ **è sufficiente far manifestare il guasto** (non è necessaria la fase di propagazione).
- **Semplicità** nel calcolo dei vettori di test.
- **Possibilità di testare logiche ridondanti** ed altri tipi di guasto oltre a S-0 e S-1, per esempio i guasti di tipo **bridge**.

#### Svantaggi (pp.59–61, slide 59–61)

![[lez014-testing-p59-iddq-invertitore-guasto.png]]
*p.59: un invertitore con uscita $e$ bloccata a 0 da un percorso resistivo verso massa.*

- **La corrente di guasto può essere difficilmente misurabile.** Esempio: invertitore con uscita bloccata a 0; la corrente di guasto è **limitata dal PMOS** e si manifesta quando l'ingresso $a=0$. Domanda delle slide: che cosa accade se l'invertitore guasto è inserito in un sistema più complesso?
- La corrente a riposo **non è nulla**: c'è una corrente di **leakage** (dovuta alle correnti sotto-soglia dei MOS), e ad ogni commutazione degli ingressi ci sono **transitori** di corrente dovuti alla carica e scarica delle capacità (potenza dinamica).

![[lez014-testing-p60-iddq-corrente-leakage.png]]
*p.60: corrente assorbita da un sistema CMOS: la linea di base è il leakage, i picchi decadenti sono i transitori di commutazione, il gradino è la corrente di guasto.*

- Dopo aver applicato ogni vettore bisogna **attendere** un tempo abbastanza lungo prima di misurare la corrente, così da far esaurire i transitori: **il test IDDQ è lento**.
- La corrente di guasto deve essere **molto maggiore** del leakage per essere facilmente individuata.
- Il circuito **non deve includere blocchi con dissipazione di potenza statica** (pseudo-NMOS, blocchi analogici), perché il loro assorbimento potrebbe «nascondere» la corrente di guasto.

> 🧩 Perché proprio questi blocchi. Nel **pseudo-NMOS** il pull-up è un solo PMOS con il gate a massa, sempre acceso: quando l'uscita è bassa conduce anche la rete di NMOS e si forma un cammino $V_{dd}\to$ PMOS $\to$ NMOS $\to$ massa, cioè corrente statica non nulla. I **blocchi analogici** (amplificatori, circuiti di polarizzazione, anche a BJT) assorbono correnti di polarizzazione. In entrambi i casi la corrente a riposo «normale» è alta e può coprire quella del guasto.

#### Esempio: il guasto $f$ S-1 del circuito ridondante (p.62, slide 62)

È il guasto non testabile con la tecnica vista prima (circuito ridondante di pp.50–51).

- manifestazione: $f=0$;
- propagazione: **non necessaria**;
- consistenza: $f=0\Rightarrow b=0$ ed inoltre $c=0$.
- **Vettori di test** $(d,c,b,a)=(0,0,0,0),\ (0,0,0,1),\ (1,0,0,0),\ (1,0,0,1)$.

✍️ Appunti a mano di p.62: «funziona anche in false path».

> 🧩 I quattro vettori sono le 4 combinazioni di $d$ e $a$ con $b=c=0$: per IDDQ conta solo che $f=0$ e quindi che il nodo guasto (bloccato a 1) sia in conflitto con il valore che dovrebbe avere, e non che l'effetto raggiunga l'uscita.

#### Esempio: guasto bridge (p.63, slide 63)

![[lez014-testing-p63-iddq-bridge.png]]
*p.63: le porte $P=a\cdot b$ e $Q=b+c$ con il cortocircuito fra le loro uscite; $y$ è la NAND di $P$ e $Q$.*

Il guasto si evidenzia quando i due nodi collegati dal bridge hanno **valori diversi**: $P=1$ e $Q=0$, oppure $P=0$ e $Q=1$.

- $P=1$ e $Q=0$: $P=1\Rightarrow a=1,\ b=1\Rightarrow Q=1$, in contrasto con $Q=0$: **impossibile**.
- $P=0$ e $Q=1$: $P=0\Rightarrow(b,a)\in\{00,01,10\}$; $Q=1\Rightarrow(c,b)\in\{11,10,01\}$.
- **Vettori di test** $(c,b,a)=(1,1,0),\ (1,0,1),\ (1,0,0),\ (0,1,0)$.

> 🧩 Intersezione delle due condizioni sul comune $b$: con $b=0$ serve $(c,b)=(1,0)$ e $a$ libero ($a=0$ o $1$): $(c,b,a)=(1,0,0),(1,0,1)$; con $b=1$ serve $a=0$ e $c$ libero: $(1,1,0),(0,1,0)$. In tutto 4 vettori ✔.

---

## 3. Test dei sistemi sequenziali: la tecnica di scan (pp. 64–79)

### Il problema (p.65, slide 65)

Gli ingressi «stato corrente» dei blocchi combinatori **non sono controllabili direttamente**: per portarli a un valore voluto bisogna prima portare la macchina a stati in una condizione iniziale (per esempio con il reset) e poi farla evolvere fino allo stato desiderato. Questo può richiedere **moltissimi cicli di clock** e potrebbe essere impedito dal fatto stesso che la macchina è guasta. Analogamente le uscite «stato futuro» non sono osservabili direttamente.

### Il registro di scan (pp.66–69, slide 66–69)

La **tecnica di scan** è universalmente adoperata per il test dei sistemi sequenziali. Tutti i registri del sistema sono sostituiti da **registri di scan** con due ingressi in più (oltre a clock e $D_{in}$): **Scan-In** e **Modo**. Un registro di scan ha un multiplexer, comandato da *modo*, che seleziona l'ingresso da applicare al flip-flop.

![[lez014-testing-p66-registro-di-scan.png]]
*p.66: il flip-flop con multiplexer ($modo=0$: $D_{in}$; $modo=1$: $Scan\text{-}in$) e il simbolo del registro di scan.*

✍️ Appunti a mano di p.66: «realizzato insieme al flip-flop».

**Registro di scan a $n$ bit (p.67).**

![[lez014-testing-p67-registro-di-scan-n-bit.png]]

- Tutti gli elementi hanno in comune il **clock** e il segnale di **modo**.
- Lo **scan-in** del registro è lo scan-in del primo elemento, accessibile dall'esterno.
- Lo **scan-out** del registro è l'uscita $Q$ dell'ultimo elemento, accessibile dall'esterno.
- L'uscita $Q$ del $k$-esimo elemento è collegata all'ingresso scan-in del $(k+1)$-esimo.
- Indipendentemente dal numero di elementi si hanno **sempre tre terminali in più** rispetto a un registro standard: scan-in, scan-out, modo.

**Come si riconfigura (pp.68–69).**

![[lez014-testing-p68-scan-modo-0.png]]
*p.68: $modo=0$ (normal mode): l'ingresso scan-in è disattivato, il registro è un normale registro a $n$ bit.*

![[lez014-testing-p69-scan-modo-1.png]]
*p.69: $modo=1$ (scan mode): l'ingresso $D_{in}$ è disattivato, il registro diventa un registro a scorrimento (ingresso scan-in, uscita scan-out).*

### Test di una macchina a stati (pp.70–75, slide 70–75)

Si usa un registro di scan per memorizzare **lo stato** del sistema. Per $modo=0$ la macchina a stati opera normalmente.

![[lez014-testing-p70-macchina-a-stati-scan.png]]

✍️ Appunti a mano di p.70: «ho introdotto il concetto della controllabilità nella macchina a stati».

**Configurazione in test-mode, test del registro (p.71).** Con $modo=1$ si pone $S=1$ per $N$ colpi di clock ($N$ è il numero di elementi del registro) e successivamente $S=0$ per altri $N$ colpi. All'uscita **scan-out**, se nessun nodo è bloccato a 0 o a 1, si osserva una sequenza di $N$ zeri seguita da una sequenza di $N$ uni.

> 🧩 Perché prima gli zeri. Gli $N$ uni immessi con $S=1$ escono per primi **fra i bit immessi**, seguiti dagli zeri immessi con $S=0$. Gli $N$ zeri della slide sono invece i bit che il registro conteneva già e che vengono spinti fuori mentre entrano gli uni: valgono $0$ se il registro parte da $000\ldots0$ (per esempio dopo un reset), ipotesi che la slide non esplicita. Esempio con $N=3$, stato iniziale $000$, $Q$ dell'ultimo elemento letto prima di ogni fronte di clock:
>
> | clock | $S$ | stato dopo il clock | scan-out letto prima del clock |
> |---|---|---|---|
> | 1 | 1 | 100 | 0 (contenuto iniziale) |
> | 2 | 1 | 110 | 0 (contenuto iniziale) |
> | 3 | 1 | 111 | 0 (contenuto iniziale) |
> | 4 | 0 | 011 | 1 (primo uno immesso) |
> | 5 | 0 | 001 | 1 |
> | 6 | 0 | 000 | 1 |
>
> Gli zeri immessi con $S=0$ escono nei $N$ colpi **successivi** (fuori dalla finestra di $2N$ colpi della slide). Un nodo bloccato a 0 fa sparire gli uni, uno bloccato a 1 fa sparire gli zeri.

![[lez014-testing-p71-test-del-registro.png]]

**Test del sistema combinatorio (pp.72–74).** Si calcolano preventivamente i vettori di test per la parte combinatoria, **ipotizzando di avere accesso** anche agli ingressi di stato corrente e alle uscite di stato futuro. Poi per ogni vettore:

1. **Prima fase** ($N$ cicli di clock, test-mode): si introducono **serialmente** nel registro di scan, attraverso l'ingresso $S$ di scan-in, i bit del vettore relativi allo stato corrente; gli altri bit del vettore si applicano direttamente agli ingressi primari (che si ipotizzano accessibili).

   
2. **Seconda fase** (1 ciclo di clock, normal-mode): si pone il registro in modalità normale per **un solo ciclo**; le uscite di stato futuro sono memorizzate nel registro (le altre uscite del sistema combinatorio si ipotizzano direttamente osservabili).

   ![[lez014-testing-p73-scan-fase-2.png]]

3. **Terza fase** ($N$ cicli di clock, test-mode): lo stato del registro viene letto **serialmente** dall'uscita scan-out, in $N$ cicli di clock consecutivi.

   
✍️ Appunti a mano di p.74: «per realizzare una scan chain servono principalmente 3 pin in più».

**Conclusione (p.75).** La tecnica di scan **riduce il problema del test di un sistema sequenziale a quello del test di un sistema combinatorio**: si può usare la tecnica di calcolo dei vettori vista prima. Con il test IDDQ non è necessario salvare lo stato futuro e leggerlo serialmente da scan-out.

> 🧩 Costo in cicli di clock per **ogni vettore**: $N+1+N=2N+1$ (le slide non lo scrivono, ma lo si ricava sommando le tre fasi: $N$, $1$, $N$).

### Un sistema sequenziale complesso (pp.76–79, slide 76–79)

Sistema pipelined con tre registri (rosa) e due blocchi combinatori $A$ e $B$ fra di essi. Per renderlo testabile si usano **registri di scan**: il segnale di *modo* (non riportato in figura) è comune ai tre registri; lo scan-in del registro $k$-esimo è collegato allo scan-out del registro $(k+1)$-esimo (come in figura).

![[lez014-testing-p76-pipeline-con-scan.png]]

Complessivamente servono **solo tre pin aggiuntivi** (modo, scan-in, scan-out), **indipendentemente dalla complessità del sistema** (p.77).

**Test del blocco combinatorio $B$ (p.78),** dopo aver calcolato preventivamente i vettori di test:

- **prima fase (test-mode):** introduco serialmente i bit del vettore di test attraverso l'ingresso scan-in; l'operazione può richiedere una **latenza notevole**, a seconda del numero di registri di scan da attraversare per raggiungere l'ingresso di $B$;
- **seconda fase (normal-mode):** con un ciclo di clock in modalità normale catturo l'uscita del blocco $B$;
- **terza fase (test-mode):** leggo serialmente i bit corrispondenti alle uscite di $B$ dall'uscita scan-out; anche qui la latenza può essere notevole.

**Scan parziale (p.79).** In test-mode **tutti i registri** si riconfigurano come un **lunghissimo registro a scorrimento**: i tempi di test si allungano per la latenza necessaria a introdurre gli ingressi e leggere le uscite. Nello **scan parziale** si raggruppano i registri in **due sottoinsiemi** con una **catena di scan differente** per ciascuno. Si dimezza il tempo di testing ma aumentano i pin aggiuntivi: due scan-in e due scan-out, mentre il pin di modo può restare unico.

---

## 4. Built-in Self Test, BIST (pp. 80–95)

### L'idea (pp.80–81, slide 80–81)

✍️ Appunti a mano di p.80: «nasce dall'esigenza di un continuous testing, ovvero di controllare il circuito durante il funzionamento indipendentemente dal controllo umano» (lettura approssimata).

Il **BIST** permette ai blocchi di **testarsi da soli**:

- un **generatore pseudo-random** produce gli ingressi del dispositivo sotto test (**DUT**);
- un **signature analyzer** combina le uscite in una **firma** (signature);
- con alta probabilità il blocco è privo di guasti se **produce la firma attesa**; la firma attesa è pre-calcolata e un **comparatore** dà come esito *pass* o *fail*.

![[lez014-testing-p81-bist-schema.png]]
*p.81: generatore pseudo-random → DUT → signature analyzer → comparatore con la firma attesa (pre-calcolata) → pass o fail.*

✍️ Appunti a mano di p.81: «deve generare una signature rappresentativa di ciò che gli arriva in input» (accanto al signature analyzer).

### Il generatore pseudo-random: l'LFSR (pp.82–86, slide 82–86)

Un **linear feedback shift register (LFSR)** è un registro a scorrimento con una **rete di XOR** che pilota il primo elemento. A seconda del numero e della posizione delle XOR si ottengono sequenze di lunghezza diversa. La sequenza più lunga ottenibile con $N$ registri ha lunghezza **$2^N-1$**.

![[lez014-testing-p82-lfsr-generale.png]]
*p.82: LFSR generico con coefficienti $c_1,\dots,c_{n-1}$ e $c_n=1$ (ogni coefficiente indica se l'uscita del registro corrispondente entra nelle XOR).*

✍️ Appunti a mano di p.82: «campi di Galois ⇒ a base matematica, generano i numeri pseudo-casuali»; «periodo di ripetizione è quello massimo possibile $2^N-1$».

**LFSR con lunghezza massima (p.83), $N=3$.** La lunghezza della sequenza è $7$. Lo stato $Q_0=0,\ Q_1=0,\ Q_2=0$ **deve essere evitato**: se l'LFSR si trova in questo stato vi rimane indefinitamente.

![[lez014-testing-p83-lfsr-3-bit.png]]

**La sequenza a partire da 111 (p.84).** Con stato iniziale $111$ i registri passano per:

| clock | $Q_0$ | $Q_1$ | $Q_2$ | $Q_0Q_1Q_2$ (valore) |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 7 |
| 2 | 0 | 1 | 1 | 3 |
| 3 | 0 | 0 | 1 | 1 |
| 4 | 1 | 0 | 0 | 4 |
| 5 | 0 | 1 | 0 | 2 |
| 6 | 1 | 0 | 1 | 5 |
| 7 | 1 | 1 | 0 | 6 |
| 8 | 1 | 1 | 1 | 7 (si ripete) |

La lunghezza della sequenza è $7=2^3-1$.

> 🧩 Come si ricavano le righe: $D_0=Q_1\oplus Q_2$ (le due XOR della figura), poi ogni elemento prende il valore del precedente: $Q_1\leftarrow Q_0$, $Q_2\leftarrow Q_1$. Da $111$: $D_0=1\oplus1=0\Rightarrow$ nuovo stato $(0,\ 1,\ 1)$ ✔ (riga 2). Da $011$: $D_0=1\oplus1=0\Rightarrow(0,0,1)$ ✔. Da $001$: $D_0=0\oplus1=1\Rightarrow(1,0,0)$ ✔. Da $100$: $D_0=0\oplus0=0\Rightarrow(0,1,0)$ ✔. Da $010$: $D_0=1\oplus0=1\Rightarrow(1,0,1)$ ✔. Da $101$: $D_0=0\oplus1=1\Rightarrow(1,1,0)$ ✔. Da $110$: $D_0=1\oplus0=1\Rightarrow(1,1,1)$ ✔, e il ciclo si chiude. Gli stati toccati sono tutti i $2^3-1=7$ stati non nulli. Lo stato $000$ dà $D_0=0\oplus0=0$ e resta fermo: per questo va evitato.

**Polinomio caratteristico (p.85).** La configurazione di XOR si rappresenta con un **polinomio caratteristico**. Per l'LFSR a 3 bit visto sopra è

$$
1+x^2+x^3
$$

e indica che gli ingressi delle XOR sono presi **dopo il secondo e il terzo registro** (cioè $Q_1$ e $Q_2$).

**Polinomi a lunghezza massima (p.86).** La tabella indica, per ciascun numero $N$ di registri, i polinomi che danno sequenze a lunghezza massima $2^N-1$:

| $N$ | Polinomio |
|---|---|
| 3 | $1+x^2+x^3$ |
| 4 | $1+x^3+x^4$ |
| 5 | $1+x^3+x^5$ |
| 6 | $1+x^5+x^6$ |
| 7 | $1+x^6+x^7$ |
| 8 | $1+x^1+x^6+x^7+x^8$ |
| 9 | $1+x^5+x^9$ |
| 15 | $1+x^{14}+x^{15}$ |
| 16 | $1+x^4+x^{13}+x^{15}+x^{16}$ |
| 23 | $1+x^{18}+x^{23}$ |
| 24 | $1+x^{17}+x^{22}+x^{23}+x^{24}$ |
| 31 | $1+x^{28}+x^{31}$ |
| 32 | $1+x^{10}+x^{30}+x^{31}+x^{32}$ |

Esempio della slide: LFSR a 8 bit a lunghezza massima, polinomio $1+x^1+x^6+x^7+x^8$ (le XOR prendono le uscite dei registri 1, 6, 7 e 8).

![[lez014-testing-p86-lfsr-8-bit.png]]
*p.86: l'LFSR a 8 bit a lunghezza massima, polinomio $1+x^1+x^6+x^7+x^8$; la tabella dei polinomi (Table 11.8 del testo da cui è tratta) è riportata sopra.*

### Il signature analyzer (pp.87–88, slide 87–88)

Usa ancora un LFSR, con una **porta XOR addizionale** nel primo stadio del registro a scorrimento, dove entra la sequenza da analizzare ($IN$).

![[lez014-testing-p87-signature-analyzer.png]]

Al termine della sequenza di ingresso il contenuto del registro $Q_0Q_1Q_2$ è la **firma** della sequenza:

- se la sequenza d'ingresso e il registro di firma sono sufficientemente lunghi, è **improbabile** (sebbene non impossibile) che due sequenze diverse producano la stessa firma;
- se la sequenza viene da un circuito da testare, **un guasto nel circuito modifica la sequenza**, e quindi la firma rispetto a quella del circuito corretto.

> 🧩 Dalla figura il signature analyzer a 3 bit ha $D_0=IN\oplus Q_0\oplus Q_2$, $D_1=Q_0$, $D_2=Q_1$ (le XOR prendono $Q_0$ e $Q_2$): con la convenzione della p.85 il suo polinomio è $1+x+x^3$.

### Esempio di BIST (pp.89–91, slide 89–91)

![[lez014-testing-p89-bist-esempio-circuito.png]]
*p.89: LFSR1 (generatore), il circuito sotto test (CUT) con il guasto $F1$ stuck-at-1, LFSR2 (signature analyzer).*

- **LFSR1** genera una sequenza di lunghezza $7$ ed è inizializzato a $100$ ($Q_0=1,\ Q_1=0,\ Q_2=0$).
- **LFSR2** è inizializzato a $000$ e calcola la firma dell'uscita.
- Il circuito sotto test ha tre ingressi $A=Q_0$, $B=Q_1$, $C=Q_2$ e uscita $Z$.

> 🧩 Dalla figura: LFSR1 ha $D_0=Q_1\oplus Q_2$ (la stessa del generatore di p.84); l'inverter $U2$ porta $A$ al nodo $F1=\overline A$; $U4=\overline{B\,C}$; $U3=\overline{F1\,B}$; $U5$ è la NAND di $U4$ e $U3$:
> $$Z=\overline{\overline{BC}\cdot\overline{F1\,B}}=BC+F1\,B=B\,(C+F1)=B\,(C+\overline A)$$
> LFSR2 ha $E_0=IN\oplus R_0\oplus R_2$ con $R_1\leftarrow R_0$, $R_2\leftarrow R_1$.

**Firma corretta (p.90).** Si fa avanzare LFSR1 per 7 stati (dalla riga 1 alla riga 7 della tabella) e a ogni colpo di clock $Z$ entra nel registro di firma. La riga 8 mostra il contenuto finale di $R_0R_1R_2$.

| Riga | $Q_0Q_1Q_2$ | $Z$ | $R_0R_1R_2$ |
|---|---|---|---|
| 1 | 1 0 0 | 0 | 0 0 0 |
| 2 | 0 1 0 | 1 | 0 0 0 |
| 3 | 1 0 1 | 0 | 1 0 0 |
| 4 | 1 1 0 | 0 | 1 1 0 |
| 5 | 1 1 1 | 1 | 1 1 1 |
| 6 | 0 1 1 | 1 | 1 1 1 |
| 7 | 0 0 1 | 0 | 1 1 1 |
| 8 | 1 0 0 | 0 | **0 1 1** |

**Firma corretta: $011$.**

✍️ Appunti a mano di p.90: «la firma attesa posso calcolarla già in fase di test» (lettura approssimata; accanto alla tabella).

**Sistema con guasto (p.91).** Il nodo $F1$ è bloccato a 1 (**stuck-at-1**).

| Riga | $Q_0Q_1Q_2$ | $Z$ (con guasto) | $R_0R_1R_2$ |
|---|---|---|---|
| 1 | 1 0 0 | 0 | 0 0 0 |
| 2 | 0 1 0 | 1 | 0 0 0 |
| 3 | 1 0 1 | 0 | 1 0 0 |
| 4 | 1 1 0 | **1** (sano: 0) | 1 1 0 |
| 5 | 1 1 1 | 1 | 0 1 1 |
| 6 | 0 1 1 | 1 | 0 0 1 |
| 7 | 0 0 1 | 0 | 0 0 0 |
| 8 | 1 0 0 | 0 | **0 0 0** |

**Firma del sistema guasto: $000$**, diversa da $011$: il guasto viene scoperto.

> 🧩 Verifica passaggio per passaggio. **Uscite $Z$:** con $Z=B(C+\overline A)$ sugli stati di LFSR1 nell'ordine $100,010,101,110,111,011,001$ si ottiene
> $$Z=0,\ 1,\ 0,\ 0,\ 1,\ 1,\ 0$$
> (per $010$: $B=1$, $C+\overline A=0+1=1\Rightarrow Z=1$; per $110$: $B=1$, $C+\overline A=0+0=0\Rightarrow Z=0$; per $111$: $B=1$, $C=1\Rightarrow Z=1$; per $011$: $B=1,C=1\Rightarrow1$; negli altri $B=0\Rightarrow Z=0$) ✔ come nella colonna $Z$ della slide. Con $F1=1$: $Z=B(C+1)=B$, cioè $Z=0,1,0,\mathbf1,1,1,0$: **l'unico stato in cui differisce è $110$**, perché è l'unico con $B=1$ e $C+\overline A=0$.
>
> **Firma, passo per passo.** Ogni riga produce la successiva con $R_0'=Z\oplus R_0\oplus R_2$, $R_1'=R_0$, $R_2'=R_1$. *Sistema sano:*
>
> | da riga | $Z$ | $R_0R_1R_2$ | $R_0'=Z\oplus R_0\oplus R_2$ | nuovo $R_0R_1R_2$ |
> |---|---|---|---|---|
> | 1 | 0 | 000 | $0\oplus0\oplus0=0$ | 000 |
> | 2 | 1 | 000 | $1\oplus0\oplus0=1$ | 100 |
> | 3 | 0 | 100 | $0\oplus1\oplus0=1$ | 110 |
> | 4 | 0 | 110 | $0\oplus1\oplus0=1$ | 111 |
> | 5 | 1 | 111 | $1\oplus1\oplus1=1$ | 111 |
> | 6 | 1 | 111 | $1\oplus1\oplus1=1$ | 111 |
> | 7 | 0 | 111 | $0\oplus1\oplus1=0$ | **011** |
>
> *Sistema guasto* (solo $Z$ della riga 4 cambia: $1$):
>
> | da riga | $Z$ | $R_0R_1R_2$ | $R_0'=Z\oplus R_0\oplus R_2$ | nuovo $R_0R_1R_2$ |
> |---|---|---|---|---|
> | 1 | 0 | 000 | 0 | 000 |
> | 2 | 1 | 000 | 1 | 100 |
> | 3 | 0 | 100 | $0\oplus1\oplus0=1$ | 110 |
> | 4 | **1** | 110 | $1\oplus1\oplus0=0$ | 011 |
> | 5 | 1 | 011 | $1\oplus0\oplus1=0$ | 001 |
> | 6 | 1 | 001 | $1\oplus0\oplus1=0$ | 000 |
> | 7 | 0 | 000 | 0 | **000** |
>
> Entrambe le colonne coincidono con quelle delle slide ✔: firme $011$ (sano) e $000$ (guasto).

### L'aliasing (pp.92–94, slide 92–93)

Esiste una **piccola probabilità** che un circuito guasto produca la **stessa firma** del circuito corretto: è l'**aliasing** (o **mascheratura dell'errore**).

**Stima nell'esempio (p.92).** La sequenza d'ingresso al signature analyzer è lunga $7$ bit, la firma è di $3$ bit.

- Esistono $2^7=128$ possibili sequenze di 7 bit; si ipotizza che $1$ sia prodotta dal circuito funzionante e $127$ dal circuito guasto.
- Le possibili firme sono $2^3=8$.
- In media ci saranno $128/8=16$ sequenze di ingresso che producono la **stessa firma**; in particolare 16 sequenze producono la firma corretta: **1** prodotta dal circuito funzionante e **15** da circuiti guasti (aliasing).

**Formula (p.94, slide 93).** 

$$
\text{Prob. di aliasing}=\frac{\text{n. di sequenze prodotte da circuiti guasti che generano la firma corretta}}{\text{n. di sequenze prodotte da circuiti guasti}}
$$

Nell'esempio: $\dfrac{15}{127}=0.118$. In generale, con $L$ la lunghezza della sequenza d'ingresso e $R$ la lunghezza del registro di firma:

> 🧮 $$\text{Prob. di aliasing}=\frac{2^{(L-R)}-1}{2^{L}-1}$$

Per $L\gg1$: $\text{Prob. di aliasing}\approx2^{-R}$. Per esempio, con $R=16$: $2^{-16}=0.0000152$. ✍️ Appunti a mano di p.94: «$L$ sufficientemente grande ⇒ posso rendere [la probabilità] piccola a piacimento» (la slide ha anche la scritta «Piccola a piacimento la probabilità»).

> ⚠️ Contraddizione: a p.94 la slide scrive che «$L$ è il numero di sequenze di ingresso», ma dalle formule ($2^L$ sequenze totali, e $L=7$ nell'esempio di p.92) $L$ è la **lunghezza in bit della sequenza**, e le sequenze possibili sono $2^L$. Si è usato questo secondo significato.

> 🧩 Derivazione della formula. Si suppone che le $2^L$ sequenze di $L$ bit si distribuiscano **uniformemente** sulle $2^R$ firme possibili: a ciascuna firma corrispondono $2^L/2^R=2^{L-R}$ sequenze. La firma corretta è quella prodotta dalla sequenza corretta, quindi fra le $2^{L-R}$ sequenze che la producono **una** è la corretta e le restanti $2^{L-R}-1$ sono sequenze di circuiti guasti che la riproducono. Le sequenze di circuiti guasti sono tutte le altre, $2^L-1$. Rapporto:
> $$\frac{2^{L-R}-1}{2^{L}-1}$$
> **Numeri** (esempio $L=7$, $R=3$): $\dfrac{2^{4}-1}{2^{7}-1}=\dfrac{15}{127}=0.118$. **Limite** $L\gg1$: $2^{L-R}-1\approx2^{L-R}$ e $2^L-1\approx2^L$, quindi il rapporto vale $2^{L-R}/2^{L}=2^{-R}$; con $R=16$ si ha $2^{-16}=1.526\cdot10^{-5}$ ✔ (la slide scrive $0.0000152$). **Sanity check:** la probabilità decresce di un fattore $2$ per ogni bit di registro in più.

**Gli appunti a mano di p.93.** La pagina di quaderno ripete il ragionamento con la notazione $m_i$:

- «$m_i$ bit sull'ingresso → $2^{m_i}-1$ = sequenza in uscita dell'LFSR»;
- «le sequenze ottenibili sono $2^{2^{m_i}-1}$, di cui 1 è corretta ⇒ le altre sono sbagliate»;
- «il numero di possibili firme sono $2^{m_i}$ firme ⇒ se ho $2^{m_i}$ prodotti da $2^{2^{m_i}-1}$ casi ⇒ aliasing esiste»;
- «le $2^{m_i}$ sono uniformi fra le $2^{2^{m_i}-1}$ possibili firme»;
- «$\dfrac{2^{2^{m_i}-1}}{2^{m_i}}$ = è il numero di sequenze che portano in aliasing».

![[lez014-testing-p93-appunti-aliasing.png]]
*p.93: appunti a mano sull'aliasing.*

> 🧩 Con $m_i=3$ si ha $L=2^3-1=7$ bit e $R=3$: le sequenze possibili sono $2^7=128$, le firme $2^3=8$, e $128/8=16$ sono le sequenze per firma (di cui 1 corretta e 15 in aliasing), cioè gli stessi numeri di p.92.

### Signature analyzer con più ingressi (p.95, slide 94)

![[lez014-testing-p95-signature-analyzer-multi-ingresso.png]]

Il signature analyzer precedente ha **un solo ingresso** e va bene per circuiti con una singola uscita. Il signature analyzer con più ingressi ha un ingresso $in[k]$ per ciascun stadio (un ingresso per ciascuna XOR $xor\_i1,\ xor\_i2,\ xor\_i3$). Se gli ingressi fossero solo due si potrebbe **eliminare $xor\_i3$**.

---

## Domande aperte

- ❓ **p.71, scan-out del test del registro:** la slide dice che con nessun nodo bloccato si osservano «$N$ zeri seguiti da $N$ uni». Gli $N$ uni sono quelli appena immessi con $S=1$; gli $N$ zeri precedenti sono il contenuto di partenza del registro, che si suppone a $0$ (per esempio dopo un reset): la slide non lo dice, e senza questa ipotesi i primi $N$ bit osservati sarebbero arbitrari (v. 🧩 nel testo).
- ❓ **pp.47–49, $Y$ SA0:** l'elenco della slide ha $\{0010\}\{0110\}\{1010\}$ al posto di $\{0000\}\{0100\}\{1000\}$ (v. ⚠️ nel testo); non altera la selezione finale dei 5 vettori.
- ❓ **p.93:** nelle note a mano non è chiaro cosa indichi $m_i$ ($L=2^{m_i}-1$ e $R=m_i$ sono ricavati dai numeri dell'esempio, $L=7$ e $R=3$).
- ❓ **p.56:** la slide «Test IDDQ» contiene solo il titolo (la spiegazione è nelle slide successive).
- ❓ **Letture incerte degli appunti a mano:** p.4 (primo rigo), p.10 (sull'incidenza del testing sulla progettazione), p.17 («polisilicio è troppo in basso»), p.18 («coprire la presenza dell'errore…»), p.80 e p.90 (ultima parte).

## Per l'esame

- 🎯 **Regola del 10:** perdita $x$ (chip), $10x$ (scheda), $100x$ (sistema), $1000x$ (campo): il testing va fatto il prima possibile.
- 🎯 **Test esaustivo:** $t_{test}=2^n/f$, esponenziale in $n$, quindi inutilizzabile; servono i **modelli di guasto** e le **ipotesi semplificative** (solo stuck-at-0/1, guasto singolo: da $3^K$ a $1+2K$ casi).
- 🎯 **Algoritmo dei vettori di test:** manifestazione (controllabilità), propagazione (osservabilità: altri ingressi a non-controllo, $0$ per OR/NOR e $1$ per AND/NAND), consistenza. Esempio $e=\overline a,\ f=b+c,\ g=ef,\ y=gd$: 3 vettori $(1,0,0,0),(1,1,1,0),(1,1,1,1)$ per il $100\%$.
- 🎯 **Fault coverage** e **fault simulation** ($2K$ simulazioni); un guasto stuck-off rende combinatorio il circuito sequenziale.
- 🎯 **Circuiti ridondanti** $\Rightarrow$ guasti non testabili; esempio carry-skip con $BP$ stuck-at-0 (rendere visibili i $BP$).
- 🎯 **Controllabilità/osservabilità:** multiplexer di test, costo in hardware (cammino critico) e pin.
- 🎯 **IDDQ:** basta la manifestazione, testa anche ridondanze e bridge; svantaggi: leakage, transitori, lentezza, blocchi con potenza statica.
- 🎯 **Scan:** registro di scan = flip-flop con multiplexer ($modo$, scan-in), tre pin in più; test in 3 fasi (carico serialmente $N$ cicli, 1 ciclo normale, scarico $N$ cicli); scan parziale dimezza il tempo ma aumenta i pin.
- 🎯 **BIST:** LFSR $2^N-1$ stati (stato nullo vietato), polinomio caratteristico, signature analyzer, firma corretta $011$ e guasta $000$ nell'esempio; **aliasing** $\dfrac{2^{L-R}-1}{2^L-1}\approx2^{-R}$.

_Aggiornato: 2026-12-04 — ingest di Lez014-testing.pdf_
