---
tipo: concetto
importanza_esame: alta
prerequisiti: ["latch-e-flip-flop"]
fonti_pdf: ["Lez006-latch-registri.pdf#page=3", "Lez006-latch-registri.pdf#page=4", "Lez006-latch-registri.pdf#page=14", "Lez006-latch-registri.pdf#page=15", "Lez006-latch-registri.pdf#page=16", "Lez006-latch-registri.pdf#page=21"]
---

# Parametri di timing di un flip-flop: $t_s$, $t_h$, $t_q$

## Definizione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=14]] – [[Lez006-latch-registri.pdf#page=16]] (slide 9–11)

Un flip-flop **ideale** memorizza **istantaneamente** il dato presente su D in corrispondenza del fronte attivo del clock. Nella pratica servono tre parametri:
- **tempo di setup $t_s$:** perché il dato sia memorizzato correttamente, **D deve essere stabile con un certo anticipo prima del fronte del clock**. $t_s$ è il tempo minimo richiesto;
- **tempo di hold $t_h$:** D **deve restare stabile anche per un certo intervallo dopo il fronte del clock**. $t_h$ è il tempo minimo necessario;
- **ritardo clock-to-q $t_q$:** **il dato in uscita non cambia immediatamente** in corrispondenza del fronte, ma solo dopo un ritardo $t_q$.

**Ricapitolando, si usano tre parametri per caratterizzare un flip-flop: tempo di setup, tempo di hold, ritardo clock-to-q.**

