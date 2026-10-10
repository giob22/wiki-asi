---
tipo: lezione
file_raw: "lezione5_appunti_a_mano.pdf"
lezione: 5
pagine: "1-2"
---

# Lezione 5 — Appunti a mano (electrical & logical effort)

> PDF: [[lezione5_appunti_a_mano.pdf]]. Due pagine di appunti presi a lezione, sullo stesso argomento delle slide [[lez005-effort]]. Possono contenere errori di trascrizione: le parti dubbie sono segnalate con ✍️.

Gli appunti seguono un ordine diverso dalle slide e aggiungono alcuni esempi fatti a voce dal professore.

---

## Pagina 1

### Il percorso critico del full-adder
Nel full-adder il cammino dal riporto entrante al riporto uscente, $C_{in} \to C_{out}$, è il **percorso critico**: «potremmo metterlo vicino all'uscita». Nella cella carry ottimizzata il MOS comandato da C è infatti quello collegato al nodo d'uscita, e C ha il logical effort più basso ($g_C = 2$).

![[lez005-appunti-p1-percorso-critico.png]]
*Appunti p.1: il percorso critico.*

### Le porte di riferimento
- **Porta di riferimento:** l'**invertitore simmetrico ad area minima**, con NMOS $W_o$ e PMOS $2W_o$.
- **NAND** dimensionata come l'invertitore: logical effort **4/3**.
- **NOR2** dimensionata come l'invertitore: PMOS in serie da $4W_o$, NMOS da $W_o$; logical effort **5/3**.

> ✍️ Per gli NMOS in serie della NAND gli appunti scrivono «$2W_N = 4W_o$». Secondo le slide gli NMOS sono $2W_o$; il $g = 4/3$ annotato accanto è coerente con $2W_o$.

![[lez005-appunti-p1-porte-dimensionate.png]]
*Appunti p.1: le porte dimensionate.*

### Il modello resistivo
- Il ritardo si stima come $t_p = C\,(V_{DD}/2)/I_{sat}$. Il rapporto $(V_{DD}/2)/I_{sat}$ ha le dimensioni di una **resistenza**.
- Con la carica RC, $V_{out}(t) = V_{DD}\,(1 - e^{-t/RC})$, e imponendo $V_{out} = V_{DD}/2$ si ottiene $t_p = 0.69\,RC$.
- Confrontando le due espressioni, la resistenza equivalente di un MOS è $R = V_{DD}/(1.4\,I_{sat})$.
- «Non ho bisogno di conoscere $R$»: con il metodo a effort basta il ritardo intrinseco della tecnologia.

![[lez005-appunti-p1-modello-resistivo.png]]
*Appunti p.1: il modello resistivo.*

### Il ritardo intrinseco
- $t_{p0} = 0.69\,R_oC_{go}$ è il **tempo intrinseco** della tecnologia.
- $C_{go} = 3\,C'_{ox}W_oL_o$: l'NMOS contribuisce $C'_{ox}W_oL_o$ e il PMOS $2\,C'_{ox}W_oL_o$.
- Il fattore 3 dipende **solo dalla tecnologia**, perché viene dal rapporto fra le correnti di NMOS e PMOS.

![[lez005-appunti-p1-tp0-cgo.png]]
*Appunti p.1: $t_{p0}$ e $C_{go}$.*

### Scalare carico e driver
- Se il **carico** è $N$ invertitori: $t_p = t_{p0}\,N = t_{p0}\,C_{out}/C_{in}$.
- Se si ingrandisce di $N$ il **driver**: $t_p = 0.69\,R_oC_{go}\,C_L/(N\,C_{go})$. La capacità d'ingresso del driver cresce di $N$, e il ritardo diminuisce.

![[lez005-appunti-p1-sizing-n.png]]
*Appunti p.1: scalare il driver.*

### Esempio: una catena di invertitori
Tre invertitori ×1, ×2, ×4 che pilotano un carico $8C_{go}$, con $t_{p0}$ = 1 ps. Ogni stadio pilota uno stadio due volte più grande, quindi $h = 2$ per tutti:
$$t_p = t_{p0}\,(2 + 2 + 2) = 6\ \text{ps}$$

