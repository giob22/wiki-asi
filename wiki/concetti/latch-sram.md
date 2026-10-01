---
tipo: concetto
importanza_esame: alta
prerequisiti: ["bistabile-e-metastabilita", "clock-overlap"]
fonti_pdf: ["Lez006-latch-registri.pdf#page=5", "Lez006-latch-registri.pdf#page=29", "Lez006-latch-registri.pdf#page=30", "Lez006-latch-registri.pdf#page=31", "Lez006-latch-registri.pdf#page=32", "Lez006-latch-registri.pdf#page=33", "Lez006-latch-registri.pdf#page=38"]
---

# Latch SRAM, registro SRAM-based (TSPC) e logica embedded

## Definizione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=29]] (slide 24)

Il **latch SRAM** è un bistabile (due invertitori in anello) **scritto forzando i nodi** dall'esterno, senza porte di trasmissione:
- dal nodo $\overline Q$ verso massa: NMOS comandato da **D** in serie a NMOS comandato da **clk**;
- dal nodo $Q$ verso massa: NMOS comandato da **$\overline D$** in serie a NMOS comandato da **clk**.

Funzionamento:
- **clk = 0:** i due rami sono spenti e resta il **bistabile** (memorizzazione);
- **clk = 1:** se **D = 0**, il ramo $\overline D$ conduce e porta **Q a 0**, quindi $\overline Q = 1$. Se **D = 1**, il ramo D porta $\overline Q$ a 0, quindi $Q = 1$, $\overline Q = 0$.

![[lez006-latch-p29-sram-latch.png]]
*Figura di [[Lez006-latch-registri.pdf#page=29]] (slide 24): due invertitori in anello fra $\overline Q$ e $Q$; sotto $\overline Q$ la serie NMOS D–clk, sotto $Q$ la serie NMOS $\overline D$–clk.*

## Formule

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=30]] (slide 25)

**Dimensionamento a rapporto.** Caso critico: inizialmente clk = 0, Q = 0, $\overline Q = 1$; poi si attiva il clock con D = 1. La serie dei due NMOS (D, clk) deve portare $\overline Q$ a 0, ma il **PMOS dell'invertitore** che tiene $\overline Q$ a 1 si oppone. Quindi:
> 🧮 **il PMOS dell'invertitore deve essere «debole» rispetto alla serie dei due NMOS.**

🧩 In termini di correnti (negli appunti: «confrontiamo le $I_{sat}$»): perché $\overline Q$ scenda abbastanza da far commutare l'altro invertitore, la corrente che la serie di NMOS può assorbire deve superare quella che il PMOS può fornire, cioè $I_{serie\,NMOS} > I_{PMOS}$. Il livello logico raggiunto dipende dal **rapporto** fra le due forze: è una **logica a rapporto** (*ratioed*). Nella logica CMOS normale invece le due reti non conducono mai insieme ([[porta-logica-cmos]]).