![[lez006-latch-p14-setup.png]]
*Figura di [[Lez006-latch-registri.pdf#page=14]] (slide 9): CLK con il fronte di salita (freccia rossa); D deve essere «DATA STABLE» per $t_s$ prima del fronte; Q diventa «DATA STABLE» dopo il fronte.*

![[lez006-latch-p15-hold.png]]
*Figura di [[Lez006-latch-registri.pdf#page=15]] (slide 10): stessa figura con $t_h$, l'intervallo dopo il fronte in cui D deve restare stabile.*

![[lez006-latch-p16-clock-to-q.png]]
*Figura di [[Lez006-latch-registri.pdf#page=16]] (slide 11): $t_s$, $t_h$ e $t_q$ insieme; $t_q$ va dal fronte del clock al momento in cui Q è stabile.*

![[grafico-timing-setup-hold.svg]]
*🧩 Diagramma mio, versione più precisa delle figure di pp. 14–16. Fronti di durata finita e tutti i tempi misurati al 50 % di $V_{DD}$, come per il ritardo di propagazione ([[ritardo-di-propagazione]]). La finestra $[t_{fronte} - t_s,\ t_{fronte} + t_h]$ è evidenziata su tutte le tracce (azzurro: setup; arancio: hold). Valori illustrativi: $t_s = 3t_i + t_m = 38$ ps e $t_q = t_i + t_m = 18$ ps con $t_i$ = 10 ps, $t_m$ = 8 ps; $t_h$ = 12 ps disegnato apposta diverso da zero per renderlo visibile (nel master-slave delle slide $t_h = 0$). Sopra il caso corretto, sotto una violazione del setup: D cambia 14 ps prima del fronte e Q resta metastabile per un tempo non prevedibile, poi va a 1 o a 0 ([[bistabile-e-metastabilita]]). Script: `output/grafici/genera_timing_ff.py`.*

## Formule

> 🧮 Formula chiave ([[Lez006-latch-registri.pdf#page=21]], slide 16): il **ritardo complessivo** del flip-flop è
> $$t_{FF} = t_s + t_q$$
> ed è **tutt'altro che trascurabile**, in particolare il tempo di setup.

🧩 Vincolo per due registri con logica combinatoria in mezzo (appunti p.4: «tempo in cui la logica combinatoria deve stabilizzarsi»):
$$T_{clk} \ \ge\ t_q + t_{logica} + t_s$$
Il dato parte dal registro 1 dopo $t_q$, attraversa la logica e deve arrivare al registro 2 almeno $t_s$ prima del fronte successivo.

> 🧮 Condizione favorevole ([[Lez006-latch-registri.pdf#page=21]]): **$t_q > t_h$**. Permette di realizzare **registri a scorrimento senza particolari difficoltà**.

| Simbolo | Significato | Tipo |
|---|---|---|
| $t_s$ | setup: stabilità di D **prima** del fronte | vincolo di funzionamento corretto |
| $t_h$ | hold: stabilità di D **dopo** il fronte | vincolo di funzionamento corretto |
| $t_q$ | clock-to-q: ritardo fronte → Q | prestazione (ritardo osservabile) |

## Derivazioni

### Perché $t_q > t_h$ rende facile il registro a scorrimento
**Fonte:** [[Lez006-latch-registri.pdf#page=21]] (affermato, «come vedremo più avanti»); appunti [[Lez006-latch-registri.pdf#page=4]] (due D in cascata: «$t_q > t_h$, quindi $t_q$ ha un limite inferiore ⇒ $t_h = 0$ è ottimo»)
> 🧩 Passaggi espliciti

In un registro a scorrimento l'uscita del flip-flop 1 va direttamente nel D del flip-flop 2 (senza logica), con lo stesso clock.
1. Al fronte, FF2 deve catturare il **vecchio** valore di Q1. Quindi Q1 deve restare stabile per almeno $t_{h,2}$ dopo il fronte.
2. Q1 cambia solo dopo $t_{q,1}$ dal fronte.
3. Se $t_{q,1} > t_{h,2}$, il nuovo valore arriva a FF2 dopo la fine della sua finestra di hold, e FF2 cattura correttamente il vecchio valore.

Con $t_h = 0$ la condizione vale per qualunque $t_q > 0$: per questo gli appunti concludono che **$t_h = 0$ è la situazione ottima**.

## Spiegazione

### Dagli appunti: le «3 metriche»
> 📄 Fonte: appunti [[Lez006-latch-registri.pdf#page=3]]

- **$t_{setup}$ e $t_{hold}$** sono «termini che caratterizzano il funzionamento corretto». Se non si rispettano, si va in **metastabilità** ([[bistabile-e-metastabilita]]).
- **$t_q$ (o $t_{cq}$)** è il ritardo rispetto all'evento di clock con cui diventa osservabile la variazione dell'uscita: «è un termine di prestazioni».

![[lez006-appunti-p3-metriche-timing.png]]
*Appunti [[Lez006-latch-registri.pdf#page=3]]: «3 metriche»: $t_{setup}$, $t_{hold}$ («termini che caratterizzano il funzionamento corretto»), $t_q$/$t_{cq}$ («ritardo rispetto all'evento di clock, è osservabile la variazione dell'uscita → è un termine di prestazioni»). Nel diagramma CK/D/Q sono segnati $t_s$ e $t_h$ attorno a un fronte: «se non rispettate si va in metastabilità».*

![[grafico-budget-registri.svg]]
*🧩 Schema mio del vincolo $T_{clk} \ge t_q + t_{logica} + t_s$: dopo il fronte il registro 1 impiega $t_q$, la logica deve stabilizzarsi, e il dato deve essere pronto $t_s$ prima del fronte successivo (appunti [[Lez006-latch-registri.pdf#page=4]]).*

Per il flip-flop master-slave i valori stimati sono $t_s = 3t_i + t_m$, $t_q = t_i + t_m$ e $t_h = 0$ ([[flip-flop-master-slave]]).

> 🎯 Esame: definire $t_s$, $t_h$, $t_q$ con il diagramma temporale; ritardo complessivo $t_s + t_q$; perché $t_q > t_h$ è favorevole.

## Perché importa

Con la Lez005 si calcola il ritardo della logica ($t_{logica}$). Questi tre parametri chiudono il conto del periodo di clock minimo.

## Connessioni

- [[flip-flop-master-slave]]: stima di $t_s$, $t_q$, $t_h$ contando i ritardi.
- [[bistabile-e-metastabilita]]: conseguenza della violazione di $t_s$/$t_h$.
- [[ritardo-su-un-cammino]]: $t_{logica}$ fra due registri.
- [[latch-impulsati]], [[registro-sense-amplifier]]: architetture con $t_s$ più piccolo.
- [[floorplanning]]: la distribuzione del clock si decide nel floorplan ([[Lez002-TecnicheDiProgetto.pdf#page=30]]).

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=3]], [[Lez006-latch-registri.pdf#page=4]] (appunti); [[Lez006-latch-registri.pdf#page=14]], [[Lez006-latch-registri.pdf#page=15]], [[Lez006-latch-registri.pdf#page=16]], [[Lez006-latch-registri.pdf#page=21]] (slide 9–11, 16)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
_Aggiornato: 2026-10-02 — collegamenti alle Lez001/Lez002_
