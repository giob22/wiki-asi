---
tipo: entità
categoria: architettura
---

# Structured ASIC (ASIC semicustom)

## Cos'è

> 📄 Fonte: [[Lez001-introduzione.pdf#page=58]] – [[Lez001-introduzione.pdf#page=60]]

**Perché esiste.** Rispetto a una FPGA, **a parità di tecnologia**, un ASIC può essere **sensibilmente più veloce**, **occupare meno area** e **dissipare meno potenza** (si stima un miglioramento di **un ordine di grandezza** in area e potenza). Questi vantaggi si pagano con **più costi non ricorrenti** e **tempi di prototipazione più lunghi**. Le metodologie **semi-custom** cercano di coniugare i benefici di FPGA e ASIC.

**L'idea.** Ridurre tempi di realizzazione e costi non ricorrenti partendo da **lotti di wafer in cui sono stati realizzati solo alcuni dei passi di processo**: i ***master wafers***.
- I master wafer, **tutti uguali fra loro** e prodotti su ampia scala, contengono **celle «primitive»** (porte logiche, memorie, blocchi aritmetici…) **non collegate fra loro**. Si parla di ***structured ASIC***: uno schema **regolare e prefabbricato** di celle logiche (***logic fabric***).
- Il chip viene **personalizzato** per una funzione con **ulteriori passi tecnologici**, in cui si realizzano le **interconnessioni metalliche** fra le celle primitive.
- La personalizzazione usa **solo pochi livelli di metallo** e le relative vie, quindi è **molto più semplice** della realizzazione ex-novo di un ASIC.
- I master si producono in **dimensioni diverse**: i più grandi hanno capacità equivalenti a **milioni di gate**.

## Perché costa meno di un ASIC

> 🧩 Spiegazione mia, a partire da [[Lez001-introduzione.pdf#page=28]] e [[Lez001-introduzione.pdf#page=60]]

Le maschere sono il grosso dei costi fissi di prototipazione ([[costi-dei-circuiti-integrati]]). In uno structured ASIC le maschere degli strati inferiori (well, attivo, poly, impiantazioni, primi metal: [[fabbricazione-cmos]]) sono **le stesse per tutti i clienti** e il loro costo è condiviso. Il singolo progetto paga solo le **poche maschere di metal e via** della personalizzazione. In più i master wafer sono già lavorati per metà, quindi il tempo per il prototipo si accorcia (6–9 mesi, [[Lez001-introduzione.pdf#page=63]]).

**Il prezzo:** le celle sono già piazzate e non ottimizzate per l'applicazione, quindi prestazioni inferiori agli ASIC standard-cell e costi ricorrenti maggiori ([[Lez001-introduzione.pdf#page=63]]).

> 🧩 **Esempio concreto** ([[esempio-guidato-dal-codice-al-chip]]). Per il riporto registrato si scelgono 4 porte NAND e un flip-flop fra le celle primitive già presenti sul master wafer, vicine fra loro. Si disegnano solo i fili che le collegano, sui pochi livelli di metal della personalizzazione. Tutte le altre celle restano sul chip, inutilizzate.

## Come si usa nel corso

Via di mezzo nel confronto delle tecniche ([[tecniche-di-implementazione]]), spesso usata per migliorare le prestazioni di sistemi nati su FPGA.

## Link ai concetti correlati

- [[tecniche-di-implementazione]], [[fpga]], [[celle-standard]], [[costi-dei-circuiti-integrati]]

## Fonti

- [[introduzione-al-corso]]
- [[Lez001-introduzione.pdf#page=58]], [[Lez001-introduzione.pdf#page=59]], [[Lez001-introduzione.pdf#page=60]], [[Lez001-introduzione.pdf#page=62]], [[Lez001-introduzione.pdf#page=63]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001-introduzione.pdf_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
