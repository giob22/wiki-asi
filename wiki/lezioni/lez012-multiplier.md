---
tipo: lezione
file_raw: "Lez012-multiplier.pdf"
lezione: 16
pagine: "1-48"
---

# Lezione 16 — Moltiplicatori

> PDF: [[Lez012-multiplier.pdf]] (48 slide, nessuna pagina a mano). Il numero di pagina del PDF coincide con quello stampato sulle slide (p.2 = slide 2). Le figure estratte sono in `raw/assets/lez012-multiplier-p*`.

La lezione è il seguito di [[lez011-adder]]: lì si è visto **come sommare** in modo veloce, qui si usano i sommatori per **moltiplicare**. Una moltiplicazione binaria è una **somma di prodotti parziali**, quindi il problema è sommare molti addendi in poco tempo. Le architetture della lezione cambiano il **modo di sommarli**:

- **array multiplier** (a matrice), con il riporto che si propaga lungo le righe: ritardo $(3N-2)\,t_B$;
- **array carry-save**, con il riporto mandato alla riga sotto e un addizionatore finale (**VMA**): ritardo $N\,t_B + t_{VMA}$;
- **moltiplicatore-accumulatore (MAC)** e **moltiplicatori pipelined**;
- **numeri con segno** (complemento a 2);
- **moltiplicatori veloci ad albero**, **Wallace** e **Dadda**: ritardo $k\,t_{fa} + t_{VMA}$ con $k\propto\log_{3/2}N$;
- **recoding di Booth**, che dimezza il numero di prodotti parziali.

**Simboli.** $N$ è il numero di bit di ciascun operando (le slide a volte scrivono $n$). $t_B$ (p.10, 14; $T_b$ a p.6) è il ritardo di una **cella** dell'array, cioè di un AND più un full-adder. $t_{fa}$ è il ritardo di un full-adder, $t_{ha}$ quello di un half-adder, $t_{VMA}$ quello dell'addizionatore finale (Vector Merging Adder). $t_q$ e $t_s$ (p.14) sono il clock-to-q e il setup dei registri, v. [[lez010-timing]].

---

## 1. La moltiplicazione binaria (pp. 2–3)

### L'algoritmo elementare (p.2, slide 2)

La slide moltiplica $101010$ (moltiplicando, $42$) per $1011$ (moltiplicatore, $11$):

![[lez012-multiplier-p2-moltiplicazione-binaria.png]]
*p.2: moltiplicando, moltiplicatore, quattro prodotti parziali e risultato.*

Si scorrono i bit del moltiplicatore da destra a sinistra. Per ogni bit si scrive un **prodotto parziale**: se il bit vale 1 è una copia del moltiplicando, se vale 0 è tutto zero. Ogni prodotto parziale è **spostato di una posizione a sinistra** rispetto al precedente. La somma dei prodotti parziali è il **risultato**.

> 🧩 Verifica numerica, passaggio per passaggio:
>
> | Bit del moltiplicatore | Prodotto parziale | Spostamento | Valore |
> |---|---|---|---|
> | $b_0=1$ | $101010$ | 0 | $42$ |
> | $b_1=1$ (evidenziato sulla slide) | $101010$ | 1 | $42\cdot2=84$ |
> | $b_2=0$ | $000000$ | 2 | $0$ |
> | $b_3=1$ | $101010$ | 3 | $42\cdot8=336$ |
>
> $$42+84+0+336=462=111001110_2\qquad(=42\cdot11)$$
> Coincide con il risultato della slide, $111001110$.

### Dimensioni (p.3, slide 3)

- Due operandi a $N$ bit danno un risultato a **$2N$ bit**.
- Servono **$N^2$ porte AND a due ingressi** per calcolare i prodotti parziali: il prodotto parziale $a_i b_j$ è un AND.
- I prodotti parziali devono poi essere **sommati fra loro** per ottenere il prodotto. Il costo del moltiplicatore è quasi tutto in questa somma.

> 🧩 Perché $2N$ bit bastano: il prodotto massimo è $(2^N-1)^2=2^{2N}-2^{N+1}+1<2^{2N}$.

---

## 2. L'array multiplier (pp. 4–8)

### Struttura (p.4, slide 4)

Il moltiplicatore a matrice (*array multiplier*) **realizza in hardware l'algoritmo elementare** della moltiplicazione. La figura è per $N=3$ ($a_2a_1a_0\times b_2b_1b_0$, uscite $y_5\dots y_0$):

![[lez012-multiplier-p4-array-multiplier-struttura.png]]
*p.4: matrice di 3×3 celle; a sinistra, la tabella dei prodotti parziali $a_ib_j$.*

- Le celle su una **stessa riga** sono pilotate da un medesimo ingresso $a_i$.
- Le celle su una **stessa diagonale** sono pilotate da un medesimo $b_j$.

### La cella (p.5, slide 5)

![[lez012-multiplier-p5-array-multiplier-cella.png]]
*p.5: struttura interna di ogni cella: AND, full-adder, ingressi $a_i$, $b_j$, $C_{in}$, uscite $C_{out}$ e $S$.*

- Ogni cella include una **AND** per il prodotto parziale e un **full-adder** per sommarlo agli altri.
- Il **riporto si propaga orizzontalmente**. Al termine di una riga si trasmette alla riga sottostante.

### Il ritardo (p.6, slide 6)

![[lez012-multiplier-p6-array-multiplier-cammino-critico.png]]
*p.6: il cammino critico (tratteggiato): tutta la prima riga, poi in verticale, poi tutta l'ultima riga.*

Il ritardo di ogni cella è $t_B$. Il cammino critico:
1. attraversa **tutta la prima riga** ($N$ celle);
2. si propaga **in verticale** attraverso $N-2$ righe;
3. si propaga **in orizzontale sull'ultima riga**, attraverso $N$ celle.

> 🧮 $$T=(3N-2)\,t_B$$

Esistono **più cammini con il medesimo ritardo**.

> 🧩 Derivazione, **contando le celle attraversate**:
> $$
> \begin{aligned}
> T &= \big(N\big)\,t_B + \big(N-2\big)\,t_B + \big(N\big)\,t_B && \text{prima riga, righe intermedie, ultima riga}\\
> &= (3N-2)\,t_B && \text{somma dei tre termini}
> \end{aligned}
> $$
> Verifica con $N=3$ (la matrice della figura): $3+1+3=7=3\cdot3-2$ celle. Con $N=4$ (p.8): $4+2+4=10$ celle.

### Un'analisi più accurata (p.7, slide 7)

![[lez012-multiplier-p7-array-multiplier-semplificato.png]]
*p.7: la stessa matrice di p.6 con il cammino evidenziato.*

