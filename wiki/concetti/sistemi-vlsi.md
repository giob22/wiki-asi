---
tipo: concetto
importanza_esame: media
prerequisiti: []
fonti_pdf: ["Lez001-introduzione.pdf#page=7", "Lez001-introduzione.pdf#page=12"]
---

# Sistemi VLSI: cosa sono, dove si usano, come sono fatti

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=7]]

I **sistemi VLSI** (*Very Large Scale Integration*) integrano su una **medesima tessera di silicio (chip)** un numero **sempre crescente** di dispositivi elettronici. Sono alla base di innumerevoli applicazioni, e il loro sviluppo ha cambiato radicalmente il mondo in cui viviamo.

## Spiegazione

### Applicazioni e circolo virtuoso
> 📄 Fonte: [[Lez001-introduzione.pdf#page=8]], [[Lez001-introduzione.pdf#page=9]]

- **Applicazioni:**
  - **consumo:** smartphone, tablet, smart TV, dispositivi indossabili;
  - **IoT:** dispositivi collegati alla rete, che acquisiscono dati e sono controllati a distanza con consumi ridottissimi;
  - **automobile:** controllo del motore, assistenza alla guida, infotainment;
  - **biomedicale:** misura delle funzioni corporee, *brain-machine interface*.
- Molte di queste applicazioni richiedono circuiti «ad hoc»: gli **ASIC** (*Application-Specific Integrated Circuit*).
- **Circolo virtuoso:** chip più complessi permettono applicazioni più sofisticate, e il mercato di queste applicazioni spinge a progettare chip più potenti. Esempio: le applicazioni e i sistemi operativi per PC sono cresciuti insieme a microprocessori e memorie.

### Dal sistema al wafer
> 📄 Fonte: [[Lez001-introduzione.pdf#page=10]] – [[Lez001-introduzione.pdf#page=12]]

| Livello | Cos'è |
|---|---|
| **Sistema elettronico** | componenti su un circuito stampato: **componenti discreti** (condensatori, resistenze, diodi) e **circuiti integrati** |
| **Circuito integrato** | il chip chiuso in un **contenitore** (package), da cui escono solo i terminali di I/O |
| **Chip** | dispositivi microscopici (pochi nm): milioni di dispositivi collegati in un chip grande come un'unghia |
| **Wafer** | fetta tagliata da un **lingotto** cilindrico di silicio; su un wafer si realizzano **molte copie dello stesso chip** |

![[lez001-intro-p10-sistema-elettronico-pcb.png]]
*Figura di p.10: scheda con componenti discreti (frecce rosse) e circuiti integrati (frecce blu).*

![[lez001-intro-p11-circuito-integrato-package.png]]
*Figura di p.11: circuito integrato, esploso del package di un processore e foto del chip.*

![[lez001-intro-p12-lingotto-wafer.png]]
*Figura di p.12: lingotto, lingotto tagliato in wafer, wafer con i chip.*

> 🎯 Esame: cosa significa VLSI; differenza fra sistema, circuito integrato, chip e wafer.

## Connessioni

- [[storia-e-legge-di-moore]], [[costi-dei-circuiti-integrati]], [[fabbricazione-cmos]], [[tecniche-di-implementazione]]

## Fonti

- [[introduzione-al-corso]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
