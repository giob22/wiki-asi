---
tipo: concetto
importanza_esame: media
prerequisiti: []
fonti_pdf: ["Lez001-introduzione.pdf#page=6", "Lez001-introduzione.pdf#page=7", "Lez001-introduzione.pdf#page=8", "Lez001-introduzione.pdf#page=9", "Lez001-introduzione.pdf#page=10", "Lez001-introduzione.pdf#page=11", "Lez001-introduzione.pdf#page=12"]
---

# Sistemi VLSI: cosa sono, dove si usano, come sono fatti

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=7]]

I **sistemi elettronici a larga scala di integrazione (VLSI**, *Very Large Scale Integration*) integrano su una **medesima tessera di silicio (chip)** un numero **sempre crescente di dispositivi elettronici**. Sono alla base di innumerevoli applicazioni, a volte in modo evidente, a volte più nascosto, e il loro sviluppo ha contribuito a **cambiare radicalmente il mondo** in cui viviamo.

La sezione si apre con il titolo «Problematiche progettuali per i sistemi integrati» ([[Lez001-introduzione.pdf#page=6]]).

## Spiegazione

### Applicazioni
> 📄 Fonte: [[Lez001-introduzione.pdf#page=8]]

- **Elettronica di consumo**, per l'uso quotidiano: smartphone, tablet, smart TV, dispositivi indossabili.
- **Internet delle cose (IoT)**: dispositivi che si collegano alla rete, acquisiscono dati dall'ambiente e sono controllati a distanza con **consumi energetici ridottissimi**.
- **Automobile**: controllo del motore, sistemi avanzati di assistenza alla guida, infotainment.
- **Biomedicale**: misura delle funzioni corporee, nuove frontiere come la *brain-machine interface*.

**Molte di queste applicazioni richiedono circuiti «ad hoc»: gli ASIC** (*Application-Specific Integrated Circuit*, [[asic-full-custom]], [[celle-standard]]).

### Il circolo virtuoso
> 📄 Fonte: [[Lez001-introduzione.pdf#page=9]]

1. La disponibilità di sistemi integrati sempre più complessi **spinge allo sviluppo di applicazioni sempre più sofisticate**.
2. Le nuove applicazioni, con il loro mercato, **fanno da traino alla progettazione di sistemi VLSI** con prestazioni maggiori.
3. Esempio: lo sviluppo di applicazioni e sistemi operativi per PC è andato di pari passo con quello di microprocessori e memorie sempre più avanzati.

### Dal sistema al chip: quattro livelli
> 📄 Fonte: [[Lez001-introduzione.pdf#page=10]] – [[Lez001-introduzione.pdf#page=12]]

| Livello | Cos'è | Fonte |
|---|---|---|
| **Sistema elettronico** | componenti alloggiati su un **circuito stampato** (PCB): **componenti discreti** (condensatori, resistenze, diodi…) e **circuiti integrati** | p.10 |
| **Circuito integrato** | il **chip** chiuso in un **contenitore** (*package*), da cui escono solo i terminali di ingresso/uscita | p.11 |
| **Chip** | dispositivi **microscopici** (pochi nm nelle tecnologie attuali): in un chip grande come un'unghia ci sono **milioni di dispositivi** collegati fra loro | p.11 |
| **Wafer** | **lingotto** cilindrico di silicio tagliato a fette (*wafer*); su un wafer, con sofisticati processi tecnologici, si realizzano **molte copie dello stesso chip** | p.12 |

![[lez001-intro-p10-sistema-elettronico-pcb.png]]
*Figura di [[Lez001-introduzione.pdf#page=10]]: scheda elettronica; frecce rosse sui componenti discreti (condensatori elettrolitici, resistenze, diodi), frecce blu su due circuiti integrati («al suo interno può contenere milioni di dispositivi elementari interconnessi sul chip»).*

![[lez001-intro-p11-circuito-integrato-package.png]]
*Figura di [[Lez001-introduzione.pdf#page=11]]: un circuito integrato su scheda; l'esploso di un processore Intel (coperchio, chip, substrato del package); la foto del chip (die) con i blocchi funzionali.*

![[lez001-intro-p12-lingotto-wafer.png]]
*Figura di [[Lez001-introduzione.pdf#page=12]]: lingotto di silicio, lingotto suddiviso in wafer, wafer su cui sono realizzati i chip (la griglia di rettangoli).*

🧩 Perché si fanno molte copie su un wafer: il costo di lavorazione di un wafer è (circa) fisso, quindi più chip ci stanno, meno costa il singolo chip. È la base del calcolo dei costi ([[costi-dei-circuiti-integrati]]). Il modo in cui sul wafer si costruiscono i transistori è in [[fabbricazione-cmos]].

> 🎯 Esame: cosa significa VLSI; differenza fra sistema elettronico, circuito integrato, chip e wafer; perché nascono gli ASIC.

## Perché importa

Inquadra il corso: si studia come **progettare** il chip ([[livelli-di-astrazione]]) tenendo conto di **costi** ([[costi-dei-circuiti-integrati]]) e **tecnica di implementazione** ([[tecniche-di-implementazione]]).

## Connessioni

- [[storia-e-legge-di-moore]]: come si è arrivati a milioni o miliardi di dispositivi.
- [[fabbricazione-cmos]]: come si realizzano i transistori sul wafer.
- [[tecniche-di-implementazione]]: FPGA, ASIC custom, structured ASIC.

## Fonti

- [[introduzione-al-corso]]
- [[Lez001-introduzione.pdf#page=6]] – [[Lez001-introduzione.pdf#page=12]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001-introduzione.pdf_
