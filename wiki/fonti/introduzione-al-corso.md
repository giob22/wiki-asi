---
tipo: fonte
titolo: "Lezione 1: Introduzione al corso"
file_raw: "Lez001-introduzione.pdf"
pagine: "1-63"
data_ingest: 2026-10-02
formato: slide-pdf
argomenti: [organizzazione del corso, esame, sistemi VLSI, applicazioni, chip e wafer, storia del circuito integrato, legge di Moore, nodo tecnologico, COTS, costi fissi e variabili, maschere, sezione CMOS, layout, resa, costo di processo, FPGA, ASIC custom, ASSP, IDM, fabless, fonderie, SoC, IP, co-design, full-custom, cell-based, standard cell, structured ASIC, confronto tecniche]
---

# Lezione 1: Introduzione al corso — Lez001-introduzione.pdf

## Sommario

La lezione presenta il corso e il contesto dei **sistemi VLSI**.

- **Organizzazione** (pp. 1–5): docente **prof. Nicola Petra**; testo di riferimento **Weste–Harris**, *CMOS VLSI Design*, e in alternativa **Rabaey**, *Circuiti integrati digitali*; esame **orale**, comprese le esercitazioni al calcolatore con CAD industriali, da documentare in un elaborato.
- **Sistemi VLSI** (pp. 6–12): cosa sono, applicazioni, il circolo virtuoso fra tecnologia e applicazioni, la scala sistema → circuito integrato → chip → wafer.
- **Storia e legge di Moore** (pp. 13–23): Kilby, primi circuiti bipolari, legge di Moore (1965), nodo tecnologico ridotto di tre ordini di grandezza, vantaggi della riduzione delle dimensioni, Intel 4004 contro i processori attuali.
- **Costi** (pp. 24–37):
  - perché integrare tutto su un chip;
  - $C_1 = C_F/N + C_V$, con costi fissi (progetto e **maschere**) e variabili ($C_{processo} + C_{package} + C_{test}$);
  - come è fatto un circuito CMOS (sezione, prospettiva, layout);
  - costo di processo $C_{wafer}/(n_C Y_W)$ con **resa** $Y_W \approx e^{-AD}$, quindi $C_{processo} \approx C_{wafer}(A/A_W)e^{AD}$.
- **Tecniche di implementazione** (pp. 38–63):
  - **FPGA**: programmabilità, pregi e difetti;
  - **ASIC custom** e ASSP; modello IDM, fabless e fonderie;
  - **SoC e IP** (soft e hard), co-design hardware-software;
  - **full-custom** contro **cell-based** (celle standard);
  - **structured ASIC** (master wafer);
  - confronto finale con il grafico costo/volume e la tabella vantaggi/svantaggi.

## Punti chiave