La slide osserva che l'analisi precedente è **semplificata**:
- nella **prima riga non si genera alcun riporto** (non serve nessun full-adder);
- in altre celle si sommano **solo due contributi**, e si possono usare **half-adder**.

### L'array 4×4 con HA e FA (p.8, slide 8)

![[lez012-multiplier-p8-array-multiplier-4x4-ha-fa.png]]
*p.8: array $4\times4$: le AND per i prodotti parziali $X_iY_j$, le celle HA e FA, le uscite $Z_0\dots Z_7$.*

La figura mostra le porte AND ($X_i$ con $Y_j$) e la matrice delle celle sommatrici, con le uscite $Z_0\dots Z_7$ (le uscite $Z_0$, $Z_1$, $Z_2$ escono dalla colonna di destra, $Z_3\dots Z_7$ dall'ultima riga). Le tre righe di celle sono, dall'alto in basso:
- riga 1: $HA,\ FA,\ FA,\ HA$;
- riga 2 (in grigio sulla slide): $FA,\ FA,\ FA,\ HA$;
- riga 3: $FA,\ FA,\ FA,\ HA$ (la cella più a sinistra produce $Z_7$).

> 🧩 Conteggio (mio, verificabile sulla figura). Con $N=4$ i prodotti parziali sono $N^2=16$ bit e il risultato ne ha 8. Ogni full-adder prende 3 bit e ne restituisce 2 (sommo e riporto), quindi **toglie un bit**. L'half-adder prende 2 bit e ne restituisce 2, quindi non ne toglie. Per passare da 16 a 8 bit servono $16-8=8$ full-adder, e infatti nella figura ce ne sono $8$ (due nella riga 1, tre ciascuna nelle righe 2 e 3), più $4$ half-adder, per un totale di $12=N(N-1)$ celle.

> ❓ La slide non dice perché la seconda riga è in grigio (probabilmente solo per evidenziare una riga tipica).

---

## 3. L'array multiplier carry-save (pp. 9–10)

### L'idea (p.9, slide 9)

![[lez012-multiplier-p9-carry-save-struttura.png]]
*p.9: array carry-save, con il VMA in basso.*

Per ridurre il ritardo si usa la **tecnica carry-save** per sommare i prodotti parziali (v. anche [[lez011-adder]], §10): **il riporto di ogni cella viene inviato alla cella sottostante**, invece che alla cella adiacente. Le celle elementari sono quelle di p.5. Poiché i riporti non sono propagati, **serve un addizionatore finale** (**Vector Merging Adder, VMA**) che li somma alle somme.

### Il ritardo (p.10, slide 10)

![[lez012-multiplier-p10-carry-save-ritardo.png]]
*p.10: il cammino critico (in arancione): una diagonale dell'array e poi il VMA.*

> 🧮 $$t_p=n\cdot t_B+t_{VMA}$$

- Se il **VMA è a propagazione del riporto**: $t_{VMA}\simeq n\,t_B$, quindi $t_p\simeq 2\,n\,t_B$.
- Con un **VMA carry-look-ahead**: $t_p\simeq n\,t_B$.
- **La struttura carry-save è preferibile** all'array multiplier (che ha $3N-2\simeq 3N$ celle sul cammino critico).

> 🧩 Perché si risparmia. Nell'array ordinario il riporto percorre in orizzontale **tutta l'ultima riga** ($N\,t_B$), in aggiunta a una discesa di circa $2N\,t_B$. Nel carry-save il riporto scende di una riga alla volta insieme alla somma e non fa mai strada orizzontale: resta una **sola discesa** di circa $N\,t_B$ e il costo della propagazione compare **una volta**, nel VMA. Rimpiazzando l'ultima riga con un VMA veloce (look-ahead, $\propto\log N$, v. [[lez011-adder]]) quel termine diventa trascurabile.

> 🧩 Coerenza con p.36. Per $N=5$ la slide di p.36 scrive $T_p=3\,t_{fa}+t_{ha}+t_{VMA}$: sono $4=N-1$ livelli di celle (la prima riga ha gli half-adder), compatibili con l'approssimazione $\simeq N\,t_B$ di p.10.

---

## 4. Il moltiplicatore-accumulatore, MAC (p.11, slide 11)

Il MAC **realizza direttamente la funzione $y=A\cdot B+C$**.

![[lez012-multiplier-p11-mac.png]]
*p.11: l'array carry-save con gli ingressi $c_0\dots c_5$ al posto dei collegamenti a massa; il VMA produce $y_5\dots y_3$.*

> 🧩 Lettura della figura (mia, confronto con p.9–10). Nel moltiplicatore di p.9 alcuni ingressi delle celle del bordo sono **collegati a massa** (zero). Nel MAC gli stessi ingressi ricevono i bit di $C$: $c_0,c_1,c_2$ in testa alla prima riga, $c_3$ e $c_4$ sul lato sinistro delle righe, $c_5$ direttamente nel VMA. Ogni bit entra dove il suo peso è lo stesso, quindi **l'addendo $C$ si somma senza aggiungere né celle né ritardo** (le celle c'erano già e sommavano zero).

---

## 5. I moltiplicatori pipelined (pp. 12–14)

### Perché si usa il pipelining (p.12, slide 12)

I moltiplicatori sono il **«collo di bottiglia»** in molte applicazioni di **digital signal processing**, in cui il requisito di funzionamento in real-time impone **vincoli stringenti al periodo del clock**. La tecnica di pipelining **spezza il cammino critico con l'introduzione di registri ausiliari** e viene spesso usata nei moltiplicatori ad alte prestazioni. Il pipelining è quello visto in [[lez010-timing]].

### Dove si taglia (p.13, slide 13)

![[lez012-multiplier-p13-pipelined-registri.png]]
*p.13: la figura è un MAC; le linee tratteggiate sono le sezioni di taglio, i punti $\bullet$ i registri di pipelining.*

Bisogna individuare le **sezioni lungo le quali tagliare il ritardo combinatorio**, inserendo i **registri di pipelining**, indicati con dei punti ($\bullet$). Ogni linea tratteggiata attraversa tutti i fili della matrice: su ciascun filo c'è un registro. I fili dei **dati ancora da usare** ($a_i$, $b_j$, $c_i$) hanno anch'essi un registro a ogni taglio, perché devono arrivare alla riga successiva con lo stesso ritardo dei dati già calcolati. Le linee blu sono l'ingresso e l'uscita. In basso a destra la slide riporta la dicitura «F-F (dipendenti dalla latenza del VMA pipelined)»: sono i flip-flop in numero legato alla latenza del VMA.

### Il periodo del clock (p.14, slide 14)

