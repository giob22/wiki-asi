---
tipo: entità
categoria: architettura
---

# Celle standard e ASIC cell-based

## Cos'è

> 📄 Fonte: [[Lez001-introduzione.pdf#page=56]], [[Lez002-TecnicheDiProgetto.pdf#page=20]]

Nell'approccio **cell-based** l'elemento atomico del progetto non è più un rettangolo del layout, ma una **cella** di una **libreria di celle standard**.
- Le celle sono **legate alla tecnologia** e **pre-caratterizzate**, per esempio dalla fonderia.
- Il circuito si progetta **collegando celle standard e IP**.
- La produttività è **molto maggiore** del full-custom: non si progetta il layout di nessuna cella, e si usano potenti CAD. **È la tecnica digitale prevalente.**
- Il tempo per avere il chip resta comunque **significativo**: bisogna attendere fabbricazione e incapsulamento.

## Organizzazione del layout

> 📄 Fonte: [[Lez001-introduzione.pdf#page=57]], [[Lez002-TecnicheDiProgetto.pdf#page=21]]

- **Tutte le celle hanno la stessa altezza.** La larghezza varia con la funzione, il numero di ingressi e le $W$ dei MOS.
- Le celle sono in **righe**. Affiancandole, le linee di alimentazione si collegano da sole.
- I **canali di collegamento** (*routing channels*) servono per i fili fra i pin delle celle.
- Si usano più livelli di metal, per esempio m1 per i fili orizzontali e m2 per quelli verticali.

![[lez001-intro-p57-standard-cells.png]]
*Figura di Lez001 p.57: righe di celle di larghezza diversa, una feedthrough cell, i canali di routing e un modulo funzionale (RAM, moltiplicatore) piazzato a parte.*

## Cosa si conosce di ogni cella

> 📄 Fonte: [[Lez002-TecnicheDiProgetto.pdf#page=33]], [[Lez002-TecnicheDiProgetto.pdf#page=34]]

- La **posizione esatta dei pin** di ingresso e di uscita.
- La **caratterizzazione** di **ritardi** e **potenza**.

Esempio: la NAND a 3 ingressi di STMicroelectronics. Ogni ritardo ha la forma $t_p = t_0 + k_C\,C + k_T\,T$, con $C$ = capacità di carico e $T$ = tempo di salita/discesa dell'ingresso.

| Cammino | 1.2 V – 125 °C | 1.6 V – −40 °C |
|---|---|---|
| In1 → $t_{pLH}$ | $0.073 + 7.98C + 0.317T$ | $0.020 + 2.73C + 0.253T$ |
| In1 → $t_{pHL}$ | $0.069 + 8.43C + 0.364T$ | $0.018 + 2.14C + 0.292T$ |
| In2 → $t_{pLH}$ | $0.101 + 7.97C + 0.318T$ | $0.026 + 2.38C + 0.255T$ |
| In2 → $t_{pHL}$ | $0.097 + 8.42C + 0.325T$ | $0.023 + 2.14C + 0.269T$ |
| In3 → $t_{pLH}$ | $0.120 + 8.00C + 0.318T$ | $0.031 + 2.37C + 0.258T$ |
| In3 → $t_{pHL}$ | $0.110 + 8.41C + 0.280T$ | $0.027 + 2.15C + 0.223T$ |

Le unità non sono indicate nella slide.

![[lez002-progetto-p34-nand3-standard-cell.png]]
*Figura di p.34: layout della cella NAND3, con i binari VDD e GND, i gate in polisilicio (rosso) e i pin di I/O.*

## Porta, cella e istanza

> 🧩 Spiegazione aggiuntiva, su [[Lez002-TecnicheDiProgetto.pdf#page=8]]

- **Porta logica:** una funzione (per esempio «NAND a 2 ingressi»), senza forma né dimensioni.
- **Cella:** il layout già pronto di una porta **in una certa dimensione** (NAND2_X1, NAND2_X2…), con pin e ritardi noti.
- **Istanza:** una copia di una cella usata nel circuito, con un nome (U1, U2…). La cella è il timbro, l'istanza è l'impronta.
- Una cella può contenere più porte: un flip-flop è una sola cella.

![[figura-progetto-cella-nand2-layout.svg]]
*🧩 Layout schematico della cella NAND2 in versione X1 e X2: stessa altezza, la X2 è più larga perché ha $W$ doppie.*

![[figura-progetto-cella-vs-istanza.svg]]
*🧩 Una cella in libreria e tre sue istanze nel circuito.*

## Link ai concetti correlati

- [[asic-full-custom]], [[tecniche-di-implementazione]], [[piazzamento-celle-standard]], [[flusso-di-progetto-semicustom]], [[esempio-guidato-dal-codice-al-chip]]

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