1. Docente prof. Nicola Petra (DIETI, via Claudio 21, Edificio 2; ricevimento a fine lezione o su Teams, nicola.petra@unina.it) ([[Lez001-introduzione.pdf#page=1]], [[Lez001-introduzione.pdf#page=2]]).
2. Materiale: le slide sul Team del corso; testo consigliato Weste–Harris, *CMOS VLSI Design – A Circuits and Systems Perspective* (Pearson – Addison Wesley); ulteriore testo Rabaey, *Circuiti integrati digitali, l'ottica del progettista*, II ed. (Pearson – Prentice Hall) ([[Lez001-introduzione.pdf#page=3]]).
3. Esame orale sugli argomenti del corso, **incluse le esercitazioni**; date sul sito docente ([[Lez001-introduzione.pdf#page=4]]).
4. Lezioni di teoria + esercitazioni al calcolatore: progetto di un semplice circuito VLSI con CAD industriali (Linux; la simulazione HDL anche in locale su Windows). All'esame un **sintetico elaborato** con simulazioni, layout, descrizioni ([[Lez001-introduzione.pdf#page=5]]).
5. VLSI: un numero sempre crescente di dispositivi su un chip; applicazioni (consumo, IoT, auto, biomedicale) che richiedono ASIC ([[Lez001-introduzione.pdf#page=7]], [[Lez001-introduzione.pdf#page=8]]).
6. Sistema su PCB → circuito integrato nel package → chip → molte copie sul wafer tagliato dal lingotto ([[Lez001-introduzione.pdf#page=10]] – [[Lez001-introduzione.pdf#page=12]]).
7. Legge di Moore (1965): crescita esponenziale del numero di dispositivi, dovuta alla riduzione delle dimensioni; nodo tecnologico = minima distanza fra due linee di interconnessione, ridotto da µm a nm ([[Lez001-introduzione.pdf#page=16]] – [[Lez001-introduzione.pdf#page=20]]).
8. Nodo più piccolo: più dispositivi per chip, $L$ minore, commutazioni più veloci e con meno energia ([[Lez001-introduzione.pdf#page=21]]).
9. Intel 4004 (1971): 2300 MOS, 1 MHz, layout a mano; Core di 10ª generazione: > 5 GHz, 8 core ([[Lez001-introduzione.pdf#page=22]]).
10. Integrare su chip: meno dimensioni, meno potenza (capacità parassite ridotte), più prestazioni ([[Lez001-introduzione.pdf#page=25]]).
11. $C_1 = C_F/N + C_V$; $C_F$ = progetto (personale, licenze CAD) + maschere ([[Lez001-introduzione.pdf#page=26]], [[Lez001-introduzione.pdf#page=27]]).
12. Maschere e layout; sezione CMOS con n-well, diffusioni, gate, fino a 10 livelli di metal ([[Lez001-introduzione.pdf#page=28]] – [[Lez001-introduzione.pdf#page=31]]).
13. $C_V = C_{processo} + C_{package} + C_{test}$; $C_{processo} = C_{wafer}/(n_CY_W)$, $n_C \cong A_W/A$ ([[Lez001-introduzione.pdf#page=32]], [[Lez001-introduzione.pdf#page=33]]).
14. Resa $Y_W \approx e^{-AD}$, con $D$ fra 0.3 e 1.0 cm⁻²; $C_{processo} \approx C_{wafer}(A/A_W)e^{AD}$ ([[Lez001-introduzione.pdf#page=34]] – [[Lez001-introduzione.pdf#page=37]]).
15. Tecniche: FPGA, ASIC strutturati, ASIC custom (cell-based, full-custom), con le tendenze di prestazioni, costi e potenza ([[Lez001-introduzione.pdf#page=39]]).
16. FPGA: programmabile (SRAM, flash, antifusibili); costi fissi bassi; area, velocità e potenza peggiori; per bassi volumi ([[Lez001-introduzione.pdf#page=41]] – [[Lez001-introduzione.pdf#page=43]]).
17. ASIC, ASSP; IDM, fabless, fonderie ([[Lez001-introduzione.pdf#page=45]] – [[Lez001-introduzione.pdf#page=47]]).
18. SoC, IP (soft e hard), co-design HW-SW ([[Lez001-introduzione.pdf#page=48]] – [[Lez001-introduzione.pdf#page=52]]).
19. Full-custom (layout a mano, massime prestazioni, alto tempo di progetto) contro cell-based (celle standard pre-caratterizzate, tecnica prevalente) ([[Lez001-introduzione.pdf#page=54]] – [[Lez001-introduzione.pdf#page=57]]).
20. Structured ASIC: master wafer personalizzati con pochi livelli di metal ([[Lez001-introduzione.pdf#page=59]], [[Lez001-introduzione.pdf#page=60]]).
21. Confronto: FPGA per bassi volumi, ASIC per alti volumi, structured ASIC nel mezzo; conversione da FPGA ad ASIC ([[Lez001-introduzione.pdf#page=61]] – [[Lez001-introduzione.pdf#page=63]]).

## Concetti introdotti

- [[sistemi-vlsi]]
- [[storia-e-legge-di-moore]]
- [[costi-dei-circuiti-integrati]]
- [[resa-di-fabbricazione]]
- [[fabbricazione-cmos]] (pp. 28–31 + spiegazione del processo)
- [[tecniche-di-implementazione]]
- [[system-on-chip-e-ip]]
- [[idm-fabless-e-fonderie]]

Entità: [[fpga]], [[asic-full-custom]], [[celle-standard]], [[structured-asic]], [[intel-4004]].

## Numerazione delle pagine

Il numero stampato sulla slide coincide con la pagina del PDF.

## Figure estratte

24 immagini in `raw/assets/lez001-intro-pN-*.png` (110 dpi): pp. 10, 11, 12, 13, 14, 15, 17, 19, 20, 22, 23, 29, 30, 31, 32, 34, 39, 41, 50, 51, 55, 57, 62, 63. Le altre pagine sono solo testo, oppure separatori o ripetizioni dell'albero di p.39 (pp. 6, 38, 40, 44, 53, 58).

## Grafici generati

`output/grafici/genera_grafici_intro.py`: resa in funzione dell'area, costo di processo in funzione dell'area, costo per chip in funzione del volume (numeri illustrativi). `output/grafici/genera_fabbricazione_cmos.py`: le 8 fasi del processo CMOS in sezione.

## Refusi e incongruenze rilevati

> ⚠️ [[Lez001-introduzione.pdf#page=63]]: fra gli svantaggi degli standard cell ASIC «elevati costi ricorrenti (programmi CAD, maschere)» → sono costi **non** ricorrenti.
> ℹ️ [[Lez001-introduzione.pdf#page=33]]: «provi di difetti» → privi.
> ℹ️ [[Lez001-introduzione.pdf#page=25]]: «La riduzione la dissipazione di potenza» → «La riduzione della».
> ℹ️ [[Lez001-introduzione.pdf#page=7]]: «alla base alla base» (ripetizione).
> ℹ️ [[Lez001-introduzione.pdf#page=62]]: il grafico è il costo **totale** in funzione del volume, non il costo per chip.

## Domande aperte

- Il numero di maschere di un processo reale e il loro costo non sono quantificati.
- Le esercitazioni (CAD industriali) non sono ancora state ingerite: andranno nel wiki quando arrivano i materiali.

## Domande da esame

- Cosa sono i sistemi VLSI; differenza fra sistema elettronico, circuito integrato, chip e wafer.
- Legge di Moore e nodo tecnologico; vantaggi della riduzione delle dimensioni.
- $C_1 = C_F/N + C_V$: cosa sono costi fissi e variabili; ricavare $C_{processo} \approx C_{wafer}(A/A_W)e^{AD}$; resa e dipendenza dall'area.
- Maschere e layout; leggere la sezione di un circuito CMOS.
- Tecniche di implementazione: FPGA, structured ASIC, ASIC cell-based, full-custom; confronto e scelta in base al volume.
- IDM, fabless, fonderie; SoC, IP soft e hard, co-design.

_Aggiornato: 2026-10-02 — ingest iniziale; revisione di copertura totale vs PDF (testo + figure)_
