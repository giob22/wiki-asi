---
tipo: concetto
importanza_esame: media
prerequisiti: ["livelli-di-astrazione"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=13", "Lez002-TecnicheDiProgetto.pdf#page=14", "Lez002-TecnicheDiProgetto.pdf#page=15", "Lez002-TecnicheDiProgetto.pdf#page=16", "Lez002-TecnicheDiProgetto.pdf#page=17"]
---

# Flussi top-down e bottom-up

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=14]]

- Il flusso che **parte dalle specifiche e arriva al layout** è di tipo **top-down**.
- **Spesso non basta un approccio top-down**: i parametri di prestazione sono valutati accuratamente **solo a livello layout**, quindi non si può essere sicuri che, partendo da una certa descrizione RTL, il circuito finale rispetti le specifiche di **potenza, area e velocità**.
- Se le specifiche non sono soddisfatte bisogna **migliorare il progetto operando in verso bottom-up**: si risale a un livello di astrazione superiore e si ridiscende.

## Spiegazione

### Tre modi di risalire
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=15]] – [[Lez002-TecnicheDiProgetto.pdf#page=17]]

| Si risale a… | Cosa si può fare | Sforzo | Miglioramento | Fonte |
|---|---|---|---|---|
| **Layout** (si resta lì) | ottimizzare **piazzamento e collegamento** delle celle per **ridurre gli elementi parassiti** | **ridotto** | **alquanto limitato** | p.15 |
| **Gate** | modificare per esempio la **struttura dei circuiti aritmetici**, oppure i **vincoli imposti in fase di sintesi** | maggiore: ogni modifica a livello gate richiede **un nuovo layout** | **più significativo** | p.16 |
| **RTL** | migliorare per esempio la **potenza** con forme di **parallelismo**, o **disabilitando i blocchi funzionali** inutili in certe modalità operative | **molto elevato**: si ripassa per più livelli di astrazione prima di avere il nuovo circuito | **molto significativo** | p.17 |

![[lez002-progetto-p15-bottom-up-layout.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=15]]: lo schema dei livelli di astrazione con una freccia rossa che rientra nel livello «Layout». Nelle pp. 16 e 17 la freccia rossa risale fino a «Gate» e fino a «RTL».*

![[lez002-progetto-p16-bottom-up-gate.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=16]]: ritorno al livello Gate.*

![[lez002-progetto-p17-bottom-up-rtl.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=17]]: ritorno al livello RTL.*

🧩 **La regola generale:** più in alto si risale, più si può cambiare e più grande è il guadagno possibile, ma più costa. È coerente con quanto visto nel corso:
- la scelta dell'**architettura** (per esempio ripple-carry contro addizionatori più veloci, [[addizionatore-ripple-carry]]) cambia il ritardo di fattori;
- il **dimensionamento** delle porte su un cammino (livello gate/transistor) lo migliora di decine di percento ([[dimensionamento-ottimo]]: da 9.33 a 7.72 $t_{p0}$);
- il **piazzamento** agisce solo sulla parte di ritardo dovuta ai fili ([[cammini-con-diramazioni]]).

Esempi a livello RTL di «disabilitare i blocchi inutili»: il **clock gating** ([[caricamento-condizionale]], [[Lez006-latch-registri.pdf#page=25]]).

> 🧩 **Esempio concreto: i tre ritorni sul riporto registrato** ([[esempio-guidato-dal-codice-al-chip]]). Il cammino U1 → U4 → U5 sfora il periodo di clock dopo il routing.
> - **Layout:** si sposta U4 accanto a U5 per accorciare il filo d. Poco sforzo, ma si recupera solo il ritardo del filo.
> - **Gate:** si usa la cella complessa del riporto (12 MOS, [[full-adder]]) al posto di 3 NAND2 + 1 NAND3, oppure si stringono i vincoli di sintesi. Più sforzo: serve un nuovo layout.
> - **RTL:** se il riporto fa parte di un sommatore, si cambia l'architettura del sommatore. Molto sforzo, ma è l'unico modo di cambiare il ritardo di un fattore.

> 🎯 Esame: perché il solo flusso top-down non basta; i tre livelli di ritorno bottom-up con sforzo e guadagno.

## Connessioni

- [[livelli-di-astrazione]]: i livelli percorsi.
- [[flusso-di-progetto-semicustom]]: le iterazioni per la **chiusura del timing** sono un ciclo bottom-up.

## Fonti

- [[tecniche-di-progetto-vlsi]]
- [[Lez002-TecnicheDiProgetto.pdf#page=13]] – [[Lez002-TecnicheDiProgetto.pdf#page=17]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez002-TecnicheDiProgetto.pdf_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
