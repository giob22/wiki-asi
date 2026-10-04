---
tipo: concetto
importanza_esame: media
prerequisiti: ["transistore-mos", "pmos", "sistemi-vlsi"]
fonti_pdf: ["Lez001-introduzione.pdf#page=12", "Lez001-introduzione.pdf#page=28", "Lez001-introduzione.pdf#page=29", "Lez001-introduzione.pdf#page=30", "Lez001-introduzione.pdf#page=31", "Lez002-TecnicheDiProgetto.pdf#page=11"]
---

# Fabbricazione CMOS: come si realizzano i MOSFET in un circuito integrato

> Questa pagina unisce quello che dicono le slide (📄, pp. 28–31 della Lez001) con la spiegazione del processo di fabbricazione, che nelle slide è solo accennato. Le parti 📚 vengono dai testi consigliati dal corso (Weste-Harris, *CMOS VLSI Design*, cap. 1.5 e 3; Rabaey, *Circuiti integrati digitali*, cap. 2: [[Lez001-introduzione.pdf#page=3]]).

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=28]]

Per realizzare un dispositivo CMOS servono **numerosi passi fotolitografici**, e quindi **numerose maschere**: dalla maschera che identifica la **well** fino a quella dell'**ultimo livello di metal**.
- Il **layout** del circuito è la **rappresentazione grafica delle maschere**, ognuna identificata da un **colore diverso**.
- **Nelle tecnologie più avanzate il costo delle maschere è molto elevato**, viste le tolleranze estremamente spinte richieste ([[costi-dei-circuiti-integrati]]).

Dalla Lez002 ([[Lez002-TecnicheDiProgetto.pdf#page=11]]): a livello layout il sistema è descritto in modo **geometrico**, come un insieme di **rettangoli di polisilicio, di diffusioni N e P, di metallizzazioni**, ecc. che nella loro composizione definiscono i **transistori** e le **linee di interconnessione**. Le informazioni geometriche del layout servono a realizzare le **maschere fotolitografiche**.

## Spiegazione

### 1. Il risultato finale: la sezione di un circuito CMOS
> 📄 Fonte: [[Lez001-introduzione.pdf#page=29]]

![[lez001-intro-p29-cmos-sezione.png]]
*Figura di [[Lez001-introduzione.pdf#page=29]]: sezione di un circuito CMOS. In basso il **substrato P**. A sinistra una **well N** con dentro due diffusioni **P** (source e drain del **PMOS**); a destra, direttamente nel substrato, due diffusioni **N** (source e drain dell'**NMOS**). Sopra il canale di ciascun transistore c'è il gate (rosso) su un ossido sottile. Sopra ancora, separati da strati isolanti (grigio), tre livelli di metallo (**metal 1, 2, 3**) collegati fra loro e ai dispositivi da **Via 1, Via 2, Via 3**. «Le tecnologie attuali utilizzano fino a 10 livelli di metal.»*

Come leggere la figura:
- **Perché serve la well.** Il PMOS ha bisogno di source e drain P in un corpo di tipo N ([[pmos]]). Il wafer è di tipo P (ospita gli NMOS), quindi per i PMOS si scava una «vasca» N: la **n-well**. È il «C» di CMOS: due tipi di transistori complementari sullo stesso chip.
- **Body.** Il substrato P è il body di tutti gli NMOS, collegato al potenziale più basso (GND); la n-well è il body dei PMOS, collegata al più alto ($V_{DD}$). Così le giunzioni restano sempre in inversa ([[transistore-mos]], [[Lez003-MOS.pdf#page=3]]).
- **Dispositivi in basso, fili in alto.** Il front-end of line (📚 FEOL) costruisce i transistori nel silicio; il back-end of line (📚 BEOL) costruisce sopra, a strati, la rete di collegamenti metallici.

![[lez001-intro-p30-cmos-prospettiva.png]]
*Figura di [[Lez001-introduzione.pdf#page=30]]: vista in prospettiva. Substrato p leggermente drogato (beige), n-well (verde); diffusioni n+ (verdi chiare) e p+ (arancioni); gate in polisilicio (rosa) separati da zone di ossido di campo (grigio scuro); sopra le linee di **metal-1** (blu) che scendono a contattare diffusioni e gate.*

![[lez001-intro-p31-cmos-layout-inverter.png]]
*Figura di [[Lez001-introduzione.pdf#page=31]]: layout (vista dall'alto) di due invertitori CMOS. In alto le **regioni P** (viola, dentro il rettangolo della **N-well**), in basso le **regioni N** (azzurro). Le strisce **rosse verticali** sono il polisilicio: dove attraversano una diffusione formano un transistore (il gate). Il **metal 1** (blu) porta $V_{DD}$ in alto, GND in basso e collega le uscite; i quadratini con la croce sono i **contatti/via**. Un quadratino rosa al centro collega l'uscita del primo invertitore al gate del secondo (scritte «Input (A)», «Output A»).*

🧩 **Come si legge un transistore nel layout:** il transistore è l'**incrocio** fra una striscia di polisilicio e una regione di diffusione. La **larghezza della diffusione** sotto il poly è la $W$, lo **spessore della striscia di poly** è la $L$. Per questo nel corso $L$ è sempre la minima della tecnologia e $W$ è libera: $L$ è la riga di poly più sottile che il processo sa fare ([[transistore-mos]], [[dimensionamento-dei-dispositivi]]).

### 2. Gli strumenti del processo
> 📚 Fonte esterna (Weste-Harris cap. 3; Rabaey cap. 2)

| Operazione | Cosa fa |
|---|---|
| **Ossidazione** | si fa crescere ossido di silicio (SiO₂) riscaldando il wafer in ossigeno: per l'ossido di gate (sottilissimo, $t_{ox}$ di pochi nm) e per gli isolamenti |
| **Deposizione** | si deposita uno strato di materiale su tutto il wafer: polisilicio, dielettrici, metalli |
| **Fotolitografia** | si stende un **fotoresist** (resina sensibile alla luce), lo si illumina **attraverso una maschera** e si sviluppa: il resist resta solo dove serve e protegge le zone sottostanti. È il passo che trasferisce il disegno del layout sul wafer, e richiede **una maschera per ogni strato** |
| **Incisione** (*etching*) | si rimuove il materiale non protetto dal resist |
| **Impiantazione ionica** | si sparano ioni droganti (boro per il tipo p; fosforo o arsenico per il tipo n) nelle zone scoperte, poi un trattamento termico li attiva |
| **CMP** (planarizzazione) | si leviga la superficie per renderla piana prima dello strato successivo |

Ogni strato del layout corrisponde a uno o più cicli **deposizione/ossidazione → fotolitografia → incisione o impiantazione → rimozione del resist**.

### 3. Il flusso, passo per passo, per un invertitore
> 📚 Fonte esterna, per il processo n-well di base (Weste-Harris §1.5). 🧩 Lo schema è mio.

![[schema-fabbricazione-cmos.svg]]
*🧩 Schema mio, qualitativo e non in scala: le fasi principali in sezione, con gli stessi elementi della figura di [[Lez001-introduzione.pdf#page=29]]. Per semplicità mancano i contatti di body (*well tap* e *substrate tap*) e gli spaziatori laterali dei gate.*

1. **Wafer di partenza.** Una fetta di silicio monocristallino, leggermente drogato p, tagliata dal lingotto ([[Lez001-introduzione.pdf#page=12]]).
2. **N-well (prima maschera).** Fotolitografia: il resist copre tutto tranne le zone dove andranno i PMOS. Impiantazione di donatori (fosforo) e diffusione termica, che formano la vasca n.
3. **Isolamento.** Fra un transistore e l'altro si scavano trincee riempite di ossido (STI, *shallow trench isolation*). Senza isolamento, le diffusioni di transistori vicini sarebbero collegate attraverso il silicio. In tecnologie più vecchie c'era l'ossido di campo (LOCOS), quello grigio scuro della figura di p.30.
4. **Ossido di gate e polisilicio.** Si fa crescere l'**ossido di gate**, lo strato da cui dipendono $C'_{ox} = \varepsilon_{ox}/t_{ox}$ ([[Lez003-MOS.pdf#page=6]]) e la corrente di gate per tunnel ([[correnti-di-leakage]]). Sopra si deposita il **polisilicio** e lo si sagoma con la maschera del poly: nascono i gate. Questa maschera fissa la $L$ di tutti i transistori, ed è la più critica del processo.
5. **Impiantazione n+.** Una maschera scopre solo le zone NMOS; si impianta arsenico. Il gate fa da maschera al canale sotto di sé, quindi source e drain si formano **esattamente ai due lati del gate**: è il ***processo self-aligned*** (auto-allineato). Il gate non deve essere allineato a mano alle diffusioni: la $L$ effettiva è la larghezza del poly.
6. **Impiantazione p+.** Lo stesso per i PMOS, con boro, nella n-well.
7. **Contatti.** Si deposita un dielettrico su tutto, poi la maschera dei contatti apre dei fori sopra diffusioni e gate, che vengono riempiti di metallo (tungsteno).
8. **Metal 1, via, metal 2, …** Si deposita e si sagoma il primo livello di metallo (alluminio, o rame nei processi moderni), che collega i dispositivi: per l'invertitore GND, $V_{DD}$, l'uscita comune e l'ingresso comune ai due gate. Poi dielettrico, via, metal 2, e così via fino a **una decina di livelli** ([[Lez001-introduzione.pdf#page=29]]). Ogni livello richiede le sue maschere.
9. **Passivazione, test, taglio e package.** Uno strato protettivo finale, il test dei chip sul wafer, il taglio e l'incapsulamento ([[Lez001-introduzione.pdf#page=32]], [[costi-dei-circuiti-integrati]]).

🧩 Conteggio delle maschere, solo per questo processo semplificato: n-well, attivo/STI, poly, n+, p+, contatti, metal 1, e poi via + metal per ogni livello. Con 10 livelli di metal sono già oltre 25 maschere; i processi reali ne usano molte di più. Spiega il «numerose maschere» e l'alto costo fisso.

### Animazione e video
- 🧩 **Animazione interattiva** in 13 passi (ossidazione, resist, esposizione UV, sviluppo, n-well, STI, ossido di gate e poly, gate, n+, p+, contatti, metal), con la vista dall'alto delle maschere: [Dal wafer all'invertitore CMOS](https://claude.ai/artifact/JZUM6z2uEyyw1aZb7WEZ96). Copia locale: `output/animazione-fabbricazione-cmos.html`.
- 🧩 Cosa succede **prima** delle maschere (dalle specifiche al layout, fino al tape-out): [Dal codice al chip](https://claude.ai/artifact/Wgj4KiCZDbdPXnM6tgCZjo), spiegata in [[esempio-guidato-dal-codice-al-chip]].
- 📚 Video su YouTube (in inglese, non fanno parte del materiale del corso):
  - [Basic CMOS Inverter Fabrication Steps Animation](https://www.youtube.com/watch?v=w7YcB_1SFQQ): gli stessi passi, in sezione;
  - [CMOS Integrated Circuits Fabrication and Layout Design Animation](https://www.youtube.com/watch?v=8nmgOenilCE): processo e layout;
  - [CMOS inverter fabrication process](https://www.youtube.com/watch?v=Q7yLKDbOb0k): dal silicio al circuito integrato;
  - [How are microchips made? (TED-Ed)](https://www.youtube.com/watch?v=IkRXpFIRUl4): panoramica generale;
  - [CMOS Fabrication (playlist)](https://www.youtube.com/playlist?list=PLgwJf8NK-2e7RYgpn3JSMVbDfh1nXYVcT).

### 4. Dal layout alle maschere
> 📄 Fonte: [[Lez001-introduzione.pdf#page=28]], [[Lez002-TecnicheDiProgetto.pdf#page=11]]

- Ogni **colore** del layout è uno **strato**, cioè una **maschera**: well, attivo/diffusioni, poly, impiantazioni n+ e p+, contatti, metal 1, via 1, metal 2, …
- Il progettista disegna (o il CAD genera) i rettangoli; la fonderia ne ricava le maschere fotolitografiche.
- 📚 Le **regole di progetto** (*design rules*) fissano larghezze e distanze minime per ogni strato: per esempio la distanza minima fra due linee di metallo, la stessa che determina il passo delle tracce nel routing ([[Lez002-TecnicheDiProgetto.pdf#page=44]], [[channel-routing-left-edge]]).

### 5. Oltre il processo planare
Dal nodo 16 nm in giù il transistore non è più planare: il canale diventa una **pinna** verticale avvolta dal gate (**FinFET**), e poi una pila di nanosheet (**GAA**) ([[finfet]], [[gaafet]], [[Lez003-MOS.pdf#page=53]]). Il principio del processo (fotolitografia, deposizione, incisione, impiantazione, strati di metal sopra) resta lo stesso, con molti più passi e maschere.

> 🎯 Esame: cosa sono le maschere e perché sono un costo fisso elevato; cosa rappresenta il layout; saper leggere la sezione di p.29 (substrato p, n-well, diffusioni n+/p+, gate, metal e via) e il layout di p.31 (dove sono NMOS e PMOS, cosa sono W e L).

## Perché importa

Collega il mondo del progetto (layout, Lez002) a quello del dispositivo (Lez003): $L$, $W$, $t_{ox}$, body e well, che nei modelli sono parametri, qui diventano geometrie e strati reali.

## Connessioni

- [[transistore-mos]], [[pmos]]: le strutture realizzate.
- [[costi-dei-circuiti-integrati]]: maschere = costo fisso; wafer processing = costo variabile.
- [[resa-di-fabbricazione]]: i difetti nascono nei passi di processo.
- [[livelli-di-astrazione]]: il livello layout è la descrizione delle maschere.
- [[piazzamento-celle-standard]]: i livelli di metal usati per celle e routing.

## Fonti

- [[introduzione-al-corso]], [[tecniche-di-progetto-vlsi]]
- [[Lez001-introduzione.pdf#page=28]] – [[Lez001-introduzione.pdf#page=31]], [[Lez002-TecnicheDiProgetto.pdf#page=11]]
- 📚 Weste, Harris, *CMOS VLSI Design*, cap. 1.5 e 3; Rabaey, *Circuiti integrati digitali*, cap. 2 (testi indicati a [[Lez001-introduzione.pdf#page=3]])

_Aggiornato: 2026-10-02 — creazione da ingest Lez001/Lez002 + spiegazione del processo su richiesta_
_Aggiornato: 2026-10-02 — aggiunti animazione interattiva e video YouTube_
_Aggiornato: 2026-10-03 — rimando all'animazione del flusso di progetto_
