---
tipo: concetto
importanza_esame: alta
prerequisiti: ["modello-switch-level", "capacita-di-carico", "fo4", "dimensionamento-dei-dispositivi"]
fonti_pdf: ["Lez005-effort.pdf#page=2", "Lez005-effort.pdf#page=3", "Lez005-effort.pdf#page=4", "Lez005-effort.pdf#page=5", "lezione5_appunti_a_mano.pdf#page=1"]
---

# Electrical effort e ritardo intrinseco $t_{p0}$

## Definizione

> 📄 Fonte: [[Lez005-effort.pdf#page=2]], [[Lez005-effort.pdf#page=3]]

La tecnica **electrical & logical effort** permette di **stimare con semplicità il ritardo** di un cammino formato da **più porte logiche in cascata**. Permette anche di trovare il **dimensionamento ottimo** delle celle del cammino, cioè quello che **minimizza il ritardo complessivo** ([[dimensionamento-ottimo]]).

Il primo passo riscrive il ritardo dell'invertitore separando ciò che dipende **dalla tecnologia** da ciò che dipende **dal carico e dal dimensionamento**. Si considera un **invertitore simmetrico con NMOS a dimensione minima $W_o$** (PMOS $2W_o$) e si chiama $R_o$ la resistenza equivalente dei suoi MOS ([[modello-switch-level]]). La **capacità totale di carico $C_L$** è la somma delle capacità delle porte a valle e delle interconnessioni ([[capacita-di-carico]]). $C_{go} = 3\,C'_{ox}W_oL$ è la **capacità d'ingresso** dell'invertitore.

- **Ritardo intrinseco:** $t_{p0} = 0.69\,R_o\,C_{go}$.
- **Impegno elettrico** (*electrical effort*): $h = C_L/C_{go}$, cioè il **rapporto fra la capacità di carico e la capacità d'ingresso della gate** ([[Lez005-effort.pdf#page=4]]).

![[lez005-effort-p3-electrical-effort-inverter.png]]
*Figura di [[Lez005-effort.pdf#page=3]]: invertitore con PMOS $2W_o$ e NMOS $W_o$. La freccia $C_{go}$ entra nell'ingresso; la freccia $C_L$ indica il carico in uscita, che si dirama verso il fan-out.*

## Formule

> 🧮 Formula chiave ([[Lez005-effort.pdf#page=3]]):
> $$t_p = h\,t_{p0},\qquad t_{p0} = 0.69\,R_oC_{go},\qquad h = \frac{C_L}{C_{go}}$$

> 📄 Fonte: [[Lez005-effort.pdf#page=4]]
> - **$t_{p0}$ è un parametro caratteristico della tecnologia**: è il ritardo di un **invertitore che ha come carico un invertitore identico**, senza capacità di interconnessione.
> - **$t_{p0}$ non dipende da $W_o$.**
> - **$t_{p0} = FO4/4$** ([[fo4]]).

| Simbolo | Significato | Unità |
|---|---|---|
| $R_o$ | resistenza equivalente dei MOS dell'invertitore minimo simmetrico | Ω |
| $C_{go}$ | capacità d'ingresso dell'invertitore minimo, $3C'_{ox}W_oL$ | F |
| $C_L$ | capacità di carico totale (porte a valle + fili) | F |
| $t_{p0}$ | ritardo intrinseco della tecnologia | s |
| $h$ | electrical effort (fan-out "elettrico") | — |

![[lez005-effort-p4-tp0-fo4.png]]
*Figura di [[Lez005-effort.pdf#page=4]]: due invertitori 1x identici ($2W_o/L$, $W_o/L$) in cascata. La freccia rossa $t_{p0}$ va dall'ingresso del primo all'uscita, caricata solo dal secondo.*

## Derivazioni

### Derivazione — $t_p = h\,t_{p0}$
**Fonte:** [[Lez005-effort.pdf#page=3]]
**Si parte da:** $t_p = 0.69\,R\,C$ del [[modello-switch-level]] ([[Lez004-Richiami CMOS.pdf#page=9]])
$$
\begin{aligned}
t_p &= 0.69\,R_o\,C_L && \text{modello switch-level, invertitore minimo}\\
    &= 0.69\,R_o\,C_{go}\cdot\frac{C_L}{C_{go}} && \text{moltiplico e divido per } C_{go}\\
    &= t_{p0}\cdot h && \text{definizioni di } t_{p0} \text{ e } h
\end{aligned}
$$
Non c'è nessuna approssimazione nuova: è la stessa formula della Lez004, **fattorizzata** in una parte di tecnologia ($t_{p0}$) e un numero puro ($h$).

### Derivazione — $C_{go} = 3\,C'_{ox}W_oL$
**Fonte:** [[Lez005-effort.pdf#page=3]]; appunti [[lezione5_appunti_a_mano.pdf#page=1]]
Gli appunti scrivono le due capacità di gate dell'invertitore minimo:
$$
C_P = C'_{ox}L_o W_o\cdot2,\qquad C_N = C'_{ox}L_oW_o\qquad\Rightarrow\qquad C_{go} = C_P + C_N = 3\,C'_{ox}W_oL_o
$$
Il 3 viene dal fattore 2 del PMOS. Negli appunti una nota osserva che quel 2 è il **rapporto fra le $I_{sat}$ di NMOS e PMOS a pari $W$**, quindi **dipende solo dalla tecnologia** ([[invertitore-cmos]]).

### Derivazione — $t_{p0} = FO4/4$ e valore numerico
**Fonte:** [[Lez005-effort.pdf#page=4]] (affermato); valore $t_{p0}$ = 1.8 ps a [[Lez005-effort.pdf#page=9]]
$$
\begin{aligned}
FO4 &= 0.69\,R_o\,(4C_{go}) && \text{fan-out 4, nessun filo}\\
    &= 4\cdot0.69\,R_oC_{go} = 4\,t_{p0} && \\
t_{p0} &= \frac{FO4}{4} = \frac{7.1\ \text{ps}}{4} = 1.78\ \text{ps}\approx1.8\ \text{ps} && FO4 \text{ della Lez004, p.19}
\end{aligned}
$$
**Sanity check:** $0.69\cdot7.1\ \text{k}\Omega\cdot0.36\ \text{fF} = 1.76$ ps ✓ (dati di [[Lez004-Richiami CMOS.pdf#page=16]]).
In termini di electrical effort: il FO4 è un invertitore con $h = 4$, quindi $t_p = 4t_{p0}$.

### Derivazione — $t_{p0}$ non dipende dal sizing, $h$ sì
**Fonte:** [[Lez005-effort.pdf#page=5]]
**Ipotesi:** si aumentano **tutte** le dimensioni dell'invertitore di un fattore $x$ (*sizing*): NMOS $xW_o$, PMOS $2xW_o$. La $R$ equivalente si riduce di $x$ e la capacità d'ingresso cresce di $x$: $R_o\to R_o/x$, $C_{go}\to x\,C_{go}$.
$$
\begin{aligned}
t_p &= 0.69\,R_{eq}\,C_L = 0.69\,\frac{R_o}{x}\,C_L && R_{eq} = R_o/x\\
    &= 0.69\,\frac{R_o}{x}\,(x\,C_{go})\,\frac{C_L}{x\,C_{go}} && \text{moltiplico e divido per } C_{in} = xC_{go}\\
    &= 0.69\,R_oC_{go}\,\frac{C_L}{C_{in}} && x \text{ si semplifica nel primo fattore}\\
    &= t_{p0}\,h,\qquad h = \frac{C_L}{C_{in}} = \frac{C_L}{x\,C_{go}} &&
\end{aligned}
$$
- **La relazione resta formalmente inalterata.**
- **$t_{p0}$ non dipende dal sizing**: è un parametro caratteristico della tecnologia.
- **$h$ dipende dal sizing** e **si riduce al crescere di $x$** (a parità di $C_L$).

Da qui in poi $h$ si calcola sempre con la **capacità d'ingresso effettiva** della porta: $h = C_L/C_{in}$ (negli appunti: «$t_p = t_{p0}\cdot C_{out}/C_{in}$»).

![[lez005-effort-p5-sizing-x.png]]
*Figura di [[Lez005-effort.pdf#page=5]]: invertitore scalato di $x$ (PMOS $2xW_o$, NMOS $xW_o$), capacità d'ingresso $xC_{go}$, carico $C_L$. Accanto la catena di uguaglianze che riporta $t_p$ alla forma $t_{p0}h$.*

## Spiegazione

### Dagli appunti: il percorso seguito a lezione
> 📄 Fonte: [[lezione5_appunti_a_mano.pdf#page=1]]

1. **Porta di riferimento:** l'**invertitore simmetrico ad area minima** ($W_p = 2W_o$, $W_n = W_o$).
2. **Modello resistivo** (richiamo della Lez004): $t_p = C\,(V_{DD}/2)/I_{sat}$. Il rapporto $(V_{DD}/2)/I_{sat}$ ha le dimensioni di una resistenza. È come se le reti di pull-up e pull-down caricassero e scaricassero la capacità attraverso una resistenza: $v_{out}(t) = V_{DD}(1-e^{-t/RC})$, $t_p = 0.69\,RC$ con $0.69 = \ln2$, e $R = V_{DD}/(1.4\,I_{sat})$ ([[modello-switch-level]]). Accanto al titolo c'è una nota in rosso: «non per i dimensionamenti».
3. **«Non ho bisogno di conoscere $R$ utilizzando questo modello sui circuiti».** Con $t_{p0}$ la resistenza sparisce dai conti: basta conoscere $t_{p0}$ (un numero della tecnologia) e i rapporti fra capacità.
4. **Due invertitori simmetrici minimi:** il loro ritardo è il **tempo intrinseco della tecnologia** $t_{p0} = 0.69\,R_oC_{go}$, con $C_{go}$ la capacità d'ingresso del secondo, vista in uscita dal primo.
5. **Carico scalato di $N$:** $t_p = t_{p0}\cdot N = t_{p0}\,C_{out}/C_{in}$, con $C_{in}$ calcolata per $N = 1$.
6. **Driver scalato di $N$:** $t_p = 0.69\,(R_o/N)\,C_L = [0.69\,R_oC_{go}]\cdot C_L/(N\,C_{go})$, cioè $t_{p0}$ per il rapporto fra la capacità in uscita e la capacità d'ingresso dell'invertitore pilota.

![[lez005-appunti-p1-modello-resistivo.png]]
*Appunti [[lezione5_appunti_a_mano.pdf#page=1]]: invertitore simmetrico ad area minima; «modello resistivo» con $t_p = C(V_{DD}/2)/I_{sat}$ («deve avere la dimensione di una resistenza»); circuito RC, $V_{out}(t)$, $t_p = 0.69\,RC$ ($\ln2$), $R = V_{DD}/(1.4\,I_{sat})$.*

![[lez005-appunti-p1-tp0-cgo.png]]
*Appunti [[lezione5_appunti_a_mano.pdf#page=1]]: due invertitori simmetrici minimi, $t_{p0} = 0.69\,R_oC_{go}$ «tempo intrinseco della tecnologia»; $C_P = C'_{ox}L_oW_o\cdot2$, $C_N = C'_{ox}L_oW_o$ ⇒ $C_{go} = 3\,C'_{ox}W_oL_o$.*

![[lez005-appunti-p1-sizing-n.png]]
*Appunti [[lezione5_appunti_a_mano.pdf#page=1]]: carico scalato di $N$ ⇒ $t_p = t_{p0}N = t_{p0}C_{out}/C_{in}$; driver scalato di $N$ ⇒ $t_p = 0.69(R_o/N)C_L = [0.69R_oC_{go}]\,C_L/(NC_{go})$ (riquadro rosso: $t_{p0}$).*

### Esempi
> 🧩 Esempi miei, con i dati della lezione ($t_{p0}$ = 1.8 ps, $C_{go}$ = 0.36 fF, [[Lez005-effort.pdf#page=9]])

| Caso | $C_L$ | $C_{in}$ | $h$ | $t_p = h\,t_{p0}$ |
|---|---|---|---|---|
| Invertitore 1x su un invertitore 1x | $C_{go}$ | $C_{go}$ | 1 | 1.8 ps (= $t_{p0}$) |
| FO4 | $4C_{go}$ = 1.44 fF | $C_{go}$ | 4 | 7.2 ps |
| 1x su 4 fF (Lez004 p.17) | 4 fF | 0.36 fF | 11.1 | 20.0 ps (Lez004: 19.6 ps) |
| **3x** su 4 fF | 4 fF | 1.08 fF | 3.70 | 6.7 ps |
| 3x su 12 fF (Lez004 p.20, stadio 2) | 12 fF | 1.08 fF | 11.1 | 20.0 ps (Lez004: 19.6 ps) |

Le piccole differenze con la Lez004 vengono dall'arrotondamento $t_{p0}$ = 1.8 ps (il valore esatto è 1.76 ps). La riga "3x su 4 fF" mostra il senso di p.5: triplicando il driver, $h$ scende di 3 e il ritardo pure, **ma** lo stadio precedente vede 3 volte più capacità (è nel suo $h$).

> 🎯 Esame: definire $t_{p0}$ e $h$; ricavare $t_p = h\,t_{p0}$; dire perché $t_{p0}$ è un parametro della tecnologia ($= FO4/4$, indipendente da $W_o$ e dal sizing) mentre $h$ dipende dal dimensionamento.

## Perché importa

Con $t_{p0}$ noto una volta per tutte, il ritardo di ogni stadio è **un numero puro per $t_{p0}$**: il progetto si fa con rapporti di capacità, senza calcolare resistenze. È la base del [[logical-effort]] e del [[dimensionamento-ottimo]].

## Connessioni

- [[modello-switch-level]]: $t_p = 0.69RC$ da cui parte tutto.
- [[fo4]]: $t_{p0} = FO4/4$; stessa indipendenza da $W_o$.
- [[capacita-di-carico]]: $C_L$ e $C_{go}$.
- [[logical-effort]]: estende $t_p = t_{p0}h$ alle altre porte con il fattore $g$.
- [[dimensionamento-dei-dispositivi]]: il sizing $x$ riduce $h$ dello stadio ma aumenta il carico dello stadio precedente.

## Fonti

- [[electrical-logical-effort]], [[appunti-lezione-5]]
- [[Lez005-effort.pdf#page=2]], [[Lez005-effort.pdf#page=3]], [[Lez005-effort.pdf#page=4]], [[Lez005-effort.pdf#page=5]]
- [[lezione5_appunti_a_mano.pdf#page=1]]

_Aggiornato: 2026-09-28 — creazione da ingest Lez005-effort.pdf + appunti lezione 5_
