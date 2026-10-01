---
tipo: concetto
importanza_esame: alta
prerequisiti: []
fonti_pdf: ["Lez006-latch-registri.pdf#page=2", "Lez006-latch-registri.pdf#page=7", "Lez006-latch-registri.pdf#page=8", "Lez006-latch-registri.pdf#page=9", "Lez006-latch-registri.pdf#page=10"]
---

# Latch e flip-flop (registri)

> Numerazione: nel PDF le pp. 2–6 sono appunti a mano; da p.7 in poi pagina PDF = numero di slide + 5.

## Definizione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=7]] (slide 2), [[Lez006-latch-registri.pdf#page=9]] (slide 4)

**D-latch.** Ha due ingressi, il dato **D** e il clock **ck**, e un'uscita **Q**. **Il latch è sensibile al livello del clock.**
- **Fase di trasparenza** (clock attivo, per esempio ck = 1): il valore di D viene riportato su Q, cioè l'uscita segue l'ingresso.
- **Fase di memorizzazione** (ck = 0): D non modifica Q, e il sistema memorizza l'ultimo valore di D acquisito in trasparenza.
- Si possono realizzare latch **trasparenti sul livello alto** del clock e latch **trasparenti sul livello basso**.

**Flip-flop (o registro).** Si usa per **realizzare sistemi sequenziali**. Ha anch'esso ingressi D, ck e uscita Q, ma **è sensibile al fronte di commutazione del clock**: il dato viene memorizzato **in corrispondenza del fronte di salita** (o di discesa). **Un flip-flop non è mai trasparente.**

| | D-latch | Flip-flop |
|---|---|---|
| Sensibile a | **livello** del clock | **fronte** del clock |
| Simbolo del clock | quadratino | triangolo (`>`) |
| Trasparente? | sì, per metà periodo | mai |

![[lez006-latch-p7-d-latch.png]]
*Figura di [[Lez006-latch-registri.pdf#page=7]] (slide 2): simbolo del D-latch (D, Q, ingresso ck con un quadratino) e il testo sulle fasi di trasparenza (rosso) e memorizzazione (blu).*

![[lez006-latch-p8-d-latch-timing.png]]
*Figura di [[Lez006-latch-registri.pdf#page=8]] (slide 3): latch trasparente sul livello alto. Con ck = 1 Q copia D, compresi gli impulsi stretti; con ck = 0 Q resta fermo («memoria»). Prima del primo livello alto Q è indefinito (tratteggio).*

![[lez006-latch-p9-flip-flop.png]]
*Figura di [[Lez006-latch-registri.pdf#page=9]] (slide 4): simbolo del flip-flop (clock con il triangolo) e il confronto latch/flip-flop.*

![[lez006-latch-p10-flip-flop-timing.png]]
*Figura di [[Lez006-latch-registri.pdf#page=10]] (slide 5): flip-flop attivo sul fronte di salita. Q cambia solo sulle frecce (fronti di salita) e assume il valore di D in quell'istante; gli impulsi di D fra due fronti vengono ignorati.*

## Spiegazione

### Dagli appunti: perché servono i registri
> 📄 Fonte: appunti [[Lez006-latch-registri.pdf#page=2]]

- «Siamo interessati a capire come si realizzano i flip-flop.» L'idea è fare in modo che **Q segua DATA quando il clock assume un certo valore** e che **Q mantenga l'ultimo valore assunto**.
- Schema **REG 1 → COMB → REG 2**, con lo stesso clock sui due registri. L'uscita del registro è **indipendente dagli ingressi tranne nell'istante di campionamento**, che è determinato dal clock. In mezzo, la logica combinatoria ha a disposizione il tempo fra due fronti ([[parametri-di-timing-flip-flop]]).
- «Il flip-flop è un circuito **edge-triggered**», con un diagramma CK/D/Q dove Q cambia solo sui fronti di salita.
- «**Da non confondere con il latch**»: il D-latch segue D durante l'intervallo in cui CK = 1.

![[lez006-appunti-p2-obiettivo-reg-comb.png]]
*Appunti [[Lez006-latch-registri.pdf#page=2]]: blocco flip-flop (DATA, CK, Q, $\overline Q$), l'idea «Q segue DATA quando il clock assume un certo valore e mantiene l'ultimo valore», e lo schema REG 1 – COMB – REG 2 con il clock comune («indipendente dagli ingressi tranne nell'istante di campionamento → determinato dal clock»).*

![[lez006-appunti-p2-ff-vs-latch.png]]
*Appunti [[Lez006-latch-registri.pdf#page=2]]: «flip-flop è un circuito edge-trigger» con diagramma CK, D, Q (cerchietti sui fronti di salita); a destra «da non confondere con il latch: D LATCH segue il segnale D durante l'intervallo in cui CK = 1».*

🧩 **Perché nei sistemi sincroni si usano i flip-flop.** Con un latch trasparente, durante la fase attiva un dato potrebbe attraversare il registro e la logica a valle e arrivare al registro successivo nello stesso periodo. Il flip-flop "fotografa" D in un istante solo: ogni stadio avanza esattamente di un passo per fronte.

> 🎯 Esame: differenza fra latch (livello) e flip-flop (fronte); fasi di trasparenza e memorizzazione; diagrammi temporali.

## Perché importa

Tutti i sistemi sequenziali sincroni sono fatti di registri e logica combinatoria. Il ritardo dei registri si somma a quello della logica ([[parametri-di-timing-flip-flop]]).

## Connessioni

- [[latch-statico]]: come si costruisce un latch in CMOS.
- [[flip-flop-master-slave]]: un flip-flop fatto con due latch.
- [[parametri-di-timing-flip-flop]]: setup, hold, clock-to-q.
- [[ritardo-su-un-cammino]]: la logica fra due registri (Lez005).

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=2]] (appunti), [[Lez006-latch-registri.pdf#page=7]] – [[Lez006-latch-registri.pdf#page=10]] (slide 2–5)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