**Cosa si sta trascurando:**
- si usa un **valore medio** del ritardo;
- non si considerano le **capacità interne** delle porte;
- non si considera l'effetto delle **interconnessioni**.

![[lez005-appunti-p1-esempio-catena.png]]
*Appunti p.1: la catena ×1, ×2, ×4.*

### Electrical e logical effort nella NAND
Per una NAND con ingresso A:
$$\frac{t_p}{t_{p0}} = \frac{C_L}{C_{in,A}}\cdot\frac{C_{in,A}}{C_{go}} = h \cdot g$$

L'electrical effort **«non è più uscita fratto ingresso»** dell'invertitore: è il carico diviso per la capacità d'ingresso **della porta**, che è diversa. Il secondo fattore è il logical effort.

![[lez005-appunti-p1-nand-g-h.png]]
*Appunti p.1: $h$ e $g$ della NAND.*

---

## Pagina 2

### Il logical effort di una porta complessa
Porta $Y = \overline{ABC + DE}$, dimensionata come l'invertitore di riferimento:
- pull-down: la serie A–B–C (NMOS $3W_o$) in parallelo alla serie D–E (NMOS $2W_o$);
- pull-up: il parallelo A ‖ B ‖ C in serie al parallelo D ‖ E; due PMOS in serie, quindi $4W_o$ ciascuno.

Logical effort:
- A, B, C pilotano un NMOS $3W_o$ e un PMOS $4W_o$: $g_A = g_B = g_C = (3+4)/3 = 7/3$;
- D, E pilotano un NMOS $2W_o$ e un PMOS $4W_o$: $g_D = g_E = (2+4)/3 = 2$.

**$g$ non dipende dal dimensionamento.** Se la porta diventa 3x, la capacità d'ingresso triplica, ma triplica anche quella dell'invertitore con cui si confronta.

> ✍️ Per il blocco 3x gli appunti scrivono $t_p = t_{p0}\,X$, che è il risultato della versione 1x. Per la versione 3x, con carico $X\,C_{go}$: $h = X/7$ e $t_p = t_{p0}\,X/3$.

![[lez005-appunti-p2-porta-abc-de.png]]
*Appunti p.2: la porta $\overline{ABC+DE}$.*

### $g$ è una caratteristica del segnale
- Il logical effort è **una caratteristica intrinseca del segnale**: ogni ingresso ha il suo.
- In progettazione si può **ridurre il $g$ di un segnale critico**. Esempio: in $\overline{AB + AC}$ si mette **A in evidenza**, $\overline{A(B+C)}$. A pilota così un solo MOS per rete invece di due, e il suo $g$ diminuisce.

### Un possibile esercizio all'intercorso
Il cammino INV 1x → NAND2 3x → NOR2 3x → INV 3x, con carico $20C_{go}$. Le capacità d'ingresso sono $C_{go}$, $3\cdot\frac43C_{go} = 4C_{go}$, $3\cdot\frac53C_{go} = 5C_{go}$, $3C_{go}$:
$$t_p = t_{p0}\,(f_1 + f_2 + f_3 + f_4) = t_{p0}\left(1\cdot4 + \tfrac43\cdot\tfrac54 + \tfrac53\cdot\tfrac35 + \tfrac{20}{3}\right) = \tfrac{40}{3}\,t_{p0}$$

![[lez005-appunti-p2-g-segnale-cammino.png]]
*Appunti p.2: il cammino segnato come «possibile esercizio all'intercorso».*

### La minimizzazione
- La **produttoria delle $h$** è indipendente dal dimensionamento: $F = \prod f_i$ è fissato.
- Si vuole minimizzare la **somma** delle $f_i$ usando la produttoria nota: si arriva a $f_i$ tutti uguali, come nelle slide.

![[lez005-appunti-p2-minimizzazione.png]]
*Appunti p.2: l'impostazione della minimizzazione.*

_Aggiornato: 2026-10-10 — file unico per il PDF_