![[lez006-latch-p30-sram-rapporto.png]]
*Figura di [[Lez006-latch-registri.pdf#page=30]] (slide 25): stato iniziale clk = 0, Q = 0, $\overline Q = 1$; si attiva il clock con D = 1. Evidenziati in rosa il PMOS dell'invertitore che tiene $\overline Q$ alto e la serie dei due NMOS (gate a $V_{dd}$) che lo vuole portare a 0.*

## Spiegazione

### Dagli appunti: il problema della logica a rapporto
> 📄 Fonte: appunti [[Lez006-latch-registri.pdf#page=5]]

- Schema del latch SRAM con il nodo «1» in **conflitto**: «questo ramo cerca di scaricare», «confrontiamo le $I_{sat}$».
- «Funziona se D e CK li faccio **grandi** rispetto al PMOS sopra.»
- «Il problema è la **logica a rapporto** ⇒ devo rendere **deboli i MOS di pull-up** ⇒ **ritardo il circuito**.» 🧩 Un PMOS debole carica lentamente il proprio nodo nelle transizioni verso 1 ([[modello-switch-level]]: $R \propto 1/W$).
- «Posso realizzare il duale utilizzando 2 reti di pull-up» (schema a destra, [[Lez006-latch-registri.pdf#page=32]]).
- «Invece di utilizzare SRAM-based si utilizza **SRIS** → funziona ugualmente ma non ha logica a rapporto» ([[latch-sris]]).

![[lez006-appunti-p5-sram-rapporto.png]]
*Appunti [[Lez006-latch-registri.pdf#page=5]]: latch SRAM a transistori con il «conflitto» sul nodo 1 («questo ramo cerca di scaricare», «confrontiamo le $I_{sat}$»); «funziona se D e CK li faccio grandi rispetto al PMOS sopra»; a destra il duale con due reti di pull-up (PMOS CK e D/$\overline D$); sotto: «il problema è la logica a rapporto ⇒ devo rendere deboli i MOS di pull-up ⇒ ritardo il circuito», «invece di utilizzare SRAM-based si utilizza SRIS».*

### Varianti
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=31]], [[Lez006-latch-registri.pdf#page=32]] (slide 26–27)

**Single-transistor-clocked:** un solo NMOS di clock in comune ai due rami D e $\overline D$. **Durante l'overlap fra D e $\overline D$ si può rendere metastabile il latch** ([[bistabile-e-metastabilita]]). 🧩 Se D e $\overline D$ sono per un attimo entrambi alti, i due nodi $Q$ e $\overline Q$ sono collegati fra loro attraverso i due NMOS (il percorso verde della slide) e tendono allo stesso valore intermedio.

**Latch SRAM duale:** reti di **pull-up** (PMOS clk in serie a PMOS D o $\overline D$, verso $V_{dd}$). È **trasparente per clk = 0** e **memorizza per clk = 1**; in trasparenza, con D = 1 si ha Q = 1 e $\overline Q = 0$. **Dimensionamento a rapporto:** gli **NMOS degli invertitori** devono essere deboli rispetto alla serie di due PMOS, quindi **i PMOS devono avere W/L molto elevati**.
> ℹ️ Nella slide 27 si legge «se D = 1 si ha: Q = 1; Q = 0»: il secondo è $\overline Q = 0$ (manca il soprassegno).

![[lez006-latch-p31-sram-single-transistor.png]]
*Figura di [[Lez006-latch-registri.pdf#page=31]] (slide 26): latch SRAM con un solo NMOS di clock condiviso; percorso verde fra $\overline Q$ e $Q$ attraverso i transistori D e $\overline D$: «durante l'overlap fra D e $\overline D$ si può rendere metastabile il latch».*

![[lez006-latch-p32-sram-duale.png]]
*Figura di [[Lez006-latch-registri.pdf#page=32]] (slide 27): versione duale con PMOS clk e PMOS D/$\overline D$ in serie verso $V_{dd}$; trasparente per clk = 0, PMOS con W/L molto elevati.*

### Registro SRAM-based: true single-phase clocking (TSPC)
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=33]] (slide 28)

Un latch SRAM "a NMOS" seguito da un latch SRAM duale "a PMOS", entrambi comandati dallo **stesso clk**. **Non richiede inversione del clock**: è un **true single-phase clocking, TSPC**. Elimina $\overline{ck}$ e con esso il problema dell'overlap ([[clock-overlap]]).
🧩 Il primo latch è trasparente per clk = 1 e il secondo per clk = 0: è ancora una configurazione master-slave. In questa disposizione il dato passa in uscita quando clk scende, quindi il registro campiona sul fronte di discesa. È una deduzione mia dallo schema: la slide non lo dice.

![[lez006-latch-p33-registro-sram-tspc.png]]
*Figura di [[Lez006-latch-registri.pdf#page=33]] (slide 28): latch SRAM con NMOS D/clk e $\overline D$/clk; le sue uscite comandano i PMOS del latch duale (PMOS clk in serie), che produce Q e $\overline Q$. «Non richiede inversione del clock — true single-phase clocking, TSPC».*

### Logica embedded nel latch
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=38]] (slide 33)

Le reti di forzamento possono contenere logica: ramo di sinistra A–B–clk in serie, ramo di destra $(\overline B \parallel \overline A)$ in serie a clk. Si ottiene un **latch + AND/NAND**.
🧩 Con clk = 1: se $A\cdot B = 1$ il ramo di sinistra porta $\overline Q$ a 0, quindi $Q = 1$; se $A\cdot B = 0$ conduce il ramo di destra ($\overline A + \overline B = 1$) e porta $Q$ a 0. Il latch memorizza $Q = A\cdot B$ (e $\overline Q$ = NAND): la porta logica è "gratis" dentro il registro.

![[lez006-latch-p38-logica-embedded.png]]
*Figura di [[Lez006-latch-registri.pdf#page=38]] (slide 33): bistabile con il ramo NMOS A–B–clk sotto $\overline Q$ e il ramo ($\overline B$ ∥ $\overline A$)–clk sotto $Q$: «Latch + AND/NAND».*

> 🎯 Esame: funzionamento del latch SRAM; perché è a rapporto e come si dimensiona (PMOS deboli, o NMOS deboli nel duale); single-transistor-clocked e metastabilità; registro TSPC; logica embedded.

## Perché importa

Elimina le porte di trasmissione e, nella versione TSPC, il clock negato, ma introduce la logica a rapporto, che rallenta il circuito. Il passo successivo è il [[latch-sris]].

## Connessioni

- [[bistabile-e-metastabilita]]: il nucleo del latch.
- [[latch-sris]]: versione insensibile al rapporto.
- [[clock-overlap]]: risolto dal TSPC.
- [[porte-cmos-complesse]]: le reti di forzamento con logica embedded sono reti serie/parallelo.
- [[latch-impulsati]]: latch SRAM comandato da un impulso.

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=5]] (appunti); [[Lez006-latch-registri.pdf#page=29]] – [[Lez006-latch-registri.pdf#page=33]], [[Lez006-latch-registri.pdf#page=38]] (slide 24–28, 33)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