![[lez012-multiplier-p14-pipelined-vma.png]]
*p.14: caso in cui il VMA sia a sua volta pipelined, con un livello di pipelining.*

La figura considera il caso in cui **il VMA sia esso stesso pipelined**, con un livello di pipelining. Il periodo del clock deve soddisfare:

- un livello di pipelining **fra un blocco ed il successivo** (cioè dopo ogni riga di celle):
$$T_{ck}\ge t_q+t_s+\max(t_B,\ t_{VMA})$$
- un livello di pipelining **ogni due blocchi**:
$$T_{ck}\ge t_q+t_s+\max(2\,t_B,\ t_{VMA})$$

> 🧩 Da dove vengono. Il vincolo di base è $T_{ck}\ge t_q+t_{logica}+t_s$ ([[lez010-timing]]): ciò che sta **fra due registri consecutivi** è la logica. Se si taglia dopo ogni riga, fra due registri c'è **una cella** ($t_B$) oppure il VMA ($t_{VMA}$), e il clock deve reggere **la più lenta** delle due: da qui il $\max$. Se si taglia ogni due righe, la logica fra due registri sono **due celle** ($2t_B$). Si risparmiano registri e si allunga il periodo. (Il pipelining non riduce il ritardo di un singolo prodotto, anzi aggiunge latenza di cicli: aumenta la **frequenza** con cui si possono avviare nuove moltiplicazioni.)

---

## 6. I moltiplicatori di numeri con segno (pp. 15–21)

### Il problema (p.15, slide 15)

Si devono moltiplicare due numeri in **complementi alla base** (complemento a 2). L'esempio è a **tre bit**: $A=a_2a_1a_0$ e $B=b_2b_1b_0$, con i **pesi** $(-4)\,(2)\,(1)$ scritti sulla slide sopra i bit di $B$:

$$A=-4a_2+2a_1+a_0,\qquad B=-4b_2+2b_1+b_0$$

![[lez012-multiplier-p15-segno-matrice-3bit.png]]
*p.15: la matrice dei prodotti parziali con i segni $[+]$ e $[-]$ a destra di ogni riga.*

> 🧩 Come nasce la tabella della slide. Il prodotto è la somma di tutti i prodotti $a_ib_j$ con il peso $w_i\,w_j$, dove $w_0=1$, $w_1=2$, $w_2=-4$:
> $$
> \begin{aligned}
> A\cdot B &= a_0b_0+2\,a_0b_1-4\,a_0b_2+2\,a_1b_0+4\,a_1b_1-8\,a_1b_2-4\,a_2b_0-8\,a_2b_1+16\,a_2b_2
> \end{aligned}
> $$
> I **quattro termini con segno meno** sono quelli che contengono **un solo** bit di segno ($a_2$ oppure $b_2$): $-4a_0b_2$, $-8a_1b_2$ (con $b_2$) e $-4a_2b_0$, $-8a_2b_1$ (con $a_2$). Il termine $a_2b_2$ ha segno $+$ perché $(-4)(-4)=+16$. Le slide li raggruppano **a due a due in due righe $[-]$**: $a_1b_2,\ a_0b_2$ nella prima e $a_2b_1,\ a_2b_0$ nella seconda. Le righe $[+]$ sono le tre rimanenti: $a_0b_1,\ a_0b_0$; $a_1b_1,\ a_1b_0$; $a_2b_2$.

### Sottrarre = sommare il complemento a 2 (p.16, slide 16)

![[lez012-multiplier-p16-segno-complemento.png]]
*p.16: i termini con il segno negativo vanno complementati a 2.*

- **Alcuni termini vanno sommati, altri sottratti.**
- Per i termini con il segno negativo si effettua prima il **complemento a 2**, per poi sommarli agli altri termini.
- Il complemento a 2 si ottiene **negando i bit** e **aggiungendo un 1 meno significativo (LSB)**.
- Tutti gli addendi vanno rappresentati sullo **stesso numero di bit dell'uscita** (6 nell'esempio): **estensione del segno**.

### Estensione del segno e termine costante (pp. 17–18, slide 17–18)

![[lez012-multiplier-p17-segno-estensione.png]]
*p.17: la riga con $a_1b_2$ e $a_0b_2$ (e quella con $a_2b_1$, $a_2b_0$) estesa a 6 bit, negata e con il +1 in LSB.*

La riga $0\ a_1b_2\ a_0b_2\ 0\ 0$ è estesa a 6 bit, cioè $y_5y_4y_3y_2y_1y_0=0\,0\,a_1b_2\,a_0b_2\,0\,0$. La negazione bit a bit dà $1\,1\,\overline{a_1b_2}\,\overline{a_0b_2}\,1\,1$ e si somma $0\,0\,0\,0\,0\,1$ (il +1 in LSB). La slide scrive i due addendi uno sotto l'altro, e lo stesso vale per la riga $a_2b_1,\ a_2b_0$.

![[lez012-multiplier-p18-segno-costante.png]]
*p.18: il «fattore correttivo» costante: due volte $110011+000001$.*

> 🧩 Perché compaiono **gli uni**. Se $R$ è una riga a 6 bit con i dati in alcune posizioni e zeri altrove, allora, lavorando **modulo $2^6$**:
> $$-R\equiv(2^6-1-R)+1=\overline R+1\pmod{2^6}$$
> dove $\overline R$ è la negazione bit a bit su tutti i 6 bit. Nelle posizioni **senza dati**, $R$ vale 0 e quindi $\overline R$ vale 1: da qui gli uni costanti. Nelle posizioni **con dati**, $\overline R$ vale il dato negato: da qui le barre $\overline{a_1b_2}$ ecc. La slide separa la parte costante da quella variabile: il termine costante di ciascuna riga è $110011+000001$.

**La somma dei termini costanti** (la slide la calcola a p.18, risultato in blu):

> 🧩 Passaggi (miei), in decimale e modulo $2^6=64$:
> $$
> \begin{aligned}
> &110011_2=51,\quad 000001_2=1\\
> &\underbrace{51+1}_{\text{prima riga}}+\underbrace{51+1}_{\text{seconda riga}}=104\\
> &104-64=40=101000_2 && \text{si scartano i riporti oltre il bit }5
> \end{aligned}
> $$
> Coincide con il risultato della slide, **$1\ 0\ 1\ 0\ 0\ 0$**. Il modulo $2^6$ è lecito perché l'uscita ha 6 bit e il prodotto sta in $[-12,16]\subset[-32,31]$.

### La matrice finale (p.19, slide 19)

![[lez012-multiplier-p19-segno-matrice-finale.png]]
*p.19: a sinistra la matrice di partenza, a destra quella con le righe complementate, le barre e la costante $101000$.*

