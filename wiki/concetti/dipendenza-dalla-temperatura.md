---
tipo: concetto
importanza_esame: media
prerequisiti: ["alpha-power-law", "conduzione-sottosoglia"]
fonti_pdf: ["Lez003-MOS.pdf#page=33", "Lez003-MOS.pdf#page=47"]
---

# Dipendenza dalla temperatura (conduzione e leakage)

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=33]]

**All'aumentare della temperatura** agiscono sul MOS in conduzione **due fenomeni contrastanti**:
1. **la mobilità e la velocità dei portatori tendono a diminuire** → **riduzione** della corrente di saturazione;
2. **la tensione di soglia tende a ridursi** → **aumento** della corrente di saturazione.

A seconda della tecnologia **può prevalere l'uno o l'altro**:
- se **prevale il primo**, la condizione più critica per la **velocità** del circuito è la **massima temperatura operativa**;
- se **prevale il secondo**, la condizione più critica per la velocità è la **minima temperatura di esercizio**.

**Nelle ultime generazioni di dispositivi il secondo fenomeno tende a divenire preponderante.**

## Formule

Nessuna formula nuova a p.33. Il ragionamento si legge sull'[[alpha-power-law]] ([[Lez003-MOS.pdf#page=26]]):
$$I_{sat} = B\,(V_{GS}-V_T)^{\alpha}(1+\lambda V_{DS})$$
- fenomeno 1: $B$ contiene la mobilità ($B\propto K\propto\mu$ nel caso $\alpha=2$, $B = K/2$) o la velocità di saturazione (caso $\alpha=1$). Se questi calano, $B$ cala e $I_{sat}$ cala;
- fenomeno 2: $V_T$ cala, quindi $(V_{GS}-V_T)$ cresce e $I_{sat}$ cresce.

(🧩 lettura mia della slide sulle formule del corso.)

### Effetti termici sulla corrente di OFF

> 📄 Fonte: [[Lez003-MOS.pdf#page=47]]

$$I_{OFF} \approx I_{D0}\,e^{\frac{-V_T}{nV_{th}}}$$
- **All'aumentare della temperatura la corrente di OFF aumenta esponenzialmente**, perché la **tensione termica $V_{th}$ è proporzionale alla temperatura assoluta** ($V_{th} = kT/q$, [[Lez003-MOS.pdf#page=39]]).
- **Un altro fattore** che fa aumentare $I_{OFF}$ è la **riduzione della tensione di soglia con la temperatura**.

## Derivazioni

### Derivazione — Quanto cresce $I_{OFF}$ tra 300 K e 400 K
> 🧩 Derivazione mia, con valori tipici delle slide: $V_T = 250$ mV ([[Lez003-MOS.pdf#page=46]]), $n = 1.7$ ([[Lez003-MOS.pdf#page=43]]). Considero **solo** l'effetto di $V_{th}$ nell'esponente, con $V_T$ e $I_{D0}$ costanti.

$$
\begin{aligned}
V_{th}(T) &= \frac{kT}{q},\quad \frac kq = 8.617\cdot10^{-5}\ \text{V/K} && \text{definizione (p.39)}\\
V_{th}(300\,\text{K}) &= 25.85\ \text{mV};\quad V_{th}(400\,\text{K}) = 34.47\ \text{mV} &&\\
\frac{I_{OFF}(400)}{I_{OFF}(300)} &= \exp\!\left[-\frac{V_T}{n}\left(\frac1{V_{th,400}}-\frac1{V_{th,300}}\right)\right] && \text{rapporto delle due esponenziali}\\
&= \exp\!\left[-\frac{250}{1.7}\left(\frac1{34.47}-\frac1{25.85}\right)\right] && \text{mV}\\
&= \exp[-147.1\cdot(0.02901-0.03868)] = \exp(1.423) \approx 4.1 &&
\end{aligned}
$$
**Risultato:** +100 K fanno crescere $I_{OFF}$ di circa **4 volte** solo per effetto di $V_{th}$. Il calo di $V_T$ con $T$ lo aumenta ulteriormente.
**Sanity check:** con $V_T$ più alta l'effetto è più forte, perché l'esponente è proporzionale a $V_T$: con 350 mV il fattore sale a circa 7.3 (grafico).

![[grafico-ioff-vs-temperatura.svg]]
*🧩 Grafico mio della formula di [[Lez003-MOS.pdf#page=47]], normalizzato a 300 K, con $n = 1.7$ e soglia costante. La crescita è esponenziale (in scala logaritmica è quasi una retta). Da 300 a 400 K: ×4.1 con $V_T$ = 250 mV, ×7.3 con $V_T$ = 350 mV. La riduzione di $V_T$ con la temperatura, citata a p.47, non è inclusa perché le slide non ne danno il coefficiente; renderebbe le curve ancora più ripide.*

## Spiegazione

- **Due tendenze che vanno in versi opposti sulla velocità, una sola sul leakage.** Sulla corrente di conduzione mobilità e soglia si fanno concorrenza, per cui il caso peggiore per la velocità dipende dalla tecnologia. Sulla corrente di spegnimento entrambi i fattori (aumento di $V_{th}$, calo di $V_T$) fanno **crescere** $I_{OFF}$. Il caso peggiore per la **potenza statica** è quindi sempre la temperatura massima.
- **Conseguenza di progetto:** la verifica di velocità va fatta al corner di temperatura corretto per la tecnologia. Nelle tecnologie recenti, dove prevale il calo di $V_T$, il caso critico per la velocità è la **temperatura minima** (🧩 mia, applicazione diretta di p.33).

> 🎯 Esame: «Come influisce la temperatura sul MOS?» Due fenomeni contrastanti sulla $I_{sat}$ e quale condizione è critica in ciascun caso; tendenza delle nuove tecnologie; $I_{OFF}$ che cresce esponenzialmente con $T$ e perché.

## Perché importa

Determina in quali condizioni verificare le prestazioni (velocità alla temperatura critica) e la dissipazione statica (leakage alla temperatura massima).

## Connessioni

- [[degradazione-della-mobilita]]: la mobilità cala anche con la temperatura.
- [[alpha-power-law]]: $B$ e $V_T$ dipendono da $T$.
- [[conduzione-sottosoglia]], [[subthreshold-slope]]: $V_{th}$ nell'esponente e in $S = nV_{th}\ln10$, per cui $S$ peggiora anch'essa con $T$ (🧩 mia).
- [[celle-standard]]: nella tabella NAND3 della Lez002 il corner lento è 1.2 V e 125 °C ([[Lez002-TecnicheDiProgetto.pdf#page=34]]).

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=33]], [[Lez003-MOS.pdf#page=47]], [[Lez003-MOS.pdf#page=39]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
_Aggiornato: 2026-10-02 — collegamenti alle Lez001/Lez002_
