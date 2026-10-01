---
tipo: fonte
titolo: "Latch e Registri"
file_raw: "Lez006-latch-registri.pdf"
pagine: "1-44"
data_ingest: 2026-10-01
formato: slide-pdf
argomenti: [D-latch, flip-flop, latch statico, latch dinamico, bistabile, metastabilità, master-slave, setup, hold, clock-to-q, reset sincrono, reset asincrono, clock gating, enable, clock overlap, latch SRAM, TSPC, SRIS, logica embedded, sense-amplifier, latch impulsati]
---

# Latch e Registri — Lez006-latch-registri.pdf

> **Struttura del PDF:** p.1 slide del titolo; **pp.2–6 appunti a mano** inseriti nel PDF (GoodNotes); pp.7–44 slide 2–39, quindi **pagina PDF = numero di slide + 5**. Annotazioni a mano anche sulle slide di p.22, p.23 e p.44.

## Sommario

La lezione spiega come si realizzano gli elementi di memoria dei sistemi sincroni.

- **Latch e flip-flop.** Il **D-latch** è sensibile al livello del clock (trasparenza e memorizzazione); il **flip-flop** è sensibile al fronte e non è mai trasparente.
- **Latch statico.** Un **bistabile** (due invertitori in anello, con due stati stabili e uno metastabile, analizzato negli appunti) la cui retroazione si apre e si chiude con porte di trasmissione. Gli appunti lo confrontano con il **latch dinamico** a porta di trasmissione (NMOS + PMOS in parallelo, intitolato «porta NMOS»), simile alla DRAM, con nodo flottante soggetto a leakage.
- **Master-slave.** Due latch trasparenti su livelli opposti formano il **flip-flop master-slave**.
- **Timing.** Si definiscono **setup, hold e clock-to-q** e se ne stimano i valori contando i ritardi: $t_s = 3t_i + t_m$, $t_q = t_i + t_m$, $t_h = 0$. Il ritardo complessivo è $t_s + t_q$, e $t_q > t_h$ è favorevole per i registri a scorrimento.
- **Funzioni aggiuntive.**
  - **Reset sincrono**: mux esterno. **Reset asincrono**: NOR negli anelli.
  - **Caricamento condizionale**: il clock gating è rischioso; il mux è robusto.
  - **Clock overlap** fra ck e $\overline{ck}$.
- **Limiti e architetture avanzate.** I limiti dei registri a porte di trasmissione (setup elevato, carico sul clock, overlap) portano a:
  - **latch SRAM**, a rapporto, con le varianti single-transistor-clocked e duale;
  - **registro SRAM-based TSPC**, senza clock negato;
  - **latch SRIS**, insensibile al rapporto perché toglie l'alimentazione al lato che si scrive;
  - **logica embedded**;
  - **registro sense-amplifier**, edge-triggered e con setup piccolo (lo «strong arm» degli appunti);
  - **latch impulsati**, con una finestra di trasparenza di tre invertitori.

## Punti chiave

