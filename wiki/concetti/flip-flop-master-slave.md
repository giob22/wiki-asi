---
tipo: concetto
importanza_esame: alta
prerequisiti: ["latch-statico", "parametri-di-timing-flip-flop"]
fonti_pdf: ["Lez006-latch-registri.pdf#page=2", "Lez006-latch-registri.pdf#page=4", "Lez006-latch-registri.pdf#page=12", "Lez006-latch-registri.pdf#page=13", "Lez006-latch-registri.pdf#page=17", "Lez006-latch-registri.pdf#page=18", "Lez006-latch-registri.pdf#page=19", "Lez006-latch-registri.pdf#page=20", "Lez006-latch-registri.pdf#page=21"]
---

# Flip-flop master-slave

## Definizione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=12]] (slide 7)

Un flip-flop si può realizzare con la **cascata di due latch, attivi sui livelli opposti del clock** (configurazione master-slave):
- **master:** trasparente per clk = 0 (il clock gli arriva invertito);
- **slave:** trasparente per clk = 1.

Con clk = 0 il master segue D e lo slave tiene Q. Al **fronte di salita** il master si "chiude" sul valore di D in quell'istante, e lo slave diventa trasparente e lo porta su Q. Q cambia **solo sul fronte di salita**.

![[lez006-latch-p12-master-slave.png]]
*Figura di [[Lez006-latch-registri.pdf#page=12]] (slide 7): master (riquadro rosso, «trasparente per clk = 0», clock invertito) e slave («trasparente per clk = 1»), con uscita intermedia $Q_m$. Nel diagramma: D cambia di continuo, $Q_M$ segue D quando CLK = 0, Q cambia solo ai fronti di salita (frecce rosse).*

![[lez006-latch-p13-master-slave-tg.png]]
*Figura di [[Lez006-latch-registri.pdf#page=13]] (slide 8): lo stesso registro a transistori, con due latch statici a porte di trasmissione ([[latch-statico]]) e $\overline{ck}$ generato da un invertitore. Nel master la porta d'ingresso conduce con ck = 0; nello slave con ck = 1.*

## Formule

> 🧮 Formula chiave ([[Lez006-latch-registri.pdf#page=21]], slide 16), con $t_i$ = ritardo di un invertitore e $t_m$ = ritardo di una porta di trasmissione (ipotesi di [[Lez006-latch-registri.pdf#page=17]]: tutti gli invertitori hanno lo stesso ritardo, tutte le porte di trasmissione pure):
> $$t_s = 3t_i + t_m,\qquad t_q = t_i + t_m,\qquad t_h = 0$$

## Derivazioni

Per tutte e tre si segue il percorso del dato sullo schema di p.13: T1 è la porta d'ingresso del master, T2 quella di retroazione del master, T3 la porta d'ingresso dello slave.

### Setup: $t_s = 3t_i + t_m$
**Fonte:** [[Lez006-latch-registri.pdf#page=18]] (slide 13)
Prima del fronte di salita **il dato deve essere stabile da un certo tempo, in modo da avere lo stesso valore logico ai due capi della porta di trasmissione T2**. Al fronte T1 si apre e T2 si chiude, quindi l'anello del master deve già contenere il valore giusto su entrambi i lati.
Percorso (freccia rossa della slide):
$$
\underbrace{t_i}_{\text{invertitore d'ingresso}} + \underbrace{t_m}_{\text{T1}} + \underbrace{t_i}_{\text{invertitore in avanti (→ QM)}} + \underbrace{t_i}_{\text{invertitore di ritorno}} = 3t_i + t_m
$$

### Clock-to-q: $t_q = t_i + t_m$
**Fonte:** [[Lez006-latch-registri.pdf#page=19]] (slide 14)
Al fronte di salita **il dato deve propagarsi attraverso T3 e l'invertitore per raggiungere Q**. Il valore è già pronto a monte di T3, perché QM e l'invertitore d'ingresso dello slave si sono stabilizzati durante il setup:
$$\underbrace{t_m}_{\text{T3}} + \underbrace{t_i}_{\text{invertitore d'uscita}} = t_i + t_m$$

### Hold: $t_h = 0$
**Fonte:** [[Lez006-latch-registri.pdf#page=20]] (slide 15)
**In corrispondenza del fronte T1 si interdice**, quindi non è necessario che il dato d'ingresso resti al valore precedente dopo il fronte: $t_h = 0$.
Gli appunti aggiungono ([[Lez006-latch-registri.pdf#page=4]]): l'invertitore d'ingresso «fa da guardia per il $t_h$». Introduce un ritardo che permette di dire che $t_h = 0$ e protegge da variazioni o rumori grazie al ritardo nella commutazione.
🧩 Spiegazione mia: $\overline{ck}$ è generato da un invertitore, quindi T1 si spegne del tutto con un piccolo ritardo dopo il fronte. Una variazione di D appena dopo il fronte impiega comunque $t_i$ per attraversare l'invertitore d'ingresso, e arriva a T1 quando è già spento.

![[lez006-latch-p18-ms-setup-percorso.png]]
*Figura di [[Lez006-latch-registri.pdf#page=18]] (slide 13): percorso di setup (freccia rossa) da D attraverso l'invertitore, T1, l'invertitore in avanti e quello di ritorno fino a T2.*

![[lez006-latch-p19-ms-clock-q-percorso.png]]
*Figura di [[Lez006-latch-registri.pdf#page=19]] (slide 14): percorso clock-to-q attraverso T3 e l'invertitore d'uscita fino a Q.*

![[lez006-latch-p20-ms-hold.png]]
*Figura di [[Lez006-latch-registri.pdf#page=20]] (slide 15): T1 evidenziata; al fronte si interdice ⇒ $t_h = 0$.*

## Spiegazione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=21]] (slide 16)

- **Ritardo complessivo** $t_s + t_q = 4t_i + 2t_m$. Non è affatto trascurabile, soprattutto il setup ([[parametri-di-timing-flip-flop]]).
- **$t_q > t_h$** ($t_i + t_m > 0$): condizione favorevole per i registri a scorrimento.

### Dagli appunti
> 📄 Fonte: appunti [[Lez006-latch-registri.pdf#page=2]], [[Lez006-latch-registri.pdf#page=4]]

- **p.2:** «D-latches: flip-flop che campiona sul fronte di salita». **Due stadi: memorizzazione e trasparenza.** Questa configurazione si può usare con **qualunque latch**: è l'«**approccio master-slave**».
- **p.4, «come realizzo il flip-flop»:**
  - schema a porte di trasmissione con l'invertitore d'ingresso che «fa da guardia per il $t_h$»;
  - in verde il percorso «schema su cui calcolare $t_s$», in azzurro quello di $t_q$;
  - nota: «**ritardo capacitivo sul segnale di clock**»: il clock pilota i gate di tutte le porte di trasmissione, quindi è un carico pesante ([[clock-overlap]]);
  - nel diagramma, l'intervallo fra $t_q$ e $t_s$ è il «tempo in cui la logica combinatoria deve stabilizzarsi»;
  - due flip-flop in cascata: «$t_q > t_h$, quindi $t_q$ ha un limite inferiore ⇒ $t_h = 0$ è ottimo».

![[lez006-appunti-p2-master-slave.png]]
*Appunti [[Lez006-latch-registri.pdf#page=2]]: «D-latches» in cascata, il primo con il clock invertito: «flip-flop che campiona sul fronte di salita», «due stadi: memorizzazione, trasparenza», «questa configurazione utilizzabile con ogni latch», «approccio master-slave».*

![[lez006-appunti-p4-ff-percorsi-ts-tq.png]]
*Appunti [[Lez006-latch-registri.pdf#page=4]]: flip-flop a porte di trasmissione con l'invertitore d'ingresso («fa da guardia per il $t_h$»), il percorso di $t_s$ in verde e quello di $t_q$ in azzurro, «ritardo capacitivo sul segnale di clock»; il diagramma con $t_q$, $t_s$ e il «tempo in cui la logica combinatoria deve stabilizzarsi»; due flip-flop D in cascata con «$t_q > t_h$».*

> 🎯 Esame: disegnare il master-slave a porte di trasmissione; ricavare $t_s = 3t_i + t_m$, $t_q = t_i + t_m$, $t_h = 0$ seguendo i percorsi; dire perché $t_s + t_q$ è il ritardo complessivo e perché $t_q > t_h$ è favorevole.

## Perché importa

È il registro di riferimento. I suoi limiti (setup elevato, carico capacitivo sul clock, clock overlap) motivano le architetture avanzate ([[latch-sram]], [[latch-sris]], [[registro-sense-amplifier]], [[latch-impulsati]]).

## Connessioni

- [[latch-statico]]: i due latch che lo compongono.
- [[parametri-di-timing-flip-flop]]: definizioni di $t_s$, $t_h$, $t_q$.
- [[clock-overlap]]: problema dovuto a ck e $\overline{ck}$.
- [[reset-sincrono-e-asincrono]]: modifiche per il reset.

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=2]], [[Lez006-latch-registri.pdf#page=4]] (appunti); [[Lez006-latch-registri.pdf#page=12]], [[Lez006-latch-registri.pdf#page=13]], [[Lez006-latch-registri.pdf#page=17]] – [[Lez006-latch-registri.pdf#page=21]] (slide 7–8, 12–16)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
