---
tipo: concetto
importanza_esame: alta
prerequisiti: ["degradazione-della-mobilita", "modello-mos-primo-ordine"]
fonti_pdf: ["Lez003-MOS.pdf#page=15", "Lez003-MOS.pdf#page=16", "Lez003-MOS.pdf#page=17", "Lez003-MOS.pdf#page=18"]
---

# Saturazione della velocità dei portatori

## Definizione

> 📄 Fonte: [[Lez003-MOS.pdf#page=15]], [[Lez003-MOS.pdf#page=16]]

È il **primo fenomeno** di [[degradazione-della-mobilita]]: **la mobilità $\mu$ tende a ridursi al crescere di $V_{DS}$**.
Consideriamo la relazione tra velocità media dei portatori e campo elettrico, $|v| = \mu\cdot E$. **Al crescere di $E$ questa relazione lineare perde validità**: la velocità $v$ dei portatori **non è più proporzionale al campo elettrico, ma tende a saturare** a un valore limite $v_{sat}$.

![[lez003-mos-p16-velocita-vs-campo.png]]
*Figura di [[Lez003-MOS.pdf#page=16]]: schema qualitativo di $v$ in funzione di $E$. Per $E$ piccolo c'è una **zona lineare** ($v$ proporzionale a $E$, la retta tratteggiata coincide con la curva). Per $E$ grande c'è la **saturazione della velocità**: $v = v_{sat}$ = costante (asintoto orizzontale tratteggiato).*

## Formule

### Modello a spezzata

> 📄 Fonte: [[Lez003-MOS.pdf#page=17]]

Modello **estremamente semplificato**: la velocità è proporzionale al campo finché il campo è inferiore a un **valore critico $E_c$**, poi **satura**, cioè diventa costante al crescere ulteriore di $E$:

> 🧮 Formula chiave ([[Lez003-MOS.pdf#page=17]]):
> $$v = \begin{cases}\mu E & E < E_c\\ v_{sat} & E \ge E_c\end{cases}$$

- $E_c$ = campo critico [V/m]; $v_{sat}$ = velocità di saturazione [m/s].
- Il modello è continuo in $E_c$ solo se $\mu E_c = v_{sat}$, cioè $E_c = v_{sat}/\mu$ (🧩 derivazione mia: condizione di continuità della spezzata).

![[lez003-mos-p17-velocita-spezzata.png]]
*Figura di [[Lez003-MOS.pdf#page=17]]: $v_n$ (velocità degli elettroni) in funzione di $E$. In rosso l'«Approssimazione con una spezzata»: retta fino a $E_c$, poi orizzontale a $v_{sat}$. In blu la «Curva reale», che si piega gradualmente e sta sempre un po' sotto la spezzata vicino al ginocchio.*

![[grafico-velocita-vs-campo.svg]]
*🧩 Grafico mio in unità normalizzate ($E/E_c$, $v/v_{sat}$). Tratteggio grigio: la legge lineare del primo ordine, che crescerebbe senza limite. Arancio: la spezzata di p.17. Blu: una curva liscia con lo stesso andamento qualitativo della «curva reale» (forma scelta da me, $v/v_{sat} = x/(1+x^4)^{1/4}$ con $x = E/E_c$: **non** è un modello del corso). Oltre $E_c$ raddoppiare il campo non aumenta più la velocità.*

### Tensione di saturazione $V_{sat}$

> 📄 Fonte: [[Lez003-MOS.pdf#page=18]]

Poiché $E \approx V_{DS}/L$, il campo raggiunge il valore critico quando $V_{DS}$ raggiunge un certo valore **$V_{sat}$**:
- per **$V_{DS} < V_{sat}$** l'equazione della corrente in **triodo** resta **inalterata** rispetto al modello semplificato;
- per **$V_{DS} > V_{sat}$** il campo nel canale supera il campo critico, **la velocità dei portatori satura e con essa la corrente di drain**;
- **$V_{sat}$ è tanto più piccola quanto minore è $L$**, dato che il campo medio è $V_{DS}/L$.

> 🧮 Formula chiave — risultato ([[Lez003-MOS.pdf#page=18]]): **$I_D$ satura prima** di quanto previsto dal modello semplificato, cioè per $V_{DS} = V_{sat}$ invece che per $V_{DS} = V_{GS}-V_T$.

## Derivazioni

### Derivazione — $V_{sat} = E_c\,L$
**Fonte:** [[Lez003-MOS.pdf#page=18]] (enunciata a parole: «$E$ raggiunge il valore critico quando $V_{DS}$ raggiunge $V_{sat}$»)
**Si parte da:** $E \approx V_{DS}/L$ ([[Lez003-MOS.pdf#page=13]])

$$
\begin{aligned}
E &= E_c && \text{condizione di inizio saturazione}\\
\frac{V_{DS}}{L} &= E_c && E \approx V_{DS}/L\\
V_{sat} &\triangleq V_{DS}\big|_{E=E_c} = E_c\,L && \text{moltiplico per } L
\end{aligned}
$$
**Risultato:** $V_{sat} \propto L$ a parità di materiale ($E_c$ fisso). Dimezzare $L$ dimezza $V_{sat}$ ✓ con «$V_{sat}$ è tanto più piccola quanto minore è $L$».
**Ipotesi:** campo uniforme lungo il canale (in realtà il campo è più intenso vicino al drain, quindi il valore è indicativo).

### Derivazione — Con velocità saturata $I_{sat}$ è lineare in $V_{GS}-V_T$
> 🧩 Derivazione mia, con un'ipotesi di fisica del dispositivo che **non è nelle slide**. Il risultato («la corrente di saturazione dipende linearmente da $V_{GS}-V_T$ in condizioni di velocità saturata») è in [[Lez003-MOS.pdf#page=25]].

Ipotesi: la carica mobile nel canale per unità di area è $Q' \approx C'_{ox}(V_{GS}-V_T)$ (il gate e il canale formano il condensatore di [[transistore-mos]], caricato dalla tensione in eccesso sulla soglia).
$$
\begin{aligned}
I_D &= (\text{carica per unità di lunghezza})\times(\text{velocità}) && \text{definizione di corrente}\\
    &= W\,Q'\cdot v && \text{carica per unità di lunghezza} = W Q'\\
    &\approx W\,C'_{ox}(V_{GS}-V_T)\,v_{sat} && v = v_{sat} \text{ costante}
\end{aligned}
$$
$I_D$ dipende da $V_{GS}-V_T$ alla **prima potenza** e **non dipende da $L$**. Confronto con il level 1: $\tfrac12\mu C'_{ox}\tfrac WL(V_{GS}-V_T)^2$ è quadratica, perché lì anche la velocità cresce con la tensione ($v = \mu E$). Questo è il caso $\alpha = 1$ dell'[[alpha-power-law]].

## Spiegazione

- La saturazione "classica" del level 1 (pinch-off) nasce dallo strozzamento del canale lato drain. Qui la corrente satura per un motivo diverso: i portatori **non possono andare più veloci di $v_{sat}$**.
- Nei dispositivi corti $V_{sat}$ è piccola e **precede** il pinch-off: le curve $I_D$–$V_{DS}$ si appiattiscono prima di $V_{GS}-V_T$ ([[Lez003-MOS.pdf#page=20]]). Nell'[[alpha-power-law]] questo è rappresentato da $V_{DS,sat} = D(V_{GS}-V_T)^{\alpha/2}$ con $D<1$.

![[grafico-vdsat-lungo-vs-corto.svg]]
*🧩 Grafico mio: tensione a cui la corrente satura, in funzione di $V_{GS}$. Arancio: primo ordine, $V_{GS}-V_T$. Blu: $V_{DS,sat}$ dell'[[alpha-power-law]] con i parametri del dispositivo da 45 nm di [[Lez003-MOS.pdf#page=27]] ($D = 0.50$, $\alpha = 1.16$, $V_T = 0.36$ V). A $V_{GS} = 1$ V il primo ordine prevede 0.64 V, il fit dà 0.39 V: la corrente satura molto prima. Per $V_{GS}$ vicine alla soglia l'ordine si inverte, ma lì le correnti sono piccole.*

> 🎯 Esame: disegnare $v(E)$ con la spezzata; spiegare perché $V_{sat}$ diminuisce con $L$; dire che $I_D$ satura a $V_{DS} = V_{sat}$ invece che a $V_{GS}-V_T$.

## Perché importa

Riduce la corrente disponibile a parità di tensioni, e quindi la velocità dei circuiti. È il motivo principale per cui $\alpha$ scende verso 1 al diminuire di $L$ ([[Lez003-MOS.pdf#page=26]]).

## Connessioni

- [[degradazione-della-mobilita]]: ne è il «primo fenomeno».
- [[effetti-di-canale-corto]]: uno dei tre fenomeni principali.
- [[alpha-power-law]]: $\alpha = 1$ ≈ velocità saturata; $D$ e $\alpha/2$ in $V_{DS,sat}$.
- [[modello-mos-primo-ordine]]: in triodo, per $V_{DS}<V_{sat}$, l'equazione resta la stessa.

## Fonti

- [[caratteristiche-modelli-mos]]
- [[Lez003-MOS.pdf#page=15]], [[Lez003-MOS.pdf#page=16]], [[Lez003-MOS.pdf#page=17]], [[Lez003-MOS.pdf#page=18]], [[Lez003-MOS.pdf#page=25]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez003-MOS.pdf; revisione di copertura totale vs PDF_
