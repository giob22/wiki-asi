# Architettura dei Sistemi Integrati — corso completo

> File **generato** da `output/genera_corso_completo.py` a partire da `wiki/lezioni/*.md`: non modificarlo a mano.

Testo unico di studio del corso (LM Ingegneria Informatica, UNINA). Contiene ciò che sta nei PDF delle lezioni, nell'ordine delle slide. Il riferimento al PDF compare solo nel titolo di ogni sezione (`p. N` apre la pagina).

## Indice

| # | Lezione | PDF sorgente |
|---|---|---|
| 1 | [[#Lezione 1 — Introduzione al corso\|Introduzione al corso]] | Lez001-introduzione.pdf |
| 2 | [[#Lezione 2 — Tecniche di progetto dei sistemi VLSI\|Tecniche di progetto dei sistemi VLSI]] | Lez002-TecnicheDiProgetto.pdf |
| 3 | [[#Lezione 3 — Caratteristiche e modelli per il transistore MOS\|Caratteristiche e modelli per il transistore MOS]] | Lez003-MOS.pdf |
| 4 | [[#Lezione 4 — Richiami sulle logiche CMOS\|Richiami sulle logiche CMOS]] | Lez004-Richiami CMOS.pdf |
| 5 | [[#Lezione 5 — Sistemi combinatori: electrical & logical effort\|Sistemi combinatori: electrical & logical effort]] | Lez005-effort.pdf, lezione5_appunti_a_mano.pdf |
| 6 | [[#Lezione 6 — Latch e registri\|Latch e registri]] | Lez006-latch-registri.pdf |
| 7 | [[#Lezione 7 — Verilog (parte 1)\|Verilog (parte 1)]] | Lez007_Verilog01.pdf |
| 8 | [[#Lezione 8 — Verilog (parte 2)\|Verilog (parte 2)]] | Lez007_Verilog02.pdf |
| 9 | [[#Lezione 9 — Verilog (parte 3)\|Verilog (parte 3)]] | Lez007_Verilog03.pdf |
| 10 | [[#Lezione 10 — Verilog (parte 4)\|Verilog (parte 4)]] | Lez007_Verilog04.pdf |
| 11 | [[#Lezione 11 — Verilog (parte 5): macchine a stati finiti\|Verilog (parte 5): macchine a stati finiti]] | Lez007_Verilog05.pdf |
| 12 | [[#Lezione 12 — Interconnessioni\|Interconnessioni]] | Lez008-interconnessioni.pdf |
| 13 | [[#Lezione 13 — Distribuzione del clock\|Distribuzione del clock]] | Lez009-clock.pdf |
| 14 | [[#Lezione 14 — Temporizzazione dei sistemi sequenziali\|Temporizzazione dei sistemi sequenziali]] | Lez010-timing.pdf |
| 15 | [[#Lezione 15 — Addizionatori (circuiti aritmetici)\|Addizionatori (circuiti aritmetici)]] | Lez011-adder.pdf |
| 16 | [[#Lezione 16 — Moltiplicatori\|Moltiplicatori]] | Lez012-multiplier.pdf |
| 17 | [[#Lezione 17 — Testing\|Testing]] | Lez014-testing.pdf |

## Lezione 1 — Introduzione al corso

*Fonte: Lez001-introduzione.pdf (1-63 pagine).*

> PDF: Lez001-introduzione.pdf. Il numero stampato sulle slide coincide con la pagina del PDF.

La lezione presenta il corso e risponde a tre domande:
1. che cos'è un sistema VLSI e come si è arrivati a chip con miliardi di transistori;
2. quanto costa un chip, e da cosa dipende il costo;
3. quali tecniche esistono per realizzare un sistema digitale, e come si sceglie fra loro.

---

### 1. Organizzazione del corso · [[Lez001-introduzione.pdf#page=1|p. 1]]–[[Lez001-introduzione.pdf#page=5|5]]

- **Docente:** prof. Nicola Petra, Dipartimento di Ingegneria Elettrica e delle Tecnologie dell'Informazione (via Claudio 21, Edificio 2). Ricevimento a fine lezione o su Teams su appuntamento; email nicola.petra@unina.it.
- **Materiale:** quanto studiato è nelle **slide**, sul Team del corso.
  - Testo di consultazione: Weste, Harris, *CMOS VLSI Design – A Circuits and Systems Perspective* (Pearson – Addison Wesley).
  - Testo ulteriore: Rabaey, *Circuiti integrati digitali, l'ottica del progettista*, II edizione (Pearson – Prentice Hall).
- **Esame:** **orale**, con domande su tutti gli argomenti del corso, **comprese le esercitazioni**. Le date sono sul sito del docente.
- **Organizzazione:**
  - lezioni di teoria;
  - esercitazioni al calcolatore, dedicate al **progetto di un semplice circuito VLSI** con programmi CAD usati nell'industria, in ambiente Linux. La parte di simulazione HDL si può fare anche in locale, con un simulatore per Windows.
  - All'esame si porta un **sintetico elaborato** con le simulazioni, i layout e le descrizioni sviluppati durante le esercitazioni.

---

### 2. Che cosa sono i sistemi VLSI · [[Lez001-introduzione.pdf#page=6|p. 6]]–[[Lez001-introduzione.pdf#page=12|12]]

#### Definizione
I **sistemi elettronici a larga scala di integrazione** (VLSI, *Very Large Scale Integration*) integrano su una **medesima tessera di silicio**, il **chip**, un numero **sempre crescente** di dispositivi elettronici. Sono alla base di innumerevoli applicazioni, a volte in modo evidente, a volte nascosto, e hanno cambiato radicalmente il mondo in cui viviamo.

#### Applicazioni · [[Lez001-introduzione.pdf#page=8|p. 8]]
- **Elettronica di consumo**, per l'uso quotidiano: smartphone, tablet, smart TV, dispositivi indossabili.
- **Internet delle cose** (IoT): dispositivi che si collegano alla rete, acquisiscono dati dall'ambiente e si controllano a distanza, con **consumi energetici ridottissimi**.
- **Automobile:** controllo del motore, sistemi avanzati di assistenza alla guida, infotainment.
- **Biomedicale:** sistemi che misurano le funzioni corporee, nuove frontiere come la *brain-machine interface*.

Molte di queste applicazioni richiedono circuiti **progettati apposta** («ad hoc»): gli **ASIC**, *Application-Specific Integrated Circuit*.

#### Il circolo virtuoso · [[Lez001-introduzione.pdf#page=9|p. 9]]
- La disponibilità di chip sempre più complessi **spinge a sviluppare applicazioni** sempre più sofisticate.
- Le nuove applicazioni, con il loro mercato, **trainano a loro volta** la progettazione di chip con prestazioni maggiori.
- Esempio: le applicazioni e i sistemi operativi per PC sono cresciuti insieme a microprocessori e memorie sempre più avanzati.

#### Dal sistema al wafer · [[Lez001-introduzione.pdf#page=10|p. 10]]–[[Lez001-introduzione.pdf#page=12|12]]
Un sistema elettronico si guarda a quattro livelli, dal più grande al più piccolo:

| Livello | Cos'è |
|---|---|
| **Sistema elettronico** | i componenti montati su un **circuito stampato**: **componenti discreti** (condensatori, resistenze, diodi…) e **circuiti integrati** |
| **Circuito integrato** | il **chip** chiuso in un **contenitore** (package), da cui escono **solo i terminali** di ingresso e uscita |
| **Chip** | contiene dispositivi **microscopici**, di pochi nm nelle tecnologie attuali: in un chip grande come un'unghia ci sono milioni di dispositivi collegati fra loro |
| **Wafer** | un **lingotto** cilindrico di silicio si taglia in fette, i **wafer**. Su ogni wafer, con processi tecnologici sofisticati, si realizzano **molte copie dello stesso chip** |

![[lez001-intro-p10-sistema-elettronico-pcb.png]]
*p.10: una scheda. Le frecce rosse indicano i componenti discreti, quelle blu i circuiti integrati.*

![[lez001-intro-p11-circuito-integrato-package.png]]
*p.11: un circuito integrato, l'esploso del package di un processore e la foto del chip.*

![[lez001-intro-p12-lingotto-wafer.png]]
*p.12: il lingotto, il lingotto tagliato in wafer, un wafer con la griglia dei chip.*

---

### 3. Storia e legge di Moore · [[Lez001-introduzione.pdf#page=13|p. 13]]–[[Lez001-introduzione.pdf#page=23|23]]

#### I primi circuiti integrati · [[Lez001-introduzione.pdf#page=13|p. 13]]–[[Lez001-introduzione.pdf#page=15|15]]
- Gli inventori del circuito integrato: **Jack Kilby**; e **Andy Grove, Robert Noyce e Gordon Moore**, fondatori di Intel, fotografati con il layout dell'Intel 8080.
- Il circuito di Kilby era un pezzo di semiconduttore (*die*) con un **dispositivo attivo** e dei **contatti elettrici** saldati a fili.
- Negli **anni '60** i primi circuiti integrati usavano **logica bipolare**. Esempio: una porta ECL a 3 ingressi di Motorola (1966), con pochi transistori e resistori.

![[lez001-intro-p14-kilby-ic.png]]
*p.14: il circuito integrato di Kilby.*

#### La legge di Moore · [[Lez001-introduzione.pdf#page=16|p. 16]]–[[Lez001-introduzione.pdf#page=17|17]]
- Il circuito integrato è stato inventato nel **1958**. Da allora la produzione mondiale di transistori è **più che raddoppiata ogni anno**, e il numero di dispositivi su un singolo chip è cresciuto in modo vertiginoso.
- **Legge di Moore:** nel **1965** Gordon Moore, allora a capo della ricerca e sviluppo di Fairchild Semiconductor (nel 1969 co-fondatore di Intel), osservò quanti componenti si integravano su un chip fra il 1959 e il 1965. Ne dedusse che quel numero avrebbe continuato a crescere **in modo esponenziale** anche negli anni successivi.

Cosa vuol dire esponenziale: il numero di componenti **raddoppia a intervalli di tempo regolari**. In un grafico con l'asse verticale logaritmico, come quelli di p.17, la crescita appare come una **retta**.

![[lez001-intro-p17-legge-moore.png]]
*p.17. A sinistra il grafico dell'articolo originale (Electronics, 1965): logaritmo in base 2 del numero di componenti, dal 1959 al 1975. A destra la stessa legge applicata alle memorie DRAM, con la densità in bit per chip in scala logaritmica.*

#### Il nodo tecnologico · [[Lez001-introduzione.pdf#page=18|p. 18]]–[[Lez001-introduzione.pdf#page=20|20]]
- La crescita esponenziale è dovuta alla **progressiva riduzione delle dimensioni** dei dispositivi: più sono piccoli, più ne entrano nello stesso chip.
- Per descrivere e confrontare le tecnologie si usa il **nodo tecnologico**: la **minima distanza che separa due linee di interconnessione**.
- Negli ultimi decenni il nodo si è ridotto di **circa tre ordini di grandezza**, da alcuni **µm** a pochi **nm**.

![[lez001-intro-p19-nodi-tecnologici.png]]
*p.19: il nodo tecnologico negli anni, da 10 µm a 14 nm. La scala verticale è logaritmica, quindi la discesa quasi rettilinea indica una riduzione esponenziale.*

![[lez001-intro-p20-nodi-tsmc.png]]
*p.20 (dal sito di TSMC): i nodi dal 1987 al 2020, con le immagini dei transistori.*

#### Perché conviene ridurre le dimensioni · [[Lez001-introduzione.pdf#page=21|p. 21]]
1. Con un nodo più piccolo si mettono **più dispositivi nello stesso chip**, quindi si realizzano funzioni più complesse.
2. Un nodo più piccolo significa una **lunghezza di canale minore** dei MOS. I MOS commutano **più velocemente** e con **minor dispendio di energia**. Perché la lunghezza di canale conti così tanto si vedrà nella [[lez003-mos|Lezione 3]].

#### Dal 4004 a oggi · [[Lez001-introduzione.pdf#page=22|p. 22]]–[[Lez001-introduzione.pdf#page=23|23]]

| | Intel 4004 (1971) | Intel Core di 10ª generazione |
|---|---|---|
| Cos'è | il **primo microprocessore su un solo chip** | un processore attuale |
| Transistori | 2300 MOS | — |
| Clock | 1 MHz | > 5 GHz |
| Core | 1 | 8 |
| Layout | **progettato a mano** | — |

![[lez001-intro-p22-intel-4004-vs-core.png]]
*p.22: il die del 4004 accanto a quello di un Core di 10ª generazione. A p.23 c'è parte dello schema elettrico del 4004, disegnato a mano.*

---

### 4. I costi di un circuito integrato · [[Lez001-introduzione.pdf#page=24|p. 24]]–[[Lez001-introduzione.pdf#page=37|37]]

#### Perché integrare tutto su un chip · [[Lez001-introduzione.pdf#page=24|p. 24]]–[[Lez001-introduzione.pdf#page=25|25]]
Un sistema elettronico si può realizzare in modi diversi. La soluzione migliore dipende da molti fattori: il **volume di produzione**, il **tempo** disponibile per il progetto, le **prestazioni** richieste.

Spesso conviene usare componenti già sul mercato: microprocessori, DSP, memorie e altre parti standard. Si chiamano **componenti discreti** o **COTS** (*commercial off-the-shelf*, «presi dallo scaffale»).

Integrare tutto il sistema su **un unico chip** porta però tre vantaggi:
- **dimensioni ridotte:** si realizzano sistemi che con parti standard sarebbero difficilmente concepibili;
- **meno potenza dissipata:** le interconnessioni sul chip sono microscopiche e hanno **capacità parassite** piccolissime. Per commutare serve quindi molta meno energia. Ne seguono:
  - più autonomia nei sistemi a batteria;
  - alimentatori più economici;
  - sistemi di dissipazione del calore più semplici, o eliminati;
- **prestazioni migliori:** con capacità parassite minori, sia dei dispositivi sia delle interconnessioni, i segnali commutano molto più rapidamente.

La slide chiude con la domanda: **e i costi?**

#### Costi fissi e costi variabili · [[Lez001-introduzione.pdf#page=26|p. 26]]–[[Lez001-introduzione.pdf#page=27|27]]
Come per qualsiasi prodotto industriale, i costi si dividono in due tipi:
- **costi ricorrenti**, o **variabili** ($C_V$): **dipendono dalla quantità prodotta**, perché si pagano per ogni pezzo;
- **costi non ricorrenti**, o **fissi** ($C_F$): **non dipendono dal volume**. Sono i costi del **progetto** e della **prototipazione**:
  - **progetto:** il personale e le licenze dei programmi CAD (*Computer Aided Design*);
  - **prototipazione:** le **maschere** per fabbricare il circuito.

Il costo di **un** chip, su una produzione di $N$ esemplari, è:

> 🧮 $$C_1 = \frac{C_F}{N} + C_V$$

Come si legge: il costo totale è $C_F + N\,C_V$ (una volta i costi fissi, $N$ volte quelli variabili). Diviso per $N$ pezzi dà $C_1$. I costi fissi **si spalmano** sul volume:
- con pochi pezzi domina $C_F/N$, e ogni chip costa moltissimo;
- con moltissimi pezzi $C_F/N$ diventa trascurabile, e $C_1$ si avvicina a $C_V$.

#### Le maschere · [[Lez001-introduzione.pdf#page=28|p. 28]]–[[Lez001-introduzione.pdf#page=31|31]]
- Per realizzare un circuito CMOS servono **numerosi passi fotolitografici**, quindi **numerose maschere**: dalla maschera che individua la **well** fino a quella dell'**ultimo livello di metal**. Ogni maschera definisce la forma di uno strato del chip.
- Il **layout** del circuito è la **rappresentazione grafica delle maschere**: ogni maschera ha un colore diverso.
- Nelle tecnologie più avanzate le maschere costano **moltissimo**, per le tolleranze estremamente spinte richieste. Per questo sono la parte più pesante dei costi fissi.

![[lez001-intro-p29-cmos-sezione.png]]
*p.29, sezione di un circuito CMOS. Nel substrato P ci sono:*
- *una **well N** con due diffusioni P, che formano il PMOS;*
- *due diffusioni N, che formano l'NMOS.*

*Sopra i transistori ci sono il gate e poi, separati da isolante, i livelli di metal (metal 1, 2, 3) collegati dalle **via**. «Le tecnologie attuali utilizzano fino a 10 livelli di metal.»*

![[lez001-intro-p30-cmos-prospettiva.png]]
*p.30: la stessa struttura in prospettiva, con le linee di metal-1 che scendono a contattare diffusioni e gate.*

![[lez001-intro-p31-cmos-layout-inverter.png]]
*p.31: il layout visto dall'alto. In alto le regioni P dentro la N-well, in basso le regioni N; le strisce rosse sono il polisilicio, il blu il metal 1, i quadratini le via.*

Come si legge un layout: un transistore nasce dove una **striscia di polisilicio** (il gate) **attraversa una regione di diffusione**. La larghezza della diffusione sotto il polisilicio è la $W$ del transistore, lo spessore della striscia è la $L$.

#### I costi variabili · [[Lez001-introduzione.pdf#page=32|p. 32]]
- I chip del wafer vengono **tagliati** e chiusi in un **package** prima di essere venduti.
- Per l'inevitabile presenza di **difetti**, **non tutti i chip di un wafer funzionano**. Ogni chip va quindi **testato**, per scartare quelli difettosi.

I costi variabili hanno quindi tre componenti:

> 🧮 $$C_V = C_{processo} + C_{package} + C_{test}$$

![[lez001-intro-p32-wafer-costi-variabili.png]]
*p.32: wafer di diametri diversi con la griglia dei chip.*

#### Il costo di processo · [[Lez001-introduzione.pdf#page=33|p. 33]]

> 🧮 $$C_{processo} = \frac{C_{wafer}}{n_C\,Y_W}$$

| Simbolo | Significato |
|---|---|
| $C_{wafer}$ | costo di un wafer lavorato |
| $n_C$ | numero di chip sul wafer |
| $Y_W$ | **resa**: frazione dei chip che funzionano, cioè privi di difetti |

Come si legge: un wafer costa $C_{wafer}$ e porta $n_C$ chip, ma solo $n_C\,Y_W$ funzionano e si possono vendere. Il costo del wafer va diviso solo su quelli buoni: **i chip difettosi si pagano comunque**, e il loro costo ricade sui chip funzionanti.

Il numero di chip è circa l'area del wafer divisa per l'area del chip:
$$n_C \cong \frac{A_W}{A}$$
con $A_W$ = area del wafer e $A$ = area del chip. Il valore vero è un po' **minore**: i chip sono rettangolari e il wafer è circolare, quindi lungo il bordo resta area inutilizzata.

#### La resa · [[Lez001-introduzione.pdf#page=34|p. 34]]–[[Lez001-introduzione.pdf#page=35|35]]
La resa dipende dai **difetti** che nascono durante la produzione. La probabilità che un difetto renda un chip inutilizzabile dipende da due parametri:
- l'**area $A$** del chip;
- il numero di **difetti per unità di area**, $D$.

A parità di difettosità **la resa diminuisce quando l'area cresce**: più il chip è grande, più è probabile che contenga almeno un difetto.

![[lez001-intro-p34-resa-difetti.png]]
*p.34: lo stesso wafer, con gli stessi difetti (punti blu), diviso in chip piccoli o grandi. Con i chip piccoli i difetti rovinano una piccola parte dei chip; con quelli grandi ne rovinano una parte molto maggiore.*

In prima approssimazione la resa vale:

> 🧮 $$Y_W \approx e^{-A\cdot D}$$

- Se $A\cdot D \ll 1$ la resa tende a **1**: quasi tutti i chip funzionano.
- Altrimenti la resa **diminuisce rapidamente** con l'area.
- $D$ dipende molto dalla **maturità del processo**: è alto per una tecnologia nuova e scende con l'esperienza. Valori tipici: **da 0.3 a 1.0 cm⁻²**.

Come si legge $A\cdot D$: è il **numero medio di difetti per chip**. Per esempio, con $A$ = 1 cm² e $D$ = 1 cm⁻² ogni chip ha in media un difetto, e la resa è $e^{-1} \approx 0.37$: funziona poco più di un chip su tre.

#### Il costo di processo in funzione dell'area · [[Lez001-introduzione.pdf#page=36|p. 36]]–[[Lez001-introduzione.pdf#page=37|37]]
Sostituendo $n_C \cong A_W/A$ e $Y_W \approx e^{-AD}$ nella formula del costo di processo:
$$C_{processo} = \frac{C_{wafer}}{\dfrac{A_W}{A}\,e^{-AD}}$$

> 🧮 $$C_{processo} \approx C_{wafer}\,\frac{A}{A_W}\,e^{A\cdot D}$$

L'area del chip compare **due volte**:
- nel fattore $A$: un chip grande ne fa stare meno sul wafer;
- nell'esponenziale $e^{AD}$: un chip grande ha più probabilità di contenere un difetto.

Il risultato:
- per **chip piccoli e resa alta** ($AD \ll 1$, quindi $e^{AD} \approx 1$) il costo cresce **linearmente** con l'area;
- altrimenti i costi variabili **crescono molto rapidamente** con l'area.

**Riepilogo (p.37):**
$$C_1 = \frac{C_F}{N} + C_V,\qquad C_V = C_{package} + C_{test} + C_{processo},\qquad C_{processo} = C_{wafer}\,\frac{A}{A_W}\,e^{A\cdot D}$$
dove $N$ è il volume di produzione e $C_F$ (progetto + maschere) è **molto elevato**.

---

### 5. Tecniche di implementazione · [[Lez001-introduzione.pdf#page=38|p. 38]]–[[Lez001-introduzione.pdf#page=63|63]]

#### Le tecniche · [[Lez001-introduzione.pdf#page=38|p. 38]]–[[Lez001-introduzione.pdf#page=39|39]]
Un sistema integrato digitale si può realizzare in modi diversi, con prestazioni e costi diversi:
- **FPGA**;
- **ASIC strutturati** (semicustom);
- **ASIC custom**, che a loro volta sono **cell-based** oppure **full-custom**.

![[lez001-intro-p39-tecniche-implementazione.png]]
*p.39. Andando dalla FPGA verso il full-custom:*
- ***aumentano** prestazioni, costi non ricorrenti e tempo di prototipazione;*
- ***diminuiscono** costi ricorrenti e potenza dissipata.*

#### FPGA · [[Lez001-introduzione.pdf#page=40|p. 40]]–[[Lez001-introduzione.pdf#page=43|43]]
Una **FPGA** (*Field-Programmable Gate Array*, matrice di porte programmabili) è un **circuito già realizzato**. Il suo funzionamento si **personalizza programmando**:
- i **blocchi logici** che la compongono;
- le **interconnessioni** fra i blocchi.

Esistono famiglie con **milioni di porte logiche equivalenti**, che lavorano a **centinaia di MHz** e contengono anche microprocessori, memorie e blocchi aritmetici dedicati.

![[lez001-intro-p41-fpga-virtex.png]]
*p.41: il die della Xilinx Virtex-II Pro, con la logica programmabile, le memorie, i moltiplicatori, un processore PowerPC e gli I/O veloci.*

**Come si programma (p.42):**
- **la maggior parte è riprogrammabile:** la configurazione di blocchi e interconnessioni sta in **celle di memoria**, il cui contenuto si carica nella FPGA in fase di programmazione (Xilinx, Intel ex Altera);
- alcune sono **non volatili**: conservano la configurazione anche senza alimentazione, perché usano la tecnologia **flash** (Microsemi);
- alcune, basate su **antifusibili**, si programmano **una sola volta**.

**Pregi e difetti (p.43):**
- **Pregio:** le FPGA si producono **su larga scala**, quindi l'impatto dei **costi fissi** è drasticamente ridotto. I CAD per FPGA sono gratuiti o costano poco.
- **Difetto, l'area:** l'uso dell'area del chip è **estremamente inefficiente**:
  - sul chip ci sono i dispositivi che servono solo a rendere programmabili celle e interconnessioni;
  - le risorse presenti sono **più del necessario** per la singola applicazione, e una parte resta inutilizzata.
- **Difetto, la velocità:** le interconnessioni programmabili introducono un **ritardo molto significativo** nella propagazione dei segnali.
- **Difetto, la potenza:** discorso analogo.

**Conclusione:** le FPGA si usano essenzialmente quando il **volume di produzione è limitato** e/o non servono prestazioni particolarmente elevate.

#### ASIC e ASSP · [[Lez001-introduzione.pdf#page=44|p. 44]]–[[Lez001-introduzione.pdf#page=45|45]]
Con **volumi di produzione elevati**, o quando servono le **massime prestazioni** o la **massima efficienza energetica**, si sviluppano circuiti integrati progettati per la specifica applicazione: gli **ASIC**. Un ASIC è un circuito «fatto su misura», cioè **custom**.

Un ASIC progettato per **più clienti**, che lo inseriscono nei loro prodotti, si chiama **ASSP** (*Application-Specific Standard Product*).

#### IDM, aziende fabless e fonderie · [[Lez001-introduzione.pdf#page=46|p. 46]]–[[Lez001-introduzione.pdf#page=47|47]]
Non tutte le aziende di microelettronica hanno impianti di produzione.

| Modello | Chi è | Esempi |
|---|---|---|
| **IDM** (*Integrated Device Manufacturer*) | progetta e vende i propri chip e li **fabbrica in linee interne** | Intel, Samsung, STMicroelectronics, Infineon, NXP (ex Philips) |
| **Fabless** («senza fabbriche») | non ha impianti per il silicio: si dedica solo a **progettazione, marketing e vendita**; i chip li fabbricano aziende terze | Qualcomm, Broadcom, NVIDIA, MediaTek, AMD, Xilinx |
| **Fonderia di silicio** (*silicon foundry*) | ha linee di lavorazione dei wafer e **offre il servizio alle aziende fabless** | TSMC, UMC, GlobalFoundries |

- Oggi **solo poche aziende** offrono le tecnologie più spinte, perché le linee di produzione costano enormemente.
- Esiste un **modello ibrido:** aziende IDM che si rivolgono anche alle fonderie quando serve più capacità produttiva, o quando non hanno in casa una certa tecnologia. È sempre più diffuso, proprio per i costi degli impianti.

#### System on Chip e IP · [[Lez001-introduzione.pdf#page=48|p. 48]]–[[Lez001-introduzione.pdf#page=52|52]]
- Un ASIC può contenere **uno o più microprocessori o DSP**, **periferiche standard**, **coprocessori hardware** e **logica dedicata**. È un vero **sistema su silicio**: un **SoC** (*system on chip*).
- Per contenere i tempi di progetto, sistemi così complessi usano **macroblocchi**, spesso sviluppati **da terze parti**: le **proprietà intellettuali**, o **IP** (*intellectual property*).
- Esempi di IP: blocchi per operazioni aritmetiche particolari (come la FFT), microprocessori, PLL per gestire il clock, convertitori analogico-digitali e digitale-analogici.
- **Una IP non è solo il blocco:** deve includere anche i **modelli per prevedere il timing**, gli **strumenti per il test**, ecc.

**Soft IP e hard IP (p.49):**

| | Soft IP | Hard IP |
|---|---|---|
| Come è fornita | descritta in un **linguaggio di descrizione dell'hardware** (HDL) | come **layout** |
| Portabilità | si **riadatta facilmente** da una tecnologia a un'altra | è ottimizzata e usabile **per una sola tecnologia** |
| Esempi | — | blocchi con parti analogiche: convertitori A/D e D/A, PLL |

![[lez001-intro-p51-ip-die.png]]
*pp. 50–51: un processore baseband per telefoni GSM/EDGE (90 nm). Lo schema a blocchi e la foto del die mostrano i sottosistemi (ARM, DSP, mixed-signal, standby): ognuno è un insieme di IP.*

**Co-design hardware-software (p.52):** in un SoC bisogna decidere, per ogni funzione, se realizzarla con **blocchi hardware** o **in software** sul microprocessore del chip. Questa **partizione** fra hardware e software si chiama *hardware-software co-design*.

#### Full-custom e cell-based · [[Lez001-introduzione.pdf#page=53|p. 53]]–[[Lez001-introduzione.pdf#page=57|57]]
Gli ASIC si dividono in **full-custom** e **cell-based**.

**Full-custom (pp. 54–55):**
- le **parti più critiche** si progettano **a mano a livello layout**, agendo sulla geometria delle singole maschere per ottimizzare ogni dispositivo e ogni interconnessione;
- il progettista ha il **massimo grado di libertà** e può ottimizzare al massimo **compattezza, velocità e potenza**;
- il prezzo è un **tempo di progetto molto elevato**;
- si usa solo con **volumi elevatissimi** e necessità di **ottimizzazione estrema**, per esempio i circuiti aritmetici dei microprocessori ad alte prestazioni e le memorie;
- anche i circuiti **analogici** e a **radiofrequenza** si realizzano full-custom.

![[lez001-intro-p55-intel-4004-custom.png]]
*p.55: «The Custom Approach». L'Intel 4004, con il layout disegnato tutto a mano.*

**Cell-based (pp. 56–57):**
- l'elemento base del progetto **non è più un rettangolo del layout**, ma una **cella** di una **libreria di celle standard**;
- le celle standard sono **legate alla tecnologia** e **pre-caratterizzate**, per esempio dalla fonderia: se ne conoscono già ritardi e consumi;
- il circuito si progetta **collegando celle standard e IP**;
- la produttività è **molto maggiore** del full-custom: non si progetta né si verifica il layout di nessuna cella, e si usano potenti programmi CAD. **È la tecnica di progetto digitale prevalente**;
- il tempo per avere il circuito funzionante resta comunque **significativo**: bisogna attendere tutta la lavorazione dei wafer, l'incapsulamento, ecc.

Organizzazione del layout (p.57):
- **tutte le celle hanno la stessa altezza**; la **larghezza varia** con la funzione logica, il numero di ingressi e le $W$ dei MOS;
- le celle si mettono in **righe**. Affiancando le celle, le **linee di alimentazione si collegano da sole**, proprio perché tutte hanno la stessa altezza;
- fra le righe ci sono i **canali di collegamento** (*routing channels*), dove passano i fili che collegano i terminali delle celle;
- un livello di metal (per esempio m1) per i fili **orizzontali**, un altro (m2) per quelli **verticali**.

![[lez001-intro-p57-standard-cells.png]]
*p.57: righe di celle di larghezze diverse, una feedthrough cell (cella vuota che lascia passare un filo attraverso la riga), i canali di routing e un modulo funzionale, come una RAM o un moltiplicatore, piazzato a parte.*

#### Structured ASIC · [[Lez001-introduzione.pdf#page=58|p. 58]]–[[Lez001-introduzione.pdf#page=60|60]]
**Il problema.** A parità di tecnologia un ASIC è **molto più veloce** di una FPGA, occupa **meno area** e dissipa **meno potenza**: si stima **un ordine di grandezza** in area e potenza. Questi vantaggi si pagano con **più costi non ricorrenti** e **tempi di prototipazione più lunghi**.

**L'idea semi-custom:** unire i vantaggi di FPGA e ASIC. Si riducono tempi e costi non ricorrenti partendo da lotti di wafer in cui sono già stati eseguiti **solo alcuni** dei passi di processo: i **master wafer**.

Come funziona:
- i master wafer sono **tutti uguali** e prodotti su larga scala;
- contengono **celle «primitive»** (porte logiche, memorie, blocchi aritmetici…) **non collegate fra loro**: uno schema **regolare e prefabbricato** di celle, il *logic fabric*. Da qui il nome **structured ASIC**;
- il chip si **personalizza** per una funzione con pochi passi tecnologici aggiuntivi, che realizzano le **interconnessioni metalliche** fra le celle;
- si usano **solo pochi livelli di metal** e le relative via, quindi è molto più semplice che fabbricare un ASIC da zero;
- i master si producono in **dimensioni diverse**, i più grandi equivalenti a milioni di gate.

In pratica il chip esiste già, con le celle già al loro posto: il progetto sceglie quali celle usare e disegna **solo i fili** che le collegano. Le maschere degli strati inferiori sono le stesse per tutti i clienti, e ognuno paga solo quelle dei suoi pochi livelli di metal.

#### Confronto e scelta · [[Lez001-introduzione.pdf#page=61|p. 61]]–[[Lez001-introduzione.pdf#page=63|63]]

| FPGA | ASIC custom |
|---|---|
| costi non ricorrenti e tempi di prototipazione **minimi** | **ottimizzazione** di area, velocità e potenza |
| grande uso di area, prestazioni ridotte | costi non ricorrenti elevati; l'approccio più diffuso è il cell-based |

Come si sceglie (p.62):
- con **volumi ridotti** la FPGA è la scelta d'elezione;
- con **volumi molto elevati** è indispensabile l'ASIC custom, che minimizza i costi ricorrenti;
- lo **structured ASIC** è una **via di mezzo**.

Spesso un sistema si sviluppa prima su **FPGA**, per una prototipazione rapida ed economica, e poi passa a uno **structured ASIC** o a un **ASIC cell-based** quando il volume cresce. Alcune aziende (Intel, ON Semiconductor, Baysand…) offrono **servizi automatici di conversione da FPGA ad ASIC**.

![[lez001-intro-p62-confronto-costi-volume.png]]
*p.62: il costo in funzione del volume per FPGA, semi-custom e ASIC custom. Ogni tecnica è una retta che parte dai suoi costi fissi e sale con i costi variabili. La FPGA parte bassa ma sale ripida; l'ASIC parte alto ma sale piano. I tratteggi verticali segnano i volumi in cui conviene passare da una tecnica all'altra.*

La forma del grafico viene da $C_1 = C_F/N + C_V$:
- chi ha **costi fissi bassi** (FPGA) vince con pochi pezzi;
- chi ha **costi variabili bassi** (ASIC) vince con molti pezzi.

**Tabella di confronto (p.63):**

| | Standard cell ASIC | Structured ASIC | FPGA |
|---|---|---|---|
| **Vantaggi** | massime prestazioni: fino a $10^9$ transistori, clock nell'ordine dei GHz; minima potenza; minimi costi ricorrenti | costi non ricorrenti relativamente ridotti; dal progetto al prototipo in 6–9 mesi | minimi costi non ricorrenti; prototipo in settimane o pochi mesi; anche sistemi complessi con le FPGA più avanzate |
| **Svantaggi** | elevati costi non ricorrenti (CAD, maschere); time to market elevato, anche 18–24 mesi fino al prototipo | prestazioni inferiori agli ASIC standard cell; anche i costi ricorrenti sono maggiori | prestazioni limitate (milioni di porte equivalenti, clock fra decine e centinaia di MHz); elevata dissipazione; costo unitario elevato, fino a qualche migliaio di $ |
| **Commenti** | — | usati spesso per migliorare le prestazioni di sistemi nati su FPGA | usate in mercati a basso volume |

> ⚠️ Refuso della slide: fra gli svantaggi degli standard cell ASIC scrive «elevati costi **ricorrenti** (programmi CAD, maschere)». CAD e maschere sono costi **non ricorrenti**, come detto a p.27.

---

### Domande da esame

- Cosa sono i sistemi VLSI; differenza fra sistema, circuito integrato, chip e wafer.
- Legge di Moore e sua causa; nodo tecnologico; vantaggi della riduzione delle dimensioni.
- $C_1 = C_F/N + C_V$: costi fissi e variabili, da cosa dipendono.
- Costo di processo e resa: ricavare $C_{processo} \approx C_{wafer}(A/A_W)e^{AD}$ e commentare la dipendenza dall'area.
- Maschere e layout; leggere la sezione di un circuito CMOS.
- FPGA, structured ASIC, ASIC cell-based e full-custom: caratteristiche, confronto, scelta in base al volume.
- IDM, fabless, fonderie; SoC, IP soft e hard, co-design.

_Aggiornato: 2026-10-10 — file unico per il PDF_

## Lezione 2 — Tecniche di progetto dei sistemi VLSI

*Fonte: Lez002-TecnicheDiProgetto.pdf (1-63 pagine).*

> PDF: Lez002-TecnicheDiProgetto.pdf. Il numero stampato sulle slide coincide con la pagina del PDF.

La lezione spiega **come si progetta** un sistema VLSI:
- i livelli di astrazione attraversati dal progetto;
- il flusso a celle standard e il problema della chiusura del timing;
- il back-end: floorplan, piazzamento delle celle e routing.

---

### 1. Perché il progetto VLSI è difficile · [[Lez002-TecnicheDiProgetto.pdf#page=2|p. 2]]

Il progetto di un sistema VLSI è complicato per due motivi:
- **complessità elevata:** i circuiti contengono spesso **milioni di porte logiche** elementari;
- **time to market ridotto:** il nuovo dispositivo va immesso **presto sul mercato**, per la continua evoluzione tecnologica e la concorrenza.

Le tecniche di progetto si basano quindi su tre **capisaldi**:
1. **programmi CAD** sofisticati (progettazione assistita al calcolatore);
2. diversi **livelli di astrazione**;
3. tecniche di **progettazione gerarchica**.

---

### 2. I livelli di astrazione · [[Lez002-TecnicheDiProgetto.pdf#page=3|p. 3]]–[[Lez002-TecnicheDiProgetto.pdf#page=12|12]]

Il progetto si completa **raffinando** la descrizione da un livello a quello successivo, sempre più dettagliato:

$$\text{Specifiche} \to \text{comportamentale} \to \text{RTL} \to \text{gate} \to \text{transistor} \to \text{layout} \to \text{specifiche rispettate?}$$

Se le specifiche sono rispettate il progetto è finito; altrimenti si torna indietro.

![[lez002-progetto-p3-livelli-astrazione.png]]
*p.3: la catena dei livelli. A sinistra la freccia «top-down», a destra «bottom-up»; il rombo finale verifica le specifiche.*

#### Specifiche · [[Lez002-TecnicheDiProgetto.pdf#page=4|p. 4]]
- Descrivono le **operazioni** che il sistema deve saper fare.
- Fissano i **parametri di prestazione**: **frequenza** operativa, **potenza** dissipata, **area** occupata sul chip.
- Sono un insieme di requisiti scritti in **linguaggio naturale**, e possono essere **incompleti o contraddittori**.

#### Descrizione comportamentale · [[Lez002-TecnicheDiProgetto.pdf#page=5|p. 5]]
- Il sistema è descritto da un **programma eseguibile**, scritto in un linguaggio ad alto livello: per esempio C o MATLAB.
- Si ottiene così:
  - una descrizione **univoca** del comportamento, che toglie le ambiguità delle specifiche;
  - la possibilità di **simulare** il sistema applicando in ingresso dei **vettori di test**, e di verificare che i risultati siano coerenti con le specifiche.

#### Descrizione RTL · [[Lez002-TecnicheDiProgetto.pdf#page=6|p. 6]]–[[Lez002-TecnicheDiProgetto.pdf#page=7|7]]
- **RTL** sta per *Register-Transfer Level*. Il sistema è descritto collegando **blocchi combinatori**, che calcolano funzioni logiche, con **elementi di memoria**, cioè **registri**.
- Si delinea la **struttura interna** del sistema, e se ne conosce con precisione il comportamento **in ogni ciclo di clock**.
- Si possono fare le **prime stime**, ancora approssimative, delle prestazioni.
- La descrizione è scritta in un **linguaggio di descrizione dell'hardware** (HDL), come **Verilog** o VHDL. Verilog è il linguaggio delle Lezioni 7–9.
- La descrizione RTL si chiama anche «**architettura**» del sistema.

![[lez002-progetto-p7-microcontrollore-rtl.png]]
*p.7: RTL di un microcontrollore a 16 bit. Si riconoscono:*
- *i **registri**: Data e Op (caricano il dato e il codice operativo), l'accumulatore, il Program Counter, il flag zero, tutti con il reset;*
- *la **logica combinatoria**: l'ALU, il blocco di controllo, i multiplexer.*

#### Descrizione a livello gate · [[Lez002-TecnicheDiProgetto.pdf#page=8|p. 8]]–[[Lez002-TecnicheDiProgetto.pdf#page=9|9]]
- I blocchi dell'RTL sono descritti come **interconnessione di porte logiche elementari**.
- L'insieme delle porte disponibili si chiama **libreria**.
- La **netlist** è il listato che **elenca le celle usate** e ne descrive i **collegamenti**.
- A questo livello le stime di **area, velocità e potenza** sono **molto più accurate**.

**Sintesi automatica (p.9):** passare da RTL a gate può essere **estremamente complesso**, perché la netlist può avere centinaia di migliaia o milioni di gate. I **programmi di sintesi** fanno questo passaggio in modo **quasi del tutto automatico**: da una descrizione HDL a livello RTL producono una **netlist equivalente**.

#### Livello transistor · [[Lez002-TecnicheDiProgetto.pdf#page=10|p. 10]]
- Le celle della libreria sono realizzate con **NMOS e PMOS**, ognuno con le sue dimensioni di canale.
- I transistori formano **porte CMOS complesse**, strutture a **porte di trasmissione**, **logiche dinamiche**, ecc.
- Anche qui il circuito è descritto da una **netlist** (per esempio un listato **SPICE**), che si **simula** per verificare il funzionamento e valutare le prestazioni.

#### Livello layout · [[Lez002-TecnicheDiProgetto.pdf#page=11|p. 11]]–[[Lez002-TecnicheDiProgetto.pdf#page=12|12]]
- Il sistema è descritto in modo **geometrico**: un insieme di **rettangoli** di polisilicio, di diffusioni N e P, di metal, che insieme formano i transistori e le linee di interconnessione.
- Le informazioni del layout servono a realizzare le **maschere** fotolitografiche.
- Dal layout si ottiene l'**area esatta** del circuito.
- **Solo a livello layout** si calcolano con precisione i **parametri parassiti delle interconnessioni**, quindi solo qui si valutano accuratamente **frequenza** e **potenza**.

**Piazzamento e collegamento automatico (p.12):** il layout di un circuito VLSI può avere **miliardi di rettangoli**, quindi servono programmi CAD per il layout automatico. I programmi di **piazzamento e collegamento** (*place and route*) partono dalla **netlist** a livello gate e dalla **geometria delle celle standard**, e generano il layout. Le celle sono allineate su **righe parallele**, separate da **canali di collegamento**.

---

### 3. Flussi top-down e bottom-up · [[Lez002-TecnicheDiProgetto.pdf#page=13|p. 13]]–[[Lez002-TecnicheDiProgetto.pdf#page=17|17]]

- Il flusso che parte dalle specifiche e arriva al layout è **top-down** (dall'alto in basso).
- **Spesso non basta.** Le prestazioni si valutano con precisione **solo a livello layout**. Partendo da una certa descrizione RTL, quindi, non si può essere sicuri che il circuito finale rispetti le specifiche di potenza, area e velocità.
- Se le specifiche non sono rispettate bisogna **migliorare il progetto in verso bottom-up**: si risale a un livello superiore, si modifica, e si ridiscende.

Si può risalire a tre livelli diversi:

| Si risale a… | Cosa si può fare | Sforzo | Miglioramento |
|---|---|---|---|
| **Layout** (p.15) | ottimizzare **piazzamento e collegamento** delle celle per **ridurre i parassiti** | ridotto | limitato |
| **Gate** (p.16) | cambiare per esempio la **struttura dei circuiti aritmetici**, oppure i **vincoli** dati alla sintesi | maggiore: ogni modifica a livello gate richiede **un nuovo layout** | più significativo |
| **RTL** (p.17) | ridurre la potenza introducendo forme di **parallelismo**, o **disabilitando i blocchi** inutili in certe modalità | molto elevato: si ripassa per più livelli prima di avere il nuovo circuito | molto significativo |

La regola: **più in alto si risale, più si può cambiare e più si guadagna, ma più costa.**

![[lez002-progetto-p17-bottom-up-rtl.png]]
*p.17: il ritorno fino al livello RTL. Le pp. 15 e 16 mostrano i ritorni al layout e al gate.*

---

### 4. Progettazione gerarchica · [[Lez002-TecnicheDiProgetto.pdf#page=18|p. 18]]–[[Lez002-TecnicheDiProgetto.pdf#page=19|19]]

A **ogni livello di astrazione** si usa la progettazione gerarchica: ogni elemento del progetto si **divide ricorsivamente** in elementi più semplici, fino ad arrivare a elementi **«atomici»**, di complessità ridotta.

**Esempio a livello RTL (p.19):**
1. il microcontrollore di p.7 contiene un'**ALU**;
2. l'ALU è divisa in **3 sottoblocchi**: un blocco **aritmetico** (*Aritm*), un blocco **booleano** (*bool*) e un **multiplexer**, comandato da *mode*, che sceglie fra le due uscite;
3. il blocco aritmetico si divide a sua volta in un **moltiplicatore**, un **addizionatore** e un **ulteriore blocco combinatorio** (*b_op*, che prepara il secondo operando), più un multiplexer comandato da *m*.

![[lez002-progetto-p19-progettazione-gerarchica.png]]
*p.19: microcontrollore → ALU → blocco aritmetico.*

Ogni blocco si progetta e si verifica **separatamente**, e la complessità resta gestibile. Lo stesso blocco *Aritm* torna nella [[lez007-verilog-01|Lezione 7]] come esempio di modulo Verilog.

---

### 5. ASIC cell-based e flusso semicustom · [[Lez002-TecnicheDiProgetto.pdf#page=20|p. 20]]–[[Lez002-TecnicheDiProgetto.pdf#page=24|24]]

#### Le celle standard · [[Lez002-TecnicheDiProgetto.pdf#page=20|p. 20]]–[[Lez002-TecnicheDiProgetto.pdf#page=21|21]]
- Negli ASIC attuali l'elemento atomico del progetto è una **cella** di una **libreria di celle standard**.
- Le celle sono **legate alla tecnologia** e **pre-caratterizzate**, per esempio dalla fonderia.
- Il circuito si progetta **collegando celle standard e IP**.
- La produttività è **molto maggiore** del full-custom: non si progetta né si verifica il layout di nessuna cella, e si usano CAD potenti. **È la tecnica digitale prevalente.**
- Organizzazione:
  - **tutte le celle hanno la stessa altezza**; la larghezza varia con la funzione, il numero di ingressi e le $W$ dei MOS;
  - le celle sono in **righe**, e affiancandole le **linee di alimentazione si collegano da sole**;
  - i **canali di collegamento** lasciano passare i fili fra i terminali delle celle;
  - si usano **più livelli di metal**.

**Porta, cella e istanza.** Sono tre cose diverse:
- una **porta logica** è una funzione, per esempio «NAND a 2 ingressi», senza forma né dimensioni;
- una **cella** è il layout già pronto di una porta **in una certa dimensione** (NAND2_X1, NAND2_X2…), con pin e ritardi noti;
- un'**istanza** è una copia di una cella usata nel circuito, con un nome (U1, U2…). La stessa cella può avere molte istanze.

#### Front-end e back-end · [[Lez002-TecnicheDiProgetto.pdf#page=22|p. 22]]–[[Lez002-TecnicheDiProgetto.pdf#page=23|23]]
Il flusso a celle standard si divide in due fasi. Per le FPGA le fasi sono concettualmente simili.

**Front-end:**
1. il sistema si descrive a **livello RTL** in un **HDL**;
2. si assegnano i **vincoli di temporizzazione** (per esempio la frequenza di clock);
3. la **sintesi logica** produce la **netlist**: il sistema come interconnessione di celle di libreria.

**Back-end** (l'implementazione fisica):
1. il sistema si **partiziona**;
2. le celle si **piazzano** sul chip (*placement*);
3. le celle si **collegano** con interconnessioni metalliche (*routing*);
4. sul layout ottenuto si fa una **verifica finale**: si controlla che il sistema funzioni anche considerando i **parassiti $R$ e $C$** delle interconnessioni.

![[lez002-progetto-p23-semicustom-flow.png]]
*p.23: descrizione RTL → simulazione pre-layout → sintesi → netlist → floorplanning → placement → routing → tape-out. L'estrazione dei parassiti e la simulazione post-layout verificano il layout.*

#### Chiusura del timing · [[Lez002-TecnicheDiProgetto.pdf#page=24|p. 24]]
- I **parassiti del layout** contano moltissimo per le prestazioni.
- Durante la sintesi logica il layout **non esiste ancora**: l'effetto dei fili si può solo **stimare**.
- Se dopo il place and route il circuito **non raggiunge le prestazioni** richieste, servono **altre iterazioni** del progetto, finché le specifiche sono rispettate. Raggiungere questo punto si chiama **chiusura del timing**.

![[lez002-progetto-p24-chiusura-timing.png]]
*p.24: la freccia «Design Iteration» riporta dal back-end all'inizio del front-end.*

---

### 6. Stimare i fili in sintesi · [[Lez002-TecnicheDiProgetto.pdf#page=25|p. 25]]–[[Lez002-TecnicheDiProgetto.pdf#page=28|28]]

#### Wireload model · [[Lez002-TecnicheDiProgetto.pdf#page=25|p. 25]]–[[Lez002-TecnicheDiProgetto.pdf#page=27|27]]
Per ridurre la probabilità di dover ripetere il progetto, bisogna stimare l'effetto dei fili **già in sintesi**. Il metodo più semplice è il **wireload model**.

**Idea:** la lunghezza di un'interconnessione, e quindi i suoi parassiti, è una **funzione crescente** di due cose:
- il **fan-out** del driver, cioè quante porte deve raggiungere;
- l'**area del blocco** a cui il filo appartiene.

Entrambe le ipotesi sono ragionevoli:
- un filo che collega un'uscita agli ingressi di **6 porte** (fan-out 6) è molto probabilmente **più lungo** di uno con fan-out 1;
- a parità di fan-out, un filo in un blocco di 200 µm × 200 µm è molto probabilmente **più lungo** che in un blocco di 20 µm × 20 µm.

**La tabella (p.26):** dà il **carico capacitivo atteso** in funzione del fan-out e dell'area del blocco. I valori sono ricavati **euristicamente** da statistiche su circuiti già piazzati e collegati.

![[lez002-progetto-p26-wireload-tabella.png]]
*p.26: righe = dimensione del blocco (da 0.5×0.5 a 6×6 mm²), colonne = fan-out (da 1 a 16). L'unità non è indicata. La capacità cresce con il fan-out e con l'area.*

**I limiti (p.27):** i valori sono solo **indicativi**, e per alcune net possono essere **molto imprecisi**. Nell'esempio:
- le net **A** e **B** hanno entrambe fan-out 1, quindi ricevono **la stessa capacità**. È un errore grande: B è molto più lunga, $C_b \gg C_a$;
- la net **C** ha fan-out 4, quindi riceve una capacità $C_c$ **molto maggiore** di $C_b$, anche se le due net hanno **lunghezza confrontabile**.

Il wireload model sa **quante** porte deve raggiungere un filo, ma non **dove** sono.

![[lez002-progetto-p27-wireload-esempio.png]]
*p.27: le net A (corta), B (lunga) e C (fan-out 4) in un blocco a righe.*

#### Sintesi fisica e in-place optimization · [[Lez002-TecnicheDiProgetto.pdf#page=28|p. 28]]
I CAD più recenti usano tecniche più avanzate:
- **sintesi fisica:** già durante la sintesi si fa un **piazzamento e collegamento di tentativo** delle celle, che dà una stima accurata dei parassiti;
- **in-place optimization:** durante il place and route si **modificano le net più critiche** per il timing:
  - si **aggiungono buffer**;
  - si **cambiano le dimensioni delle celle**;
  - si **risintetizza** una parte del circuito.

Sintesi e place and route **non sono più fasi nettamente separate**.

![[lez002-progetto-p28-sintesi-fisica.png]]
*p.28: la sintesi fisica sulla sintesi logica, l'in-place optimization su placement e routing.*

---

### 7. Floorplanning · [[Lez002-TecnicheDiProgetto.pdf#page=29|p. 29]]–[[Lez002-TecnicheDiProgetto.pdf#page=31|31]]

Il piazzamento comincia con il **floorplanning**: si decide dove mettere i **macroblocchi** del sistema (memorie, IP, blocchi di celle standard, terminali di I/O), lasciando lo spazio necessario fra i blocchi.

Durante il floorplan si decidono:
- l'organizzazione dei **blocchi** sul chip;
- la posizione dei **terminali di I/O**;
- posizione e numero dei **terminali di alimentazione**;
- il tipo di **distribuzione delle alimentazioni**;
- il modo di **distribuire il clock**.

**Obiettivi:** **minimizzare l'area** del chip e **minimizzare i ritardi**.

![[lez002-progetto-p31-chip-planning.png]]
*p.31, chip planning:*
- *sul bordo i pad di I/O;*
- *attorno al core l'anello di alimentazione (core power ring), più una power stripe;*
- *le righe di celle standard;*
- *una macro RAM con il suo anello di alimentazione e l'halo, cioè la zona di rispetto attorno al blocco.*

---

### 8. Piazzamento delle celle standard · [[Lez002-TecnicheDiProgetto.pdf#page=32|p. 32]]–[[Lez002-TecnicheDiProgetto.pdf#page=42|42]]

#### Cosa si sa di ogni cella · [[Lez002-TecnicheDiProgetto.pdf#page=33|p. 33]]–[[Lez002-TecnicheDiProgetto.pdf#page=34|34]]
Di ogni cella della libreria si conoscono:
- la **posizione esatta dei terminali** di ingresso e di uscita, che serve al routing;
- la **caratterizzazione** di **ritardi** e **potenza**, che serve alla sintesi e all'analisi dei tempi.

**Esempio:** la NAND a 3 ingressi di STMicroelectronics. Ogni ritardo è della forma
$$t_p = t_0 + k_C\,C + k_T\,T$$
dove $C$ è la **capacità di carico** e $T$ il **tempo di salita/discesa dell'ingresso**. La tabella è data in due condizioni operative:

| Cammino | 1.2 V – 125 °C | 1.6 V – −40 °C |
|---|---|---|
| In1 → $t_{pLH}$ | $0.073 + 7.98C + 0.317T$ | $0.020 + 2.73C + 0.253T$ |
| In1 → $t_{pHL}$ | $0.069 + 8.43C + 0.364T$ | $0.018 + 2.14C + 0.292T$ |
| In2 → $t_{pLH}$ | $0.101 + 7.97C + 0.318T$ | $0.026 + 2.38C + 0.255T$ |
| In2 → $t_{pHL}$ | $0.097 + 8.42C + 0.325T$ | $0.023 + 2.14C + 0.269T$ |
| In3 → $t_{pLH}$ | $0.120 + 8.00C + 0.318T$ | $0.031 + 2.37C + 0.258T$ |
| In3 → $t_{pHL}$ | $0.110 + 8.41C + 0.280T$ | $0.027 + 2.15C + 0.223T$ |

Le unità non sono indicate.

Come si legge la tabella:
- il ritardo cresce **con il carico** (termine in $C$) e **con la lentezza dell'ingresso** (termine in $T$);
- i tre ingressi non sono equivalenti;
- la stessa cella è **circa tre volte più lenta** a 1.2 V e 125 °C che a 1.6 V e −40 °C. Per questo le celle si caratterizzano in più condizioni.

![[lez002-progetto-p34-nand3-standard-cell.png]]
*p.34: il layout della cella NAND3, con i binari VDD e GND, i gate in polisilicio e i pin di I/O.*

#### Due livelli di metal · [[Lez002-TecnicheDiProgetto.pdf#page=35|p. 35]]–[[Lez002-TecnicheDiProgetto.pdf#page=37|37]]
- Su una riga le celle sono affiancate e **condividono le linee di alimentazione**.
- Con **due soli livelli** di metal se ne usa uno (per esempio **metal1**) per i fili **orizzontali** e l'altro (**metal2**) per quelli **verticali**. Le **via** collegano le tracce orizzontali a quelle verticali.
- Fra una riga di celle e la successiva si lascia un **canale di collegamento**, dove si completano i fili.
- Esempio (p.36): collegare i pin A-A, B-B, C-C fra due righe.
- **Il problema (p.37):** in una vecchia tecnologia a due livelli i canali di routing sono evidentissimi, e **la maggior parte dell'area è occupata dai fili**. La **percentuale di utilizzo dell'area**, cioè area delle porte / area totale, è **scadente**.

![[lez002-progetto-p36-routing-due-livelli.png]]
*p.36: routing nel canale, con metal1 orizzontale e metal2 verticale.*

![[lez002-progetto-p37-layout-due-livelli.png]]
*p.37: un blocco reale a due livelli di metal; i canali di routing occupano gran parte dell'area.*

#### Molti livelli di metal · [[Lez002-TecnicheDiProgetto.pdf#page=38|p. 38]]–[[Lez002-TecnicheDiProgetto.pdf#page=41|41]]
- Con **più livelli** di metal la percentuale di utilizzo **migliora notevolmente**.
- Le celle usano solo i **primi due livelli**; i fili usano quelli **superiori** (per esempio da metal3 a metal8) e passano **sopra le celle**. L'area dei canali si riduce drasticamente.
- Le celle della riga adiacente sono **ruotate di 180°** e piazzate **senza lasciare canali**: due righe vicine condividono la stessa linea di alimentazione.
- Le tecnologie attuali hanno **una decina** di livelli di metal per le interconnessioni.
- Esempio (p.40): A-A e B-B con **metal3 verticale** e **metal4 orizzontale**, sopra le celle.
- Con **sette livelli** (p.41) le celle sono «**nascoste**» sotto i fili, e l'utilizzo **supera il 90 %**.

![[lez002-progetto-p39-piu-livelli-metal.png]]
*p.39: due righe a contatto, la seconda ribaltata.*

![[lez002-progetto-p41-sette-livelli-metal.png]]
*p.41: blocco a sette livelli di metal, con le celle coperte dai fili.*

#### Alimentazioni · [[Lez002-TecnicheDiProgetto.pdf#page=42|p. 42]]
Le linee orizzontali di alimentazione delle righe sono collegate fra loro da **strisce verticali** (*power stripes*).

![[lez002-progetto-p42-alimentazioni.png]]
*p.42: a sinistra il layout con le sole strisce di alimentazione, a destra lo stesso layout dopo il routing dei segnali.*

---

### 9. Channel routing e algoritmo left-edge · [[Lez002-TecnicheDiProgetto.pdf#page=43|p. 43]]–[[Lez002-TecnicheDiProgetto.pdf#page=59|59]]

#### Il canale · [[Lez002-TecnicheDiProgetto.pdf#page=43|p. 43]]–[[Lez002-TecnicheDiProgetto.pdf#page=46|46]]
Si considera il caso più semplice, con **due soli layer** per i fili, metal1 e metal2. Con più livelli gli algoritmi sono simili, ma più sofisticati.

> ⚠️ Il «canale» di routing **non è il canale del MOSFET**. Quello del MOSFET è il silicio sotto il gate, dentro ogni transistore. Il canale di routing è la **striscia vuota fra due righe di celle**, dove passano i fili di metal.

- I **terminali** da collegare stanno sui **lati superiore e inferiore** del canale.
- Il canale è diviso in **tracce orizzontali** (le *tracce*) e **tracce verticali**, che formano una **griglia** su cui si allineano i fili.
- La **distanza minima fra due tracce** è fissata dalle **regole di progetto**: la minima distanza fra due linee di metallo, o fra una linea e una via.
- Le linee orizzontali e quelle verticali stanno su **due layer di metal diversi**, collegati dalle via. Così un filo orizzontale può passare sopra uno verticale senza toccarlo.
- **L'altezza del canale dipende dal numero di tracce orizzontali** usate.
- **Obiettivo:** fare tutti i collegamenti con un canale di **altezza minima**, per ridurre l'area.
- L'algoritmo più semplice è il **left-edge**.

![[lez002-progetto-p44-channel-routing.png]]
*p.44: un canale con tracce orizzontali e verticali.*

**Il problema dell'esempio (p.46):** collegare tutti i terminali con la stessa etichetta.

| Colonna | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **sopra** | – | N1 | N4 | N5 | N1 | N6 | N7 | – | N4 | N9 | N10 | N10 |
| **sotto** | N2 | N3 | N5 | N3 | N5 | N2 | N6 | N8 | N9 | N8 | N7 | N9 |

Nel left-edge ogni net usa **un solo tratto orizzontale**, su una traccia, da cui scendono e salgono i tratti verticali verso i suoi pin. Il tratto orizzontale deve coprire tutte le colonne dal pin **più a sinistra** a quello **più a destra** della net: questo insieme di colonne è il suo **intervallo**. Due net possono stare sulla stessa traccia **solo se i loro intervalli non hanno colonne in comune**, altrimenti i due fili si toccherebbero.

| Net | N1 | N2 | N3 | N4 | N5 | N6 | N7 | N8 | N9 | N10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Intervallo | 2–5 | 1–6 | 2–4 | 3–9 | 3–5 | 6–7 | 7–11 | 8–10 | 9–12 | 11–12 |

#### Il grafo dei vincoli verticali · [[Lez002-TecnicheDiProgetto.pdf#page=47|p. 47]]–[[Lez002-TecnicheDiProgetto.pdf#page=52|52]]
**Che cos'è un grafo (p.48):**
- un insieme di **nodi** collegati da **archi**;
- è **non orientato** se gli archi non hanno un verso, **orientato** se ce l'hanno;
- agli archi si può associare un **peso**.

**Il vincolo verticale:**
- Supponiamo che in una colonna ci siano un pin della net X **in alto** e un pin della net Y **in basso**.
- Il tratto verticale di X scende dall'alto fino alla traccia di X, quello di Y sale dal basso fino alla traccia di Y. I due tratti stanno nella stessa colonna e sullo stesso layer.
- Perché non si tocchino, **X deve stare su una traccia più alta di Y**.
- Si rappresenta con un arco orientato **X → Y**.

Ci si muove **dall'alto in basso**, occupando prima la traccia più alta, e **da sinistra a destra**. Colonna per colonna:
- colonna 2: N1 sopra N3, quindi **N1 → N3** (p.49);
- colonna 3: **N4 → N5** (p.50);
- colonna 4: **N5 → N3** (p.51);
- e così via: N1 → N5, N6 → N2, N7 → N6, N4 → N9, N9 → N8, N10 → N7, N10 → N9.

Le colonne 1 e 8 hanno un solo pin e non creano vincoli.

![[lez002-progetto-p52-vcg-completo.png]]
*p.52: il grafo dei vincoli verticali completo.*

#### L'algoritmo · [[Lez002-TecnicheDiProgetto.pdf#page=52|p. 52]]–[[Lez002-TecnicheDiProgetto.pdf#page=57|57]]
1. **Passo 1:** si costruisce il **grafo dei vincoli verticali**.
2. **Passo 2:** si riempiono le tracce **dall'alto**. Per ogni traccia:
   - si considerano le net **da cui escono solo archi**, cioè quelle che non devono stare sotto nessuna net non ancora piazzata;
   - da sinistra a destra, si piazza la net **più a sinistra** e poi ogni altra net che **non interferisce** con quelle già piazzate;
   - le net piazzate si **eliminano dal grafo**, e si passa alla traccia successiva.

Svolgimento dell'esempio:

| Traccia | Net libere | Piazzate | Scartate |
|---|---|---|---|
| 1 (pp. 53–54) | N1, N4, N10 | **N1, N10** | N4: interferisce con N1 |
| 2 (p.55) | N4, N7 | **N4** | N7: interferisce con N4 |
| 3 (p.56) | N5, N7, N9 | **N5, N7** | N9: interferisce con N7 |
| 4 | N3, N6, N9 | **N3, N6, N9** | — |
| 5 | N2, N8 | **N2, N8** | — |

**Risultato (p.57): servono 5 tracce orizzontali.**

Perché le net libere cambiano a ogni traccia:
- **traccia 2:** dopo N1 e N10 si libera N7, che aveva sopra solo N10;
- **traccia 3:** dopo N4 si liberano N5 (vincolata da N1 e N4) e N9 (vincolata da N4 e N10);
- **traccia 4:** dopo N5 e N7 si liberano N3 e N6;
- **traccia 5:** dopo N6 e N9 si liberano N2 e N8.

![[lez002-progetto-p56-left-edge-traccia3.png]]
*p.56: N5 e N7 sulla terza traccia; nel grafo restano N3, N6, N9, N2, N8.*

![[lez002-progetto-p57-left-edge-risultato.png]]
*p.57: il risultato con 5 tracce.*

#### Il dogleg · [[Lez002-TecnicheDiProgetto.pdf#page=58|p. 58]]–[[Lez002-TecnicheDiProgetto.pdf#page=59|59]]
- Il left-edge **può fallire**, e va modificato, quando il grafo dei vincoli contiene un **ciclo**.
- Esempio (p.58): in alto N1, –, N2; in basso N2, –, N1.
  - Nella colonna 1 N1 deve stare sopra N2 (N1 → N2).
  - Nella colonna 3 N2 deve stare sopra N1 (N2 → N1).
  - N1 dovrebbe stare sopra **e** sotto N2: con un solo tratto orizzontale per net è impossibile.
- Soluzione: il **dog-leg routing**, in cui **una stessa net può usare più tracce orizzontali**. Nell'esempio N1 usa **due tracce**, collegate da un tratto verticale nella colonna centrale libera; N2 sta sulla traccia intermedia.

![[lez002-progetto-p58-dogleg-problema.png]]
*p.58: il canale e il ciclo N1 → N2 → N1.*

![[lez002-progetto-p59-dogleg-soluzione.png]]
*p.59: la soluzione dogleg con tre tracce.*

---

### 10. Routing multi-layer e maze routing · [[Lez002-TecnicheDiProgetto.pdf#page=60|p. 60]]–[[Lez002-TecnicheDiProgetto.pdf#page=63|63]]

#### Routing multi-layer · [[Lez002-TecnicheDiProgetto.pdf#page=60|p. 60]]
Di solito si riserva **una direzione a ogni layer**: per esempio metal2 e metal4 per i fili orizzontali, metal3 e metal5 per quelli verticali. In alcuni casi si toglie questo vincolo per ottimizzare ancora il routing.

#### Area routing e algoritmo di Lee · [[Lez002-TecnicheDiProgetto.pdf#page=61|p. 61]]–[[Lez002-TecnicheDiProgetto.pdf#page=62|62]]
Esistono molti algoritmi per il routing di regioni che **non hanno la forma di un semplice canale rettangolare**. L'**algoritmo di Lee** (*maze routing*) trova il **cammino più breve** fra due pin **anche in presenza di ostacoli**.

Per andare da S a T l'algoritmo ha due passi:
1. **Propagazione:** da S si scrive **1** nelle celle libere adiacenti, poi **2** in quelle adiacenti alle celle con 1, e così via. È un'**onda** che si allarga aggirando gli ostacoli; ogni cella riceve la sua distanza da S. Ci si ferma quando l'onda raggiunge T.
2. **Ri-tracciamento:** da T si torna a S passando ogni volta a una cella adiacente con numero **inferiore di 1**. Il percorso ottenuto è il più breve; se ci sono più scelte possibili, i cammini minimi sono più d'uno.

![[lez002-progetto-p62-maze-routing.png]]
*p.62: a sinistra la propagazione, a destra il ri-tracciamento, con due cammini minimi (rosso e verde).*

#### L'ordine delle net · [[Lez002-TecnicheDiProgetto.pdf#page=63|p. 63]]
- Nel maze routing **l'ordine** in cui si collegano le net **cambia il risultato**.
- Le net collegate per prime sono **privilegiate**. Le altre trovano i fili già fatti come **ostacoli aggiuntivi**.
- Nell'esempio si collega prima la net *a*, e il collegamento della net *b* diventa **molto più lungo**.

![[lez002-progetto-p63-ordine-net.png]]
*p.63: collegando prima a-a′, la net b-b′ deve fare un lungo giro.*

---

### Domande da esame

- Capisaldi del progetto VLSI; livelli di astrazione e cosa si valuta a ciascuno; netlist e libreria.
- Top-down e bottom-up: i tre ritorni con sforzo e guadagno.
- Progettazione gerarchica, con l'esempio dell'ALU.
- Front-end e back-end; chiusura del timing; wireload model e suoi limiti; sintesi fisica e in-place optimization.
- Floorplanning: cosa si decide e con quali obiettivi.
- Cosa si conosce di una cella standard; leggere la tabella dei ritardi.
- Due livelli di metal contro molti livelli; percentuale di utilizzo; power stripes.
- Channel routing: intervalli, grafo dei vincoli verticali, left-edge passo per passo, dogleg.
- Maze routing: propagazione, ri-tracciamento, ordine delle net.

_Aggiornato: 2026-10-10 — file unico per il PDF_

## Lezione 3 — Caratteristiche e modelli per il transistore MOS

*Fonte: Lez003-MOS.pdf (1-57 pagine).*

> PDF: Lez003-MOS.pdf. Il numero stampato sulle slide coincide con la pagina del PDF.

I circuiti digitali sono realizzati in **logica CMOS**: per valutarne le prestazioni bisogna conoscere le caratteristiche di NMOS e PMOS. La lezione:
- richiama il modello del primo ordine del MOS;
- mostra perché quel modello non vale per i dispositivi attuali (effetti di canale corto) e introduce un modello più adatto, l'**α-power law**;
- studia il MOS **spento**, che non è mai del tutto spento (correnti di leakage);
- presenta le nuove generazioni di dispositivi.

Lo scopo non è studiare la fisica dei modelli, ma usarli in modo semplice (p.2).

---

### 1. Il transistore MOS · [[Lez003-MOS.pdf#page=3|p. 3]]–[[Lez003-MOS.pdf#page=6|6]]

#### Struttura dell'NMOS · [[Lez003-MOS.pdf#page=3|p. 3]]
- **Source** e **drain** sono due regioni di **tipo N** dentro un **substrato di tipo P**.
- Fra source e drain c'è il **canale**. Sopra il canale c'è un sottile strato di **ossido** isolante, e sopra l'ossido il **gate**.
- Il substrato, o **body**, si collega al **nodo a potenziale più basso** del circuito. Così le giunzioni fra source/drain (N) e substrato (P) sono sempre **polarizzate in inversa**, e non conducono.
- Il dispositivo **conduce quando $V_{GS} > V_T$**, dove $V_T$ è la **tensione di soglia**.

![[lez003-mos-p3-nmos-struttura.png]]
*p.3: l'NMOS, con source e drain $n^+$, il canale di lunghezza $L$ e larghezza $W$, l'ossido e il gate.*

> ⚠️ La slide scrive che in conduzione «la corrente fluisce dal source verso il drain». Questo vale per gli **elettroni**, che nell'NMOS vanno da source a drain. La **corrente convenzionale** va nel verso opposto, **da drain a source**, come indica la freccia del simbolo.

#### Simboli · [[Lez003-MOS.pdf#page=4|p. 4]]
- Nel corso si usano i **simboli semplificati** a tre terminali (G, D, S). La freccia sul source indica il verso della corrente.
- Il simbolo con il quarto terminale (il body) non si usa, per non appesantire gli schemi.

![[lez003-mos-p4-nmos-simboli.png]]
*p.4: i simboli dell'NMOS.*

> ⚠️ A p.4 la slide giustifica l'omissione del body dicendo che «B è collegato all'alimentazione positiva». È la frase della slide del PMOS copiata: per l'NMOS il body va al potenziale **più basso**, come detto a p.3.

#### Geometria · [[Lez003-MOS.pdf#page=5|p. 5]]
- I parametri geometrici principali sono la **lunghezza di canale $L$** (la distanza fra source e drain, nella direzione della corrente) e la **larghezza di canale $W$** (perpendicolare alla corrente).
- In logica CMOS **tutti i dispositivi hanno la $L$ minima** consentita dalla tecnologia, perché riducendo $L$ **migliorano tutti** i parametri: velocità, area, potenza.
- **$W$ è il grado di libertà del progettista.**

![[lez003-mos-p5-struttura-l-w.png]]
*p.5: $L$ e $W$.*

#### Capacità di gate · [[Lez003-MOS.pdf#page=6|p. 6]]
Gate e canale formano un **condensatore a facce piane e parallele**: un'armatura è il gate, l'altra il canale, il dielettrico è l'ossido. L'area delle armature è $W \cdot L$, la loro distanza è lo spessore dell'ossido $t_{ox}$. Come per ogni condensatore piano, $C = \varepsilon \cdot \text{area}/\text{distanza}$:

> 🧮 $$C_G = \varepsilon_{ox}\,\frac{W L}{t_{ox}} = W L\, C'_{ox},\qquad C'_{ox} = \frac{\varepsilon_{ox}}{t_{ox}}$$

- $\varepsilon_{ox}$: costante dielettrica dell'ossido di gate;
- $t_{ox}$: spessore dell'ossido;
- $C'_{ox}$: capacità di gate **per unità di area** (F/m²). Dipende solo dalla tecnologia, mentre $WL$ dipende dal progetto.

![[lez003-mos-p6-capacita-gate.png]]
*p.6: il condensatore fra gate e canale.*

---

### 2. Il modello del primo ordine · [[Lez003-MOS.pdf#page=7|p. 7]]–[[Lez003-MOS.pdf#page=9|9]]

#### Le equazioni · [[Lez003-MOS.pdf#page=7|p. 7]]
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

#### Cosa prevede il modello · [[Lez003-MOS.pdf#page=8|p. 8]]
Le caratteristiche del modello semplificato mostrano tre cose:
1. **netta separazione** fra triodo e pinch-off: la corrente diventa costante appena $V_{DS}$ supera $V_{GS}-V_T$;
2. in pinch-off $I_D$ cresce **quadraticamente** con $V_{GS}$: a passi uguali di $V_{GS}$ le curve si allontanano sempre di più;
3. corrente **trascurabile** in interdizione.

![[lez003-mos-p8-level1-caratteristiche.png]]
*p.8: le caratteristiche $I_D$–$V_{DS}$ del level 1. La curva tratteggiata $V_{DS} = V_{GS}-V_T$ separa la zona resistiva (triodo) da quella di saturazione.*

#### Il modello non vale per i dispositivi attuali · [[Lez003-MOS.pdf#page=9|p. 9]]
Le caratteristiche di un dispositivo attuale sono **molto diverse** da quelle del primo ordine. Le differenze sono tanto maggiori quanto **più piccola è $L$**:
- il primo ordine vale per dispositivi a **canale lungo**, con $L > 1$ µm;
- i dispositivi attuali hanno $L$ di **decine di nm** o meno.

![[lez003-mos-p9-iv-45nm.png]]
*p.9: caratteristiche di un NMOS da 45 nm, $V_{DD}$ = 1.1 V. La transizione fra triodo e saturazione è graduale, la corrente in saturazione continua a crescere con $V_{DS}$, e le curve sono quasi equispaziate.*

---

### 3. Gli effetti di canale corto · [[Lez003-MOS.pdf#page=10|p. 10]]–[[Lez003-MOS.pdf#page=12|12]]

Per capire i limiti del primo ordine bisogna conoscere i fenomeni dei dispositivi «a canale corto» e il loro effetto sulle caratteristiche **in conduzione**. I più importanti sono tre:
1. la **saturazione della velocità** dei portatori;
2. la **dipendenza della mobilità da $V_{GS}$**;
3. il **DIBL** (*Drain Induced Barrier Lowering*).

---

### 4. La degradazione della mobilità · [[Lez003-MOS.pdf#page=13|p. 13]]–[[Lez003-MOS.pdf#page=14|14]]

Quando il MOS conduce, la corrente dipende dal fattore
$$K = C'_{ox}\,\frac{W}{L}\,\mu$$

$\mu$ è la **mobilità**: lega la **velocità media** $v$ dei portatori (elettroni nell'NMOS, lacune nel PMOS) al **campo elettrico** $E$ fra drain e source:
$$|v| = \mu\cdot E,\qquad E \approx \frac{V_{DS}}{L}$$

Nel modello del primo ordine $\mu$ è costante. In realtà **non lo è**: due fenomeni la **riducono**:
1. $\mu$ diminuisce quando cresce **$V_{DS}$** → saturazione della velocità (sezione 5);
2. $\mu$ diminuisce quando cresce **$V_{GS}$** → sezione 6.

Si noti che $E \approx V_{DS}/L$: a parità di tensione, **più $L$ è piccola, più il campo è intenso**. Nei dispositivi corti i campi sono quindi molto più forti che in quelli lunghi.

---

### 5. La saturazione della velocità · [[Lez003-MOS.pdf#page=15|p. 15]]–[[Lez003-MOS.pdf#page=18|18]]

#### Il fenomeno · [[Lez003-MOS.pdf#page=15|p. 15]]–[[Lez003-MOS.pdf#page=16|16]]
Quando il campo $E$ cresce, la relazione lineare $|v| = \mu E$ smette di valere: la velocità dei portatori **non è più proporzionale al campo**, ma **tende a saturare** a un valore massimo $v_{sat}$.

![[lez003-mos-p16-velocita-vs-campo.png]]
*p.16: la velocità in funzione del campo. Prima una zona lineare, poi la saturazione a $v = v_{sat}$.*

#### Il modello semplificato · [[Lez003-MOS.pdf#page=17|p. 17]]
Si suppone che la velocità sia proporzionale al campo fino a un **campo critico $E_c$**, e poi resti costante:

> 🧮 $$v = \begin{cases}\mu E & E < E_c\\ v_{sat} & E \ge E_c\end{cases}$$

![[lez003-mos-p17-velocita-spezzata.png]]
*p.17: il modello a spezzata.*

#### L'effetto sulla corrente · [[Lez003-MOS.pdf#page=18|p. 18]]
- Poiché $E \approx V_{DS}/L$, il campo raggiunge il valore critico quando $V_{DS}$ raggiunge un certo valore **$V_{sat}$**.
- Per $V_{DS} < V_{sat}$ la corrente in triodo è **la stessa** del modello semplificato.
- Per $V_{DS} > V_{sat}$ il campo supera quello critico: la velocità dei portatori satura, e **con essa la corrente**.
- **$V_{sat}$ è tanto più piccola quanto più $L$ è piccola**, perché il campo medio è $V_{DS}/L$.

**Risultato:** $I_D$ **satura prima** di quanto preveda il modello semplificato: a $V_{DS} = V_{sat}$ invece che a $V_{DS} = V_{GS}-V_T$.

---

### 6. La mobilità che cala con $V_{GS}$ · [[Lez003-MOS.pdf#page=19|p. 19]]–[[Lez003-MOS.pdf#page=21|21]]

#### Il fenomeno · [[Lez003-MOS.pdf#page=19|p. 19]]
- Aumentando $V_{GS}$ aumenta il campo elettrico **verticale** che attrae i portatori verso l'**interfaccia fra canale e ossido**.
- Lì i portatori si muovono peggio: il loro moto da source a drain è ostacolato, e la velocità media diminuisce.
- **Conseguenza:** la corrente cresce **meno** con $V_{GS}$ di quanto preveda il modello semplificato. In saturazione $I_D$ dipende da $V_{GS}$ in modo **quasi lineare**, non quadratico.

#### Le due osservazioni sul dispositivo da 45 nm · [[Lez003-MOS.pdf#page=20|p. 20]]–[[Lez003-MOS.pdf#page=21|21]]
Sulle caratteristiche reali ($L$ = 45 nm, $W$ = 450 nm):
- le curve **saturano prima** di $V_{GS}-V_T$, anche se in questo esempio la saturazione è poco evidente: è l'effetto della saturazione della velocità;
- le curve sono **quasi equispaziate**: a passi uguali di $V_{GS}$ corrispondono salti di corrente quasi uguali, quindi in saturazione **la corrente cresce quasi linearmente con $V_{GS}$**.

![[lez003-mos-p20-limitazioni-canale-lungo.png]]
*p.20: le curve per $V_{GS}$ = 0.8, 0.9, 1.0 V; le frecce rosse fra curve consecutive hanno lunghezza circa uguale.*

![[lez003-mos-p21-id-vgs-lungo-vs-corto.png]]
*p.21: $I_D$ in funzione di $V_{GS}$, con il MOS in saturazione. Canale lungo: andamento quadratico. Canale corto: andamento circa lineare.*

---

### 7. Il DIBL · [[Lez003-MOS.pdf#page=22|p. 22]]–[[Lez003-MOS.pdf#page=23|23]]

Nei dispositivi a canale corto **la tensione fra drain e source modifica la soglia**: $V_T$ **diminuisce** quando $V_{DS}$ cresce. Il fenomeno si chiama **Drain Induced Barrier Lowering** e si modella così:

> 🧮 $$V_T \approx V_{TO} - \eta\,V_{DS}$$

**Conseguenza:** in «saturazione» la corrente **non è affatto costante**. Al crescere di $V_{DS}$ la soglia scende, quindi $V_{GS}-V_T$ aumenta, e con esso la corrente.

![[lez003-mos-p22-dibl-vt-vds.png]]
*p.22: la soglia in funzione di $V_{DS}$.*

![[lez003-mos-p23-dibl-id-vds.png]]
*p.23: dispositivo da 45 nm. La corrente cresce sensibilmente con $V_{DS}$ anche in saturazione, per il DIBL.*

---

### 8. Il modello α-power law · [[Lez003-MOS.pdf#page=24|p. 24]]–[[Lez003-MOS.pdf#page=28|28]]

È un **modello empirico**: non viene dalla fisica, ma riproduce le caratteristiche reali con pochi parametri. Si costruisce in tre passi.

#### Passo 1: il primo ordine riscritto · [[Lez003-MOS.pdf#page=24|p. 24]]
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

#### Passo 2: la generalizzazione · [[Lez003-MOS.pdf#page=25|p. 25]]
Si sostituiscono due espressioni:
- $I_{sat} = B\,(V_{GS}-V_T)^{\alpha}$;
- $V_{DS,sat} = D\,(V_{GS}-V_T)^{\alpha/2}$.

$B$, $\alpha$, $D$, insieme a $V_T$, sono i **parametri del modello**:
- con **$\alpha = 2$, $B = K/2$, $D = 1$** si ritrova esattamente il **primo ordine**;
- con **$\alpha = 1$** il comportamento è quello della **velocità saturata**: la corrente di saturazione dipende **linearmente** da $V_{GS}-V_T$.

#### Passo 3: le equazioni finali · [[Lez003-MOS.pdf#page=26|p. 26]]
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

#### Il fit sul dispositivo da 45 nm · [[Lez003-MOS.pdf#page=27|p. 27]]
Con $L$ = 45 nm e $W$ = 450 nm i parametri sono:

| $V_T$ | $\alpha$ | $B$ | $D$ | $\lambda$ |
|---|---|---|---|---|
| 0.36 V | 1.16 | 5.9E-4 | 0.50 | 0.76 |

$\alpha$ = 1.16 è già vicino a 1: il dispositivo è fortemente a canale corto.

![[lez003-mos-p27-alpha-power-fit.png]]
*p.27: il modello (linee) sovrapposto al dispositivo (asterischi).*

#### $B$ è proporzionale a $W$ · [[Lez003-MOS.pdf#page=28|p. 28]]
La corrente di saturazione è proporzionale a $B$, quindi $B$ è proporzionale a $W/L$. Poiché $L$ è la minima della tecnologia, **uguale per tutti** i dispositivi, **$B$ è proporzionale alla larghezza $W$**. Raddoppiare $W$ raddoppia la corrente.

---

### 9. Il PMOS · [[Lez003-MOS.pdf#page=29|p. 29]]–[[Lez003-MOS.pdf#page=32|32]]

#### Struttura · [[Lez003-MOS.pdf#page=29|p. 29]]–[[Lez003-MOS.pdf#page=30|30]]
- Source e drain sono di **tipo P** dentro un **substrato N**.
- Il body si collega al **nodo a potenziale più alto** (l'alimentazione positiva), così le giunzioni restano in inversa.
- Il dispositivo conduce quando $V_{GS} < -V_{TP}$ (con $V_{TP}$ inteso come modulo), cioè quando il gate è abbastanza **più basso** del source. La corrente va **dal source verso il drain**.

![[lez003-mos-p29-pmos-struttura.png]]
*p.29: il PMOS.*

![[lez003-mos-p30-pmos-simboli.png]]
*p.30: i simboli del PMOS; nel corso si usano quelli semplificati.*

#### Le equazioni · [[Lez003-MOS.pdf#page=31|p. 31]]–[[Lez003-MOS.pdf#page=32|32]]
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

### 10. La temperatura · [[Lez003-MOS.pdf#page=33|p. 33]]

Quando la temperatura aumenta ci sono **due fenomeni contrastanti**:
1. **mobilità e velocità** dei portatori **diminuiscono**: la corrente di saturazione **diminuisce**;
2. la **soglia** $V_T$ **diminuisce**: la corrente di saturazione **aumenta**.

A seconda della tecnologia prevale l'uno o l'altro:
- se prevale il primo, il caso **più critico** per la velocità del circuito è la **temperatura massima** di funzionamento;
- se prevale il secondo, è la **temperatura minima**.

**Nelle ultime generazioni tende a prevalere il secondo.**

---

### 11. Le correnti di leakage · [[Lez003-MOS.pdf#page=34|p. 34]]–[[Lez003-MOS.pdf#page=38|38]]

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

### 12. La conduzione sottosoglia · [[Lez003-MOS.pdf#page=39|p. 39]]–[[Lez003-MOS.pdf#page=42|42]]

#### La corrente sottosoglia · [[Lez003-MOS.pdf#page=39|p. 39]]
In **debole inversione**, cioè sotto soglia, la corrente vale:

> 🧮 $$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_T}{nV_{th}}}\left(1-e^{\frac{-V_{DS}}{V_{th}}}\right)$$

- $V_T$: tensione di soglia;
- $V_{th} = kT/q$: **tensione termica**, 26 mV a temperatura ambiente;
- $n$: una costante fra **1 e 2**;
- $I_{D0}$: la corrente che scorre quando $V_{GS} = V_T$ e $V_{DS} \gg V_{th}$.

#### Con DIBL ed effetto body · [[Lez003-MOS.pdf#page=40|p. 40]]
La soglia dipende da $V_{DS}$ (DIBL) e da $V_{SB}$ (effetto body): $V_T = V_{TO} - \eta V_{DS} + k_\gamma V_{SB}$. Sostituendo:
$$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}\left(1-e^{\frac{-V_{DS}}{V_{th}}}\right)$$

Se $V_{DS}$ supera un **centinaio di mV**, il termine in parentesi vale circa 1: per esempio con 100 mV, $e^{-100/26} \approx 0.02$. Quindi:

> 🧮 $$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}$$

#### L'andamento esponenziale · [[Lez003-MOS.pdf#page=41|p. 41]]
- In un grafico **semi-logaritmico** si vede che sotto soglia **la corrente cresce esponenzialmente** con $V_{GS}$: è una retta.
- La **pendenza sottosoglia** (*subthreshold slope*, $S$) è l'**aumento di $V_{GS}$** che serve per **moltiplicare per 10** la corrente.

![[lez003-mos-p41-sottosoglia-semilog.png]]
*p.41: $I_D$ in funzione di $V_{GS}$ in scala semi-logaritmica.*

#### La corrente di OFF · [[Lez003-MOS.pdf#page=42|p. 42]]
La corrente che passa con **$V_{GS} = 0$**, cioè con il MOS spento, si chiama **corrente di OFF**:

> 🧮 $$I_{OFF} \approx I_{D0}\,e^{\frac{-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}$$

**La $I_{OFF}$ provoca una dissipazione di potenza statica non trascurabile**: scorre sempre, anche quando il circuito non commuta.

![[lez003-mos-p42-ioff-inverter.png]]
*p.42: la corrente di OFF scorre anche con il MOS spento.*

---

### 13. La subthreshold slope · [[Lez003-MOS.pdf#page=43|p. 43]]–[[Lez003-MOS.pdf#page=46|46]]

#### Quanto vale $S$ · [[Lez003-MOS.pdf#page=43|p. 43]]
Si prendono due punti della retta sottosoglia:
- a $V_{GS} = V^*$ la corrente è $I'_D = I_{D0}\,e^{(V^* - V_T)/(nV_{th})}$;
- a $V_{GS} = V^* + S$ la corrente è $I''_D = I_{D0}\,e^{(V^* + S - V_T)/(nV_{th})}$.

Il rapporto vale $I''_D/I'_D = e^{S/(nV_{th})}$. Per definizione di $S$ deve valere 10, quindi $S/(nV_{th}) = \ln(10)$:

> 🧮 $$S = nV_{th}\ln(10) \approx 60\,n\ \text{mV}\quad\text{(a temperatura ambiente)}$$

Il conto: $V_{th} \approx 25$ mV e $\ln 10 \approx 2.3$, quindi $25 \times 2.3 \approx 60$ mV. In un processo CMOS standard **$n \approx 1.7$**, quindi **$S \approx 100$ mV**: servono circa 100 mV di $V_{GS}$ per moltiplicare la corrente per 10.

![[lez003-mos-p43-subthreshold-slope.png]]
*p.43: la pendenza sottosoglia nel grafico semi-logaritmico.*

#### La corrente in base 10 · [[Lez003-MOS.pdf#page=44|p. 44]]
Da $S = nV_{th}\ln 10$ si ricava $nV_{th} = S/\ln 10$. Sostituendo nell'esponente:
$$I_D \approx I_{D0}\,e^{\frac{(V_{GS}-V_T)\ln 10}{S}} = I_{D0}\,10^{\frac{V_{GS}-V_T}{S}}$$

Con $V_{GS} = 0$ si ottiene la corrente di OFF, e da questa $I_{D0}$:

> 🧮 $$I_{OFF} = I_{D0}\,10^{\frac{-V_T}{S}},\qquad I_{D0} = I_{OFF}\,10^{\frac{V_T}{S}}$$

#### Il rapporto $I_{D0}/I_{OFF}$ · [[Lez003-MOS.pdf#page=45|p. 45]]–[[Lez003-MOS.pdf#page=46|46]]
> 🧮 $$\frac{I_{D0}}{I_{OFF}} = 10^{\frac{V_T}{S}}$$

- È una stima del rapporto fra la corrente con il dispositivo **acceso** e quella con il dispositivo **spento**.
- Deve essere **il più grande possibile**, perché il MOS si comporti come un buon interruttore.

**Esempio (p.46):** $V_{T0}$ = 250 mV, $S$ = 100 mV. Si trascura l'effetto di $V_{DS}$ sulla soglia e si suppone il source allo stesso potenziale del substrato.
- $V_T/S = 2.5$, quindi $I_{D0}/I_{OFF} = 10^{2.5} \approx 330$ (il valore esatto è 316).
- Se $S$ = 70 mV: $V_T/S = 3.57$, quindi $I_{D0}/I_{OFF} = 10^{3.57} \approx 3700$.

Ridurre $S$ di 30 mV aumenta il rapporto di più di 10 volte. **Ridurre la subthreshold slope è molto importante** per limitare il leakage a parità di corrente in conduzione.

![[lez003-mos-p45-id0-ioff.png]]
*p.45: $I_{D0}$ e $I_{OFF}$ nel grafico semi-logaritmico.*

#### Effetti termici · [[Lez003-MOS.pdf#page=47|p. 47]]
$$I_{OFF} = I_{D0}\,e^{\frac{-V_T}{nV_{th}}}$$

Quando la temperatura sale, $I_{OFF}$ **aumenta esponenzialmente**, per due motivi:
- $V_{th}$ è proporzionale alla temperatura assoluta, quindi l'esponente $-V_T/(nV_{th})$ diventa meno negativo;
- la soglia $V_T$ diminuisce con la temperatura.

---

### 14. Le nuove generazioni di MOS · [[Lez003-MOS.pdf#page=48|p. 48]]–[[Lez003-MOS.pdf#page=57|57]]

Sono state sviluppate per tre scopi:
- migliorare le caratteristiche;
- contenere la corrente di leakage;
- migliorare il **controllo della corrente da parte del gate**.

#### Strained silicon · [[Lez003-MOS.pdf#page=49|p. 49]]
Per **aumentare la mobilità** dei portatori nel canale si inducono **stress meccanici** nel cristallo di silicio:
- nell'**NMOS** si crea una **trazione** nel canale, con un film di materiale che circonda il gate;
- nel **PMOS** si crea una **compressione** nel canale, impiantando **silicio-germanio** nelle regioni di source e drain.

![[lez003-mos-p49-strained-silicon.png]]
*p.49: trazione nell'NMOS e compressione nel PMOS.*

#### UTB SOI · [[Lez003-MOS.pdf#page=50|p. 50]]–[[Lez003-MOS.pdf#page=52|52]]
- Nei MOS **ultra thin body** (UTB) il canale è **sottilissimo** (pochi nm) ed è cresciuto **su uno strato isolante di ossido**: è la tecnologia **SOI**, *Silicon On Insulator*.
- Con il SOI **si azzera il leakage delle giunzioni** con il substrato, perché sotto il canale c'è isolante.
- Quando il dispositivo è spento, il sottile strato di silicio del canale è **completamente svuotato** di portatori (*fully-depleted SOI*).
- Questo, insieme allo spessore ridottissimo del canale, **migliora il controllo del gate** sulla corrente e **riduce il leakage**. In particolare **diminuisce la subthreshold slope**.

![[lez003-mos-p50-bulk-vs-soi.png]]
*p.50: dispositivo bulk e dispositivo SOI.*

![[lez003-mos-p52-utb-subthreshold.png]]
*p.52: il SOI migliora la pendenza sottosoglia.*

#### FinFET · [[Lez003-MOS.pdf#page=53|p. 53]]–[[Lez003-MOS.pdf#page=55|55]]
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

#### Oltre il FinFET · [[Lez003-MOS.pdf#page=56|p. 56]]–[[Lez003-MOS.pdf#page=57|57]]
- La pinna è **divisa in più strati sovrapposti**. Ognuno è un transistore «elementare» **circondato dal gate su quattro lati**, così il gate controlla la corrente in modo ancora più efficace.
- **Cronologia dei nodi:**
  - l'ultimo nodo con dispositivi **planari** è stato il **28 nm**;
  - dai **16 nm** in poi le tecnologie sono **FinFET**;
  - il nodo attuale (2026) è il **GAAFET** (*Gate All Around*) a **2 nm**, basato su **nanosheet** o **nanowire**.

![[lez003-mos-p56-nanosheet.png]]
*p.56: la pinna divisa in nanosheet.*

---

### Domande da esame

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

## Lezione 4 — Richiami sulle logiche CMOS

*Fonte: Lez004-Richiami CMOS.pdf (1-36 pagine).*

> PDF: Lez004-Richiami CMOS.pdf. Il numero stampato sulle slide coincide con la pagina del PDF.

La lezione richiama la porta CMOS e insegna a stimarne il **ritardo**:
- con il modello α-power della [[lez003-mos|Lezione 3]], supponendo una corrente costante;
- con il **modello switch-level**, in cui ogni MOS è una resistenza.

Poi applica queste stime a un esempio numerico completo, introduce il FO4 e passa alle porte complesse: come si costruiscono, come si dimensionano, e il caso del full-adder.

---

### 1. La porta CMOS e l'invertitore · [[Lez004-Richiami CMOS.pdf#page=2|p. 2]]–[[Lez004-Richiami CMOS.pdf#page=3|3]]

#### La porta CMOS · [[Lez004-Richiami CMOS.pdf#page=2|p. 2]]
Una porta CMOS ha due reti:
- una **rete di pull-up** fatta di **PMOS**, che si attiva quando l'uscita deve andare a **1**: collega l'uscita all'alimentazione;
- una **rete di pull-down** fatta di **NMOS**, che si attiva quando l'uscita deve andare a **0**: collega l'uscita a massa.

**Per ogni combinazione degli ingressi conduce una e una sola delle due reti**, mentre l'altra è interdetta. Questo garantisce due cose:
- l'uscita vale esattamente **$V_{DD}$ oppure 0**;
- la **potenza statica è minima**, perché non c'è mai un cammino diretto fra alimentazione e massa.

**Ogni segnale d'ingresso pilota sia la rete di pull-up sia quella di pull-down.**

![[lez004-cmos-p2-porta-cmos-pun-pdn.png]]
*p.2: la porta CMOS con rete di pull-up e rete di pull-down.*

#### L'invertitore · [[Lez004-Richiami CMOS.pdf#page=3|p. 3]]
- Nell'invertitore il pull-up è **un solo PMOS** e il pull-down **un solo NMOS**.
- I livelli logici sono **$V_{OH} = V_{DD}$** e **$V_{OL} = 0$**, qualunque siano le dimensioni dei dispositivi.
- Lo studio di una porta complessa si può **ricondurre a quello di un invertitore equivalente**: per questo l'invertitore è il riferimento di tutta la lezione.

![[lez004-cmos-p3-inverter.png]]
*p.3: l'invertitore CMOS.*

---

### 2. Il ritardo di propagazione · [[Lez004-Richiami CMOS.pdf#page=4|p. 4]]–[[Lez004-Richiami CMOS.pdf#page=7|7]]

#### Definizione · [[Lez004-Richiami CMOS.pdf#page=4|p. 4]]
Il ritardo si misura su un diagramma temporale che mostra ingresso e uscita durante una commutazione.
- Si fissa un **livello di riferimento** pari a $(V_{OH}+V_{OL})/2$, cioè **$V_{DD}/2$** in CMOS.
- Il **ritardo di propagazione** va dall'istante in cui **l'ingresso** attraversa il riferimento all'istante in cui **l'uscita** raggiunge lo stesso livello.
- Una porta risponde con ritardi diversi a seconda della commutazione dell'uscita. Si definiscono:
  - **$t_{pLH}$**: uscita da 0 a 1;
  - **$t_{pHL}$**: uscita da 1 a 0;

  e il ritardo medio:

> 🧮 $$t_p = \frac{t_{pLH} + t_{pHL}}{2}$$

![[lez004-cmos-p4-ritardo-definizioni.png]]
*p.4: $t_{pHL}$ e $t_{pLH}$ misurati a $V_{DD}/2$.*

#### Carica e scarica · [[Lez004-Richiami CMOS.pdf#page=5|p. 5]]
- **Uscita da 0 a 1:** la capacità d'uscita si **carica attraverso il PMOS**; l'NMOS è interdetto.
- **Uscita da 1 a 0:** la capacità si **scarica attraverso l'NMOS**; il PMOS è interdetto.

![[lez004-cmos-p5-carica-scarica.png]]
*p.5: carica attraverso il PMOS e scarica attraverso l'NMOS.*

#### Stima con corrente costante · [[Lez004-Richiami CMOS.pdf#page=6|p. 6]]–[[Lez004-Richiami CMOS.pdf#page=7|7]]
Si stima il ritardo supponendo che il MOS in conduzione resti **in saturazione** durante tutta la carica (o scarica). Per $t_{pLH}$, con il modello α-power del PMOS ($V_{SG} = V_{DD}$):
$$I_P = I_{satp} = B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}\,(1+\lambda V_{SD})$$

Trascurando per semplicità il termine $(1+\lambda V_{SD})$, **la corrente è costante**:
$$I_P \approx B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P} = \text{cost.}$$

Dalla legge del condensatore, $i = C\,dv/dt$: con corrente costante la tensione cresce **linearmente** nel tempo, e la derivata si può sostituire con il rapporto incrementale:
$$I_P = C\,\frac{\Delta V}{\Delta T}\quad\Rightarrow\quad \Delta T = C\,\frac{\Delta V}{I_P}$$

Il ritardo è il tempo per salire di $\Delta V = V_{DD}/2$. Lo stesso ragionamento vale per la scarica attraverso l'NMOS:

> 🧮 $$t_{pLH} \simeq C\,\frac{V_{DD}/2}{B_P\,(V_{DD}-|V_{TP}|)^{\alpha_P}},\qquad t_{pHL} \simeq C\,\frac{V_{DD}/2}{B_N\,(V_{DD}-V_{TN})^{\alpha_N}}$$

---

### 3. Il modello switch-level · [[Lez004-Richiami CMOS.pdf#page=8|p. 8]]–[[Lez004-Richiami CMOS.pdf#page=12|12]]

#### Il MOS come resistenza · [[Lez004-Richiami CMOS.pdf#page=8|p. 8]]
Lo studio dei ritardi si semplifica molto considerando ogni MOS come la **serie di una resistenza equivalente e di un interruttore**: $R_N$ per l'NMOS, $R_P$ per il PMOS. Quando il MOS conduce l'interruttore è chiuso, e resta solo la resistenza.

![[lez004-cmos-p8-switch-level.png]]
*p.8: il MOS come interruttore con resistenza in serie.*

#### Il ritardo nel modello · [[Lez004-Richiami CMOS.pdf#page=9|p. 9]]
Nella transizione basso → alto la capacità $C$ si carica attraverso $R_P$. È un circuito RC, e la tensione d'uscita segue l'esponenziale:
$$v_O(t) = V_{DD}\left(1 - e^{-t/(R_PC)}\right)$$

Il ritardo è l'istante in cui l'uscita arriva a metà:
$$v_O(t_{pLH}) = \frac{V_{DD}}{2}\ \Rightarrow\ 1 - e^{-t_{pLH}/(R_PC)} = \frac12\ \Rightarrow\ e^{-t_{pLH}/(R_PC)} = \frac12\ \Rightarrow\ t_{pLH} = R_PC\,\ln 2$$

Con $\ln 2 \approx 0.69$, e lo stesso per la scarica attraverso $R_N$:

> 🧮 $$t_{pLH} = 0.69\,R_PC,\qquad t_{pHL} = 0.69\,R_NC$$

![[lez004-cmos-p9-rc-carica.png]]
*p.9: la carica del condensatore attraverso $R_P$.*

#### Quanto valgono le resistenze · [[Lez004-Richiami CMOS.pdf#page=10|p. 10]]–[[Lez004-Richiami CMOS.pdf#page=11|11]]
Si confrontano le due stime dello stesso ritardo: quella RC ($t_{pLH} = 0.69\,R_PC$) e quella a corrente costante (sezione 2). Ricavando $R_P$:
$$R_P = \frac{t_{pLH}}{0.69\,C} \simeq \frac{1}{0.69\,C}\cdot C\,\frac{V_{DD}/2}{B_P(V_{DD}-|V_{TP}|)^{\alpha_P}} = \frac{V_{DD}}{1.4\,B_P(V_{DD}-|V_{TP}|)^{\alpha_P}}$$
(il 1.4 viene da $2 \times 0.69$). Lo stesso per l'NMOS:

> 🧮 $$R_P \simeq \frac{V_{DD}}{1.4\,I_{satp}},\qquad R_N \simeq \frac{V_{DD}}{1.4\,I_{satn}}$$

Le $R$ sono **inversamente proporzionali a $B$**, quindi **inversamente proporzionali a $W/L$**: un MOS largo il doppio ha resistenza dimezzata.

**In conclusione (p.11):** per stimare i ritardi i MOS si trattano come **resistenze**, con valori inversamente proporzionali al loro $W/L$.

#### L'invertitore simmetrico · [[Lez004-Richiami CMOS.pdf#page=12|p. 12]]
- Conviene che $t_{pLH}$ e $t_{pHL}$ siano simili, quindi serve **$R_P \approx R_N$**.
- Le **lacune hanno mobilità minore** degli elettroni: a parità di dimensioni un PMOS conduce meno di un NMOS. Per avere la stessa resistenza il PMOS deve avere un $W/L$ **maggiore**:
$$R_P \approx R_N \iff (W/L)_P \approx 2\,(W/L)_N$$
- Il fattore dipende dalla tecnologia. **Nel corso si usa 2.**

> ⚠️ La slide scrive «$(W/L)_P \approx 2\,(W/L)_P$»: è $2\,(W/L)_N$.

---

### 4. Capacità di carico e dimensionamento · [[Lez004-Richiami CMOS.pdf#page=13|p. 13]]–[[Lez004-Richiami CMOS.pdf#page=15|15]]

#### La capacità di carico · [[Lez004-Richiami CMOS.pdf#page=13|p. 13]]
La capacità che una porta (il **driver**) deve caricare ha due parti:
- **$C_W$**: la capacità delle **interconnessioni** che partono dal driver. Dipende dalla lunghezza dei fili, dai livelli di metal usati, ecc.;
- **$C_G$**: la capacità dei **gate delle porte pilotate** dal driver (il fan-out):

> 🧮 $$C_G = \sum_i W_i L_i C'_{ox}$$

La somma si estende a **tutti i MOS** pilotati dal driver.

![[lez004-cmos-p13-capacita-carico.png]]
*p.13: il driver con il carico dei fili e quello delle porte pilotate.*

#### Il dimensionamento · [[Lez004-Richiami CMOS.pdf#page=14|p. 14]]
- **$L$** si sceglie pari al **minimo** della tecnologia. Ha solo effetti positivi:
  - si riduce la $R$ del driver;
  - si riduce la $C_G$ offerta dal fan-out;
  - si riducono le dimensioni.
- **$W$** è il **grado di libertà**, in un compromesso fra resistenza, capacità e area. Aumentando $W$:
  - la $R$ del driver **diminuisce**: la porta è più veloce;
  - ma aumentano la $C_G$ offerta al circuito **a monte**, che rallenta chi pilota questa porta, e l'ingombro.

#### Versioni della stessa porta · [[Lez004-Richiami CMOS.pdf#page=15|p. 15]]
Sia $W_o$ la minima $W$ usata. Della stessa porta esistono **più versioni**:

| Invertitore | NMOS | PMOS |
|---|---|---|
| 1x | $W_o$ | $2W_o$ |
| 2x | $2W_o$ | $4W_o$ |
| 5x | $5W_o$ | $10W_o$ |

La versione grande serve a **pilotare carichi elevati**; quella piccola a **offrire poca capacità** alla logica a monte.

![[lez004-cmos-p15-invertitori-1x-2x-5x.png]]
*p.15: invertitori 1x, 2x e 5x.*

---

### 5. Esempio numerico e FO4 · [[Lez004-Richiami CMOS.pdf#page=16|p. 16]]–[[Lez004-Richiami CMOS.pdf#page=21|21]]

#### I dati · [[Lez004-Richiami CMOS.pdf#page=16|p. 16]]
Una tecnologia ipotetica:
- $L_{min}$ = 32 nm, $V_{DD}$ = 1 V;
- $W_o$ = 64 nm;
- un NMOS con $W/L$ = 64 nm / 32 nm ha $I_{satn}$ = 100 µA;
- il PMOS deve essere largo il doppio per avere la stessa corrente;
- il gate di un NMOS con $W/L$ = 64 nm / 32 nm ha capacità $C_{G,N}$ = 0.12 fF.

Resistenza dell'invertitore 1x:
$$R_N = \frac{V_{DD}}{1.4\,I_{satn}} = \frac{1\ \text{V}}{1.4 \times 100 \times 10^{-6}\ \text{A}} = 7.1\ \text{k}\Omega,\qquad R_P \simeq R_N$$

Capacità d'ingresso dell'invertitore 1x: l'ingresso pilota sia l'NMOS ($W_o$, capacità $C_{G,N}$) sia il PMOS ($2W_o$, capacità $2C_{G,N}$):
$$C_{go} = 3\,C_{G,N} = 0.36\ \text{fF}$$

![[lez004-cmos-p16-esempio-invertitore.png]]
*p.16: l'invertitore 1x dell'esempio.*

#### Ritardo con un carico di 4 fF · [[Lez004-Richiami CMOS.pdf#page=17|p. 17]]
Poiché $R_P \simeq R_N$, i due ritardi sono uguali:
$$t_{pHL} \simeq t_{pLH} \simeq 0.69\,R_NC_L = 0.69 \times 7.1\ \text{k}\Omega \times 4\ \text{fF} \simeq 19.6\ \text{ps}$$

Per le unità: kΩ × fF = $10^3 \times 10^{-15}$ s = ps.

#### Il FO4 · [[Lez004-Richiami CMOS.pdf#page=18|p. 18]]–[[Lez004-Richiami CMOS.pdf#page=19|19]]
Il **FO4** è il ritardo di un invertitore che ha come carico **4 invertitori identici** (fan-out 4). Si usa come misura sintetica della velocità di una tecnologia.

Il carico è $C_L = 4\,C_{go}$:
$$C_L = 4 \times 0.36\ \text{fF} = 1.44\ \text{fF},\qquad FO4 = t_p \simeq 0.69 \times 7.1\ \text{k}\Omega \times 1.44\ \text{fF} \simeq 7.1\ \text{ps}$$

- **Il FO4 non dipende da $W_o$.** Se si ingrandiscono tutti i dispositivi di un fattore, $R_N$ diminuisce di quel fattore ma $C_L$ aumenta dello stesso fattore: il prodotto $R_NC_L$ non cambia. **Il FO4 è un parametro caratteristico della tecnologia.**
- Nelle tecnologie attuali il ritardo di una porta è **molto piccolo**: una decina di ps.

![[lez004-cmos-p18-fo4.png]]
*p.18: un invertitore che pilota quattro invertitori uguali.*

#### Due stadi con interconnessioni · [[Lez004-Richiami CMOS.pdf#page=20|p. 20]]
Un invertitore 1x pilota un invertitore **3x** (NMOS $3W_o$, PMOS $6W_o$). I fili hanno capacità $C_1$ = 4 fF all'uscita del primo stadio e $C_2$ = 12 fF all'uscita del secondo.

**Stadio 1.** Il carico è il filo più l'ingresso del 3x, che vale $3\,C_{go}$:
$$C_{L1} = C_1 + 3 \times 0.36\ \text{fF} = 5.05\ \text{fF},\qquad R_1 = 7.1\ \text{k}\Omega,\qquad t_{p1} = 0.69\,R_1C_{L1} = 24.7\ \text{ps}$$

**Stadio 2.** Il carico è solo il filo; il 3x ha resistenza tre volte minore:
$$C_{L2} = 12\ \text{fF},\qquad R_2 = \frac{7.1\ \text{k}\Omega}{3} = 2.37\ \text{k}\Omega,\qquad t_{p2} = 0.69\,R_2C_{L2} = 19.6\ \text{ps}$$

> ⚠️ $4 + 3 \times 0.36 = 5.08$ fF, non 5.05: con il valore corretto $t_{p1} \approx 24.9$ ps. La differenza è trascurabile.

![[lez004-cmos-p20-esempio-due-stadi.png]]
*p.20: i due stadi con i carichi $C_{L1}$ e $C_{L2}$.*

#### La simulazione smentisce il calcolo · [[Lez004-Richiami CMOS.pdf#page=21|p. 21]]
- La simulazione mostra il **secondo stadio più lento del primo**, al contrario del calcolo.
- Il motivo: il secondo stadio è pilotato da un segnale **non ideale**, con tempi di salita e discesa non trascurabili. Il calcolo suppone invece un ingresso che cambia istantaneamente. Un ingresso lento **aumenta sensibilmente il ritardo**.
- Più avanti si vedrà come i tool di analisi dei ritardi tengono conto di questo effetto (è il termine in $T$ della tabella della NAND3 nella [[lez002-tecniche-di-progetto|Lezione 2]]).

![[lez004-cmos-p21-simulazione-due-stadi.png]]
*p.21: la simulazione dei due stadi.*

#### Tempi di salita e discesa · [[Lez004-Richiami CMOS.pdf#page=22|p. 22]]
- **Tempo di discesa $t_{FALL}$:** il tempo che il segnale impiega a passare dal **90 %** al **10 %** del valore massimo.
- **Tempo di salita $t_{RISE}$:** il tempo per passare dal **10 %** al **90 %**.

![[lez004-cmos-p22-tempi-salita-discesa.png]]
*p.22: $t_{FALL}$ e $t_{RISE}$.*

---

### 6. Porte CMOS complesse · [[Lez004-Richiami CMOS.pdf#page=23|p. 23]]–[[Lez004-Richiami CMOS.pdf#page=24|24]]

#### Le regole · [[Lez004-Richiami CMOS.pdf#page=23|p. 23]]
In CMOS si realizzano in modo efficace porte che calcolano funzioni **AND-OR-INVERT** o **OR-AND-INVERT**. Lo schema si ricava **per ispezione della funzione**:

| | Operatore AND | Operatore OR |
|---|---|---|
| **Pull-down** (NMOS) | **serie** di due sottoreti | **parallelo** di due sottoreti |
| **Pull-up** (PMOS) | **parallelo** di due sottoreti | **serie** di due sottoreti |

Si procede **iterativamente** fino a blocchi comandati da **un solo segnale**, che diventano un singolo NMOS (o PMOS).

Perché funziona: il pull-down deve condurre quando la funzione dentro la negazione vale 1. Due MOS **in serie** conducono solo se sono accesi **entrambi** (AND); due **in parallelo** conducono se ne è acceso **almeno uno** (OR). Il pull-up deve fare l'opposto, e i PMOS si accendono con l'ingresso a 0: per questo serie e parallelo si scambiano.

#### Esempio · [[Lez004-Richiami CMOS.pdf#page=24|p. 24]]
$Y = \overline{A + BCD}$:
- **pull-down:** l'OR fra A e $BCD$ diventa un **parallelo**: NMOS A in parallelo alla **serie** B–C–D;
- **pull-up:** l'OR diventa una **serie**: PMOS A in serie al **parallelo** B ‖ C ‖ D.

![[lez004-cmos-p24-porta-complessa-esempio.png]]
*p.24: la costruzione della porta passo per passo.*

---

### 7. Dimensionamento delle porte complesse · [[Lez004-Richiami CMOS.pdf#page=25|p. 25]]–[[Lez004-Richiami CMOS.pdf#page=28|28]]

Si vuole una porta con una **resistenza equivalente $R$** data, uguale a quella dell'invertitore di riferimento. Si guarda il **caso peggiore**: in ogni rete, il cammino conduttivo con **più MOS in serie** deve avere resistenza $R$.

Esempio: $Y = \overline{A + B + CD}$.

**Pull-down (p.25):**
- il cammino con più dispositivi in serie passa per i MOS comandati da **C e D**. Ognuno deve avere **$R/2$**, così la serie dà $R$;
- gli NMOS comandati da **A e B** sono da soli nel loro cammino, quindi hanno resistenza **$R$**;
- così la resistenza del pull-down, nel caso peggiore, vale $R$.

**Pull-up (p.26):**
- ci sono due cammini con **tre PMOS in serie**: A-B-C e A-B-D;
- ogni PMOS deve avere **$R/3$**.

**Dalle resistenze alle larghezze (p.27):**
- $R$ è **inversamente proporzionale a $W$**: per avere $R/n$ serve una $W$ $n$ volte più grande;
- un PMOS deve essere circa **il doppio** di un NMOS per avere la stessa resistenza.

| MOS | Resistenza | $W$ (gate 1x) |
|---|---|---|
| NMOS A, B | $R$ | $W_o$ |
| NMOS C, D | $R/2$ | $2W_o$ |
| PMOS A, B, C, D | $R/3$ | $3 \times 2W_o = 6W_o$ |

**Versioni 2x e 4x (p.28):** si moltiplicano tutte le larghezze per 2 o per 4.

![[lez004-cmos-p27-dimensionamento-w.png]]
*p.27: le resistenze e le larghezze della gate 1x.*

![[lez004-cmos-p28-gate-1x-2x-4x.png]]
*p.28: gate 1x, 2x e 4x.*

---

### 8. Il full-adder · [[Lez004-Richiami CMOS.pdf#page=29|p. 29]]–[[Lez004-Richiami CMOS.pdf#page=36|36]]

#### Che cos'è · [[Lez004-Richiami CMOS.pdf#page=29|p. 29]]
- L'**addizionatore elementare** (*full-adder*) si usa molto spesso nei circuiti aritmetici: sommatori, moltiplicatori, ecc.
- Ha tre ingressi, $a$, $b$, $c$, e due uscite: **$C_{out}$** (riporto) e **$s$** (somma).
- Le uscite rappresentano **in binario la somma dei tre ingressi**: $s$ ha peso 1, $C_{out}$ ha peso 2.
- Esempio: con $c = 1$, $b = 0$, $a = 1$ la somma è 2, che in binario è 10. Quindi $C_{out} = 1$ e $s = 0$.

| $c$ | $b$ | $a$ | $C_{out}$ | $s$ |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

![[lez004-cmos-p29-full-adder-tabella.png]]
*p.29: simbolo e tabella di verità.*

#### Le funzioni logiche · [[Lez004-Richiami CMOS.pdf#page=30|p. 30]]
- $C_{out} = 1$ quando **almeno due** ingressi valgono 1:

> 🧮 $$C_{out} = ab + ac + bc = c\,(a+b) + ab$$

- $s = 1$ quando un **numero dispari** di ingressi vale 1: è lo **XOR** dei tre ingressi.
$$S = a\,\overline b\,\overline c + \overline a\,b\,\overline c + \overline a\,\overline b\,c + a\,b\,c$$

- $C_{out}$ si realizza bene con una porta **AND-OR-INVERT seguita da un invertitore**.
- Lo XOR invece **non si realizza facilmente** in CMOS. Conviene esprimere $s$ **usando $C_{out}$**:

> 🧮 $$S = \overline{C_{out}}\,(a+b+c) + a\,b\,c$$

Perché è giusta: $\overline{C_{out}} = 1$ quando **al più un** ingresso vale 1. Moltiplicato per $(a+b+c)$, che esclude il caso «nessun 1», dà il caso «**esattamente un** 1». Il termine $abc$ aggiunge il caso «**tre** 1». Sono proprio i casi dispari.

#### La cella del riporto · [[Lez004-Richiami CMOS.pdf#page=31|p. 31]]–[[Lez004-Richiami CMOS.pdf#page=32|32]]
**Lo schema di partenza (p.31):** applicando le regole a $\overline{C_{out}} = \overline{c(a+b)+ab}$:
- pull-down: [A in serie a B] in parallelo a [C in serie a (A ‖ B)];
- pull-up: [A ‖ B] in serie a [C in parallelo a (A in serie a B)]. Il cammino peggiore ha **tre PMOS in serie**.

**La semplificazione:**
- nel pull-up c'è una rete (la serie A–B, evidenziata) che conduce solo quando **A = 0 e B = 0**;
- in quella condizione anche il parallelo dei due PMOS comandati da A e B è sicuramente acceso;
- si può quindi collegare la serie A–B **direttamente all'alimentazione**, saltando il parallelo: la funzione non cambia.

![[lez004-cmos-p31-cout-originale.png]]
*p.31: lo schema di partenza, con la rete evidenziata.*

**Lo schema ottimizzato (p.32):**
- pull-up e pull-down sono **identici** (stessa topologia);
- c'è **al massimo due dispositivi in serie**, mentre lo schema di partenza ne aveva tre;
- dimensionamento minimo: con 2 MOS in serie ogni MOS ha $R/2$, quindi **NMOS $2W_o$** e **PMOS $4W_o$**.

![[lez004-cmos-p32-cout-ottimizzato.png]]
*p.32: la cella del riporto ottimizzata.*

#### La cella della somma · [[Lez004-Richiami CMOS.pdf#page=33|p. 33]]–[[Lez004-Richiami CMOS.pdf#page=34|34]]
**Lo schema di partenza (p.33):** applicando le regole a $\overline S = \overline{\overline{C_{out}}(a+b+c)+abc}$, il pull-up ha nel cammino peggiore **quattro PMOS in serie**.

**La semplificazione:** la rete evidenziata (la serie C–B–A) conduce solo quando **A, B e C sono 0**. In quel caso il parallelo dei PMOS comandati da A, B, C è **sempre acceso**, quindi la serie si collega direttamente all'alimentazione.

**Lo schema ottimizzato (p.34):**
- pull-up e pull-down **identici**;
- **al massimo tre dispositivi in serie**, invece di quattro;
- dimensionamento minimo:
  - rami con 2 MOS in serie ($\overline{C_{out}}$ e il parallelo A ‖ B ‖ C): NMOS $2W_o$, PMOS $4W_o$;
  - serie A–B–C, con 3 MOS: NMOS $3W_o$, PMOS $6W_o$.

![[lez004-cmos-p33-somma-originale.png]]
*p.33: lo schema di partenza della somma.*

![[lez004-cmos-p34-somma-ottimizzata.png]]
*p.34: la cella della somma ottimizzata.*

#### Lo schema completo · [[Lez004-Richiami CMOS.pdf#page=35|p. 35]]–[[Lez004-Richiami CMOS.pdf#page=36|36]]
Il full-adder è «**AOI + inverter**» due volte:
- una porta complessa calcola $\overline{C_{out}}$ da $a$, $b$, $c$, e un invertitore dà $C_{out}$;
- una seconda porta complessa calcola $\overline S$ da $a$, $b$, $c$ e $\overline{C_{out}}$, e un invertitore dà $S$.

![[lez004-cmos-p35-full-adder-porte.png]]
*p.35: lo schema a porte.*

![[lez004-cmos-p36-full-adder-blocchi.png]]
*p.36: la rappresentazione semplificata a blocchi.*

---

### Domande da esame

- Struttura della porta CMOS; perché conduce una sola rete alla volta.
- Definizione del ritardo di propagazione; stima a corrente costante.
- Modello switch-level: $t_p = 0.69\,RC$; ricavare $R = V_{DD}/(1.4\,I_{sat})$; $R \propto L/W$.
- Invertitore simmetrico; capacità di carico; scelta di $L$ e $W$.
- Esempio numerico, FO4 e perché non dipende da $W_o$; effetto degli ingressi lenti.
- Sintesi di una porta complessa per ispezione; dimensionamento sul cammino peggiore.
- Full-adder: funzioni, perché si scrive $S$ con $C_{out}$, semplificazione e dimensionamento delle due celle.

_Aggiornato: 2026-10-10 — file unico per il PDF_

## Lezione 5 — Sistemi combinatori: electrical & logical effort

*Fonte: Lez005-effort.pdf (1-40 pagine); lezione5_appunti_a_mano.pdf (1-2 pagine).*

> PDF: Lez005-effort.pdf. Il numero stampato sulle slide coincide con la pagina del PDF. Gli appunti a mano della stessa lezione sono in [[lez005-appunti-a-mano]].

Il metodo dell'**electrical & logical effort** serve a due cose (p.2):
- **stimare con semplicità il ritardo** di un cammino fatto da più porte in cascata;
- trovare il **dimensionamento ottimo** delle porte del cammino, cioè quello che **minimizza il ritardo complessivo**.

Il punto di partenza è il modello switch-level della [[lez004-richiami-cmos|Lezione 4]]: $t_p = 0.69\,RC$.

---

### 1. Electrical effort e ritardo intrinseco · [[Lez005-effort.pdf#page=3|p. 3]]–[[Lez005-effort.pdf#page=5|5]]

#### L'invertitore di riferimento · [[Lez005-effort.pdf#page=3|p. 3]]
- Si prende un **invertitore simmetrico** con l'NMOS di dimensione minima $W_o$ (e il PMOS $2W_o$). $R_o$ è la resistenza equivalente dei suoi MOS.
- $C_L$ è la capacità di carico totale: le porte a valle più le interconnessioni.
- La capacità d'ingresso dell'invertitore è quella dei due gate, $W_o$ e $2W_o$:
$$C_{go} = 3\,C'_{ox}W_oL$$

Il ritardo si scrive moltiplicando e dividendo per $C_{go}$:
$$t_p = 0.69\,R_o\,C_L = 0.69\,R_oC_{go}\cdot\frac{C_L}{C_{go}}$$

Si definiscono due grandezze:

> 🧮 $$t_{p0} = 0.69\,R_oC_{go}\quad\text{(ritardo intrinseco)},\qquad h = \frac{C_L}{C_{go}}\quad\text{(electrical effort)},\qquad t_p = h\,t_{p0}$$

![[lez005-effort-p3-electrical-effort-inverter.png]]
*p.3: l'invertitore minimo e il suo carico.*

#### Che cosa sono $t_{p0}$ e $h$ · [[Lez005-effort.pdf#page=4|p. 4]]
- **$h$, electrical effort** (impegno elettrico): il rapporto fra la **capacità di carico** e la **capacità d'ingresso** della porta. Dice quanto la porta è «caricata» rispetto alle sue dimensioni.
- **$t_{p0}$, ritardo intrinseco:** il ritardo di un invertitore che ha come carico **un invertitore identico**, senza contare i fili ($h = 1$). È un **parametro caratteristico della tecnologia** e **non dipende da $W_o$**.
- Poiché il FO4 è il ritardo con 4 invertitori identici ($h = 4$):

> 🧮 $$t_{p0} = \frac{FO4}{4}$$

![[lez005-effort-p4-tp0-fo4.png]]
*p.4: $t_{p0}$ e il FO4.*

#### Cosa succede ingrandendo la porta · [[Lez005-effort.pdf#page=5|p. 5]]
Si ingrandiscono i dispositivi dell'invertitore di un fattore $x$ (*sizing*):
- la resistenza diminuisce: $R_o \to R_o/x$;
- la capacità d'ingresso aumenta: $C_{go} \to x\,C_{go}$.

$$t_p = 0.69\,\frac{R_o}{x}\,C_L = 0.69\,\frac{R_o}{x}\,(x\,C_{go})\,\frac{C_L}{x\,C_{go}} = 0.69\,R_oC_{go}\,\frac{C_L}{C_{in}} = t_{p0}\,h$$

dove $C_{in} = x\,C_{go}$ è la nuova capacità d'ingresso.
- La formula **resta la stessa**.
- **$t_{p0}$ non dipende dal sizing**: è della tecnologia.
- **$h = C_L/C_{in}$ dipende dal sizing**, e **diminuisce** quando $x$ cresce. Ingrandire una porta la rende più veloce perché riduce il suo $h$, ma aumenta il carico di chi la pilota.

---

### 2. Logical effort · [[Lez005-effort.pdf#page=6|p. 6]]–[[Lez005-effort.pdf#page=8|8]]

#### La NAND2 · [[Lez005-effort.pdf#page=6|p. 6]]
Si ripete il ragionamento per una porta diversa, la **NAND a due ingressi**.
- La porta è dimensionata per avere ritardi simmetrici e la **stessa resistenza dell'invertitore minimo**, $R_{eq} = R_o$:
  - i due NMOS sono **in serie**: ognuno deve avere $R_o/2$, quindi larghezza **$2W_o$**;
  - i due PMOS sono **in parallelo**: nel caso peggiore ne conduce uno solo, che deve avere $R_o$ da solo, quindi larghezza **$2W_o$**.
- Un ingresso della NAND pilota un NMOS e un PMOS, entrambi $2W_o$. La sua capacità d'ingresso è:
$$C_{g,nand} = (2W_oL + 2W_oL)\,C'_{ox} = 4\,W_oLC'_{ox}$$
- Nell'invertitore $C_{go} = 3\,W_oLC'_{ox}$, quindi:
$$C_{g,nand} = \tfrac43\,C_{go}$$

A parità di resistenza, la NAND presenta **più capacità** in ingresso dell'invertitore.

![[lez005-effort-p6-nand2-logical-effort.png]]
*p.6: la NAND2 dimensionata come l'invertitore minimo.*

#### Il ritardo di una porta qualsiasi · [[Lez005-effort.pdf#page=7|p. 7]]
Si scrive il ritardo moltiplicando e dividendo per $C_{go}$ e per $C_{g,nand}$:
$$t_p = 0.69\,R_{eq}C_L = (0.69\,R_{eq}C_{go})\cdot\frac{C_{g,nand}}{C_{go}}\cdot\frac{C_L}{C_{g,nand}}$$

> 🧮 $$t_p = t_{p0}\cdot g\cdot h = t_{p0}\cdot f,\qquad f = g\,h$$

| Termine | Nome | Da cosa dipende |
|---|---|---|
| $t_{p0} = 0.69\,R_{eq}C_{go}$ | ritardo intrinseco | **solo dalla tecnologia**; $t_{p0} = FO4/4$ |
| $h = C_L/C_{g,nand}$ | electrical effort | dal **dimensionamento** della porta e dal **carico** |
| $g = C_{g,nand}/C_{go}$ | **logical effort** (impegno logico) | **solo dalla funzione logica**; per la NAND2 $g = 4/3$ |
| $f = g\,h$ | effort totale dello stadio | |

**Definizione:** il logical effort è il rapporto fra la **capacità d'ingresso della porta** e la **capacità d'ingresso di un invertitore** con la **stessa resistenza equivalente**. Misura quanto una porta è «peggiore» di un invertitore nel pilotare un carico: per dare la stessa corrente, presenta $g$ volte più capacità.

#### La tabella · [[Lez005-effort.pdf#page=8|p. 8]]

| Porta | $g$ |
|---|---|
| Invertitore | 1 |
| NAND2 | 4/3 |
| NAND3 | 5/3 |
| NOR2 | 5/3 |
| NOR3 | 7/3 |

Da dove vengono i valori, con lo stesso ragionamento della NAND2:
- **NAND3:** 3 NMOS in serie da $3W_o$, PMOS da $2W_o$. Ogni ingresso vede $3 + 2 = 5$ unità: $g = 5/3$.
- **NOR2:** 2 PMOS in serie da $4W_o$, NMOS da $W_o$. Ogni ingresso vede $4 + 1 = 5$: $g = 5/3$.
- **NOR3:** 3 PMOS in serie da $6W_o$, NMOS da $W_o$. Ogni ingresso vede $6 + 1 = 7$: $g = 7/3$.

Le NOR hanno $g$ più alto delle NAND perché i PMOS in serie devono essere molto larghi.

![[lez005-effort-p8-tabella-g.png]]
*p.8: la tabella dei logical effort.*

---

### 3. Esempi numerici e limiti · [[Lez005-effort.pdf#page=9|p. 9]]–[[Lez005-effort.pdf#page=12|12]]

Si usano i dati della Lezione 4: $t_{p0} = FO4/4 = 1.8$ ps e $C_{go}$ = 0.36 fF.

#### Esempio 1 · [[Lez005-effort.pdf#page=9|p. 9]]
Una NAND2 1x pilota, attraverso un filo $C_1$ = 2 fF, un invertitore 3x, che a sua volta pilota un filo $C_2$ = 8 fF.
- **Stadio 1 (NAND2 1x):** il carico è l'ingresso dell'invertitore 3x ($3C_{go}$) più il filo.
$$C_{L1} = 3 \times 0.36 + 2 = 3.1\ \text{fF},\qquad t_{p1} = t_{p0}\,g_1h_1 = t_{p0}\,\frac43\,\frac{C_{L1}}{\frac43C_{go}} = 1.8 \times 1.3 \times \frac{3.1}{0.48} = 15\ \text{ps}$$
- **Stadio 2 (invertitore 3x):** capacità d'ingresso $3C_{go}$ = 1.1 fF.
$$C_{L2} = C_2 = 8\ \text{fF},\qquad t_{p2} = t_{p0}\cdot1\cdot\frac{8}{1.1} = 13\ \text{ps}$$

#### Esempio 2 · [[Lez005-effort.pdf#page=10|p. 10]]
Come l'esempio 1, ma il secondo stadio è una **NAND3 3x**, la cui capacità d'ingresso è $3 \cdot \frac53 C_{go} = 5\,C_{go}$.
- **Stadio 1:** il carico aumenta, perché la NAND3 presenta più capacità dell'invertitore.
$$C_{L1} = 5 \times 0.36 + 2 = 3.8\ \text{fF},\qquad t_{p1} = 1.8 \times 1.3 \times \frac{3.8}{0.48} = 18\ \text{ps}$$
- **Stadio 2:**
$$t_{p2} = t_{p0}\,\frac53\,\frac{8}{3\cdot\frac53\cdot0.36} = 1.8 \times \frac53 \times \frac{8}{1.1 \cdot \frac53} = 13\ \text{ps}$$

Il ritardo dello stadio 2 non cambia: il $g$ più alto della NAND3 è compensato dalla sua capacità d'ingresso più grande. Il prezzo lo paga lo **stadio 1**, che deve pilotare un carico maggiore.

![[lez005-effort-p10-esempio2.png]]
*p.10: l'esempio 2.*

#### I limiti del metodo · [[Lez005-effort.pdf#page=11|p. 11]]–[[Lez005-effort.pdf#page=12|12]]
I risultati sono **molto approssimati**, per diversi motivi:
- si suppone che gli ingressi delle porte **cambino istantaneamente**, mentre hanno tempi di salita e discesa tutt'altro che trascurabili;
- si trascurano le **capacità parassite interne** delle porte, dovute alle diffusioni di source e drain.

![[lez005-effort-p12-capacita-interne.png]]
*p.12: le capacità interne delle porte, legate alle diffusioni, che il metodo trascura.*

---

### 4. Logical effort delle celle del full-adder · [[Lez005-effort.pdf#page=13|p. 13]]–[[Lez005-effort.pdf#page=14|14]]

Si usano le celle ottimizzate della Lezione 4, con il dimensionamento minimo. Il logical effort di un ingresso è la **somma delle larghezze dei gate** che quell'ingresso pilota, divisa per $3W_o$ (quella dell'invertitore minimo).

**Cella carry** ($C_{out} = c(a+b) + ab$; NMOS $2W_o$, PMOS $4W_o$):
- A e B pilotano due NMOS e due PMOS: $(2+2+4+4)/3 = 12/3$, quindi **$g_A = g_B = 4$**;
- C pilota un NMOS e un PMOS: $(2+4)/3 = 6/3$, quindi **$g_C = 2$**.

**L'ingresso C ha il logical effort minimo: è privilegiato** rispetto ad A e B.

![[lez005-effort-p13-g-cella-carry.png]]
*p.13: logical effort della cella carry.*

**Cella sum** ($S = \overline{C_{out}}(a+b+c) + abc$):
- A, B, C pilotano ciascuno un NMOS $2W_o$, un NMOS $3W_o$, un PMOS $4W_o$ e un PMOS $6W_o$: $15/3$, quindi **$g_A = g_B = g_C = 5$**;
- $\overline{C_{out}}$ pilota un NMOS $2W_o$ e un PMOS $4W_o$: **$g_{\overline{C_{out}}} = 6/3 = 2$**.

![[lez005-effort-p14-g-cella-sum.png]]
*p.14: logical effort della cella sum.*

---

### 5. Il ritardo su un cammino · [[Lez005-effort.pdf#page=15|p. 15]]

Il ritardo di un cammino è la **somma dei ritardi degli stadi**:

> 🧮 $$t_p = t_{p0}\sum_i h_i\,g_i = t_{p0}\sum_i f_i$$

**Esempio:** INV → NAND3 → NOR2 → INV, tutti 1x, con carico finale $5C_{go}$. Per ogni stadio $h$ è la capacità d'ingresso dello stadio successivo divisa per la propria:

| Stadio | $g$ | Carico | $C_{in}$ | $h$ | $f = gh$ |
|---|---|---|---|---|---|
| INV | 1 | NAND3: $\frac53C_{go}$ | $C_{go}$ | 5/3 | 5/3 |
| NAND3 | 5/3 | NOR2: $\frac53C_{go}$ | $\frac53C_{go}$ | 1 | 5/3 |
| NOR2 | 5/3 | INV: $C_{go}$ | $\frac53C_{go}$ | 3/5 | 1 |
| INV | 1 | $5C_{go}$ | $C_{go}$ | 5 | 5 |

$$T_p = t_{p0}\left[\tfrac53 + \tfrac53 + 1 + 5\right] = \tfrac{28}{3}\,t_{p0} = 9.33\,t_{p0}$$

![[lez005-effort-p15-ritardo-cammino.png]]
*p.15: il cammino e i suoi effort.*

---

### 6. Effort complessivo e dimensionamento ottimo · [[Lez005-effort.pdf#page=16|p. 16]]–[[Lez005-effort.pdf#page=26|26]]

#### Il problema · [[Lez005-effort.pdf#page=16|p. 16]]–[[Lez005-effort.pdf#page=17|17]]
Nello stesso cammino, l'invertitore d'ingresso è minimo, mentre NAND3, NOR2 e l'invertitore d'uscita si possono ingrandire con fattori $X_2$, $X_3$, $X_4$. **Qual è il dimensionamento ottimo?**

Le capacità d'ingresso diventano $\frac53C_{go}X_2$, $\frac53C_{go}X_3$, $C_{go}X_4$, e gli effort:

| Stadio | $g$ | $h$ | $f$ |
|---|---|---|---|
| 1 | 1 | $\frac53X_2$ | $\frac53X_2$ |
| 2 | 5/3 | $X_3/X_2$ | $\frac53\,X_3/X_2$ |
| 3 | 5/3 | $\frac35\,X_4/X_3$ | $X_4/X_3$ |
| 4 | 1 | $5/X_4$ | $5/X_4$ |

$$t_p = t_{p0}\left[\tfrac53X_2 + \tfrac53\frac{X_3}{X_2} + \frac{X_4}{X_3} + \frac{5}{X_4}\right]$$

Bisogna minimizzare questa somma rispetto a $X_2$, $X_3$, $X_4$. **La somma non sembra facile da minimizzare.** Si vede invece che il **prodotto** degli effort si calcola facilmente, e che conoscerlo basta a trovare l'ottimo.

![[lez005-effort-p17-cammino-dimensionabile.png]]
*p.17: il cammino con i fattori di sizing.*

#### Logical effort complessivo · [[Lez005-effort.pdf#page=18|p. 18]]–[[Lez005-effort.pdf#page=19|19]]

> 🧮 $$G = \prod_i g_i$$

Nell'esempio $G = 1 \cdot \frac53 \cdot \frac53 \cdot 1 = \frac{25}{9}$. Evidentemente **$G$ non dipende dal dimensionamento**: contiene solo le funzioni logiche.

#### Electrical effort complessivo · [[Lez005-effort.pdf#page=20|p. 20]]–[[Lez005-effort.pdf#page=21|21]]

> 🧮 $$H = \prod_i h_i = \frac{C_{out}}{C_{in}}$$

Nell'esempio:
$$H = \tfrac53X_2 \cdot \frac{X_3}{X_2} \cdot \tfrac35\frac{X_4}{X_3} \cdot \frac{5}{X_4} = 5$$

Tutti i fattori di sizing **si semplificano**, perché ognuno compare una volta al numeratore (come carico dello stadio precedente) e una volta al denominatore (come capacità d'ingresso del proprio stadio). Resta il rapporto fra il **carico finale** $C_{out} = 5C_{go}$ e la **capacità d'ingresso del cammino** $C_{in} = C_{go}$. **Anche $H$ non dipende dal dimensionamento.**

![[lez005-effort-p21-H-cout-cin.png]]
*p.21: $H = C_{out}/C_{in}$.*

#### Effort complessivo · [[Lez005-effort.pdf#page=22|p. 22]]

> 🧮 $$F = \prod_i f_i = \prod_i g_i\,h_i = G\,H$$

Anche **$F$ non dipende dal dimensionamento**, ed è **facilissimo da calcolare**. Nell'esempio $F = GH = \frac{25}{9} \cdot 5 = \frac{125}{9}$.

#### Minimizzare la somma con il prodotto fisso · [[Lez005-effort.pdf#page=23|p. 23]]–[[Lez005-effort.pdf#page=24|24]]
Il ritardo da minimizzare è $T_p = t_{p0}\,(f_1 + f_2 + f_3 + f_4)$, e si sa che $f_1f_2f_3f_4 = F = 125/9$. Il problema diventa:

**minimizzare la somma di $n$ numeri sapendo che il loro prodotto è costante.**

La slide lo risolve con **tre numeri**: minimizzare $x + y + z$ con $xyz = K$.
1. Si ricava $z = K/(xy)$, quindi la funzione da minimizzare è $f(x,y) = x + y + \dfrac{K}{xy}$.
2. Si annullano le derivate:
$$\frac{\partial f}{\partial x} = 1 - \frac{K}{x^2y} = 0,\qquad \frac{\partial f}{\partial y} = 1 - \frac{K}{xy^2} = 0$$
3. Dalle due equazioni $x^2y = K$ e $xy^2 = K$, quindi $x = y$. Sostituendo, $x^3 = K$.
4. Risultato: $x = y = z = K^{1/3}$.

**L'ottimo si ha quando i valori sono tutti uguali.** In generale, per $N$ stadi:

> 🧮 $$f_{opt} = F^{1/N},\qquad T_{p,min} = N\,F^{1/N}\,t_{p0}$$

![[lez005-effort-p24-minimo-somma-prodotto.png]]
*p.24: il minimo della somma a prodotto fisso.*

#### Il risultato sull'esempio · [[Lez005-effort.pdf#page=25|p. 25]]–[[Lez005-effort.pdf#page=26|26]]
$$f_{opt} = F^{1/4} = \left(\tfrac{125}{9}\right)^{1/4} = 1.93,\qquad T_p = t_{p0}\,(f_1 + f_2 + f_3 + f_4) = 4 \times 1.93\,t_{p0} = 7.72\,t_{p0}$$

Senza ottimizzare ($X_2 = X_3 = X_4 = 1$) il ritardo era $9.33\,t_{p0}$.

> ⚠️ La slide di p.25 scrive «avevamo inizialmente $T_p = 9.93\,t_{p0}$»: il valore calcolato a p.15 è **9.33**.

**Con il dimensionamento ottimo tutti gli stadi hanno lo stesso effort, quindi lo stesso ritardo.**

I fattori di sizing si ricavano imponendo che ogni $f_i$ valga 1.93 (p.26):
- $f_1 = \frac53X_2 = 1.93$, quindi $X_2 = 1.16$;
- $f_2 = \frac53\,X_3/X_2 = 1.93$, quindi $X_3 = 1.34$;
- $f_3 = X_4/X_3 = 1.93$, quindi $X_4 = 2.59$;
- verifica con l'ultimo stadio: $f_4 = 5/X_4 = 5/2.59 = 1.93$.

Le porte crescono andando verso il carico grande.

![[lez005-effort-p26-ottimo-x.png]]
*p.26: i fattori di sizing ottimi.*

---

### 7. L'addizionatore ripple-carry · [[Lez005-effort.pdf#page=27|p. 27]]–[[Lez005-effort.pdf#page=32|32]]

#### Come funziona · [[Lez005-effort.pdf#page=27|p. 27]]–[[Lez005-effort.pdf#page=29|29]]
- Si vogliono sommare due numeri binari $A$ e $B$ di $n$ bit. Esistono diverse architetture di addizionatori: alcune semplici, altre più complicate ma più veloci.
- La tecnica **più semplice, ma anche più lenta**, somma le cifre **una alla volta**, **propagando il riporto** da una cifra alla successiva, come nella somma in colonna.
- In hardware è l'addizionatore a propagazione del riporto (*carry ripple*): **$n$ full-adder in cascata**, con il riporto uscente di ognuno che entra nel successivo.
- Ogni full-adder (Lezione 4) ha due porte complesse che calcolano $\overline{C_{out}}$ e $\overline S$ da $A_i$, $B_i$, $C_i$, e due invertitori che danno $C_{out}$ e $S$.
- **Il ritardo complessivo è $n$ volte il ritardo $c \to C_{out}$** del full-adder: il riporto deve attraversare tutte le celle.
- **Obiettivo:** dimensionare in modo ottimo la **cella carry** e il suo invertitore, per minimizzare il ritardo fra riporto entrante e riporto uscente.

![[lez005-effort-p27-somma-binaria.png]]
*p.27: la somma in colonna con il riporto.*

![[lez005-effort-p29-ripple-cascata.png]]
*p.29: la cascata di full-adder, con $C_0 = 0$.*

#### Il dimensionamento della cella carry · [[Lez005-effort.pdf#page=30|p. 30]]–[[Lez005-effort.pdf#page=32|32]]
- La cella carry ha tutte le larghezze moltiplicate per un fattore $X_c$ (NMOS $2W_oX_c$, PMOS $4W_oX_c$). Con $X_c = 1$ ha la stessa resistenza di un invertitore minimo.
- L'invertitore d'uscita ha fattore $X_i$ (NMOS $W_oX_i$, PMOS $2W_oX_i$). Con $X_i = 1$ è minimo.
- Logical effort: **$g_{carry} = 2$** (l'ingresso C), **$g_{inv} = 1$**.

Si ha la cascata di **due celle che si ripete** a ogni bit. Si trascurano, per semplicità, le capacità dei fili e quelle della cella sum.

| Stadio | $g$ | Capacità d'ingresso | Carico | $h$ | $f$ |
|---|---|---|---|---|---|
| cella carry (ingresso C) | 2 | $2C_{go}X_c$ | invertitore: $C_{go}X_i$ | $X_i/(2X_c)$ | $X_i/X_c$ |
| invertitore | 1 | $C_{go}X_i$ | ingresso C della cella successiva: $2C_{go}X_c$ | $2X_c/X_i$ | $2X_c/X_i$ |

Per un bit:
$$G = g_{carry}\,g_{inv} = 2,\qquad H = \frac{C_{output}}{C_{input}} = \frac{2C_{go}X_c}{2C_{go}X_c} = 1,\qquad F = GH = 2$$

Con $n = 2$ stadi per bit:

> 🧮 $$f_{opt} = F^{1/n} = \sqrt2,\qquad T_{min} = n\,F^{1/n}\,t_{p0} = 2\sqrt2\,t_{p0}\ \text{per bit}$$

Imponendo $f_{carry} = X_i/X_c = \sqrt2$:

> 🧮 $$X_i = \sqrt2\,X_c$$

**L'invertitore deve essere $\sqrt2$ volte più grande della cella carry.** Conta solo il **rapporto** fra i due: il valore assoluto di $X_c$ non entra nel ritardo del riporto.

![[lez005-effort-p31-carry-h-g-f.png]]
*p.31: la cella che si ripete, con $g$, $h$, $f$ dei due stadi.*

![[lez005-effort-p32-carry-xi-xc.png]]
*p.32: $X_i = \sqrt2\,X_c$.*

---

### 8. Cammini con diramazioni o capacità aggiuntive · [[Lez005-effort.pdf#page=33|p. 33]]–[[Lez005-effort.pdf#page=40|40]]

#### Quando $H = C_{out}/C_{in}$ non vale · [[Lez005-effort.pdf#page=33|p. 33]]–[[Lez005-effort.pdf#page=35|35]]
Le formule
$$G = \prod g_i,\qquad H = \frac{C_{out}}{C_{in}},\qquad F = G\,\frac{C_{out}}{C_{in}},\qquad f_i = F^{1/n}$$
valgono solo per un cammino «pulito». **La relazione $H = C_{out}/C_{in}$ NON vale** se il cammino ha **diramazioni** o **capacità aggiuntive** dei fili, oltre a quelle delle porte.

**Esempio (p.34):** lo stesso cammino di prima, con un filo di $3C_{go}$ all'uscita della NAND3 e uno di $2C_{go}$ all'uscita della NOR2. Gli effort diventano:
$$h_2 = \frac{\frac53C_{go}X_3 + 3C_{go}}{\frac53C_{go}X_2},\qquad h_3 = \frac{C_{go}X_4 + 2C_{go}}{\frac53C_{go}X_3}$$

Moltiplicando gli $h_i$, i fattori di sizing **non si semplificano più**: al numeratore ci sono $\frac53X_3 + 3$ e $X_4 + 2$ invece di $\frac53X_3$ e $X_4$.
$$H = \tfrac53X_2 \cdot \frac{\frac53X_3 + 3}{\frac53X_2} \cdot \frac{X_4 + 2}{\frac53X_3} \cdot \frac{5}{X_4} \neq 5$$

**$H$ dipende dal dimensionamento**, quindi anche $F$: non si può più usare la scorciatoia $f_{opt} = F^{1/N}$.

![[lez005-effort-p35-h-non-vale.png]]
*p.35: con i fili $H$ non è più $C_{out}/C_{in}$.*

#### Soluzione numerica · [[Lez005-effort.pdf#page=36|p. 36]]–[[Lez005-effort.pdf#page=37|37]]
Si scrive il ritardo e lo si **minimizza numericamente**:
$$\frac{t_p}{t_{p0}} = \tfrac53X_2 + \frac{\frac53X_3 + 3}{X_2} + \frac{X_4 + 2}{X_3} + \frac{5}{X_4} = \min!$$

La slide usa la funzione `fminsearch` di MATLAB, partendo da $X = [1\ 1\ 1]$. Il risultato:
- $X_2 = 2.117$, $X_3 = 2.682$, $X_4 = 3.662$;
- $f_1 = 3.53$, $f_2 = 3.53$, $f_3 = 2.11$, $f_4 = 1.37$.

**Gli effort all'ottimo non sono più tutti uguali.**

![[lez005-effort-p37-fminsearch-fili.png]]
*p.37: la funzione MATLAB e il risultato di `fminsearch`.*

#### Il caso generale: reconvergent fanout · [[Lez005-effort.pdf#page=38|p. 38]]–[[Lez005-effort.pdf#page=40|40]]
Il metodo si estende a sistemi più complessi, in cui **più cammini si diramano e poi si ricongiungono** (*reconvergent fanout*).

**Il circuito (p.38):**
- un invertitore minimo pilota **due** porte: una NAND2 ($x_2$) e una NOR2 ($x_3$);
- le loro uscite entrano, insieme a un terzo ingresso, in una **NOR3** ($x_4$);
- la NOR3 ha sull'uscita una capacità $c_4 = 10$ e un invertitore ($x_5$), che pilota $c_5 = 12$.

**Gli effort (p.39):**
- **stadio 1:** l'invertitore pilota **entrambe** le porte, quindi il suo carico è la somma delle due capacità d'ingresso: $f_1 = 1 \cdot \left(\frac43x_2 + \frac53x_3\right)$;
- **stadio 2:** $f_2 = \frac43 \cdot \dfrac{\frac73x_4}{\frac43x_2}$, la NAND2 pilota un ingresso della NOR3;
- **stadio 3:** $f_3 = \frac53 \cdot \dfrac{\frac73x_4}{\frac53x_3}$, la NOR2 pilota un altro ingresso della NOR3;
- **stadio 4:** $f_4 = \frac73 \cdot \dfrac{10 + x_5}{\frac73x_4}$;
- **stadio 5:** $f_5 = 12/x_5$.

I rami 2 e 3 lavorano **in parallelo**: la NOR3 commuta quando arriva il segnale **più lento**. Il ritardo da minimizzare è quindi:

> 🧮 $$f_1 + \max(f_2, f_3) + f_4 + f_5$$

**Il risultato (p.40):** con `fminsearch` partendo da $[1\ 1\ 1\ 1]$:
- $x_2 = 1.6186$, $x_3 = 1.6186$, $x_4 = 3.3686$, $x_5 = 6.3577$;
- **$d_{opt} = 16.45$** (in unità di $t_{p0}$).

![[lez005-effort-p38-reconvergent-fanout.png]]
*p.38: il circuito con diramazione e ricongiungimento.*

![[lez005-effort-p40-reconvergent-ottimo.png]]
*p.40: la funzione MATLAB con il `max` e il risultato ottimo.*

---

### Domande da esame

- $t_p = t_{p0}h$ per l'invertitore; significato di $t_{p0}$ e di $h$; $t_{p0} = FO4/4$; effetto del sizing.
- $t_p = t_{p0}gh$: definizione di logical effort; ricavare $g$ della NAND2 e delle altre porte; la tabella.
- Gli esempi numerici e i limiti del metodo.
- Logical effort delle celle carry e sum; perché l'ingresso C è privilegiato.
- Ritardo di un cammino: $t_p = t_{p0}\sum f_i$.
- $G$, $H$, $F$: definizioni e perché non dipendono dal dimensionamento.
- Dimensionamento ottimo: minimizzare la somma a prodotto fisso; $f_{opt} = F^{1/N}$; ricavare i fattori di sizing.
- Ripple-carry: ritardo $n$ volte quello della cella; $X_i = \sqrt2\,X_c$; $T_{min} = 2\sqrt2\,t_{p0}$ per bit.
- Perché con fili o diramazioni $H \neq C_{out}/C_{in}$; impostare la minimizzazione numerica; reconvergent fanout con il $\max$.

_Aggiornato: 2026-10-10 — file unico per il PDF_

### Appunti a mano della lezione

> PDF: lezione5_appunti_a_mano.pdf. Due pagine di appunti presi a lezione, sullo stesso argomento delle slide [[lez005-effort]]. Possono contenere errori di trascrizione: le parti dubbie sono segnalate con ✍️.

Gli appunti seguono un ordine diverso dalle slide e aggiungono alcuni esempi fatti a voce dal professore.

---

#### Pagina 1

#### Il percorso critico del full-adder
Nel full-adder il cammino dal riporto entrante al riporto uscente, $C_{in} \to C_{out}$, è il **percorso critico**: «potremmo metterlo vicino all'uscita». Nella cella carry ottimizzata il MOS comandato da C è infatti quello collegato al nodo d'uscita, e C ha il logical effort più basso ($g_C = 2$).

![[lez005-appunti-p1-percorso-critico.png]]
*Appunti p.1: il percorso critico.*

#### Le porte di riferimento
- **Porta di riferimento:** l'**invertitore simmetrico ad area minima**, con NMOS $W_o$ e PMOS $2W_o$.
- **NAND** dimensionata come l'invertitore: logical effort **4/3**.
- **NOR2** dimensionata come l'invertitore: PMOS in serie da $4W_o$, NMOS da $W_o$; logical effort **5/3**.

> ✍️ Per gli NMOS in serie della NAND gli appunti scrivono «$2W_N = 4W_o$». Secondo le slide gli NMOS sono $2W_o$; il $g = 4/3$ annotato accanto è coerente con $2W_o$.

![[lez005-appunti-p1-porte-dimensionate.png]]
*Appunti p.1: le porte dimensionate.*

#### Il modello resistivo
- Il ritardo si stima come $t_p = C\,(V_{DD}/2)/I_{sat}$. Il rapporto $(V_{DD}/2)/I_{sat}$ ha le dimensioni di una **resistenza**.
- Con la carica RC, $V_{out}(t) = V_{DD}\,(1 - e^{-t/RC})$, e imponendo $V_{out} = V_{DD}/2$ si ottiene $t_p = 0.69\,RC$.
- Confrontando le due espressioni, la resistenza equivalente di un MOS è $R = V_{DD}/(1.4\,I_{sat})$.
- «Non ho bisogno di conoscere $R$»: con il metodo a effort basta il ritardo intrinseco della tecnologia.

![[lez005-appunti-p1-modello-resistivo.png]]
*Appunti p.1: il modello resistivo.*

#### Il ritardo intrinseco
- $t_{p0} = 0.69\,R_oC_{go}$ è il **tempo intrinseco** della tecnologia.
- $C_{go} = 3\,C'_{ox}W_oL_o$: l'NMOS contribuisce $C'_{ox}W_oL_o$ e il PMOS $2\,C'_{ox}W_oL_o$.
- Il fattore 3 dipende **solo dalla tecnologia**, perché viene dal rapporto fra le correnti di NMOS e PMOS.

![[lez005-appunti-p1-tp0-cgo.png]]
*Appunti p.1: $t_{p0}$ e $C_{go}$.*

#### Scalare carico e driver
- Se il **carico** è $N$ invertitori: $t_p = t_{p0}\,N = t_{p0}\,C_{out}/C_{in}$.
- Se si ingrandisce di $N$ il **driver**: $t_p = 0.69\,R_oC_{go}\,C_L/(N\,C_{go})$. La capacità d'ingresso del driver cresce di $N$, e il ritardo diminuisce.

![[lez005-appunti-p1-sizing-n.png]]
*Appunti p.1: scalare il driver.*

#### Esempio: una catena di invertitori
Tre invertitori ×1, ×2, ×4 che pilotano un carico $8C_{go}$, con $t_{p0}$ = 1 ps. Ogni stadio pilota uno stadio due volte più grande, quindi $h = 2$ per tutti:
$$t_p = t_{p0}\,(2 + 2 + 2) = 6\ \text{ps}$$

**Cosa si sta trascurando:**
- si usa un **valore medio** del ritardo;
- non si considerano le **capacità interne** delle porte;
- non si considera l'effetto delle **interconnessioni**.

![[lez005-appunti-p1-esempio-catena.png]]
*Appunti p.1: la catena ×1, ×2, ×4.*

#### Electrical e logical effort nella NAND
Per una NAND con ingresso A:
$$\frac{t_p}{t_{p0}} = \frac{C_L}{C_{in,A}}\cdot\frac{C_{in,A}}{C_{go}} = h \cdot g$$

L'electrical effort **«non è più uscita fratto ingresso»** dell'invertitore: è il carico diviso per la capacità d'ingresso **della porta**, che è diversa. Il secondo fattore è il logical effort.

![[lez005-appunti-p1-nand-g-h.png]]
*Appunti p.1: $h$ e $g$ della NAND.*

---

#### Pagina 2

#### Il logical effort di una porta complessa
Porta $Y = \overline{ABC + DE}$, dimensionata come l'invertitore di riferimento:
- pull-down: la serie A–B–C (NMOS $3W_o$) in parallelo alla serie D–E (NMOS $2W_o$);
- pull-up: il parallelo A ‖ B ‖ C in serie al parallelo D ‖ E; due PMOS in serie, quindi $4W_o$ ciascuno.

Logical effort:
- A, B, C pilotano un NMOS $3W_o$ e un PMOS $4W_o$: $g_A = g_B = g_C = (3+4)/3 = 7/3$;
- D, E pilotano un NMOS $2W_o$ e un PMOS $4W_o$: $g_D = g_E = (2+4)/3 = 2$.

**$g$ non dipende dal dimensionamento.** Se la porta diventa 3x, la capacità d'ingresso triplica, ma triplica anche quella dell'invertitore con cui si confronta.

> ✍️ Per il blocco 3x gli appunti scrivono $t_p = t_{p0}\,X$, che è il risultato della versione 1x. Per la versione 3x, con carico $X\,C_{go}$: $h = X/7$ e $t_p = t_{p0}\,X/3$.

![[lez005-appunti-p2-porta-abc-de.png]]
*Appunti p.2: la porta $\overline{ABC+DE}$.*

#### $g$ è una caratteristica del segnale
- Il logical effort è **una caratteristica intrinseca del segnale**: ogni ingresso ha il suo.
- In progettazione si può **ridurre il $g$ di un segnale critico**. Esempio: in $\overline{AB + AC}$ si mette **A in evidenza**, $\overline{A(B+C)}$. A pilota così un solo MOS per rete invece di due, e il suo $g$ diminuisce.

#### Un possibile esercizio all'intercorso
Il cammino INV 1x → NAND2 3x → NOR2 3x → INV 3x, con carico $20C_{go}$. Le capacità d'ingresso sono $C_{go}$, $3\cdot\frac43C_{go} = 4C_{go}$, $3\cdot\frac53C_{go} = 5C_{go}$, $3C_{go}$:
$$t_p = t_{p0}\,(f_1 + f_2 + f_3 + f_4) = t_{p0}\left(1\cdot4 + \tfrac43\cdot\tfrac54 + \tfrac53\cdot\tfrac35 + \tfrac{20}{3}\right) = \tfrac{40}{3}\,t_{p0}$$

![[lez005-appunti-p2-g-segnale-cammino.png]]
*Appunti p.2: il cammino segnato come «possibile esercizio all'intercorso».*

#### La minimizzazione
- La **produttoria delle $h$** è indipendente dal dimensionamento: $F = \prod f_i$ è fissato.
- Si vuole minimizzare la **somma** delle $f_i$ usando la produttoria nota: si arriva a $f_i$ tutti uguali, come nelle slide.

![[lez005-appunti-p2-minimizzazione.png]]
*Appunti p.2: l'impostazione della minimizzazione.*

_Aggiornato: 2026-10-10 — file unico per il PDF_

## Lezione 6 — Latch e registri

*Fonte: Lez006-latch-registri.pdf (1-44 pagine).*

> PDF: Lez006-latch-registri.pdf. Le **pp. 2–6 sono appunti a mano** inseriti nel PDF; da p.7 in poi la pagina del PDF vale **numero di slide + 5**. Nei titoli si usa la pagina del PDF. Gli appunti possono contenere errori di trascrizione: le parti dubbie sono segnate con ✍️.

La lezione spiega come si costruiscono gli elementi di memoria dei circuiti sincroni:
- latch e flip-flop, e la loro differenza;
- il latch statico e il flip-flop master-slave, con i loro tempi caratteristici (setup, hold, clock-to-q);
- reset, caricamento condizionale e problemi del clock;
- architetture più avanzate: latch SRAM, SRIS, sense-amplifier, latch impulsati.

---

### 1. Perché servono i registri · [[Lez006-latch-registri.pdf#page=2|p. 2]]

- «Siamo interessati a capire **come si realizzano i flip-flop**.» L'obiettivo è un circuito in cui **Q segue DATA quando il clock assume un certo valore**, e **Q mantiene l'ultimo valore** assunto.
- Schema tipico di un circuito sincrono: **REG 1 → logica combinatoria → REG 2**, con lo stesso clock sui due registri.
- L'uscita di un registro è **indipendente dagli ingressi tranne nell'istante di campionamento**, che è **determinato dal clock**. Fra un campionamento e il successivo, la logica combinatoria ha il tempo di calcolare il nuovo valore.
- Il **flip-flop è un circuito edge-triggered**: campiona sul **fronte** del clock. **Da non confondere con il latch**: il D-latch **segue D** per tutto l'intervallo in cui CK = 1.

![[lez006-appunti-p2-obiettivo-reg-comb.png]]
*Appunti p.2: il blocco flip-flop e lo schema REG 1 – COMB – REG 2 con il clock comune.*

![[lez006-appunti-p2-ff-vs-latch.png]]
*Appunti p.2: il flip-flop campiona sui fronti; il latch segue D mentre CK = 1.*

---

### 2. D-latch e flip-flop · [[Lez006-latch-registri.pdf#page=7|p. 7]]–[[Lez006-latch-registri.pdf#page=10|10]]

#### Il D-latch · [[Lez006-latch-registri.pdf#page=7|p. 7]]–[[Lez006-latch-registri.pdf#page=8|8]]
- Ha due ingressi, il **dato D** e il **clock ck**, e un'uscita **Q**.
- **Il latch è sensibile al livello del clock.**
- Quando il clock è **attivo** (per esempio ck = 1), il valore di D viene **riportato su Q**: è la fase di **trasparenza**, in cui l'uscita segue l'ingresso.
- Quando il clock **non è attivo** (ck = 0), D **non modifica** Q: è la fase di **memorizzazione**. Il latch conserva l'ultimo valore di D acquisito durante la trasparenza.
- Esistono latch trasparenti sul **livello alto** del clock e latch trasparenti sul **livello basso**.

![[lez006-latch-p7-d-latch.png]]
*p.7: il D-latch.*

![[lez006-latch-p8-d-latch-timing.png]]
*p.8: latch trasparente sul livello alto. Con ck = 1 Q segue D; con ck = 0 Q resta fermo.*

#### Il flip-flop · [[Lez006-latch-registri.pdf#page=9|p. 9]]–[[Lez006-latch-registri.pdf#page=10|10]]
- Per i sistemi sequenziali si usano i **flip-flop**, o **registri**. Anche il flip-flop ha gli ingressi D e ck e l'uscita Q.
- **Il flip-flop è sensibile al fronte** di commutazione del clock: il valore di D viene memorizzato **sul fronte di salita** (o di discesa).
- **Un flip-flop non è mai trasparente.**

Perché nei sistemi sincroni si usano i flip-flop: con un latch trasparente, per tutta la fase attiva un dato può attraversare il registro e la logica a valle e arrivare al registro successivo nello stesso ciclo. Il flip-flop invece «fotografa» D in un solo istante, e ogni stadio avanza esattamente di un passo per fronte.

![[lez006-latch-p10-flip-flop-timing.png]]
*p.10: flip-flop attivo sul fronte di salita. Q cambia solo sui fronti di salita, con il valore che D ha in quell'istante.*

---

### 3. Il latch statico · [[Lez006-latch-registri.pdf#page=11|p. 11]], [[Lez006-latch-registri.pdf#page=3|p. 3]]

#### Il bistabile · [[Lez006-latch-registri.pdf#page=3|p. 3]]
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

#### Due modi di costruire un latch · [[Lez006-latch-registri.pdf#page=3|p. 3]]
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

#### Il latch statico a porte di trasmissione · [[Lez006-latch-registri.pdf#page=11|p. 11]]
Il circuito **si riconfigura** in due modi a seconda del clock:
- **trasparenza:** la porta di trasmissione d'ingresso conduce e quella di retroazione è aperta. D passa attraverso gli invertitori fino a Q;
- **memorizzazione:** la porta d'ingresso è aperta e quella di retroazione conduce. I due invertitori formano un **bistabile** che tiene il dato.

Le porte di trasmissione usano un NMOS e un PMOS in parallelo, comandati da ck e $\overline{ck}$, così trasmettono bene sia lo 0 sia l'1.

![[lez006-latch-p11-latch-statico.png]]
*p.11: il latch statico e le sue due configurazioni.*

---

### 4. Il flip-flop master-slave · [[Lez006-latch-registri.pdf#page=12|p. 12]]–[[Lez006-latch-registri.pdf#page=13|13]]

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

### 5. I parametri di timing di un flip-flop · [[Lez006-latch-registri.pdf#page=14|p. 14]]–[[Lez006-latch-registri.pdf#page=16|16]], [[Lez006-latch-registri.pdf#page=3|p. 3]]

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

### 6. Stima dei tempi del master-slave · [[Lez006-latch-registri.pdf#page=17|p. 17]]–[[Lez006-latch-registri.pdf#page=21|21]], [[Lez006-latch-registri.pdf#page=4|p. 4]]

Si stimano $t_s$, $t_h$ e $t_q$ del master-slave a porte di trasmissione con due ipotesi semplificative (p.17):
- tutti gli invertitori hanno lo stesso ritardo $t_i$;
- tutte le porte di trasmissione hanno lo stesso ritardo $t_m$.

#### Setup · [[Lez006-latch-registri.pdf#page=18|p. 18]]
Prima del fronte di salita il dato deve essere stabile abbastanza a lungo da avere **lo stesso valore logico ai due capi della porta T2** (la retroazione del master). Così, quando sul fronte T1 si apre e T2 si chiude, il master tiene il valore giusto.

Contando gli elementi attraversati da D fino a quel punto (l'invertitore d'ingresso, T1, i due invertitori dell'anello):

> 🧮 $$t_s = 3\,t_i + t_m$$

![[lez006-latch-p18-ms-setup-percorso.png]]
*p.18: il percorso del setup.*

#### Clock-to-q · [[Lez006-latch-registri.pdf#page=19|p. 19]]
Sul fronte di salita il dato, già presente nel master, deve attraversare **T3 e l'invertitore** dello slave per raggiungere Q:

> 🧮 $$t_q = t_i + t_m$$

![[lez006-latch-p19-ms-clock-q-percorso.png]]
*p.19: il percorso del clock-to-q.*

#### Hold · [[Lez006-latch-registri.pdf#page=20|p. 20]]
Sul fronte del clock **T1 si interdice**: il master non guarda più l'ingresso. Non è quindi necessario che il dato resti al valore precedente dopo il fronte:

> 🧮 $$t_h = 0$$

Gli appunti (p.4) aggiungono: l'**invertitore d'ingresso «fa da guardia» per il $t_h$**. Introduce un ritardo che permette di dire $t_h = 0$, e protegge da variazioni o rumori grazie al suo ritardo di commutazione: una variazione di D appena dopo il fronte impiega $t_i$ ad arrivare a T1, che nel frattempo si è spento.

![[lez006-latch-p20-ms-hold.png]]
*p.20: sul fronte T1 si apre.*

#### Riepilogo · [[Lez006-latch-registri.pdf#page=21|p. 21]]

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

### 7. Reset sincrono e asincrono · [[Lez006-latch-registri.pdf#page=22|p. 22]]–[[Lez006-latch-registri.pdf#page=24|24]]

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

### 8. Caricamento condizionale · [[Lez006-latch-registri.pdf#page=25|p. 25]]–[[Lez006-latch-registri.pdf#page=26|26]]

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

### 9. Il clock overlap · [[Lez006-latch-registri.pdf#page=27|p. 27]]–[[Lez006-latch-registri.pdf#page=28|28]], [[Lez006-latch-registri.pdf#page=4|p. 4]]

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

### 10. Latch e registri SRAM · [[Lez006-latch-registri.pdf#page=29|p. 29]]–[[Lez006-latch-registri.pdf#page=33|33]], [[Lez006-latch-registri.pdf#page=5|p. 5]]

#### Il latch SRAM · [[Lez006-latch-registri.pdf#page=29|p. 29]]
Un bistabile a cui si aggiungono due **reti di NMOS in serie**, comandate da clk e da D (o $\overline D$), che possono forzare i nodi a 0.
- **clk = 0:** le reti sono spente e il circuito è un **bistabile** (memorizzazione).
- **clk = 1:**
  - se **D = 0**, la rete di quel lato porta $Q$ a 0, e di conseguenza $\overline Q = 1$;
  - se **D = 1**, al contrario: $Q = 1$, $\overline Q = 0$.

Non c'è nessuna porta di trasmissione: la retroazione non si taglia, si **sovrasta**.

![[lez006-latch-p29-sram-latch.png]]
*p.29: il latch SRAM.*

#### Il dimensionamento a rapporto · [[Lez006-latch-registri.pdf#page=30|p. 30]]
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

#### Varianti · [[Lez006-latch-registri.pdf#page=31|p. 31]]–[[Lez006-latch-registri.pdf#page=33|33]]
- **Single-transistor-clocked (p.31):** un solo transistore comandato dal clock, condiviso dai due lati. Durante l'**overlap fra D e $\overline D$** (quando cambiano, per un istante sono entrambi alti) il latch **può diventare metastabile**.
- **Latch SRAM duale (p.32):** trasparente per clk = **0**, memorizza per clk = 1. In trasparenza, con D = 1 si ha Q = 1 e $\overline Q$ = 0. Il dimensionamento a rapporto si inverte: gli **NMOS degli invertitori** devono essere deboli rispetto alla serie di due **PMOS**, che devono quindi avere $W/L$ **molto elevati**.
- **Registro SRAM-based (p.33):** latch normale e latch duale in master-slave. **Non richiede di invertire il clock**: è un *True Single-Phase Clocking* (**TSPC**), e quindi non ha il problema dell'overlap.

![[lez006-latch-p32-sram-duale.png]]
*p.32: il latch SRAM duale.*

![[lez006-latch-p33-registro-sram-tspc.png]]
*p.33: il registro SRAM-based TSPC.*

---

### 11. Il latch SRIS · [[Lez006-latch-registri.pdf#page=34|p. 34]]–[[Lez006-latch-registri.pdf#page=37|37]], [[Lez006-latch-registri.pdf#page=5|p. 5]]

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

#### Logica embedded · [[Lez006-latch-registri.pdf#page=38|p. 38]]
Nei latch si può **inserire logica**: per esempio un latch con una funzione AND/NAND incorporata, che memorizza direttamente il risultato.

![[lez006-latch-p38-logica-embedded.png]]
*p.38: latch con logica embedded.*

---

### 12. Il registro sense-amplifier · [[Lez006-latch-registri.pdf#page=39|p. 39]]–[[Lez006-latch-registri.pdf#page=42|42]], [[Lez006-latch-registri.pdf#page=6|p. 6]]

**Struttura (p.39):** due stadi in cascata:
1. un **sense-amplifier**, che produce i segnali $\bar S$ e $\bar R$ (con la sbarra: sono gli ingressi **attivi bassi** del latch a NAND, Lez006-latch-registri.pdf p. 39);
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

### 13. I latch impulsati · [[Lez006-latch-registri.pdf#page=43|p. 43]]–[[Lez006-latch-registri.pdf#page=44|44]]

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

### Domande da esame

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

## Lezione 7 — Verilog (parte 1)

*Fonte: Lez007_Verilog01.pdf (1-59 pagine).*

> PDF: Lez007_Verilog01.pdf. Le slide non sono numerate: i numeri sono le pagine del PDF.

La prima parte su Verilog spiega che cos'è il linguaggio, come si organizza un progetto in file e moduli, come si dichiarano i segnali, quali sono i module item, e come si scrivono numeri e operatori. Le pp. 2 e 13 sono appunti a mano; altre annotazioni a mano sono sulle slide (✍️, da verificare).

---

### Verilog e SystemVerilog · [[Lez007_Verilog01.pdf#page=2|p. 2]]–[[Lez007_Verilog01.pdf#page=4|4]]

**Verilog** è un linguaggio di descrizione dell'hardware (HDL) con cui si scrive il livello **RTL** del circuito ([[lez002-tecniche-di-progetto|Lezione 2]]): registri più logica combinatoria, descritti come funzioni ingresso-uscita.

✍️ Appunti di p.2 (da verificare): «descrivere il circuito dal punto di vista funzionale → livello RTL»; schema COMB + REGISTRI; «sito edaplayground → mail universitaria».

![[lez007-verilog-p2-appunti-rtl-comb-registri.png]]
*✍️ Appunti di p.2: lo schema RTL disegnato a lezione.*

#### Storia

| Anno | Evento |
|---|---|
| 1984 | linguaggio proprietario di Gateway Design Automation, per verifica e documentazione formale |
| 1990 | Cadence acquisisce Gateway |
| 1995 | versione pubblica (OVI, oggi Accellera); standard **IEEE 1364-1995** |
| 2001, 2005 | revisioni IEEE 1364-2001 e 1364-2005 |
| 2005 | Synopsys fornisce le estensioni per la verifica: **SystemVerilog** (IEEE P1800-2005) |
| 2009 | Verilog e SystemVerilog fusi in **IEEE 1800-2009**; ultimo aggiornamento IEEE 1800-2017 |

✍️ Appunti di p.3: nato come linguaggio per report, ma essendo una descrizione formale lo si usa per progettare; Verilog non ha le classi; nel corso si studia Verilog.

#### Verilog e SystemVerilog

- SystemVerilog **include** Verilog.
- Verilog è **(quasi) sempre sintetizzabile**: il programma di sintesi lo trasforma in porte e registri.
- Le estensioni SystemVerilog servono (di solito) alla **verifica** o a **definizioni di sistema**.
- Estensioni dei file: `.v` (Verilog), `.sv` (SystemVerilog).

> 🎯 Esame: a quale livello si usa Verilog; differenza con SystemVerilog; cosa vuol dire sintetizzabile.

---

### Struttura di un progetto Verilog: file, container, gerarchia · [[Lez007_Verilog01.pdf#page=5|p. 5]]–[[Lez007_Verilog01.pdf#page=9|9]]

- Un progetto è fatto di **più file**, anche misti Verilog/SystemVerilog, **collegati** con **direttive di compilazione** o **script**.
- Si tengono **separate** le strutture **sintetizzabili** (per la sintesi) da quelle **non sintetizzabili** (per la simulazione).
- Ogni file è una lista di **container**, ognuno preceduto da eventuali direttive (che iniziano con `` ` ``, ASCII 96):

| Container | Linguaggio | Sintetizzabile? |
|---|---|---|
| `module` | Verilog | può esserlo |
| `program` | SystemVerilog | no |
| `interface` | SystemVerilog | di solito sì |

✍️ Appunti di p.5: due tipi di file (sintesi; simulazione/verifica/testing); per collegarli gli script danno «un'organizzazione migliore» delle direttive.

#### Progettazione gerarchica

- La gerarchia serve a **progettare e verificare** più facilmente ([[lez002-tecniche-di-progetto|Lezione 2]]).
- È **indipendente dai file**: un modulo ne contiene un altro **istanziandolo**.
- **Top-level del circuito:** tutto ciò che contiene dev'essere sintetizzabile. **Top-level della simulazione:** il **testbench**, che contiene il circuito e lo pilota.
- Regole: container sintetizzabili e non in **file distinti**; **niente inclusioni annidate** (è il testbench o lo script a includere **tutti** i file); definire sempre il top-level; un testbench per ogni modulo da verificare.

![[lez007-verilog-p8-progettazione-gerarchica.png]]
*Figura di p.8: module 1 è il testbench (top-level della simulazione), module 2 è il top-level del circuito, che contiene module 3 e 4.*

> ⚠️ ✍️ L'appunto di p.8 dice «5 tipi di container ⇒ noi utilizzeremo solo il Module». Le slide ne nominano **3**. Probabilmente il «5» viene dai **5 tipi di module item** di p.40. Nel corso si usa solo `module`.

**Inclusioni annidate**, esempio (🧩): se `myModule.v` contiene `` `include "b_op.v" `` e anche il testbench include `b_op.v`, il modulo `b_op` viene compilato due volte, e il compilatore dà errore. Va incluso tutto **una sola volta**, nel testbench:
```verilog
// tb_myModule.sv
`include "b_op.v"
`include "myModule.v"
module tb_myModule; ... endmodule
```

> 🎯 Esame: file e container; gerarchia indipendente dai file; top-level del circuito e testbench.

---

### Il modulo Verilog · [[Lez007_Verilog01.pdf#page=10|p. 10]]–[[Lez007_Verilog01.pdf#page=22|22]]

```verilog
module <name> ( <I/O ports list> );
<parameters declaration>
<I/O ports declaration>
<internal signals declaration>
<task/functions/variables>

<module item 1>
<module item 2>
…
endmodule              // nessun ; dopo endmodule
```

#### Le parti del modulo

L'esempio di tutte le slide è il **blocco aritmetico dell'ALU** della Lez002 ([[lez002-tecniche-di-progetto|Lezione 2]]): T = A × B, S = A + B1 + c, B1 da `b_op`, e un mux comandato da m che sceglie fra T e S.

| Parte | Cosa contiene | Nell'esempio |
|---|---|---|
| **porte I/O** | i segnali che collegano il modulo agli altri moduli: direzione, bit, aritmetica (`signed`) | A, B, Z, zero, invert, c, m |
| **segnali interni** | segnali calcolati nel modulo, **senza direzione** | B1, T, S |
| **module item** | la circuiteria interna e i suoi collegamenti | moltiplicatore, `b_op`, sommatore, MUX |
| **parametri** | cambiano bit dei segnali, livelli di pipeline, uso selettivo di un item; si possono cambiare quando il modulo viene istanziato | — |
| **task / funzioni / variabili** | di solito **non sintetizzabili**, per la simulazione | — |

**Gli item sono istruzioni concorrenti:** l'ordine in cui si scrivono non cambia il circuito. Tutti i blocchi funzionano insieme, come nell'hardware.

✍️ Appunti: p.12 «unità di calcolo di un calcolatore»; p.14 su b_op «altro modulo visto come scatola»; p.18 i parametri «configurano il circuito ma non modificano l'architettura»; p.20 task e funzioni «esistono per simulare il circuito, non per descriverlo».

**Esempio di parametro** (🧩):
```verilog
module sommatore (A, B, S);
  parameter N = 16;
  input  [N-1:0] A, B;
  output [N-1:0] S;
  assign S = A + B;
endmodule

sommatore #(.N(8)) u1 (a8, b8, s8);   // istanza a 8 bit dello stesso modulo
```
Il codice resta lo stesso, il circuito sintetizzato no.

#### L'esempio dichiarato

```verilog
module myModule ( A,B,c,zero,invert,m ,Z);
input signed [15:0] A, B;
input zero, invert, c, m;
output [15:0] Z;
wire [15:0] B1;
wire signed [15:0] S, T;
<module item 1>
…
endmodule
```

![[figura-verilog-modulo-e-schema.svg]]
*🧩 Figura mia: il codice e lo schema con lo stesso colore per lo stesso ruolo. Porte d'ingresso in blu, uscita in arancio, segnali interni in verde, module item in viola.*

#### Commenti, formato, maiuscole

- Commenti come in C: `//` e `/* … */`.
- **Formato libero:** spazi e a capo vengono ignorati.
- **Dichiarazione implicita** dei segnali, con parametri di default: net a 1 bit.
- **Case-sensitive:** `A` e `a` sono segnali diversi. Controllare sempre le dichiarazioni.

🧩 La dichiarazione implicita è pericolosa. Un errore di battitura come `assign soma = A + B;`, con `somma` dichiarata, crea un filo `soma` da 1 bit e lascia `somma` senza driver.

> 🎯 Esame: struttura del modulo; porte e segnali interni; parametri; perché l'ordine degli item non conta.

---

### Tipi di dato e dichiarazione dei segnali in Verilog · [[Lez007_Verilog01.pdf#page=23|p. 23]]–[[Lez007_Verilog01.pdf#page=38|38]]

- Ogni bit vale **0**, **1**, **X** (valore sconosciuto) o **Z** (alta impedenza). I segnali sono di solito **vettori**, e i 4 valori valgono per ogni bit.
- Due famiglie di tipi:

| | **Variabili** (`reg`) | **Net** (`wire`) |
|---|---|---|
| Cosa sono | memorizzano un valore | connessioni fisiche fra nodi |
| Memoria | sì: tengono lo stato di registri e memorie | no |
| Cosa si assegna | **solo un valore** | **solo un driver** |

✍️ Appunti: p.24 «set di valori quaternario, per le situazioni eccezionali»; p.25 «alla net posso assegnare un driver, non un valore».

```verilog
wire w;  assign w = a & b;              // net: il driver è una AND
reg  r;  always @(posedge clk) r <= d;  // variabile: tiene il valore fra un fronte e l'altro
```

![[figura-verilog-valori-e-tipi.svg]]
*🧩 Figura mia: i 4 valori di un bit; variabile (valore memorizzato) e net (filo pilotato da un driver).*

#### La tabella dei tipi

| Tipo | Gruppo | Default | Uso |
|---|---|---|---|
| `integer`, `time` | variabile | X | solo simulazione |
| `real`, `realtime` | variabile | 0 | solo simulazione |
| **`reg`** | variabile | X | **per i segnali**: memorie e logica combinatoria |
| **`wire`** | net | Z | **per i segnali**: logica combinatoria, driver singolo |
| `tri`, `supply0/1`, `tri0/1`, `wand`, `wor`, `triand`, `trior` | net | Z | **mai in RTL** (driver multipli, alimentazioni) |

Per i segnali RTL si usano **solo `reg` e `wire`**. ✍️ p.28: gli altri «servono più a basso livello».
🧩 I default si spiegano così: una variabile mai assegnata è sconosciuta (X), una net senza driver è scollegata (Z).

#### La dichiarazione di un segnale

```
<direction> <type> <arithmetic> <vector range> <name> <array range>
```

| Campo | Valori | Significato |
|---|---|---|
| direction | `input` / `output` / `inout` | input: non si assegna; output: non si legge; inout: entrambe le cose. Solo per le porte |
| type | `reg` / `wire` / omesso | omesso = `wire` |
| arithmetic | `signed` / omesso | signed = complemento a 2; omesso = unsigned |
| vector range | `[MSB:LSB]` / omesso | omesso = 1 bit. Buona pratica: LSB = 0, MSB > 0. Il bit MSB è sempre il più significativo |
| name | stringa | non inizia con `$` né con un numero, niente spazi, case-sensitive |
| array range | `[MSB:LSB]` / omesso | per le memorie ([[lez007-verilog-03|Lezione 9]]) |

Esempio: `input signed [15:0] A, B;` sono due porte d'ingresso, `wire` (tipo omesso), a 16 bit, in complemento a 2. 🧩 Stessi bit, valore diverso: `4'b1111` vale 15 da unsigned e −1 da signed (−8 + 4 + 2 + 1).

#### Stringhe

Non esiste un tipo stringa: una stringa si mette in un `reg` con 8 bit per carattere.
```verilog
reg [4*8:1] myString;      // 4 caratteri × 8 bit = 32 bit
myString = "abcd";
```

> 🎯 Esame: i 4 valori; variabili e net; perché `reg` e `wire`; i campi della dichiarazione; `signed`.

---

### Module item, continuous assign e istanze (pp. 39–47 e Lez007_Verilog02 pp. 2–5)

I **module item** descrivono la funzionalità del circuito dentro un modulo. Alcuni tipi non si usano mai per la sintesi e non sono trattati nel corso. I 5 tipi mostrati:

| Tipo | Cosa fa | Esempio (🧩) |
|---|---|---|
| **Continuous assign** | assegna un **driver** a una net. **Da preferire sempre**, ma **solo per logica combinatoria** | `assign y = a & b;` |
| **Module instance** | aggiunge un **sotto-modulo** alla gerarchia (per es. `b_op` definito in un altro file) | `b_op inst1 (B, zero, invert, B1);` |
| **Procedural description** | descrive una **sequenza di eventi**; è l'**unico item per i registri** e assegna valori alle variabili. A volte semplifica la logica combinatoria; si usa nei testbench | `always @(posedge clk) q <= d;` |
| **Gate e UDP instance** | come un'istanza, ma di **oggetti predefiniti** del linguaggio; raramente usato per la sintesi | `and g1 (y, a, b);` |
| **Generate** | generazione **parametrica** di codice (lezioni future) | — |

✍️ Appunto di p.40 sulla descrizione procedurale: «viola il funzionamento combinatorio». 🧩 Va letto così: la procedura si scrive come una sequenza, ma la sintesi ne ricava comunque un circuito, combinatorio o con registri ([[lez007-verilog-02|Lezione 8]]).

#### Continuous assign

```verilog
assign netname = expression;
```
L'espressione contiene net, variabili, operatori e costanti. Esempio della slide, nel blocco aritmetico:
```verilog
assign T = A * B;     // il moltiplicatore che pilota il filo T
```
✍️ Appunti: p.46 «l'espressione descrive il comportamento ingresso-uscita»; p.47 una costante è «un valore di un bit bloccato a 0 o 1».
🧩 T è a 16 bit come A e B, quindi riceve solo i 16 bit bassi del prodotto: per tenerlo intero servirebbero 32 bit ([[lez007-verilog-02|Lezione 8]]).

#### Module instance

```
<module name> <instance name> (<port connections>);
```
- **module name:** un modulo già dichiarato in un file del progetto.
- **instance name:** **unico** nel modulo corrente. Lo stesso modulo si può istanziare più volte, con nomi diversi.
- Le porte si collegano:
  - **per posizione**, «veloce ma inaffidabile», nell'ordine della dichiarazione del modulo;
  - **per nome**, più affidabile: `.porta_del_modulo(segnale_corrente)`.

```verilog
module b_op (myB, myZ, myI, Y);  /* ... */  endmodule

b_op inst1 (B, zero, invert, B1);                              // per posizione
b_op inst1 (.myB(B), .myZ(zero), .myI(invert), .Y(B1));         // per nome
```
🧩 Se cambia l'ordine delle porte di `b_op`, la versione per posizione collega i segnali sbagliati senza dare errori.

![[lez007b-verilog-p5-connessione-per-nome.png]]
*Figura di Lez007_Verilog02 p.5: `.Y(B1)` collega la porta Y di b_op al segnale B1 di myModule.*

> 🎯 Esame: i tipi di item; continuous assign solo combinatorio; istanze, collegamento per posizione e per nome.

---

### Numeri e operatori in Verilog · [[Lez007_Verilog01.pdf#page=48|p. 48]]–[[Lez007_Verilog01.pdf#page=58|58]]

#### Numeri

```
<sign> <size> ' <representation base> <digits>
```
- **sign:** `-` oppure omesso.
- **size:** il **numero di bit**.
- **base:** `d`, `b`, `o`, `h`.
- `_` separa le cifre; cifre e base non distinguono maiuscole e minuscole.
- La size si può **omettere** quando la decide l'espressione.

```verilog
module myModule (y);
output wire [7:0] y;
assign y = -8'h1a;     // equivale a -8'b0001_1010 e a -8'd26
endmodule
```

**Derivazione** (🧩) di −8'h1a:
1. 1a₁₆ = 1·16 + 10 = 26, cioè 0001_1010.
2. Complemento a 2: si invertono i bit (1110_0101) e si aggiunge 1, quindi **1110_0110** = E6₁₆.
3. Verifica: −128 + 64 + 32 + 4 + 2 = −26 ✓.

✍️ Appunti di p.49: «cosa accade se non inserisco questo» (il segno meno). 🧩 Senza il meno y vale +26 = 0001_1010.

![[figura-verilog-numeri.svg]]
*🧩 Figura mia: il letterale scomposto e i passaggi bit per bit.*

#### Categorie di operatori

Unari, binari o ternari: aritmetici (`+ - * / ** %`), relazionali (`> >= < <=`), logici, di riduzione, bitwise, di uguaglianza, condizionale, concatenazione/replica, bit-select e part-select, shift.

Esempi (🧩) con **A = 4'b1011** e **B = 4'b0110**:

| Categoria | Simboli | Risultato | Esempio |
|---|---|---|---|
| **Logici** | `!`, `&&`, <code>&#124;&#124;</code> | 1 bit: un vettore è vero se diverso da zero | `A && B` = 1 · `!A` = 0 |
| **Riduzione** (unari) | `&`, <code>&#124;</code>, `^`, `~&`, <code>~&#124;</code>, `~^` | 1 bit: l'operazione fra **tutti i bit** di A | `&A` = 0 · <code>&#124;A</code> = 1 · `^A` = 1 (tre 1) |
| **Bitwise** | `&`, <code>&#124;</code>, `^`, `~^` (binari); `~` (unario) | un vettore: bit per bit | `A & B` = 0010 · `A ^ B` = 1101 · `~A` = 0100 |
| **Uguaglianza** | `==`, `!=` (sconosciuto se ci sono x/z); `===`, `!==` (confrontano anche x e z) | 1 bit | `4'b10x1 == 4'b10x1` = x · `4'b10x1 === 4'b10x1` = 1 |
| **Condizionale** | `c ? e2 : e3` | e2 se c è vero, altrimenti e3 | `(A > B) ? A : B` = 1011 |
| **Concatenazione / replica** | `{e1, e2}` · `{n{e}}`, con n costante non negativa | un vettore | `{A, B}` = 1011_0110 · `{2{A}}` = 1011_1011 |
| **Bit-select / part-select** | `V[i]` · `V[a:b]` · `V[a +: n]` · `V[a -: n]` | bit o sotto-vettore, **senza invertire l'ordine** | `A[3]` = 1 · `A[3:2]` = 10 · `A[1 +: 2]` = A[2:1] = 01 |
| **Shift** | `<<`, `>>` (entrano 0); `<<<` (entrano 0); `>>>` (signed: entra l'MSB) | un vettore; operando destro sempre unsigned | con V = 1001_0110: `V >> 2` = 0010_0101; `V >>> 2` signed = 1110_0101 |

Esempio della slide di part-select: `assign Z = A[15:12];` equivale a `A[12 +: 4]` e ad `A[15 -: 4]`.

![[figura-verilog-operatori.svg]]
*🧩 Figura mia: gli esempi della tabella bit per bit.*

🧩 **Riduzione e bitwise usano lo stesso simbolo, ma con un numero diverso di operandi.**
- `|A` è **una** porta OR a 4 ingressi, che vale 1 se A ha almeno un 1.
- `A | B` sono **quattro** porte OR a 2 ingressi, una per bit.
- Usi tipici: `~|risultato` è il flag di zero, `^dato` è la parità.

**Attenzione:** `4'b0100 & 4'b0010` = 0000, mentre `4'b0100 && 4'b0010` = 1.

> 🎯 Esame: leggere `-8'h1a`; logici, riduzione e bitwise; `==` e `===`; part-select; shift logico e aritmetico.

---

### EDA Playground · [[Lez007_Verilog01.pdf#page=59|p. 59]]

Un sito (edaplayground.com) per scrivere e **simulare Verilog/SystemVerilog dal browser**, usato a lezione. ✍️ Appunti: «sito edaplayground → mail universitaria», per la registrazione.

- Due riquadri: **`testbench.sv`** (simulazione) e **`design.sv`** (circuito). Pulsante **Run**; in basso il **Log** con gli errori.
- Il simulatore si sceglie a sinistra; nelle schermate delle lezioni compaiono Cadence Xcelium, Aldec Riviera e Synopsys VCS.
- **Forme d'onda:**
  1. scrivere nel testbench `$dumpfile("dump.vcd"); $dumpvars;`;
  2. spuntare **«Open EPWave after run»**;
  3. in EPWave cliccare «Get Signals» e aggiungere i segnali.

![[lez007-verilog-p59-foto-edaplayground.png]]
*Foto di p.59: la demo con il testbench `tb_LU`, il modulo `LU` e un errore nel log.*

---

### Verilog: modulo e testbench (esercizi)

#### Metodo
1. **Porte:** i segnali che entrano ed escono, con direzione, bit e `signed`. **Segnali interni:** `wire` senza direzione.
2. **Un item per ogni blocco:** `assign` per la logica combinatoria, un'istanza per i sotto-moduli.
3. **Testbench:** un modulo senza porte. Gli ingressi pilotati dal testbench sono `reg`, le uscite del circuito `wire`.

#### Caso 1 — Il blocco aritmetico dell'ALU
**Traccia** (p.12): dichiarare il modulo dello schema.
```verilog
module myModule (A, B, c, zero, invert, m, Z);
  input  signed [15:0] A, B;     // porte d'ingresso a 16 bit
  input  zero, invert, c, m;     // porte a 1 bit
  output [15:0] Z;
  wire   [15:0] B1;              // segnali interni
  wire   signed [15:0] S, T;
  assign T = A * B;              // primo item: il moltiplicatore
endmodule
```

#### Caso 2 — La demo in aula: modulo LU e testbench
**Traccia** (foto di p.59): il docente scrive un modulo e un testbench; la simulazione dà un errore.
```verilog
module LU(A,B,sel,Y);
  input [15:0] A, B;
  input sel;
  output [15:0] Y;
  wire [15:0] mulY;
  assign mulY = A*B;
  assign Y = sel ? mulY : {(16){1'b0}};    // sel = 1: prodotto; sel = 0: 16 zeri
endmodule

module tb_LU;
  wire [15:0] A, B;
  wire sel;
  wire [15:0] Y;
  LU pippo(A,B,sel,Y);
  initial begin
    A <= 16'd0;  B <= 16'd0;  s <= 1'b0;   // errore: 's' non dichiarato
  end
endmodule
```
Il log dice: «Identifier 's' has not been declared yet». Le correzioni:
1. `s` va scritto `sel`;
2. A, B e sel ricevono **valori** dentro `initial`, quindi vanno dichiarati `reg`: a una net si assegna solo un driver.

```verilog
reg [15:0] A, B;  reg sel;  wire [15:0] Y;
```

#### Trappole
- Niente `;` dopo `endmodule`.
- Nomi sbagliati: il linguaggio è case-sensitive e c'è la dichiarazione implicita.
- Un `wire` assegnato in un `initial`: serve `reg`.

_Aggiornato: 2026-10-10 — file unico per il PDF_

## Lezione 8 — Verilog (parte 2)

*Fonte: Lez007_Verilog02.pdf (1-40 pagine).*

> PDF: Lez007_Verilog02.pdf. Le slide non sono numerate: i numeri sono le pagine del PDF.

La seconda parte su Verilog spiega le direttive di compilazione, le procedure (initial, always), la differenza fra assegnamento bloccante e non bloccante, il modello di esecuzione del simulatore con le sue code di eventi, e le system task di stampa. Le regole di istanza dei moduli (pp. 2–5) sono riportate nella [[lez007-verilog-01|Lezione 7]], insieme agli altri module item. Chiude il codice del neurone mostrato a fine lezione.

---

### Direttive di compilazione: `include e `timescale · [[Lez007_Verilog02.pdf#page=6|p. 6]]–[[Lez007_Verilog02.pdf#page=10|10]]

- Le direttive iniziano con l'**accento grave** `` ` `` (ASCII 0x60), diverso dall'apostrofo `'` (0x27) dei numeri.
- **Portata:** valgono dal punto in cui vengono lette, **in tutti i file successivi**, finché un'altra direttiva non le sostituisce.
- Elenco: `` `begin_keywords ``, `` `celldefine ``, `` `default_nettype ``, `` `define ``, `` `else ``, `` `elsif ``, `` `end_keywords ``, `` `endcelldefine ``, `` `endif ``, `` `ifdef ``, `` `ifndef ``, `` `include ``, `` `line ``, `` `nounconnected_drive ``, `` `pragma ``, `` `resetall ``, `` `timescale ``, `` `unconnected_drive ``, `` `undef ``.
- Per le simulazioni semplici servono **`` `include ``** e **`` `timescale ``**. `` `timescale `` agisce sulle istruzioni delle procedure.

#### `include

Inserisce **tutto il contenuto** di un file al posto della direttiva. Serve per definizioni comuni e task, e migliora organizzazione e manutenzione del codice.
```verilog
`include "parts/count.v"
`include "fileB"
```

#### `timescale

```
`timescale time_unit / time_precision
```
- **time_unit:** l'unità dei tempi e dei ritardi.
- **time_precision:** come si **arrotondano** i ritardi.
- Valori ammessi: 1, 10 o 100 seguiti da s, ms, us, ns, ps, fs.
- Vale per i moduli che seguono, fino al prossimo `` `timescale ``.
- Senza `` `timescale `` (o dopo `` `resetall ``) unità e precisione dipendono dal simulatore. È un **errore** se solo alcuni moduli lo hanno.
- La precisione **più piccola** di tutto il progetto fissa quella della simulazione.

**Esempio** (🧩, dalla simulazione di p.39): con `` `timescale 1ns/1ps ``, `#10.1234` vale 10.1234 ns, cioè 10123.4 ps, arrotondato alla precisione di 1 ps: **10.123 ns**.

> 🎯 Esame: `` ` `` contro `'`; portata di una direttiva; `` `include ``; unità e precisione di `` `timescale ``.

---

### Descrizione procedurale: initial, always, always @ · [[Lez007_Verilog02.pdf#page=11|p. 11]]–[[Lez007_Verilog02.pdf#page=18|18]]

Una procedura è una **sequenza ordinata di istruzioni**, come nei linguaggi di programmazione. A differenza di quelli:
- **non si può chiamare**;
- **l'intera procedura è concorrente** con gli altri module item.

| Tipo | Uso | Note |
|---|---|---|
| `initial` | simulazione | eseguita **una sola volta**, all'inizio |
| `always` | simulazione | **ricomincia** appena finisce (per es. `always #5 clk = ~clk;`) |
| `always @ (lista eventi)` | **descrizione dell'hardware** | eseguita sugli **eventi** dei segnali |

Tutte e tre usano la stessa sintassi (`begin … end`) e gli stessi tipi di istruzioni.

#### La lista degli eventi

- Eventi separati da `or` oppure da `,`: `always @ (A or posedge B or negedge C)`.
- Un'**espressione** scatta quando **cambia valore**.
- `posedge` / `negedge` scattano su un **fronte del bit meno significativo**:

| Da \ A | 0 | 1 | x | z |
|---|---|---|---|---|
| **0** | — | posedge | posedge | posedge |
| **1** | negedge | — | negedge | negedge |
| **x** | negedge | posedge | — | — |
| **z** | negedge | posedge | — | — |

🧩 In pratica: posedge = qualunque passaggio «verso l'alto», negedge = «verso il basso».

`always @` serve **sia per la logica combinatoria sia per quella sequenziale**:
```verilog
always @ (A or B)        // combinatoria: tutti gli ingressi nella lista (una NAND)
  C <= ~(A & B);

always @ (posedge clk)   // sequenziale: solo il fronte del clock (un flip-flop D)
  Q <= D;
```

#### Istruzioni e controllo del tempo

Le istruzioni più usate:
- controllo del tempo;
- assegnamento di valore;
- controllo di flusso (if, case, cicli: [[lez007-verilog-03|Lezione 9]]);
- task e funzioni ([[lez007-verilog-03|Lezione 9]]);
- system task: stampa, `$stop`/`$finish`, file, matematica ([[lez007-verilog-03|Lezione 9]]);
- controllo dei thread: `fork`/`join` ([[lez007-verilog-03|Lezione 9]]).

**Il controllo del tempo** può fermare la procedura in due modi:
- **`#<espressione>;`** ferma la procedura per un tempo:
  - l'espressione è sempre unsigned;
  - x e z valgono 0;
  - l'unità è quella di `` `timescale ``;
- **`@(<eventi>);`** la ferma fino a un evento, con le stesse regole della lista di `always @`.

```verilog
initial begin
  statement1;
  #10;               // pausa di 10 unità di tempo
  @(posedge clk);    // poi aspetta il fronte di salita
  statement2;
end
```

> 🎯 Esame: i tre tipi di procedura; lista degli eventi e fronti con x/z; `always @` combinatorio e sequenziale; `#` e `@`.

---

### Assegnamento bloccante (=) e non bloccante (<=) · [[Lez007_Verilog02.pdf#page=19|p. 19]]–[[Lez007_Verilog02.pdf#page=25|25]], [[Lez007_Verilog02.pdf#page=40|p. 40]]

Nelle procedure si usa solo l'**assegnamento di valore**: a sinistra una **variabile**, a destra un'espressione. Gli altri tipi di assegnamento ammessi da Verilog sono cattiva pratica.

| | **Bloccante `=`** | **Non bloccante `<=`** |
|---|---|---|
| Quando cambia la variabile | **subito** | il nuovo valore si calcola subito, l'aggiornamento avviene **dopo** |
| Per descrivere circuiti | **non adatto** | **da usare sempre** |

#### Il registro a scorrimento

Il circuito voluto sono due flip-flop in cascata, I → Q1 → Y.

**Con il bloccante:**
```verilog
always @ (posedge clk)
begin
  Q1 = I;      // Q1 aggiornato subito
  Y  = Q1;     // Y prende il Q1 appena aggiornato
end
```
Il primo flip-flop campiona il valore di **prima** del fronte, il secondo quello di **dopo**: Y = Q1, cioè **un solo registro**.

Con due procedure separate va **peggio**:
- le procedure sono concorrenti e il loro ordine di esecuzione è **sconosciuto**;
- il risultato dipende dall'ordine.

L'assegnamento bloccante genera eventi che cambiano lo stato. Per descrivere un circuito sincrono bisogna invece **programmare** la valutazione degli effetti degli eventi.

**Con il non bloccante:**
```verilog
always @ (posedge clk) Q1 <= I;
always @ (posedge clk) Y  <= Q1;
```
I nuovi valori di Q1 e Y vengono **calcolati** ma non aggiornati subito: Y riceve il Q1 di **prima** del fronte, in qualunque ordine. Sono **due registri**.

![[figura-verilog2-shiftreg-bloccante-vs-non.svg]]
*🧩 Figura mia: gli stessi ingressi nelle due versioni. Con `=` Q1 e Y coincidono, con `<=` Y è Q1 ritardato di un ciclo.*

#### Buone pratiche

- **Usare sempre il non bloccante per descrivere circuiti.** Il bloccante va bene negli `initial` e nelle procedure non sintetizzabili.
- In simulazione, dare gli ingressi e controllare le uscite **quando il circuito è stabile**.

> ⚠️ L'esempio di p.19 scrive un invertitore come `B = ~A;` (bloccante), mentre p.40 chiede di usare sempre `<=`: nel corso conviene seguire p.40.

> 🎯 Esame: `=` e `<=`; perché il registro a scorrimento con `=` diventa un solo flip-flop; quale usare dove.

---

### Il modello di esecuzione di Verilog · [[Lez007_Verilog02.pdf#page=26|p. 26]]–[[Lez007_Verilog02.pdf#page=33|33]], [[Lez007_Verilog02.pdf#page=40|p. 40]]

Verilog descrive l'esecuzione con 3 oggetti:
- **update event:** cambia un segnale o il tempo di simulazione;
- **evaluation event:** un aggiornamento richiede di **rivalutare un processo**;
- **processo:** moduli, continuous assign, blocchi procedurali. Sono sensibili ai segnali (moduli, `assign`, `always @`) o al tempo (`initial`, `always`).

#### Le 4 code

Gli eventi stanno in **code non ordinate**. Per ogni tempo di simulazione il simulatore ha:

| Coda | Contiene |
|---|---|
| **attivi** | gli eventi in esecuzione |
| **inattivi** | i nuovi eventi generati durante l'esecuzione |
| **non bloccanti** | gli aggiornamenti dei `<=`: il nuovo valore è calcolato, ma la variabile **tiene il vecchio** finché non tocca a questa coda |
| **monitor** | eventi creati da alcune istruzioni, di solito system task (`$monitor`, `$strobe`) |

**Ordine di esecuzione:**
1. si eseguono gli eventi **attivi**; quelli nuovi vanno negli **inattivi**;
2. attivi vuoti → gli inattivi passano negli attivi, e si riparte;
3. attivi e inattivi vuoti → si eseguono i **non bloccanti** (che possono generare nuovi eventi attivi);
4. per ultimi i **monitor**;
5. tutte le code vuote → si passa al **tempo successivo**. Un `#10` crea le code di un altro tempo di simulazione.

![[figura-verilog2-code-eventi.svg]]
*🧩 Figura mia: le 4 code e la traccia del registro a scorrimento con `<=`. I lati destri vengono letti tutti prima degli aggiornamenti, per questo Y riceve il Q1 di prima del fronte.*

#### Race condition

```verilog
assign p = q;
initial begin
  q = 1;
  #1;
  q = 0;
  $display(p);    // valore imprevedibile
end
```
`q = 0` e `$display(p)` generano due eventi di valutazione concorrenti: non si sa se `$display` legga p prima o dopo l'aggiornamento di `assign`. 🧩 Rimedio: leggere quando il circuito è stabile, per esempio con `#1` prima della stampa oppure con `$strobe`.

> 🎯 Esame: eventi e processi; le 4 code e il loro ordine; perché `<=` non dipende dall'ordine; race condition.

---

### System task di stampa: $display, $write, $strobe, $monitor · [[Lez007_Verilog02.pdf#page=34|p. 34]]–[[Lez007_Verilog02.pdf#page=39|39]]

Quattro task stampano informazioni sul terminale del simulatore **durante la simulazione**. Si chiamano dentro un blocco procedurale, con argomenti che sono espressioni o stringhe. Nella stringa, `%` introduce un formato, sostituito dal valore dell'espressione corrispondente.

```verilog
A = 1'b1;
$display("A value is %b", A);    // stampa: A value is 1
```

| Formato | Significato | Formato | Significato |
|---|---|---|---|
| `%h` | esadecimale | `%c` | carattere ASCII |
| `%d` | decimale | `%m` | nome gerarchico (senza argomento) |
| `%o` | ottale | `%s` | stringa |
| `%b` | binario | `%e`, `%f`, `%g` | solo reali: esponenziale, decimale, il più corto |

Caratteri speciali: `\n` (a capo), `\t` (tab), `\\`, `\"`, `%%`.

#### Le quattro task

| Task | Comportamento |
|---|---|
| `$display` | va a capo alla fine; valuta le espressioni **subito** |
| `$write` | come `$display` ma **senza** a capo |
| `$strobe` | valuta quando **tutti gli eventi dell'istante** sono stati eseguiti |
| `$monitor` | **monitor continuo**: stampa ogni volta che un'espressione cambia, salvo `$time`, `$stime`, `$realtime` |

#### L'esempio di p.39

```verilog
`timescale 1ns/1ps
module myTB;
  reg A;
  initial begin
    A = 0;
    #10.1234;
    $display("[display] time: %g A: %b", $realtime, A);
    $monitor("[monitor] time: %g A: %b", $realtime, A);
    $strobe("[strobe] time: %g A: %b", $realtime, A);
    A = 1'b1;
    #10; #10;
    A = 1'b0;
    #10;
    $display("time: %g - fine simulazione", $realtime);
    $finish;
  end
endmodule
```
Output: `[display] 10.123 A: 0` · `[monitor] 10.123 A: 1` · `[strobe] 10.123 A: 1` · `[monitor] 30.123 A: 0` · `time: 40.123 - fine simulazione`.

**Display e strobe vedono valori diversi; monitor non reagisce ai cambiamenti di $realtime.** Perché (🧩):
1. `#10.1234` diventa 10.123 ns.
2. `$display` legge A **prima** di `A = 1`, quindi stampa 0.
3. `$strobe` e `$monitor` leggono a fine istante, nella coda monitor, quindi stampano 1.
4. A 20.123 non cambia A, quindi non c'è stampa; a 30.123 sì.

![[figura-verilog2-display-strobe-monitor.svg]]
*🧩 Figura mia: la forma d'onda di A e i punti in cui stampa ogni task.*

> 🎯 Esame: le 4 task; i formati; prevedere l'output di p.39.

---

### Verilog: simulazione e assegnamenti (esercizi)

#### Metodo
1. **Registri descritti con `<=`:** i lati destri si leggono con i valori di **prima** del fronte. **Con `=`:** le variabili cambiano subito.
2. **Tempi:** numero × unità di `` `timescale ``, arrotondato alla precisione.
3. **Fronti:** posedge = verso l'alto, negedge = verso il basso; conta solo il bit meno significativo.

#### Caso 1 — Registro a scorrimento con = e con <=
**Traccia:** I campionato sui fronti vale 0, 1, 1, 0. Q1 e Y partono da X.

| Fronte | I | Q1 (=) | Y (=) | Q1 (<=) | Y (<=) |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | X |
| 2 | 1 | 1 | 1 | 1 | 0 |
| 3 | 1 | 1 | 1 | 1 | 1 |
| 4 | 0 | 0 | 0 | 0 | 1 |

Con `=` Y è uguale a Q1: un solo registro. Con `<=` Y è Q1 ritardato di un ciclo: due registri.

#### Caso 2 — Ritardi e fronti
- Con `` `timescale 10ns/1ns `` e `#2.37`: 2.37 × 10 ns = 23.7 ns, arrotondato alla precisione di 1 ns: **24 ns**.
- `posedge clk` scatta per 0→1, x→1, 0→z; non scatta per 1→x (che è negedge) né per z→x (nessun fronte).

#### Caso 3 — La race di p.40
**Traccia:** con `assign p = q;` e `q = 1; #1; q = 0; $display(p);` la stampa può valere 0 o 1. **Correzione:** `q = 0; #1; $display(p);` stampa sempre 0.

#### Trappole
- `=` per descrivere registri.
- `always` senza `#` né `@`: ciclo infinito nello stesso istante.
- Lista degli eventi incompleta in un `always` combinatorio.
- Istanza collegata per posizione con l'ordine delle porte sbagliato.

---

### Datapath in Verilog: quanti bit servono (il neurone) (codice di fine lezione)

#### Metodo
- **Prodotto** n × m bit → **n + m** bit. **Somma** di due numeri a n bit → **n + 1** bit.
- In virgola fissa i bit frazionari si **sommano** nel prodotto. Scartare k bit bassi = dividere per $2^k$.

#### Casi svolti
#### Caso 1 — Il neurone
Il codice del docente, con i refusi originali:
```verilog
module neurone(ck, arst, I1, I2, Y);
  input clk, arst;
  input signed [7:0] I1, I2;
  output reg [9:0] Y;
  wire signed [7:0] C1,C2;
  wire signed [15:0] outM1, outM2;
  wire signed [16:0] outs;
  wire signed [9:0] inReg;

  assign outs = outM1 +outM2;
  assign outM1 = I1*C1;
  assign outM2 = I2*C2;
  assign inReg = outs[16 -:10];

  always @ (posedge clk or posedge arts)
    if (arts) Y <= {(10){1'd0}};
    else      Y <= inReg;
endmodule
```
![[lez007b-verilog-neurone-codice-prof.png]]

**Cosa fa:** $Y \leftarrow I_1C_1 + I_2C_2$, cioè due moltiplicatori, un sommatore e un registro a 10 bit con reset asincrono.

**Perché 8 → 16 → 17 → 10 bit:**
1. **Prodotto:** (−128)·(−128) = 16384 = 2¹⁴, che non sta in 15 bit signed ma sta in **16**.
2. **Somma:** 16384 + 16384 = 32768 = 2¹⁵, che non sta in 16 bit signed ma sta in **17**.
3. **Uscita:** si leggono gli ingressi in virgola fissa **Q1.7**, cioè valore = intero/128. Allora:
   - i prodotti sono Q2.14;
   - la somma è Q3.14;
   - togliendo 7 bit (÷128) si torna a **7 bit frazionari** come gli ingressi, e restano **3 bit interi**: **Q3.7, 10 bit**.

   I 3 bit interi servono perché il risultato può arrivare a ±2.

**Esempio:** I1 = 0.5 (64), C1 = 0.75 (96), I2 = −0.25 (−32), C2 = 0.5 (64).
- outM1 = 6144 e outM2 = −2048, quindi outs = 4096;
- inReg = 4096/128 = 32, e 32/128 = **0.25**, cioè proprio 0.5·0.75 − 0.25·0.5.

**Caso peggiore:** tutti i valori a −1. Allora outs = 32768, inReg = 256, cioè 2.0: 256 non sta in 8 bit, ma sta in 10.

![[figura-verilog2-neurone-bit.svg]]
*🧩 Figura mia: larghezza di ogni bus e i 7 bit scartati.*

**Errori del codice:**
- `ck` invece di `clk`;
- `arts` invece di `arst`;
- `C1` e `C2` senza driver: vanno resi ingressi (o costanti).

#### Caso 2 — Il testbench del neurone (correzione)
Errori trovati in simulazione:
- `wire` assegnati in un `initial`: servono `reg`;
- `8'd0.1`: i numeri con base non accettano decimali; in Q1.7, 0.1 si scrive 0.1·128 ≈ `8'sd13`;
- clock con un solo fronte.

```verilog
`timescale 1ns/1ps
module neurone_tb;
  reg clk1, arst1;
  reg signed [7:0] A, B, W1, W2;
  wire [9:0] Y1;
  neurone n(.clk(clk1), .arst(arst1), .I1(A), .I2(B), .C1(W1), .C2(W2), .Y(Y1));
  always #5 clk1 = ~clk1;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars;      // per vedere le forme d'onda in EPWave
    clk1 = 0; arst1 = 1;
    A = 8'sd64; B = 8'sd32; W1 = 8'sd13; W2 = 8'sd26;    // 0.5, 0.25, ≈0.1, ≈0.2
    #12 arst1 = 0;
    @(posedge clk1); #1;
    $display("Y = %d -> %f", $signed(Y1), $signed(Y1) / 128.0);   // Y = 13 -> 0.101562
    $finish;
  end
endmodule
```

#### Trappole
- Risultati intermedi troppo stretti: si perde il prodotto o si va in overflow.
- `signed` dimenticato.
- `[16 -: 10]` (10 bit) confuso con `[16:10]` (7 bit).

_Aggiornato: 2026-10-10 — file unico per il PDF_

## Lezione 9 — Verilog (parte 3)

*Fonte: Lez007_Verilog03.pdf (1-66 pagine).*

> PDF: Lez007_Verilog03.pdf. Le slide non sono numerate: i numeri sono le pagine del PDF. Appunti a mano (✍️, da verificare) alle pp. 7 e 10.

La terza parte su Verilog completa le istruzioni delle procedure e gli strumenti per i testbench:
- **controllo di flusso**: if-else, case, casez, casex e cicli. Il tema centrale è **quando if e case descrivono logica combinatoria e quando una memoria**;
- **task e funzioni**;
- **fork-join** e blocchi con nome;
- **funzioni di sistema**: tempo, conversioni, controllo, numeri casuali, matematica;
- **file**: aprire, scrivere, leggere, spostarsi;
- **array e memorie**.

---

### 1. Controllo di flusso · [[Lez007_Verilog03.pdf#page=2|p. 2]]

Verilog ha:
- istruzioni **condizionali**: `if-else`;
- decisioni **a più vie**: `case`, `casez`, `casex`;
- **cicli**: `forever`, `repeat`, `while`, `for`.

**Questi costrutti si usano solo dentro le procedure** (`initial`, `always`).

---

### 2. if-else · [[Lez007_Verilog03.pdf#page=3|p. 3]]–[[Lez007_Verilog03.pdf#page=4|4]]

#### Sintassi · [[Lez007_Verilog03.pdf#page=3|p. 3]]
```
if (<expression 1>)
  <statement or sequential block>
else if (<expression 2>)
  <statement or sequential block>
else
  <statement or sequential block>
```
- Le parti `else if` ed `else` si possono **omettere**.
- Le espressioni contengono net, variabili, costanti e operatori.
- Il risultato di un'espressione si valuta come **vero o falso**. È **vero** se il vettore risultato è **diverso da zero** e **non contiene x né z**.
- Si esegue **un solo** blocco: quello della **prima** espressione vera.
- Un **blocco sequenziale** è una lista di istruzioni racchiuse fra `begin` ed `end`:
```verilog
begin
  statement 1
  statement 2
  …
end
```

![[lez007c-verilog-p3-if-else.png]]
*p.3: sintassi dell'if-else.*

#### if-else e logica combinatoria · [[Lez007_Verilog03.pdf#page=4|p. 4]]
- Nella forma completa il costrutto è una **decisione a più vie**, equivalente al `case`.
- Si può usare per descrivere **logica combinatoria**, per esempio la **tabella di verità** di una funzione booleana, **solo se le espressioni coprono tutti i casi possibili**. Altrimenti si descrive una **memoria**: nei casi non coperti l'uscita non viene assegnata, e quindi conserva il valore precedente.
- I bit di un vettore possono valere anche **x** o **z**, quindi le espressioni dovrebbero coprire anche questi valori.
- **Il ramo `else` garantisce che tutti i casi siano considerati.**

L'esempio della slide è una **porta NAND** con ingressi A, B e uscita C. In Verilog:
```verilog
always @ (A or B)
  if (A & B) C <= 1'b0;
  else       C <= 1'b1;     // l'else copre tutti gli altri casi, compresi x e z
```
Senza l'`else`, quando A & B è falso C non verrebbe assegnata: C ricorderebbe il valore precedente, e il circuito avrebbe memoria.

![[lez007c-verilog-p4-if-else-comb.png]]
*p.4: if-else e logica combinatoria, con la NAND.*

---

### 3. Il modello del registro · [[Lez007_Verilog03.pdf#page=5|p. 5]]

Un registro si descrive **sempre** con questa sintassi. `arst` è il reset **asincrono**, `rst` il reset **sincrono**:
```verilog
module myModule (D, clk, Q, rst, arst);
input [7:0] D;
output reg [7:0] Q;
input clk, rst, arst;
always @ (posedge clk or posedge arst)
begin
  if (arst)
    Q <= 8'd0;
  else if (rst)
    Q <= 8'd0;
  else
    Q <= D;
end
endmodule
```
Le regole:
- **il reset sincrono non è nella lista degli eventi**: deve agire solo sul fronte del clock, quindi non deve far partire la procedura da solo;
- **`arst` si valuta per primo**: ha la **priorità massima**, così il registro resta resettato anche se arriva un fronte di clock;
- se la prima condizione `if (arst)` è falsa, la procedura **è partita per il fronte del clock**: si può controllare il reset sincrono;
- si usa l'**assegnamento non bloccante** per evitare le race.

![[lez007c-verilog-p5-registro-reset.png]]
*p.5: il modello del registro.*

---

### 4. Il case · [[Lez007_Verilog03.pdf#page=6|p. 6]]–[[Lez007_Verilog03.pdf#page=9|9]]

Il `case` è una **decisione a più vie**: verifica se un'espressione coincide con una fra più espressioni, e sceglie il ramo corrispondente.
```
case (<case expression>)
  <value list 1> :
    <statement or sequential block>
  <value list 2> :
    <statement or sequential block>
  default
    <statement or sequential block>
endcase
```
- **`endcase`** chiude il costrutto (p.6).
- I blocchi sono **rami di esecuzione mutuamente esclusivi**: se ne esegue **uno solo** (p.6).
- Una **value list** è una lista di espressioni separate da virgole, per esempio `8'd0, 8'd1 :`. Le espressioni della lista sono **in OR**: il ramo si esegue se **almeno un** valore coincide con la case expression (p.7).
- Le value list si controllano **nell'ordine in cui sono scritte**: la **prima** che coincide decide l'unico blocco eseguito (p.8).
- Quando si descrive un circuito si usano nelle value list **espressioni semplici**, di solito **costanti** (p.8).
- La case expression e le value list possono contenere bit **x** o **z**. Il case si può quindi usare per **controllare** se un segnale ha bit sconosciuti (x) o flottanti (z) (p.9).
- Il **`default`** è **opzionale**, e si esegue quando nessuna value list coincide (p.9).

✍️ Appunto di p.7 sul default: «assicura che non ci siano memorie nel circuito sintetizzato».

![[lez007c-verilog-p7-case-default.png]]
*p.7: il case, con l'appunto a mano sul default.*

---

### 5. Il decoder · [[Lez007_Verilog03.pdf#page=10|p. 10]]

La parola `ctrl` a **4 bit** va decodificata su un bus `mybus` di **8 fili**: il filo corrispondente al valore di ctrl va forzato a **1**, gli altri a **0**.
```verilog
module myDecoder (ctrl, mybus);
input [3:0] ctrl;
output reg [7:0] mybus;
always @ (ctrl)
begin
  case (ctrl)
    4'd0:    mybus <= 8'b0000_0001;
    4'd1:    mybus <= 8'b0000_0010;
    4'd2:    mybus <= 8'b0000_0100;
    4'd3:    mybus <= 8'b0000_1000;
    4'd4:    mybus <= 8'b0001_0000;
    4'd5:    mybus <= 8'b0010_0000;
    4'd6:    mybus <= 8'b0100_0000;
    default  mybus <= 8'b1000_0000;
  endcase
end
endmodule
```
- Il decoder si potrebbe descrivere anche con l'**operatore condizionale** (`?:`) dentro un continuous assign, ma il `case` è **più chiaro**.
- Grazie al **default**, la procedura descrive un **blocco combinatorio**: l'uscita `mybus` è **definita per ogni possibile ingresso**. Il default copre i valori di ctrl da 7 a 15, che danno tutti 1000_0000.
- **Non si usa memoria.**
- **Lo stesso codice si può usare per una ROM**: a ogni indirizzo (ctrl) corrisponde un contenuto fisso (mybus).

✍️ Appunti di p.10: «utilizzato per la memoria», «non è una memoria». Cioè: il codice descrive una ROM, ma il circuito non ha elementi di memoria, perché è combinatorio.

![[lez007c-verilog-p10-decoder.png]]
*p.10: il decoder.*

---

### 6. Case e logica combinatoria · [[Lez007_Verilog03.pdf#page=11|p. 11]]–[[Lez007_Verilog03.pdf#page=12|12]]

#### Un case che NON è combinatorio · [[Lez007_Verilog03.pdf#page=11|p. 11]]
```verilog
module myCircuit (A, Y);
input A;
output [1:0] reg Y;
always @ (A)
begin
  case (A)
    1'b0:    Y[0] <= 1'b1;
    default  Y[1] <= 1'b1;
  endcase
end
endmodule
```
- Quando A vale 0, l'LSB di Y va a 1. Quando A vale 1, l'MSB di Y va a 1.
- Secondo la case expression, l'**ingresso** è A.
- I segnali modificati dal case sono Y[1] e Y[0]: sono le **uscite** del circuito.
- Il primo ramo non definisce Y[1], il secondo non definisce Y[0]. **In quel ramo Y[1] conserva il valore precedente: il circuito ha memoria.**

Esempio: con A = 0, 1, 0 si ottiene Y = x1, poi 11, poi ancora 11. Una volta a 1, nessuno dei due bit torna mai a 0.

> ⚠️ La slide dichiara `output [1:0] reg Y;`: la sintassi corretta è `output reg [1:0] Y;`.

![[figura-verilog3-case-memoria.svg]]
*🧩 La sequenza A = 0, 1, 0: Y resta 11.*

#### Quando il case è combinatorio · [[Lez007_Verilog03.pdf#page=12|p. 12]]
In generale il case descrive un circuito **combinatorio** quando:
1. la case expression contiene **tutti gli ingressi** del circuito;
2. la case expression **non usa posedge né negedge**;
3. i segnali modificati dal case sono le **uscite** del circuito;
4. il valore di **tutte le uscite** è definito **per ogni possibile valore** della case expression.

Il significato delle quattro regole:
- un circuito combinatorio calcola le uscite **solo dagli ingressi attuali**, in ogni istante;
- con un fronte (regola 2) l'uscita cambierebbe solo sul fronte, e fra un fronte e l'altro ricorderebbe il valore: sarebbe un registro;
- se un segnale scritto dal case fosse anche letto dal case (regola 3), il suo nuovo valore dipenderebbe da quello vecchio: sarebbe una memoria;
- se in qualche caso un'uscita non fosse assegnata (regola 4), conserverebbe il valore precedente, come nel circuito di p.11.

![[lez007c-verilog-p12-case-comb-regole.png]]
*p.12: le quattro condizioni.*

---

### 7. Il case nel testbench e il priority encoder · [[Lez007_Verilog03.pdf#page=13|p. 13]]–[[Lez007_Verilog03.pdf#page=16|16]]

#### Controllare un segnale nel testbench · [[Lez007_Verilog03.pdf#page=13|p. 13]]
Nel testbench il case serve a **controllare lo stato** di un segnale:
```verilog
module myTB ();
reg myInput;
wire generatedSignal;
myCircuit myLabel (.i(myInput), .o(generatedSignal));
initial
begin
  /*
  Some code to provide values for myInput
  */
  case (generatedSignal)
    1'bx:    $display("signal is unknown");
    1'bz:    $display("signal is floating");
    default  $display("signal is %b", generatedSignal);
  endcase
end
endmodule
```
- Il modulo `myCircuit` calcola `generatedSignal` in funzione di `myInput`; `i` e `o` sono le sue porte di ingresso e uscita.
- Il testbench verifica lo stato di `generatedSignal`: sconosciuto (x), flottante (z) oppure un valore valido.

#### Il priority encoder · [[Lez007_Verilog03.pdf#page=14|p. 14]]
**La case expression può essere una costante.**
```verilog
module priEncoder (ctrl, mybus);
output reg [1:0] ctrl;
input [2:0] mybus;
always @ (mybus)
begin
  case (1'b1)
    mybus[0]:  ctrl <= 2'b00;
    mybus[1]:  ctrl <= 2'b01;
    mybus[2]:  ctrl <= 2'b10;
    default
      $display("error detected");
  endcase
end
endmodule
```
- È un **priority encoder**: dice qual è il primo bit a 1 del bus.
- **Almeno un bit del bus deve essere alto.**
- Il valore 1'b1 si confronta con **ogni bit del bus** nell'ordine (la **priorità**) dato dalle value list: mybus[0] ha la priorità più alta.

| mybus | Primo bit a 1 | ctrl |
|---|---|---|
| xx1 | mybus[0] | 00 |
| x10 | mybus[1] | 01 |
| 100 | mybus[2] | 10 |
| 000 | nessuno | default: «error detected» |

Con mybus = 000 il default stampa un messaggio ma **non assegna ctrl**: per la regola 4 di p.12, in un circuito sintetizzato questo descriverebbe una memoria.

#### casez e casex · [[Lez007_Verilog03.pdf#page=15|p. 15]]–[[Lez007_Verilog03.pdf#page=16|16]]
- I **do-not-care** sono bit dell'ingresso che **non servono** a calcolare l'uscita.
- Nel priority encoder, quando l'LSB di mybus vale 1 l'uscita non dipende dagli altri bit: **mybus[2] e mybus[1] sono do-not-care**.
- Verilog gestisce i do-not-care con i costrutti **`casez`** e **`casex`**, che hanno la **stessa sintassi** del case:
  - **`casez`** considera **do-not-care** ogni bit **z**, nella case expression e nelle value list;
  - **`casex`** considera **do-not-care** ogni bit **z o x**;
  - nelle value list si può usare il simbolo **`?`** al posto di z.

Il priority encoder con casez (p.16):
```verilog
module priEncoder (ctrl, mybus);
output reg [1:0] ctrl;
input [2:0] mybus;
always @ (mybus)
begin
  casez (mybus)
    3'b??1:  ctrl <= 2'b00;
    3'b?10:  ctrl <= 2'b01;
    3'b100:  ctrl <= 2'b10;
    default
      $display("error detected");
  endcase
end
endmodule
```
- `3'b??1`: basta che l'LSB sia 1, gli altri bit non contano;
- `3'b?10`: mybus[1] = 1 e mybus[0] = 0, il bit 2 non conta;
- `3'b100`: solo il bit 2 è a 1.

![[figura-verilog3-decoder-encoder.svg]]
*🧩 Le tabelle complete del decoder e del priority encoder.*

---

### 8. I cicli · [[Lez007_Verilog03.pdf#page=17|p. 17]]

Verilog ha **4 tipi di ciclo**:

| Sintassi | Comportamento |
|---|---|
| `forever <sequential block>` | esegue l'istruzione o il blocco **di continuo** |
| `repeat (expression) <sequential block>` | esegue il blocco un **numero fisso** di volte. Se l'espressione vale x o z, vale **zero** |
| `while (expression) <sequential block>` | esegue il blocco **finché** l'espressione diventa falsa |
| `for (<init assign>; expression; <loop assign>) <sequential block>` | esegue il blocco in 3 passi: 1) esegue l'assegnamento iniziale; 2) se l'espressione è vera esegue il blocco, altrimenti esce; 3) esegue l'assegnamento di ciclo e torna al passo 2 |

![[lez007c-verilog-p17-cicli.png]]
*p.17: i quattro cicli.*

---

### 9. Task e funzioni · [[Lez007_Verilog03.pdf#page=18|p. 18]]–[[Lez007_Verilog03.pdf#page=28|28]]

#### Che cosa sono · [[Lez007_Verilog03.pdf#page=18|p. 18]]
- Task e funzioni permettono di **eseguire procedure comuni** da più punti di una descrizione.
- Permettono anche di **spezzare** procedure lunghe in parti più piccole, più facili da leggere e da correggere.
- Come in un linguaggio di programmazione, hanno **argomenti d'ingresso e d'uscita**.

Le regole che distinguono task e funzioni:

| | Funzione | Task |
|---|---|---|
| Tempo | si esegue in **una sola unità** di tempo di simulazione | può contenere **istruzioni di controllo del tempo** (`#`, `@`) |
| Chiamate | **non può** attivare un task | può attivare altri task e funzioni |
| Argomenti | **almeno un input**; **nessun output né inout** | zero o più argomenti, di **qualunque** tipo |
| Ritorno | restituisce **un solo valore**: si usa come operando nelle espressioni | **non** restituisce valori |

#### Dichiarare un task · [[Lez007_Verilog03.pdf#page=19|p. 19]]
Due forme:
```
task [ automatic ] <task name> (<port list>);
  <declaration>
  <statement or sequential block>
endtask

task [ automatic ] <task name>;
  <port list>
  <declaration>
  <statement or sequential block>
endtask
```
- `automatic` è una parola chiave **opzionale** (spiegata a p.25).
- La lista delle porte si può mettere **fra parentesi** oppure **nel corpo** del task.
- Ogni porta è **input**, **output** o **inout**.
- La sezione di **dichiarazione** serve per variabili locali, parametri, ecc.
- Il blocco sequenziale è racchiuso fra `begin` ed `end`.

#### Esempio · [[Lez007_Verilog03.pdf#page=20|p. 20]]
Lo stesso task nelle due forme:
```verilog
task my_task;                   // porte nel corpo
  input a, b;
  inout c;
  output d, e;
  begin
    d = a ^ c;
    e = b & c;
    c = (a) ? 1'b1 : 1'b0;
  end
endtask

task my_task (input a, b, inout c, output d, e);    // porte fra parentesi
  begin
    d = a ^ c;
    e = b & c;
    c = (a) ? 1'b1 : 1'b0;
  end
endtask
```
- Dentro il task gli **input** si possono solo **leggere**, gli **output** solo **scrivere**.
- Gli input vengono **letti all'inizio** dell'esecuzione.
- Gli output vengono **scritti alla fine** dell'esecuzione: per questo sono sicuri **solo gli assegnamenti bloccanti**.

#### Usare un task · [[Lez007_Verilog03.pdf#page=21|p. 21]]–[[Lez007_Verilog03.pdf#page=24|24]]
```verilog
`timescale 1ns/1ps
module myTB();
  task my_task (input a, b, inout c, output d, e);
    begin
      d = a ^ c;
      e = b & c;
      c = (a) ? 1'b1 : 1'b0;
    end
  endtask
  reg myA, myB, myC;
  reg myD, myE;
  initial
  begin
    myA = 1'b1;
    myB = 1'b0;
    myC = 1'b1;
    $display("A: %b, B: %b, C: %b, D: %b, E: %b", myA, myB, myC, myD, myE);
    my_task (myA, myB, myC, myD, myE);
    $display("A: %b, B: %b, C: %b, D: %b, E: %b", myA, myB, myC, myD, myE);
    #10;
    myA = 1'b0;
    my_task (myA, myB, myC, myD, myE);
    $display("A: %b, B: %b, C: %b, D: %b, E: %b", myA, myB, myC, myD, myE);
  end
endmodule
```
- Il task è **dichiarato nel modulo** e **attivato dentro una procedura** (p.22).
- Gli argomenti si passano **nello stesso ordine** della dichiarazione del task (p.23).

Risultato della simulazione (p.24):
```
A: 1, B: 0, C: 1, D: x, E: x
A: 1, B: 0, C: 1, D: 0, E: 0
A: 0, B: 0, C: 0, D: 1, E: 0
```
Riga per riga:
1. Prima della chiamata myD e myE non sono mai stati assegnati: valgono x.
2. Prima chiamata, con a = 1, b = 0, c = 1: d = 1 ^ 1 = 0, e = 0 & 1 = 0, c = 1 (perché a = 1).
3. Seconda chiamata, con a = 0, b = 0, c = 1: d = 0 ^ 1 = **1** (c è letto all'inizio, quando vale ancora 1), e = 0 & 1 = 0, c = 0 (perché a = 0).

![[lez007c-verilog-p24-task-risultato.png]]
*p.24: il risultato della simulazione.*

#### Task statici e automatic · [[Lez007_Verilog03.pdf#page=25|p. 25]]
- I task sono **statici**: tutti gli elementi dichiarati sono allocati **una volta sola**, e sono **condivisi** fra tutte le esecuzioni del task che girano contemporaneamente.
- La parola chiave **`automatic`** dichiara un task **rientrante**: gli elementi dichiarati sono allocati **dinamicamente** per ogni esecuzione concorrente.

#### Dichiarare una funzione · [[Lez007_Verilog03.pdf#page=26|p. 26]]–[[Lez007_Verilog03.pdf#page=27|27]]
Due forme, come per i task:
```
function [ automatic ] <f-declaration> (<input list>);
  <declaration>
  <statement or sequential block>
endfunction

function [ automatic ] <f-declaration>;
  <input list>
  <declaration>
  <statement or sequential block>
endfunction
```
- `automatic` ha lo stesso significato che nei task.
- La lista degli ingressi si può mettere nel corpo.
- Ogni porta può essere **SOLO un input**.
- La sezione di dichiarazione serve per le variabili locali.
- Il blocco sequenziale è racchiuso fra `begin` ed `end`.
- **`<f-declaration>` dichiara implicitamente l'uscita** della funzione, e segue la sintassi della dichiarazione di una variabile (p.27). Il valore si restituisce **assegnandolo al nome della funzione**.

#### Esempi di funzioni · [[Lez007_Verilog03.pdf#page=28|p. 28]]
```verilog
function [7:0] getbyte (input [15:0] address);
begin
  /* code to extract byte from memory */
  getbyte = result_expression;
end
endfunction

function automatic integer factorial;
input [31:0] operand;
integer i;
if (operand >= 2)
  factorial = factorial (operand - 1) * operand;
else
  factorial = 1;
endfunction
```
- `getbyte` restituisce un valore a 8 bit, dichiarato da `[7:0]`.
- `factorial` restituisce un `integer` ed è **ricorsiva**: chiama sé stessa. Per esempio factorial(4) = factorial(3)·4 = … = 24. Deve essere **automatic**: le chiamate annidate sono attive tutte insieme, e ognuna ha bisogno del **suo** `operand`.

---

### 10. fork-join e blocchi · [[Lez007_Verilog03.pdf#page=29|p. 29]]–[[Lez007_Verilog03.pdf#page=34|34]]

#### fork-join · [[Lez007_Verilog03.pdf#page=29|p. 29]]
```
fork
  <variables and parameters declaration>
  <parallel block>
join
```
- Un **blocco parallelo** è simile a un blocco sequenziale, ma **tutte le istruzioni si eseguono in modo concorrente**.
- Ogni istruzione **inizia allo stesso tempo** di simulazione.
- Se si avviano più **task** insieme, hanno tutti lo stesso tempo di partenza.
- Le istruzioni dopo **`join`** restano **ferme** finché tutte le istruzioni del blocco parallelo non sono state eseguite.

Per confronto: in `begin #5 a = 1; #10 b = 1; end` b cambia a 15; in `fork #5 a = 1; #10 b = 1; join` b cambia a 10, perché i due ritardi partono insieme.

![[animazione-fork-join-vs-begin-end.svg]]
*🧩 Animazione: il cursore rosso è il tempo di simulazione.*
- *In `begin…end` il `#10` parte solo quando finisce il `#5`, quindi b = 1 a 15 ns.*
- *In `fork…join` i due ritardi partono entrambi a 0 ns: a = 1 a 5 ns, b = 1 a 10 ns.*
- *Il `join` lascia proseguire solo a 10 ns, quando è finito il ramo più lento.*

#### Esempio · [[Lez007_Verilog03.pdf#page=30|p. 30]]–[[Lez007_Verilog03.pdf#page=31|31]]
```verilog
`timescale 1ns/1ps
module forkTest();
  task automatic delay_childs;
    input integer myNum;
    input time myDel;
    begin
      #myDel;
      $display("%fns: terminated child # %d\n", $realtime(), myNum);
    end
  endtask
  initial
    begin
      fork
        delay_childs(.myNum(1), .myDel(2));
        delay_childs(.myNum(2), .myDel(1));
      join
      $display("%fns: exit from fork\n", $realtime());
    end
endmodule
```
- Le 2 istanze di `delay_childs` **partono allo stesso tempo**.
- Il task è **automatic**, altrimenti le due istanze vedrebbero gli **stessi** valori d'ingresso: con un task statico, la seconda chiamata sovrascriverebbe myNum e myDel della prima.
- La prima istanza dura **2 ns**, la seconda **1 ns**.

Risultato (p.31):
```
1.000000ns: terminated child # 2
2.000000ns: terminated child # 1
2.000000ns: exit from fork
```
Il figlio 2 finisce per primo; il `join` aspetta il più lento, quindi l'uscita dal fork è a 2 ns.

![[lez007c-verilog-p31-fork-join-risultato.png]]
*p.31: il risultato.*

#### Blocchi con nome · [[Lez007_Verilog03.pdf#page=32|p. 32]]
- Blocchi sequenziali e paralleli sono **molto simili**, ed entrambi possono avere un **nome**.
- Il nome permette di avere **variabili locali**, parametri, ecc.
- Un blocco con nome può essere l'**argomento** di alcuni task e funzioni.
- Il nome si aggiunge scrivendo **`: nome`** dopo `begin` (blocco sequenziale) o dopo `fork` (blocco parallelo).

#### disable · [[Lez007_Verilog03.pdf#page=33|p. 33]]
Il comando **`disable`** ferma l'esecuzione di un **blocco con nome**:
```verilog
begin : block_name
  rega = regb;
  disable block_name;
  regc = rega;     // questa istruzione non viene mai eseguita
end
```
Si può usare anche per fermare un **task**, come un «return»:
```verilog
task proc_a;
begin
  // some code
  if (a == 0)
    disable proc_a;   // esce se la condizione è vera
end
endtask
```

#### Blocchi annidati · [[Lez007_Verilog03.pdf#page=34|p. 34]]
Blocchi sequenziali e paralleli si possono **annidare in qualunque ordine**.
```verilog
`timescale 1ns/1ps
module nestedBlocks();
  reg clk = 1'b0;
  initial
    begin
      fork
        @(negedge clk)
          begin
            $display("%fns: negedge clk triggered\n", $realtime());
          end
        @(posedge clk)
          begin
            $display("%fns: posedge clk triggered\n", $realtime());
          end
      join
      $display("%fns: exit from fork\n", $realtime());
    end

  initial
    begin
      #10;
      clk = 1'b1;
      #10;
      clk = 1'b0;
    end
endmodule
```
- Un **blocco parallelo** è annidato nel blocco sequenziale del primo `initial`.
- **Due blocchi sequenziali** sono annidati nel blocco parallelo, ed eseguiti in modo concorrente: uno aspetta il fronte di discesa, l'altro quello di salita.
- Il secondo `initial` porta clk a 1 a 10 ns e a 0 a 20 ns.

Risultato:
```
10.000000ns: posedge clk triggered
20.000000ns: negedge clk triggered
20.000000ns: exit from fork
```

![[figura-verilog3-fork-join.svg]]
*🧩 I rami dei due esempi nel tempo.*

---

### 11. Funzioni di sistema · [[Lez007_Verilog03.pdf#page=35|p. 35]]–[[Lez007_Verilog03.pdf#page=41|41]]

#### Tempo di simulazione · [[Lez007_Verilog03.pdf#page=35|p. 35]]

| Funzione | Cosa restituisce |
|---|---|
| `$time` | un intero a **64 bit**, scalato all'unità di `` `timescale `` del modulo che la chiama |
| `$stime` | un intero **unsigned a 32 bit**, scalato allo stesso modo. Se il tempo non sta in 32 bit, restituisce i 32 bit bassi |
| `$realtime` | un numero **reale**, scalato come `$time` |

Come ogni funzione, si possono usare come **operandi** in un'espressione.

#### Conversioni · [[Lez007_Verilog03.pdf#page=36|p. 36]]

| Funzione | Cosa fa |
|---|---|
| `$rtoi(real_val)` | da reale a intero, **troncando**: 123.45 diventa 123 |
| `$itor(int_val)` | da intero a reale: 123 diventa 123.0 |
| `$realtobits(real_val)` | da reale alla sua rappresentazione a **64 bit** secondo lo standard **IEEE 754**; serve a passare valori reali attraverso le porte dei moduli |
| `$bitstoreal(bit_val)` | l'inverso: dai 64 bit al reale |
| `$signed(expression)` | lo stesso valore, con la stessa dimensione, **con segno** |
| `$unsigned(expression)` | lo stesso valore, con la stessa dimensione, **senza segno** |

#### Controllo della simulazione · [[Lez007_Verilog03.pdf#page=37|p. 37]]

| Task | Cosa fa |
|---|---|
| `$finish(int_val)` | fa **uscire** il simulatore e restituisce il controllo al sistema operativo. L'argomento sceglie i messaggi: **0** niente; **1** tempo di simulazione e posizione; **2** come 1, più memoria e tempo di CPU usati |
| `$stop(int_val)` | **sospende** la simulazione; l'argomento ha lo stesso significato. Nei simulatori interattivi permette di dare comandi propri del simulatore sullo stato corrente |

#### Numeri casuali · [[Lez007_Verilog03.pdf#page=38|p. 38]]–[[Lez007_Verilog03.pdf#page=40|40]]
Verilog ha dei generatori di numeri **pseudo-casuali**, che restituiscono **interi**. Nei testbench servono a generare ingressi di prova senza scriverli a mano. Sono «pseudo» perché la sequenza è calcolata da un algoritmo a partire da un valore iniziale, il **seed**: non è davvero casuale, ed è proprio questo che la rende ripetibile.

##### $random · [[Lez007_Verilog03.pdf#page=38|p. 38]]
```verilog
integer seed, x;
seed = 5;              // il seed deve essere una variabile
x = $random(seed);     // un nuovo numero casuale; seed viene aggiornato
x = $random;           // senza argomento: il simulatore usa un seed interno
```
- **Il risultato** è un intero **con segno a 32 bit**. I valori sono **uniformi** su tutto l'intervallo degli interi a 32 bit, da LONG_MIN (il minimo, negativo) a LONG_MAX (il massimo, positivo). La slide scrive per refuso «LOG_MIN».
- **Il seed** è un argomento **inout** e **opzionale**:
  - la funzione lo **legge** per calcolare il numero, e poi ci **scrive** il seed nuovo. Così la chiamata successiva dà un numero diverso;
  - proprio perché ci deve scrivere, il seed deve essere una **variabile**: un `integer`, un `reg` o un `time`. **Non può essere una costante**: `$random(5)` dà errore.

##### Quanti bit restano: la dimensione della variabile
Il risultato di `$random` è a 32 bit, ma quando lo si assegna a una variabile **prende la dimensione di quella variabile**. Se la variabile è più stretta, si tengono solo i **bit meno significativi** e gli altri si perdono:

```verilog
reg        [3:0] r4;      // 4 bit senza segno
reg signed [3:0] s4;      // 4 bit con segno
reg              b1;      // 1 bit

r4 = $random(seed);       // 4 bit bassi: un valore da 0 a 15
s4 = $random(seed);       // 4 bit bassi letti in complemento a 2: da -8 a 7
b1 = $random(seed);       // solo il bit 0: 0 oppure 1
```

È il modo più semplice per avere un numero casuale **su un numero di bit preciso**: per esempio un ingresso casuale per un circuito a 8 bit si genera con `reg [7:0] din; din = $random(seed);`. I bit bassi sono uniformi come il numero intero, quindi anche il valore troncato è uniforme.

##### Cambiare l'intervallo con % e {} · [[Lez007_Verilog03.pdf#page=39|p. 39]]
Spesso serve un numero in un intervallo preciso, per esempio da 0 a 5. Si usano l'operatore **modulo** `%` e la **concatenazione** `{}`:

| Espressione | Intervallo (b > 0) | Perché |
|---|---|---|
| `$random % b` | da **−(b−1)** a **b−1** | `$random` è con segno, e in Verilog il resto di `%` ha il **segno del primo operando**: se il numero casuale è negativo, anche il resto lo è |
| `{$random} % b` | da **0** a **b−1** | il risultato di una concatenazione è sempre **unsigned**: le graffe trasformano il numero in un positivo a 32 bit, e il resto non può più essere negativo |

Esempio con b = 6:
```verilog
x = $random(seed) % 6;      // un valore da -5 a 5
x = {$random(seed)} % 6;    // un valore da 0 a 5, come un dado da 0 a 5
```
Per un intervallo che non parte da 0 basta sommare: `1 + {$random(seed)} % 6` dà un valore da 1 a 6.

##### Le altre distribuzioni · [[Lez007_Verilog03.pdf#page=40|p. 40]]
`$random` dà valori **uniformi**. Per avere valori con altre distribuzioni di probabilità ci sono queste funzioni:

| Funzione | Distribuzione |
|---|---|
| `$dist_uniform(seed, start, end)` | uniforme fra start ed end |
| `$dist_normal(seed, mean, standard_deviation)` | normale (gaussiana) con media e deviazione standard date |
| `$dist_exponential(seed, mean)` | esponenziale con la media data |
| `$dist_poisson(seed, mean)` | di Poisson con la media data |
| `$dist_chi_square(seed, degree_of_freedom)` | chi-quadro con i gradi di libertà dati |
| `$dist_t(seed, degree_of_freedom)` | t di Student con i gradi di libertà dati |
| `$dist_erlang(seed, k_stage, mean)` | di Erlang con k_stage stadi e la media data |

- **Tutti gli argomenti sono interi**, e anche il risultato è un intero.
- mean, degree_of_freedom e k_stage devono essere **maggiori di 0**.
- Il seed funziona come in `$random`: è una variabile, e viene aggiornato a ogni chiamata.

##### Ripetibilità · [[Lez007_Verilog03.pdf#page=40|p. 40]]
Queste funzioni restituiscono **sempre lo stesso valore a parità di seed**. Se si rilancia la simulazione con lo stesso seed iniziale, si ottiene **la stessa sequenza** di numeri.

È una scelta voluta: se un test casuale trova un errore, rilanciando la simulazione l'errore si ripresenta identico, e lo si può cercare. Per provare sequenze diverse basta cambiare il seed iniziale.
```verilog
seed = 10;  a = $random(seed);  b = $random(seed);   // una certa coppia di valori
seed = 10;  c = $random(seed);  d = $random(seed);   // c = a e d = b: stessa sequenza
seed = 11;  e = $random(seed);                       // seed diverso: sequenza diversa
```

#### Funzioni matematiche · [[Lez007_Verilog03.pdf#page=41|p. 41]]

| Funzione | Note |
|---|---|
| `$clog2(x)` | ingresso intero o vettore, uscita intera: **⌈log₂ x⌉** (per esempio i bit d'indirizzo di una memoria) |
| `$ln(x)`, `$log10(x)`, `$exp(x)`, `$sqrt(x)` | ingresso e uscita reali |
| `$pow(x,y)` | $x^y$, reali |
| `$floor(x)`, `$ceil(x)` | reali |
| `$sin`, `$cos`, `$tan`, `$asin`, `$acos`, `$atan` | reali |
| `$atan2(x,y)` | arcotangente di x/y, reali |
| `$hypot(x,y)` | $\sqrt{x^2 + y^2}$, reali |
| `$sinh`, `$cosh`, `$tanh`, `$asinh`, `$acosh`, `$atanh` | reali |

---

### 12. Lavorare con i file · [[Lez007_Verilog03.pdf#page=42|p. 42]]–[[Lez007_Verilog03.pdf#page=61|61]]

#### Descrittori e tabella multicanale · [[Lez007_Verilog03.pdf#page=42|p. 42]]–[[Lez007_Verilog03.pdf#page=43|43]]
- **`$fopen`** apre un file, **`$fclose`** lo chiude.
- Quando si apre un file si dichiara il tipo di operazioni: **lettura**, **scrittura** o **aggiornamento** (lettura e scrittura).
- All'apertura si crea un **descrittore**, unico per ogni file aperto.
- Per ogni descrittore si memorizza una **posizione**: il byte del file dove avverrà la prossima lettura o scrittura.
- Verilog tiene una **tabella di 32 elementi** con le informazioni dei file aperti **in scrittura**. La tabella permette operazioni **multicanale**: scrivere su più file con una sola operazione.
- **STDOUT** è sempre aperto e occupa la **prima posizione** della tabella.
- La posizione di un file nella tabella si chiama **multichannel descriptor**.

Per operare su un file serve il suo **file descriptor** o il suo **multichannel descriptor**:
- **file descriptor (fd):** un valore a **32 bit**. Ci sono 3 file predefiniti, già aperti: **STDIN, STDOUT, STDERR**, con fd 32'h8000_0000, 32'h8000_0001 e 32'h8000_0002;
- **multichannel descriptor (mcd):** una variabile a **32 bit**. Ogni bit corrisponde a un file della tabella multicanale, e l'**LSB** corrisponde a **STDOUT**. Quando un bit vale 1, il file corrispondente viene usato nell'operazione.

> ⚠️ La slide dice che l'MSB dell'fd vale sempre 0, ma gli fd predefiniti che elenca hanno l'MSB a 1 (32'h8000_…). Nello standard Verilog l'MSB dell'fd vale 1, ed è proprio ciò che distingue un fd da un mcd.

![[lez007c-verilog-p43-descrittori.png]]
*p.43: fd e mcd.*

#### Aprire un file · [[Lez007_Verilog03.pdf#page=44|p. 44]]–[[Lez007_Verilog03.pdf#page=45|45]]
```verilog
my_fd = $fopen("filename", type);
```
- `$fopen` restituisce l'fd, da salvare in una variabile a 32 bit.
- `"filename"` è una stringa, o un reg che contiene la stringa, con il nome del file.
- `type` è una stringa, o un reg, che dice come aprire il file:

| type | Significato |
|---|---|
| `"r"` | apre in **lettura** |
| `"w"` | **tronca** a lunghezza zero, o crea, in **scrittura** |
| `"a"` | **append**: apre in scrittura alla fine del file, o lo crea |
| `"r+"` | **aggiornamento** (lettura e scrittura) |
| `"w+"` | tronca o crea, in aggiornamento |
| `"a+"` | append: apre o crea in aggiornamento, alla fine del file |

- **Se il file non si può aprire, `$fopen` restituisce 0.**
- **Se `type` non è indicato, `$fopen` restituisce il multichannel descriptor:**
```verilog
my_mcd = $fopen("filename");
```
  - my_mcd deve essere una variabile a 32 bit;
  - ha **un solo bit a 1**, che indica la posizione del file nella tabella multicanale;
  - il file è aperto **in scrittura**.

#### Chiudere un file e fine del file · [[Lez007_Verilog03.pdf#page=46|p. 46]]
- **`$fclose`** chiude il file indicato da un fd, oppure **tutti** i file indicati da un mcd:
```verilog
$fclose(my_fd);
$fclose(my_mcd);
```
- **`$feof(my_fd)`** dice se il file è arrivato alla **fine**: la posizione è uguale al numero di byte del file.

```verilog
module tb;
  integer fd;          // per l'fd serve un integer o un reg a 32 bit
  initial
    begin
      fd = $fopen("myFile.txt", "r");
      while (! $feof(fd))
        // read something from file
      $fclose(fd);     // $fclose si applica all'fd
    end
endmodule
```

#### Scrivere su file · [[Lez007_Verilog03.pdf#page=47|p. 47]]–[[Lez007_Verilog03.pdf#page=49|49]]
- **`$fdisplay`, `$fwrite`, `$fstrobe`, `$fmonitor`** funzionano come `$display`, `$write`, `$strobe`, `$monitor`, ma il **primo argomento** è il file descriptor o il multichannel descriptor:
```verilog
$fdisplay(my_fd, "this string will be written");
```
- Con i multichannel descriptor si costruiscono procedure di monitoraggio complesse, che **registrano i risultati della simulazione su più file insieme**.

**Esempio multicanale (p.48):**
```verilog
`timescale 1ns/1ps
module fileWrite();
integer f1, f2, both, withterminal;
initial
begin
  f1 = $fopen("file1.txt");
  if (f1 == 0)
  begin
    $display("can't open f1");
    $finish;
  end
  f2 = $fopen("file2.txt");
  if (f2 == 0)
  begin
    $display("can't open f2");
    $finish;
  end
  both = f1 | f2;
  withterminal = 1 | both;
  $fdisplay(both, "this will be written in the two files");
  $fdisplay(withterminal, "this will also be written in the terminal");
end
endmodule
```
- **f1 e f2** sono multichannel descriptor (`$fopen` senza type). Ognuno ha un solo bit a 1, diverso dall'altro.
- **both = f1 | f2** ha a 1 entrambi i bit: è un mcd che scrive **su tutti e due i file**.
- **withterminal = 1 | both** aggiunge il bit 0, cioè STDOUT: scrive sui due file **e sul terminale**.
- Prima di usare un mcd si controlla che l'apertura sia riuscita (valore diverso da 0).

![[lez007c-verilog-p48-multicanale.png]]
*p.48: l'esempio multicanale.*

**Stringhe formattate (p.49):** **`$swrite`** e **`$sformat`** creano stringhe complesse e le salvano in una variabile reg, che è il **primo argomento**.
- `$swrite` funziona come `$write`, ma scrive nel reg invece che sul terminale:
```verilog
$swrite(myString, "the value of a is %d", a);
```
- `$sformat` interpreta **sempre e solo il secondo argomento** come stringa di formato. Questo argomento può essere un **reg** che contiene il formato: così il formato stesso si può costruire assegnando un valore a un reg.

#### Leggere dati formattati: $fscanf · [[Lez007_Verilog03.pdf#page=50|p. 50]]–[[Lez007_Verilog03.pdf#page=53|53]]
```verilog
integer code;
code = $fscanf(fd, format, args);
```
- `fd` è il descrittore di un file aperto in **lettura** o **aggiornamento**;
- `args` è la lista delle **variabili** in cui mettere i valori letti;
- `code` è il **numero di elementi assegnati** con successo;
- `format` descrive com'è formattato il file: è una stringa, o un reg che contiene una stringa.

`$fscanf` legge il file **finché il file segue il formato**. Il formato contiene quattro tipi di elementi (p.51):
- **spazi bianchi:** spazi, tab (`\t`) e a capo (`\n`). **Uno** spazio bianco nel formato corrisponde a **uno o più** spazi bianchi consecutivi nel file;
- **caratteri speciali:** `\\` (il carattere \), `\"` (il carattere "), `%%` (il carattere %);
- **testo normale:** stringhe che non sono spazi, caratteri speciali né specificatori. Va trovato **uguale** nel file;
- **specificatori di conversione:** iniziano con `%` e indicano la parte del file da usare per aggiornare le variabili di args.

**Esempio (pp. 51–52):**
```verilog
code = $fscanf(fd, "searched value is %d", var1);
```
- Ci si aspetta che il file inizi con il testo «searched value is »,
- seguito da un numero in **decimale**, che va scritto in var1.
- Quando `$fscanf` arriva al carattere del file che corrisponde all'ultimo carattere del formato, esce, e la posizione dell'fd si aggiorna al **primo byte non letto**.

**La forma generale di uno specificatore (p.53):**
```
%*<decimal value><type>
```
- **`*`** (opzionale): il valore trovato nel file **non** va usato per aggiornare le variabili, cioè viene saltato;
- **`<decimal value>`** (opzionale): il **numero massimo di caratteri** del file che rappresentano il valore;
- **`<type>`**: il tipo di dato da leggere:
  - `b` binario, `o` ottale, `d` decimale, `h` o `x` esadecimale;
  - `f`, `e` o `g` virgola mobile;
  - `c` un carattere;
  - `s` una stringa senza spazi bianchi;
  - `u`: nella variabile si scrive il **percorso gerarchico** corrente, e non si legge niente dal file.

![[lez007c-verilog-p53-fscanf-specificatori.png]]
*p.53: gli specificatori.*

#### Esempio di $fscanf · [[Lez007_Verilog03.pdf#page=54|p. 54]]–[[Lez007_Verilog03.pdf#page=55|55]]
Si legge il file `formattedFile.txt`: **3 righe**, ognuna con **2 valori decimali** separati da spazi e terminata da un a capo.
```verilog
`timescale 1ns/1ps
module fscanf_tb();
  integer fd, nvals;
  reg [3:0] a, b;
  initial
    begin
      fd = $fopen("formattedFile.txt", "r");
      if (fd == 0)
        begin
          $display("can't open file");
          $finish;
        end
      while (! $feof(fd))
        begin
          nvals = $fscanf(fd, "%d %d\n", a, b);
          $display("read %d values, a: %b, b: %b", nvals, a, b);
        end
    end
endmodule
```
Il file contiene le righe «10 1», «0 15», «11 3». Risultato:
```
read 2 values, a: 1010, b: 0001
read 2 values, a: 0000, b: 1111
read 2 values, a: 1011, b: 0011
```
A ogni giro `$fscanf` legge due decimali e li assegna (nvals = 2); a e b sono stampati in binario su 4 bit: 10 = 1010, 1 = 0001, 15 = 1111, 11 = 1011, 3 = 0011.

![[lez007c-verilog-p55-fscanf-risultato.png]]
*p.55: il file e il risultato.*

#### Leggere da una stringa e altre letture · [[Lez007_Verilog03.pdf#page=56|p. 56]]–[[Lez007_Verilog03.pdf#page=57|57]]
- **`$sscanf`** legge dati formattati da una **stringa** invece che da un file:
```verilog
integer code;
code = $sscanf(str, format, args);
```
  Funziona **esattamente come `$fscanf`**, ma il primo argomento è una stringa.

  > ⚠️ La slide scrive «Similar to $sscanf…»: intende «come $fscanf».
- **`c = $fgetc(fd);`** legge **un byte** da un file di testo.
- **`code = $fgets(str, fd);`**
  - `str` è un reg;
  - legge caratteri dal file finché `str` è **pieno**, oppure si incontra un **a capo**, oppure si arriva alla **fine del file**;
  - `code` è il numero di byte letti, oppure 0 in caso di errore.
- **`code = $fread(myreg, fd);`** legge da un **file binario** e mette il contenuto in myreg; code è il numero di byte letti.

#### Esempio con commenti nel file · [[Lez007_Verilog03.pdf#page=58|p. 58]]–[[Lez007_Verilog03.pdf#page=59|59]]
Un file più complesso, letto con `$fgets` e `$sscanf`. Il file contiene due valori decimali per riga, ma **alcune righe sono commenti**: iniziano con `#` e non vanno lette.

Il file `myfile.txt`:
```
#this is a comment
1 10
4 5
#this is another comment
6 7
2 8
#this is a final comment
```
Il codice:
```verilog
`timescale 1ns/1ps
module fscanfTB2;
  integer myfd, nv, stop;
  reg [3:0] a, b;
  reg [1 : 8*50] myStr;          // stringa di 50 caratteri

  initial
    begin
      //open file
      myfd = $fopen("myfile.txt", "r");
      if (! myfd)
        $finish;

      //loop on the file
      while ( ! $feof(myfd) )
        begin
          stop = 0;
          //search for comments
          while (stop == 0)
            begin
              nv = $fgets(myStr, myfd);
              if ((myStr[1 : 8] != "#") || (nv == 0))
                stop = 1;
            end
          // the file is either finished or
          // the current line does not contain comments
          nv = $sscanf(myStr, "%d %d\n", a, b);
          if (nv > 0)
            $display("read %d values, a: %b, b: %b", nv, a, b);
        end

      $fclose(myfd);
      $finish;
    end
endmodule
```
Come funziona:
1. il ciclo esterno gira finché il file non è finito;
2. il ciclo interno legge **una riga alla volta** con `$fgets`, e si ferma quando trova una riga che **non inizia con `#`** (myStr[1:8] è il primo carattere) oppure quando non legge più niente (nv = 0);
3. a quel punto la riga è di dati, oppure il file è finito: `$sscanf` estrae i due numeri dalla stringa, e se ne ha letti si stampa.

Risultato:
```
read 2 values, a: 0001, b: 1010
read 2 values, a: 0100, b: 0101
read 2 values, a: 0110, b: 0111
read 2 values, a: 0010, b: 1000
```
Sono le quattro righe di dati (1 10, 4 5, 6 7, 2 8); le righe di commento sono state saltate.

![[lez007c-verilog-p58-fgets-sscanf.png]]
*p.58: il codice e il file.*

#### Spostarsi nel file · [[Lez007_Verilog03.pdf#page=60|p. 60]]
Si può scegliere la **posizione** del file in cui avverrà la prossima lettura o scrittura. A seconda del simulatore, può essere necessario che il file sia aperto **in aggiornamento**.
- **`myInteger = $ftell(fd);`** restituisce la **posizione corrente**, in byte.
- **`code = $fseek(fd, offset, operation);`** sposta la posizione:
  - operation **0**: la posizione diventa **offset**;
  - operation **1**: posizione corrente **più** offset;
  - operation **2**: **fine del file** più offset;
  - code vale **−1** in caso di errore, **0** altrimenti.
- **`code = $rewind(fd);`** equivale a `$fseek(fd, 0, 0)`: torna all'inizio.

#### Flush ed errori · [[Lez007_Verilog03.pdf#page=61|p. 61]]
- **`$fflush(fd)`, `$fflush(mcd)`, `$fflush()`** scrivono sul file i dati ancora nel **buffer**. Senza argomento il flush vale per **tutti** i file aperti.
- **`errno = $ferror(fd, str);`**
  - scrive in `str` una **descrizione testuale** dell'errore dell'ultima operazione sui file. `str` deve essere largo **almeno 640 bit**;
  - restituisce il **codice d'errore** in errno;
  - se l'ultima operazione non ha dato errori, restituisce **0** e svuota `str`.

---

### 13. Array e memorie · [[Lez007_Verilog03.pdf#page=62|p. 62]]–[[Lez007_Verilog03.pdf#page=66|66]]

#### Array · [[Lez007_Verilog03.pdf#page=62|p. 62]]–[[Lez007_Verilog03.pdf#page=63|63]]
- Gli **array** raggruppano elementi del tipo dichiarato in oggetti **multidimensionali**.
- Ogni dimensione è rappresentata da un **intervallo di indirizzi**, scritto **dopo** il nome.
- Gli indici dell'intervallo devono essere **espressioni costanti intere**, e possono essere positivi, negativi o zero.

| Dichiarazione | Significato |
|---|---|
| `reg x [1:10];` | array di 10 elementi, ognuno un reg da 1 bit |
| `wire [0:7] y[5:0];` | array di 6 elementi, ognuno un wire da 8 bit |
| `reg [31:0] x [127:0];` | array di 128 elementi, ognuno un reg da 32 bit |

L'intervallo **prima** del nome è la larghezza di ogni elemento; quello **dopo** è il numero di elementi.

**Assegnamento (p.63):**
- si può assegnare un valore a **un elemento** con un solo assegnamento;
- **non** si possono assegnare dimensioni intere o parti di una dimensione, né usarle come valore in un'espressione;
- per assegnare un elemento serve **un indice per ogni dimensione**. L'indice può essere un'espressione.

```verilog
reg [7:0] myArray [1:10][1:128];
myArray[1][64] = 8'd10;     // si assegna un solo elemento dell'array
myArray[1][33:34] = 0;      // illegale: assegnamento di una parte della dimensione
```

#### Memorie · [[Lez007_Verilog03.pdf#page=64|p. 64]]–[[Lez007_Verilog03.pdf#page=65|65]]
- Un array **monodimensionale** di elementi di tipo **reg** si chiama anche **memoria**.
- Le memorie servono a modellare **ROM**, **RAM** e **register file**.
- Ogni reg dell'array si chiama **elemento** o **parola** (*word*), e si indirizza con **un solo indice**.
- Verilog ha due task per **caricare** il contenuto di una memoria da un file:
  - **`$readmemb`** per valori **binari**;
  - **`$readmemh`** per valori **esadecimali**.
- Entrambe leggono file di testo, che possono contenere solo **commenti**, **spazi bianchi** e valori binari o esadecimali. Sono ammessi **x** e **z**, e `_` come separatore di cifre.

> **NOTA della slide:** le **ROM** si possono sintetizzare da un file RTL. La descrizione in **«stile decoder»**, con il `case`, è però riconosciuta meglio dal sintetizzatore, perché il contenuto della ROM non può cambiare. Una **RAM** di solito **non** si può sintetizzare da una descrizione RTL.

**Sintassi (p.65):**
```verilog
$readmemb("file_name", memory_name, start_addr, finish_addr);
$readmemh("file_name", memory_name, start_addr, finish_addr);
```
- Il **primo valore** letto dal file va nella posizione **start_addr** della memoria.
- I valori successivi riempiono gli elementi seguenti, **fino alla parola finish_addr**.
- start_addr e finish_addr sono **opzionali**. Se mancano, il primo valore va nella prima posizione della memoria, e il file si legge tutto, finché la memoria è piena o il file finisce.
- Il file può contenere una stringa che fissa l'**indirizzo dei valori successivi**:
```
@hh..h
```
  dove h è una cifra **esadecimale**; si può usare un numero qualsiasi di cifre.

#### Esempio · [[Lez007_Verilog03.pdf#page=66|p. 66]]
Il file `myfile.txt`:
```
//first address unspecified
/* the address will be defined by
the readmem "start address" argument */
01
02
03
@07 //address of the next word is 7
07 08 09 0a 0b 0c
@10 //address 16
10 11 12 13 14
```
Il testbench:
```verilog
module memreadTB;
  reg [7:0] myMem [1:128];
  integer i;
  initial
    begin
      //open file
      $readmemh("myfile.txt", myMem, 3, 16);
      for (i = 1; i < 22; i = i + 1)
        $display("address: %d, value: %d", i, myMem[i]);
      $finish;
    end
endmodule
```
Risultato:

| Indirizzo | Valore | Perché |
|---|---|---|
| 1, 2 | x | prima di start_addr |
| 3, 4, 5 | 1, 2, 3 | i primi tre valori, a partire da start_addr = 3 |
| 6 | x | `@07` salta l'indirizzo 6 |
| 7–12 | 7, 8, 9, 10, 11, 12 | da `@07`; 0a, 0b, 0c in esadecimale valgono 10, 11, 12 |
| 13, 14, 15 | x | `@10` salta questi indirizzi |
| 16 | 16 | `@10` è esadecimale, cioè l'indirizzo 16; il valore 10₁₆ vale 16 |
| 17–21 | x | finish_addr = 16: i valori 11, 12, 13, 14 del file non vengono caricati |

![[lez007c-verilog-p66-readmem-risultato.png]]
*p.66: il file, il testbench e il risultato.*

---

### Domande da esame

- Quando if-else e case descrivono logica combinatoria e quando una memoria; le quattro regole di p.12.
- Il modello del registro con reset asincrono e sincrono: perché rst non è nella lista degli eventi e perché arst si valuta per primo.
- case, casez, casex: value list, ordine, default, do-not-care; decoder e priority encoder.
- I quattro cicli.
- Task e funzioni: le quattro differenze; dichiarazione; input letti all'inizio e output scritti alla fine; prevedere l'output di my_task; task statici e automatic; la funzione ricorsiva.
- fork-join: quando si esce dal join; perché il task deve essere automatic; blocchi con nome e disable; blocchi annidati.
- Funzioni di tempo e di conversione; $finish e $stop; intervalli di $random e {$random}; ripetibilità del seed; $clog2.
- File: fd e mcd; tipi di apertura; scrivere su più file; $fscanf e il formato; $fgets e $sscanf; $fseek.
- Array e memorie; ROM e RAM nella sintesi; ricostruire il contenuto di una memoria dopo $readmemh.

_Aggiornato: 2026-10-16 — revisione completa sul PDF: aggiunti tutti i codici e gli esempi delle slide_

## Lezione 10 — Verilog (parte 4)

*Fonte: Lez007_Verilog04.pdf (1-29 pagine).*

> PDF: Lez007_Verilog04.pdf. Le slide non sono numerate: i numeri sono le pagine del PDF. Annotazioni a mano sulle pp. 3, 5, 6, 16, 17; la p.29 è una pagina di appunti a mano (✍️, da verificare).

La quarta parte su Verilog presenta:
- gli **assegnamenti continui procedurali** (`assign`-`deassign`, `force`-`release`), utili in simulazione;
- i **ritardi** sulle istruzioni, sugli assegnamenti e sulle net, con cui si modellano i ritardi delle celle;
- le **descrizioni riconfigurabili**: un solo codice Verilog che produce gerarchie diverse, con le **direttive di compilazione**, i **parametri** e i costrutti **generate**.

---

### 1. Assegnamento continuo procedurale · [[Lez007_Verilog04.pdf#page=2|p. 2]]

Verilog ha due modi per eseguire un **assegnamento continuo dentro una procedura**:
- **non si usano per descrivere circuiti**, ma possono servire in **simulazione**;
- **`assign` – `deassign`:** si applica alle **variabili**. Si usa quando più procedure concorrenti assegnano la stessa variabile;
- **`force` – `release`:** si applica sia alle **variabili** sia alle **net**. È utile soprattutto quando bisogna cambiare il valore di una **net** dentro una procedura (normalmente a una net non si può assegnare un valore in una procedura);
- entrambi i metodi **scavalcano** gli altri assegnamenti, finché l'assegnamento continuo procedurale resta attivo.

---

### 2. assign – deassign · [[Lez007_Verilog04.pdf#page=3|p. 3]]

Dentro una procedura si può eseguire un assegnamento continuo su una **variabile**. **Ogni altro assegnamento** fatto a quella variabile in qualunque altra procedura viene **scavalcato** dall'assegnamento continuo, **finché non si esegue un `deassign`**.

Esempio: un flip-flop D con reset e set asincroni.
```verilog
module dff (d, ck, q, arst, aset);
input d, ck, arst, aset;
output reg q;

always @ (posedge ck)
begin
  q <= d;                  // funzionamento normale: campiona d sul fronte
end

always @ (arst or aset)
begin
  if (arst)
    assign q = 1'b0;       // reset: forza q a 0
  else if (aset)
    assign q = 1'b1;       // set: forza q a 1
  else
    deassign q;            // né reset né set: q torna al primo always
end
endmodule
```
Come funziona:
- il primo `always` è il registro: sul fronte di salita copia d in q;
- il secondo `always` si risveglia quando cambiano arst o aset:
  - se arst = 1, `assign q = 1'b0` tiene q a 0. Finché resta attivo, i fronti di clock **non hanno effetto**: l'assegnamento del primo `always` è scavalcato;
  - lo stesso con aset = 1 e q a 1;
  - quando entrambi tornano a 0, `deassign q` **stacca** l'assegnamento continuo, e q torna a essere aggiornato dal clock.

✍️ Appunti sul codice: accanto ad `assign q = 1'b1` «faccio l'override, devo fare il deassign»; accanto a `deassign q` «stacco l'ultimo driver».

![[lez007d-verilog-p3-assign-deassign.png]]
*p.3: il codice e le forme d'onda in EPWave. Fra 10 e 20 ns aset forza q a 1; dopo il deassign q torna a seguire d sul fronte di clock.*

---

### 3. force – release · [[Lez007_Verilog04.pdf#page=4|p. 4]]

- **`force`** si applica a **variabili e net**, dentro una procedura. **Scavalca ogni altro assegnamento** al segnale, finché non si esegue **`release`**.
- `force` ha **priorità** sull'assegnamento continuo procedurale fatto con `assign`-`deassign`.

```verilog
`timescale 1ns/1ps
module forceTB;
reg a;  wire b;
assign b = ~a;              // normalmente b è l'inverso di a
initial
begin
  $monitor("[%0dns] a: %b, b: %b", $time, a, b);
  #10; a = 1'b0;
  #10; force b = a;         // da qui b segue a, non più ~a
  #10; a = 1'b1;
  #10; a = 1'b0;
  #10; release b;           // b torna a essere ~a
  #10;
  $finish;
end
endmodule
```
Risultato:
```
[0ns] a: x, b: x
[10ns] a: 0, b: 1
[20ns] a: 0, b: 0
[30ns] a: 1, b: 1
[40ns] a: 0, b: 0
[50ns] a: 0, b: 1
```
Riga per riga:
- **0 ns:** a non è ancora assegnato, quindi a = x e b = ~x = x.
- **10 ns:** a = 0, quindi b = ~a = 1.
- **20 ns:** `force b = a`. b è una **net** pilotata da `assign b = ~a`, ma il force la scavalca: b = a = 0.
- **30 ns e 40 ns:** il force è **continuo**: b segue a anche quando a cambia (1, poi 0).
- **50 ns:** `release b`. Il force si stacca e b torna al suo driver normale: b = ~a = 1.

![[lez007d-verilog-p4-force-release.png]]
*p.4: force-release.*

---

### 4. Istruzioni con controllo del tempo · [[Lez007_Verilog04.pdf#page=5|p. 5]]–[[Lez007_Verilog04.pdf#page=8|8]]

#### Ritardo all'inizio di un'istruzione · [[Lez007_Verilog04.pdf#page=5|p. 5]]
Ogni istruzione procedurale si può controllare nel tempo mettendo **all'inizio** un ritardo `#delay` oppure un evento `@(event)`. Esempi, dentro una procedura:
```verilog
#10 myVar = 1'b0;               // aspetta 10, poi assegna
@(posedge clk) q <= d;          // aspetta il fronte, poi assegna
@(event) begin <statement list> end
```
- L'esecuzione di **tutta l'istruzione**, o di tutto il blocco sequenziale, viene **ritardata** secondo il controllo del tempo.
- È utile soprattutto negli **assegnamenti**: permette di modellare le **celle standard** tenendo conto del loro **ritardo di propagazione**, e facilita la **simulazione post-sintesi**.

✍️ Appunti: «controllo di ritardo come parte dello statement»; il blocco `begin … end` è «visto come un unico statement».

#### Ritardo dentro l'assegnamento (intra-assignment) · [[Lez007_Verilog04.pdf#page=6|p. 6]]
Oltre al ritardo davanti all'assegnamento, Verilog permette il ritardo **sul lato destro** dell'assegnamento:
```verilog
#10 myvar = expression;    // time controlled assign
myvar = #10 expression;    // intra-assignment
```
- **Primo caso:** l'espressione si calcola **quando myvar va aggiornata**, cioè **dopo** il ritardo.
- **Secondo caso:** l'espressione si calcola **quando la procedura raggiunge l'istruzione**, cioè **prima** del ritardo. Il valore calcolato viene assegnato dopo il ritardo.
- I due assegnamenti **trattano i glitch in modo diverso**: nel primo un ingresso che cambia durante il ritardo influenza il risultato, nel secondo no.

✍️ Appunti: con questi ritardi «posso modellare il ritardo delle porte logiche»; nell'intra-assignment «l'espressione è calcolata subito, ma l'assegnazione è ritardata».

#### Esempio: due registri con clock-to-q · [[Lez007_Verilog04.pdf#page=7|p. 7]]
Due registri campionano lo stesso d. Il loro ritardo clock-to-q di 2 ns è modellato in due modi: con il ritardo davanti per q1, con l'intra-assignment per q2.
```verilog
`timescale 1ns/1ps
module timeassignTB;
reg [7:0] d, q1, q2;
reg ck = 1'b0;

always @ (posedge ck)
begin
  #2 q1 <= d;              // aspetta 2 ns, poi legge d
end

always @ (posedge ck)
begin
  q2 <= #2 d;              // legge d subito, lo assegna dopo 2 ns
end

always
begin
  #5; ck = ~ck;            // clock di periodo 10 ns: fronti di salita a 5, 15, …
end

initial
begin
  $monitor("[%0dns] ck: %b, d: %d, q1: %d, q2: %d", $time, ck, d, q1, q2);
  d = 8'd10; #10;
  #4; d = 8'd20; #2; d = 8'd30; #10;
  $finish;
end
endmodule
```
Risultato:
```
[0ns] ck: 0, d: 10, q1: x, q2: x
[5ns] ck: 1, d: 10, q1: x, q2: x
[7ns] ck: 1, d: 10, q1: 10, q2: 10
[10ns] ck: 0, d: 10, q1: 10, q2: 10
[14ns] ck: 0, d: 20, q1: 10, q2: 10
[15ns] ck: 1, d: 20, q1: 10, q2: 10
[16ns] ck: 1, d: 30, q1: 10, q2: 10
[17ns] ck: 1, d: 30, q1: 30, q2: 20
```
Cosa succede:
- **fronte a 5 ns:** d vale 10 e non cambia; tutti e due i registri danno 10 a 7 ns;
- **fronte a 15 ns:** d vale **20** (cambiato a 14 ns), ma a 16 ns diventa **30**:
  - **q2** ha letto d **sul fronte** (20) e lo assegna a 17 ns: **q2 = 20, il valore giusto**;
  - **q1** aspetta 2 ns e legge d **a 17 ns**, quando vale già 30: **q1 = 30, il valore sbagliato**.

**q2 campiona il valore corretto di d; q1 campiona il valore che d ha nel momento dell'aggiornamento.** Per modellare il clock-to-q di un registro si usa quindi l'intra-assignment.

![[lez007d-verilog-p7-q1-q2-ritardi.png]]
*p.7: i due registri e il risultato.*

#### Ritardi fuori dalle procedure · [[Lez007_Verilog04.pdf#page=8|p. 8]]
Il controllo del tempo si usa anche **fuori dalle procedure**:
- nell'**assegnamento continuo** di una net: `assign #1 c = a;`;
- nella **dichiarazione di una net**: `wire #1 b;`. Ogni driver di b arriva con 1 ns di ritardo.

```verilog
`timescale 1ns/1ps
module timeassign2TB;
reg a;
wire #1 b;                 // ritardo nella dichiarazione della net
wire c;
assign b = a;
assign #1 c = a;           // ritardo nell'assegnamento continuo
initial
begin
  $monitor("[%0dns] a: %b, b: %b, c: %b", $time, a, b, c);
  a = 1'b0; #10;
  a = 1'b1; #10;
  a = 1'b0; #10;
  a = 1'b1; #10;
  #10;
  $finish;
end
endmodule
```
Risultato:
```
[0ns] a: 0, b: x, c: x
[1ns] a: 0, b: 0, c: 0
[10ns] a: 1, b: 0, c: 0
[11ns] a: 1, b: 1, c: 1
[20ns] a: 0, b: 1, c: 1
[21ns] a: 0, b: 0, c: 0
[30ns] a: 1, b: 0, c: 0
[31ns] a: 1, b: 1, c: 1
```
b e c si comportano allo stesso modo: seguono a con **1 ns di ritardo**. Nel primo nanosecondo valgono x, perché il valore di a non è ancora arrivato.

---

### 5. Descrizioni riconfigurabili · [[Lez007_Verilog04.pdf#page=9|p. 9]]

Una **sola descrizione Verilog** può creare **gerarchie diverse**. Serve a:
- adattare la descrizione a **usi diversi**, per esempio sintesi o simulazione;
- adattarla ad **applicazioni diverse**: per esempio la stessa descrizione per una CPU single-core o multi-core;
- aumentare il **riuso** del codice e ridurre le **duplicazioni**.

Ci sono due modi:
1. le **direttive di compilazione**: `` `define ``, `` `undef ``, `` `ifdef ``, `` `ifndef ``, `` `else ``, `` `elsif ``, `` `endif ``;
2. i **parametri** e i costrutti **generate**.

---

### 6. Direttive di compilazione · [[Lez007_Verilog04.pdf#page=10|p. 10]]–[[Lez007_Verilog04.pdf#page=15|15]]

#### `define e `undef · [[Lez007_Verilog04.pdf#page=10|p. 10]]
`` `define `` e `` `undef `` **creano e cancellano una macro** di sostituzione del testo:
```
`define macro_identifier (arg1, arg2, …) macro_text
```
- `macro_identifier` è una stringa senza spazi; `macro_text` è una stringa.
- **Dal punto del file in cui si incontra `` `define ``**, e fino al corrispondente `` `undef ``, ogni volta che compare `` `macro_identifier `` nella descrizione viene **sostituito** dal testo `macro_text`.
- `arg1`, `arg2`, … sono **parametri formali**: vengono sostituiti nelle loro posizioni dentro `macro_text`.
- La lista degli argomenti e `macro_text` sono **opzionali**.

#### Esempio: la macro max · [[Lez007_Verilog04.pdf#page=11|p. 11]]
La stringa «max» definisce un blocco combinatorio che calcola il **massimo fra due vettori**:
```verilog
`timescale 1ns/1ps
`define max(in1,in2) (in1>in2) ? in1 : in2
module defTB;
  reg [7:0] a, b, m;
  assign m = `max(a,b);      // diventa: assign m = (a>b) ? a : b;
  initial
    begin
      $monitor("a: %d, b: %d, m: %d", a, b, m);
      a = 8'd10; b = 8'd14;
      #10;
      a = 8'd22;
      #10;
      a = 8'd2;
      #10;
      $finish;
    end
endmodule
`undef max
```
Risultato:
```
a: 10, b: 14, m: 14
a: 22, b: 14, m: 22
a: 2, b: 14, m: 14
```
Il compilatore sostituisce `` `max(a,b) `` con `(a>b) ? a : b` prima di compilare. Dopo `` `undef max `` la macro non esiste più.

> ⚠️ Nel codice della slide `m` è dichiarato `reg` ma è assegnato con `assign`. In Verilog un assegnamento continuo richiede una net (`wire m`); SystemVerilog invece lo accetta.

![[lez007d-verilog-p11-define-max.png]]
*p.11: la macro max.*

#### Compilazione condizionale · [[Lez007_Verilog04.pdf#page=12|p. 12]]
`` `ifdef ``, `` `ifndef ``, `` `else ``, `` `elsif ``, `` `endif `` servono a **includere o no alcune righe** del codice durante la compilazione.
- **`` `ifdef ``** controlla se una macro è **definita**. Se lo è, le righe che seguono vengono incluse nella gerarchia. Se non lo è e c'è un `` `else ``, viene compilato il codice dell'`` `else ``.
- **`` `ifndef ``** fa il contrario: se la macro **non** è definita include le righe che seguono; se è definita e c'è un `` `else ``, compila quello.
- **`` `endif ``** chiude la parte opzionale aperta da `` `ifdef `` o `` `ifndef ``.

#### Esempio: codice di debug · [[Lez007_Verilog04.pdf#page=13|p. 13]]–[[Lez007_Verilog04.pdf#page=14|14]]
Si aggiunge alla descrizione di una porta del codice **non sintetizzabile**, che si attiva **solo quando si vuole fare il debug** del circuito.

Il file `myNand.v`:
```verilog
module myNand(a, b, y);
  input a, b;
  output y;

  assign y = a ^ b;

  `ifdef debug
  always @ (a or b)
    begin
      casez ( {a, b} )
        2'b?x, 2'bx? : $display("[%0dns]: a or b is undefined", $time);
      endcase
    end
  `endif

endmodule
```
Il testbench:
```verilog
`timescale 1ns/1ps
`define debug
`include "myNand.v"
`undef debug
module ifdefTB;
  reg a, b;
  wire y;
  myNand andLabel ( .a(a), .b(b), .y(y) );
  initial
    begin
      a = 1'b1; b = 1'b0;
      #10;
      a = 1'b0;
      #10;
      a = 1'bx;
      #10;
      a = 1'b0;
      b = 1'bx;
      #10;
      $finish;
    end
endmodule
```
Risultato:
```
[20ns]: a or b is undefined
[30ns]: a or b is undefined
```
Come funziona:
- il testbench **definisce** la macro `debug`, poi **include** `myNand.v`: il blocco fra `` `ifdef debug `` e `` `endif `` viene compilato;
- quel blocco è un `always` con un `casez`: le value list `2'b?x` e `2'bx?` riconoscono un bit **x** in a o in b (il `?` vale «qualunque»);
- a 20 ns a = x, a 30 ns b = x: in entrambi i casi il messaggio viene stampato. A 0 e 10 ns gli ingressi sono validi, quindi niente stampa;
- senza `` `define debug `` il blocco non viene compilato: il circuito resta solo `assign y = …`, sintetizzabile.

> ⚠️ Il modulo si chiama `myNand` e l'istanza `andLabel`, ma il codice calcola `a ^ b`, cioè uno **XOR**. Per l'esempio non conta: serve a mostrare l'`` `ifdef ``.

![[lez007d-verilog-p14-ifdef-debug.png]]
*p.14: il codice di debug e il risultato.*

#### L'ordine conta · [[Lez007_Verilog04.pdf#page=15|p. 15]]
**Attenzione:** l'ordine delle direttive è importante. Se si **include il file prima** di `` `define debug ``, quando il compilatore legge `myNand.v` la macro non esiste ancora, e il codice di debug **non** viene incluso.

---

### 7. Parametri dei moduli · [[Lez007_Verilog04.pdf#page=16|p. 16]]–[[Lez007_Verilog04.pdf#page=21|21]]

#### Che cosa sono · [[Lez007_Verilog04.pdf#page=16|p. 16]]
- Quando si dichiara un modulo, si possono specificare dei **parametri**.
- I parametri **non sono né variabili né net**: sono **costanti**, il cui valore si può scegliere quando il modulo viene **usato nella gerarchia** del progetto.
- Il valore si specifica nell'**istanza** del modulo.
- Un parametro può essere un **vettore**, con un intervallo, oppure uno **scalare** di un tipo predefinito.
- Ogni parametro si dichiara con un **valore di default**.
- Se il tipo non è indicato, si **deduce dal valore di default**.

✍️ Appunti: parametri e generate sono il metodo da utilizzare per rendere il circuito modificabile; sono **preferibili** rispetto alle direttive di compilazione.

#### Dichiarazione · [[Lez007_Verilog04.pdf#page=17|p. 17]]
```verilog
module mymodule (<I/O ports>);
parameter msb = 7;                  // msb è la costante 7
parameter e = 25, f = 9;            // due costanti
parameter r = 5.7;                  // r è un parametro real
parameter byte_size = 8,
          byte_mask = byte_size - 1;
parameter average_delay = (r + f) / 2;
parameter signed [3:0] mux_selector = 0;
parameter real r1 = 3.5e17;
parameter p1 = 13'h7e;
parameter [31:0] dec_const = 1'b1;  // valore convertito a 32 bit
parameter newconst = 3'h4;          // intervallo implicito [2:0]
parameter newconst2 = 4;            // intervallo implicito di almeno [31:0]
// some code here
endmodule
```
- Un parametro si può definire con un'espressione di altri parametri (`byte_mask`, `average_delay`).
- Il tipo si può indicare (`signed [3:0]`, `real`, `[31:0]`) oppure lasciare dedurre: 5.7 è un `real`, `3'h4` è largo 3 bit, `4` è un intero di almeno 32 bit.

✍️ Appunto: «il tipo del parametro è dedotto dal valore di default» (cerchiato `real` accanto a 5.7).

#### Uso: un registro parametrico · [[Lez007_Verilog04.pdf#page=18|p. 18]]
- Una volta dichiarato, il valore di un parametro **non si può cambiare** con nessuna istruzione.
- Il parametro si usa come **qualunque altra costante** dentro il modulo in cui è dichiarato.

Esempio: un registro con il **numero di bit** come parametro, di default **8**:
```verilog
module myRegister ( D, clk, Q, arst, rst );
parameter nbit = 8;
input [nbit-1:0] D;
output reg [nbit-1:0] Q;
input clk, arst, rst;
always @ (posedge clk or posedge arst)
begin
  if (arst)
    Q <= {(nbit){1'b0}};      // nbit zeri
  else if (rst)
    Q <= {(nbit){1'b0}};
  else
    Q <= D;
end
endmodule
```
È il modello del registro della [[lez007-verilog-03|Lezione 9]], con la larghezza parametrica. Il reset usa la replica `{(nbit){1'b0}}`, che dà sempre il numero giusto di zeri.

#### Scegliere il valore nell'istanza · [[Lez007_Verilog04.pdf#page=19|p. 19]]–[[Lez007_Verilog04.pdf#page=20|20]]
Il valore effettivo si sceglie quando il modulo viene **istanziato**:
```
<module name> #(<parameter definition>) <instance name> (<port connection>)
```
La sintassi per i parametri è **la stessa del collegamento delle porte**:
```verilog
myModule #(.par1(value1), .par2(value2)) myInstance (.in1(in1), .in2(in2), .y(y));
```

**Esempio (p.20):** il testbench del registro, con **16 bit** invece degli 8 di default.
```verilog
`timescale 1ns/1ps
`include "myRegister.v"
module parregTB;
  reg [15:0] d;
  reg clk = 1'b0;
  reg arst, rst;
  wire [15:0] Q;

  myRegister #(.nbit(16)) regLabel ( .D(d), .clk(clk),
                                     .Q(Q), .arst(arst), .rst(rst) );

  always
    begin
      #5;
      clk = ~clk;
    end

  initial
    begin
      $monitor("[%0dns] d: %0d, q: %0d", $time, d, Q);
      arst = 1'b0; rst = 1'b0;
      #10; arst = 1'b1;
      #10; arst = 1'b0; d = 16'd5;
      #10; d = 16'd2;
      #10; d = 16'd1;
      #10; d = 16'd2;
      #10;
      $finish;
    end
endmodule
```
Risultato:
```
[0ns] d: x, q: x
[10ns] d: x, q: 0
[20ns] d: 5, q: 0
[25ns] d: 5, q: 5
[30ns] d: 2, q: 5
[35ns] d: 2, q: 2
[40ns] d: 1, q: 2
[45ns] d: 1, q: 1
[50ns] d: 2, q: 1
[55ns] d: 2, q: 2
```
- A **10 ns** arst sale e q va a 0 **subito**, senza aspettare il clock: è il reset asincrono.
- Al fronte di **15 ns** arst è ancora alto, quindi q resta 0.
- Da **20 ns** arst è basso: a ogni fronte di salita (25, 35, 45, 55 ns) q prende il valore di d.

![[lez007d-verilog-p20-registro-16bit.png]]
*p.20: il testbench con nbit = 16.*

#### Parametri derivati e localparam · [[Lez007_Verilog04.pdf#page=21|p. 21]]
- Il default di un parametro si può calcolare **da un altro parametro**:
```verilog
parameter p1 = 8;
parameter p2 = p1 * 2;
```
  Per calcolare p2 si usa il valore **effettivo** di p1, non il suo default: se l'istanza mette p1 = 4, allora p2 = 8.
- Un parametro si può dichiarare **locale**:
```verilog
localparam p3 = p1 * 3;
```
  Un `localparam` **non si può cambiare** con l'istanza del modulo: dipende solo dagli altri parametri.

---

### 8. Il costrutto generate · [[Lez007_Verilog04.pdf#page=22|p. 22]]–[[Lez007_Verilog04.pdf#page=23|23]]

#### Che cos'è · [[Lez007_Verilog04.pdf#page=22|p. 22]]
- I parametri sono molto utili **insieme ai costrutti generate**. Un generate serve a istanziare dei «**generate block**» nella gerarchia **in modo condizionale** oppure **più volte**.
- Un **generate block** è un insieme di uno o più **module item** (assegnamenti continui, procedure, istanze…), che può contenere anche altri generate.
- I generate permettono ai **valori dei parametri** di cambiare la **struttura** della gerarchia. Permettono anche di descrivere in modo compatto i moduli con **struttura ripetitiva**, e rendono possibile l'**istanza ricorsiva** di moduli.
- Ci sono due tipi di generate:
  - **loop:** istanziano **più volte** lo stesso generate block;
  - **condizionali** (`if`-generate e `case`-generate): istanziano **al più uno** fra più generate block alternativi.
- Un generate contiene condizioni, alternative di case e cicli, con una sintassi simile a quella delle istruzioni procedurali. Però **non vengono eseguiti durante la simulazione**: si valutano durante l'**elaborazione**, e il risultato è fissato **prima** che inizi la simulazione (o la sintesi). Per questo **tutte le espressioni di un generate devono essere costanti**, note al momento dell'elaborazione.

#### Dove si mette · [[Lez007_Verilog04.pdf#page=23|p. 23]]
Il generate cambia la struttura del modulo così:
```
module <name> ( <I/O ports list> );
<parameters declaration>
<I/O ports declaration>
<internal signals declaration>
<task/functions/variables>
<module item 1>
<module item 2>
generate
  <module item 3>
  <module item 4>
endgenerate
endmodule
```
I module item 3 e 4, a seconda dei parametri, possono essere **aggiunti o no** alla gerarchia (generate condizionale) oppure **istanziati più volte** (generate loop).

![[lez007d-verilog-p23-generate-modulo.png]]
*p.23: il modulo senza e con il generate.*

---

### 9. Loop generate · [[Lez007_Verilog04.pdf#page=24|p. 24]]–[[Lez007_Verilog04.pdf#page=26|26]]

#### Le regole · [[Lez007_Verilog04.pdf#page=24|p. 24]]
- Un loop generate istanzia un generate block **più volte**, con una sintassi simile al ciclo `for`.
- L'indice del ciclo deve essere di tipo **`genvar`**, dichiarato **prima** di usarlo.
- Il genvar si usa come un intero durante l'**elaborazione**, per valutare il ciclo, ma **non esiste durante la simulazione**. Non si può usare fuori da un loop generate.
- Il corpo del ciclo va racchiuso in un blocco **`begin`-`end` con nome**, scritto `: <labelname>` vicino al `begin`.

#### Esempio: l'addizionatore ripple-carry · [[Lez007_Verilog04.pdf#page=25|p. 25]]–[[Lez007_Verilog04.pdf#page=26|26]]
Si vuole progettare un **addizionatore carry-ripple** con dei full-adder in cascata, come nella figura. Il **numero di bit** è un **parametro**, scelto quando si crea la gerarchia. La gerarchia si descrive con un **loop generate**.

![[lez007d-verilog-p25-ripple-carry-schema.png]]
*p.25: la cascata di full-adder. Il riporto c(i) entra nello stadio i e c(i+1) esce verso lo stadio successivo; c(0) = 0.*

Il modulo `myAdder.v`:
```verilog
module myAdder(A, B, S);
  parameter nbit = 8;
  input  [nbit-1 : 0] A, B;
  output [nbit-1 : 0] S;

  wire [nbit-1 : -1] cout;          // riporti: cout[-1] è il riporto entrante

  assign cout[-1] = 1'b0;           // c(0) = 0

  genvar i;
  generate
    for (i = 0; i < nbit; i = i + 1)
      begin : forgenerate
        myFA myLabel ( .a(A[i]), .b(B[i]), .ci(cout[i-1]),
                       .co(cout[i]), .s(S[i]) );
      end
  endgenerate

endmodule
```
Il testbench:
```verilog
`timescale 1ns/1ps
`include "myAdder.v"
`include "myFA.v"
module forgenerateTB;
  reg  [15:0] A, B;
  wire [15:0] Sum;

  myAdder #(.nbit(16)) myLabel ( .A(A), .B(B), .S(Sum) );

  initial
    begin
      $monitor("[%0dns] A: %0d, B: %0d, Sum: %0d", $time, A, B, Sum);
      A = 16'd2;  B = 16'd5;   #10;
      A = 16'd4;  B = 16'd128; #10;
      A = 16'd25; B = 16'd50;  #10;
      A = 16'd31; B = 16'd65;  #10;
      $finish;
    end
endmodule
```
Risultato:
```
[0ns] A: 2, B: 5, Sum: 7
[10ns] A: 4, B: 128, Sum: 132
[20ns] A: 25, B: 50, Sum: 75
[30ns] A: 31, B: 65, Sum: 96
```
Come funziona:
- il vettore dei riporti va da **−1** a nbit−1. Così lo stadio i riceve `cout[i-1]` ed emette `cout[i]`, e per i = 0 il riporto entrante è `cout[-1]`, fissato a 0;
- durante l'elaborazione il ciclo crea **nbit copie** del full-adder `myFA`, ognuna con i suoi bit A[i], B[i], S[i]. Ogni copia sta nel blocco con nome `forgenerate`, quindi ha un nome gerarchico distinto (la copia i è `forgenerate[i].myLabel`);
- il testbench istanzia l'addizionatore a **16 bit** cambiando solo il parametro: il codice di `myAdder` è lo stesso;
- il riporto finale `cout[nbit-1]` non esce dal modulo: la somma ha nbit bit.

Il modulo `myFA` (in `myFA.v`) è il full-adder, con ingressi a, b, ci e uscite s, co; nella slide non è mostrato.

![[lez007d-verilog-p26-loop-generate-adder.png]]
*p.26: il codice in EDA Playground e il risultato della simulazione.*

---

### 10. Conditional generate · [[Lez007_Verilog04.pdf#page=27|p. 27]]–[[Lez007_Verilog04.pdf#page=28|28]]

- I generate condizionali, **if-generate** e **case-generate**, scelgono **al più un** generate block fra più alternative, in base a **espressioni costanti** valutate durante l'elaborazione.
- Il blocco scelto, se c'è, viene **istanziato** nella gerarchia.
- La sintassi è simile a quella dell'**if-else** e del **case**.
- I module item vanno racchiusi in un blocco `begin`-`end` **con nome**, scritto `: <labelname>` vicino al `begin`.

```verilog
generate                              generate
  if (<condition1>)                     case (<expression>)
  begin : lbl1                            <value 1> :
    // codice da aggiungere                begin : lbl1
  end                                        // codice da aggiungere
  else if (<condition2>)                   end
  begin : lbl2                            <value 2> :
    // codice da aggiungere                begin : lbl2
  end                                        // codice da aggiungere
  else                                     end
  begin : lbl3                            default :
    // codice da aggiungere                begin : lbl3
  end                                        // codice da aggiungere
endgenerate                                end
                                        endcase
                                      endgenerate
```
A differenza dell'if e del case nelle procedure, qui la condizione non sceglie **quale istruzione eseguire** durante la simulazione: sceglie **quale hardware esiste** nel circuito.

#### Esempio di if-generate: registro con reset sincrono o asincrono
> 🧩 Esempio mio: le slide danno solo la sintassi.

Un registro in cui un parametro, `ASYNC`, decide che tipo di reset costruire:
```verilog
module myReg (D, clk, rst, Q);
  parameter nbit  = 8;
  parameter ASYNC = 1;               // 1: reset asincrono, 0: reset sincrono
  input  [nbit-1:0] D;
  input  clk, rst;
  output reg [nbit-1:0] Q;

  generate
    if (ASYNC)
      begin : rst_asincrono          // rst nella lista degli eventi
        always @ (posedge clk or posedge rst)
          if (rst) Q <= {(nbit){1'b0}};
          else     Q <= D;
      end
    else
      begin : rst_sincrono           // rst controllato solo sul fronte
        always @ (posedge clk)
          if (rst) Q <= {(nbit){1'b0}};
          else     Q <= D;
      end
  endgenerate
endmodule
```
Come funziona:
- `ASYNC` è un parametro, quindi una **costante**: il suo valore è noto durante l'elaborazione, come richiede il generate;
- in ogni istanza **esiste uno solo** dei due `always`. L'altro non viene proprio creato: non è un `if` che si valuta a ogni fronte;
- i nomi dei blocchi (`rst_asincrono`, `rst_sincrono`) entrano nel nome gerarchico, per esempio `r_async.rst_asincrono`.

Lo stesso modulo dà due circuiti diversi, scelti nell'istanza:
```verilog
`timescale 1ns/1ps
module myRegTB;
  reg  [3:0] d;
  reg  clk = 1'b0, rst;
  wire [3:0] qa, qs;

  myReg #(.nbit(4), .ASYNC(1)) r_async (.D(d), .clk(clk), .rst(rst), .Q(qa));
  myReg #(.nbit(4), .ASYNC(0)) r_sync  (.D(d), .clk(clk), .rst(rst), .Q(qs));

  always #5 clk = ~clk;               // fronti di salita a 5, 15, 25 ns

  initial begin
    $monitor("[%0dns] rst: %b, qa: %0d, qs: %0d", $time, rst, qa, qs);
    d = 4'd9;  rst = 1'b0;
    #12 rst = 1'b1;                   // 12 ns: fra due fronti
    #6  rst = 1'b0;                   // 18 ns
    #12 $finish;                      // 30 ns
  end
endmodule
```
Output atteso, ricavato seguendo il codice:
```
[0ns] rst: 0, qa: x, qs: x
[5ns] rst: 0, qa: 9, qs: 9
[12ns] rst: 1, qa: 0, qs: 9
[15ns] rst: 1, qa: 0, qs: 0
[18ns] rst: 0, qa: 0, qs: 0
[25ns] rst: 0, qa: 9, qs: 9
```
- A **12 ns** rst sale fra due fronti: il registro **asincrono** (qa) va a 0 **subito**, quello **sincrono** (qs) resta a 9.
- Al fronte di **15 ns** anche qs va a 0.
- Al fronte di **25 ns** rst è tornato a 0, e entrambi riprendono d.

---

### 11. Esercizio dagli appunti: AND di N bit con un albero · [[Lez007_Verilog04.pdf#page=29|p. 29]]

✍️ La p.29 contiene appunti a mano su un esercizio:
- si vuole calcolare **A = a₀ ∧ a₁ ∧ a₂ ∧ …**, l'AND di tutti i bit di un vettore di cui **non si conosce in anticipo il numero di bit** (sarà un parametro);
- una **catena** di porte AND in cascata funziona, ma ha un **problema di propagazione**: il ritardo cresce con il numero di bit;
- si può invece **sfruttare il parallelismo con un albero**: AND a due a due, poi AND dei risultati, e così via. Il numero di livelli cresce come log₂ N;
- **come ragionare per sintetizzare:** parto dalla **base dell'albero** e salgo verso la radice;
- l'albero, con i nodi numerati, «devo codificarlo con un **loop generate**».

![[lez007d-verilog-p29-appunti-albero-and.png]]
*Appunti p.29: la catena di AND, l'albero, e i nodi numerati da codificare con un loop generate.*

**Una soluzione** (🧩, non è nelle slide). Si numerano i nodi come negli appunti: le **foglie** 0…N−1 sono i bit d'ingresso; ogni nuovo nodo N+k è l'AND dei nodi 2k e 2k+1; la **radice** è il nodo 2N−2.
```verilog
module andTree (a, y);
  parameter N = 8;
  input  [N-1:0] a;
  output y;

  wire [2*N-2:0] t;             // N foglie + (N-1) nodi interni
  assign t[N-1:0] = a;          // le foglie sono i bit d'ingresso

  genvar k;
  generate
    for (k = 0; k < N-1; k = k + 1)
      begin : nodo
        assign t[N+k] = t[2*k] & t[2*k+1];
      end
  endgenerate

  assign y = t[2*N-2];          // la radice
endmodule
```
Con N = 8:
- primo livello: t8 = t0 & t1, t9 = t2 & t3, t10 = t4 & t5, t11 = t6 & t7;
- secondo livello: t12 = t8 & t9, t13 = t10 & t11;
- radice: t14 = t12 & t13.

Le porte sono 7 (N − 1) e i livelli 3 (log₂ 8), contro i 7 livelli della catena.

---

### Domande da esame

- assign-deassign e force-release: a cosa servono, su cosa si applicano, chi ha la priorità; prevedere l'output di forceTB.
- Ritardo davanti all'assegnamento e ritardo intra-assignment: quando si calcola l'espressione; perché q1 e q2 dell'esempio danno valori diversi; quale si usa per il clock-to-q.
- Ritardi su assign continui e dichiarazioni di net.
- Descrizioni riconfigurabili: perché e con quali strumenti.
- `define/`undef con argomenti; `ifdef/`ifndef/`else/`endif; perché l'ordine di `define e `include conta.
- Parametri: dichiarazione, tipo dedotto dal default, valore scelto nell'istanza con #( ), parametri derivati, localparam.
- Generate: elaborazione e costanti; loop generate con genvar e blocco con nome; l'addizionatore ripple-carry parametrico; if-generate e case-generate.

_Aggiornato: 2026-10-17 — ingest iniziale_

## Lezione 11 — Verilog (parte 5): macchine a stati finiti

*Fonte: Lez007_Verilog05.pdf (1-38 pagine).*

> PDF: Lez007_Verilog05.pdf. Le slide non sono numerate: i numeri sono le pagine del PDF. Le pp. 3, 9 e 38 sono pagine di appunti a mano; altre annotazioni a mano sono sulle slide (✍️, da verificare).

La lezione tratta le **macchine a stati finiti** (FSM, *Finite State Machines*):
- che cosa sono, i due tipi (**Moore** e **Mealy**) e come si rappresentano (grafo e tabella delle transizioni);
- come si realizzano in hardware: registri di stato più due funzioni combinatorie, F e G;
- come si **codificano gli stati** (binaria, one-hot, Gray, …);
- come si descrivono in **Verilog**, con tre o due blocchi procedurali, su due esempi completi;
- gli ingressi vettoriali e la **tolleranza ai guasti**.

---

### 1. Che cos'è una FSM · [[Lez007_Verilog05.pdf#page=2|p. 2]]–[[Lez007_Verilog05.pdf#page=3|3]]

Una FSM è un sistema **dinamico, discreto e invariante**:
- **dinamico:** il sistema ha uno **stato**, definito in modo univoco da un insieme di **variabili di stato**. Lo stato cambia in funzione degli **ingressi** e dello **stato attuale**;
- **discreto:** ingressi e variabili di stato sono **numeri discreti**;
- **invariante:** a parità di stato iniziale e di ingressi, lo stato **evolve sempre allo stesso modo**.

Una FSM ha un numero **finito** di ingressi, di uscite e di stati possibili.

✍️ Appunti di p.3:
- lo **schema di una macchina a stati finiti** è una **logica combinatoria** con un **registro** in retroazione: l'uscita del registro torna all'ingresso della logica;
- una FSM «consiste in un circuito che fa da **controllo** oppure **prende delle decisioni**»;
- esempio: un datapath con due registri, un moltiplicatore, un sommatore e un multiplexer che sceglie quale risultato va nel registro d'uscita. Il segnale che comanda il multiplexer è la «**decisione di controllo**», ed è la FSM a produrla.

![[lez007e-verilog-p3-appunti-schema-fsm.png]]
*Appunti p.3: lo schema della FSM e il datapath con la decisione di controllo.*

---

### 2. Moore e Mealy, grafo e tabella · [[Lez007_Verilog05.pdf#page=4|p. 4]]–[[Lez007_Verilog05.pdf#page=7|7]]

#### Considerazioni · [[Lez007_Verilog05.pdf#page=4|p. 4]]
- Per definizione **qualunque circuito digitale è una FSM**: ha un numero finito di stati, di ingressi e di uscite.
- La teoria delle FSM aiuta a progettare in modo efficiente i circuiti che realizzano **algoritmi** e **protocolli**.
- Ci sono due tipi di FSM:
  - **Mealy:** le uscite dipendono dallo **stato attuale e dagli ingressi**;
  - **Moore:** le uscite dipendono **solo dallo stato**.
- Una FSM si descrive con un **grafo** oppure con una **tabella delle transizioni**.

✍️ Appunti: le due macchine sono «**equivalenti tra loro**», ma «dal punto di vista circuitale ci sono differenze»: **prestazioni** e **affidabilità** (sezione 3).

#### Il grafo · [[Lez007_Verilog05.pdf#page=5|p. 5]]
- I **nodi** rappresentano gli **stati**: cerchi («bolle») con il nome dello stato.
- Gli **archi** rappresentano le **transizioni** possibili da uno stato all'altro, e hanno un **verso**.
- Ogni arco è etichettato con gli **ingressi** che fanno scattare la transizione.
- Le **uscite** si scrivono **dentro i nodi** in una macchina di **Moore**, **sugli archi** in una macchina di **Mealy**.

✍️ Appunto sulla Mealy: «sono le transizioni a determinare le uscite».

#### La tabella delle transizioni · [[Lez007_Verilog05.pdf#page=6|p. 6]]
- Ogni **riga** corrisponde a un **ingresso** possibile, ogni **colonna** a uno **stato** possibile.
- Per ogni coppia (stato presente, ingresso) la tabella dà lo **stato successivo**.
- Le **uscite** si scrivono **insieme allo stato futuro** (Mealy) oppure **accanto allo stato presente**, nell'intestazione della colonna (Moore).

#### Esempio · [[Lez007_Verilog05.pdf#page=7|p. 7]]
Ingressi possibili I1, I2; uscite possibili U1, U2; stati possibili S1, S2.

**Moore:** l'uscita dipende solo dallo stato, quindi si scrive nello stato.

| Stato / ingresso | S1 / U1 | S2 / U2 |
|---|---|---|
| I1 | S2 | S2 |
| I2 | S1 | S1 |

Con I1 si va in S2, con I2 in S1, qualunque sia lo stato; in S1 l'uscita è U1, in S2 è U2.

**Mealy:** l'uscita dipende anche dall'ingresso, quindi si scrive sulla transizione.

| Stato / ingresso | S1 | S2 |
|---|---|---|
| I1 | S2 / U1 | S2 / U2 |
| I2 | S1 / U2 | S1 / U1 |

Per esempio, da S1 con I1 si va in S2 e intanto l'uscita è U1; da S2 con I2 si va in S1 con uscita U1.

![[lez007e-verilog-p7-esempi-moore-mealy.png]]
*p.7: i grafi e le tabelle delle due macchine. In alto Moore (uscita nei nodi), in basso Mealy (uscita sugli archi).*

---

### 3. Moore contro Mealy · [[Lez007_Verilog05.pdf#page=8|p. 8]]–[[Lez007_Verilog05.pdf#page=9|9]]

- Ogni sistema a stati finiti si può descrivere **sia come macchina di Moore sia come macchina di Mealy**:
  - le due rappresentazioni sono **equivalenti come funzionalità**;
  - **non** sono equivalenti come **prestazioni**.
- In un circuito digitale lo stato è definito dai suoi **flip-flop**.
- **La Mealy richiede meno stati:**
  - quindi meno memoria;
  - e **minore latenza**: l'uscita reagisce all'ingresso nello stesso ciclo, senza aspettare di entrare in un nuovo stato.
- **Gli ingressi di un circuito sono meno stabili degli stati dei flip-flop**, quindi la Mealy può dare uscite con più **glitch**: l'uscita segue direttamente l'ingresso, anche le sue variazioni spurie.

✍️ Appunti di p.8:
- la Mealy richiede **meno stati** per realizzare la stessa funzionalità della Moore;
- quindi **meno registri**. I registri dissipano potenza e sono il carico del segnale di clock;
- **minore latenza**, meno transizioni;
- però le Mealy **sono meno robuste**.

✍️ Appunti di p.9: Mealy contro Moore: **meno robuste**, per il **glitching**, cioè un «valore non stabile» sull'uscita.

![[lez007e-verilog-p8-moore-vs-mealy.png]]
*p.8: Moore contro Mealy, con le annotazioni.*

---

### 4. La realizzazione in hardware · [[Lez007_Verilog05.pdf#page=10|p. 10]]–[[Lez007_Verilog05.pdf#page=14|14]]

#### Registri più logica combinatoria · [[Lez007_Verilog05.pdf#page=10|p. 10]]–[[Lez007_Verilog05.pdf#page=12|12]]
Una FSM è un **circuito sequenziale** fatto di:
- una **memoria per lo stato**: i registri;
- un **circuito combinatorio**, alimentato dagli **ingressi** e dallo **stato**, che calcola lo **stato successivo** e le **uscite**.

La memoria è **finita**, perché gli stati sono finiti. La macchina è **sincrona**: è il **clock** a far aggiornare lo stato.

La parte combinatoria realizza **due funzioni**:
- **F**, lo stato successivo: **F(ingressi, stato attuale)**;
- **G**, le uscite:
  - **G(ingressi, stato attuale)** nella Mealy;
  - **G(stato attuale)** nella Moore.

![[lez007e-verilog-p12-implementazione.png]]
*p.12: Mealy (in alto) e Moore (in basso). In entrambe la logica F calcola lo stato successivo, la memoria lo campiona sul clock, la logica G calcola le uscite. Nella Mealy l'ingresso arriva anche a G, attraverso il filo in alto.*

**Entrambe sono macchine sequenziali**: tutte e due hanno il registro di stato, e lo stato cambia solo sul fronte di clock. La differenza sta in **cosa arriva alla logica G**:
- **Mealy:** a G arrivano lo stato **e l'ingresso**, attraverso il filo in alto che salta F e la memoria. Esiste quindi un cammino **solo combinatorio** dall'ingresso all'uscita: se l'ingresso cambia, l'uscita cambia subito, senza aspettare il clock;
- **Moore:** a G arriva **solo lo stato**. Fra ingresso e uscita c'è sempre il registro: l'uscita può cambiare solo dopo un fronte di clock.

✍️ Gli appunti scrivono «macchina combinatoria» accanto alla Mealy e «macchina sequenziale» accanto alla Moore. Va letto in questo senso: nella Mealy l'**uscita** ha anche una dipendenza combinatoria dall'ingresso, mentre nella Moore è legata solo allo stato. La Mealy come macchina resta sequenziale.

#### Il problema della Mealy · [[Lez007_Verilog05.pdf#page=13|p. 13]]
Se una macchina di Mealy ne alimenta un'altra, i segnali di ingresso e uscita possono formare un **anello asincrono**, detto anche **anello combinatorio**. Tutto il circuito diventa asincrono: i segnali **non raggiungono mai uno stato stazionario**.

Nella figura:
- l'uscita **Req** della macchina A entra in B;
- l'uscita **Ack** di B torna in A.

In tutte e due le macchine l'uscita dipende **combinatoriamente** dall'ingresso. Il percorso Req → logica G di B → Ack → logica G di A → Req è quindi fatto **solo di logica combinatoria**, senza nessun registro a interromperlo: un anello che può oscillare.

![[lez007e-verilog-p13-problema-mealy.png]]
*p.13: le due macchine di Mealy collegate; i tratteggi rosso e verde mostrano l'anello combinatorio.*

#### Mealy con uscite sincrone · [[Lez007_Verilog05.pdf#page=14|p. 14]]
Rimedio: si mette un **registro sulle uscite** (*output pipeline*), dopo la logica G.
- Le uscite diventano **sincrone**, e quindi **robuste**, con meno glitch.
- In questo modo si ottiene una versione di **Moore non ottimizzata** di una macchina di Mealy già progettata: l'uscita ora dipende da un registro, ma la macchina non è stata riprogettata con gli stati di Moore.

![[lez007e-verilog-p14-uscite-sincrone.png]]
*p.14: la Mealy con il registro sulle uscite.*

---

### 5. La codifica degli stati · [[Lez007_Verilog05.pdf#page=15|p. 15]]–[[Lez007_Verilog05.pdf#page=17|17]]

- Ogni stato si codifica con una **parola binaria**, quella memorizzata nei registri.
- Le codifiche possibili sono **infinite**.
- Codifiche diverse permettono di **ridurre la potenza dissipata**.

✍️ Appunti di p.15: per dissipare meno servono **meno bit possibili** e **meno transizioni possibili** (meno bit che commutano).

| Codifica | Come funziona |
|---|---|
| **Binaria** | si usa il **minimo numero di bit** per rappresentare tutti gli stati: con S stati servono ⌈log₂ S⌉ bit |
| **One-hot** | si usano **tanti flip-flop quanti sono gli stati**. Ogni stato è una parola con **un solo bit a 1** |
| **Zero-one-hot** | come la one-hot, ma anche la parola **tutta a zero** è un codice valido |
| **Gray** | si cerca di **ridurre il numero di bit diversi** fra due stati collegati nel grafo: la transizione richiede **meno potenza** |
| **Output coding** | nelle macchine di **Moore**, ogni stato si codifica con la **sua uscita**: non serve realizzare la funzione G |

✍️ Appunti di p.16:
- **one-hot:** «nella transizione di stato ho solo l'inversione di 2 bit», quindi le singole transizioni sono piccole. Infatti si spegne il bit del vecchio stato e si accende quello del nuovo;
- **Gray:** «concettualmente è la più vantaggiosa, ma difficile da implementare».

![[lez007e-verilog-p16-codifiche.png]]
*p.16: le codifiche, con le annotazioni.*

#### Esempio di codifica Gray · [[Lez007_Verilog05.pdf#page=17|p. 17]]
Il grafo ha quattro stati in fila, S1 → S2 → S3 → S4 → S1 con l'ingresso I1; con I2 da S2, S3 e S4 si torna a S1.

| Stato | Codice |
|---|---|
| S1 | 00 |
| S2 | 01 |
| S3 | 11 |
| S4 | 10 |

Lungo il percorso con I1 (00 → 01 → 11 → 10 → 00) **ogni transizione cambia un solo bit**. I ritorni con I2 da S2 (01) e da S4 (10) cambiano un bit; solo quello da S3 (11) ne cambia due.

![[lez007e-verilog-p17-gray.png]]
*p.17: il grafo e la codifica Gray.*

---

### 6. La FSM in Verilog · [[Lez007_Verilog05.pdf#page=18|p. 18]]–[[Lez007_Verilog05.pdf#page=22|22]]

#### Regole generali · [[Lez007_Verilog05.pdf#page=18|p. 18]]
- I **codici degli stati** si definiscono con dei **parametri**.
- Si usano **blocchi procedurali** sia per i **registri** sia per le due funzioni **F** e **G**.
- Si possono usare **tre** o **due** blocchi procedurali.

#### La codifica degli stati · [[Lez007_Verilog05.pdf#page=19|p. 19]]
```verilog
parameter [n-1:0]
  <name state 1> = n'b<cod state 1>,
  <name state 2> = n'b<cod state 2>,
  ...
  <name state S> = n'b<cod state S>;
```
Con i parametri il codice usa i **nomi** degli stati (S0, S1, …) invece dei numeri, e per cambiare codifica basta cambiare i parametri.

#### Descrizione con 3 blocchi · [[Lez007_Verilog05.pdf#page=20|p. 20]]
1. un blocco per i **registri di stato**: ingressi **clock** e **reset asincrono**;
2. un blocco per lo **stato successivo**, la funzione **F**: ingressi **stato attuale** e **ingressi** della FSM;
3. un blocco per le **uscite**, la funzione **G**: ingressi **stato attuale**, più gli **ingressi** solo nella Mealy.

#### Descrizione con 2 blocchi · [[Lez007_Verilog05.pdf#page=21|p. 21]]
1. un blocco descrive **insieme** la memoria e il calcolo dello stato successivo (F): ingressi **clock** e **reset asincrono**;
2. un blocco descrive le **uscite** (G): ingressi **stato attuale**, più gli **ingressi** solo nella Mealy.

#### Dentro i blocchi · [[Lez007_Verilog05.pdf#page=22|p. 22]]
- **`case` annidati** per selezionare lo stato attuale: **elencare sempre tutti i casi possibili!**
- **`if-else`**, solo per migliorare la leggibilità: **elencare sempre tutti i casi possibili!**
- **Assegnamenti di valore** alle variabili: lo stato e le uscite.

Elencare tutti i casi è la regola della [[lez007-verilog-03|Lezione 9]]: un blocco combinatorio deve assegnare le uscite per **ogni** valore degli ingressi, altrimenti la sintesi inserisce una memoria.

---

### 7. Esempio 1: riconoscitore di sequenza, Moore · [[Lez007_Verilog05.pdf#page=23|p. 23]]–[[Lez007_Verilog05.pdf#page=28|28]]

#### Le specifiche · [[Lez007_Verilog05.pdf#page=23|p. 23]]
- Ingresso a **1 bit** (din), uscita a **1 bit** (dout).
- L'uscita vale **1 quando si ricevono 5 uni consecutivi**.
- Se si ricevono **meno di 4 uni** consecutivi e poi uno **0**, la FSM torna nello **stato iniziale**.
- Se si ricevono **4 uni** consecutivi e poi uno **0**, lo stato diventa quello corrispondente a **3 uni** ricevuti.
- Si usa una **macchina di Moore** con **codifica binaria**.

#### La tabella delle transizioni · [[Lez007_Verilog05.pdf#page=24|p. 24]]
Lo stato Sk significa «ho ricevuto k uni consecutivi». L'uscita è 1 solo in S5.

| Ingresso \ Stato / uscita | S0 / 0 | S1 / 0 | S2 / 0 | S3 / 0 | S4 / 0 | S5 / 1 |
| ------------------------- | ------ | ------ | ------ | ------ | ------ | ------ |
| **0**                     | S0     | S0     | S0     | S0     | **S3** | S0     |
| **1**                     | S1     | S2     | S3     | S4     | S5     | S0     |

- Con un 1 si sale di uno stato; con uno 0 si torna a S0.
- L'eccezione è **S4 con 0**, che va in **S3**, come chiedono le specifiche.
- Da S5 si torna in ogni caso a S0.
- **6 stati, quindi 3 bit** (2³ = 8 ≥ 6).

✍️ Appunto: «vedi dove va il cerchietto».

![[lez007e-verilog-p24-es1-tabella.png]]
*p.24: la tabella delle transizioni.*

#### Codifica degli stati e blocco dei registri · [[Lez007_Verilog05.pdf#page=25|p. 25]]
```verilog
module FSM_moore (clk, reset, din, dout);
input clk, reset, din;
output dout;
wire clk, reset, din;
reg dout;

reg [2:0] ac_state, nx_state;     // declare present and next state

parameter [2:0]                   // Binary state coding
  S0=3'b000, S1=3'b001, S2=3'b010, S3=3'b011, S4=3'b100, S5=3'b101;

always @(posedge reset or posedge clk)   // state register
begin
  if (reset)
    ac_state <= S0;
  else
    ac_state <= nx_state;
end
```
- `ac_state` è lo **stato attuale**, `nx_state` lo **stato successivo**: entrambi a 3 bit.
- Il blocco è il **registro di stato**, con il modello della Lezione 9: reset asincrono a S0, altrimenti sul fronte di clock lo stato attuale prende lo stato successivo.

✍️ Appunto: «capisci perché sono reg». `dout`, `ac_state` e `nx_state` sono `reg` perché sono **assegnati dentro blocchi `always`**. Questo vale anche per `nx_state` e `dout`, che in hardware sono **logica combinatoria**: `reg` non vuol dire flip-flop.

#### Blocco dello stato successivo · [[Lez007_Verilog05.pdf#page=26|p. 26]]
```verilog
always @(ac_state, din)           // Moore logic for next state
begin
  case (ac_state)
    S0: nx_state <= (din) ? S1 : S0;
    S1: nx_state <= (din) ? S2 : S0;
    S2: nx_state <= (din) ? S3 : S0;
    S3: nx_state <= (din) ? S4 : S0;
    S4: nx_state <= (din) ? S5 : S3;
    S5: nx_state <= (din) ? S0 : S0;
    default: nx_state <= 3'bxxx;
  endcase
end
```
- È la **funzione F**: un blocco **combinatorio**, sensibile a **tutti** i suoi ingressi (stato attuale e din).
- Ogni riga del case è una **colonna della tabella**: per esempio `S4: (din) ? S5 : S3` significa «da S4, con 1 vai in S5, con 0 vai in S3».
- Il **`default`** copre i codici 110 e 111, che non corrispondono a nessuno stato. Assegna **x**, cioè «non importa»: il sintetizzatore può scegliere il valore che semplifica il circuito.

✍️ Appunto sul default: «**altrimenti non è combinatorio**». Senza default, nei codici non elencati nx_state non verrebbe assegnato, e la sintesi inserirebbe una memoria.

#### Blocco delle uscite · [[Lez007_Verilog05.pdf#page=27|p. 27]]
```verilog
always @(ac_state)                // Moore logic for output
begin
  case (ac_state)
    S0: dout <= 1'b0;
    S1: dout <= 1'b0;
    S2: dout <= 1'b0;
    S3: dout <= 1'b0;
    S4: dout <= 1'b0;
    S5: dout <= 1'b1;
    default: dout <= 1'bx;
  endcase
end
endmodule
```
È la **funzione G** di una Moore: dipende **solo dallo stato**, e infatti nella lista degli eventi c'è solo `ac_state`. L'uscita vale 1 solo in S5.

#### Con 2 blocchi · [[Lez007_Verilog05.pdf#page=28|p. 28]]
Il blocco dei registri e quello dello stato successivo si possono **unire**:
```verilog
reg [2:0] ac_state;               // declare present state

parameter [2:0]                   // Binary state coding
  S0=3'b000, S1=3'b001, S2=3'b010, S3=3'b011, S4=3'b100, S5=3'b101;

always @(posedge reset or posedge clk)   // state register and logic for next state
begin
  if (reset)
    ac_state <= S0;
  else
    case (ac_state)
      S0: ac_state <= (din) ? S1 : S0;
      S1: ac_state <= (din) ? S2 : S0;
      S2: ac_state <= (din) ? S3 : S0;
      S3: ac_state <= (din) ? S4 : S0;
      S4: ac_state <= (din) ? S5 : S3;
      S5: ac_state <= (din) ? S0 : S0;
      default: ac_state <= 3'bxxx;
    endcase
end
```
- Non serve più `nx_state`: il case calcola lo stato successivo e lo assegna **direttamente** al registro, sul fronte di clock.
- Il blocco delle uscite resta quello di p.27.

---

### 8. Esempio 2: lo stesso con una macchina di Mealy · [[Lez007_Verilog05.pdf#page=29|p. 29]]–[[Lez007_Verilog05.pdf#page=32|32]]

#### Tabella e codifica Gray · [[Lez007_Verilog05.pdf#page=29|p. 29]]

| Ingresso \ Stato | S0 | S1 | S2 | S3 | S4 |
|---|---|---|---|---|---|
| **0** | S0 / 0 | S0 / 0 | S0 / 0 | S2 / 0 | S0 / 0 |
| **1** | S1 / 0 | S2 / 0 | S3 / 0 | S4 / 0 | **S0 / 1** |

| Stato | Codice Gray |
|---|---|
| S0 | 000 |
| S1 | 001 |
| S2 | 011 |
| S3 | 010 |
| S4 | 110 |

- La Mealy usa **5 stati** invece di 6: l'uscita 1 si produce **sulla transizione** da S4 con ingresso 1, quindi non serve uno stato S5. È il vantaggio di p.8: meno stati e minore latenza.
- La codifica è **Gray** lungo la sequenza S0 → S1 → S2 → S3 → S4: ogni passo cambia un solo bit (000 → 001 → 011 → 010 → 110).

> ⚠️ Con lo 0 la slide manda **S3 in S2** e **S4 in S0**. Secondo le specifiche dell'esempio 1 («4 uni seguiti da 0 → stato di 3 uni»), con k uni per lo stato Sk ci si aspetterebbe **S3 → S0** e **S4 → S3**. La tabella e il codice di p.31 sono coerenti fra loro, ma non con l'esempio 1.

![[lez007e-verilog-p29-es2-tabella-gray.png]]
*p.29: la tabella della Mealy e la codifica Gray.*

#### Codifica degli stati · [[Lez007_Verilog05.pdf#page=30|p. 30]]
```verilog
module FSM_mealy (clk, reset, din, dout);
input clk, reset, din;
output dout;

wire clk, reset, din;
reg dout;

reg [2:0] ac_state;               // declare present state

parameter [2:0]                   // Gray state coding
  S0=3'b000, S1=3'b001, S2=3'b011, S3=3'b010, S4=3'b110;
```

#### Con 2 blocchi · [[Lez007_Verilog05.pdf#page=31|p. 31]]–[[Lez007_Verilog05.pdf#page=32|32]]
```verilog
always @(posedge reset or posedge clk)   // state register and logic for next state
begin
  if (reset)
    ac_state <= S0;
  else
    case (ac_state)
      S0: ac_state <= (din) ? S1 : S0;
      S1: ac_state <= (din) ? S2 : S0;
      S2: ac_state <= (din) ? S3 : S0;
      S3: ac_state <= (din) ? S4 : S2;
      S4: ac_state <= (din) ? S0 : S0;
      default: ac_state <= 3'bxxx;
    endcase
end

always @(ac_state, din)           // Comb. Mealy logic
begin
  case (ac_state)
    S0, S1, S2, S3: dout <= 1'b0;
    S4: dout <= (din) ? 1'b1 : 1'b0;
    default: dout <= 1'bx;
  endcase
end
endmodule
```
- Il primo blocco è uguale a quello della Moore, con 5 stati e i codici Gray.
- Il blocco delle uscite è la funzione **G di Mealy**: nella lista degli eventi c'è **anche `din`**, perché l'uscita dipende dall'ingresso. In S4 l'uscita **è** l'ingresso: va a 1 appena arriva il quinto 1, nello stesso ciclo.
- `S0, S1, S2, S3:` è una value list con più valori in OR (Lezione 9): in tutti questi stati l'uscita è 0.

---

### 9. FSM con ingressi vettoriali · [[Lez007_Verilog05.pdf#page=33|p. 33]]–[[Lez007_Verilog05.pdf#page=35|35]]

- Gli esempi precedenti hanno un ingresso da 1 bit.
- Con **ingressi vettoriali** la struttura del file Verilog **resta la stessa**: per scegliere fra i possibili valori dell'ingresso si usa un **`case` annidato**.

```verilog
case (ac_state)
  S0: begin
        case (din)
          3'b000 : ac_state <= S2;
          ...
          3'b111 : ac_state <= S0;
          default: ac_state <= S0;
        endcase
      end
  S1: begin
        case (din)
          3'b000 : ac_state <= S3;
          ...
          3'b111 : ac_state <= S1;
          default: ac_state <= S0;
        endcase
      end
  ...
  default: ac_state <= 3'bxxx;
endcase
```
Il case esterno sceglie lo **stato**, quello interno l'**ingresso**: è la tabella delle transizioni letta colonna per colonna.

**Con if-else per la leggibilità (p.35):** quando in uno stato contano solo pochi bit dell'ingresso, si può usare l'operatore condizionale o un if-else invece di elencare tutti i valori.
```verilog
case (ac_state)
  S0: begin
        case ({write, read, error})
          3'b000 : ac_state <= S2;
          3'b001 : ac_state <= S3;
          ...
          3'b111 : ac_state <= S2;
          default: ac_state <= S0;
        endcase
      end
  S1: ac_state <= (read) ? S4 : S0;
  S2: begin
        if (write == 1'b1 & error == 1'b0)
          ac_state <= S5;
        else
          ac_state <= S3;
      end
  S3: ac_state <= ({write, read, error} == 3'b011) ? S2 : S0;
  default: ac_state <= 3'bxxx;
endcase
```
- L'ingresso è la **concatenazione** di tre segnali, `{write, read, error}`.
- In S1 conta solo `read`, in S2 solo `write` ed `error`: basta un `?:` o un if-else, purché **tutti i casi** abbiano uno stato successivo.

> ⚠️ Nella slide c'è `case {write,read,error}` senza le parentesi tonde e `ac state` senza il trattino basso: la sintassi corretta è `case ({write, read, error})` e `ac_state`.

---

### 10. Tolleranza ai guasti · [[Lez007_Verilog05.pdf#page=36|p. 36]]–[[Lez007_Verilog05.pdf#page=37|37]]

#### Gli stati non validi · [[Lez007_Verilog05.pdf#page=36|p. 36]]
- La codifica può lasciare dei **codici non validi**. Negli esempi precedenti c'erano **6 stati su 3 bit**, quindi **2 codici non validi** (110 e 111). Nell'esempio 2, con 5 stati, i codici non validi sono 3.
- Anche questi codici vanno **elencati** nella descrizione Verilog: stato futuro e uscite devono essere definiti **per ogni stato possibile**.
- Negli esempi lo si è fatto con il «non importa»: `default: ac_state <= 3'bxxx;`.

#### Usare gli stati non validi per recuperare un guasto · [[Lez007_Verilog05.pdf#page=37|p. 37]]
- Un **guasto** può portare la FSM in uno stato non valido: un picco o un calo dell'alimentazione, una radiazione, il *crosstalk* fra fili vicini, ecc.
- Se il default è x, da uno stato non valido la macchina potrebbe non uscire più.
- Si può allora usare lo stato non valido come **condizione di guasto**, e **riportare la macchina a uno stato noto**:

```verilog
always @(posedge clk)             // state register and logic for next state
begin
  if (reset)
    ac_state <= idle;             // il reset porta allo stato idle, non al codice 0
  else
    case (ac_state)
      idle:        ac_state <= (ready) ? decision : idle;
      ...
      check_write: ac_state <= (write_OK) ? idle : write;
      default:     ac_state <= idle;    // stati non definiti o non ammessi:
                                        // si torna nello stato idle
    endcase
end
```
- Il `default` non è più «non importa», ma **idle**: da qualunque codice non valido, al fronte successivo la macchina torna in idle.
- Il reset porta allo **stato idle**, che non è necessariamente il codice 000.

> ⚠️ Nella slide alcuni nomi hanno spazi (`ac _state`, `check write`, `write OK`): sono pseudo-codice. In Verilog servono nomi senza spazi, come `check_write` e `write_OK`.

![[lez007e-verilog-p37-fault-tolerance.png]]
*p.37: il default che riporta in idle.*

---

### 11. Esercizio dagli appunti: FSM di controllo di una catena audio · [[Lez007_Verilog05.pdf#page=38|p. 38]]

✍️ La p.38 contiene un esercizio scritto a lezione, segnato come «**da fare per domani**». Il testo completo non c'è: quello che segue è ricostruito dal disegno.

**Il datapath:**
- un segnale entra in un blocco **GAIN** (amplificazione), che si può **saltare** con un multiplexer comandato da **SG**. GAIN ha un'abilitazione **ENG** e un ingresso **G** a 1 bit: «guadagno basso o alto»;
- il segnale passa poi in un blocco **AMP**, che misura la **media dell'ampiezza** e produce **A** a 1 bit: «1 → amplifica»;
- poi un blocco di **riduzione del rumore** (**NR**, *Noise Reduction*), con abilitazione ENG, che si può saltare con un secondo multiplexer comandato da **SNR**;
- un ultimo blocco produce un'informazione **NR** a 1 bit: «se la NR serve oppure no».

**La FSM** controlla la catena. Le **uscite** sono i comandi dei blocchi (SG, SNR, G, …). Per gli **ingressi** gli appunti scrivono «A, SNR», ma le frecce rosse sulle etichette degli archi indicano **A** e **NR**: dal disegno sembrano essere la misura A e l'informazione NR.

**Come scegliere gli stati:** negli appunti «**non esiste una tecnica** per definire gli stati da usare». «Spesso funziona: **valutare i casi delle uscite e associarli ad uno stato**». Gli stati disegnati sono:
- **SPASSIVO:** «tutto disattivato»;
- **SNRONLY:** solo la riduzione del rumore;
- **SGAINONLY_G0** e **SGAINONLY_G1:** solo il guadagno, basso o alto;
- **SALL_G0** e **SALL_G1:** guadagno e riduzione del rumore insieme, con guadagno basso o alto.

Gli archi sono etichettati con coppie di bit (0/0, 0/1, 1/0, 1/1). Le frecce rosse sulla prima etichetta indicano che il primo bit è **A** e il secondo **NR**: sono i valori degli ingressi che fanno scattare la transizione. I singoli archi del grafo non sono abbastanza leggibili per essere trascritti con certezza.

![[lez007e-verilog-p38-appunti-catena-audio.png]]
*Appunti p.38: la catena GAIN – AMP – NR con i multiplexer di bypass.*

![[lez007e-verilog-p38-appunti-grafo-fsm.png]]
*Appunti p.38: la FSM con i sei stati e gli archi etichettati con A e NR.*

---

### Domande da esame

- Che cos'è una FSM: dinamica, discreta, invariante; numero finito di ingressi, uscite e stati.
- Moore e Mealy: da cosa dipendono le uscite; dove si scrivono le uscite nel grafo e nella tabella.
- Moore contro Mealy: stati, memoria, latenza, glitch.
- Struttura hardware: registro di stato, funzioni F e G.
- Il problema della Mealy (anello combinatorio) e la soluzione con le uscite sincrone.
- Le codifiche degli stati: binaria, one-hot, zero-one-hot, Gray, output coding; perché influenzano la potenza.
- FSM in Verilog: parametri per gli stati, descrizione a 3 e a 2 blocchi, elencare tutti i casi, il default a x.
- Scrivere tabella e codice del riconoscitore di sequenza, in versione Moore e Mealy.
- Ingressi vettoriali con case annidati.
- Stati non validi e tolleranza ai guasti.

_Aggiornato: 2026-10-19 — ingest iniziale_

## Lezione 12 — Interconnessioni

*Fonte: Lez008-interconnessioni.pdf (1-88 pagine).*

> PDF: Lez008-interconnessioni.pdf (88 pagine: slide numerate da 1 a 79 più pagine di appunti a mano ✍️ del docente, alle pp. 2, 3, 25, 37, 38, 52, 56, 76 e 78). Le slide stampate hanno un numero inferiore di 2–9 rispetto alla pagina del PDF; qui si cita sempre la pagina del PDF. Le figure estratte sono in `raw/assets/lez008-interconnessioni-p*`.

Fin qui le porte sono state dimensionate con l'**electrical e logical effort** ([[lez005-effort]]) supponendo il filo ideale. La lezione toglie questa ipotesi: i fili hanno **capacità e resistenza parassite**, che si calcolano dalla geometria, si modellano (Elmore), si riducono con i **ripetitori**, e creano **disturbi** (crosstalk) che cambiano anche i ritardi. Chiude con lo **scaling** delle interconnessioni.

**Simboli.** $L$, $W$, $H$: lunghezza, larghezza e spessore della linea; $T$ (nelle slide, a volte $t$): distanza dal piano sottostante; $C'$, $C''$: costanti di tecnologia (capacità per unità di area e di perimetro); $R_\square$: resistenza di strato; $R_T$, $C_T$: resistenza e capacità totali della linea; $R_{driver}$ ($R_d$): resistenza switch-level del driver; $C_L$: capacità del carico; $K$: numero di tratti con ripetitori; $C_C$, $C_G$, $r=C_C/C_G$: capacità di crosstalk, del fan-out e loro rapporto; $x$, $y$: fattori di scaling.

---

### 0. Dagli effort ai fili (appunti a mano, pp. 2–3) ✍️

La prima pagina di appunti collega la lezione a [[lez005-effort]]:
- con il metodo a effort, $t_p = t_{p0}\,g\,h$ (**effort logico** $g$ × **effort elettrico** $h$); la capacità d'uscita di una porta pilotata, dimensionata rispetto all'invertitore simmetrico ad area minima, è $C_{out} = C_{g0}\cdot \text{size}\cdot g_{NAND}$ (esempio: un invertitore $2\times$ che pilota una NAND $3\times$);
- **questo è vero se il filo è ideale**: se il filo ha un effetto capacitivo, nel carico va aggiunta la capacità dell'interconnessione, $C_{out} = C_{g0}\cdot \text{size}\cdot g + C_x$;
- l'**interconnessione aggiunge capacità e resistenze parassite**: $W$ e $L$ sono gradi di libertà del progettista, $H$ è fissato dal processo (disegno in sezione con le capacità d'area e di bordo verso il substrato, sopra l'ossido); la capacità segue $C = \varepsilon_0 A_c/d$;
- oltre all'effetto capacitivo c'è quello **resistivo**: $R = \rho\,L/S$ ($S$ = sezione del conduttore);
- nella rete di pull-down il MOS si considera una **resistenza** $R_{MOS}$ e il filo una $R_{int}$ in serie: **se $R_{int} \ll R_{MOS}$ la si può trascurare**;
- richiamo: $t_{p0} = 0.69\,R_0C_{g0}$, quindi $R_0 = t_{p0}/(0.69\,C_{g0})$ è la resistenza di una qualsiasi porta dimensionata per essere equivalente all'invertitore simmetrico ad area minima;
- il filo reale (capacità verso il substrato e resistenza) si approssima con un **modello molto semplificato**, un resistore con un condensatore; risolverlo esattamente richiederebbe un'analisi differenziale.

La pagina successiva (p.3) aggiunge che oltre alla capacità c'è l'**effetto induttivo**, che dipende dallo spessore dei fili e dentro il chip è trascurabile.

#### La capacità di gate · [[Lez008-interconnessioni.pdf#page=9|p. 9]]
Si ottiene facilmente dalle dimensioni dei MOS: $C_g = W\,L\,C'_{ox}$, con $C'_{ox}=\varepsilon_{ox}/t_{ox}$.

#### L'estrazione dei parametri · [[Lez008-interconnessioni.pdf#page=8|p. 8]], [[Lez008-interconnessioni.pdf#page=14|p. 14]]–[[Lez008-interconnessioni.pdf#page=17|17]]
Le slide mostrano l'estrazione della capacità da strutture di test: il calcolo dei parassiti nelle **strutture di test** produce un **file di tecnologia** (operazione onerosa, fatta una sola volta); i programmi di estrazione circuitale usano poi tabelle e regole per ottenere i parassiti dalla geometria delle interconnessioni.

---

### 1. Le interconnessioni: parametri parassiti · [[Lez008-interconnessioni.pdf#page=1|p. 1]]–[[Lez008-interconnessioni.pdf#page=18|18]]

#### Perché contano · [[Lez008-interconnessioni.pdf#page=2|p. 2]]–[[Lez008-interconnessioni.pdf#page=5|5]]
- Negli schemi logici i collegamenti sono **ideali**. In realtà sono layer fisici con **resistenza e capacità parassite**, che possono influenzare significativamente le prestazioni.
- I collegamenti sono linee di **metal**, separate da strati di **ossido**; le **vie** collegano livelli diversi. Le tecnologie attuali hanno **oltre 10 livelli** di metal.

![[lez008-interconnessioni-p6-layers-intel-65nm.png]]
*p.6: i livelli di interconnessione del processo Intel 65 nm.*

#### Quali parassiti · [[Lez008-interconnessioni.pdf#page=7|p. 7]]
- Capacità, resistenze e induttanze.
- **L'induttanza si può quasi sempre trascurare** nei circuiti digitali: le interconnessioni sono così brevi che il suo effetto è ininfluente. ✍️ (p.3) Dipende dallo spessore dei fili, quindi dentro il chip è trascurabile.
- **L'effetto di R e C diventa sempre più rilevante con lo scaling.**

#### Capacità di una linea · [[Lez008-interconnessioni.pdf#page=10|p. 10]]–[[Lez008-interconnessioni.pdf#page=12|12]]
Linea di lunghezza $L$, larghezza $W$, spessore $H$, a distanza $T$ dal piano sottostante (substrato o un altro metal). $W$ e $L$ le sceglie il progettista; $T$ dipende dalla tecnologia e dal livello di metal.
- **Capacità d'area**, come un condensatore piano: $C_1 = \varepsilon WL/T = C'A$.
- **Capacità di bordo**, perché lo spessore $H$ non è trascurabile: $C_2 \propto 2WH + 2LH = p\,H$ (p.11), cioè è **proporzionale all'area delle facce laterali**, non uguale. Il fattore di proporzionalità è una costante di tecnologia $k$ (capacità per unità di area, F/µm²), quindi $C_2 = k\,H\,p = C''p$ con $C'' = kH$ (F/µm) e $p$ perimetro. $2WH + 2LH$ è un'area, non una capacità.
- **Totale:** $C = C'A + C''p$. $C'$ e $C''$ dipendono dal layer e da quello sottostante.
- Per $L \gg W$:
$$C = C'WL + 2C''(W+L) \approx (C'W + 2C'')\,L = C_L\,L$$
Si parla quindi di **capacità per unità di lunghezza**.

![[lez008-interconnessioni-p12-capacita-area-perimetro.png]]
*p.12: capacità d'area e capacità di bordo.*

#### Capacità fra linee adiacenti · [[Lez008-interconnessioni.pdf#page=13|p. 13]]–[[Lez008-interconnessioni.pdf#page=17|17]]
- Due linee affiancate sullo stesso layer hanno una capacità **laterale**, proporzionale a $L/d$. Spesso è **la componente predominante**, specialmente per i livelli alti (metal 7, 8).
- In pratica la struttura è molto più complessa: la capacità fra due linee dipende anche dai layer sopra e sotto.
- Il calcolo esatto è molto oneroso, quindi si fa un'**estrazione basata su regole**:
  - si pre-caratterizza la tecnologia una sola volta, calcolando le capacità di alcune configurazioni rappresentative;
  - si memorizzano in tabelle;
  - delle regole permettono di estrapolare i valori per le geometrie reali.

![[lez008-interconnessioni-p13-capacita-laterale.png]]
*p.13: la capacità fra linee adiacenti.*

#### Resistenza · [[Lez008-interconnessioni.pdf#page=19|p. 19]]–[[Lez008-interconnessioni.pdf#page=20|20]]
$$R = \rho\,\frac{L}{HW} = R_\square\,\frac{L}{W}$$
- $R_\square = \rho/H$ è la **resistenza di strato** (*sheet resistance*), in Ω per quadrato. Due conduttori con lo stesso rapporto $L/W$ hanno la stessa resistenza.
- Anche le **vie** hanno una resistenza: spesso se ne mettono **più in parallelo** per ridurla.

![[lez008-interconnessioni-p19-resistenza-sheet.png]]
*p.19: la resistenza di strato.*

---

### 2. Modelli e calcolo del ritardo dei fili · [[Lez008-interconnessioni.pdf#page=21|p. 21]]–[[Lez008-interconnessioni.pdf#page=41|41]]

#### I modelli · [[Lez008-interconnessioni.pdf#page=22|p. 22]]–[[Lez008-interconnessioni.pdf#page=24|24]]
Si può rappresentare un filo come:
- ideale, senza parassiti;
- capacità concentrata;
- R e C concentrate;
- R e C distribuite.

Il filo si divide in segmenti, e per ogni segmento si calcolano R e C. Si vuole il ritardo fra l'ingresso del driver e gli ingressi del fan-out. Il driver si rappresenta con la sua resistenza switch-level $R_n$; ogni capacità di nodo include anche gli ingressi delle porte collegate. ✍️ (p.24) Risolvere il circuito esatto è un problema differenziale con tante variabili quante capacità, quindi si preferisce un modello semplificato.

![[lez008-interconnessioni-p22-modelli.png]]
*p.22: i modelli del filo.*

#### L'Elmore delay · [[Lez008-interconnessioni.pdf#page=25|p. 25]]–[[Lez008-interconnessioni.pdf#page=27|27]]
Si approssima la dinamica verso un nodo d'uscita come quella di un **semplice circuito RC**, con una sola costante di tempo:
$$\tau_i = \sum_k C_k\,R_{k,i},\qquad t_{p,i} \approx 0.69\,\tau_i$$
- $R_{k,i}$ è la **resistenza in comune** fra il cammino dal nodo d'uscita $i$ a massa e il cammino dal nodo $k$ a massa (con il nodo d'ingresso a massa);
- $R_{k,i} = R_{i,k}$.

Esempio della slide (rete ad albero, uscita nel nodo 4):
$$\tau_4 = C_1R_1 + C_2R_1 + C_3(R_1+R_3) + C_4(R_1+R_3+R_4) + C_5(R_1+R_3)$$
Per un'altra uscita (il nodo 2) la costante cambia:
$$\tau_2 = C_1R_1 + C_2(R_1+R_2) + C_3R_1 + C_4R_1 + C_5R_1$$

![[lez008-interconnessioni-p28-elmore.png]]
*p.28: l'Elmore delay.*

#### La linea distribuita · [[Lez008-interconnessioni.pdf#page=28|p. 28]]–[[Lez008-interconnessioni.pdf#page=32|32]]
Una linea di lunghezza $L$, pilotata da un generatore ideale e aperta all'altro estremo, si divide in $n$ segmenti con resistenza $r\Delta L$ e capacità $c\Delta L$. Applicando Elmore all'ultimo nodo:
$$\tau = \sum_{j=1}^{n} c\Delta L\;j\,r\Delta L = \frac{n(n+1)}{2}\,rc\,\Delta L^2 \approx \frac12\,R_TC_T$$
con $R_T$ e $C_T$ resistenza e capacità **totali** della linea. È il **ritardo intrinseco** della linea.

Si può sostituire la linea con un **modello a T** o a **π**, equivalenti per Elmore (p.30).

![[lez008-interconnessioni-p33-modelli-t-pi.png]]
*p.33: modelli a T e a π.*

**Il ritardo cresce con il quadrato della lunghezza (p.32).** A $W$ fissata:
- $C_T = (C'W + 2C'')\,L$;
- $R_T = \rho L/W$;
- quindi $R_TC_T = \rho\,(C' + 2C''/W)\,L^2$.

#### Un filo fra due porte · [[Lez008-interconnessioni.pdf#page=33|p. 33]]–[[Lez008-interconnessioni.pdf#page=36|36]]
Driver con resistenza $R_{driver}$, linea ($R_T$, $C_T$) a π, carico $C_L$:

> 🧮 $$\tau_{eq} = C_LR_{driver} + C_LR_T + C_TR_{driver} + \frac{C_TR_T}{2} = C_LR_{driver}\left(1 + \frac{C_T}{C_L} + \frac{R_T}{R_{driver}} + \frac12\,\frac{R_T}{R_{driver}}\,\frac{C_T}{C_L}\right)$$

| Termine | Significato |
|---|---|
| $C_LR_{driver}$ | il ritardo **senza** filo |
| $C_TR_{driver}$ | il filo come **sola capacità** in più |
| $C_LR_T$ | **effetto resistivo** della linea sul carico a fine linea, indipendente dal driver |
| $\frac12R_TC_T$ | **ritardo intrinseco** della linea, indipendente dal driver |

✍️ (p.33) Il ritardo intrinseco è un termine che non si può eliminare in alcun modo: non dipende dal circuito che si sta progettando. ✍️ (p.38) Per considerare trascurabili $R_T$ e $C_T$ rispetto a $R_{driver}$ e $C_L$, i rapporti devono essere inferiori al **20 %**.

![[lez008-interconnessioni-p36-linea-fra-gates.png]]
*p.36: il filo fra due porte e il circuito equivalente.*

![[lez008-interconnessioni-p41-modelli-tau-eq.png]]
*p.41: i modelli e il significato dei termini di $\tau_{eq}$.*

---

### 3. Esempi numerici con i fili · [[Lez008-interconnessioni.pdf#page=42|p. 42]]–[[Lez008-interconnessioni.pdf#page=53|53]]

Parametri comuni: $R_\square$ = 0.1 Ω/□, $W$ = 40 nm, capacità 0.2 fF/µm; $C_{go}$ = 0.36 fF, $t_{p0}$ = 1.8 ps, $R_N$ = 7.1 kΩ.

#### Esempio 1: fili corti · [[Lez008-interconnessioni.pdf#page=42|p. 42]]–[[Lez008-interconnessioni.pdf#page=44|44]]
- Prima linea, 4 µm: $R = 0.1 \times 4/0.04 = 10$ Ω, $C = 0.8$ fF.
- Seconda linea, 3 µm: $R = 7.5$ Ω, $C = 0.6$ fF.
- La resistenza della linea è **trascurabile** rispetto a quella del driver: basta la sola capacità.

Ritardi con il metodo a effort, aggiungendo il filo al carico:
- invertitore 1x che pilota una NAND 2x ($2\cdot\frac43C_{go}$) e il filo: $t_{p1} = 1.8\cdot(0.96 + 0.8)/0.36 = 8.8$ ps;
- NAND 2x che pilota un invertitore 2x ($2C_{go}$) e il filo: $t_{p2} = 1.8\cdot\frac43\cdot(0.72 + 0.6)/0.96 = 3.3$ ps.

#### Esempio 2: fili lunghi · [[Lez008-interconnessioni.pdf#page=45|p. 45]]–[[Lez008-interconnessioni.pdf#page=50|50]]
Una NAND 6x pilota due linee che partono dalla sua uscita:
- una orizzontale di 160 µm verso una NOR 2x, la cui uscita Q ha un carico $C_A$ = 4 fF;
- una verticale di 120 µm verso un invertitore 2x, la cui uscita S ha un carico $C_B$ = 5 fF.
- Linea da 160 µm: $R = 400$ Ω, $C = 32$ fF. Linea da 120 µm: $R = 300$ Ω, $C = 24$ fF.
- Driver: $R_{6x} = R_N/6 \approx 1200$ Ω. Carichi: $C_{Qin} = 2C_{go}\cdot\frac53 = 1.2$ fF, $C_{Sin} = 2C_{go} = 0.72$ fF.
- Qui la resistenza delle linee è **confrontabile** con quella del driver: si usano i modelli a π e l'Elmore delay.

| Uscita | Fino all'ingresso della porta | Porta finale | Totale |
|---|---|---|---|
| Q | $t_{Qin}$ = 52.7 ps | $t_Q$ = 9.9 ps | **62.6 ps** |
| S | $t_{Sin}$ = 50.6 ps | $t_S$ = 12.4 ps | **63 ps** |

Il filo pesa molto più delle porte.

![[lez008-interconnessioni-p49-esempio2-ritardi.png]]
*p.49: i ritardi dell'esempio 2.*

#### Esempio 3: una linea lunga fra due invertitori 10x · [[Lez008-interconnessioni.pdf#page=51|p. 51]]–[[Lez008-interconnessioni.pdf#page=53|53]]
Linea di 280 µm: $R_T = 700$ Ω, $C_T = 56$ fF. $R_{driver} = R_N/10 = 710$ Ω, $C_L = 10C_{go} = 3.6$ fF.
$$\tau_{eq} = 3.6\ \text{fF} \times 710\ \Omega\left(1 + \frac{56}{3.6} + \frac{700}{710} + \frac12\cdot\frac{700}{710}\cdot\frac{56}{3.6}\right) = 64.4\ \text{ps},\qquad t_p = 0.69\,\tau_{eq} = 44.5\ \text{ps}$$

- È **molto maggiore del FO4** (7.1 ps). ✍️ (p.52) Se il solo filo introduce un ritardo di diversi FO4, è un grave collo di bottiglia, visto che un periodo di clock vale 15–20 FO4.
- Con una linea **10 volte più lunga** (2.8 mm, fra due punti lontani del chip): $\tau_{eq} = 2.38$ ns, $t_p = 1.65$ ns.
- Si potrebbero usare invertitori più grandi, ma il ritardo **non scende mai sotto il ritardo intrinseco** della linea, $\frac12R_TC_T = 1.96$ ns: è un **limite invalicabile**.

---

### 4. I ripetitori · [[Lez008-interconnessioni.pdf#page=54|p. 54]]–[[Lez008-interconnessioni.pdf#page=62|62]]

#### L'idea · [[Lez008-interconnessioni.pdf#page=54|p. 54]]
Il ritardo intrinseco cresce con il **quadrato** della lunghezza. Conviene allora **spezzare la linea** con invertitori intermedi, i **ripetitori**: il ritardo della linea diminuisce, ma si aggiungono i ritardi dei ripetitori.

✍️ (p.56) Il ripetitore è un componente **attivo**: interrompe il percorso resistivo continuo, quindi i driver sono indipendenti e il ritardo totale è la somma dei ritardi dei tratti.

#### Dimezzare la linea · [[Lez008-interconnessioni.pdf#page=55|p. 55]]–[[Lez008-interconnessioni.pdf#page=57|57]]
Con un ripetitore a metà (uguale al driver), il ritardo è quello di due stadi uguali con mezza linea ciascuno. Il confronto dà:
$$\tau_{finale} - \tau_{iniziale} = R_{driver}C_L - \frac{R_TC_T}{4}$$

**Il ripetitore conviene se il ritardo intrinseco della linea è almeno il doppio del ritardo senza interconnessione**, cioè se $\frac12R_TC_T > 2\,R_{driver}C_L$.

![[lez008-interconnessioni-p57-repeater-dimezzare.png]]
*p.57: la condizione di convenienza.*

#### $K$ ripetitori · [[Lez008-interconnessioni.pdf#page=58|p. 58]]–[[Lez008-interconnessioni.pdf#page=59|59]]
Dividendo la linea in $K$ parti uguali:
$$\tau_{tot} = K\left[R_{driver}\left(\frac{C_T}{K} + C_L\right) + \frac{R_T}{K}\left(C_L + \frac{C_T}{2K}\right)\right] = R_{driver}C_T + R_TC_L + K\,R_{driver}C_L + \frac{R_TC_T}{2K}$$

Ponendo $d\tau_{tot}/dK = 0$:

> 🧮 $$K^* = \sqrt{\frac{R_TC_T}{2\,R_{driver}C_L}},\qquad \tau^*_{tot} = R_{driver}C_T + R_TC_L + 2\sqrt{\frac{R_{driver}C_L\,R_TC_T}{2}}$$

**Con il numero ottimo di ripetitori il ritardo cresce linearmente con $L$**: $R_TC_T$ è sotto radice, e gli altri termini sono già lineari.

![[lez008-interconnessioni-p59-repeaters-k-ottimo.png]]
*p.59: il numero ottimo di ripetitori.*

#### Gli esempi · [[Lez008-interconnessioni.pdf#page=60|p. 60]]–[[Lez008-interconnessioni.pdf#page=61|61]]

| Linea | Senza ripetitori | Ritardo intrinseco | $K^*$ | Con ripetitori |
|---|---|---|---|---|
| 280 µm | 44.5 ps | $0.69\cdot\frac12R_TC_T$ = 13.5 ps ≫ $2t_{p0}$ (3.6 ps) | 2.8 → 3 | **38.9 ps**: riduzione poco rilevante |
| 2.8 mm | 1.65 ns | — | 27.7 → 28 | **389 ps**: riduzione significativa |

Il ritardo senza linea è $t_{p0}$ = 1.8 ps, perché un invertitore 10x pilota un invertitore 10x.

#### Osservazioni · [[Lez008-interconnessioni.pdf#page=62|p. 62]]
- Usare il **modello più semplice** compatibile con la precisione richiesta.
- **Le capacità hanno un ruolo fondamentale** e quasi mai si possono trascurare.
- **Le resistenze contano** quando sono confrontabili con quella del driver: le **interconnessioni globali**.
- **Caso particolare: la distribuzione del clock.** Qui le resistenze sono fondamentali, perché un ritardo sul clock, che sincronizza tutto il sistema, può causare errori di timing (v. [[lez009-clock]]).

---

### 5. Disturbi: il crosstalk · [[Lez008-interconnessioni.pdf#page=63|p. 63]]–[[Lez008-interconnessioni.pdf#page=78|78]]

Il **crosstalk** è dovuto all'**accoppiamento capacitivo** fra due interconnessioni adiacenti. Ha due effetti:
1. **disturbi** (commutazioni spurie): una transizione sulla linea **aggressore** provoca una commutazione spuria sulla linea **vittima**, che era ferma;
2. **variazione dei ritardi**: i ritardi su una linea cambiano se le linee vicine commutano insieme.

![[lez008-interconnessioni-p64-crosstalk.png]]
*p.64: aggressore e vittima.*

#### Vittima flottante · [[Lez008-interconnessioni.pdf#page=65|p. 65]]–[[Lez008-interconnessioni.pdf#page=66|66]]
Il nodo vittima è **flottante** quando non è collegato attivamente a nessuna sorgente di tensione, né all'alimentazione né a massa. Succede nei **circuiti dinamici**: il livello logico è mantenuto solo dalla capacità del nodo. Esempio: un **latch dinamico** con clock in memorizzazione, con il dato salvato su $C_Y$ (lo stesso latch dinamico di [[lez006-latch-registri]]).

Una commutazione $\Delta V_X$ dell'aggressore si ripartisce su un **partitore capacitivo**:
$$\Delta V_Y = \frac{C_{XY}}{C_Y + C_{XY}}\,\Delta V_X$$

**Il livello logico della vittima viene alterato in modo irreversibile.** Le logiche dinamiche sono molto sensibili al crosstalk, e per questo **si evitano nelle strutture a celle standard**: il routing automatico non permette di controllare con precisione il crosstalk sui nodi flottanti.

![[lez008-interconnessioni-p66-crosstalk-flottante.png]]
*p.66: il partitore capacitivo sul nodo flottante.*

#### Vittima pilotata · [[Lez008-interconnessioni.pdf#page=67|p. 67]]–[[Lez008-interconnessioni.pdf#page=68|68]]
Se la vittima è pilotata da una porta, il driver **riporta il nodo** al suo valore: il disturbo è **transitorio**. Con $R_X$ e $R_Y$ resistenze equivalenti di aggressore e vittima:
- l'ampiezza del disturbo $\Delta V_Y$ è tanto maggiore quanto **più rapida** è la commutazione dell'aggressore;
- è tanto minore quanto **più piccola è $R_Y$**;
- il transitorio si estingue con costante di tempo $\tau_Y = R_Y\,(C_Y + C_{XY})$.

![[lez008-interconnessioni-p68-crosstalk-pilotato.png]]
*p.68: la vittima pilotata.*

#### Come limitarlo · [[Lez008-interconnessioni.pdf#page=69|p. 69]]–[[Lez008-interconnessioni.pdf#page=71|71]]
- **Evitare le logiche dinamiche**; se ci sono, proteggere i nodi flottanti dal passaggio di linee aggressori.
- Rendere i **tempi di salita e discesa** più grandi possibile; questo però **peggiora i ritardi**.
- Evitare che due linee corrano **parallele e vicine** per lunghi tratti.
- Usare **linee o strati di schermo**: fra due linee adiacenti, o fra due linee sovrapposte, si inserisce una linea (o uno strato) a potenziale costante, massa o alimentazione. Le capacità di crosstalk diventano **capacità verso massa**. Il prezzo è più area e più risorse di routing.
- Usare tecniche di **cancellazione**, come gli **staggered repeaters**: con ripetitori sfalsati, ogni segmento della vittima vede sia un fronte di salita sia uno di discesa dell'aggressore. La cancellazione non è perfetta, per i ritardi lungo i segmenti, ma il crosstalk diminuisce.

![[lez008-interconnessioni-p70-schermatura.png]]
*p.70: linee e strati di schermo.*

![[lez008-interconnessioni-p71-staggered-repeaters.png]]
*p.71: i ripetitori sfalsati.*

#### Crosstalk e ritardi · [[Lez008-interconnessioni.pdf#page=72|p. 72]]–[[Lez008-interconnessioni.pdf#page=77|77]]
Tre linee adiacenti; ognuna ha la capacità $C_G$ del fan-out, e fra linee vicine c'è la capacità di crosstalk $C_C$. Si guarda la linea centrale, pilotata da una resistenza $R$, e si definisce $r = C_C/C_G$.

| Linea vicina | Tensione ai capi di $C_C$ | Effetto |
|---|---|---|
| commuta **nello stesso verso** | nulla | $C_C$ **non conta** |
| **ferma** | varia come quella di $C_G$ | $C_C$ si **somma** a $C_G$ |
| commuta **in verso opposto** | varia del **doppio** | $C_C$ conta **due volte** |

Per esempio:
- entrambe le vicine nello stesso verso: $t_p = 0.69\,RC_G = t_{p0}$;
- una vicina ferma: $t_p = 0.69\,R\,(C_C + C_G) = t_{p0}\,(1+r)$;
- una vicina opposta: $t_p = 0.69\,R\,(2C_C + C_G) = t_{p0}\,(1+2r)$.

✍️ (p.76) Nel caso opposto la tensione su $C_C$ varia di $V_{DD} - (-V_{DD}) = 2V_{DD}$, quindi la carica da fornire è $Q = V_{DD}\,(2C_C + C_G)$.

**In generale** $t_p = t_{p0}\,g$, con:

| bit $k-1$ | bit $k$ | bit $k+1$ | $g$ |
|---|---|---|---|
| ↑ | ↑ | ↑ | 1 |
| ↑ | ↑ | — | $1+r$ |
| ↑ | ↑ | ↓ | $1+2r$ |
| — | ↑ | — | $1+2r$ |
| — | ↑ | ↓ | $1+3r$ |
| ↓ | ↑ | ↓ | $1+4r$ |

- Per il **ritardo massimo** si usa il caso peggiore, $t_p = t_{p0}\,(1+4r)$.
- Per il **ritardo minimo**, $t_p = t_{p0}$.

✍️ (p.77) Il ritardo dipende dinamicamente dalle commutazioni delle linee vicine, quindi non si può calcolare in modo sistematico; e si stanno considerando solo le linee di lato, non quelle sopra e sotto. ✍️ (p.78) Il crosstalk potrebbe provocare un ritardo sul clock che invaliderebbe la funzionalità del circuito.

![[lez008-interconnessioni-p77-crosstalk-tabella.png]]
*p.77: il fattore di ritardo in funzione delle commutazioni vicine.*

---

### 6. Lo scaling delle interconnessioni · [[Lez008-interconnessioni.pdf#page=79|p. 79]]–[[Lez008-interconnessioni.pdf#page=88|88]]

Con lo scaling le dimensioni si riducono di un fattore $x > 1$. Le interconnessioni si dividono in tre classi:
- **locali:** collegano porte vicine; la loro lunghezza si riduce di $x$;
- **intermedie:** collegano sottosistemi diversi; per l'aumento di complessità la loro lunghezza **resta costante**;
- **globali:** la loro lunghezza **cresce** di un fattore $y$.

Considerando solo la capacità per unità di area (p.83), con $W$, $H$, $t$ ridotti di $x$:

| | Locali | Intermedie | Globali |
|---|---|---|---|
| $W$, $H$, $t$ | $1/x$ | $1/x$ | $1/x$ |
| $L$ | $1/x$ | 1 | $y$ |
| $R = \rho L/(WH)$ | $x$ | $x^2$ | $x^2y$ |
| $C = \varepsilon WL/t$ | $1/x$ | 1 | $y$ |
| **$RC$** | **1** | **$x^2$** | **$x^2y^2$** |

**Lo scaling rende più veloci le porte, ma può aumentare il ritardo dei fili**, soprattutto di quelli globali (p.84). I rimedi:
- materiali con **resistenza di strato minore**: dall'alluminio al **rame**;
- isolanti con **costante dielettrica ridotta** (*low-k*);
- **scaling selettivo.**

#### Non ridurre lo spessore $H$ · [[Lez008-interconnessioni.pdf#page=85|p. 85]]–[[Lez008-interconnessioni.pdf#page=87|87]]

| | Locali | Intermedie | Globali |
|---|---|---|---|
| $R$ | 1 | $x$ | $xy$ |
| $C$ | $1/x$ | 1 | $y$ |
| **$RC$** | **$1/x$** | **$x$** | **$xy^2$** |

Il ritardo diminuisce, soprattutto per le linee globali, ma ci sono effetti negativi:
- aumentano le **capacità di crosstalk**, perché le linee sono più alte e più vicine;
- le **capacità perimetrali** pesano di più.

**Scaling selettivo:** $H$ si mantiene costante solo per i **livelli di metal superiori** (per esempio metal 5 e 6), dedicati alle interconnessioni globali. Questi livelli hanno:
- **resistenza di strato minore**;
- **maggiori capacità di crosstalk**;
- regole di progetto meno aggressive su dimensioni e distanze minime.

![[lez008-interconnessioni-p87-scaling-selettivo.png]]
*p.87: lo scaling selettivo.*

---

---

### 7. Appunti e integrazioni sugli esempi ✍️ 🧩

#### La derivazione di $\tau_{eq}$ con il modello a π (p.37, appunti) ✍️
Sul modello a π, con $C_T/2$ all'ingresso (vede solo $R_{driver}$) e $C_L + C_T/2$ all'uscita (vede $R_{driver}+R_T$), l'Elmore delay dà:
$$\begin{aligned}
\tau_{eq} &= \left(C_L + \tfrac{C_T}{2}\right)(R_{driver}+R_T) + \tfrac{C_T}{2}R_{driver} && \text{Elmore sul π}\\
&= C_LR_{driver} + C_LR_T + \tfrac{C_T}{2}R_{driver} + \tfrac{C_T}{2}R_T + \tfrac{C_T}{2}R_{driver} && \text{prodotto}\\
&= C_LR_{driver} + C_LR_T + C_TR_{driver} + \tfrac{C_TR_T}{2} && \text{sommo i due }\tfrac{C_T}{2}R_{driver}
\end{aligned}$$
Gli appunti sottolineano che il blocco ($R_T$, $C_T$) **non** è equivalente a $R_T$ con tutta $C_T$ in coda, ma a $R_T$ con $C_T/2$ su ciascun lato: è il motivo per cui compare il fattore $\tfrac12$ in $C_TR_T/2$. Normalizzando rispetto a $R_{driver}C_L$, il termine $1$ è il **ritardo ideale** (senza resistenze e capacità parassite), $C_T/C_L$ l'**effetto della sola capacità** (il driver deve caricare e scaricare sia $C_L$ sia $C_T$), $R_T/R_{driver}$ l'**effetto resistivo** della linea rispetto al driver, e l'ultimo termine il **ritardo intrinseco** dell'interconnessione, che **non si può eliminare in alcun modo** perché è indipendente dal circuito che si progetta.

#### Il passo dell'Elmore delay (p.25, appunti) ✍️
Per capire la «resistenza condivisa» si considera la carica del nodo 1 ($C_1$): passa sia per $R_D$ sia per $R_1$, quindi
$$\frac{V_1}{R_1+R_D} = i_1 = C_1\frac{dV_1}{dt}\;\Rightarrow\; V_1 = C_1(R_1+R_D)\frac{dV_1}{dt}\quad (\tau_1 = C_1(R_1+R_D))$$
(i segni sono quelli degli appunti: $V_1 = \tau_1\,dV_1/dt$, da cui $dt = \tau_1\,dV_1/V_1$). Il contributo di $C_1$ alla costante di tempo del nodo d'uscita è $C_1$ per la **resistenza che il suo cammino ha in comune** con quello dell'uscita.

#### Verifiche 🧩
> 🧩 **Convenienza di un ripetitore a metà linea.** Dalla formula con $K$ tratti, $\tau(K) = R_{driver}C_T + R_TC_L + K\,R_{driver}C_L + \frac{R_TC_T}{2K}$ (p.58), si ha $\tau(2)-\tau(1) = R_{driver}C_L - \frac{R_TC_T}{4}$ (p.57); il ripetitore conviene quando questa differenza è negativa, cioè $\frac12R_TC_T > 2R_{driver}C_L$.

> 🧩 **Numero ottimo.** $\frac{d\tau}{dK} = R_{driver}C_L - \frac{R_TC_T}{2K^2} = 0 \Rightarrow K^* = \sqrt{R_TC_T/(2R_{driver}C_L)}$ (p.59). Nei due esempi: $K^*=\sqrt{700\cdot56/(2\cdot710\cdot3.6)}\approx 2.8$ e $\sqrt{7000\cdot560/(2\cdot710\cdot3.6)}\approx27.7$, arrotondati a 3 e 28. Con $K^*$ i due termini $K R_{driver}C_L$ e $R_TC_T/(2K)$ valgono entrambi $\sqrt{R_{driver}C_L R_TC_T/2}$, da cui il $2\sqrt{\cdot}$ di $\tau^*_{tot}$.

> 🧩 **Esempio 3, numeri.** $R_T = R_\square L/W = 0.1\cdot280/0.04 = 700\ \Omega$; $C_T = 0.2\ \text{fF/µm}\cdot280\ \text{µm}=56$ fF; $R_{driver}=R_N/10=710\ \Omega$; $C_L = 10C_{go}=3.6$ fF.

#### Altre note a mano (pp. 38, 52, 54, 56, 60, 76, 78) ✍️
Queste pagine contengono annotazioni a mano sullo stesso contenuto delle slide vicine: soglia del 20 % per trascurare $R_T$ e $C_T$; il FO4 come ritardo di un invertitore che pilota 4 invertitori identici, riferimento di velocità indipendente dal layout, con periodo di clock di 15–20 FO4; il ripetitore come componente attivo; per l'esempio 3 si può prendere direttamente l'invertitore maggiore; il bilancio di carica del crosstalk con transizione opposta; la nota sul clock. Sono riportate nelle sezioni corrispondenti con il simbolo ✍️.

> ❓ Non trascritti: le curve di confronto fra i modelli a pp. 34 e 39 (linea distribuita con $R_T = 1$ kΩ e $C_T=100$ fF; $R_T=R_{driver}=1$ kΩ e $C_L=C_T=20$ fF), che nelle slide sono solo grafici senza valori scritti. La slide di p.88 è ancora l'esempio del processo Intel 65 nm (come p.6). Le annotazioni a mano delle pp. 38, 52, 54, 56, 60, 76 e 78 provengono dalla trascrizione già fatta nel ripasso, non da una nuova lettura diretta.

_Aggiornato: 2026-12-02 — ingest della Lez008 (testo dal ripasso, verificato sul testo del PDF e sulle pagine a mano pp. 2, 25, 37)_

## Lezione 13 — Distribuzione del clock

*Fonte: Lez009-clock.pdf (1-43 pagine).*

> PDF: Lez009-clock.pdf. I numeri di pagina sono quelli del PDF. Le slide sono numerate sul piè di pagina e coincidono con il PDF fino alla p.7; poi la p.9 è la slide 8 e da p.11 in poi il PDF è «slide + 2», perché le pp. 8 e 10 sono pagine di appunti a mano (la p.8 è una pagina a quadretti vuota). Le annotazioni a mano sulle slide sono marcate ✍️ e vanno verificate.

Il clock deve arrivare a **tutti i registri del chip nello stesso istante**. La lezione spiega perché non ci arriva (lo **skew**), quali sono le sue componenti e come lo si riduce con la **struttura della distribuzione**:
- l'**albero ad hoc**, con buffer distribuiti e dimensionati dal place & route;
- la **griglia**, la **dorsale** e l'**albero ad H**, usati dai processori ad alte prestazioni;
- le **distribuzioni ibride**, che combinano dorsale e griglia.

Due esempi numerici completi: lo skew di un albero di inverter e lo skew dovuto alla resistenza dei fili.

---

### 1. Il clock skew e le sue componenti · [[Lez009-clock.pdf#page=2|p. 2]]–[[Lez009-clock.pdf#page=6|6]]

Il **clock skew** è la **differenza dei tempi di arrivo del fronte del clock a due registri**, posti in due punti diversi del chip (p.2).

Si distinguono tre componenti:

| Componente | Origine | Si può eliminare? |
|---|---|---|
| **Sistematica** | **differenti ritardi** nelle interconnessioni e nei buffer che distribuiscono il clock, **in condizioni nominali** (p.3) | **Sì, in fase di progetto**: è facile da prevedere in simulazione e si controbilancia con un opportuno dimensionamento di buffer e interconnessioni |
| **Casuale** | **variazioni di processo**, che alterano in modo casuale i parametri del circuito rispetto al valore nominale: dimensioni delle linee, dimensioni dei MOS, tensioni di soglia, spessore dell'ossido di gate, ecc. (p.4) | **No**: si può **stimare** (angoli di processo, simulazione Montecarlo), ma non eliminare |
| **Di drift** | **variazioni di temperatura**, che avvengono su una scala di tempi **molto maggiore** del periodo del clock (p.5) | **No**: dipende dal funzionamento |

![[lez009-clock-p2-skew-componenti.png]]
*p.2: le tre componenti dello skew, con gli appunti a mano.*

✍️ Appunti di p.2:
- sistematica → «nota in fase di progetto ⇒ posso gestirla»;
- casuale e drift sono due fenomeni: il primo dovuto alla **fabbricazione del chip** («tolleranze nel processo produttivo»), il secondo legato al fatto che i flip-flop **variano nel tempo**, con esempi come stress di tensione e temperatura (scrittura poco leggibile).

**Come la componente casuale viene contrastata (p.4).**
- Si usano tecniche di **distribuzione del clock** che riducono l'impatto della componente casuale (sezioni 8–11).
- Nei processori più avanzati la si combatte anche con **elementi a ritardo programmabile**: si parla di **adaptive delay compensation** o **active deskew**.

**Perché la temperatura crea skew (p.5).** Per due motivi:
- la temperatura può influenzare **in modo diverso** i ritardi delle interconnessioni e quelli dei buffer: questo **sbilancia i ritardi** sulla distribuzione del clock;
- sul chip ci possono essere **zone a temperatura diversa**, con conseguente disuniformità dei ritardi.

**Quanto pesa (p.6).**
- Nei processori attuali **fino al 20% del periodo del clock** è dovuto a skew e jitter.
- La componente principale dello skew, oltre a quella sistematica, è **casuale** ed è dovuta al **mismatch dei dispositivi**.

---

### 2. La distribuzione del clock: le strategie · [[Lez009-clock.pdf#page=7|p. 7]]

La *clock distribution* **ha lo scopo di minimizzare lo skew**. La scelta dipende da cosa si vuole ottenere:

| Caso | Cosa si considera | Struttura adottata |
|---|---|---|
| **Sottosistemi** o **ASIC a celle standard** | solo la **componente deterministica** dello skew | **albero «ad hoc»** |
| **Processori** in cui serve il **massimo delle prestazioni** e si vuole contrastare anche la **componente casuale** | tutte le componenti | **distribuzione a griglia**, **distribuzione ad albero** |

![[lez009-clock-p7-strategie-distribuzione.png]]
*p.7: le strategie di distribuzione.*

✍️ Appunti di p.7:
- l'albero ad hoc «è realizzato su uno specifico circuito, per uno specifico sistema» e risulta «fissato nel tempo»;
- «noi vogliamo realizzare una struttura di distribuzione» **robusta per costruzione** (per i processori ad alte prestazioni).

---

### 3. Albero ad hoc: perché non basta una linea · [[Lez009-clock.pdf#page=8|p. 8]]–[[Lez009-clock.pdf#page=10|10]]

La p.8 è una pagina a quadretti vuota. La p.10 è una pagina di appunti a mano, che introduce il problema (✍️):
- nel chip c'è un **PLL** che genera il clock veloce (**CLK-FAST**) a partire dal clock lento (**CLK-SLOW**) che **prende dall'esterno del chip**;
- il clock veloce **va distribuito a tutti i flip-flop**;
- poi comincia l'elenco «Problematiche», che prosegue sulla slide della p.9.

![[lez009-clock-p10-appunti-chip-pll.png]]
*p.10 ✍️: il chip con microprocessore, memoria e PLL; il clock lento arriva dall'esterno, quello veloce va distribuito ai flip-flop.*

**La domanda della slide (p.9):** *perché non possiamo collegare la linea di clock come una qualsiasi altra interconnessione?* La figura mostra tre file di celle con i flip-flop (in grigio) collegati da una linea di clock che si dirama, con tratti orizzontali blu e verticali rossi. Le ragioni:
1. **Il carico sulla linea è enorme**: c'è un gran numero di flip-flop da pilotare e l'interconnessione è molto lunga. È **difficile progettare un buffer** in grado di pilotare questa grande capacità **garantendo tempi di salita e discesa ridotti**.
2. **Il ritardo della lunga interconnessione crea uno skew rilevante.**
3. Problemi di **cross-talk**.
4. La slide lascia l'elenco aperto («.....»).

![[lez009-clock-p9-albero-ad-hoc-perche.png]]
*p.9: la linea di clock che raggiunge i flip-flop di tre file di celle.*

---

### 4. La struttura ad albero con buffer distribuiti · [[Lez009-clock.pdf#page=11|p. 11]]–[[Lez009-clock.pdf#page=12|12]]

**Dalla linea unica all'albero (p.11).** Invece di una struttura come quella a **sinistra** nella figura (una catena di due inverter che pilota con **un'unica linea** tutti i flip-flop), si passa alla struttura a **destra**: si usano **inverter (o buffer) distribuiti sul chip**, **dimensionati opportunamente** in modo da **minimizzare la componente deterministica dello skew**.

È l'approccio **normalmente usato nel flusso di progetto con sintesi automatica**:
- i buffer sono distribuiti **dopo il piazzamento e collegamento delle celle standard**;
- il **numero** e il **sizing** degli stadi buffer sono calcolati **automaticamente dal programma di place & route**.

![[lez009-clock-p11-albero-buffer-distribuiti.png]]
*p.11: a sinistra la linea unica, a destra l'albero con buffer distribuiti.*

✍️ Appunti di p.11: aggiungere buffer **compensa l'albero** e **riduce lo skew sistematico**, ma **aumenta quello casuale**; per questo i buffer vanno inseriti «in modo ragionato».

**Il limite: la componente casuale (p.12).**
- Può essere **rilevante**: a causa della variabilità dei parametri, le caratteristiche dei buffer possono differire da quanto previsto in progetto.
- Può capitare che i clock di uscita siano ottenuti **attraversando un numero diverso di buffer** (nella figura un ramo ha tre inverter in cascata, gli altri uno solo): si può dimostrare che questo comporta una **maggiore dipendenza dello skew dalle variazioni di processo**.

![[lez009-clock-p12-albero-ad-hoc-variabilita.png]]
*p.12: rami con un numero diverso di buffer.*

---

### 5. Il criterio di dimensionamento · [[Lez009-clock.pdf#page=13|p. 13]]

Nel determinare il sizing dei buffer si cerca di **minimizzare lo skew massimo**. Indicando con $T_{CKi}$ il ritardo con cui il clock arriva all'$i$-esimo flip-flop, il parametro da minimizzare è

> 🧮 $$\max_{i,j}\ \left|\,T_{CKi} - T_{CKj}\,\right|$$

cioè la differenza, in valore assoluto, fra il tempo di arrivo **più lungo** e **più corto**, su tutte le coppie di flip-flop.

---

### 6. Esempio: lo skew di un albero · [[Lez009-clock.pdf#page=14|p. 14]]–[[Lez009-clock.pdf#page=17|17]]

#### I dati · [[Lez009-clock.pdf#page=14|p. 14]]
- Capacità d'ingresso di un singolo flip-flop: **4 fF**.
- Un registro da 32 elementi: $C_{REG32} = 32\cdot 4 = 128$ fF.
- Un registro da 64 elementi: $C_{REG64} = 64\cdot 4 = 256$ fF.
- Inverter di riferimento 1X: ritardo intrinseco $t_o = 1.8$ ps, capacità d'ingresso $C_{go} = 0.36$ fF.
- Resistenze delle interconnessioni **trascurate**; la figura riporta le sole **capacità di interconnessione**, a cui si aggiungono le capacità d'ingresso degli inverter e dei registri.

Il clock arriva in un punto **P**, da cui partono due rami:
- **ramo B**: un inverter **10X** che pilota il registro b (32 flip-flop, $C_B = 128$ fF) e un filo di $C_{W1} = 18$ fF;
- **ramo A**: tre inverter in cascata **2X → 4X → 10X**, con fili $C_{W2} = 8$ fF, $C_{W3} = 10$ fF, $C_{W4} = 15$ fF, che pilotano il registro a (16 flip-flop, $C_A = 64$ fF).

![[lez009-clock-p14-esempio-albero-capacita.png]]
*p.14: l'albero dell'esempio, con le capacità.*

#### Come si calcola il ritardo di un ramo
Ogni stadio è un inverter, il cui ritardo è il suo ritardo intrinseco per l'**electrical effort** $h$ (→ [[lez005-effort]]):
$$t_{stadio} = t_o\cdot h,\qquad h = \frac{C_{carico}}{C_{ingresso}},\qquad C_{ingresso} = N\cdot C_{go}\ \text{per un inverter } N\text{X}$$

Il ritardo da **P** al clock di un registro è la somma dei ritardi degli stadi del ramo. Lo stadio che precede P è **comune** ai due rami, quindi non entra nella differenza (lo skew).

#### Derivazione — ritardo del ramo B · [[Lez009-clock.pdf#page=15|p. 15]]
$$
\begin{aligned}
t_B &= t_o\cdot h && \text{un solo stadio, l'inverter 10X}\\
&= 1.8\cdot\frac{C_B + C_{W1}}{10\cdot C_{go}} && h = \frac{128+18\ \text{fF}}{10\cdot 0.36\ \text{fF}}\\
&= 1.8\cdot\frac{146}{3.6} = 1.8\cdot 40.56 && \text{sostituisco}\\
&\approx 73\ \text{ps}
\end{aligned}
$$

#### Derivazione — ritardo del ramo A · [[Lez009-clock.pdf#page=16|p. 16]]
Tre stadi. Ogni inverter pilota il **filo** che lo segue **e** l'ingresso dell'inverter successivo ($N\cdot C_{go}$ con $N$ la sua taglia):
$$
\begin{aligned}
t_A &= t_o\left(\frac{C_{W2}+4C_{go}}{2C_{go}} + \frac{C_{W3}+10C_{go}}{4C_{go}} + \frac{C_A + C_{W4}}{10C_{go}}\right) && \text{somma dei tre stadi}\\
&= 1.8\left(\frac{8+4\cdot0.36}{2\cdot0.36} + \frac{10+10\cdot0.36}{4\cdot0.36} + \frac{64+15}{10\cdot0.36}\right) && \text{valori in fF}\\
&= 1.8\left(\frac{9.44}{0.72} + \frac{13.6}{1.44} + \frac{79}{3.6}\right) && \text{numeratori e denominatori}\\
&= 1.8\,(13.11 + 9.44 + 21.94) = 1.8\cdot 44.5 && \text{valori dei tre stadi}\\
&\approx 80.1\ \text{ps}
\end{aligned}
$$

**Skew:** $\Delta = t_A - t_B = 80.1 - 73 = \mathbf{7.1\ ps}$.

![[lez009-clock-p15-esempio-albero-tb.png]]
*p.15: il ritardo del ramo B.*

![[lez009-clock-p16-esempio-albero-ta.png]]
*p.16: il ritardo del ramo A e lo skew.*

#### Ridurre lo skew cambiando le taglie · [[Lez009-clock.pdf#page=17|p. 17]]
Si può agire sulle **dimensioni degli inverter**. Aumentando a **13X** l'ultimo inverter del ramo A (quello che pilota il registro a), cambiano **due** stadi: l'ultimo (ha più corrente) e il penultimo (pilota ora un ingresso più grande, $13\cdot C_{go}$):
$$
\begin{aligned}
t_A &= 1.8\left(\frac{8+4\cdot0.36}{2\cdot0.36} + \frac{10+13\cdot0.36}{4\cdot0.36} + \frac{64+15}{13\cdot0.36}\right) && \text{solo le parti con 13}\\
&= 1.8\,(13.11 + 10.19 + 16.88) = 1.8\cdot 40.19 && \text{14.68/1.44 e 79/4.68}\\
&\approx 72.3\ \text{ps}
\end{aligned}
$$

**Skew:** $\Delta = t_A - t_B = 72.3 - 73 = \mathbf{-0.7\ ps}$.

![[lez009-clock-p17-esempio-albero-13x.png]]
*p.17: l'ultimo inverter del ramo A portato a 13X.*

---

### 7. Skew dovuto alle interconnessioni · [[Lez009-clock.pdf#page=18|p. 18]]–[[Lez009-clock.pdf#page=22|22]]

Qui si considera l'effetto **delle resistenze dei fili**, trascurate nell'esempio precedente.

#### Il modello · [[Lez009-clock.pdf#page=18|p. 18]]
Un inverter pilota due registri, con due fili diversi:
- **Linea 1** → registro **a** (8 elementi nella figura): resistenza $R'$, capacità del filo $C'$, carico $C_{La}$;
- **Linea 2** → registro **b** (32 elementi): resistenza $R''$, capacità del filo $C''$, carico $C_{Lb}$.

Nello schema equivalente l'inverter è una resistenza $R_{driver}$, e ogni filo è **a T**: due metà $R/2$ con la capacità del filo al nodo centrale e il carico in fondo.

![[lez009-clock-p18-skew-interconnessioni-circuito.png]]
*p.18: il circuito e il suo schema equivalente.*

#### Le espressioni dei ritardi · [[Lez009-clock.pdf#page=19|p. 19]]
Il ritardo ha la forma dell'**Elmore delay** (Lezione 8), $0.69\cdot\sum C_k\,R_k$, dove $R_k$ è la resistenza **in comune** fra il cammino fino al registro e il cammino fino al condensatore $C_k$:
$$
\begin{aligned}
T_a &= 0.69\left[C_{La}(R'+R_{driver}) + C'(R'/2+R_{driver}) + C_{Lb}\,R_{driver} + C''\,R_{driver}\right]\\
T_b &= 0.69\left[C_{Lb}(R''+R_{driver}) + C''(R''/2+R_{driver}) + C_{La}\,R_{driver} + C'\,R_{driver}\right]
\end{aligned}
$$
In $T_a$ le capacità dell'**altro** ramo ($C_{Lb}$, $C''$) vedono **solo** $R_{driver}$, che è in comune.

![[lez009-clock-p19-skew-interconnessioni-ta-tb.png]]
*p.19: le espressioni di $T_a$ e $T_b$.*

#### Derivazione — lo skew · [[Lez009-clock.pdf#page=20|p. 20]]
$$
\begin{aligned}
\Delta = T_b - T_a &= 0.69\big[\,C_{Lb}R'' + C_{Lb}R_{driver} + C''\tfrac{R''}{2} + C''R_{driver} + C_{La}R_{driver} + C'R_{driver} && \text{sottraggo } T_a\text{ da }T_b\\
&\qquad - C_{La}R' - C_{La}R_{driver} - C'\tfrac{R'}{2} - C'R_{driver} - C_{Lb}R_{driver} - C''R_{driver}\,\big]\\
&= 0.69\left[C_{Lb}R'' + C''\,(R''/2) - C_{La}R' - C'\,(R'/2)\right] && \text{i termini con } R_{driver}\text{ si cancellano}
\end{aligned}
$$
Nella slide i termini che si annullano sono sottolineati con lo stesso colore. Il risultato **non contiene $R_{driver}$**: in questo esempio lo skew **dipende dalla resistenza delle interconnessioni**.

![[lez009-clock-p20-skew-interconnessioni-delta.png]]
*p.20: la semplificazione dei termini con $R_{driver}$.*

#### Esempio numerico · [[Lez009-clock.pdf#page=21|p. 21]]
Dati dalla figura:

| | Linea 1 → registro a | Linea 2 → registro b |
|---|---|---|
| Geometria | $L = 40$ µm, $W = 40$ nm | $L = 90$ µm, $W = 40$ nm |
| Resistenza | $R'/2 = 50\ \Omega$, quindi $R' = 100\ \Omega$ | $R''/2 = 112.5\ \Omega$, quindi $R'' = 225\ \Omega$ |
| Capacità del filo | $C' = 8$ fF | $C'' = 18$ fF |
| Carico | registro a: 32 flip-flop, $C_{La} = 128$ fF | registro b: 64 flip-flop, $C_{Lb} = 256$ fF |

Con $R$ in kΩ e $C$ in fF il prodotto viene in ps:
$$
\begin{aligned}
\Delta &= 0.69\,(0.1125\cdot18 + 0.225\cdot256 - 0.050\cdot8 - 0.100\cdot128) && \text{da }C_{Lb}R'' + C''R''/2 - C_{La}R' - C'R'/2\text{: }\\
&= 0.69\,(2.025 + 57.6 - 0.4 - 12.8) && \text{prodotti}\\
&= 0.69\cdot 46.425 \approx \mathbf{32\ ps} && \text{somma e prodotto}
\end{aligned}
$$

> ⚠️ La slide scrive «$\Delta = t_B + t_A$», ma il calcolo (e l'espressione di p.20) è la **differenza** $T_b - T_a$.

Lo skew è **significativo**: il registro con la **capacità maggiore** è pilotato dalla linea con la **resistenza più grande**. Le due resistenze sono nel rapporto $90/40 = 2.25$, uguale al rapporto delle lunghezze, perché la resistenza è proporzionale a $L/W$.

![[lez009-clock-p21-skew-esempio-numeri.png]]
*p.21: lo schema con i valori e lo skew di 32 ps.*

#### Ridurre lo skew allargando la linea · [[Lez009-clock.pdf#page=22|p. 22]]
Si **allarga la Linea 2** da 40 nm a **200 nm** per ridurne la resistenza. Questo **aumenta anche la sua capacità**, che resta però ben inferiore a quella del registro.
- $R''$ scala come $1/W$: $225\cdot40/200 = 45\ \Omega$, cioè $R''/2 = 22.5\ \Omega$.
- $C''$ passa da 18 a **90 fF**: nella figura scala come $W$ ($18\cdot 200/40 = 90$).

$$
\begin{aligned}
\Delta &= 0.69\,(0.0225\cdot 90 + 0.045\cdot 256 - 0.050\cdot 8 - 0.100\cdot 128) && \text{nuove } R'' \text{ e } C''\\
&= 0.69\,(2.025 + 11.52 - 0.4 - 12.8) && \text{prodotti}\\
&= 0.69\cdot 0.345 \approx \mathbf{0.2\ ps} && \text{somma e prodotto}
\end{aligned}
$$

Il termine dominante $C_{Lb}R''$ scende da 57.6 a 11.52. Il termine $C''\,R''/2$ resta 2.025, perché $C''$ cresce come $W$ e $R''$ cala come $1/W$.

✍️ Appunti di p.22: «aggiungo linee di interconnessione **in parallelo** ⇒ è come se aumentassi $W$ ⇒ $R\downarrow$, $C\uparrow$»; la capacità **aumenta l'effetto capacitivo**.

![[lez009-clock-p22-skew-esempio-larghezza.png]]
*p.22: la Linea 2 allargata a 200 nm.*

---

### 8. Distribuzione a griglia · [[Lez009-clock.pdf#page=23|p. 23]]–[[Lez009-clock.pdf#page=31|31]]

#### Cos'è · [[Lez009-clock.pdf#page=24|p. 24]]
- È una **rete di interconnessioni orizzontali e verticali che ricopre il chip** e rende il clock disponibile sull'intero circuito.
- Usa **livelli di metal con ridotta resistenza di strato**, per **minimizzare il ritardo sulla griglia stessa**.
- È **pilotata da buffer**. La capacità complessiva del clock e quella della griglia sono particolarmente elevate: i buffer vanno dimensionati in modo da fornire un clock con **fronti di salita e discesa ripidi**.

![[lez009-clock-p24-griglia-schema.png]]
*p.24: il clock driver (tre inverter in cascata) pilota la griglia, a cui sono collegati i flip-flop.*

#### Vantaggi · [[Lez009-clock.pdf#page=25|p. 25]]
- **Dimensionando opportunamente la griglia** (riducendone la resistenza) **lo skew sistematico può essere drasticamente limitato**.
- La griglia è **in larga misura indipendente dalla posizione dei flip-flop** nel circuito: il clock è reso disponibile uniformemente sul chip.
- **Lo skew fra due punti vicini è estremamente ridotto**: utile per **prevenire violazioni dell'hold** fra registri adiacenti.

✍️ Appunti di p.25: «il clock arriva allo stesso flip-flop da più percorsi» (la griglia è una maglia: ogni punto è raggiunto da più cammini in parallelo).

![[lez009-clock-p25-griglia-hold.png]]
*p.25: i vantaggi della griglia.*

#### Esempio: clock applicato a ovest · [[Lez009-clock.pdf#page=26|p. 26]]–[[Lez009-clock.pdf#page=28|28]]
**Il modello (p.26).** La griglia è schematizzata con una **rete di resistenze**; le **capacità** rappresentano sia quelle della griglia sia quelle dei registri. Parametri della simulazione: $R = 50\ \Omega$ e $C = 15$ fF per ogni elemento; alimentazione 1.0 V; ingresso a impulso 0–1 V con fronti di 20 ps e larghezza di 250 ps (periodo 500 ps); libreria a 45 nm. Il clock passa per tre inverter in cascata di taglia crescente ($n_W$ = 10, 50, 250) e viene applicato sul **lato ovest**.

✍️ Appunto di p.26: «Qui non si ha un carico enorme? ⇒ non rallentiamo troppo il sistema» (scrittura poco leggibile).

![[lez009-clock-p26-griglia-esempio-rc.png]]
*p.26: la rete di resistenze e capacità, con i punti ovest, centro ed est.*

**Le forme d'onda (p.27).** Si confrontano la tensione a **ovest** (punto di applicazione, la prima a commutare), al **centro** e a **est**. A causa del punto di applicazione, **lo skew è massimo sul lato est e aumenta muovendosi da ovest verso est**.

![[lez009-clock-p27-griglia-forme-donda.png]]
*p.27: la tensione nei tre punti: la curva di ovest commuta per prima, quella di est per ultima.*

**Lo skew lungo la sezione ovest-est (p.28).** Il grafico mostra lo skew in funzione della posizione:
- con **capacità uguali** in tutti i punti sale da 0 ps a ovest a circa 30 ps a est;
- **aumentando di un fattore 10 la capacità del punto centrale** sale a circa 35 ps a est.

Anche con questa disuniformità lo skew **resta limitato**, grazie alla **ridotta resistenza della griglia**.

![[lez009-clock-p28-griglia-skew-ovest-est.png]]
*p.28: lo skew lungo la sezione ovest-est (rosso: capacità centrale ×10).*

#### Esempio 2: il driver ridistribuito · [[Lez009-clock.pdf#page=29|p. 29]]–[[Lez009-clock.pdf#page=30|30]]
Lo skew **migliora ri-distribuendo il driver fra i vari lati** della griglia: il clock è applicato **contemporaneamente a est e a ovest**, con due driver finali ($n_W = 125$ ciascuno).

✍️ Appunto di p.29: «albero ad hoc realizzato per portare il segnale in due punti» (i driver sono pilotati da un albero ad hoc).

Il grafico di p.30 mostra che **l'uso di due driver riduce sensibilmente lo skew**: il massimo è circa 10 ps al centro e 0 ps ai due bordi. Anche con **driver est ridotto del 20%** rispetto a quello ovest lo skew **resta limitato** (circa 12 ps al centro e circa 3 ps a est): la tecnica è efficace nel ridurre l'impatto della **componente casuale** dello skew.

![[lez009-clock-p29-griglia-due-driver.png]]
*p.29: i due driver, a est e a ovest.*

![[lez009-clock-p30-griglia-skew-due-driver.png]]
*p.30: lo skew con due driver (azzurro: driver uguali; rosso: driver est ridotto del 20%).*

#### Svantaggi · [[Lez009-clock.pdf#page=31|p. 31]]
1. **Elevato uso di risorse di interconnessione**: **un livello di metal dedicato solo al clock**.
2. **Elevata capacità della griglia**, con conseguente **elevata dissipazione di potenza**.
3. **Skew sistematico** fra i flip-flop vicini ai driver e quelli più lontani (dove il clock arriva inevitabilmente in ritardo).

✍️ Appunti di p.31: «rinunciamo a un livello di metal, che dà dei problemi anche agli altri livelli. Un metallo, solitamente, ha una sola direzione e questo invece è un caso particolare» (la griglia ha fili in entrambe le direzioni).

![[lez009-clock-p31-griglia-svantaggi.png]]
*p.31: gli svantaggi della griglia, con gli appunti a mano.*

---

### 9. Distribuzione ad albero ad H · [[Lez009-clock.pdf#page=32|p. 32]]–[[Lez009-clock.pdf#page=33|33]]

**Cos'è (p.32).** È un altro modo di distribuire il clock **uniformemente sul chip**.
- Invece di driver centralizzati si usano **buffer che operano come repeater**.
- Il clock è disponibile in corrispondenza dei **nodi terminali** della struttura, **distribuiti uniformemente sul chip**, ognuno dei quali serve una **piccola regione**.

Se i **carichi capacitivi sui nodi terminali sono identici**, con **buffer identici** si può **azzerare lo skew sistematico**. Se i nodi **non sono identici o non sono localizzati in modo uniforme**, si agisce sul **sizing degli inverter e sulle interconnessioni** per bilanciare i ritardi e minimizzare lo skew sistematico.

![[lez009-clock-p32-albero-h.png]]
*p.32: l'albero ad H.*

**Vantaggi e svantaggi (p.33).**

| | |
|---|---|
| **Vantaggi** | **minore capacità** della griglia, con **minore potenza dissipata** e maggiore semplicità di progetto dei buffer; possibilità di **minimizzare lo skew sistematico** |
| **Svantaggi** | il posizionamento dei buffer, **disseminati nel chip**, **interferisce con il floorplan**; comporta una **componente randomica dello skew maggiore** rispetto alla griglia |

**Perché la componente casuale è maggiore.** I punti **A** e **B** nella figura sono **fisicamente vicini**, ma il clock arriva a loro **passando per buffer posti a notevole distanza fra loro**: gli effetti delle variazioni di **processo e temperatura** possono essere rilevanti.

![[lez009-clock-p33-albero-h-vantaggi.png]]
*p.33: i punti A e B, vicini ma raggiunti da cammini diversi.*

---

### 10. Albero binario e dorsale · [[Lez009-clock.pdf#page=34|p. 34]]–[[Lez009-clock.pdf#page=39|39]]

#### L'albero binario · [[Lez009-clock.pdf#page=34|p. 34]]
L'albero ad H distribuisce il clock **uniformemente sul chip**. L'**albero binario** ha invece lo scopo di creare una **dorsale del clock** (*spine*): un'interconnessione **orizzontale o verticale** in cui il clock è disponibile con **skew estremamente ridotto**.
- I buffer **non sono dispersi** sul chip, ma sono **più vicini fra loro**, allocati in una **striscia**.
- La vicinanza **mitiga la componente randomica** dello skew, che è **ulteriormente ridotta cortocircuitando le uscite dei buffer** (come nella griglia).

![[lez009-clock-p34-albero-binario.png]]
*p.34: l'albero binario; le linee azzurre sono i cortocircuiti fra le uscite dei buffer di uno stesso livello.*

#### Esempio · [[Lez009-clock.pdf#page=35|p. 35]]–[[Lez009-clock.pdf#page=36|36]]
La linea che cortocircuita i buffer è schematizzata con **resistenze e capacità** ($R = 50\ \Omega$, $C = 15$ fF). Per evidenziare l'effetto delle disuniformità:
- l'uscita **A3** pilota una **capacità di carico doppia** rispetto alle altre uscite ($10\cdot C$ contro $5\cdot C$);
- il driver che pilota A3 ha **dimensioni ridotte del 20%** rispetto agli altri ($n_W = 40$ contro 50).

Risultato (p.36): lo skew è di **soli 3 ps**, nonostante le differenze di carico e di driving per A3.

![[lez009-clock-p35-albero-binario-esempio.png]]
*p.35: lo schema dell'esempio, con l'uscita A3 «difettosa».*

![[lez009-clock-p36-albero-binario-forme-donda.png]]
*p.36: le tensioni delle uscite A1 e A3: le due curve quasi coincidono.*

#### La dorsale · [[Lez009-clock.pdf#page=37|p. 37]]
Dalla **dorsale del clock** si dipanano i **collegamenti ai vari registri**. **Agendo sulle lunghezze** di questi collegamenti si possono **bilanciare i ritardi**, minimizzando lo skew sistematico.

![[lez009-clock-p37-dorsale.png]]
*p.37: il generatore di clock, la dorsale e i collegamenti verso i registri (Clock₁…Clock_k).*

#### Esempi · [[Lez009-clock.pdf#page=38|p. 38]]–[[Lez009-clock.pdf#page=39|39]]
- **Pentium III (p.38):** distribuzione con **due dorsali** (*Spine 1* e *Spine 2*); i fili che ne partono hanno **lunghezze uguali fra loro** (*length-matched serpentine wires*, a serpentina) per bilanciare i ritardi.
- **Pentium 4 (p.39):** **tre dorsali** di clock (*top*, *middle* e *bottom spine*), da cui partono le **distribuzioni «locali»** del clock; il PLL è al centro.

![[lez009-clock-p38-dorsale-pentium3.png]]
*p.38: le due dorsali del Pentium III.*

![[lez009-clock-p39-pentium4.png]]
*p.39: le tre dorsali del Pentium 4 sulla foto del die e nello schema.*

---

### 11. Distribuzioni ibride · [[Lez009-clock.pdf#page=40|p. 40]]–[[Lez009-clock.pdf#page=43|43]]

**Idea (p.40).** Combinando gli approcci precedenti si ottengono **schemi ibridi**. Un possibile approccio è usare **una dorsale di clock per pilotare una griglia**.

**Esempio dorsale + griglia (pp. 41–42).**
- La dorsale (i sei buffer A1…A6 dell'albero binario) è collegata al **piano nord-sud**, verticale, della griglia.
- Lo skew **deterministico lungo questo piano verticale è sostanzialmente nullo**, ed è **molto limitato anche nella sezione orizzontale est-ovest**.

Il grafico di p.42 mostra la sezione ovest-est: lo skew è **0 ps al centro** (dove c'è la dorsale) e sale simmetricamente fino a circa **4.6 ps** a ovest e a est. Va confrontato con i 30 ps della griglia pilotata da un solo lato (p.28) e i 10 ps della griglia con due driver (p.30).

![[lez009-clock-p41-dorsale-griglia.png]]
*p.41: la dorsale (in rosso) collegata al piano verticale della griglia.*

![[lez009-clock-p42-dorsale-griglia-skew.png]]
*p.42: lo skew nella sezione ovest-est.*

**Esempio storico: i processori Alpha (p.43).** Tre generazioni con distribuzioni ibride dorsale-griglia:

| | 21064 | 21164 | 21264 |
|---|---|---|---|
| Frequenza | 166 MHz | 300 MHz | 600 MHz |
| Transistori | 1.7 M | 9.3 M | 9.3 M |
| Processo | 0.75 µm, 4 livelli di metal | 0.5 µm, 4 ML | 0.35 µm, 6 ML |
| Potenza | 25 W | 50 W | 72 W |
| Carico del clock | 2.75 nF | 3.75 nF | 2.8 nF |

La slide mostra anche il **floorplan del clock** (una sola striscia di driver nel 21064; pre-driver e driver finali nel 21164; più dorsali e driver distribuiti nel 21264) e, sotto, il **grafico dello skew sul chip** (superfici in 3D) per ciascun processore.

![[lez009-clock-p43-alpha-clocking.png]]
*p.43: la tabella e i grafici dello skew dei processori Alpha.*

---

### Per l'esame

- Definizione di **clock skew**; le tre componenti (sistematica, casuale, di drift) e quali si possono eliminare in progetto.
- Perché una linea di clock non si collega come una normale interconnessione.
- L'albero ad hoc: come si calcola lo **skew** fra due rami ($t = t_o\cdot h$ per stadio) e come si riduce cambiando le taglie.
- Lo skew dovuto ai fili: ricavare $\Delta = 0.69\,[C_{Lb}R'' + C''R''/2 - C_{La}R' - C'R'/2]$, e come l'allargamento della linea lo riduce.
- **Griglia**: com'è fatta, vantaggi e svantaggi; l'effetto del punto di applicazione e dei due driver.
- **Albero ad H**, **albero binario e dorsale**: vantaggi e svantaggi, perché la componente casuale è maggiore nell'albero ad H.
- Distribuzioni **ibride** (dorsale + griglia) e confronto degli skew.

_Aggiornato: 2026-11-03 — ingest di Lez009-clock.pdf_

## Lezione 14 — Temporizzazione dei sistemi sequenziali

*Fonte: Lez010-timing.pdf (1-44 pagine).*

> PDF: Lez010-timing.pdf. Il numero di pagina del PDF coincide con quello stampato sulle slide. Le annotazioni a mano sulle slide sono marcate ✍️ e vanno verificate.

La lezione risponde a una domanda: **quanto può essere breve il periodo del clock** di un sistema sequenziale sincrono, e **che cosa deve valere** perché i registri memorizzino i dati giusti.
- I tre **parametri di timing** di un flip-flop: setup, hold, clock-to-q.
- I **vincoli di setup e di hold** su un cammino registro → logica → registro.
- Il **pipelining**, che accorcia il periodo aggiungendo registri.
- Le **non idealità del clock**: **skew** e **jitter**, e come cambiano i due vincoli.

---

### 1. I parametri di timing di un flip-flop · [[Lez010-timing.pdf#page=2|p. 2]]–[[Lez010-timing.pdf#page=4|4]]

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

### 2. Sistemi sequenziali · [[Lez010-timing.pdf#page=5|p. 5]]–[[Lez010-timing.pdf#page=7|7]]

#### La macchina a stati finiti · [[Lez010-timing.pdf#page=5|p. 5]]
Le **macchine a stati finiti** forniscono un modo **sistematico** per progettare **sistemi sequenziali sincroni**, data una specifica funzionale.
- I **registri** memorizzano i segnali di **stato corrente**.
- Un **sistema combinatorio**, a partire dallo stato corrente e dagli ingressi, produce le **uscite** e lo **stato futuro**, che prende il posto dello stato corrente al fronte di clock successivo.
- **Moore:** le uscite dipendono **solo dallo stato corrente**. **Mealy:** dipendono **sia dallo stato corrente sia dagli ingressi primari** (→ [[lez007-verilog-05]]).

![[lez010-timing-p5-fsm-schema.png]]
*p.5: logica combinatoria con registri in retroazione ($n$ bit di stato).*

#### L'architettura pipelined · [[Lez010-timing.pdf#page=6|p. 6]]
In un sistema **pipelined** i dati **fluiscono da un registro al successivo**, dopo essere stati elaborati da **blocchi combinatori**.

![[lez010-timing-p6-pipelined.png]]
*p.6: la catena R₁ → logica → R₂ → logica → R₃ con un solo clock.*

✍️ Appunto di p.6: «architettura pipelined».

#### Il cammino sincrono · [[Lez010-timing.pdf#page=7|p. 7]]
In **entrambi i casi** (FSM e pipeline) **i dati percorrono un cammino che parte dall'uscita $Q$ di un registro, attraversa un sistema combinatorio e termina sull'ingresso $D$ di un altro registro** (nella FSM è lo stesso registro, a cui il cammino ritorna).

✍️ Appunti di p.7: sotto $R_1$ «lancia il dato», sotto $R_2$ «riceve il dato».

![[lez010-timing-p7-cammino-sincrono.png]]
*p.7: il cammino dei dati nella FSM e nella pipeline (in rosso).*

---

### 3. I vincoli di temporizzazione · [[Lez010-timing.pdf#page=8|p. 8]]–[[Lez010-timing.pdf#page=12|12]]

#### Il sistema di riferimento · [[Lez010-timing.pdf#page=8|p. 8]]
Per discutere i vincoli si fa riferimento, **senza perdita di generalità**, a un sistema pipelined: $R_1$ → logica combinatoria → $R_2$, con il clock che arriva a $R_1$ al tempo $t_{CLK1}$ e a $R_2$ a $t_{CLK2}$. Chiamiamo $x$ l'uscita di $R_1$ e $y$ l'uscita della logica (ingresso di $R_2$). I parametri che caratterizzano il sistema:
- $t_q$, $t_s$, $t_h$: dei **registri**;
- $t_{c,min}$, $t_{c,max}$: **ritardo minimo e massimo** del sistema combinatorio;
- $T$: **periodo del clock**.

✍️ Appunto di p.8: sono valori «aleatori anche loro» (lettura incerta).

![[lez010-timing-p8-timing-constraints.png]]
*p.8: il sistema di riferimento.*

Per una **corretta temporizzazione** devono essere soddisfatti **i vincoli sul tempo di setup e sul tempo di hold per tutti i registri** del sistema (p.9). ✍️ «Devo rispettare due vincoli per far funzionare il circuito: tempo di hold e setup» (p.10).

#### Il vincolo di setup · [[Lez010-timing.pdf#page=10|p. 10]]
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

#### Il vincolo di hold · [[Lez010-timing.pdf#page=11|p. 11]]
Quando giunge l'$n$-esimo fronte, l'uscita $y$ **comincia a variare** dopo il ritardo clock-to-q di $R_1$ **e** dopo $t_{c,min}$. Per rispettare l'hold, **$y$ deve restare stabile dopo il fronte $n$-esimo per un tempo non inferiore a $t_h$**: il nuovo dato non deve arrivare troppo presto.

> 🧮 $$t_q + t_{c,min} \ge t_h$$

![[lez010-timing-p11-vincolo-hold.png]]
*p.11: il vincolo di hold, con il dato $y_n$ che deve restare stabile.*

#### Riepilogo e commenti · [[Lez010-timing.pdf#page=12|p. 12]]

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

### 4. Il pipelining · [[Lez010-timing.pdf#page=13|p. 13]]–[[Lez010-timing.pdf#page=18|18]]

#### Perché · [[Lez010-timing.pdf#page=13|p. 13]]
- La frequenza di clock è **limitata dal massimo ritardo** nel cammino fra un registro e il successivo.
- In molte applicazioni si può **aumentare la frequenza aggiungendo registri**, che **«spezzano»** il cammino riducendone il ritardo massimo.
- I registri di pipelining **modificano il comportamento** del sistema: si possono introdurre solo se queste modifiche sono accettabili (**latenza**, sotto).

#### L'esempio · [[Lez010-timing.pdf#page=14|p. 14]]–[[Lez010-timing.pdf#page=16|16]]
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

#### La latenza · [[Lez010-timing.pdf#page=17|p. 17]]–[[Lez010-timing.pdf#page=18|18]]
L'introduzione dei registri di pipelining **modifica il funzionamento** introducendo una **latenza**: il **primo dato di uscita** è disponibile **dopo un numero maggiore di cicli di clock** (**latenza iniziale**); poi si ottiene **un'uscita a ogni colpo di clock**. La slide di p.17 mostra la pipeline con la tabella (ancora vuota) «Clock Period – Adder – Absolute Value – Logarithm»: a ogni periodo ciascuno stadio lavora su un dato diverso.

![[lez010-timing-p17-pipelining-latenza.png]]
*p.17: i registri di pipeline e la tabella degli stadi.*

La tecnica è **molto efficace** quando:
- serve una **frequenza di clock elevata**;
- si possono introdurre i registri **bilanciando i ritardi** degli stadi;
- si può **accettare la latenza**.

---

### 5. Esempio: pipelining di un addizionatore carry ripple · [[Lez010-timing.pdf#page=19|p. 19]]–[[Lez010-timing.pdf#page=21|21]]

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

### 6. Le non idealità del clock · [[Lez010-timing.pdf#page=22|p. 22]]–[[Lez010-timing.pdf#page=29|29]]

Il clock è la **«base dei tempi»**: con i suoi fronti scandisce il susseguirsi degli eventi. **Idealmente** giunge **simultaneamente a tutti i registri** e ha **un periodo $T$ ben definito** (p.23). Nella pratica ci sono due non idealità:

| Non idealità | Cosa è |
|---|---|
| **Clock skew** | il ritardo del sistema di distribuzione fa sì che il clock **non giunga simultaneamente** a tutti i registri |
| **Clock jitter** | il periodo non è perfettamente costante: c'è **un'incertezza temporale fra due fronti consecutivi** |

Le cause: ritardi di **interconnessioni e buffer** (skew), variabilità della **frequenza** e fluttuazione dei ritardi (jitter) (p.24).

![[lez010-timing-p24-skew-jitter-forme-donda.png]]
*p.24: skew (spostamento fra i clock di due registri) e jitter (incertezza sul fronte).*

#### Cause dello skew · [[Lez010-timing.pdf#page=25|p. 25]]–[[Lez010-timing.pdf#page=26|26]]
Il **clock skew** è la **differenza dei tempi di arrivo del fronte del clock a due registri**, posti in due punti diversi del chip. Le tre componenti (→ [[lez009-clock]]):
- **sistematico:** ritardi **non bilanciati** di interconnessioni e buffer: fattore **deterministico**, **minimizzabile in progetto**;
- **componente casuale:** **tolleranze** dei parametri delle linee e dei dispositivi dei buffer;
- **componente di drift:** variazioni di **temperatura** del chip, che sbilanciano i ritardi.

#### Il jitter · [[Lez010-timing.pdf#page=27|p. 27]]–[[Lez010-timing.pdf#page=28|28]]
Il periodo non è costante: ha un **valore medio $T$** cui si somma una **componente aleatoria a media nulla** (il **jitter**).

**Cause:**
- **jitter del generatore di clock**;
- **rapide variazioni dei ritardi dei buffer**, dovute a fluttuazioni della tensione di alimentazione.

✍️ Appunti di p.28:
- cause: «cross talk»; «PLL è un circuito ⇒ ha un suo jitter»; «variazioni di tensione»; «temperatura ⇒ cambia molto lentamente, ma in alcuni casi la variazione potrebbe essere veloce»;
- «**skew** ⇒ qualcosa che posso sapere; **jitter** ⇒ non ho controllo».

![[lez010-timing-p28-cause-jitter.png]]
*p.28: le cause del jitter, con gli appunti.*

#### Le incertezze · [[Lez010-timing.pdf#page=29|p. 29]]
Skew e jitter rappresentano, **cumulativamente**, delle **incertezze sui tempi di arrivo del clock** e vanno **portati in conto** per garantire una corretta temporizzazione.

---

### 7. Skew positivo e negativo · [[Lez010-timing.pdf#page=30|p. 30]]–[[Lez010-timing.pdf#page=33|33]]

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

### 8. L'effetto dello skew sul timing · [[Lez010-timing.pdf#page=34|p. 34]]–[[Lez010-timing.pdf#page=39|39]]

Si considera **skew positivo $\Delta$** fra due registri: il clock del registro che riceve è $ck' = ck$ ritardato di $\Delta$. I risultati **valgono anche per skew negativo**, ricordando che allora $\Delta$ è un valore **negativo** (p.34).

#### Effetto sul setup · [[Lez010-timing.pdf#page=35|p. 35]]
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

#### Effetto sull'hold · [[Lez010-timing.pdf#page=36|p. 36]]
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

#### In sintesi · [[Lez010-timing.pdf#page=37|p. 37]]
$$T > t_q + t_{c,max} + t_s - \Delta\qquad\qquad t_q + t_{c,min} - \Delta > t_h$$
- **Skew positivo ($\Delta > 0$):** **benefico per le prestazioni** (si può aumentare la frequenza, sebbene di poco), ma **pericoloso per il funzionamento** (vincolo di hold).
- **Skew negativo ($\Delta < 0$):** **peggiora di poco le prestazioni**, ma rende il sistema **più immune** ai problemi di hold.
- **Rispetto a un sistema senza skew, l'effetto del ritardo sul clock è equivalente a una variazione di $t_q$:**
$$t_q \Longrightarrow t_q - \Delta$$

Sostituendo $t_q - \Delta$ a $t_q$ nei due vincoli senza skew si ritrovano le due disuguaglianze di sopra.

![[lez010-timing-p37-skew-effetto-timing.png]]
*p.37: le due disuguaglianze con skew.*

#### Non si può mantenere lo skew sempre dello stesso segno · [[Lez010-timing.pdf#page=38|p. 38]]–[[Lez010-timing.pdf#page=39|39]]
La figura di p.38 mostra una pipeline **con retroazione** (dall'uscita del logaritmo ai registri d'ingresso): il clock, ritardato con $\Delta$ crescenti verso destra, dà **skew positivo** fra i registri in cascata, ma sull'**anello di ritorno** il clock va nel verso opposto ai dati: **skew negativo**.

🧩 Su un anello la somma degli skew è zero: $(\Delta_2-\Delta_1) + (\Delta_3-\Delta_2) + (\Delta_1-\Delta_3) = 0$. Se qualche coppia ha skew positivo, almeno una ha skew negativo.

Conseguenza (p.39): avendo in alcuni casi skew positivo e in altri negativo, **in pratica il clock skew**:
- **peggiora le prestazioni** (vincolo di setup);
- **rende più critico il vincolo di hold**.

![[lez010-timing-p38-skew-non-sempre-positivo.png]]
*p.38: skew positivo lungo la cascata, negativo sul ritorno.*

---

### 9. L'effetto del jitter · [[Lez010-timing.pdf#page=40|p. 40]]

**Non sapendo quando il periodo del clock sarà maggiore del valore nominale e quando minore**, si hanno **entrambi i problemi** evidenziati per lo skew: **peggiora le prestazioni** e **rende più critico il vincolo di setup**.

### 10. L'effetto combinato di skew e jitter · [[Lez010-timing.pdf#page=41|p. 41]]–[[Lez010-timing.pdf#page=43|43]]

Entrambi i fenomeni modificano l'**istante di arrivo del clock** rispetto al caso ideale e **congiurano per rendere più complesso il soddisfacimento** dei vincoli di setup e di hold (p.41).

#### Sul setup · [[Lez010-timing.pdf#page=42|p. 42]]
Nella figura il clock ideale ha il fronte a $T_J$ di distanza dal fronte reale, per ciascuno dei due registri. Il tempo a disposizione per elaborare si riduce di **$\Delta$** (skew) e **$2T_J$** (uno per il fronte di lancio, in ritardo, e uno per il fronte di cattura, in anticipo):
$$
\begin{aligned}
t_q + t_{c,max} + t_s &< T - 2T_J - \Delta && \text{tempo disponibile} = T - \Delta - 2T_J\\
\Rightarrow\ T &> t_q + t_{c,max} + t_s + \Delta + 2T_J && \text{porto a sinistra}
\end{aligned}
$$

![[lez010-timing-p42-skew-jitter-setup.png]]
*p.42: la finestra di tempo $T - \Delta - 2T_J$.*

#### Sull'hold · [[Lez010-timing.pdf#page=43|p. 43]]
Il fronte rispetto al quale valutare l'hold si sposta in avanti di **$\Delta + 2T_J$**; il dato deve restare stabile dopo quell'istante, con un margine pari a $t_h$:
$$t_q + t_{c,min} > t_H + 2T_J + \Delta$$

![[lez010-timing-p43-skew-jitter-hold.png]]
*p.43: il dato deve essere stabile dopo l'istante $\Delta + 2T_J$.*

> 🧩 Nelle figure di p.42 e p.43 il registro che riceve ha il clock anticipato di $\Delta$ (caso peggiore per il setup) e ritardato di $\Delta$ (caso peggiore per l'hold): nelle due formule $\Delta$ è quindi lo skew preso **nel verso sfavorevole** a ciascun vincolo.

---

### 11. Conclusioni · [[Lez010-timing.pdf#page=44|p. 44]]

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

### Per l'esame

- Definire $t_s$, $t_h$, $t_q$ e **ricavare** i vincoli $T \ge t_q + t_{c,max} + t_s$ e $t_q + t_{c,min} \ge t_h$; perché l'hold non dipende da $T$.
- **Pipelining:** formule di $T$ e $T_{pipe}$, quando il guadagno è massimo, la latenza; l'esempio dell'addizionatore carry ripple.
- **Skew e jitter:** definizioni, cause, differenza fra le due (skew prevedibile, jitter no).
- Skew **positivo e negativo**: effetti su setup e hold, e perché $t_q \to t_q - \Delta$.
- Ricavare i vincoli **con skew e jitter** (pp. 42–44).

_Aggiornato: 2026-11-03 — ingest di Lez010-timing.pdf_

## Lezione 15 — Addizionatori (circuiti aritmetici)

*Fonte: Lez011-adder.pdf (1-67 pagine).*

> PDF: Lez011-adder.pdf. Il PDF contiene **slide** e **pagine di appunti scritti a mano** (✍️, da verificare sulla grafia): sono a mano le pp. 2–6 e 17, più le annotazioni a penna su alcune slide (pp. 28, 29, 43, 45, 46). **Qui si usano sempre i numeri di pagina del PDF.** Il numero stampato sulle slide è la pagina del PDF meno 5 fino a p.16 (p.7 = slide 2) e meno 6 da p.18 in poi (p.18 = slide 12).

La lezione affronta **quanto può essere veloce un addizionatore a $N$ bit**. Il **carry ripple** ha un ritardo proporzionale a $N$, perché il riporto attraversa un full-adder dopo l'altro. Le architetture della lezione riducono il ritardo, ciascuna con un prezzo in area:
- **carry select** e **carry skip**: ritardo proporzionale a $\sqrt N$;
- **carry lookahead** nella forma **parallel prefix**: ritardo proporzionale a $\log_2 N$;
- gli addizionatori **multi-operando** con la tecnica **carry-save**, per sommare più di due numeri.

Nelle slide i ritardi sono $t_a$ (full-adder) e $t_m$ (multiplexer); negli appunti a mano gli stessi si chiamano $T_{FA}$ e $T_{MUX}$ (o $T_M$). Il numero totale di bit è $N$ (o $n$), il numero di bit per blocco $M$, il numero di blocchi $P$, con $N = P\cdot M$.

**Argomenti dichiarati a p.7 (slide 2).** Addizionatori: carry ripple (ritardo $\propto N$), carry select ($\propto\sqrt N$), carry skip ($\propto\sqrt N$), carry lookahead ($\propto\log N$), multi-operando (carry-save). Moltiplicatori: a matrice (*array multipliers*) carry-ripple e carry-save, pipelined, veloci ad albero (Wallace, Dadda). **I moltiplicatori non sono trattati in questo PDF**: sono nella Lezione 16, [[lez012-multiplier]].

---

### 1. Il carry ripple, il termine di paragone · [[Lez011-adder.pdf#page=2|p. 2]], [[Lez011-adder.pdf#page=6|p. 6]]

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

### 2. Adder a selezione del riporto, carry select · [[Lez011-adder.pdf#page=8|p. 8]]–[[Lez011-adder.pdf#page=13|13]]

#### La struttura · [[Lez011-adder.pdf#page=9|p. 9]]

L'addizionatore a $N$ bit è diviso in $P$ **blocchi** da $M$ bit, con $N = P\cdot M$. Esempio della slide: $N=16$, $P=4$ blocchi da $M=4$ bit.
- Il **primo blocco** è un adder carry-ripple a $M=4$ bit.
- Ogni **blocco successivo** contiene **due adder carry-ripple** da $M$ bit, uno con $C_{in}=1$ e uno con $C_{in}=0$ (nel disegno, il «1» e la massa), più dei **multiplexer**.
- Il multiplexer sceglie, in base al **riporto uscente dal blocco precedente**, quale dei due risultati è quello giusto: somme e riporto uscente.

![[lez011-adder-p9-carry-select-struttura.png]]
*p.9: $N=16$ in quattro blocchi da 4 bit; i blocchi dopo il primo hanno due adder (uno con $C_{in}=1$, uno con $C_{in}=0$) e i mux.*

I due adder di ogni blocco **calcolano in parallelo** al blocco precedente, perché non aspettano nessun riporto: partono entrambi all'istante 0 con un riporto in ingresso fissato.

#### Il ritardo · [[Lez011-adder.pdf#page=10|p. 10]]–[[Lez011-adder.pdf#page=11|11]]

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

#### Ottimizzazione di $M$ e $P$ · [[Lez011-adder.pdf#page=12|p. 12]]–[[Lez011-adder.pdf#page=13|13]]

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

### 3. Carry select migliorato, blocchi di dimensioni diverse · [[Lez011-adder.pdf#page=14|p. 14]]–[[Lez011-adder.pdf#page=17|17]], [[Lez011-adder.pdf#page=4|p. 4]], [[Lez011-adder.pdf#page=17|p. 17]]

#### L'idea · [[Lez011-adder.pdf#page=14|p. 14]]–[[Lez011-adder.pdf#page=15|15]]

Si riduce ancora il ritardo **eliminando il vincolo che tutti i blocchi abbiano la stessa dimensione**. Esempio con $t_m = t_a = 1$ e tutti i blocchi da 4 bit.

![[lez011-adder-p14-select-migliorato-struttura-iniziale.png]]
*p.14: la struttura iniziale, tutti i blocchi da 4 bit.*

- Il segnale $C_8$ è disponibile al **tempo 5**. Tutti i segnali (select e i due adder) giungono **contemporaneamente** al mux che fornisce $C_8$.
- Si considera il multiplexer che genera $C_{12}$: il **select** è disponibile al tempo 5, mentre gli **altri due ingressi**, prodotti dai due adder carry-ripple, sono disponibili al **tempo 4**.
- **È possibile portare il terzo blocco da 4 a 5 bit senza peggiorare il ritardo**: un bit in più costa un $t_a$ ai dati, che passano da 4 a 5, proprio quando arriva il select.

![[lez011-adder-p15-select-migliorato-terzo-blocco.png]]
*p.15: il terzo blocco è da $m+1$ bit, con i tempi 4→5 sui dati.*

#### Lunghezze ottimali · [[Lez011-adder.pdf#page=16|p. 16]]

Per $t_m = t_a$ le lunghezze ottimali dei blocchi sono $m,\ m,\ m+1,\ m+2,\ m+3,\ \dots$ **In generale il numero di bit aggiuntivi per ogni blocco, a partire dal terzo, è dato da $t_m/t_a$.**

**Esempio (p.16):** adder da 64 bit con $t_m = t_a$.
- Soluzione iniziale: $p^*=m^*=8$, ritardo $= 8\,t_a + 7\,t_m = 15\,t_a$.
- Suddivisione ottimizzata: **$7,\ 7,\ 8,\ 9,\ 10,\ 11,\ 12$** (somma $64$, bastano 7 stadi). Ritardo $=7\,t_a + 6\,t_m = 13\,t_a$.

> 🧩 Derivazione mia (verifica dell'esempio): il riporto del primo blocco è pronto a 7; ogni mux aggiunge 1, quindi il select del blocco $j$ ($j\ge2$) arriva a $7 + (j-2)$ e i dati del blocco con $m_j$ bit sono pronti a $m_j$. Si ha attesa nulla se $m_j \le 7 + (j-2)$: dimensioni $7,7,8,9,10,11,12$. Il riporto finale esce a $7 + 6 = 13$.

> 🧩 Regola generale (derivata dai ragionamenti degli appunti, v. sotto): con $m_1$ i bit del primo blocco, il select del blocco $j\ge2$ arriva a $m_1t_a + (j-2)\,t_m$ e i dati sono pronti a $m_j t_a$; quindi, con bit interi,
> $$m_j = m_1 + \Big\lfloor (j-2)\,\frac{t_m}{t_a}\Big\rfloor$$
> Il secondo blocco, che ha il select al tempo $m_1t_a$, **non** può essere più grande del primo.

#### ✍️ Il rapporto con i tempi di propagazione · [[Lez011-adder.pdf#page=4|p. 4]], [[Lez011-adder.pdf#page=17|p. 17]]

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

### 4. Generazione e propagazione del carry · [[Lez011-adder.pdf#page=19|p. 19]]–[[Lez011-adder.pdf#page=21|21]]

#### Il full-adder con $p$ e $g$ · [[Lez011-adder.pdf#page=19|p. 19]]

Si osserva la tabella di verità di un full-adder (ingressi $a, b, C_{in}$; uscita $C_{out}$) accanto a due nuovi segnali:
- $p = a\oplus b$ è il segnale di **propagazione** del riporto;
- $g = a\cdot b$ è il segnale di **generazione** del riporto.

![[lez011-adder-p19-full-adder-p-g.png]]
*p.19: tabella di verità con le colonne $p=a\oplus b$ e $g=a\cdot b$.*

Il riporto uscente è 1 se è attivo il segnale di generazione (**indipendentemente dal riporto entrante**) e inoltre se è attivo il segnale di propagazione **ed** il riporto entrante è 1:

> 🧮 $$C_{out} = p\,C_{in} + g\qquad\text{con}\qquad p\cdot g = 0$$

Perché $p\cdot g=0$: $p=1$ vuol dire $a\ne b$, $g=1$ vuol dire $a=b=1$; i due casi si escludono.

✍️ p.3: $g_i = a_i b_i$, $p_i = a_i\oplus b_i$, «l'and fra questi due è sempre zero». ✍️ p.5: $g_i=A_iB_i$ è il **carry** e **è un half-adder**; $p_i = A_i\oplus B_i$ è la **somma** (della coppia di bit).

#### Il riporto in funzione di $g$ e $p$ · [[Lez011-adder.pdf#page=20|p. 20]]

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

#### Quando il riporto di un blocco dipende dal riporto entrante · [[Lez011-adder.pdf#page=21|p. 21]]

Si considerano i bit da 0 a 2 come un unico blocco. Il riporto prodotto sarà 1 se:
- il carry **si genera nel blocco** ($G_{[2:0]}=1$), oppure
- il carry in ingresso è alto **ed** il carry **si propaga attraverso il blocco** ($P_{[2:0]}=1$).

**Nota importante:** il riporto prodotto dal blocco **dipende dal riporto entrante se e solo se $P_{[2:0]}=1$**; in questo caso il riporto uscente **coincide** con il riporto entrante. Se $P_{[2:0]}=0$ il riporto del blocco potrà essere 0 oppure 1, ma **non dipenderà** dal valore di $C_{in}$.

---

### 5. Carry skip adder · [[Lez011-adder.pdf#page=22|p. 22]]–[[Lez011-adder.pdf#page=31|31]]

#### L'idea · [[Lez011-adder.pdf#page=22|p. 22]]

Il riporto prodotto da un blocco dipende dal riporto entrante se e solo se $P_{[i:0]}=1$, e in questo caso **coincide** con il riporto entrante. Dunque **se $P_{[i:0]}=1$ non è necessario attendere** che il riporto venga calcolato dentro il blocco: **si può riportare subito il riporto entrante all'uscita del blocco**. Questa osservazione è alla base dell'adder carry-skip.

#### La struttura · [[Lez011-adder.pdf#page=23|p. 23]]

Come per il carry select, l'addizionatore a $N$ bit è diviso in $P$ blocchi da $M$ bit, $N=P\cdot M$.
- **Ogni blocco, anche il primo**, è composto da un adder a propagazione del riporto e da un multiplexer.
- Ogni blocco deve inoltre **valutare il segnale di block propagate $P$**.
- In uscita il mux fornisce il **riporto di ingresso** (se $P=1$) oppure il **carry calcolato dall'adder a propagazione del riporto** (se $P=0$).

![[lez011-adder-p23-carry-skip-struttura.png]]
*p.23: quattro blocchi da 4 bit con i segnali $P_{[3:0]}$, $P_{[7:4]}$, $P_{[11:8]}$ che pilotano i mux.*

✍️ Appunti di p.3: lo schema a mano è una catena di blocchi «$m$ adder» con uscite CARRY e il segnale di propagazione $G_p$; ogni mux sceglie fra il carry dell'adder e il riporto entrante. L'autore ricava $t_p = 2\,m\,T_{FA} + (p-1)\,T_M = \dfrac{2n}{p}\,T_{FA} + (p-1)\,T_M$ e scrive che è **identica al risultato precedente** (la formula del carry select), con $2n/p$ al posto di $n/p$. Annota anche «se $G$ è zero devo aspettare il carry» (❓ scritto $G$, ma per il contesto è il segnale di propagazione di blocco: se il blocco non propaga, il mux prende il carry calcolato dall'adder) e che i blocchi **sono molto semplici ⇒ interconnessioni corte, locali**.

![[lez011-adder-p3-appunti-carry-skip.png]]
*p.3: appunti a mano su $p_{opt}$ del carry select, su generazione e propagazione e sul carry skip.*

#### I ritardi di $C_{12}$ nei diversi casi · [[Lez011-adder.pdf#page=24|p. 24]]–[[Lez011-adder.pdf#page=28|28]]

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

#### Il cammino critico · [[Lez011-adder.pdf#page=29|p. 29]]

- Cammino critico per $C_{12}$: $4t_a + 3t_m$ (il riporto parte dal primo bit del primo blocco, attraversa tutto il primo blocco e poi i tre mux).
- Cammino critico per $S_{15}$: $4t_a + 3t_m + 4t_a$, perché dopo $C_{12}$ il riporto deve attraversare il quarto blocco per produrre l'ultima somma.
- **In generale:**

> 🧮 $$\text{Cammino critico} = 2M\,t_a + (P-1)\,t_m\qquad(\text{carry select: } M\,t_a + (P-1)\,t_m)$$

![[lez011-adder-p29-carry-skip-cammino-critico.png]]
*p.29: il cammino critico (in verde) per $S_{15}$ e l'annotazione a penna sul riporto dell'ultimo blocco.*

✍️ Annotazione a penna sulla slide: il ritardo del riporto dell'ultimo mux «invece può essere $4T_A + 4T_m$ se $P_{[12:15]}=0$; invece è $4T_m$ se $P_{[12:15]}=1$ e tutti gli altri restano ad 1» (❓ prima parola della frase poco leggibile).

#### Ottimizzazione di $M$ e $P$ · [[Lez011-adder.pdf#page=30|p. 30]]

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

#### Confronto con il carry select · [[Lez011-adder.pdf#page=31|p. 31]]

- Carry skip: $t^* = 2\sqrt{2n\,t_at_m} - t_m$. Carry select: $t^* = 2\sqrt{n\,t_at_m} - t_m$.
- In entrambi i circuiti il ritardo è **proporzionale alla radice di $N$**.
- Il carry skip è **leggermente più lento**. 🧩 Nelle formule il termine dominante ha un fattore $\sqrt2$ in più.
- Il carry skip è **più semplice** di un carry select, quindi ha **minore area**.

✍️ p.6, la tabella riassuntiva dell'autore (v. §9): il carry skip ha area $A\simeq N\,A_{FA}$ e potenza $P\simeq N\,P_{FA}$, contro il doppio del carry select.

---

### 6. False path e ridondanza · [[Lez011-adder.pdf#page=32|p. 32]]–[[Lez011-adder.pdf#page=33|33]]

#### Il cammino falso · [[Lez011-adder.pdf#page=32|p. 32]]

**Cammino falso (false path):** non è possibile individuare un insieme di ingressi che consenta a un segnale di propagarsi attraverso il cammino stesso.

![[lez011-adder-p32-false-path.png]]
*p.32: il cammino verde attraversa i quattro blocchi.*

Il cammino verde in figura è un false path: il cammino prevede, **per ogni blocco, $BP=0$ e, contemporaneamente, il riporto uscente funzione del riporto entrante**. Le due condizioni **non possono verificarsi insieme**, perché $BP\cdot BG = 0$ (propagate e generate di blocco si escludono).

> 🧩 Conseguenza (mia): il cammino che attraversa tutti i full-adder di tutti i blocchi sembrerebbe il più lungo, ma non può mai essere attivato; il ritardo che conta è quello dei cammini veri, calcolati nel §5.

#### Circuito ridondante · [[Lez011-adder.pdf#page=33|p. 33]]

- Se i segnali di block propagate $BP$ sono **stuck-at-0**, l'addizionatore diventa un **circuito a propagazione del riporto** che, sebbene più lento, **realizza comunque la stessa funzione logica**.
- In questo caso la **ridondanza logica** è introdotta **appositamente per migliorare le prestazioni**.
- Per **agevolare il testing** è necessario modificare il circuito, rendendo ad esempio **«visibili» in uscita i segnali $BP$**.

---

### 7. Carry skip migliorato, blocchi di dimensioni diverse · [[Lez011-adder.pdf#page=34|p. 34]]–[[Lez011-adder.pdf#page=43|43]], [[Lez011-adder.pdf#page=4|p. 4]], [[Lez011-adder.pdf#page=43|p. 43]]

**L'obiettivo.** Con blocchi tutti uguali, l'adder carry skip ha un ritardo fissato dalle dimensioni dei blocchi. Si vuole **far entrare più bit nello stesso ritardo** (oppure, a parità di bit, usare meno blocchi e quindi meno multiplexer). Per decidere **quali blocchi si possono allargare senza peggiorare il ritardo** bisogna sapere **a quale istante è pronto ogni segnale**. Questo è lo scopo delle tabelle di pp. 34–42. Qui prima si spiega **come si calcolano gli istanti**, poi si leggono le tabelle, poi si ricava la regola.

#### 7.1 Come si calcola l'istante in cui è pronto ogni segnale · [[Lez011-adder.pdf#page=34|p. 34]]–[[Lez011-adder.pdf#page=35|35]]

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

#### 7.2 Da che cosa dipende il ritardo massimo

Il cammino critico è: ripple nel **primo** blocco, poi **un mux per ogni blocco** (i $P-1$ mux in cui il riporto salta), poi ripple nell'**ultimo** blocco:

> 🧮 $$T = m_1\,t_a + (P-1)\,t_m + m_P\,t_a$$

con $m_1$ e $m_P$ i bit del primo e dell'ultimo blocco. Nell'esempio: $4 + 3 + 4 = 11$. Per blocchi uguali è la formula $2M\,t_a+(P-1)\,t_m$ di p.29. ✍️ Sulla slide di p.43 l'autore scrive lo stesso, nel caso peggiore: «$P_0=0,\ P_1=P_2=\dots=1$ ⇒ $t = m\,T_A + (p-1)\,T_M + m\,T_A$» (ritardo della somma).

**Osservazione chiave:** nella formula **non compaiono i blocchi centrali**. Finché un blocco centrale non diventa lui stesso critico, si può **allargare senza aumentare $T$**. Allargare i blocchi centrali permette di usare **meno blocchi** per lo stesso $N$, cioè un $P$ più piccolo e un termine $(P-1)\,t_m$ più piccolo, **tenendo piccoli il primo e l'ultimo**.

#### 7.3 Quanto può crescere un blocco centrale: due condizioni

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

#### 7.4 Le sei modifiche delle slide · [[Lez011-adder.pdf#page=36|p. 36]]–[[Lez011-adder.pdf#page=42|42]]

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

#### 7.5 La distribuzione ottima · [[Lez011-adder.pdf#page=43|p. 43]]

Le due condizioni, scritte per il blocco $k$ ($2\le k\le P-1$) con $\tau = t_m/t_a$, e con $t_{in}(k)=m_1t_a+(k-1)\,t_m$ (perché ogni mux aggiunge $t_m$ e $C_4$ esce a $m_1 t_a + t_m$), danno:

> 🧩 $$m_k \le m_1 + (k-1)\,\tau\quad(\text{A}),\qquad m_k \le m_P + (P-k)\,\tau\quad(\text{B}),\qquad\text{quindi}\quad m_k=\min\big(m_1+(k-1)\tau,\ m_P+(P-k)\tau\big)$$

(La B segue da $t_{in}(k)+m_kt_a\le T=(m_1+m_P)t_a+(P-1)t_m$.) Il minimo fra una retta crescente e una decrescente è una **forma a triangolo**, con **le due pendenze uguali a $\tau=t_m/t_a$**: è esattamente il grafico della slide.

![[lez011-adder-p43-carry-skip-distribuzione-blocchi.png]]
*p.43: sull'asse orizzontale il blocco ($p$), su quello verticale il numero di bit del blocco ($m$); il primo e l'ultimo blocco stanno al livello tratteggiato, i blocchi centrali salgono e poi scendono, con una pendenza che dipende da $t_m/t_a$.*

Quindi: **i blocchi di dimensione massima sono quelli al centro**, e **non si possono aumentare il primo e l'ultimo** (la slide: «è possibile aumentare le dimensioni dei blocchi compresi fra il secondo ed il penultimo»).

> 🧩 Esempio numerico (mio). $t_m=t_a$ ($\tau=1$), $m_1=m_P=4$, $P=6$ blocchi. Le dimensioni sono $m_k=\min(4+(k-1),\ 4+(6-k))$ per $k=2..5$: $\;5,\ 6,\ 6,\ 5$. La struttura $4,5,6,6,5,4$ somma **30 bit** con $T=(4+4)\,t_a+5\,t_m=13$. Con blocchi tutti uguali da 4 bit servirebbero 8 blocchi per coprire 30 bit, con $T=2\cdot4+7=15$ (e l'ottimo continuo di p.30 per $N=30$ è $2\sqrt{2\cdot30}-1\approx14.5$).

✍️ p.4 (parte bassa): «una cosa analoga possiamo fare per le carry skip. Non posso aumentare il numero di bit degli stadi esterni; invece posso pensare di aumentare i bit negli stadi centrali», con il disegno di un triangolo.

---

### 8. Adder parallel prefix · [[Lez011-adder.pdf#page=44|p. 44]]–[[Lez011-adder.pdf#page=61|61]]

#### Il calcolo di tutti i riporti in parallelo · [[Lez011-adder.pdf#page=45|p. 45]]–[[Lez011-adder.pdf#page=46|46]]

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

#### Struttura di base: tre blocchi · [[Lez011-adder.pdf#page=47|p. 47]]–[[Lez011-adder.pdf#page=49|49]]

1. Il **primo blocco** calcola i segnali di generazione e propagazione per tutti i bit: $g_i = a_i\,b_i$, $p_i = a_i\oplus b_i$, $i=0..N-1$ (nella figura di p.48, la **Bitwise PG Logic**; ogni coppia $(g_i,p_i)$ è un **half-adder**, p.49).
2. Il **secondo** è dedicato al **calcolo veloce dei riporti** (**Group PG Logic**).
3. Il **terzo** calcola le somme come $S_i = p_i\oplus c_i$ (**Sum Logic**).

> **Il blocco critico è il calcolo veloce dei riporti.**

![[lez011-adder-p48-parallel-prefix-tre-blocchi.png]]
*p.48: i tre blocchi per un adder a 4 bit: Bitwise PG Logic, Group PG Logic (riporti $C_1=G_{0:0}$, $C_2=G_{1:0}$, $C_3=G_{2:0}$), Sum Logic.*

![[lez011-adder-p49-parallel-prefix-half-adder.png]]
*p.49: il calcolo di $p_i$ e $g_i$ è un half-adder (porta NAND per $g_i$, porta OR e NAND per $p_i$, con inverter in uscita).*

#### Il problema delle porte complesse · [[Lez011-adder.pdf#page=50|p. 50]]–[[Lez011-adder.pdf#page=51|51]]

Si possono calcolare in parallelo tutti i riporti **implementando direttamente le equazioni**. **Il problema è la complessità delle porte logiche**, che risulteranno **lente** (**logical effort molto elevato**). La slide propone un esercizio: «Provate a disegnare la porta CMOS che implementa $G_{6:0}$».

Il problema del calcolo dei riporti appartiene alla classe più generale dei problemi noti come **parallel prefix** (p.51).

#### Il problema parallel-prefix e l'operatore associativo · [[Lez011-adder.pdf#page=52|p. 52]]–[[Lez011-adder.pdf#page=55|55]]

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

#### Le soluzioni del problema parallel-prefix · [[Lez011-adder.pdf#page=56|p. 56]]–[[Lez011-adder.pdf#page=58|58]]

1. **Ripple** (p.56): si calcolano tutte le uscite necessarie con **soli tre blocchi** ($N-1$ operatori in cascata). Topologia più semplice **ma più lenta**, $T\propto N$.
2. **Albero** (p.57): $T\propto\log_2 N$, ma **manca un'uscita** ($A_0\Diamond A_1\Diamond A_2$ non compare).
3. **Albero completo** (p.58): tutte le uscite, $T\propto\log_2 N$.

![[lez011-adder-p56-parallel-prefix-ripple.png]]
*p.56: soluzione ripple, tre blocchi in cascata.*

![[lez011-adder-p58-parallel-prefix-albero-completo.png]]
*p.58: topologia ad albero completa; in arancione le celle che completano le uscite mancanti.*

#### Gli adder di Sklansky e di Kogge-Stone · [[Lez011-adder.pdf#page=59|p. 59]]–[[Lez011-adder.pdf#page=61|61]]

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

### 9. Confronto fra gli adder · [[Lez011-adder.pdf#page=62|p. 62]], [[Lez011-adder.pdf#page=6|p. 6]]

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

### 10. Addizionatori multi-operando e carry-save · [[Lez011-adder.pdf#page=63|p. 63]]–[[Lez011-adder.pdf#page=67|67]]

#### Sommare quattro numeri · [[Lez011-adder.pdf#page=63|p. 63]]–[[Lez011-adder.pdf#page=65|65]]

Si deve calcolare $Y = A + B + C + D$.
- **Approccio più semplice:** tre adder in cascata, $Y=(((A+B)+C)+D)$ (p.63).
- **Con tre adder carry-ripple** (p.64): il cammino critico **attraversa 8 full-adder** (per parole da 4 bit); **ci sono più cammini con il ritardo massimo**. **Sostituendo uno solo degli addizionatori con una topologia veloce non si ottiene un miglioramento evidente del ritardo.**
- **Si sfrutta l'associatività:** $Y=(A+B)+(C+D)$ (p.65): le due somme di coppia sono in parallelo. Sono comunque **necessari tre addizionatori, e devono essere tutti e tre veloci** se si vuole velocizzare il calcolo di $Y$.

![[lez011-adder-p64-multi-operando-cammino-critico.png]]
*p.64: tre adder carry-ripple in cascata, con due cammini critici (verde e blu) da 8 full-adder.*

![[lez011-adder-p65-multi-operando-associativita.png]]
*p.65: $Y=(A+B)+(C+D)$.*

#### Carry-save · [[Lez011-adder.pdf#page=66|p. 66]]–[[Lez011-adder.pdf#page=67|67]]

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

### Domande aperte

- ❓ Notazione dell'operatore $\Diamond$ a p.53: apici scambiati rispetto al calcolo di p.54 (v. §8).
- ❓ Negli appunti, $m$ e $n$ sono scritti in modo simile e il rapporto dei tempi compare in due forme ($T_{FA}/T_{MUX}$ a p.17 in alto, $i\,T_{MUX}/T_{FA}$ più sotto): v. §3.
- ❓ Annotazione a p.3 «se $G$ è zero devo aspettare Carry»: lettura data nel §5.
- Esercizio proposto a p.50: disegnare la porta CMOS che implementa $G_{6:0}$ (non svolto nelle slide).
- I **moltiplicatori** elencati a p.7 non compaiono in questo PDF: sono trattati in [[lez012-multiplier]] (Lezione 16).
- Il carry-skip con il segnale BP bloccato a 0 è un esempio di circuito ridondante (non testabile): vedi [[lez014-testing]] (Lezione 17).

---

### Per l'esame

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

## Lezione 16 — Moltiplicatori

*Fonte: Lez012-multiplier.pdf (1-48 pagine).*

> PDF: Lez012-multiplier.pdf (48 slide, nessuna pagina a mano). Il numero di pagina del PDF coincide con quello stampato sulle slide (p.2 = slide 2). Le figure estratte sono in `raw/assets/lez012-multiplier-p*`.

La lezione è il seguito di [[lez011-adder]]: lì si è visto **come sommare** in modo veloce, qui si usano i sommatori per **moltiplicare**. Una moltiplicazione binaria è una **somma di prodotti parziali**, quindi il problema è sommare molti addendi in poco tempo. Le architetture della lezione cambiano il **modo di sommarli**:

- **array multiplier** (a matrice), con il riporto che si propaga lungo le righe: ritardo $(3N-2)\,t_B$;
- **array carry-save**, con il riporto mandato alla riga sotto e un addizionatore finale (**VMA**): ritardo $N\,t_B + t_{VMA}$;
- **moltiplicatore-accumulatore (MAC)** e **moltiplicatori pipelined**;
- **numeri con segno** (complemento a 2);
- **moltiplicatori veloci ad albero**, **Wallace** e **Dadda**: ritardo $k\,t_{fa} + t_{VMA}$ con $k\propto\log_{3/2}N$;
- **recoding di Booth**, che dimezza il numero di prodotti parziali.

**Simboli.** $N$ è il numero di bit di ciascun operando (le slide a volte scrivono $n$). $t_B$ (p.10, 14; $T_b$ a p.6) è il ritardo di una **cella** dell'array, cioè di un AND più un full-adder. $t_{fa}$ è il ritardo di un full-adder, $t_{ha}$ quello di un half-adder, $t_{VMA}$ quello dell'addizionatore finale (Vector Merging Adder). $t_q$ e $t_s$ (p.14) sono il clock-to-q e il setup dei registri, v. [[lez010-timing]].

---

### 1. La moltiplicazione binaria · [[Lez012-multiplier.pdf#page=2|p. 2]]–[[Lez012-multiplier.pdf#page=3|3]]

#### L'algoritmo elementare · [[Lez012-multiplier.pdf#page=2|p. 2]]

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

#### Dimensioni · [[Lez012-multiplier.pdf#page=3|p. 3]]

- Due operandi a $N$ bit danno un risultato a **$2N$ bit**.
- Servono **$N^2$ porte AND a due ingressi** per calcolare i prodotti parziali: il prodotto parziale $a_i b_j$ è un AND.
- I prodotti parziali devono poi essere **sommati fra loro** per ottenere il prodotto. Il costo del moltiplicatore è quasi tutto in questa somma.

> 🧩 Perché $2N$ bit bastano: il prodotto massimo è $(2^N-1)^2=2^{2N}-2^{N+1}+1<2^{2N}$.

---

### 2. L'array multiplier · [[Lez012-multiplier.pdf#page=4|p. 4]]–[[Lez012-multiplier.pdf#page=8|8]]

#### Struttura · [[Lez012-multiplier.pdf#page=4|p. 4]]

Il moltiplicatore a matrice (*array multiplier*) **realizza in hardware l'algoritmo elementare** della moltiplicazione. La figura è per $N=3$ ($a_2a_1a_0\times b_2b_1b_0$, uscite $y_5\dots y_0$):

![[lez012-multiplier-p4-array-multiplier-struttura.png]]
*p.4: matrice di 3×3 celle; a sinistra, la tabella dei prodotti parziali $a_ib_j$.*

- Le celle su una **stessa riga** sono pilotate da un medesimo ingresso $a_i$.
- Le celle su una **stessa diagonale** sono pilotate da un medesimo $b_j$.

#### La cella · [[Lez012-multiplier.pdf#page=5|p. 5]]

![[lez012-multiplier-p5-array-multiplier-cella.png]]
*p.5: struttura interna di ogni cella: AND, full-adder, ingressi $a_i$, $b_j$, $C_{in}$, uscite $C_{out}$ e $S$.*

- Ogni cella include una **AND** per il prodotto parziale e un **full-adder** per sommarlo agli altri.
- Il **riporto si propaga orizzontalmente**. Al termine di una riga si trasmette alla riga sottostante.

#### Il ritardo · [[Lez012-multiplier.pdf#page=6|p. 6]]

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

#### Un'analisi più accurata · [[Lez012-multiplier.pdf#page=7|p. 7]]

![[lez012-multiplier-p7-array-multiplier-semplificato.png]]
*p.7: la stessa matrice di p.6 con il cammino evidenziato.*

La slide osserva che l'analisi precedente è **semplificata**:
- nella **prima riga non si genera alcun riporto** (non serve nessun full-adder);
- in altre celle si sommano **solo due contributi**, e si possono usare **half-adder**.

#### L'array 4×4 con HA e FA · [[Lez012-multiplier.pdf#page=8|p. 8]]

![[lez012-multiplier-p8-array-multiplier-4x4-ha-fa.png]]
*p.8: array $4\times4$: le AND per i prodotti parziali $X_iY_j$, le celle HA e FA, le uscite $Z_0\dots Z_7$.*

La figura mostra le porte AND ($X_i$ con $Y_j$) e la matrice delle celle sommatrici, con le uscite $Z_0\dots Z_7$ (le uscite $Z_0$, $Z_1$, $Z_2$ escono dalla colonna di destra, $Z_3\dots Z_7$ dall'ultima riga). Le tre righe di celle sono, dall'alto in basso:
- riga 1: $HA,\ FA,\ FA,\ HA$;
- riga 2 (in grigio sulla slide): $FA,\ FA,\ FA,\ HA$;
- riga 3: $FA,\ FA,\ FA,\ HA$ (la cella più a sinistra produce $Z_7$).

> 🧩 Conteggio (mio, verificabile sulla figura). Con $N=4$ i prodotti parziali sono $N^2=16$ bit e il risultato ne ha 8. Ogni full-adder prende 3 bit e ne restituisce 2 (sommo e riporto), quindi **toglie un bit**. L'half-adder prende 2 bit e ne restituisce 2, quindi non ne toglie. Per passare da 16 a 8 bit servono $16-8=8$ full-adder, e infatti nella figura ce ne sono $8$ (due nella riga 1, tre ciascuna nelle righe 2 e 3), più $4$ half-adder, per un totale di $12=N(N-1)$ celle.

> ❓ La slide non dice perché la seconda riga è in grigio (probabilmente solo per evidenziare una riga tipica).

---

### 3. L'array multiplier carry-save · [[Lez012-multiplier.pdf#page=9|p. 9]]–[[Lez012-multiplier.pdf#page=10|10]]

#### L'idea · [[Lez012-multiplier.pdf#page=9|p. 9]]

![[lez012-multiplier-p9-carry-save-struttura.png]]
*p.9: array carry-save, con il VMA in basso.*

Per ridurre il ritardo si usa la **tecnica carry-save** per sommare i prodotti parziali (v. anche [[lez011-adder]], §10): **il riporto di ogni cella viene inviato alla cella sottostante**, invece che alla cella adiacente. Le celle elementari sono quelle di p.5. Poiché i riporti non sono propagati, **serve un addizionatore finale** (**Vector Merging Adder, VMA**) che li somma alle somme.

#### Il ritardo · [[Lez012-multiplier.pdf#page=10|p. 10]]

![[lez012-multiplier-p10-carry-save-ritardo.png]]
*p.10: il cammino critico (in arancione): una diagonale dell'array e poi il VMA.*

> 🧮 $$t_p=n\cdot t_B+t_{VMA}$$

- Se il **VMA è a propagazione del riporto**: $t_{VMA}\simeq n\,t_B$, quindi $t_p\simeq 2\,n\,t_B$.
- Con un **VMA carry-look-ahead**: $t_p\simeq n\,t_B$.
- **La struttura carry-save è preferibile** all'array multiplier (che ha $3N-2\simeq 3N$ celle sul cammino critico).

> 🧩 Perché si risparmia. Nell'array ordinario il riporto percorre in orizzontale **tutta l'ultima riga** ($N\,t_B$), in aggiunta a una discesa di circa $2N\,t_B$. Nel carry-save il riporto scende di una riga alla volta insieme alla somma e non fa mai strada orizzontale: resta una **sola discesa** di circa $N\,t_B$ e il costo della propagazione compare **una volta**, nel VMA. Rimpiazzando l'ultima riga con un VMA veloce (look-ahead, $\propto\log N$, v. [[lez011-adder]]) quel termine diventa trascurabile.

> 🧩 Coerenza con p.36. Per $N=5$ la slide di p.36 scrive $T_p=3\,t_{fa}+t_{ha}+t_{VMA}$: sono $4=N-1$ livelli di celle (la prima riga ha gli half-adder), compatibili con l'approssimazione $\simeq N\,t_B$ di p.10.

---

### 4. Il moltiplicatore-accumulatore, MAC · [[Lez012-multiplier.pdf#page=11|p. 11]]

Il MAC **realizza direttamente la funzione $y=A\cdot B+C$**.

![[lez012-multiplier-p11-mac.png]]
*p.11: l'array carry-save con gli ingressi $c_0\dots c_5$ al posto dei collegamenti a massa; il VMA produce $y_5\dots y_3$.*

> 🧩 Lettura della figura (mia, confronto con p.9–10). Nel moltiplicatore di p.9 alcuni ingressi delle celle del bordo sono **collegati a massa** (zero). Nel MAC gli stessi ingressi ricevono i bit di $C$: $c_0,c_1,c_2$ in testa alla prima riga, $c_3$ e $c_4$ sul lato sinistro delle righe, $c_5$ direttamente nel VMA. Ogni bit entra dove il suo peso è lo stesso, quindi **l'addendo $C$ si somma senza aggiungere né celle né ritardo** (le celle c'erano già e sommavano zero).

---

### 5. I moltiplicatori pipelined · [[Lez012-multiplier.pdf#page=12|p. 12]]–[[Lez012-multiplier.pdf#page=14|14]]

#### Perché si usa il pipelining · [[Lez012-multiplier.pdf#page=12|p. 12]]

I moltiplicatori sono il **«collo di bottiglia»** in molte applicazioni di **digital signal processing**, in cui il requisito di funzionamento in real-time impone **vincoli stringenti al periodo del clock**. La tecnica di pipelining **spezza il cammino critico con l'introduzione di registri ausiliari** e viene spesso usata nei moltiplicatori ad alte prestazioni. Il pipelining è quello visto in [[lez010-timing]].

#### Dove si taglia · [[Lez012-multiplier.pdf#page=13|p. 13]]

![[lez012-multiplier-p13-pipelined-registri.png]]
*p.13: la figura è un MAC; le linee tratteggiate sono le sezioni di taglio, i punti $\bullet$ i registri di pipelining.*

Bisogna individuare le **sezioni lungo le quali tagliare il ritardo combinatorio**, inserendo i **registri di pipelining**, indicati con dei punti ($\bullet$). Ogni linea tratteggiata attraversa tutti i fili della matrice: su ciascun filo c'è un registro. I fili dei **dati ancora da usare** ($a_i$, $b_j$, $c_i$) hanno anch'essi un registro a ogni taglio, perché devono arrivare alla riga successiva con lo stesso ritardo dei dati già calcolati. Le linee blu sono l'ingresso e l'uscita. In basso a destra la slide riporta la dicitura «F-F (dipendenti dalla latenza del VMA pipelined)»: sono i flip-flop in numero legato alla latenza del VMA.

#### Il periodo del clock · [[Lez012-multiplier.pdf#page=14|p. 14]]

![[lez012-multiplier-p14-pipelined-vma.png]]
*p.14: caso in cui il VMA sia a sua volta pipelined, con un livello di pipelining.*

La figura considera il caso in cui **il VMA sia esso stesso pipelined**, con un livello di pipelining. Il periodo del clock deve soddisfare:

- un livello di pipelining **fra un blocco ed il successivo** (cioè dopo ogni riga di celle):
$$T_{ck}\ge t_q+t_s+\max(t_B,\ t_{VMA})$$
- un livello di pipelining **ogni due blocchi**:
$$T_{ck}\ge t_q+t_s+\max(2\,t_B,\ t_{VMA})$$

> 🧩 Da dove vengono. Il vincolo di base è $T_{ck}\ge t_q+t_{logica}+t_s$ ([[lez010-timing]]): ciò che sta **fra due registri consecutivi** è la logica. Se si taglia dopo ogni riga, fra due registri c'è **una cella** ($t_B$) oppure il VMA ($t_{VMA}$), e il clock deve reggere **la più lenta** delle due: da qui il $\max$. Se si taglia ogni due righe, la logica fra due registri sono **due celle** ($2t_B$). Si risparmiano registri e si allunga il periodo. (Il pipelining non riduce il ritardo di un singolo prodotto, anzi aggiunge latenza di cicli: aumenta la **frequenza** con cui si possono avviare nuove moltiplicazioni.)

---

### 6. I moltiplicatori di numeri con segno · [[Lez012-multiplier.pdf#page=15|p. 15]]–[[Lez012-multiplier.pdf#page=21|21]]

#### Il problema · [[Lez012-multiplier.pdf#page=15|p. 15]]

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

#### Sottrarre = sommare il complemento a 2 · [[Lez012-multiplier.pdf#page=16|p. 16]]

![[lez012-multiplier-p16-segno-complemento.png]]
*p.16: i termini con il segno negativo vanno complementati a 2.*

- **Alcuni termini vanno sommati, altri sottratti.**
- Per i termini con il segno negativo si effettua prima il **complemento a 2**, per poi sommarli agli altri termini.
- Il complemento a 2 si ottiene **negando i bit** e **aggiungendo un 1 meno significativo (LSB)**.
- Tutti gli addendi vanno rappresentati sullo **stesso numero di bit dell'uscita** (6 nell'esempio): **estensione del segno**.

#### Estensione del segno e termine costante · [[Lez012-multiplier.pdf#page=17|p. 17]]–[[Lez012-multiplier.pdf#page=18|18]]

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

#### La matrice finale · [[Lez012-multiplier.pdf#page=19|p. 19]]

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

#### Riordino e array con NAND · [[Lez012-multiplier.pdf#page=20|p. 20]]–[[Lez012-multiplier.pdf#page=21|21]]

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

### 7. I moltiplicatori veloci: il problema · [[Lez012-multiplier.pdf#page=22|p. 22]]

![[lez012-multiplier-p22-albero-matrice-5x5.png]]
*p.22: la matrice dei prodotti parziali di un moltiplicatore $5\times5$; ogni puntino è un termine $a_ib_j$.*

- Nei moltiplicatori **carry-save**: $T_p=N\,t_B+t_{VMA}$ (p.10).
- Con un **VMA veloce** (carry-look-ahead) **il collo di bottiglia rimane il fattore $N\,t_B$**.
- I **moltiplicatori veloci ad albero** consentono di **ridurre il termine $N\,t_B$**.

**Esempio: moltiplicatore $5\times5$.** La matrice dei prodotti parziali è disegnata con **puntini** che rappresentano i termini $a_ib_j$. L'**altezza** della matrice è il numero massimo di puntini in una colonna, qui **5**.

> 🧩 Le colonne sono i **pesi** $2^0\dots2^8$. Le altezze delle colonne si leggono dalla figura: $1,2,3,4,5,4,3,2,1$ (somma $25=N^2$ puntini), dal peso 0 al peso 8. Gli algoritmi seguenti lavorano per colonne.

---

### 8. Il moltiplicatore di Wallace · [[Lez012-multiplier.pdf#page=23|p. 23]]–[[Lez012-multiplier.pdf#page=29|29]]

**Idea (p.23).** Si **riduce la matrice dei prodotti parziali** usando **full-adder e half-adder** per sommare fra loro **termini dello stesso peso**. Si ripete finché l'altezza della matrice scende a 2: a quel punto i due termini rimasti in ogni colonna vanno al VMA.

#### I primi passi · [[Lez012-multiplier.pdf#page=23|p. 23]]–[[Lez012-multiplier.pdf#page=25|25]]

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

#### Il primo livello · [[Lez012-multiplier.pdf#page=26|p. 26]]

![[lez012-multiplier-p26-wallace-primo-livello.png]]
*p.26: dopo il primo livello l'altezza scende da 5 a 4.*

Si procede allo stesso modo per i bit di peso maggiore. **L'altezza passa da 5 a 4, con 3 half-adder e 5 full-adder.**

#### Il secondo e il terzo livello · [[Lez012-multiplier.pdf#page=27|p. 27]]–[[Lez012-multiplier.pdf#page=28|28]]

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

#### Quanti livelli servono · [[Lez012-multiplier.pdf#page=29|p. 29]]

![[lez012-multiplier-p29-wallace-fattore-3-2.png]]
*p.29: da un livello al successivo l'altezza si riduce di un fattore circa $3/2$.*

**Passando da un livello al successivo si riduce l'altezza della matrice di un fattore (circa) $3/2$.** In generale il tempo di propagazione è

> 🧮 $$t_p=k\,t_{fa}+t_{VMA},\qquad k\propto\log_{3/2}(N)$$

> 🧩 Perché $3/2$. Una colonna di $h$ termini si divide in circa $h/3$ terne; ogni full-adder lascia **1 somma nella stessa colonna**, e dalla colonna di destra arrivano **circa $h/3$ riporti** (uno per ogni suo FA). L'altezza nuova è quindi circa $\tfrac h3+\tfrac h3=\tfrac23h$. Dopo $k$ livelli l'altezza è circa $N\,(2/3)^k$; si arriva a 2 quando $(3/2)^k\simeq N/2$, cioè
> $$k\simeq\log_{3/2}(N/2)$$
> Per $N=5$: $\log_{1.5}(2.5)=\ln2.5/\ln1.5\simeq2.26$, e i livelli veri sono 3 (i livelli sono interi, si arrotonda per eccesso).

---

### 9. La successione di Dadda e il moltiplicatore di Dadda · [[Lez012-multiplier.pdf#page=30|p. 30]]–[[Lez012-multiplier.pdf#page=35|35]]

#### La successione · [[Lez012-multiplier.pdf#page=30|p. 30]]–[[Lez012-multiplier.pdf#page=31|31]]

**Idea.** Si guarda la riduzione **dall'ultimo livello verso il primo**. All'ultimo livello l'altezza deve essere $A_0=2$. Al livello precedente l'altezza può essere **al massimo** quella che con un livello si riduce a 2: $A_1=A_0\cdot\tfrac32=2\cdot\tfrac32=3$. Prima ancora: $A_2=A_1\cdot\tfrac32=3\cdot\tfrac32=\tfrac92=4.5$, **non potendo avere un'altezza frazionaria**, $A_2=4$. In generale:

> 🧮 $$A_{n+1}=\lfloor\tfrac32 A_n\rfloor,\qquad A_0=2$$

dove $\lfloor\cdot\rfloor$ è l'arrotondamento per difetto all'intero più vicino.

> 🧩 Passaggi della successione: $A_0=2$; $A_1=\lfloor3\rfloor=3$; $A_2=\lfloor4.5\rfloor=4$; $A_3=\lfloor6\rfloor=6$; $A_4=\lfloor9\rfloor=9$; $A_5=\lfloor13.5\rfloor=13$; $A_6=\lfloor19.5\rfloor=19$; $A_7=\lfloor28.5\rfloor=28$; $A_8=\lfloor42\rfloor=42$; $A_9=\lfloor63\rfloor=63$.

**Successione di Dadda: $2,3,4,6,9,13,\dots$** Se a un certo livello l'altezza è 5, **al passo successivo** deve essere **4**. Questa informazione si sfrutta **per evitare di inserire HA e FA dove non è strettamente necessario**: è il **moltiplicatore di Dadda**.

> 🧩 Quanti livelli servono per una matrice di altezza $N$: il minimo $L$ tale che $A_L\ge N$, cioè il numero di termini della successione **minori di $N$**. Per $N=5$: $2,3,4<5$, quindi $L=3$ (le altezze visitate sono $5\to4\to3\to2$).

![[grafico-moltiplicatori-livelli-riduzione.svg]]
*🧩 Grafico di funzione (script `output/grafici/genera_grafici_moltiplicatori.py`): livelli di riduzione al crescere di $N$. L'array carry-save ha $N-1$ livelli (a $N=5$: $3\,t_{fa}+t_{ha}$, p.36). L'albero ha il numero di termini di Dadda minori di $N$ (p.30–31), che segue l'andamento $\log_{3/2}(N/2)$ di p.29: $N=8\to4$, $N=16\to6$, $N=32\to8$, $N=64\to10$ livelli.*

#### I tre livelli del Dadda $5\times5$ · [[Lez012-multiplier.pdf#page=32|p. 32]]–[[Lez012-multiplier.pdf#page=34|34]]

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

### 10. Confronto fra i moltiplicatori · [[Lez012-multiplier.pdf#page=35|p. 35]]–[[Lez012-multiplier.pdf#page=37|37]]

#### Wallace contro Dadda · [[Lez012-multiplier.pdf#page=35|p. 35]]

![[lez012-multiplier-p35-confronto-wallace-dadda.png]]
*p.35: Wallace e Dadda affiancati.*

**La velocità è la stessa**: $T_p=3\,T_{fa}+T_{VMA}$ per entrambi (tre livelli).

| | Full-adder | Half-adder | VMA |
|---|---|---|---|
| Wallace | 9 | 12 | 6 bit |
| Dadda | 9 | 3 | 8 bit (più riporto) |

Dadda risparmia **9 half-adder** (12 contro 3) e paga un VMA più largo (8 bit contro 6). Vedi §8–9 per l'origine dei numeri.

#### Array carry-save contro Dadda · [[Lez012-multiplier.pdf#page=36|p. 36]]

![[lez012-multiplier-p36-confronto-array-dadda.png]]
*p.36: nell'array carry-save i quadratini bianchi sono half-adder, quelli blu full-adder.*

| | Velocità | Area |
|---|---|---|
| Array carry-save $5\times5$ | $T_p=3\,T_{fa}+T_{ha}+T_{VMA}$ | 12 FA + 4 HA + VMA a 4 bit |
| Dadda $5\times5$ | $T_p=3\,T_{fa}+T_{VMA}$ | 9 FA + 3 HA + VMA a 8 bit |

> 🧩 Controllo sui bit (stesso ragionamento di §8): con 12 FA da $25$ puntini ne restano $25-12=13=5\ (\text{uscite dirette }y_0\dots y_4)+4\cdot2\ (\text{VMA a 4 bit})$ ✓.

#### Conclusioni · [[Lez012-multiplier.pdf#page=37|p. 37]]

- I moltiplicatori **ad albero sono più veloci** degli array carry-save, **senza richiedere un particolare aumento di hardware**.
- **La differenza di velocità diventa sempre più grande** al crescere del numero di bit da sommare (il grafico di §9: $N-1$ contro $\log_{3/2}N$).
- Gli alberi si modificano facilmente per realizzare **moltiplicatori-accumulatori** o per moltiplicare **numeri in complementi alla base**.
- **L'unico vantaggio** degli array carry-save è la **regolarità**, che consente di realizzare circuiti **full-custom** molto compatti.
- Con metodologie basate su **celle standard, conviene sempre usare strutture ad albero**.

---

### 11. I moltiplicatori di Booth · [[Lez012-multiplier.pdf#page=38|p. 38]]–[[Lez012-multiplier.pdf#page=48|48]]

#### L'idea · [[Lez012-multiplier.pdf#page=38|p. 38]]

- Un'altra tecnica per ridurre i tempi di propagazione è la **transcodifica di uno dei due operandi**, detta **Booth recoding**.
- Lo scopo è **ridurre il numero di termini da sommare**.
- Si può usare **insieme a una topologia ad albero** (Wallace / Dadda) per ridurre ulteriormente i tempi.
- C'è un **overhead aggiuntivo**, dovuto alla transcodifica.

#### Il numero scritto a terne · [[Lez012-multiplier.pdf#page=39|p. 39]]–[[Lez012-multiplier.pdf#page=41|41]]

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

#### La tabella di ricodifica · [[Lez012-multiplier.pdf#page=42|p. 42]]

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

#### Il risultato · [[Lez012-multiplier.pdf#page=43|p. 43]]–[[Lez012-multiplier.pdf#page=44|44]]

> 🧮 $$Y=2^4C_4+2^2C_2+2^0C_0,\qquad C_i\in\{-2,-1,0,1,2\}$$

![[lez012-multiplier-p43-booth-risultato.png]]
*p.43: $Y=2^4C_4+2^2C_2+2^0C_0$ e il prodotto $Z=X\cdot Y$.*

**In questo modo il numero di cifre di $Y$ passa da 6 a 3.** Il prodotto è

> 🧮 $$Z=X\cdot Y=2^4\,XC_4+2^2\,XC_2+2^0\,XC_0$$

**Il numero di prodotti parziali da sommare si dimezza.** Il calcolo dei prodotti parziali è però più complesso (non è una semplice AND): $XC_i\in\{-2X,-X,0,X,2X\}$.

> 🧩 In generale, con $N$ bit (pari) i prodotti parziali passano da $N$ a $N/2$. In un albero l'altezza iniziale dimezzata toglie circa $\log_{3/2}2\simeq1.7$ livelli di riduzione (v. §8–9); il prezzo è la transcodifica e la logica più complessa per $\pm X,\ \pm2X$.

#### Il calcolo dei prodotti parziali · [[Lez012-multiplier.pdf#page=45|p. 45]]

![[lez012-multiplier-p45-booth-prodotti-parziali.png]]
*p.45: come si ottengono i cinque valori possibili di $XC_i$.*

I cinque casi $XC_i\in\{-2X,-X,0,X,2X\}$:

- $2X$: **shift a sinistra** di $X$ di un bit e aggiunta di uno $0$ come bit meno significativo;
- $X$: banale;
- $0$: banale;
- $-X$: si **complementano i bit** di $X$ e si **somma un 1** meno significativo;
- $-2X$: si complementano i bit di $X$, si somma un 1 meno significativo, si fa **uno shift a sinistra del risultato** e si aggiunge uno $0$ come bit meno significativo.

#### L'esempio · [[Lez012-multiplier.pdf#page=46|p. 46]]–[[Lez012-multiplier.pdf#page=48|48]]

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

### Domande aperte

- ❓ p.8: la slide non spiega perché la seconda riga dell'array 4×4 sia in grigio.
- ❓ p.14: il testo non precisa quanti livelli di pipelining la figura mostra; qui si legge dal disegno (linee tratteggiate) e dalle due formule di $T_{ck}$.
- ❓ p.10 e p.36 usano due stime per il carry-save: $t_p\simeq n\,t_B+t_{VMA}$ (p.10) e $3t_{fa}+t_{ha}+t_{VMA}$ per $N=5$ (p.36); si sono conciliate come $N-1$ livelli contro $\simeq N$.
- ❓ Il testo estratto del PDF non riporta le formule delle slide 15–21 e 39–44 (sono immagini): i passaggi sono stati letti sulle figure e verificati numericamente.
- Esercizi: la lezione non ne propone.

---

### Per l'esame

- **Moltiplicazione binaria:** prodotti parziali, $N^2$ AND, risultato a $2N$ bit; array multiplier, cella (AND+FA), cammino critico $T=(3N-2)\,t_B$ e come si conta.
- **Carry-save:** riporto alla riga sotto, VMA, $t_p=N\,t_B+t_{VMA}$ ($\simeq2N\,t_B$ con VMA ripple, $\simeq N\,t_B$ con look-ahead); perché è meglio dell'array.
- **MAC** $y=AB+C$ e **pipelining** dei moltiplicatori; i due vincoli $T_{ck}\ge t_q+t_s+\max(\cdot)$.
- **Numeri con segno:** matrice con segni, complemento a 2 delle righe negative, estensione del segno, costante correttiva $101000$ (3 bit), celle con NAND.
- **Wallace:** FA = compressore 3→2, riduzione per colonne, $k\propto\log_{3/2}N$; il $5\times5$: altezze $5\to4\to3\to2$, 9 FA + 12 HA, VMA a 6 bit, $t_p=3\,t_{fa}+t_{VMA}$.
- **Dadda:** successione $2,3,4,6,9,13,\dots$ con $A_{n+1}=\lfloor\tfrac32A_n\rfloor$; il $5\times5$: 9 FA + 3 HA, VMA a 8 bit; stessa velocità di Wallace con molti meno HA.
- **Confronto:** alberi più veloci degli array carry-save; unico vantaggio dell'array è la regolarità (full-custom); con celle standard conviene l'albero.
- **Booth:** terne $y_{i+1}y_iy_{i-1}$, $C_i=-2y_{i+1}+y_i+y_{i-1}\in\{-2,-1,0,1,2\}$, prodotti parziali dimezzati, come si calcolano $\pm X$ e $\pm2X$; esempio $10\cdot(-18)=-180$.

_Aggiornato: 2026-12-01 — ingest di Lez012-multiplier.pdf_

## Lezione 17 — Testing

*Fonte: Lez014-testing.pdf (1-95 pagine).*

> PDF: Lez014-testing.pdf (95 pagine, con appunti a mano del docente in blu). Fino a p.92 il numero di pagina del PDF coincide con quello stampato sulle slide. **La p.93 è una pagina di quaderno (a mano) senza numero di slide**: da p.94 in poi il numero stampato è quindi di una unità più basso (p.94 = slide 93, p.95 = slide 94). In questa lezione le pagine citate sono sempre quelle del PDF. Le figure estratte sono in `raw/assets/lez014-testing-p*`.

La lezione risponde a una domanda: **come si scoprono i chip difettosi dopo la fabbricazione**, ora che si sa quanto costano e perché si rompono ([[lez001-introduzione]]). Il percorso delle slide è:

1. **perché si testa** e quanto costa non farlo (la regola del 10);
2. **sistemi combinatori:** il test esaustivo è esponenziale, quindi si usano *modelli di guasto* (stuck-at-0/1) e si cercano pochi vettori di test con l'algoritmo *manifestazione → propagazione → consistenza*; i circuiti ridondanti non sono testabili; controllabilità e osservabilità; il test IDDQ;
3. **sistemi sequenziali:** la tecnica di **scan**, che riduce il test di una macchina a stati al test della sola parte combinatoria;
4. **BIST** (built-in self test): il chip si testa da solo con un generatore pseudo-casuale (**LFSR**) e un **signature analyzer**; la probabilità di **aliasing**.

**Simboli.** $n$ è il numero di ingressi di un sistema combinatorio, $K$ il numero dei suoi nodi interni; S-0 e S-1 (nelle figure di p.44 SA0 e SA1) sono i guasti *stuck-at-0* e *stuck-at-1*; $N$ nelle slide del «Test Example» (pp.44–49) è il **numero di vettori che evidenziano il guasto**; $f$ è la frequenza con cui si applicano i vettori ($T=1/f$); $N$ nelle slide dello scan e dell'LFSR (pp.71–95) è il numero di elementi del registro; $L$ e $R$ nell'aliasing (p.92, 94) sono la lunghezza in bit della sequenza d'ingresso e quella del registro di firma. I vettori di test dell'esempio di pp.29–43 si scrivono nell'ordine $(d,c,b,a)$, quelli del «Test Example» di pp.44–49 nell'ordine $\{A_3A_2A_1A_0\}$.

✍️ Appunti a mano di p.1: «15:30 Venerdì 28» (data e ora della lezione).

---

### 1. Perché si testa · [[Lez014-testing.pdf#page=2|p. 2]]–[[Lez014-testing.pdf#page=10|10]]

#### Necessità del testing · [[Lez014-testing.pdf#page=2|p. 2]]

- Un sistema integrato è realizzato con una **sequenza di processi tecnologici complessi**.
- C'è una **probabilità non trascurabile** che il chip realizzato sia difettoso, per imperfezioni (difetti) dei processi.
- Il rispetto delle regole di progetto a livello di layout **riduce, ma non elimina** la possibilità che il circuito sia difettoso.

#### Difetti e resa · [[Lez014-testing.pdf#page=3|p. 3]]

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

#### Che cos'è il testing · [[Lez014-testing.pdf#page=4|p. 4]]

- Il testing serve a **individuare e scartare i chip difettosi**.
- Si cercano i difetti indotti dalla tecnologia costruttiva (difetti «tecnologici»); si dà **per scontato che non ci siano errori logici di progetto**.
- Le macchine di testing verificano i chip **prima dell'incapsulamento**: scartare un chip incapsulato costa di più perché si perde anche il package.
- Le macchine di testing sono estremamente complicate e costose, quindi è importante **ridurre il tempo di testing**, così che un singolo macchinario testi quanti più chip possibile.

✍️ Appunti a mano di p.4: «più tardi ci accorgiamo dei difetti, più costa la riparazione» (lettura del primo rigo non del tutto certa).

#### Difficoltà: il tester · [[Lez014-testing.pdf#page=5|p. 5]]

![[lez014-testing-p5-tester-industriale.png]]
*p.5: un tester industriale (armadio «tester», «test head», «console»).*

I tester di produzione sono molto costosi: si deve **minimizzare il tempo passato sul tester**.

#### Si può evitare il testing? La regola del 10 · [[Lez014-testing.pdf#page=6|p. 6]]–[[Lez014-testing.pdf#page=8|8]]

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

#### Tutti i chip testati sono privi di guasti? · [[Lez014-testing.pdf#page=9|p. 9]]

- Un testing **esaustivo**, che assicuri al $100\%$ che il chip sia privo di difetti, è impossibile oppure richiede un tempo di testing così elevato da renderlo svantaggioso.
- In pratica si **accetta una probabilità (molto bassa)** che un chip difettoso superi il testing.

✍️ Appunti a mano di p.9: «non puntiamo a un testing esaustivo; ci interessa che la probabilità del difetto sia bassa».

#### Difficoltà del testing e Design for Testability · [[Lez014-testing.pdf#page=10|p. 10]]

- **(a)** I sistemi da testare sono estremamente complessi (milioni di transistor, milioni di interconnessioni, vie di collegamento ecc.): se uno solo di questi elementi è guasto, **l'intero chip è difettoso**.
- **(b)** **Non è possibile accedere agli elementi interni** del circuito: si devono sfruttare solo i terminali di ingresso/uscita, in numero estremamente ridotto rispetto agli elementi da testare.
- Non si può progettare un sistema disinteressandosi del testing per affrontarlo a progetto completato. **Design for testability:** già in fase di progetto vanno considerati tutti gli accorgimenti che semplificano il testing.

✍️ Appunti a mano di p.10: «sfrutto logiche messe apposta per testare i circuiti ⇒ il testing è talmente importante che incide fortemente sulla progettazione» (lettura approssimata).

---

### 2. Test dei sistemi combinatori · [[Lez014-testing.pdf#page=11|p. 11]]–[[Lez014-testing.pdf#page=63|63]]

#### Il testing esaustivo · [[Lez014-testing.pdf#page=11|p. 11]]–[[Lez014-testing.pdf#page=12|12]]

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

#### I modelli di guasto · [[Lez014-testing.pdf#page=13|p. 13]]–[[Lez014-testing.pdf#page=17|17]]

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

#### Come si comporta un sistema con un guasto · [[Lez014-testing.pdf#page=18|p. 18]]–[[Lez014-testing.pdf#page=21|21]]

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

#### Le ipotesi semplificative · [[Lez014-testing.pdf#page=22|p. 22]]–[[Lez014-testing.pdf#page=25|25]]

Si considerano solo **alcuni** dei guasti possibili e si cercano i vettori per quella classe ristretta.

**Ipotesi 1 (p.22).** Si considerano **solo guasti stuck-at-0 e stuck-at-1**, non gli altri tipi (che sarebbe molto più arduo individuare). L'ipotesi è basata su motivazioni empiriche: l'esperienza dimostra che un sistema che supera il test in questa ipotesi è, con altissima probabilità, effettivamente privo di difetti.

**Quanti sono i guasti in queste ipotesi? (p.23).** Siano $K$ i nodi interni; per ognuno i casi sono tre: bloccato a 0, bloccato a 1, **non bloccato**. Complessivamente $3^{K}$ casi: complessità **esponenziale** (l'esponente $K$ è il numero dei nodi interni, estremamente elevato).

**Ipotesi 2: guasto singolo (p.24).** Si hanno due soli casi: il circuito è funzionante (OK), oppure è guasto con **un solo guasto** stuck-0 o stuck-1. È un'ipotesi molto restrittiva: non possono esserci due guasti contemporanei. I casi sono **$1+2K$** (uno per il circuito OK, $K$ per un nodo stuck-0, $K$ per un nodo stuck-1): il problema è **lineare in $K$**.

✍️ Appunti a mano di p.24: «se ho un guasto, allora non ho nessun altro guasto all'interno del circuito».

**Perché è accettabile (p.25).** Anche questa ipotesi è basata su motivazioni empiriche: un sistema che supera il test in questa ipotesi è con altissima probabilità privo di difetti. Inoltre in pratica la probabilità che il sistema abbia un guasto è limitata, quindi quella di averne due o più contemporaneamente è ancora più piccola. In ogni caso si **accetta** che un sistema con guasti non considerati superi il test anche se non funzionante.

> 🧩 Con $K=3$ nodi: $3^{K}=27$ combinazioni contro $1+2K=7$. Per $K=100$ si passa da $3^{100}\approx5\cdot10^{47}$ a $201$ casi.

#### Alcune definizioni · [[Lez014-testing.pdf#page=26|p. 26]]

- **Vettori di test:** l'insieme degli ingressi applicati al sistema per evidenziare i possibili guasti. ✍️ «per minimo di vettori da fornire all'ingresso del circuito».
- **Copertura dei guasti (fault coverage)** dei vettori di test: la **percentuale di guasti singoli S-0 o S-1 individuati** con i vettori di test. È una misura della «bontà» dei vettori.
- In fase di definizione dei vettori il fault coverage è **la specifica da soddisfare**; è comune avere $99.9\%$ o $100\%$. Un fault coverage del $100\%$ richiede vettori che individuano **tutti** i guasti singoli S-0 o S-1.

#### Simulazione di guasto · [[Lez014-testing.pdf#page=27|p. 27]]–[[Lez014-testing.pdf#page=28|28]]

La **fault simulation** è una tecnica di simulazione che permette di trovare il fault coverage dei vettori di test (✍️ «in fase di simulazione o direttamente sul chip»). Operazioni:

1. si simula con i vettori di test il **circuito corretto**, memorizzando la sequenza delle uscite (**uscite attese**);
2. si fanno **$2K$ simulazioni**, in cui ciascun nodo è di volta in volta bloccato a 0 oppure a 1;
3. per la $j$-esima simulazione si confrontano le uscite con quelle attese: se differiscono, **il guasto $j$-esimo è individuato** dal vettore di test.

È molto dispendiosa in tempo di calcolo (si simula il circuito molte volte). Spesso, per ridurre i tempi, non si considerano tutti i nodi: si sceglie **a caso un campione** di $K_c<K$ nodi e si valuta il fault coverage su quel campione.

#### L'algoritmo per trovare i vettori di test: l'esempio · [[Lez014-testing.pdf#page=29|p. 29]]–[[Lez014-testing.pdf#page=43|43]]

##### Il circuito e i casi da considerare · [[Lez014-testing.pdf#page=29|p. 29]]

![[lez014-testing-p29-circuito-esempio-guasti.png]]
*p.29: il circuito dell'esempio e la tabella dei 7 casi (OK; $e$, $f$, $g$ ciascuno S-0 o S-1). Le slide 30–38 e 43 ripropongono lo stesso circuito senza modifiche.*

Il circuito ha quattro ingressi $a,b,c,d$ e uscita $y$:

$$
e=\overline a,\qquad f=b+c,\qquad g=e\cdot f,\qquad y=g\cdot d
$$

I guasti considerati sono i guasti singoli stuck-0 (S-0) e stuck-1 (S-1) dei tre nodi $e,f,g$: $K=3$, casi $=2K+1=7$ (la tabella elenca OK, $g$ S-0, $g$ S-1, $f$ S-0, $f$ S-1, $e$ S-0, $e$ S-1).

✍️ Appunti a mano di p.29: «supponiamo siano sicuramente funzionanti» (le linee degli ingressi primari $a,b,c,d$).

##### Primo passo: manifestazione del guasto · [[Lez014-testing.pdf#page=30|p. 30]]

Si considera il guasto **$g$ stuck-0**. Per rilevarlo, gli ingressi $a,b,c,d$ devono essere tali da portare **$g=1$ nel circuito privo di guasti**: se applicassimo ingressi che comunque (anche nel sistema funzionante) portano $g$ a 0, non potremmo mai accorgerci del guasto $g$: S-0.

✍️ Appunti a mano di p.30: «problema della controllabilità del sistema» (la manifestazione) e «problema che riguarda l'osservabilità del sistema» (la propagazione).

##### Secondo passo: propagazione del guasto · [[Lez014-testing.pdf#page=31|p. 31]]–[[Lez014-testing.pdf#page=32|32]]

Bisogna far sì che gli effetti del guasto siano **visibili all'uscita** del circuito (✍️ «portando le uscite in uno stato la cui uscita dipende esattamente da $g$»). Nell'esempio è necessario porre $d=1$: con $d=0$ l'uscita $y$ sarebbe comunque $0$ qualunque sia $g$, e il guasto non sarebbe visibile.

**Regole di propagazione attraverso una porta (p.32):**

- attraverso una **OR/NOR**: gli altri ingressi della porta devono essere $0$ (valore di **non controllo**);
- attraverso una **AND/NAND**: gli altri ingressi devono essere $1$ (valore di non controllo).

![[lez014-testing-p32-propagazione-porte.png]]
*p.32: il segnale $x$ che attraversa una OR (altro ingresso a 0) e una AND (altro ingresso a 1).*

##### Terzo passo: consistenza · [[Lez014-testing.pdf#page=33|p. 33]]

Bisogna **trovare gli ingressi primari** che consentano **sia la manifestazione sia la propagazione** del guasto.

##### Guasto $g$ S-0 · [[Lez014-testing.pdf#page=34|p. 34]]–[[Lez014-testing.pdf#page=35|35]]

- manifestazione: $g=1$; propagazione: $d=1$.
- consistenza: la condizione $d=1$ è già un vincolo sugli ingressi primari. Per avere $g=1$ deve essere $e=1$ ed inoltre $f=1$. Per avere $e=1$ deve essere $a=0$. Per avere $f=1$ deve essere $b=1$ e/o $c=1$.
- **Vettori di test** $(d,c,b,a)=(1,1,1,0),\ (1,0,1,0),\ (1,1,0,0)$.

Ci sono **3 distinti vettori** di ingresso che evidenziano il guasto. Per esempio, applicando $(d,c,b,a)=(1,0,1,0)$ l'uscita $y$ **in assenza di guasto** vale $1$, **con il guasto** ($g$ S-0) vale $0$.

> 🧩 Verifica con $(d,c,b,a)=(1,0,1,0)$: $e=\overline a=1$, $f=b+c=1$, $g=e f=1$, $y=g d=1$. Con $g$ bloccato a 0: $y=0\cdot d=0$ ✔.

##### Guasto $g$ S-1 · [[Lez014-testing.pdf#page=36|p. 36]]–[[Lez014-testing.pdf#page=37|37]]

- manifestazione: $g=0$; propagazione: $d=1$.
- consistenza: $d=1$ è già un vincolo. Per avere $g=0$ deve essere $e=0$ **oppure** $f=0$; per avere $e=0$ deve essere $a=1$; per avere $f=0$ deve essere $b=0$ ed inoltre $c=0$.
- **Vettori di test** $(d,c,b,a)=(1,-,-,1),\ (1,0,0,-)$, dove il trattino è una condizione *don't care*.

Ci sono **5 distinti vettori**: $(1,0,0,1);\ (1,0,1,1);\ (1,1,0,1);\ (1,1,1,1);\ (1,0,0,0)$. Il guasto $g$ S-1 è **più facilmente testabile** del guasto $g$ S-0 (5 vettori contro 3).

> 🧩 Dove nascono i 5: con $a=1$ ($e=0$) restano liberi $b,c$: $(1,c,b,1)$, 4 combinazioni; con $b=c=0$ e $a$ libero restano $(1,0,0,1)$ (già contato) e $(1,0,0,0)$: totale $4+1=5$.

##### Guasto $f$ S-1 · [[Lez014-testing.pdf#page=38|p. 38]]

- manifestazione: $f=0$; propagazione: $e=1$ ed inoltre $d=1$ (per attraversare la AND di $g$ serve $e=1$, per la AND di $y$ serve $d=1$).
- consistenza: $d=1$ è già un vincolo; $e=1\Rightarrow a=0$; $f=0\Rightarrow b=0$ ed inoltre $c=0$.
- **Un solo vettore** di test: $(d,c,b,a)=(1,0,0,0)$.

##### Tutti i guasti e la sequenza minima · [[Lez014-testing.pdf#page=39|p. 39]]–[[Lez014-testing.pdf#page=43|43]]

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

#### Un secondo esempio: «Test Example» · [[Lez014-testing.pdf#page=44|p. 44]]–[[Lez014-testing.pdf#page=49|49]]

##### Il circuito e i guasti · [[Lez014-testing.pdf#page=44|p. 44]]–[[Lez014-testing.pdf#page=47|47]]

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

##### Selezione della sequenza · [[Lez014-testing.pdf#page=48|p. 48]]–[[Lez014-testing.pdf#page=49|49]]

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

#### Circuiti ridondanti · [[Lez014-testing.pdf#page=50|p. 50]]–[[Lez014-testing.pdf#page=52|52]]

##### Un guasto non testabile · [[Lez014-testing.pdf#page=50|p. 50]]

![[lez014-testing-p50-circuito-ridondante.png]]
*p.50: il circuito di pp.29–43 con un inverter in più (cerchiato in rosso) che pilota il nodo $h$ (ingresso aggiuntivo della AND finale).*

Si aggiunge un invertitore che pilota il nodo $h=\overline e$, e la AND finale diventa $y=g\cdot h\cdot d$. Si considera il guasto $f$ **stuck-1**:

- manifestazione: $f=0$;
- propagazione: $e=1$, $d=1$ e $h=1$;
- consistenza: la condizione $e=1$ è **incompatibile** con $h=1$ (perché $h=\overline e$).

Il guasto $f$ stuck-1 **non è testabile**.

✍️ Appunti a mano di p.50: «non soddisfacibile ⇒ quindi non posso rilevarlo»; «in genere i vettori di test non sono compatibili con le condizioni di guasto quando è presente logica ridondante»; «solitamente c'è ridondanza in dispositivi che operano in ambienti ostili».

##### Test di circuiti ridondanti · [[Lez014-testing.pdf#page=51|p. 51]]

- Si può dimostrare che **un circuito è testabile se e solo se è non ridondante**.
- L'aggiunta dell'invertitore ha reso il circuito ridondante: l'uscita $y$ è **identicamente $0$**:
  - se $e=1\Rightarrow h=0$ e quindi $y=0$;
  - se $e=0\Rightarrow g=0$ e quindi $y=0$.
- Si può inoltre dimostrare che se un circuito **non** è ridondante, si può sempre trovare un insieme di vettori di test che garantisce il $100\%$ della copertura dei guasti.
- È buona norma cercare di **evitare le logiche ridondanti**.

> 🧩 Perché $y\equiv0$: $y=g\,h\,d=(e f)(\overline e)\,d=f\,d\,(e\,\overline e)=0$ qualunque siano $a,b,c,d$. Una porta che non cambia mai l'uscita rende ogni guasto *sul suo ramo* non osservabile: è il motivo per cui $f$ S-1 non si può evidenziare.

> 🧩 Che cosa vuol dire «ridondante». Senza l'inverter la funzione sarebbe $y=e\,f\,d=\overline a\,(b+c)\,d$; con l'inverter è la costante $0$. L'inverter **cambia** quindi la funzione, e rispetto a $y\equiv0$ tutta la logica a monte è inutile (basterebbe un filo a massa). Il guasto $f$ S-1 non è testabile perché il circuito guasto realizza **la stessa funzione** del circuito sano: con $f=1$ si ha $y=1\cdot\overline e\cdot e\cdot d=0$, ancora $\equiv0$. Definizione operativa: **un guasto è non testabile se il circuito guasto realizza la stessa funzione del circuito sano** (nessun vettore dà uscite diverse), e un circuito è ridondante se ha almeno un guasto così. Non tutti i guasti di p.51 lo sono: $h$ S-1 trasforma $y\equiv0$ in $y=e\,f\,d$, che vale $1$ per $a=0,\ f=1,\ d=1$, quindi si vede. Nel carry-skip di p.52 la funzione è la somma e $BP$ S-0 la lascia invariata (cambiano solo i tempi).

##### Esempio: il carry-skip · [[Lez014-testing.pdf#page=52|p. 52]]

![[lez014-testing-p52-carry-skip-ridondante.png]]

- Se i segnali di **block propagate** $BP$ sono stuck-at-0, l'addizionatore diviene un circuito a propagazione del riporto che, sebbene più lento, realizza **comunque la stessa funzione logica**.
- In questo caso la ridondanza logica è introdotta **appositamente per migliorare le prestazioni** (vedi [[lez011-adder]]).
- Per agevolare il testing è necessario **modificare il circuito**, rendendo per esempio «visibili» in uscita i segnali $BP$.

#### Controllabilità e osservabilità · [[Lez014-testing.pdf#page=53|p. 53]]–[[Lez014-testing.pdf#page=55|55]]

Si ha un sistema combinatorio costituito dalla **cascata di due blocchi** $A\to B$, con $n$ bit fra un blocco e l'altro.

![[lez014-testing-p53-controllabilita-osservabilita.png]]

- **Blocco A:** la fase di **propagazione** dei guasti può risultare difficoltosa: le uscite di $A$ non sono visibili direttamente dall'esterno, ma devono prima propagarsi attraverso $B$. **L'osservabilità del blocco A è scarsa.**
- **Blocco B:** la fase di **manifestazione** può risultare difficoltosa: gli ingressi di $B$ non sono accessibili direttamente dall'esterno, ma devono prima propagarsi attraverso $A$. **La controllabilità del blocco B è scarsa.**

##### Migliorare controllabilità e osservabilità · [[Lez014-testing.pdf#page=54|p. 54]]

Per semplificare il testing può servire **hardware ad hoc** che migliori controllabilità o osservabilità dei sottosistemi (✍️ «Design for testability ⇒ modifico l'architettura per la testabilità»).

![[lez014-testing-p54-multiplexer-di-test.png]]

- il multiplexer pilotato da $t_1$ migliora la **controllabilità** (e quindi semplifica il testing) del blocco $B$;
- il multiplexer pilotato da $t_2$ migliora l'**osservabilità** del blocco $A$.

##### Due modalità di funzionamento · [[Lez014-testing.pdf#page=55|p. 55]]

- **Test-mode:** $t_1=1,\ t_2=0$: test del blocco $B$; $t_1=0,\ t_2=1$: test del blocco $A$; $t_1=1,\ t_2=1$: test dei multiplexer.
- **Normal-mode:** $t_1=0,\ t_2=0$.
- **Prezzo da pagare:** aumento dell'hardware (che si trova **sul cammino critico**, v. [[lez010-timing]]) e aumento del numero di pin di ingresso/uscita.

#### Il test IDDQ · [[Lez014-testing.pdf#page=56|p. 56]]–[[Lez014-testing.pdf#page=63|63]]

##### Idea · [[Lez014-testing.pdf#page=56|p. 56]]–[[Lez014-testing.pdf#page=57|57]]

![[lez014-testing-p57-iddq-schema.png]]
*p.57: il circuito sotto test alimentato da $V_{dd}$ con un amperometro in serie.*

- Non si controlla il funzionamento **logico** del circuito.
- Si basa sull'osservazione che in **logica CMOS l'assorbimento di corrente in condizioni stazionarie è nullo**. Quindi se un circuito CMOS assorbe corrente in condizioni stazionarie si può dedurre che è guasto.

> 🧩 Perché uno stuck-at fa passare corrente. Fisicamente uno stuck-at è un nodo collegato a massa (S-0) o a $V_{dd}$ (S-1) da un cammino a bassa resistenza, ma il nodo ha ancora il suo driver. Se il driver vuole lo stesso livello del guasto non c'è contrasto e la corrente è nulla: **con quel vettore il guasto è invisibile**. Se il driver vuole il livello opposto si forma un cammino $V_{dd}\to$ pull-up acceso $\to$ nodo $\to$ guasto $\to$ massa (o il simmetrico) e scorre corrente anche a regime. Esempio di p.59: invertitore con uscita bloccata a 0; con $a=0$ il PMOS è acceso e il guasto lo contrasta, con $a=1$ no. Per questo i vettori IDDQ devono imporre al nodo il valore **opposto** a quello del guasto, cioè la manifestazione; come a p.62, non serve altro.

##### Vantaggi · [[Lez014-testing.pdf#page=58|p. 58]]

- Con IDDQ **è sufficiente far manifestare il guasto** (non è necessaria la fase di propagazione).
- **Semplicità** nel calcolo dei vettori di test.
- **Possibilità di testare logiche ridondanti** ed altri tipi di guasto oltre a S-0 e S-1, per esempio i guasti di tipo **bridge**.

##### Svantaggi · [[Lez014-testing.pdf#page=59|p. 59]]–[[Lez014-testing.pdf#page=61|61]]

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

##### Esempio: il guasto $f$ S-1 del circuito ridondante · [[Lez014-testing.pdf#page=62|p. 62]]

È il guasto non testabile con la tecnica vista prima (circuito ridondante di pp.50–51).

- manifestazione: $f=0$;
- propagazione: **non necessaria**;
- consistenza: $f=0\Rightarrow b=0$ ed inoltre $c=0$.
- **Vettori di test** $(d,c,b,a)=(0,0,0,0),\ (0,0,0,1),\ (1,0,0,0),\ (1,0,0,1)$.

✍️ Appunti a mano di p.62: «funziona anche in false path».

> 🧩 I quattro vettori sono le 4 combinazioni di $d$ e $a$ con $b=c=0$: per IDDQ conta solo che $f=0$ e quindi che il nodo guasto (bloccato a 1) sia in conflitto con il valore che dovrebbe avere, e non che l'effetto raggiunga l'uscita.

##### Esempio: guasto bridge · [[Lez014-testing.pdf#page=63|p. 63]]

![[lez014-testing-p63-iddq-bridge.png]]
*p.63: le porte $P=a\cdot b$ e $Q=b+c$ con il cortocircuito fra le loro uscite; $y$ è la NAND di $P$ e $Q$.*

Il guasto si evidenzia quando i due nodi collegati dal bridge hanno **valori diversi**: $P=1$ e $Q=0$, oppure $P=0$ e $Q=1$.

- $P=1$ e $Q=0$: $P=1\Rightarrow a=1,\ b=1\Rightarrow Q=1$, in contrasto con $Q=0$: **impossibile**.
- $P=0$ e $Q=1$: $P=0\Rightarrow(b,a)\in\{00,01,10\}$; $Q=1\Rightarrow(c,b)\in\{11,10,01\}$.
- **Vettori di test** $(c,b,a)=(1,1,0),\ (1,0,1),\ (1,0,0),\ (0,1,0)$.

> 🧩 Intersezione delle due condizioni sul comune $b$: con $b=0$ serve $(c,b)=(1,0)$ e $a$ libero ($a=0$ o $1$): $(c,b,a)=(1,0,0),(1,0,1)$; con $b=1$ serve $a=0$ e $c$ libero: $(1,1,0),(0,1,0)$. In tutto 4 vettori ✔.

---

### 3. Test dei sistemi sequenziali: la tecnica di scan · [[Lez014-testing.pdf#page=64|p. 64]]–[[Lez014-testing.pdf#page=79|79]]

#### Il problema · [[Lez014-testing.pdf#page=65|p. 65]]

Gli ingressi «stato corrente» dei blocchi combinatori **non sono controllabili direttamente**: per portarli a un valore voluto bisogna prima portare la macchina a stati in una condizione iniziale (per esempio con il reset) e poi farla evolvere fino allo stato desiderato. Questo può richiedere **moltissimi cicli di clock** e potrebbe essere impedito dal fatto stesso che la macchina è guasta. Analogamente le uscite «stato futuro» non sono osservabili direttamente.

#### Il registro di scan · [[Lez014-testing.pdf#page=66|p. 66]]–[[Lez014-testing.pdf#page=69|69]]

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

#### Test di una macchina a stati · [[Lez014-testing.pdf#page=70|p. 70]]–[[Lez014-testing.pdf#page=75|75]]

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

#### Un sistema sequenziale complesso · [[Lez014-testing.pdf#page=76|p. 76]]–[[Lez014-testing.pdf#page=79|79]]

Sistema pipelined con tre registri (rosa) e due blocchi combinatori $A$ e $B$ fra di essi. Per renderlo testabile si usano **registri di scan**: il segnale di *modo* (non riportato in figura) è comune ai tre registri; lo scan-in del registro $k$-esimo è collegato allo scan-out del registro $(k+1)$-esimo (come in figura).

![[lez014-testing-p76-pipeline-con-scan.png]]

Complessivamente servono **solo tre pin aggiuntivi** (modo, scan-in, scan-out), **indipendentemente dalla complessità del sistema** (p.77).

**Test del blocco combinatorio $B$ (p.78),** dopo aver calcolato preventivamente i vettori di test:

- **prima fase (test-mode):** introduco serialmente i bit del vettore di test attraverso l'ingresso scan-in; l'operazione può richiedere una **latenza notevole**, a seconda del numero di registri di scan da attraversare per raggiungere l'ingresso di $B$;
- **seconda fase (normal-mode):** con un ciclo di clock in modalità normale catturo l'uscita del blocco $B$;
- **terza fase (test-mode):** leggo serialmente i bit corrispondenti alle uscite di $B$ dall'uscita scan-out; anche qui la latenza può essere notevole.

**Scan parziale (p.79).** In test-mode **tutti i registri** si riconfigurano come un **lunghissimo registro a scorrimento**: i tempi di test si allungano per la latenza necessaria a introdurre gli ingressi e leggere le uscite. Nello **scan parziale** si raggruppano i registri in **due sottoinsiemi** con una **catena di scan differente** per ciascuno. Si dimezza il tempo di testing ma aumentano i pin aggiuntivi: due scan-in e due scan-out, mentre il pin di modo può restare unico.

---

### 4. Built-in Self Test, BIST · [[Lez014-testing.pdf#page=80|p. 80]]–[[Lez014-testing.pdf#page=95|95]]

#### L'idea · [[Lez014-testing.pdf#page=80|p. 80]]–[[Lez014-testing.pdf#page=81|81]]

✍️ Appunti a mano di p.80: «nasce dall'esigenza di un continuous testing, ovvero di controllare il circuito durante il funzionamento indipendentemente dal controllo umano» (lettura approssimata).

Il **BIST** permette ai blocchi di **testarsi da soli**:

- un **generatore pseudo-random** produce gli ingressi del dispositivo sotto test (**DUT**);
- un **signature analyzer** combina le uscite in una **firma** (signature);
- con alta probabilità il blocco è privo di guasti se **produce la firma attesa**; la firma attesa è pre-calcolata e un **comparatore** dà come esito *pass* o *fail*.

![[lez014-testing-p81-bist-schema.png]]
*p.81: generatore pseudo-random → DUT → signature analyzer → comparatore con la firma attesa (pre-calcolata) → pass o fail.*

✍️ Appunti a mano di p.81: «deve generare una signature rappresentativa di ciò che gli arriva in input» (accanto al signature analyzer).

#### Il generatore pseudo-random: l'LFSR · [[Lez014-testing.pdf#page=82|p. 82]]–[[Lez014-testing.pdf#page=86|86]]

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

#### Il signature analyzer · [[Lez014-testing.pdf#page=87|p. 87]]–[[Lez014-testing.pdf#page=88|88]]

Usa ancora un LFSR, con una **porta XOR addizionale** nel primo stadio del registro a scorrimento, dove entra la sequenza da analizzare ($IN$).

![[lez014-testing-p87-signature-analyzer.png]]

Al termine della sequenza di ingresso il contenuto del registro $Q_0Q_1Q_2$ è la **firma** della sequenza:

- se la sequenza d'ingresso e il registro di firma sono sufficientemente lunghi, è **improbabile** (sebbene non impossibile) che due sequenze diverse producano la stessa firma;
- se la sequenza viene da un circuito da testare, **un guasto nel circuito modifica la sequenza**, e quindi la firma rispetto a quella del circuito corretto.

> 🧩 Dalla figura il signature analyzer a 3 bit ha $D_0=IN\oplus Q_0\oplus Q_2$, $D_1=Q_0$, $D_2=Q_1$ (le XOR prendono $Q_0$ e $Q_2$): con la convenzione della p.85 il suo polinomio è $1+x+x^3$.

#### Esempio di BIST · [[Lez014-testing.pdf#page=89|p. 89]]–[[Lez014-testing.pdf#page=91|91]]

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

#### L'aliasing · [[Lez014-testing.pdf#page=92|p. 92]]–[[Lez014-testing.pdf#page=94|94]]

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

#### Signature analyzer con più ingressi · [[Lez014-testing.pdf#page=95|p. 95]]

![[lez014-testing-p95-signature-analyzer-multi-ingresso.png]]

Il signature analyzer precedente ha **un solo ingresso** e va bene per circuiti con una singola uscita. Il signature analyzer con più ingressi ha un ingresso $in[k]$ per ciascun stadio (un ingresso per ciascuna XOR $xor\_i1,\ xor\_i2,\ xor\_i3$). Se gli ingressi fossero solo due si potrebbe **eliminare $xor\_i3$**.

---

### Domande aperte

- ❓ **p.71, scan-out del test del registro:** la slide dice che con nessun nodo bloccato si osservano «$N$ zeri seguiti da $N$ uni». Gli $N$ uni sono quelli appena immessi con $S=1$; gli $N$ zeri precedenti sono il contenuto di partenza del registro, che si suppone a $0$ (per esempio dopo un reset): la slide non lo dice, e senza questa ipotesi i primi $N$ bit osservati sarebbero arbitrari (v. 🧩 nel testo).
- ❓ **pp.47–49, $Y$ SA0:** l'elenco della slide ha $\{0010\}\{0110\}\{1010\}$ al posto di $\{0000\}\{0100\}\{1000\}$ (v. ⚠️ nel testo); non altera la selezione finale dei 5 vettori.
- ❓ **p.93:** nelle note a mano non è chiaro cosa indichi $m_i$ ($L=2^{m_i}-1$ e $R=m_i$ sono ricavati dai numeri dell'esempio, $L=7$ e $R=3$).
- ❓ **p.56:** la slide «Test IDDQ» contiene solo il titolo (la spiegazione è nelle slide successive).
- ❓ **Letture incerte degli appunti a mano:** p.4 (primo rigo), p.10 (sull'incidenza del testing sulla progettazione), p.17 («polisilicio è troppo in basso»), p.18 («coprire la presenza dell'errore…»), p.80 e p.90 (ultima parte).

### Per l'esame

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
