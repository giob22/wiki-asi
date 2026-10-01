---
tipo: concetto
importanza_esame: media
prerequisiti: ["parametri-di-timing-flip-flop", "latch-sram"]
fonti_pdf: ["Lez006-latch-registri.pdf#page=6", "Lez006-latch-registri.pdf#page=39", "Lez006-latch-registri.pdf#page=40", "Lez006-latch-registri.pdf#page=41", "Lez006-latch-registri.pdf#page=42"]
---

# Registro di tipo sense-amplifier (SA)

## Definizione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=39]] (slide 34)

Il registro sense-amplifier è formato da **due stadi in cascata**:
1. il **primo stadio è il sense-amplifier**: due PMOS di precarica comandati da CK, una coppia di invertitori incrociati, i due NMOS d'ingresso D e $\overline D$ e un NMOS di "coda" comandato da CK. Le uscite sono $\overline S$ e $\overline R$;
2. il **secondo stadio è un latch SR a porte NAND**, che riceve $\overline S$ e $\overline R$ e produce Q e $\overline Q$.

![[lez006-latch-p39-sense-amplifier.png]]
*Figura di [[Lez006-latch-registri.pdf#page=39]] (slide 34): a sinistra il sense-amplifier (PMOS CK di precarica, coppia incrociata, NMOS D e $\overline D$, NMOS CK verso massa, un NMOS con gate a $V_{dd}$ fra i due rami), uscite $\overline S$ e $\overline R$; a destra il latch SR con due NAND incrociate.*

## Spiegazione

### Precarica: clk = 0
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=40]] (slide 35)

- **I due PMOS del sense-amplifier sono in conduzione e portano a 1 i due segnali $\overline S$ e $\overline R$.**
- Con $\overline S = \overline R = 1$, **il latch SR a porte NAND è in fase di memorizzazione**.

### Valutazione: clk 0 → 1
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=41]] (slide 36)

- Il sense-amplifier ha inizialmente entrambe le uscite $\overline S$ e $\overline R$ a 1.
- **Se D = 1, $\overline S$ si porta a 0 mentre $\overline R$ resta a 1** (valutazione): $\overline S$ si scarica attraverso l'NMOS D e l'NMOS di CK (percorso verde).
- **L'NMOS pilotato da $\overline S$ si spegne, e ogni successiva commutazione di D non altera lo stato del sense-amplifier** (croce blu sulla slide).
- Il latch SR riceve $\overline S = 0$, quindi Q = 1.

🧩 La reazione positiva della coppia incrociata "decide" in fretta da che parte cadere e poi si blocca. Per questo il dato conta solo attorno al fronte: il circuito è edge-triggered pur avendo un solo stadio di campionamento.

![[lez006-latch-p40-sa-precarica.png]]
*Figura di [[Lez006-latch-registri.pdf#page=40]] (slide 35): clk = 0, PMOS di precarica evidenziati, NMOS di CK spento (grigio): $\overline S$ e $\overline R$ a 1, latch SR in memorizzazione.*

![[lez006-latch-p41-sa-valutazione.png]]
*Figura di [[Lez006-latch-registri.pdf#page=41]] (slide 36): clk 0 → 1 con D = 1; percorso verde da $\overline S$ attraverso l'NMOS D e l'NMOS CK verso massa; l'NMOS pilotato da $\overline S$ è barrato (spento).*

### Proprietà
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=42]] (slide 37)

- **Non segue l'architettura a due latch in cascata, ma è comunque edge-triggered.**
- **Circuito molto veloce: il tempo di setup è molto piccolo.**
- **Il ritardo clock-to-q può essere migliorato** sostituendo al latch fatto con le due NAND un circuito più efficace.

### Dagli appunti: «strong arm»
> 📄 Fonte: appunti [[Lez006-latch-registri.pdf#page=6]]

La pagina titola «Altre 2: **strong arm**» e contiene una foto della lavagna con gli schemi del SRIS e di un circuito con uscite S e R.
> 📚 Fonte esterna: in letteratura il registro sense-amplifier di questo tipo è noto come *StrongARM latch* (dal processore StrongARM in cui fu usato). La slide non usa questo nome.

![[lez006-appunti-p6-strong-arm-lavagna.png]]
*Appunti [[Lez006-latch-registri.pdf#page=6]]: «Altre 2 — STRONG ARM» e la foto della lavagna (a sinistra «SRIS», con S e R annotati in blu; a destra un altro schema a transistori).*

> 🎯 Esame: struttura a due stadi (sense-amplifier + latch SR NAND); fasi di precarica e valutazione; perché è edge-triggered e ha setup piccolo.

## Connessioni

- [[parametri-di-timing-flip-flop]]: setup molto piccolo.
- [[latch-sram]]: anche qui un bistabile forzato da NMOS d'ingresso.
- [[flip-flop-master-slave]]: confronto con l'architettura a due latch.

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=6]] (appunti), [[Lez006-latch-registri.pdf#page=39]] – [[Lez006-latch-registri.pdf#page=42]] (slide 34–37)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