1. D-latch sensibile al livello: trasparenza (Q segue D) e memorizzazione; latch trasparenti su livello alto o basso ([[Lez006-latch-registri.pdf#page=7]], [[Lez006-latch-registri.pdf#page=8]]).
2. Flip-flop sensibile al fronte, mai trasparente ([[Lez006-latch-registri.pdf#page=9]], [[Lez006-latch-registri.pdf#page=10]]).
3. Latch statico: due configurazioni, fase trasparente (retroazione aperta) e hold (ingresso aperto) ([[Lez006-latch-registri.pdf#page=11]]).
4. Master-slave: master trasparente per clk = 0, slave per clk = 1 ([[Lez006-latch-registri.pdf#page=12]], [[Lez006-latch-registri.pdf#page=13]]).
5. $t_s$ (stabilità prima del fronte), $t_h$ (dopo il fronte), $t_q$ (fronte → Q) ([[Lez006-latch-registri.pdf#page=14]] – [[Lez006-latch-registri.pdf#page=16]]).
6. Master-slave: $t_s = 3t_i + t_m$, $t_q = t_i + t_m$, $t_h = 0$; ritardo complessivo $t_s + t_q$; $t_q > t_h$ favorevole ([[Lez006-latch-registri.pdf#page=17]] – [[Lez006-latch-registri.pdf#page=21]]).
7. Reset sincrono con un mux; reset asincrono con modifiche interne (spezzare i loop, NOR) ([[Lez006-latch-registri.pdf#page=22]] – [[Lez006-latch-registri.pdf#page=24]]).
8. Enable: il clock gating richiede attenzione (fronti spuri, clock skew; utile per la potenza); la soluzione robusta è il mux ([[Lez006-latch-registri.pdf#page=25]], [[Lez006-latch-registri.pdf#page=26]]).
9. Clock overlap 1-1 (tutti gli NMOS) e 0-0 (tutti i PMOS) delle porte di trasmissione ([[Lez006-latch-registri.pdf#page=27]]).
10. Limiti dei registri a porte di trasmissione; architetture alternative ([[Lez006-latch-registri.pdf#page=28]]).
11. Latch SRAM: forzamento con NMOS D–clk; dimensionamento a rapporto (PMOS deboli) ([[Lez006-latch-registri.pdf#page=29]], [[Lez006-latch-registri.pdf#page=30]]).
12. Single-transistor-clocked (rischio di metastabilità durante l'overlap D/$\overline D$); duale (PMOS con W/L elevati) ([[Lez006-latch-registri.pdf#page=31]], [[Lez006-latch-registri.pdf#page=32]]).
13. Registro SRAM-based: TSPC, senza inversione del clock ([[Lez006-latch-registri.pdf#page=33]]).
14. SRIS: rete in serie all'alimentazione; niente rapporto; registro SRIS master-slave con un latch duale ([[Lez006-latch-registri.pdf#page=34]] – [[Lez006-latch-registri.pdf#page=37]]).
15. Logica embedded: latch + AND/NAND ([[Lez006-latch-registri.pdf#page=38]]).
16. Sense-amplifier + latch SR NAND: precarica, valutazione; edge-triggered, setup molto piccolo ([[Lez006-latch-registri.pdf#page=39]] – [[Lez006-latch-registri.pdf#page=42]]).
17. Latch impulsati: un solo latch con impulso di clock; finestra di tre invertitori ([[Lez006-latch-registri.pdf#page=43]], [[Lez006-latch-registri.pdf#page=44]]).

## Concetti introdotti

- [[latch-e-flip-flop]]
- [[bistabile-e-metastabilita]]
- [[latch-statico]]
- [[parametri-di-timing-flip-flop]]
- [[flip-flop-master-slave]]
- [[reset-sincrono-e-asincrono]]
- [[caricamento-condizionale]]
- [[clock-overlap]]
- [[latch-sram]]
- [[latch-sris]]
- [[registro-sense-amplifier]]
- [[latch-impulsati]]

## Appunti a mano (pp. 2–6) e annotazioni

| Pagina | Contenuto | Pagina wiki |
|---|---|---|
| p.2 | obiettivo, REG–COMB–REG, flip-flop edge-triggered vs D-latch, approccio master-slave | [[latch-e-flip-flop]], [[flip-flop-master-slave]] |
| p.3 | 3 metriche ($t_s$, $t_h$, $t_q$), metastabilità; latch dinamico (NMOS, DRAM, leakage); bistabile e analisi grafica; latch a porte di trasmissione | [[parametri-di-timing-flip-flop]], [[latch-statico]], [[bistabile-e-metastabilita]] |
| p.4 | flip-flop a porte di trasmissione: percorsi di $t_s$ e $t_q$, invertitore d'ingresso «guardia» per $t_h$, carico sul clock, tempo per la logica, $t_q > t_h$, overlap, TSPC | [[flip-flop-master-slave]], [[parametri-di-timing-flip-flop]], [[clock-overlap]] |
| p.5 | latch SRAM a rapporto e duale, SRIS | [[latch-sram]], [[latch-sris]] |
| p.6 | «strong arm» con foto della lavagna | [[registro-sense-amplifier]] |
| p.22, 23 (slide 17–18) | «non devo cambiare l'architettura interna», «il comportamento deve dipendere da S, R», «non posso ottenere l'asincronia esternamente» | [[reset-sincrono-e-asincrono]] |
| p.44 (slide 39) | «impulsatore», «i ritardi dovuti al flip-flop diventano irrilevanti» | [[latch-impulsati]] |

## Figure estratte

45 immagini in `raw/assets/`:
- **33 slide** (`lez006-latch-pN-*.png`, 110 dpi): pp. 7–16, 18–20, 22–27, 29–36, 38–41, 43, 44. Non estratte le pp. 17, 21, 28, 37 e 42, che contengono solo testo (trascritto).
- **12 ritagli degli appunti** (`lez006-appunti-pN-*.png`, 150 dpi) dalle pp. 2–6.

## Grafici generati

`output/grafici/genera_grafici_latch.py`:
- `grafico-bistabile-vtc.svg`: caratteristica del bistabile con i 3 punti di equilibrio;
- `grafico-budget-registri.svg`: $t_q + t_{logica} + t_s \le T_{clk}$.

## Refusi e incongruenze rilevati

> ℹ️ [[Lez006-latch-registri.pdf#page=32]] (slide 27): «se D = 1 si ha Q = 1; Q = 0» → il secondo è $\overline Q = 0$.
> ℹ️ [[Lez006-latch-registri.pdf#page=43]] (slide 38): «I questa configurazione» → «In questa».
> ℹ️ Appunti p.4: «true single **face** flip-flop» → *single-phase* (TSPC, [[Lez006-latch-registri.pdf#page=33]]).
> ℹ️ Appunti p.3: «$t_{cq}$» è lo stesso $t_q$ delle slide; «I) porta NMOS» è disegnata come porta di trasmissione (NMOS + PMOS in parallelo).

## Domande aperte

- Su quale fronte campiona il registro SRAM-based TSPC? Dallo schema (master trasparente per clk = 1) sembra il fronte di discesa; la slide non lo dice.
- La nota «il comportamento deve dipendere da S, R» (p.23) non è spiegata: probabilmente un registro con ingressi Set/Reset asincroni.
- Il clock skew e il suo effetto sui sistemi sequenziali sono annunciati «più avanti» (p.25).
- Come si stimano $t_s$ e $t_q$ per le architetture avanzate (SRAM, SRIS, SA)? Le slide le descrivono solo qualitativamente.

## Domande da esame

- Differenza fra latch e flip-flop; diagrammi temporali.
- Latch statico a porte di trasmissione; latch dinamico e i suoi limiti.
- Bistabile: stati stabili e metastabile, analisi grafica.
- Flip-flop master-slave: funzionamento; ricavare $t_s$, $t_q$, $t_h$.
- Definire $t_s$, $t_h$, $t_q$; ritardo complessivo; perché $t_q > t_h$ è favorevole.
- Reset sincrono e asincrono; caricamento condizionale.
- Clock overlap e limiti dei registri a porte di trasmissione.
- Latch SRAM (rapporto), varianti, TSPC; latch SRIS; logica embedded.
- Registro sense-amplifier; latch impulsati.

_Aggiornato: 2026-10-01 — ingest iniziale; revisione di copertura totale vs PDF (testo + figure + appunti a mano)_
_Aggiornato: 2026-10-01 — latch dinamico: porta di trasmissione, non singolo NMOS_