Dopo aver sostituito le due righe con segno $[-]$ con il loro complemento a 2 (variabile + costante), tutti gli addendi hanno **segno $+$** e la matrice ha 6 righe, ciascuna di 6 colonne $y_5\dots y_0$:

| Riga | $y_5$ | $y_4$ | $y_3$ | $y_2$ | $y_1$ | $y_0$ |
|---|---|---|---|---|---|---|
| 1 | $0$ | $0$ | $0$ | $0$ | $a_0b_1$ | $a_0b_0$ |
| 2 | $0$ | $0$ | $0$ | $a_1b_1$ | $a_1b_0$ | $0$ |
| 3 | $0$ | $0$ | $\overline{a_1b_2}$ | $\overline{a_0b_2}$ | $0$ | $0$ |
| 4 | $0$ | $0$ | $\overline{a_2b_1}$ | $\overline{a_2b_0}$ | $0$ | $0$ |
| 5 | $0$ | $a_2b_2$ | $0$ | $0$ | $0$ | $0$ |
| 6 (costante) | $1$ | $0$ | $1$ | $0$ | $0$ | $0$ |

### Riordino e array con NAND (pp. 20–21, slide 20–21)

![[lez012-multiplier-p20-segno-riordino.png]]
*p.20: «Riordiniamo i termini da sommare»: i termini negati vengono spostati nelle righe che hanno una posizione libera.*

I termini si **riordinano** in modo da occupare le posizioni libere e ridurre le righe da 6 a 4:

| Riga | $y_5$ | $y_4$ | $y_3$ | $y_2$ | $y_1$ | $y_0$ |
|---|---|---|---|---|---|---|
| 1 | $0$ | $0$ | $0$ | $\overline{a_0b_2}$ | $a_0b_1$ | $a_0b_0$ |
| 2 | $0$ | $0$ | $\overline{a_1b_2}$ | $a_1b_1$ | $a_1b_0$ | $0$ |
| 3 | $0$ | $a_2b_2$ | $\overline{a_2b_1}$ | $\overline{a_2b_0}$ | $0$ | $0$ |
| 4 (costante) | $1$ | $0$ | $1$ | $0$ | $0$ | $0$ |

![[lez012-multiplier-p21-segno-array-nand.png]]
*p.21: l'array $3\times3$ con le celle marcate da asterisco (NAND al posto dell'AND) e il VMA con gli ingressi costanti 1.*

La matrice ha la **stessa forma dell'array multiplier senza segno** di p.4: 3 righe di celle (una per ogni $a_i$) più la riga costante. **Le celle con l'asterisco hanno una NAND** al posto dell'AND per calcolare i prodotti parziali: sono quelle in cui compare un termine negato ($\overline{a_0b_2}$, $\overline{a_1b_2}$, $\overline{a_2b_1}$, $\overline{a_2b_0}$), perché $\overline{a\,b}=\text{NAND}(a,b)$. I due uni costanti entrano nel VMA (il bit $y_5$ e il bit $y_3$).

> 🧩 Verifica numerica con due esempi (la costante $101000=40$ è quella che rende giusto il risultato).
>
> | | $A$ | $B$ | termini negati | righe 1+2+3 | + costante | modulo 64 | atteso |
> |---|---|---|---|---|---|---|---|
> | caso 1 | $101=-3$ | $110=-2$ | $\overline{a_0b_2}=0$, $\overline{a_1b_2}=1$, $\overline{a_2b_1}=0$, $\overline{a_2b_0}=1$ | $(0\cdot4+1\cdot2+0)+(1\cdot8+0+0)+(1\cdot16+0\cdot8+1\cdot4)=2+8+20=30$ | $30+40=70$ | $6=000110_2$ | $(-3)(-2)=6$ ✓ |
> | caso 2 | $100=-4$ | $011=3$ | $\overline{a_0b_2}=1$, $\overline{a_1b_2}=1$, $\overline{a_2b_1}=0$, $\overline{a_2b_0}=0$ | $(1\cdot4+0+0)+(1\cdot8+0+0)+(0+0\cdot8+0\cdot4)=12$ | $12+40=52$ | $52=110100_2=-12$ | $(-4)(3)=-12$ ✓ |

---

## 7. I moltiplicatori veloci: il problema (p.22, slide 22)

![[lez012-multiplier-p22-albero-matrice-5x5.png]]
*p.22: la matrice dei prodotti parziali di un moltiplicatore $5\times5$; ogni puntino è un termine $a_ib_j$.*

- Nei moltiplicatori **carry-save**: $T_p=N\,t_B+t_{VMA}$ (p.10).
- Con un **VMA veloce** (carry-look-ahead) **il collo di bottiglia rimane il fattore $N\,t_B$**.
- I **moltiplicatori veloci ad albero** consentono di **ridurre il termine $N\,t_B$**.

**Esempio: moltiplicatore $5\times5$.** La matrice dei prodotti parziali è disegnata con **puntini** che rappresentano i termini $a_ib_j$. L'**altezza** della matrice è il numero massimo di puntini in una colonna, qui **5**.

> 🧩 Le colonne sono i **pesi** $2^0\dots2^8$. Le altezze delle colonne si leggono dalla figura: $1,2,3,4,5,4,3,2,1$ (somma $25=N^2$ puntini), dal peso 0 al peso 8. Gli algoritmi seguenti lavorano per colonne.

---

## 8. Il moltiplicatore di Wallace (pp. 23–29)

**Idea (p.23).** Si **riduce la matrice dei prodotti parziali** usando **full-adder e half-adder** per sommare fra loro **termini dello stesso peso**. Si ripete finché l'altezza della matrice scende a 2: a quel punto i due termini rimasti in ogni colonna vanno al VMA.

### I primi passi (pp. 23–25, slide 23–25)

![[lez012-multiplier-p23-wallace-peso-0-1.png]]
*p.23: colonna di peso 0 (un termine) e colonna di peso 1 (due termini, un half-adder).*

- **Peso 0** (p.23): il termine $a_0b_0$ è l'unico e lo si porta direttamente al livello successivo.
- **Peso 1** (p.23): i due termini di peso 1 sono sommati da un **half-adder**, che produce un bit somma, ancora di peso 1, e un **bit carry di peso 2**. Nella figura l'ellisse rappresenta un half-adder e le sue uscite sono unite da una linea con un taglio centrale.

![[lez012-multiplier-p24-wallace-peso-2.png]]
*p.24: i tre termini di peso 2 sono sommati da un full-adder.*

