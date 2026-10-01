---
tipo: concetto
importanza_esame: alta
prerequisiti: ["latch-sram"]
fonti_pdf: ["Lez006-latch-registri.pdf#page=5", "Lez006-latch-registri.pdf#page=34", "Lez006-latch-registri.pdf#page=35", "Lez006-latch-registri.pdf#page=36", "Lez006-latch-registri.pdf#page=37"]
---

# Latch SRAM Ratio Insensitive (SRIS)

## Definizione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=34]] (slide 29)

Il **latch SRIS** è un **latch SRAM con l'aggiunta di una rete in serie all'alimentazione**:
- un PMOS comandato da **D** alimenta un invertitore del bistabile;
- un PMOS comandato da **$\overline D$** alimenta l'altro;
- un PMOS comandato da **clk** collega i due nodi di alimentazione.

Sotto restano le reti di forzamento NMOS del latch SRAM (D–clk e $\overline D$–clk).

L'idea, negli appunti ([[Lez006-latch-registri.pdf#page=5]]): «si basa sullo **staccare l'alimentazione**, attraverso una rete, a quella delle due reti che va scritta». Così non c'è conflitto e il latch **non ha logica a rapporto**.

![[lez006-latch-p34-sris.png]]
*Figura di [[Lez006-latch-registri.pdf#page=34]] (slide 29): in rosa la rete aggiunta verso $V_{dd}$ (PMOS D, PMOS $\overline D$ e il PMOS clk fra i due nodi); sotto il bistabile con le reti NMOS D–clk e $\overline D$–clk.*

## Spiegazione

### Trasparenza: clk = 1
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=35]] (slide 30)

Il PMOS di clk è spento.
- **Se D = 0, anche Q viene portato a 0** dal ramo $\overline D$–clk. **In questa fase il PMOS comandato da $\overline D$ è spento**: l'invertitore che pilota Q non è alimentato e non si oppone. Non c'è conflitto, quindi non serve dimensionare a rapporto.
- Situazione analoga per D = 1.

### Memorizzazione: clk = 0
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=36]] (slide 31)

I rami NMOS sono spenti. **Il bistabile è correttamente alimentato**: il PMOS di clk conduce e conduce anche **uno** dei due PMOS comandati da D e $\overline D$. Attraverso il PMOS di clk, quell'uno alimenta **entrambi** gli invertitori.

🧩 Il ruolo del PMOS di clk è chiarito negli appunti ([[Lez006-latch-registri.pdf#page=5]]): «lasciato così si ha un problema in memorizzazione», «il pull-up è in funzione di D e $\overline D$». Senza il collegamento, in memorizzazione un lato resterebbe senza alimentazione e il suo valore dipenderebbe da D, che intanto può cambiare.

![[lez006-latch-p35-sris-trasparenza.png]]
*Figura di [[Lez006-latch-registri.pdf#page=35]] (slide 30): clk = 1, PMOS di clk spento (grigio), NMOS di clock con gate a $V_{dd}$: «se D = 0 anche Q viene portato a 0; in questa fase il PMOS comandato da $\overline D$ è spento».*

![[lez006-latch-p36-sris-memorizzazione.png]]
*Figura di [[Lez006-latch-registri.pdf#page=36]] (slide 31): clk = 0, PMOS di clk acceso, NMOS di clock spenti (grigi): «il bistabile è correttamente alimentato».*

### Registro SRIS
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=37]] (slide 32)

- Si ottiene facilmente in **configurazione master-slave** ([[flip-flop-master-slave]]).
- È necessario usare un **latch SRIS duale** (trasparente per clk = 0).

### Dagli appunti
> 📄 Fonte: appunti [[Lez006-latch-registri.pdf#page=5]]

![[lez006-appunti-p5-sris.png]]
*Appunti [[Lez006-latch-registri.pdf#page=5]]: «si utilizza SRIS → funziona ugualmente ma non ha logica a rapporto», «si basa sullo staccare l'alimentazione attraverso una rete delle due reti quando l'una o l'altra è attiva»; schema con PMOS D, $\overline D$ e il PMOS ck fra i nodi di alimentazione, bistabile e reti NMOS D–CK e $\overline D$–CK; note: «lasciato così si ha un problema in memorizzazione», «il pull-up è in funzione di D e $\overline D$».*

> 🎯 Esame: perché il latch SRIS non è a rapporto; ruolo dei PMOS D/$\overline D$ e del PMOS di clk nelle due fasi; come si ottiene il registro.

## Connessioni

- [[latch-sram]]: la versione a rapporto che il SRIS migliora.
- [[flip-flop-master-slave]]: registro SRIS = master-slave di due latch SRIS (uno duale).

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=5]] (appunti), [[Lez006-latch-registri.pdf#page=34]] – [[Lez006-latch-registri.pdf#page=37]] (slide 29–32)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
