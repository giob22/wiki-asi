---
tipo: concetto
importanza_esame: alta
prerequisiti: ["sistemi-vlsi"]
fonti_pdf: ["Lez001-introduzione.pdf#page=24", "Lez001-introduzione.pdf#page=25", "Lez001-introduzione.pdf#page=26", "Lez001-introduzione.pdf#page=27", "Lez001-introduzione.pdf#page=32", "Lez001-introduzione.pdf#page=33", "Lez001-introduzione.pdf#page=36", "Lez001-introduzione.pdf#page=37"]
---

# Costi di un circuito integrato

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=26]]

Come per qualsiasi prodotto industriale, i costi di un sistema integrato si dividono in due categorie:
- **costi ricorrenti** (o **variabili**, $C_V$): **dipendono dalla quantità prodotta**, cioè si pagano per ogni chip;
- **costi non ricorrenti** (o **fissi**, $C_F$; in inglese NRE, *non-recurring engineering*, 📚): **indipendenti dal volume di produzione**, cioè i costi di **progetto** e di **prototipazione**.

## Formule

> 🧮 Formula chiave — costo di un chip su una produzione di $N$ esemplari ([[Lez001-introduzione.pdf#page=26]]):
> $$C_1 = \frac{C_F}{N} + C_V$$

> 🧮 Costi variabili ([[Lez001-introduzione.pdf#page=32]]):
> $$C_V = C_{processo} + C_{package} + C_{test}$$

> 🧮 Costo di processo ([[Lez001-introduzione.pdf#page=33]], [[Lez001-introduzione.pdf#page=36]]):
> $$C_{processo} = \frac{C_{wafer}}{n_C\,Y_W},\qquad n_C \cong \frac{A_W}{A},\qquad Y_W \approx e^{-A\,D}\qquad\Longrightarrow\qquad C_{processo} \approx C_{wafer}\,\frac{A}{A_W}\,e^{A\,D}$$

| Simbolo | Significato | Unità |
|---|---|---|
| $C_1$ | costo del singolo chip | € o $ |
| $C_F$ | costi fissi: progettazione + maschere (**molto elevati**) | € |
| $N$ | volume di produzione (numero di pezzi) | — |
| $C_V$ | costi variabili per chip | € |
| $C_{wafer}$ | costo di un wafer lavorato | € |
| $n_C$ | numero di chip per wafer | — |
| $Y_W$ | **resa**: frazione di chip funzionanti (privi di difetti) | — |
| $A_W$ | area del wafer | cm² |
| $A$ | area del chip | cm² |
| $D$ | densità di difetti (difetti per unità di area) | cm⁻² |

Ricapitolazione della slide ([[Lez001-introduzione.pdf#page=37]]): $N$ volume di produzione; $C_F$ progettazione + maschere (molto elevati); $C_V = C_{package} + C_{test} + C_{processo}$; $C_{processo} = C_{wafer}(A/A_W)\,e^{A\cdot D}$.

## Derivazioni

### Derivazione — $C_1 = C_F/N + C_V$
**Fonte:** [[Lez001-introduzione.pdf#page=26]]
> 🧩 Passaggi espliciti

Il costo totale di una produzione di $N$ pezzi è la quota fissa più $N$ volte la quota per pezzo: $C_{tot} = C_F + N\,C_V$. Dividendo per $N$:
$$C_1 = \frac{C_{tot}}{N} = \frac{C_F + N\,C_V}{N} = \frac{C_F}{N} + C_V$$
**Lettura:** i costi fissi si **ammortizzano** sul volume. Per $N$ piccolo domina $C_F/N$; per $N \to \infty$, $C_1 \to C_V$.

### Derivazione — $C_{processo} = C_{wafer}/(n_C Y_W)$
**Fonte:** [[Lez001-introduzione.pdf#page=33]]
> 🧩 Passaggi espliciti

Un wafer costa $C_{wafer}$ e contiene $n_C$ chip, di cui solo la frazione $Y_W$ funziona. I chip **vendibili** per wafer sono $n_C\,Y_W$, e il costo del wafer va diviso solo su questi:
$$C_{processo} = \frac{C_{wafer}}{n_C\cdot Y_W}$$
I chip difettosi si pagano lo stesso: il loro costo ricade su quelli buoni.

### Derivazione — $n_C \cong A_W/A$
**Fonte:** [[Lez001-introduzione.pdf#page=33]]
Numero di chip ≈ area del wafer / area del chip. Il valore vero è **inferiore**, perché i chip sono rettangolari e il wafer è circolare: parte dell'area vicino al bordo resta inutilizzata.

### Derivazione — $C_{processo} \approx C_{wafer}\,(A/A_W)\,e^{AD}$
**Fonte:** [[Lez001-introduzione.pdf#page=36]] («dalle equazioni precedenti si ha»)
$$
\begin{aligned}
C_{processo} &= \frac{C_{wafer}}{n_C\,Y_W} && \text{p.33}\\
&\approx \frac{C_{wafer}}{\dfrac{A_W}{A}\cdot e^{-AD}} && n_C \cong A_W/A,\ Y_W \approx e^{-AD}\\
&= C_{wafer}\cdot\frac{A}{A_W}\cdot\frac{1}{e^{-AD}} && \text{divido per una frazione}\\
&= C_{wafer}\,\frac{A}{A_W}\,e^{AD} && 1/e^{-x} = e^{x}
\end{aligned}
$$
($Y_W \approx e^{-AD}$: [[resa-di-fabbricazione]].)

**Lettura della slide:** i costi di processo, e quindi i costi variabili, **dipendono dall'area del chip**.
- **Chip piccoli e resa alta** ($AD \ll 1$): $e^{AD}\approx 1 + AD \approx 1$, quindi $C_{processo} \approx C_{wafer}\,A/A_W$: dipendenza **lineare** da $A$.
- **Chip grandi:** il fattore $e^{AD}$ esplode e i costi variabili **crescono molto rapidamente** con l'area.

🧩 In realtà l'area compare due volte: un chip grande ne fa stare **meno** sul wafer (fattore $A$) **e** ha più probabilità di contenere un difetto (fattore $e^{AD}$).

![[grafico-costo-processo-vs-area.svg]]
*🧩 Grafico mio dalla formula di [[Lez001-introduzione.pdf#page=36]]: $C_{processo}\cdot A_W/C_{wafer} = A\,e^{AD}$ per $D$ = 0.3, 0.5, 1.0 cm⁻² (valori tipici di p.35). Tratteggio: resa ideale ($Y_W = 1$), retta $A$. Per $A$ piccoli le curve coincidono con la retta, per chip grandi divergono esponenzialmente.*

### Esempio numerico
> 🧩 Esempio mio (valori di $C_{wafer}$ e diametro del wafer scelti da me per illustrare la formula; non sono nelle slide)

Wafer da 300 mm: $A_W = \pi\,(15\ \text{cm})^2 = 707$ cm². $C_{wafer}$ = 5000 €, $D$ = 0.5 cm⁻².

| Area del chip $A$ | $n_C \cong A_W/A$ | $Y_W = e^{-AD}$ | $C_{processo} = C_{wafer}/(n_C Y_W)$ |
|---|---|---|---|
| 0.25 cm² | 2828 | 0.882 | 2.0 € |
| 1 cm² | 707 | 0.607 | 11.7 € |
| 2 cm² | 353 | 0.368 | 38.5 € |

Raddoppiare l'area da 1 a 2 cm² fa più che **triplicare** il costo: un fattore 2 dal numero di chip e un fattore $e^{0.5} = 1.65$ dalla resa.

## Spiegazione

### Perché integrare tutto su un chip
> 📄 Fonte: [[Lez001-introduzione.pdf#page=24]], [[Lez001-introduzione.pdf#page=25]]

Un sistema elettronico si può realizzare in modi diversi. La soluzione migliore dipende dal **volume di produzione**, dal **tempo disponibile** per il progetto, dalle **prestazioni** richieste, ecc. Spesso conviene usare componenti già sul mercato (microprocessori, DSP, memorie, parti standard): **componenti discreti** o ***commercial off-the-shelf*, COTS**. Integrare tutto su un **unico chip** porta però notevoli vantaggi:
- **riduzione delle dimensioni**: si realizzano sistemi difficilmente concepibili con parti standard;
- **riduzione della dissipazione di potenza**: le capacità parassite delle microscopiche interconnessioni su chip sono **estremamente ridotte**, e l'energia per commutare è molto inferiore. Ne seguono **più autonomia** a batteria, **alimentatori più economici**, dissipatori di calore semplificati o eliminati;
- **miglioramento delle prestazioni**: per la riduzione delle capacità parassite di dispositivi e interconnessioni, i segnali commutano **molto più rapidamente**.

La slide chiude con la domanda «Cosa possiamo dire per i costi?», a cui risponde questa pagina.

🧩 Collegamento con le lezioni successive: «capacità parassite ridotte ⇒ commutazioni più veloci e meno energia» è proprio $t_p = 0.69RC$ ([[modello-switch-level]]), e l'energia di commutazione cresce con $C$ ([[capacita-di-carico]]).

### I costi fissi
> 📄 Fonte: [[Lez001-introduzione.pdf#page=27]], [[Lez001-introduzione.pdf#page=28]]

- **Costi di progetto:** personale coinvolto, licenze dei programmi di progettazione assistita al calcolatore (**CAD**, *Computer Aided Design*).
- **Costi di prototipazione:** le **maschere** per fabbricare il circuito integrato. **Nelle tecnologie più avanzate il costo delle maschere è molto elevato**, viste le tolleranze estremamente spinte richieste ([[fabbricazione-cmos]]).

### I costi variabili
> 📄 Fonte: [[Lez001-introduzione.pdf#page=32]]

- I chip del wafer vengono **tagliati** e **incapsulati** in un contenitore (**package**) prima di essere messi in commercio.
- A causa dell'inevitabile presenza di **difetti**, **non tutti i chip di un wafer funzionano**. È quindi indispensabile un **test** su ogni chip, per scartare quelli difettosi.
- Da qui le tre componenti: processo tecnologico, package e test.

![[lez001-intro-p32-wafer-costi-variabili.png]]
*Figura di [[Lez001-introduzione.pdf#page=32]]: wafer di tre diametri diversi sovrapposti, ognuno con la sua griglia di chip.*

![[grafico-costo-per-chip-vs-volume.svg]]
*🧩 Grafico mio di $C_1 = C_F/N + C_V$ con numeri illustrativi per tre tecniche di implementazione: chi ha costi fissi bassi (FPGA) conviene a bassi volumi, chi ha costi variabili bassi (ASIC cell-based) ad alti volumi. È la forma del grafico di [[Lez001-introduzione.pdf#page=62]] ([[tecniche-di-implementazione]]).*

> 🎯 Esame: $C_1 = C_F/N + C_V$ e significato dei termini; da cosa dipendono costi fissi e variabili; ricavare $C_{processo} \approx C_{wafer}(A/A_W)e^{AD}$ e commentare la dipendenza dall'area.

## Perché importa

Il costo guida la scelta della tecnica di implementazione ([[tecniche-di-implementazione]]) e spinge a minimizzare l'area del chip, uno degli obiettivi di floorplanning e piazzamento ([[floorplanning]], [[piazzamento-celle-standard]]).

## Connessioni

- [[resa-di-fabbricazione]]: il fattore $Y_W = e^{-AD}$.
- [[tecniche-di-implementazione]]: FPGA, structured ASIC e ASIC hanno $C_F$ e $C_V$ molto diversi.
- [[fabbricazione-cmos]]: maschere e wafer processing.

## Fonti

- [[introduzione-al-corso]]
- [[Lez001-introduzione.pdf#page=24]] – [[Lez001-introduzione.pdf#page=27]], [[Lez001-introduzione.pdf#page=32]], [[Lez001-introduzione.pdf#page=33]], [[Lez001-introduzione.pdf#page=36]], [[Lez001-introduzione.pdf#page=37]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001-introduzione.pdf_