- **Peso 2** (p.24): i tre termini di peso 2 sono sommati da un **full-adder**, che produce un bit somma di peso 2 e un **carry di peso 3**. L'ellisse più grande è il full-adder, le cui uscite sono unite da una linea (senza taglio).
- **Quando è possibile è meglio usare dei full-adder**, che **riducono il numero dei prodotti parziali (da 3 a 2)**: **full-adder = compressore 3→2**.

![[lez012-multiplier-p25-wallace-peso-3.png]]
*p.25: nella colonna 3 un full-adder somma tre termini; il quarto resta inalterato.*

- **Peso 3** (p.25): si sommano tre prodotti parziali con un full-adder, ottenendo un bit somma di peso 3 e un carry di peso 4. Il **quarto prodotto parziale della colonna 3 resta inalterato**. Dopo il primo passo, in colonna 3 ci sono **tre termini**: il riporto del full-adder della colonna 2, la somma del full-adder della colonna 3 e il prodotto parziale non modificato.

### Il primo livello (p.26, slide 26)

![[lez012-multiplier-p26-wallace-primo-livello.png]]
*p.26: dopo il primo livello l'altezza scende da 5 a 4.*

Si procede allo stesso modo per i bit di peso maggiore. **L'altezza passa da 5 a 4, con 3 half-adder e 5 full-adder.**

### Il secondo e il terzo livello (pp. 27–28, slide 27–28)

![[lez012-multiplier-p27-wallace-secondo-livello.png]]
*p.27: la stessa tecnica sulla nuova matrice: l'altezza passa da 4 a 3.*

![[lez012-multiplier-p28-wallace-terzo-livello.png]]
*p.28: ultimo passo, da 3 a 2; in basso, gli ingressi del VMA e le uscite $y_3\dots y_0$.*

- p.27: la tecnica, applicata alla nuova matrice, porta l'altezza **da 4 a 3**.
- p.28: con un ultimo passo l'altezza passa **da 3 a 2**. Si ottengono i **due ingressi per l'addizionatore finale a 6 bit (VMA)**, oltre ai **4 bit meno significativi del prodotto** ($y_3\dots y_0$).
- Il ritardo di propagazione è
$$t_p=3\,t_{fa}+t_{VMA}$$
con $t_{fa}$ il ritardo di un full-adder e $t_{VMA}$ quello dell'addizionatore finale: tre livelli di compressione, poi il VMA.

> 🧩 **Derivazione dei livelli per colonne** (le slide mostrano le immagini; qui il conteggio). Indico con $h_w$ l'altezza della colonna di peso $w$ e applico a ogni colonna: **FA per ogni terna** di termini, **HA per una coppia rimasta**, i termini isolati passano. I riporti vanno alla colonna $w+1$ e contano nel suo livello successivo:
>
> | Livello | $h_0\dots h_9$ | Altezza | Adder usati |
> |---|---|---|---|
> | 0 (matrice) | $1,2,3,4,5,4,3,2,1,0$ | 5 | — |
> | dopo 1 | $1,1,2,3,3,4,2,2,2,0$ | 4 | HA nelle colonne 1, 4, 7 (**3 HA**); FA nelle colonne 2, 3, 4, 5, 6 (**5 FA**) |
> | dopo 2 | $1,1,1,2,2,3,2,2,2,1$ | 3 | HA nelle colonne 2, 6, 7, 8 (**4 HA**); FA nelle colonne 3, 4, 5 (**3 FA**) |
> | dopo 3 | $1,1,1,1,2,2,2,2,2,2$ | 2 | HA nelle colonne 3, 4, 6, 7, 8 (**5 HA**); FA nella colonna 5 (**1 FA**) |
>
> **Esempio di conteggio, livello 1.** Colonna 4 (5 termini): un FA su 3 termini e un HA sui 2 rimasti, quindi 2 somme. Colonna 5 (4 termini): un FA su 3 termini e 1 termine che passa. Altezza della colonna 5 dopo il livello 1: $\underbrace{1}_{\text{somma FA}}+\underbrace{1}_{\text{isolato}}+\underbrace{2}_{\text{riporti di FA e HA della colonna 4}}=4$ (è la colonna più alta, v. tabella).
>
> **Totali:** $3+4+5=12$ HA e $5+3+1=9$ FA, e le quattro colonne di peso $0,1,2,3$ hanno un solo termine ($y_0\dots y_3$), mentre le sei colonne di peso $4\dots9$ ne hanno due: **VMA a 6 bit**. Coincide con i dati di p.35 (9 FA, 12 HA, VMA a 6 bit) e con il testo di p.28.
>
> **Verifica sul conteggio dei bit:** ogni FA toglie un bit, ogni HA nessuno; partendo da $25$ puntini: $25-9=16=4\ (y_0..y_3)+6\cdot2\ (\text{ingressi del VMA})$ ✓.
>
> **Ipotesi.** Si assume che ogni livello costi al più un $t_{fa}$ (un HA non è più lento di un FA): è l'ipotesi implicita nel $3\,t_{fa}$ della slide. Se un livello usasse solo HA e fosse più veloce, la stima sarebbe pessimistica.

### Quanti livelli servono (p.29, slide 29)

![[lez012-multiplier-p29-wallace-fattore-3-2.png]]
*p.29: da un livello al successivo l'altezza si riduce di un fattore circa $3/2$.*

**Passando da un livello al successivo si riduce l'altezza della matrice di un fattore (circa) $3/2$.** In generale il tempo di propagazione è

> 🧮 $$t_p=k\,t_{fa}+t_{VMA},\qquad k\propto\log_{3/2}(N)$$

> 🧩 Perché $3/2$. Una colonna di $h$ termini si divide in circa $h/3$ terne; ogni full-adder lascia **1 somma nella stessa colonna**, e dalla colonna di destra arrivano **circa $h/3$ riporti** (uno per ogni suo FA). L'altezza nuova è quindi circa $\tfrac h3+\tfrac h3=\tfrac23h$. Dopo $k$ livelli l'altezza è circa $N\,(2/3)^k$; si arriva a 2 quando $(3/2)^k\simeq N/2$, cioè
> $$k\simeq\log_{3/2}(N/2)$$
> Per $N=5$: $\log_{1.5}(2.5)=\ln2.5/\ln1.5\simeq2.26$, e i livelli veri sono 3 (i livelli sono interi, si arrotonda per eccesso).

---

## 9. La successione di Dadda e il moltiplicatore di Dadda (pp. 30–35)

### La successione (pp. 30–31, slide 30–31)

**Idea.** Si guarda la riduzione **dall'ultimo livello verso il primo**. All'ultimo livello l'altezza deve essere $A_0=2$. Al livello precedente l'altezza può essere **al massimo** quella che con un livello si riduce a 2: $A_1=A_0\cdot\tfrac32=2\cdot\tfrac32=3$. Prima ancora: $A_2=A_1\cdot\tfrac32=3\cdot\tfrac32=\tfrac92=4.5$, **non potendo avere un'altezza frazionaria**, $A_2=4$. In generale:

