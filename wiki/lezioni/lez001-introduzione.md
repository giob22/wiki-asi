---
tipo: lezione
file_raw: "Lez001-introduzione.pdf"
lezione: 1
pagine: "1-63"
---

# Lezione 1 — Introduzione al corso

> PDF: [[Lez001-introduzione.pdf]]. Il numero stampato sulle slide coincide con la pagina del PDF.

La lezione presenta il corso e risponde a tre domande:
1. che cos'è un sistema VLSI e come si è arrivati a chip con miliardi di transistori;
2. quanto costa un chip, e da cosa dipende il costo;
3. quali tecniche esistono per realizzare un sistema digitale, e come si sceglie fra loro.

---

## 1. Organizzazione del corso (pp. 1–5)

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

## 2. Che cosa sono i sistemi VLSI (pp. 6–12)

### Definizione
I **sistemi elettronici a larga scala di integrazione** (VLSI, *Very Large Scale Integration*) integrano su una **medesima tessera di silicio**, il **chip**, un numero **sempre crescente** di dispositivi elettronici. Sono alla base di innumerevoli applicazioni, a volte in modo evidente, a volte nascosto, e hanno cambiato radicalmente il mondo in cui viviamo.

### Applicazioni (p.8)
- **Elettronica di consumo**, per l'uso quotidiano: smartphone, tablet, smart TV, dispositivi indossabili.
- **Internet delle cose** (IoT): dispositivi che si collegano alla rete, acquisiscono dati dall'ambiente e si controllano a distanza, con **consumi energetici ridottissimi**.
- **Automobile:** controllo del motore, sistemi avanzati di assistenza alla guida, infotainment.
- **Biomedicale:** sistemi che misurano le funzioni corporee, nuove frontiere come la *brain-machine interface*.

Molte di queste applicazioni richiedono circuiti **progettati apposta** («ad hoc»): gli **ASIC**, *Application-Specific Integrated Circuit*.

### Il circolo virtuoso (p.9)
- La disponibilità di chip sempre più complessi **spinge a sviluppare applicazioni** sempre più sofisticate.
- Le nuove applicazioni, con il loro mercato, **trainano a loro volta** la progettazione di chip con prestazioni maggiori.
- Esempio: le applicazioni e i sistemi operativi per PC sono cresciuti insieme a microprocessori e memorie sempre più avanzati.

### Dal sistema al wafer (pp. 10–12)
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

## 3. Storia e legge di Moore (pp. 13–23)

### I primi circuiti integrati (pp. 13–15)
- Gli inventori del circuito integrato: **Jack Kilby**; e **Andy Grove, Robert Noyce e Gordon Moore**, fondatori di Intel, fotografati con il layout dell'Intel 8080.
- Il circuito di Kilby era un pezzo di semiconduttore (*die*) con un **dispositivo attivo** e dei **contatti elettrici** saldati a fili.
- Negli **anni '60** i primi circuiti integrati usavano **logica bipolare**. Esempio: una porta ECL a 3 ingressi di Motorola (1966), con pochi transistori e resistori.

![[lez001-intro-p14-kilby-ic.png]]
*p.14: il circuito integrato di Kilby.*

### La legge di Moore (pp. 16–17)
- Il circuito integrato è stato inventato nel **1958**. Da allora la produzione mondiale di transistori è **più che raddoppiata ogni anno**, e il numero di dispositivi su un singolo chip è cresciuto in modo vertiginoso.
- **Legge di Moore:** nel **1965** Gordon Moore, allora a capo della ricerca e sviluppo di Fairchild Semiconductor (nel 1969 co-fondatore di Intel), osservò quanti componenti si integravano su un chip fra il 1959 e il 1965. Ne dedusse che quel numero avrebbe continuato a crescere **in modo esponenziale** anche negli anni successivi.

