---
tipo: concetto
importanza_esame: media
prerequisiti: ["celle-standard", "floorplanning"]
fonti_pdf: ["Lez002-TecnicheDiProgetto.pdf#page=32", "Lez002-TecnicheDiProgetto.pdf#page=35", "Lez002-TecnicheDiProgetto.pdf#page=36", "Lez002-TecnicheDiProgetto.pdf#page=37", "Lez002-TecnicheDiProgetto.pdf#page=38", "Lez002-TecnicheDiProgetto.pdf#page=39", "Lez002-TecnicheDiProgetto.pdf#page=40", "Lez002-TecnicheDiProgetto.pdf#page=41", "Lez002-TecnicheDiProgetto.pdf#page=42"]
---

# Piazzamento e collegamento di celle standard: livelli di metal e alimentazioni

## Definizione

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=32]], [[Lez002-TecnicheDiProgetto.pdf#page=35]]

Dopo il floorplanning, nel back-end le celle standard vengono **piazzate in righe** e **collegate** con le interconnessioni metalliche. Come si organizzano righe e collegamenti dipende dal **numero di livelli di metal** della tecnologia.

Regola comune: **su una stessa riga le celle sono affiancate in modo da condividere le linee di alimentazione** ($V_{DD}$ e GND).

## Spiegazione

### Caso 1: due soli livelli di metal, con canali di routing
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=35]] – [[Lez002-TecnicheDiProgetto.pdf#page=37]]

- Si usa un livello (per esempio **metal1**) per i collegamenti **orizzontali** e l'altro (**metal2**) per quelli **verticali**. Dove serve, delle **vie** collegano tracce orizzontali e verticali.
- Fra una riga di celle e la successiva si lascia un **canale di collegamento**, che serve a completare i collegamenti.
- **Esempio** (p.36): collegare i pin A-A, B-B e C-C fra la riga di sopra e quella di sotto. Ogni collegamento scende in verticale (metal2) dal pin nel canale, corre in orizzontale (metal1) e riscende in verticale verso il pin dell'altra riga.

![[lez002-progetto-p35-due-livelli-metal.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=35]]: due righe di celle (VDD in alto e GND in basso per ciascuna), separate da un canale di collegamento vuoto.*

![[lez002-progetto-p36-routing-due-livelli.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=36]]: a sinistra le due righe con i pin A, B, C in basso nella riga superiore e B, C, A in alto nella riga inferiore; a destra il routing: segmenti verticali (metal2, viola) e orizzontali (metal1, azzurri), con le vie nei punti di giunzione. Gli orizzontali stanno su tracce diverse per non incrociarsi.*

**Il problema** ([[Lez002-TecnicheDiProgetto.pdf#page=37]]): in una vecchia tecnologia a due livelli di metal i **canali di routing** sono **chiaramente evidenti**, e **la maggior parte dell'area del chip è dovuta alle interconnessioni**. La **percentuale di utilizzo dell'area**, cioè il rapporto fra **area delle gate** e **area totale** del circuito, è **scadente**.

![[lez002-progetto-p37-layout-due-livelli.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=37]]: layout di un blocco a celle standard con due livelli di metal: righe sottili di celle separate da canali larghi pieni di fili.*

### Caso 2: molti livelli di metal, routing sopra le celle
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=38]] – [[Lez002-TecnicheDiProgetto.pdf#page=41]]

- Con **più livelli di metallizzazione** la percentuale di utilizzo **migliora notevolmente**.
- Le celle usano **soltanto i primi due livelli** di metal; per le interconnessioni si usano i **livelli superiori** (per esempio da **metal3 a metal8**). **I collegamenti si fanno sopra le celle** e l'area dei canali di routing si riduce drasticamente.
- **Le celle della riga adiacente sono ruotate di 180°** e piazzate **senza lasciare alcun canale**: due righe vicine condividono la linea di GND (o di $V_{DD}$).
- Le tecnologie attuali offrono **una decina di livelli di metal** per le interconnessioni.
- **Esempio** (p.40): collegare A-A e B-B con **metal3 verticale** e **metal4 orizzontale**, sopra le celle.
- Con **sette livelli di metal** (p.41) il routing è tutto sopra le celle, che restano **«nascoste»** sotto i metal. La **percentuale di utilizzo può superare il 90 %**.

![[lez002-progetto-p39-piu-livelli-metal.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=39]]: due righe di celle a contatto: la seconda è ribaltata, e le due linee di GND si toccano al centro; $V_{DD}$ in cima e in fondo.*

![[lez002-progetto-p40-routing-piu-livelli.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=40]]: collegamenti A-A e B-B fatti sopra le celle con metal3 verticale e metal4 orizzontale (verdi e gialli), con le vie (quadratini azzurri).*

![[lez002-progetto-p41-sette-livelli-metal.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=41]]: blocco in una tecnologia a sette livelli di metal: un fitto intreccio di fili colorati copre tutte le celle; le strisce viola verticali sono le alimentazioni.*

> 🧩 **Esempio concreto** ([[esempio-guidato-dal-codice-al-chip]]). Le 5 celle del riporto registrato (NAND2_X1 ×3, NAND3_X1, DFF_X1) stanno affiancate in una riga, larghe in proporzione ai loro transistori: la DFF è la più larga.
> - **Con 2 livelli di metal** i fili andrebbero nel canale sopra o sotto la riga. Un filo che deve attraversare la riga avrebbe bisogno di una feedthrough cell.
> - **Con molti livelli** (come a p.40) la net a diventa un tratto **orizzontale in metal4** sopra le celle, con due discese **verticali in metal3** e due vie fino ai pin A di U1 e U2. Il clock, che corre in orizzontale, incrocia quelle discese senza toccarle, perché sta su un altro livello.

🧩 **Perché la riga ribaltata:** ribaltando la seconda riga, le sue linee di GND finiscono accanto a quelle della prima e si possono fondere. Si risparmia una linea di alimentazione ogni due righe, e non serve spazio fra le righe.


![[figura-progetto-riga-e-routing.svg]]
*🧩 Figura mia (`output/grafici/genera_figure_progetto.py`).*
- ***Sopra, il placement:** le 5 istanze affiancate in una riga, larghe in proporzione ai loro transistori. La DFF è la più larga; i binari VDD e GND diventano continui.*
- ***Sotto, il routing con molti livelli di metal:** orizzontali in metal 4 e verticali in metal 3, come in [[Lez002-TecnicheDiProgetto.pdf#page=40]], con le vie (■) nei punti di cambio di livello.*
- *Le net a, b, c, d e clk corrono sopra la riga; n1, n2, n3 e y sotto.*

### Alimentazioni
> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=42]]

Le **linee orizzontali di alimentazione** delle righe sono **collegate fra loro con strisce verticali** (*power stripes*).

![[lez002-progetto-p42-alimentazioni.png]]
*Figura di [[Lez002-TecnicheDiProgetto.pdf#page=42]]. Sinistra: layout in cui non è ancora stato fatto il routing dei segnali: ci sono solo le righe con le linee orizzontali VDD/GND (blu) e due strisce verticali (rosse) di GND e VDD. Destra: lo stesso layout dopo il completamento del routing.*

🧩 Le strisce verticali, su un metal alto e più spesso, portano la corrente dai pad a tutte le righe con poca resistenza, in modo che la tensione di alimentazione arrivi quasi intatta a ogni cella.

> 🎯 Esame: organizzazione a righe e condivisione delle alimentazioni; routing con due livelli di metal (canali) contro molti livelli (sopra le celle, righe ribaltate); percentuale di utilizzo; power stripes.

## Connessioni

- [[celle-standard]]: stessa altezza, alimentazioni che combaciano.
- [[channel-routing-left-edge]]: come si collegano i pin dentro un canale.
- [[maze-routing]]: routing in regioni non rettangolari.
- [[fabbricazione-cmos]]: i livelli di metal e le vie nella sezione del chip ([[Lez001-introduzione.pdf#page=29]]).

## Fonti

- [[tecniche-di-progetto-vlsi]]
- [[Lez002-TecnicheDiProgetto.pdf#page=32]], [[Lez002-TecnicheDiProgetto.pdf#page=35]] – [[Lez002-TecnicheDiProgetto.pdf#page=42]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez002-TecnicheDiProgetto.pdf_
_Aggiornato: 2026-10-03 — aggiunto esempio concreto (riporto registrato, [[esempio-guidato-dal-codice-al-chip]])_
_Aggiornato: 2026-10-03 — aggiunte figure (porte, celle, RTL, netlist, back-end) da `output/grafici/genera_figure_progetto.py`_