> 🧮 $$A_{n+1}=\lfloor\tfrac32 A_n\rfloor,\qquad A_0=2$$

dove $\lfloor\cdot\rfloor$ è l'arrotondamento per difetto all'intero più vicino.

> 🧩 Passaggi della successione: $A_0=2$; $A_1=\lfloor3\rfloor=3$; $A_2=\lfloor4.5\rfloor=4$; $A_3=\lfloor6\rfloor=6$; $A_4=\lfloor9\rfloor=9$; $A_5=\lfloor13.5\rfloor=13$; $A_6=\lfloor19.5\rfloor=19$; $A_7=\lfloor28.5\rfloor=28$; $A_8=\lfloor42\rfloor=42$; $A_9=\lfloor63\rfloor=63$.

**Successione di Dadda: $2,3,4,6,9,13,\dots$** Se a un certo livello l'altezza è 5, **al passo successivo** deve essere **4**. Questa informazione si sfrutta **per evitare di inserire HA e FA dove non è strettamente necessario**: è il **moltiplicatore di Dadda**.

> 🧩 Quanti livelli servono per una matrice di altezza $N$: il minimo $L$ tale che $A_L\ge N$, cioè il numero di termini della successione **minori di $N$**. Per $N=5$: $2,3,4<5$, quindi $L=3$ (le altezze visitate sono $5\to4\to3\to2$).

![[grafico-moltiplicatori-livelli-riduzione.svg]]
*🧩 Grafico di funzione (script `output/grafici/genera_grafici_moltiplicatori.py`): livelli di riduzione al crescere di $N$. L'array carry-save ha $N-1$ livelli (a $N=5$: $3\,t_{fa}+t_{ha}$, p.36). L'albero ha il numero di termini di Dadda minori di $N$ (p.30–31), che segue l'andamento $\log_{3/2}(N/2)$ di p.29: $N=8\to4$, $N=16\to6$, $N=32\to8$, $N=64\to10$ livelli.*

### I tre livelli del Dadda $5\times5$ (pp. 32–34, slide 32–34)

![[lez012-multiplier-p32-dadda-primo-livello.png]]
*p.32: primo livello, $h=5\to h_{next}=4$: due full-adder.*

![[lez012-multiplier-p33-dadda-secondo-livello.png]]
*p.33: secondo livello, $h=4\to3$: quattro full-adder.*

![[lez012-multiplier-p34-dadda-terzo-livello.png]]
*p.34: terzo livello, $h=3\to2$: tre half-adder e tre full-adder; il VMA opera su due termini a 8 bit.*

- **Primo livello** (p.32): si inseriscono **solo due full-adder, dove è strettamente necessario**, per passare a una matrice di altezza **4**.
- **Secondo livello** (p.33): **4 full-adder** dove strettamente necessario, per passare a una matrice di altezza **3**.
- **Terzo ed ultimo livello** (p.34): **tre half-adder e 3 full-adder**, per passare a una matrice di altezza **2**, inviata all'addizionatore finale (VMA) che opera su **due termini a 8 bit**.

> 🧩 **Derivazione delle colonne.** Regola (che riproduce le slide): si scorrono le colonne dal peso più basso; **si interviene solo se l'altezza**, **compresi i riporti** che arrivano dalla colonna di destra, **supera l'altezza obiettivo**; allora si usa un FA se la colonna ha almeno 3 termini propri da comprimere, altrimenti un HA. Il riporto sale alla colonna a sinistra:
>
> | Livello | Obiettivo | $h_0\dots h_9$ prima | Adder (colonna) | $h_0\dots h_9$ dopo |
> |---|---|---|---|---|
> | 1 | 4 | $1,2,3,4,5,4,3,2,1,0$ | colonna 4: $5>4$, FA; colonna 5: $4+1$ (riporto) $=5>4$, FA; colonna 6: $3+1=4$, ok → **2 FA** | $1,2,3,4,3,3,4,2,1,0$ |
> | 2 | 3 | $1,2,3,4,3,3,4,2,1,0$ | colonna 3: $4>3$, FA; colonna 4: $3+1=4$, FA; colonna 5: $3+1=4$, FA; colonna 6: $4+1=5$, FA; colonna 7: $2+1=3$ ok → **4 FA** | $1,2,3,2,2,2,3,3,1,0$ |
> | 3 | 2 | $1,2,3,2,2,2,3,3,1,0$ | colonna 2: $3>2$, FA; colonne 3, 4, 5: $2+1=3$, HA; colonne 6, 7: $3+1=4$, FA; colonna 8: $1+1=2$ ok → **3 FA + 3 HA** | $1,2,1,2,2,2,2,2,2,0$ |
>
> Dopo il livello 3: la colonna 0 è $y_0$; le colonne $1\dots8$ (**8 colonne**) vanno al **VMA a 8 bit**, con la colonna 2 che ha **un solo termine** (nella figura compare lo $0$ nel VMA); **il riporto uscente del VMA** fornisce il peso 9. Totale: $2+4+3=9$ FA e $3$ HA, come a p.35. Anche qui $25-9=16$ bit: $1\ (y_0)+15$ ingressi del VMA ($2+1+6\cdot2=15$) ✓.

---

## 10. Confronto fra i moltiplicatori (pp. 35–37)

### Wallace contro Dadda (p.35, slide 35)

![[lez012-multiplier-p35-confronto-wallace-dadda.png]]
*p.35: Wallace e Dadda affiancati.*

**La velocità è la stessa**: $T_p=3\,T_{fa}+T_{VMA}$ per entrambi (tre livelli).

| | Full-adder | Half-adder | VMA |
|---|---|---|---|
| Wallace | 9 | 12 | 6 bit |
| Dadda | 9 | 3 | 8 bit (più riporto) |

Dadda risparmia **9 half-adder** (12 contro 3) e paga un VMA più largo (8 bit contro 6). Vedi §8–9 per l'origine dei numeri.

### Array carry-save contro Dadda (p.36, slide 36)

![[lez012-multiplier-p36-confronto-array-dadda.png]]
*p.36: nell'array carry-save i quadratini bianchi sono half-adder, quelli blu full-adder.*

| | Velocità | Area |
|---|---|---|
| Array carry-save $5\times5$ | $T_p=3\,T_{fa}+T_{ha}+T_{VMA}$ | 12 FA + 4 HA + VMA a 4 bit |
| Dadda $5\times5$ | $T_p=3\,T_{fa}+T_{VMA}$ | 9 FA + 3 HA + VMA a 8 bit |

