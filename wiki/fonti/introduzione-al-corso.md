---
tipo: fonte
titolo: "Lezione 1: Introduzione al corso"
file_raw: "Lez001-introduzione.pdf"
pagine: "1-63"
data_ingest: 2026-10-02
formato: slide-pdf
argomenti: [organizzazione del corso, sistemi VLSI, legge di Moore, nodo tecnologico, costi, resa, FPGA, ASIC, IDM e fabless, SoC e IP, full-custom, cell-based, structured ASIC]
---

# Lezione 1: Introduzione al corso — [[Lez001-introduzione.pdf]]

## Sommario

La lezione presenta il corso e il contesto dei sistemi VLSI:
- che cosa sono e come si è arrivati a miliardi di transistori (legge di Moore);
- quanto costa un chip, e perché il costo dipende dal volume e dall'area;
- le tecniche per realizzare un sistema digitale (FPGA, structured ASIC, ASIC cell-based e full-custom) e come scegliere fra loro.

## Organizzazione del corso

> 📄 Fonte: [[Lez001-introduzione.pdf#page=1]] – [[Lez001-introduzione.pdf#page=5]]

- **Docente:** prof. Nicola Petra (DIETI, via Claudio 21, Ed. 2). Ricevimento a fine lezione o su Teams su appuntamento; nicola.petra@unina.it.
- **Materiale:** le slide sul Team del corso. Testo consigliato: Weste–Harris, *CMOS VLSI Design – A Circuits and Systems Perspective*. Testo ulteriore: Rabaey, *Circuiti integrati digitali, l'ottica del progettista*.
- **Esame:** orale, sugli argomenti del corso **incluse le esercitazioni**. Date sul sito del docente.
- **Esercitazioni al calcolatore:** progetto di un semplice circuito VLSI con CAD industriali, in Linux. La simulazione HDL si può fare anche su Windows. All'esame si porta un **sintetico elaborato** con simulazioni, layout e descrizioni.

## Punti chiave

1. VLSI: sempre più dispositivi sullo stesso chip; molte applicazioni richiedono ASIC (pp. 7–12).
2. Legge di Moore e nodo tecnologico; vantaggi della riduzione delle dimensioni (pp. 13–23).
3. $C_1 = C_F/N + C_V$; costi fissi (progetto, maschere) e variabili (processo, package, test) (pp. 24–37).
4. Resa $Y_W \approx e^{-AD}$; il costo di processo cresce con l'area del chip (pp. 33–37).
5. Tecniche di implementazione e scelta in base al volume (pp. 38–63).

## Concetti introdotti

[[sistemi-vlsi]] · [[storia-e-legge-di-moore]] · [[costi-dei-circuiti-integrati]] · [[resa-di-fabbricazione]] · [[fabbricazione-cmos]] · [[tecniche-di-implementazione]] · [[idm-fabless-e-fonderie]] · [[system-on-chip-e-ip]] · entità: [[fpga]], [[asic-full-custom]], [[celle-standard]], [[structured-asic]], [[intel-4004]]

## Note

- Il numero stampato sulle slide coincide con la pagina del PDF.
- Refusi:
  - p.63: fra gli svantaggi degli standard cell ASIC, «elevati costi ricorrenti (programmi CAD, maschere)». Sono costi **non** ricorrenti;
  - p.33: «provi di difetti» → privi.

## Domande da esame

- Cosa sono i sistemi VLSI; legge di Moore e nodo tecnologico.
- $C_1 = C_F/N + C_V$; costo di processo e resa in funzione dell'area.
- Confronto fra FPGA, structured ASIC, ASIC cell-based e full-custom; scelta in base al volume.
- IDM, fabless, fonderie; SoC, IP soft e hard, co-design.

_Aggiornato: 2026-10-10 — riscritta in forma compatta, senza derivazioni_
