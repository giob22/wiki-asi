---
tipo: concetto
importanza_esame: media
prerequisiti: ["dimensionamento-ottimo", "effort-complessivo"]
fonti_pdf: ["Lez005-effort.pdf#page=33", "Lez005-effort.pdf#page=34", "Lez005-effort.pdf#page=35", "Lez005-effort.pdf#page=36", "Lez005-effort.pdf#page=37", "Lez005-effort.pdf#page=38", "Lez005-effort.pdf#page=39", "Lez005-effort.pdf#page=40"]
---

# Cammini con diramazioni o capacità aggiuntive

## Definizione

> 📄 Fonte: [[Lez005-effort.pdf#page=33]]

Le formule $G = \prod g_i$, $H = C_{out}/C_{in}$, $F = G\,C_{out}/C_{in}$ e $f_i = F^{1/n}$ ([[effort-complessivo]], [[dimensionamento-ottimo]]) valgono per un cammino "pulito". **La relazione $H = C_{out}/C_{in}$ NON vale** se il cammino ha **diramazioni** o **altre capacità aggiuntive (interconnessioni)** oltre a quelle delle gate. In quel caso $F$ dipende dal dimensionamento, l'ottimo non ha più tutti gli $f_i$ uguali e il problema si risolve **numericamente**. Il metodo si estende anche al caso in cui più cammini **si diramano per poi ricongiungersi** (*reconvergent fanout*, [[Lez005-effort.pdf#page=38]]).

## Formule

**Cammino con fili** ([[Lez005-effort.pdf#page=35]], [[Lez005-effort.pdf#page=36]]): lo stesso cammino di [[dimensionamento-ottimo]] con **$3C_{go}$** sull'uscita della NAND3 e **$2C_{go}$** sull'uscita della NOR2.
$$
h_2 = \frac{\tfrac53C_{go}X_3+3C_{go}}{\tfrac53C_{go}X_2},\qquad h_3 = \frac{C_{go}X_4+2C_{go}}{\tfrac53C_{go}X_3}
$$
$$
H = \frac53X_2\cdot\frac{\tfrac53X_3+3}{\tfrac53X_2}\cdot\frac{X_4+2}{\tfrac53X_3}\cdot\frac5{X_4}\ \neq\ 5
$$
> 🧮 Ritardo da minimizzare ([[Lez005-effort.pdf#page=36]]):
> $$t_p = t_{p0}\left[\frac53X_2 + \frac{(5/3)X_3+3}{X_2} + \frac{X_4+2}{X_3} + \frac5{X_4}\right]\ \to\ \min$$
> **Si può risolvere numericamente.**

**Reconvergent fanout** ([[Lez005-effort.pdf#page=39]]):
$$
f_1 = 1\cdot\left(\tfrac43x_2+\tfrac53x_3\right),\quad f_2 = \tfrac43\cdot\frac{\tfrac73x_4}{\tfrac43x_2} = \tfrac73\frac{x_4}{x_2},\quad f_3 = \tfrac53\cdot\frac{\tfrac73x_4}{\tfrac53x_3} = \tfrac73\frac{x_4}{x_3},\quad f_4 = \tfrac73\cdot\frac{10+x_5}{\tfrac73x_4} = \frac{10+x_5}{x_4},\quad f_5 = \frac{12}{x_5}
$$
> 🧮 Ritardo complessivo da minimizzare ([[Lez005-effort.pdf#page=39]]):
> $$f_1 + \max(f_2, f_3) + f_4 + f_5$$

## Derivazioni

### Derivazione — Gli $h_i$ con i fili
**Fonte:** [[Lez005-effort.pdf#page=34]], [[Lez005-effort.pdf#page=35]] («supponiamo vi siano dei contributi capacitivi legati alle interconnessioni»)
Il carico di ogni stadio è la capacità d'ingresso dello stadio successivo **più** il filo sul suo nodo d'uscita ([[capacita-di-carico]]):
$$
\begin{aligned}
h_1 &= \frac{\tfrac53C_{go}X_2}{C_{go}} = \frac53X_2 && \text{nessun filo}\\
h_2 &= \frac{\tfrac53C_{go}X_3 + 3C_{go}}{\tfrac53C_{go}X_2} && \text{filo } 3C_{go}\\
h_3 &= \frac{C_{go}X_4 + 2C_{go}}{\tfrac53C_{go}X_3} && \text{filo } 2C_{go}\\
h_4 &= \frac{5C_{go}}{C_{go}X_4} = \frac5{X_4} &&
\end{aligned}
$$
Moltiplicando, i fattori $X_i$ **non** si semplificano più: al numeratore compaiono $(\tfrac53X_3+3)$ e $(X_4+2)$ invece di $\tfrac53X_3$ e $X_4$. Quindi $H\neq C_{out}/C_{in} = 5$ e dipende dal sizing.
Gli effort per stadio si ottengono moltiplicando per $g_i$: $f_2 = \tfrac53h_2 = \frac{\tfrac53X_3+3}{X_2}$ e $f_3 = \tfrac53h_3 = \frac{X_4+2}{X_3}$.
> ℹ️ Nelle slide 35–37 i fili sono scritti «$3G_{go}$» e «$2G_{go}$»: si legge $C_{go}$.

![[lez005-effort-p34-capacita-interconnessioni.png]]
*Figura di [[Lez005-effort.pdf#page=34]]: il cammino di p.16 con due condensatori aggiunti, $3C_{go}$ all'uscita della NAND3 ($X_2$) e $2C_{go}$ all'uscita della NOR2 ($X_3$); frecce rosse: «supponiamo vi siano dei contributi capacitivi legati alle interconnessioni».*

![[lez005-effort-p35-h-non-vale.png]]
*Figura di [[Lez005-effort.pdf#page=35]]: $g_i$ e $h_i$ con i fili; $H = \frac53X_2\cdot\frac{\frac53X_3+3}{\frac53X_2}\cdot\frac{X_4+2}{\frac53X_3}\cdot\frac5{X_4}\neq5$: «la relazione $H = C_{out}/C_{in}$ NON vale». La slide di p.36 ha la stessa figura con la funzione da minimizzare.*

### Derivazione — Soluzione numerica (p.37)
**Fonte:** [[Lez005-effort.pdf#page=37]] (funzione MATLAB `effort0` minimizzata con `fminsearch` partendo da $[1\ 1\ 1]$)

Risultato della slide: $X_2 = 2.1170$, $X_3 = 2.6817$, $X_4 = 3.6617$, con
$$f_1 = 3.528,\quad f_2 = 3.528,\quad f_3 = 2.111,\quad f_4 = 1.365\qquad\Rightarrow\qquad t_p = 10.53\,t_{p0}$$
(la somma 10.53 è 🧩 mia; la slide riporta solo i quattro $f_i$).
**Verifica** (🧩, rifatta con `scipy.optimize.minimize` Nelder–Mead): $X = (2.1170,\ 2.6817,\ 3.6618)$, $\sum f_i = 10.533$ ✓.
**Confronti** (🧩): con tutti gli stadi 1x il ritardo sarebbe $\tfrac53 + \tfrac{14}{3} + 3 + 5 = 14.33\,t_{p0}$. Con i sizing ottimi "senza fili" (1.16, 1.34, 2.59) sarebbe $11.80\,t_{p0}$. L'ottimo vero, 10.53, è migliore di entrambi.

![[lez005-effort-p37-fminsearch-fili.png]]
*Figura di [[Lez005-effort.pdf#page=37]]: codice MATLAB `function d=effort0(X)` con $f_1 = (5/3)x_2$, $f_2 = ((5/3)x_3+3)/x_2$, $f_3 = (x_4+2)/x_3$, $f_4 = 5/x_4$, $d = \sum f$; chiamata `X=fminsearch(@effort0,[1 1 1])`, risultato $X$ = 2.1170, 2.6817, 3.6617 e i quattro $f_i$.*

### Derivazione — Perché ora gli $f_i$ non sono uguali
> 🧩 Derivazione mia: condizioni di minimo (derivate parziali nulle) della funzione di p.36

$$
\begin{aligned}
\frac{\partial}{\partial X_2}: && \frac53 - \frac{\tfrac53X_3+3}{X_2^2} = 0 &\ \Rightarrow\ \underbrace{\tfrac53X_2}_{f_1} = \underbrace{\frac{\tfrac53X_3+3}{X_2}}_{f_2} && \text{moltiplico per } X_2\\
\frac{\partial}{\partial X_3}: && \frac{5/3}{X_2} - \frac{X_4+2}{X_3^2} = 0 &\ \Rightarrow\ \frac{\tfrac53X_3}{X_2} = \underbrace{\frac{X_4+2}{X_3}}_{f_3} && \text{moltiplico per } X_3\\
\frac{\partial}{\partial X_4}: && \frac1{X_3} - \frac5{X_4^2} = 0 &\ \Rightarrow\ \frac{X_4}{X_3} = \underbrace{\frac5{X_4}}_{f_4} && \text{moltiplico per } X_4
\end{aligned}
$$
All'ottimo ogni $f_i$ è uguale **alla sola parte "di gate"** dell'effort dello stadio successivo, senza il contributo del filo. Numericamente: $f_1 = f_2 = 3.528$ (fra i primi due stadi non c'è niente che rompa la simmetria); $f_3 = 2.111$ contro $\tfrac53X_3/X_2 = 2.111$ ✓; $f_4 = 1.365$ contro $X_4/X_3 = 1.365$ ✓. Senza fili le tre condizioni diventano $f_1 = f_2 = f_3 = f_4$: si ritrova [[dimensionamento-ottimo]].
**Intuizione:** un filo fisso su un nodo rende conveniente **ingrandire lo stadio che lo pilota**. Per esempio $X_2$ passa da 1.16 a 2.12: il costo di ingrandirlo (più carico per lo stadio prima) è in proporzione più piccolo, perché la capacità del filo non cresce col sizing.

![[grafico-effort-per-stadio.svg]]
*🧩 Grafico mio: in verde gli effort ottimi con i fili (p.37). Non sono livellati come nel caso senza fili (blu).*

### Derivazione — Reconvergent fanout
**Fonte:** [[Lez005-effort.pdf#page=38]], [[Lez005-effort.pdf#page=39]], [[Lez005-effort.pdf#page=40]]
**Circuito:** invertitore 1 → si dirama verso una **NAND2** ($x_2$, $g = 4/3$) e una **NOR2** ($x_3$, $g = 5/3$). Le due uscite **si ricongiungono** in una **NOR3** ($x_4$, $g = 7/3$; il terzo ingresso viene dall'esterno). La NOR3 ha sulla sua uscita $c_4 = 10$ e un invertitore ($x_5$) che pilota $c_5 = 12$ (capacità in unità di $C_{go}$, 🧩 lettura mia: la slide non indica l'unità).

Effort per stadio (p.39):
- **stadio 1:** l'invertitore minimo pilota **entrambe** le porte, quindi $h_1 = \tfrac43x_2+\tfrac53x_3$ e $f_1 = 1\cdot(\tfrac43x_2+\tfrac53x_3)$;
- **stadio 2:** $f_2 = \tfrac43\cdot\tfrac{(7/3)x_4}{(4/3)x_2} = \tfrac73\tfrac{x_4}{x_2}$ (NAND2 che pilota un ingresso della NOR3);
- **stadio 3:** $f_3 = \tfrac53\cdot\tfrac{(7/3)x_4}{(5/3)x_3} = \tfrac73\tfrac{x_4}{x_3}$ (NOR2 che pilota un altro ingresso della NOR3);
- **stadio 4:** $f_4 = \tfrac73\cdot\tfrac{10+x_5}{(7/3)x_4} = \tfrac{10+x_5}{x_4}$;
- **stadio 5:** $f_5 = \tfrac{12}{x_5}$.

Le due strade 2 e 3 sono **in parallelo nel tempo**: la NOR3 commuta quando arriva il segnale più lento. Il **ritardo complessivo da minimizzare** è quindi $f_1 + \max(f_2, f_3) + f_4 + f_5$.

**Risultato della slide** (`fminsearch` partendo da $[1\ 1\ 1\ 1]$): $x_2 = 1.6186$, $x_3 = 1.6186$, $x_4 = 3.3686$, $x_5 = 6.3577$, **$d_{opt} = 16.45$** (in unità di $t_{p0}$).
**Verifica** (🧩 rifatta con Nelder–Mead): $x = (1.6187,\ 1.6187,\ 3.3686,\ 6.3580)$, minimo $16.455$ ✓. Effort per stadio all'ottimo: $f_1 = f_2 = f_3 = f_4 = 4.856$ e $f_5 = 1.887$; la somma $f_1+\max(f_2,f_3)+f_4+f_5 = 3\cdot4.856+1.887 = 16.46$ ✓.
Il $c_4 = 10$ fisso sul nodo della NOR3 funziona come un filo: come prima, lo stadio 5 non si allinea agli altri ($\partial/\partial x_5 = 0$ ⇒ $x_5 = \sqrt{12\,x_4} = 6.36$). Con tutti i sizing a 1 il ritardo sarebbe $28.33\,t_{p0}$.
🧩 **Perché $x_2 = x_3$:** aumentare $x_3$ oltre $x_2$ renderebbe più veloce il ramo 3, che non è quello che conta nel $\max$, e costerebbe carico sullo stadio 1. All'ottimo i due rami sono bilanciati.

![[lez005-effort-p38-reconvergent-fanout.png]]
*Figura di [[Lez005-effort.pdf#page=38]]: invertitore 1 che pilota NAND ($x_2$) e NOR ($x_3$); le due uscite entrano, con un terzo ingresso esterno, nella NOR ($x_4$), che pilota $c_4 = 10$ e un invertitore ($x_5$) con carico $c_5 = 12$.*

![[lez005-effort-p39-reconvergent-effort.png]]
*Figura di [[Lez005-effort.pdf#page=39]]: le espressioni di $f_1\dots f_5$ e, in rosso, «ritardo complessivo da minimizzare: $f_1 + \max(f_2, f_3) + f_4 + f_5$».*

![[lez005-effort-p40-reconvergent-ottimo.png]]
*Figura di [[Lez005-effort.pdf#page=40]]: funzione MATLAB `effort(X)` con `d=d1+max(d2,d3)+d4+d5`, `XOPT=fminsearch(@effort,[1 1 1 1])` = 1.6186, 1.6186, 3.3686, 6.3577 e $d_{opt} = 16.45$.*

## Spiegazione

- Il metodo resta valido **stadio per stadio** ($f_i = g_ih_i$ con il carico vero). Si perde solo la scorciatoia $F = GH$ costante, quindi niente più formula chiusa: si scrive la somma e la si minimizza con un ottimizzatore (le slide usano `fminsearch` di MATLAB).
- **Diramazione verso porte fuori dal cammino:** la corrente dello stadio si divide fra più carichi, e il suo $h$ include tutte le capacità pilotate (come $f_1$ del reconvergent fanout).
- **Rami che si ricongiungono:** si somma il **massimo** dei ritardi dei rami paralleli.

> 🎯 Esame: dire perché $H = C_{out}/C_{in}$ non vale con fili o diramazioni; scrivere gli $h_i$ con le capacità aggiuntive; impostare la funzione da minimizzare (anche con il $\max$ per il reconvergent fanout); commentare perché all'ottimo gli $f_i$ non sono più uguali.

## Perché importa

I cammini reali hanno sempre fili e diramazioni. Questa estensione rende il metodo utilizzabile nella pratica, con un ottimizzatore numerico al posto della formula $F^{1/N}$.

## Connessioni

- [[effort-complessivo]]: le formule che qui smettono di valere.
- [[dimensionamento-ottimo]]: caso particolare senza fili (tutti gli $f_i$ uguali).
- [[capacita-di-carico]]: $C_W$ dei fili entra nel carico degli stadi.
- [[ritardo-su-un-cammino]]: somma degli $f_i$, qui con un $\max$.

## Fonti

- [[electrical-logical-effort]]
- [[Lez005-effort.pdf#page=33]], [[Lez005-effort.pdf#page=34]], [[Lez005-effort.pdf#page=35]], [[Lez005-effort.pdf#page=36]], [[Lez005-effort.pdf#page=37]], [[Lez005-effort.pdf#page=38]], [[Lez005-effort.pdf#page=39]], [[Lez005-effort.pdf#page=40]]

_Aggiornato: 2026-09-28 — creazione da ingest Lez005-effort.pdf_