> 🧩 Controllo sui bit (stesso ragionamento di §8): con 12 FA da $25$ puntini ne restano $25-12=13=5\ (\text{uscite dirette }y_0\dots y_4)+4\cdot2\ (\text{VMA a 4 bit})$ ✓.

### Conclusioni (p.37, slide 37)

- I moltiplicatori **ad albero sono più veloci** degli array carry-save, **senza richiedere un particolare aumento di hardware**.
- **La differenza di velocità diventa sempre più grande** al crescere del numero di bit da sommare (il grafico di §9: $N-1$ contro $\log_{3/2}N$).
- Gli alberi si modificano facilmente per realizzare **moltiplicatori-accumulatori** o per moltiplicare **numeri in complementi alla base**.
- **L'unico vantaggio** degli array carry-save è la **regolarità**, che consente di realizzare circuiti **full-custom** molto compatti.
- Con metodologie basate su **celle standard, conviene sempre usare strutture ad albero**.

---

## 11. I moltiplicatori di Booth (pp. 38–48)

### L'idea (p.38, slide 38)

- Un'altra tecnica per ridurre i tempi di propagazione è la **transcodifica di uno dei due operandi**, detta **Booth recoding**.
- Lo scopo è **ridurre il numero di termini da sommare**.
- Si può usare **insieme a una topologia ad albero** (Wallace / Dadda) per ridurre ulteriormente i tempi.
- C'è un **overhead aggiuntivo**, dovuto alla transcodifica.

### Il numero scritto a terne (pp. 39–41, slide 39–41)

Si moltiplicano due numeri **signed** su **6 bit**: $Z=X\cdot Y$. Il valore di $Y$:

$$Y=(-2^5)\,y_5+(2^4)\,y_4+(2^3)\,y_3+(2^2)\,y_2+(2^1)\,y_1+(2^0)\,y_0$$

I termini di $Y$ si **suddividono a tre a tre, partendo dai bit più significativi**, con **l'ultimo termine in comune fra una terna e la successiva**; per avere una suddivisione in terne si aggiunge uno **0 a destra**:

$$(y_5\,y_4\,y_3)\quad(y_3\,y_2\,y_1)\quad(y_1\,y_0\,0)$$

**Aggiungendo e sottraendo opportunamente dei termini** (p.40), $Y$ si riscrive come:

$$
\begin{aligned}
Y=&\big[-2^5y_5+2^4y_4+2^3y_3+2^3y_3\big]+\\
&\big[-2^3y_3+2^2y_2+2^1y_1+2^1y_1\big]+\\
&\big[-2^1y_1+2^0y_0+0\big]
\end{aligned}
$$

> 🧩 Perché la riscrittura è uguale a $Y$ (verifica, p.40): i termini in blu sulla slide sono $+2^3y_3$ nella prima parentesi e $-2^3y_3$ nella seconda, e $+2^1y_1$ nella seconda e $-2^1y_1$ nella terza. Si annullano a due a due, quindi la somma vale ancora $Y$ (il termine $+0$ nella terza parentesi serve solo a completare la terna).

![[lez012-multiplier-p40-booth-riscrittura.png]]
*p.40: la riscrittura di $Y$ in tre parentesi, con i termini aggiunti e sottratti in blu.*

Raccogliendo da ogni parentesi la potenza di 2 più bassa (p.41):

$$
\begin{aligned}
Y&=2^4\,[-2y_5+y_4+y_3]+2^2\,[-2y_3+y_2+y_1]+2^0\,[-2y_1+y_0+0]
\end{aligned}
$$

> 🧩 Passaggi del raccoglimento (miei), per la **prima parentesi**: $2^4y_4$ = $2^4\cdot y_4$ ✓; $2^3y_3+2^3y_3=2\cdot2^3y_3=2^4y_3$ ✓; $-2^5y_5=2^4\cdot(-2y_5)$ ✓. Lo stesso per le altre due parentesi, con $2^2$ e $2^0$.

### La tabella di ricodifica (p.42, slide 42)

![[lez012-multiplier-p42-booth-tabella.png]]
*p.42: i pesi $-2,1,1$ e la tabella dei valori $C_i$ per le otto combinazioni di $(y_{i+1},y_i,y_{i-1})$.*

In ogni parentesi $y_{i+1}$ ha **peso $-2$**, $y_i$ ha **peso $1$**, $y_{i-1}$ ha **peso $1$**: la cifra ricodificata è

$$C_i=-2\,y_{i+1}+y_i+y_{i-1}$$

| $y_{i+1}$ | $y_i$ | $y_{i-1}$ | $C_i$ | Calcolo $-2y_{i+1}+y_i+y_{i-1}$ (🧩) |
|---|---|---|---|---|
| 0 | 0 | 0 | $0$ | $0+0+0$ |
| 0 | 0 | 1 | $+1$ | $0+0+1$ |
| 0 | 1 | 0 | $+1$ | $0+1+0$ |
| 0 | 1 | 1 | $+2$ | $0+1+1$ |
| 1 | 0 | 0 | $-2$ | $-2+0+0$ |
| 1 | 0 | 1 | $-1$ | $-2+0+1$ |
| 1 | 1 | 0 | $-1$ | $-2+1+0$ |
| 1 | 1 | 1 | $0$ | $-2+1+1$ |

### Il risultato (pp. 43–44, slide 43–44)

> 🧮 $$Y=2^4C_4+2^2C_2+2^0C_0,\qquad C_i\in\{-2,-1,0,1,2\}$$

![[lez012-multiplier-p43-booth-risultato.png]]
*p.43: $Y=2^4C_4+2^2C_2+2^0C_0$ e il prodotto $Z=X\cdot Y$.*

**In questo modo il numero di cifre di $Y$ passa da 6 a 3.** Il prodotto è

> 🧮 $$Z=X\cdot Y=2^4\,XC_4+2^2\,XC_2+2^0\,XC_0$$

**Il numero di prodotti parziali da sommare si dimezza.** Il calcolo dei prodotti parziali è però più complesso (non è una semplice AND): $XC_i\in\{-2X,-X,0,X,2X\}$.

> 🧩 In generale, con $N$ bit (pari) i prodotti parziali passano da $N$ a $N/2$. In un albero l'altezza iniziale dimezzata toglie circa $\log_{3/2}2\simeq1.7$ livelli di riduzione (v. §8–9); il prezzo è la transcodifica e la logica più complessa per $\pm X,\ \pm2X$.

### Il calcolo dei prodotti parziali (p.45, slide 45)

![[lez012-multiplier-p45-booth-prodotti-parziali.png]]
*p.45: come si ottengono i cinque valori possibili di $XC_i$.*