Cosa vuol dire esponenziale: il numero di componenti **raddoppia a intervalli di tempo regolari**. In un grafico con l'asse verticale logaritmico, come quelli di p.17, la crescita appare come una **retta**.

![[lez001-intro-p17-legge-moore.png]]
*p.17. A sinistra il grafico dell'articolo originale (Electronics, 1965): logaritmo in base 2 del numero di componenti, dal 1959 al 1975. A destra la stessa legge applicata alle memorie DRAM, con la densità in bit per chip in scala logaritmica.*

### Il nodo tecnologico (pp. 18–20)
- La crescita esponenziale è dovuta alla **progressiva riduzione delle dimensioni** dei dispositivi: più sono piccoli, più ne entrano nello stesso chip.
- Per descrivere e confrontare le tecnologie si usa il **nodo tecnologico**: la **minima distanza che separa due linee di interconnessione**.
- Negli ultimi decenni il nodo si è ridotto di **circa tre ordini di grandezza**, da alcuni **µm** a pochi **nm**.

![[lez001-intro-p19-nodi-tecnologici.png]]
*p.19: il nodo tecnologico negli anni, da 10 µm a 14 nm. La scala verticale è logaritmica, quindi la discesa quasi rettilinea indica una riduzione esponenziale.*

![[lez001-intro-p20-nodi-tsmc.png]]
*p.20 (dal sito di TSMC): i nodi dal 1987 al 2020, con le immagini dei transistori.*

### Perché conviene ridurre le dimensioni (p.21)
1. Con un nodo più piccolo si mettono **più dispositivi nello stesso chip**, quindi si realizzano funzioni più complesse.
2. Un nodo più piccolo significa una **lunghezza di canale minore** dei MOS. I MOS commutano **più velocemente** e con **minor dispendio di energia**. Perché la lunghezza di canale conti così tanto si vedrà nella [[lez003-mos|Lezione 3]].

### Dal 4004 a oggi (pp. 22–23)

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

## 4. I costi di un circuito integrato (pp. 24–37)

### Perché integrare tutto su un chip (pp. 24–25)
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

### Costi fissi e costi variabili (pp. 26–27)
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

### Le maschere (pp. 28–31)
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

### I costi variabili (p.32)
- I chip del wafer vengono **tagliati** e chiusi in un **package** prima di essere venduti.
- Per l'inevitabile presenza di **difetti**, **non tutti i chip di un wafer funzionano**. Ogni chip va quindi **testato**, per scartare quelli difettosi.

I costi variabili hanno quindi tre componenti:

> 🧮 $$C_V = C_{processo} + C_{package} + C_{test}$$

![[lez001-intro-p32-wafer-costi-variabili.png]]
*p.32: wafer di diametri diversi con la griglia dei chip.*

### Il costo di processo (p.33)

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

### La resa (pp. 34–35)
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

### Il costo di processo in funzione dell'area (pp. 36–37)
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

## 5. Tecniche di implementazione (pp. 38–63)

### Le tecniche (pp. 38–39)
Un sistema integrato digitale si può realizzare in modi diversi, con prestazioni e costi diversi:
- **FPGA**;
- **ASIC strutturati** (semicustom);
- **ASIC custom**, che a loro volta sono **cell-based** oppure **full-custom**.

![[lez001-intro-p39-tecniche-implementazione.png]]
*p.39. Andando dalla FPGA verso il full-custom:*
- ***aumentano** prestazioni, costi non ricorrenti e tempo di prototipazione;*
- ***diminuiscono** costi ricorrenti e potenza dissipata.*

### FPGA (pp. 40–43)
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

### ASIC e ASSP (pp. 44–45)
Con **volumi di produzione elevati**, o quando servono le **massime prestazioni** o la **massima efficienza energetica**, si sviluppano circuiti integrati progettati per la specifica applicazione: gli **ASIC**. Un ASIC è un circuito «fatto su misura», cioè **custom**.