I cinque casi $XC_i\in\{-2X,-X,0,X,2X\}$:

- $2X$: **shift a sinistra** di $X$ di un bit e aggiunta di uno $0$ come bit meno significativo;
- $X$: banale;
- $0$: banale;
- $-X$: si **complementano i bit** di $X$ e si **somma un 1** meno significativo;
- $-2X$: si complementano i bit di $X$, si somma un 1 meno significativo, si fa **uno shift a sinistra del risultato** e si aggiunge uno $0$ come bit meno significativo.

### L'esempio (pp. 46–48, slide 46–48)

**Dati.** $X=001010\ (+10)$ e $Y=101110\ (-18)$ su 6 bit.

![[lez012-multiplier-p46-booth-esempio-transcodifica.png]]
*p.46: transcodifica di $Y$ con la tabella e le tre cifre $C_4=-1$, $C_2=0$, $C_0=-2$.*

**Transcodifica di $Y$** (le terne si leggono da $y_5$ verso destra, con lo $0$ aggiunto):

| Cifra | Terna $y_{i+1}y_iy_{i-1}$ | $C_i$ |
|---|---|---|
| $C_4$ | $(y_5y_4y_3)=1\,0\,1$ | $-1$ |
| $C_2$ | $(y_3y_2y_1)=1\,1\,1$ | $0$ |
| $C_0$ | $(y_1y_0\,0)=1\,0\,0$ | $-2$ |

Quindi $Z=2^4X(-1)+2^2X(0)+2^0X(-2)=2^4(-X)+2^2(0X)+2^0(-2X)$.

> 🧩 Verifica di $Y$ con le cifre: $Y=2^4(-1)+2^2\cdot0+2^0(-2)=-16-2=-18$ ✓.

![[lez012-multiplier-p47-booth-esempio-prodotti.png]]
*p.47: $X$, $-X$, $-2X$; i due prodotti parziali non nulli prima senza estensione, poi estesi a 12 bit (in verde gli $1$ dell'estensione del segno).*

**I prodotti parziali** (p.47):
- $X=001010$;
- $-X=110101+000001=110110$ (complemento dei bit di $X$, più $1$ in LSB): $-10$;
- $-2X=1101100$ ($-X$ spostato a sinistra, con uno $0$ come LSB): $-20$;
- $2^0(-2X)=1101100$, $2^4(-X)=1101100000$ (shift di 4 posizioni).

**Il prodotto è su 12 bit** ($6+6$): i prodotti parziali si rappresentano su 12 bit, con **estensione del segno** (gli $1$ verdi della slide):

$$
\begin{aligned}
2^0(-2X)&=1\,1\,1\,1\,1\,1\,1\,0\,1\,1\,0\,0\\
2^4(-X)&=1\,1\,1\,1\,0\,1\,1\,0\,0\,0\,0\,0
\end{aligned}
$$

![[lez012-multiplier-p48-booth-esempio-risultato.png]]
*p.48: la somma dei due prodotti parziali dà $Z=X\cdot Y=-180$.*

**Risultato** (p.48): $Z=1\,1\,1\,1\,0\,1\,0\,0\,1\,1\,0\,0$, cioè **$-180$**.

> 🧩 Verifica numerica (mia), modulo $2^{12}=4096$:
> $$
> \begin{aligned}
> 111111101100_2&=4096-20=4076 &&(2^0(-2X)=-20)\\
> 111101100000_2&=4096-160=3936 &&(2^4(-X)=-160)\\
> 4076+3936&=8012\equiv8012-4096=3916=4096-180 &&\text{si scarta il riporto oltre il bit 11}\\
> 3916&=111101001100_2 &&\text{$=Z$ della slide}
> \end{aligned}
> $$
> E direttamente: $10\cdot(-18)=-180$ ✓. In una moltiplicazione normale i prodotti parziali sarebbero stati 6; qui ne sono bastati due non nulli (3 con quello nullo).

---

## Domande aperte

- ❓ p.8: la slide non spiega perché la seconda riga dell'array 4×4 sia in grigio.
- ❓ p.14: il testo non precisa quanti livelli di pipelining la figura mostra; qui si legge dal disegno (linee tratteggiate) e dalle due formule di $T_{ck}$.
- ❓ p.10 e p.36 usano due stime per il carry-save: $t_p\simeq n\,t_B+t_{VMA}$ (p.10) e $3t_{fa}+t_{ha}+t_{VMA}$ per $N=5$ (p.36); si sono conciliate come $N-1$ livelli contro $\simeq N$.
- ❓ Il testo estratto del PDF non riporta le formule delle slide 15–21 e 39–44 (sono immagini): i passaggi sono stati letti sulle figure e verificati numericamente.
- Esercizi: la lezione non ne propone.

---

## Per l'esame

- **Moltiplicazione binaria:** prodotti parziali, $N^2$ AND, risultato a $2N$ bit; array multiplier, cella (AND+FA), cammino critico $T=(3N-2)\,t_B$ e come si conta.
- **Carry-save:** riporto alla riga sotto, VMA, $t_p=N\,t_B+t_{VMA}$ ($\simeq2N\,t_B$ con VMA ripple, $\simeq N\,t_B$ con look-ahead); perché è meglio dell'array.
- **MAC** $y=AB+C$ e **pipelining** dei moltiplicatori; i due vincoli $T_{ck}\ge t_q+t_s+\max(\cdot)$.
- **Numeri con segno:** matrice con segni, complemento a 2 delle righe negative, estensione del segno, costante correttiva $101000$ (3 bit), celle con NAND.
- **Wallace:** FA = compressore 3→2, riduzione per colonne, $k\propto\log_{3/2}N$; il $5\times5$: altezze $5\to4\to3\to2$, 9 FA + 12 HA, VMA a 6 bit, $t_p=3\,t_{fa}+t_{VMA}$.
- **Dadda:** successione $2,3,4,6,9,13,\dots$ con $A_{n+1}=\lfloor\tfrac32A_n\rfloor$; il $5\times5$: 9 FA + 3 HA, VMA a 8 bit; stessa velocità di Wallace con molti meno HA.
- **Confronto:** alberi più veloci degli array carry-save; unico vantaggio dell'array è la regolarità (full-custom); con celle standard conviene l'albero.
- **Booth:** terne $y_{i+1}y_iy_{i-1}$, $C_i=-2y_{i+1}+y_i+y_{i-1}\in\{-2,-1,0,1,2\}$, prodotti parziali dimezzati, come si calcolano $\pm X$ e $\pm2X$; esempio $10\cdot(-18)=-180$.

_Aggiornato: 2026-12-01 — ingest di Lez012-multiplier.pdf_