Un ASIC progettato per **più clienti**, che lo inseriscono nei loro prodotti, si chiama **ASSP** (*Application-Specific Standard Product*).

### IDM, aziende fabless e fonderie (pp. 46–47)
Non tutte le aziende di microelettronica hanno impianti di produzione.

| Modello | Chi è | Esempi |
|---|---|---|
| **IDM** (*Integrated Device Manufacturer*) | progetta e vende i propri chip e li **fabbrica in linee interne** | Intel, Samsung, STMicroelectronics, Infineon, NXP (ex Philips) |
| **Fabless** («senza fabbriche») | non ha impianti per il silicio: si dedica solo a **progettazione, marketing e vendita**; i chip li fabbricano aziende terze | Qualcomm, Broadcom, NVIDIA, MediaTek, AMD, Xilinx |
| **Fonderia di silicio** (*silicon foundry*) | ha linee di lavorazione dei wafer e **offre il servizio alle aziende fabless** | TSMC, UMC, GlobalFoundries |

- Oggi **solo poche aziende** offrono le tecnologie più spinte, perché le linee di produzione costano enormemente.
- Esiste un **modello ibrido:** aziende IDM che si rivolgono anche alle fonderie quando serve più capacità produttiva, o quando non hanno in casa una certa tecnologia. È sempre più diffuso, proprio per i costi degli impianti.

### System on Chip e IP (pp. 48–52)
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

### Full-custom e cell-based (pp. 53–57)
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

### Structured ASIC (pp. 58–60)
**Il problema.** A parità di tecnologia un ASIC è **molto più veloce** di una FPGA, occupa **meno area** e dissipa **meno potenza**: si stima **un ordine di grandezza** in area e potenza. Questi vantaggi si pagano con **più costi non ricorrenti** e **tempi di prototipazione più lunghi**.

**L'idea semi-custom:** unire i vantaggi di FPGA e ASIC. Si riducono tempi e costi non ricorrenti partendo da lotti di wafer in cui sono già stati eseguiti **solo alcuni** dei passi di processo: i **master wafer**.

Come funziona:
- i master wafer sono **tutti uguali** e prodotti su larga scala;
- contengono **celle «primitive»** (porte logiche, memorie, blocchi aritmetici…) **non collegate fra loro**: uno schema **regolare e prefabbricato** di celle, il *logic fabric*. Da qui il nome **structured ASIC**;
- il chip si **personalizza** per una funzione con pochi passi tecnologici aggiuntivi, che realizzano le **interconnessioni metalliche** fra le celle;
- si usano **solo pochi livelli di metal** e le relative via, quindi è molto più semplice che fabbricare un ASIC da zero;
- i master si producono in **dimensioni diverse**, i più grandi equivalenti a milioni di gate.

In pratica il chip esiste già, con le celle già al loro posto: il progetto sceglie quali celle usare e disegna **solo i fili** che le collegano. Le maschere degli strati inferiori sono le stesse per tutti i clienti, e ognuno paga solo quelle dei suoi pochi livelli di metal.

### Confronto e scelta (pp. 61–63)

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

## Domande da esame

- Cosa sono i sistemi VLSI; differenza fra sistema, circuito integrato, chip e wafer.
- Legge di Moore e sua causa; nodo tecnologico; vantaggi della riduzione delle dimensioni.
- $C_1 = C_F/N + C_V$: costi fissi e variabili, da cosa dipendono.
- Costo di processo e resa: ricavare $C_{processo} \approx C_{wafer}(A/A_W)e^{AD}$ e commentare la dipendenza dall'area.
- Maschere e layout; leggere la sezione di un circuito CMOS.
- FPGA, structured ASIC, ASIC cell-based e full-custom: caratteristiche, confronto, scelta in base al volume.
- IDM, fabless, fonderie; SoC, IP soft e hard, co-design.

_Aggiornato: 2026-10-10 — file unico per il PDF_
