---
tipo: concetto
importanza_esame: alta
prerequisiti: ["electrical-effort", "porte-cmos-complesse", "dimensionamento-porte-complesse", "capacita-di-carico"]
fonti_pdf: ["Lez005-effort.pdf#page=6", "Lez005-effort.pdf#page=7", "Lez005-effort.pdf#page=8", "Lez005-effort.pdf#page=13", "Lez005-effort.pdf#page=14", "lezione5_appunti_a_mano.pdf#page=1", "lezione5_appunti_a_mano.pdf#page=2"]
---

# Logical effort $g$

## Definizione

> 📄 Fonte: [[Lez005-effort.pdf#page=6]], [[Lez005-effort.pdf#page=7]]

Si ripete il ragionamento dell'[[electrical-effort]] per una porta diversa dall'invertitore, ad esempio una **NAND a due ingressi**. La porta è **dimensionata per avere $t_p$ simmetrici**, con una **$R_{eq}$ uguale a quella dell'invertitore ad area minima: $R_{eq} = R_o$** ([[dimensionamento-porte-complesse]]). Il ritardo diventa:

$$t_p = t_{p0}\cdot g\cdot h = t_{p0}\cdot f,\qquad f = g\cdot h$$

- **$t_{p0} = 0.69\,R_{eq}C_{go}$**, il ritardo intrinseco: **dipende solo dalla tecnologia**, $t_{p0} = FO4/4$.
- **$h$**, l'electrical effort: **dipende dal dimensionamento della gate e dal carico**, $h = C_L/C_{g,\text{nand}}$.
- **$g$**, l'**impegno logico** (*logical effort*): **dipende solo dalla funzione logica realizzata**. Per la NAND2 $C_{g,\text{nand}} = (4/3)C_{go}$, quindi $g = C_{g,\text{nand}}/C_{go} = 4/3$.
- **$f = g\cdot h$**: l'**impegno** (*effort*) **totale** dello stadio.

> 🧮 Formula chiave — definizione ([[Lez005-effort.pdf#page=7]]):
> **Il logical effort è il rapporto fra la capacità di ingresso della porta logica e la capacità di ingresso di un invertitore con la stessa resistenza equivalente della porta logica in esame.**
> $$g = \frac{C_{in,\text{porta}}}{C_{in,\text{invertitore con la stessa } R_{eq}}}\qquad\xrightarrow{\ \text{porta 1x: } R_{eq} = R_o\ }\qquad g = \frac{C_{g}}{C_{go}}$$

![[lez005-effort-p6-nand2-logical-effort.png]]
*Figura di [[Lez005-effort.pdf#page=6]]: NAND2 con PMOS A e B in parallelo ($2W_o$ ciascuno, verso $V_{dd}$) e NMOS A e B in serie ($2W_o$ ciascuno, verso massa). Accanto il calcolo di $C_{g,\text{nand}}$.*

## Formule

> 🧮 Formula chiave — ritardo di uno stadio ([[Lez005-effort.pdf#page=8]]):
> $$t_p = t_{p0}\cdot g\cdot h,\qquad h = \frac{C_L}{C_g},\qquad g = \frac{C_g}{C_{go}}$$

| Porta | Logical effort $g$ ([[Lez005-effort.pdf#page=8]]) | 🧩 Formula generale |
|---|---|---|
| INVERTER | 1 | — |
| NAND2 | 4/3 | NAND$n$: $(n+2)/3$ |
| NAND3 | 5/3 | |
| NOR2 | 5/3 | NOR$n$: $(2n+1)/3$ |
| NOR3 | 7/3 | |

![[lez005-effort-p8-tabella-g.png]]
*Figura di [[Lez005-effort.pdf#page=8]]: una NAND con capacità d'ingresso $C_g$ e carico $C_L$; $h = C_L/C_g$, $g = C_g/C_{go}$; tabella dei logical effort.*

| Simbolo | Significato | Unità |
|---|---|---|
| $C_g$ ($C_{in}$) | capacità d'ingresso della porta, **per un ingresso** | F |
| $C_{go}$ | capacità d'ingresso dell'invertitore minimo, $3W_oLC'_{ox}$ | F |
| $g$ | logical effort (di quell'ingresso) | — |
| $h$ | electrical effort | — |
| $f$ | effort dello stadio, $t_p/t_{p0}$ | — |

## Derivazioni

### Derivazione — $g_{NAND2} = 4/3$
**Fonte:** [[Lez005-effort.pdf#page=6]], [[Lez005-effort.pdf#page=7]]
**Si parte da:** NAND2 dimensionata con $R_{eq} = R_o$: NMOS in serie $2W_o$ (ciascuno $R_o/2$), PMOS in parallelo $2W_o$ ([[dimensionamento-porte-complesse]])
$$
\begin{aligned}
C_{g,\text{nand}} &= (2W_oL + 2W_oL)\,C'_{ox} = 4\,W_oLC'_{ox} && \text{l'ingresso A pilota 1 PMOS e 1 NMOS da } 2W_o\\
C_{go} &= 3\,W_oLC'_{ox} && \text{invertitore minimo}\\
C_{g,\text{nand}} &= \tfrac43\,C_{go} && \text{rapporto}\\
t_p &= 0.69\,R_{eq}\,C_L = 0.69\,R_{eq}\,C_{g,\text{nand}}\,\frac{C_L}{C_{g,\text{nand}}} && \text{moltiplico e divido per } C_{g,\text{nand}}\\
    &= (0.69\,R_{eq}C_{go})\,\frac{C_{g,\text{nand}}}{C_{go}}\,\frac{C_L}{C_{g,\text{nand}}} && \text{moltiplico e divido per } C_{go}\\
    &= t_{p0}\cdot g\cdot h && R_{eq} = R_o \Rightarrow 0.69R_{eq}C_{go} = t_{p0}
\end{aligned}
$$

### Derivazione — Gli altri valori della tabella
**Fonte:** [[Lez005-effort.pdf#page=8]] (valori senza calcolo)
> 🧩 Derivazione mia, con la regola del cammino peggiore della Lez004 ([[dimensionamento-porte-complesse]]): $n$ MOS in serie ⇒ NMOS $nW_o$, PMOS $2nW_o$; un MOS da solo ⇒ NMOS $W_o$, PMOS $2W_o$.

| Porta | PMOS (per ingresso) | NMOS (per ingresso) | $C_{in}$ in $W_oLC'_{ox}$ | $g = C_{in}/3$ |
|---|---|---|---|---|
| INV | $2W_o$ | $W_o$ | 3 | 1 |
| NAND2 | parallelo → $2W_o$ | 2 in serie → $2W_o$ | 4 | 4/3 |
| NAND3 | parallelo → $2W_o$ | 3 in serie → $3W_o$ | 5 | 5/3 |
| NOR2 | 2 in serie → $4W_o$ | parallelo → $W_o$ | 5 | 5/3 |
| NOR3 | 3 in serie → $6W_o$ | parallelo → $W_o$ | 7 | 7/3 |
| NAND$n$ | $2W_o$ | $nW_o$ | $n+2$ | $(n+2)/3$ |
| NOR$n$ | $2nW_o$ | $W_o$ | $2n+1$ | $(2n+1)/3$ |

**Sanity check:** tutti i valori coincidono con la tabella di p.8 ✓. Le NOR sono "più pesanti" delle NAND con lo stesso numero di ingressi, perché mettono in serie i PMOS, che sono già larghi il doppio.

![[schema-invertitore.svg]]
*🧩 Schema mio: invertitore di riferimento, PMOS $2W_o$ e NMOS $W_o$, $C_{in} = 3W_oLC'_{ox} = C_{go}$, $g = 1$ ([[Lez005-effort.pdf#page=3]]).*

![[schema-nand2.svg]]
*🧩 Schema mio della NAND2 di [[Lez005-effort.pdf#page=6]]: PDN serie ($2W_o$ + $2W_o$), PUN parallelo ($2W_o$ ciascuno). Ogni ingresso pilota $4W_o$ di gate ⇒ $g = 4/3$.*

![[schema-nand3.svg]]
*🧩 Schema mio della NAND3: tre NMOS in serie da $3W_o$, tre PMOS in parallelo da $2W_o$. Ogni ingresso: $5W_o$ ⇒ $g = 5/3$ ([[Lez005-effort.pdf#page=8]]).*

![[schema-nor2.svg]]
*🧩 Schema mio della NOR2 (anche negli appunti, [[lezione5_appunti_a_mano.pdf#page=1]]): due PMOS in serie da $4W_o$, due NMOS in parallelo da $W_o$. Ogni ingresso: $5W_o$ ⇒ $g = 5/3$.*

![[schema-nor3.svg]]
*🧩 Schema mio della NOR3: tre PMOS in serie da $6W_o$, tre NMOS in parallelo da $W_o$. Ogni ingresso: $7W_o$ ⇒ $g = 7/3$.*

![[lez005-appunti-p1-porte-dimensionate.png]]
*Appunti [[lezione5_appunti_a_mano.pdf#page=1]]: invertitore equivalente ($W_p = 2W_o$, $W_n = W_o$), NAND ($W_p = 2W_o$, con «4/3» annotato) e NOR a 2 ingressi ($2W_p = 4W_o$ in serie, $W_n = W_o$ in parallelo) con «$g = 5/3$ — logical effort».*

> ⚠️ Contraddizione (appunti vs slide): negli appunti gli NMOS in serie della NAND sono annotati «$2W_N = 4W_o$». Con $W_N = W_o$ (invertitore di riferimento) il valore corretto è $2W_N = 2W_o$, come in [[Lez005-effort.pdf#page=6]]. Anche il «4/3» scritto accanto alla stessa NAND lo conferma: con NMOS da $4W_o$ si avrebbe $g = (2+4)/3 = 2$.

### Derivazione — $g$ non dipende dal dimensionamento (il punto chiave)
**Fonte:** [[Lez005-effort.pdf#page=7]] («dipende solo dalla funzione logica realizzata»); appunti [[lezione5_appunti_a_mano.pdf#page=2]] («$g$ è indipendente dal dimensionamento; 3x: cambia la capacità in ingresso»; «$g$ è una caratteristica intrinseca del segnale»)
> 🧩 Dimostrazione mia, che rende esplicito ciò che slide e appunti affermano.

**Ipotesi:** una porta "1x" ha $R_{eq} = R_o$ e capacità d'ingresso $C_g = g\,C_{go}$. La si scala di un fattore $x$ (tutte le $W$ moltiplicate per $x$, con $L$ minima fissa).

**Passo 1 — cosa cambia con $x$.** Da $R\propto1/W$ ([[modello-switch-level]]) e $C_G = \sum W_iL_iC'_{ox}$ ([[capacita-di-carico]]):
$$R_{eq}(x) = \frac{R_o}{x},\qquad C_{in}(x) = x\,C_g = x\,g\,C_{go}$$

**Passo 2 — l'invertitore di riferimento.** La definizione chiede un invertitore **con la stessa resistenza** $R_o/x$: è l'invertitore scalato dello stesso $x$, con capacità d'ingresso $x\,C_{go}$.

**Passo 3 — il rapporto:**
$$
g(x) = \frac{C_{in,\text{porta}}(x)}{C_{in,\text{inv}}(x)} = \frac{x\,g\,C_{go}}{x\,C_{go}} = g \qquad\text{($x$ si semplifica)}
$$

**Passo 4 — il ritardo mantiene la stessa forma:**
$$
\begin{aligned}
t_p &= 0.69\,\frac{R_o}{x}\,C_L && \text{switch-level}\\
    &= 0.69\,R_oC_{go}\cdot\frac{x\,g\,C_{go}}{x\,C_{go}}\cdot\frac{C_L}{x\,g\,C_{go}} && \text{moltiplico e divido per } x\,gC_{go} \text{ e per } xC_{go}\\
    &= t_{p0}\cdot g\cdot h(x),\qquad h(x) = \frac{C_L}{x\,g\,C_{go}} = \frac{C_L}{C_{in}(x)} &&
\end{aligned}
$$
**Conclusione:** il sizing $x$ compare **solo in $h$**. $t_{p0}$ dipende solo dalla tecnologia, $g$ solo dalla **topologia** della porta (quanti MOS in serie, quanti ingressi collegati a ciascun gate), $h$ dal dimensionamento e dal carico.

**Perché $g$ dipende solo dalla topologia.** Per dare a una rete la stessa $R$ dell'invertitore, le larghezze sono fissate da **quanti MOS stanno in serie** sul cammino peggiore ($R/n$ ⇒ $nW_o$). Sono numeri della funzione logica, non del progettista. Scalare la porta moltiplica tutte le $W$ per lo stesso $x$: i **rapporti** tra le larghezze della porta e quelle dell'invertitore restano quelli.

![[schema-g-indipendente-sizing.svg]]
*🧩 Schema mio: invertitore e NAND2 in versione 1x (sopra) e 3x (sotto). Nel 3x tutte le $W$ triplicano, la $R$ scende a $R_o/3$ e la capacità d'ingresso della NAND passa da $4$ a $12\,W_oLC'_{ox}$. Ma l'invertitore con la stessa $R$ è il 3x, con $9\,W_oLC'_{ox}$: $g = 12/9 = 4/3$, come nell'1x.*

![[grafico-tp-vs-h-logical-effort.svg]]
*🧩 Grafico mio da $t_p = t_{p0}gh$ ([[Lez005-effort.pdf#page=8]]): per ogni porta $t_p/t_{p0}$ è una retta in $h$ di pendenza $g$. Cambiare il sizing sposta il punto **lungo** la retta, perché cambia $h$; per cambiare la pendenza bisogna cambiare la porta. Il punto $h = 4$ sulla retta dell'invertitore è il [[fo4]] = $4t_{p0}$.*

### Derivazione — $g$ per ingresso: cella carry e cella sum del full-adder
**Fonte:** [[Lez005-effort.pdf#page=13]], [[Lez005-effort.pdf#page=14]] (valori dati come «12/3», «6/3», «15/3»)
**Si parte da:** dimensionamento minimo delle celle della Lez004 ([[full-adder]]); per ogni ingresso si sommano le $W$ di **tutti** i gate collegati a quell'ingresso.

| Cella | Ingresso | PMOS | NMOS | Totale | $g$ |
|---|---|---|---|---|---|
| carry | A | $4W_o+4W_o$ | $2W_o+2W_o$ | $12W_o$ | 12/3 = **4** |
| carry | B | $4W_o+4W_o$ | $2W_o+2W_o$ | $12W_o$ | 12/3 = **4** |
| carry | C | $4W_o$ | $2W_o$ | $6W_o$ | 6/3 = **2** |
| sum | A (e B, C) | $4W_o+6W_o$ | $2W_o+3W_o$ | $15W_o$ | 15/3 = **5** |
| sum | $\overline{C_{out}}$ | $4W_o$ | $2W_o$ | $6W_o$ | 6/3 = **2** |

**Conclusione di p.13:** l'ingresso C ha il **logical effort minimo**: **è privilegiato rispetto ad A e B** (A e B compaiono due volte in ogni rete, C una volta sola).

![[schema-cella-carry.svg]]
*🧩 Schema mio della cella carry di [[Lez005-effort.pdf#page=13]] (topologia di [[Lez004-Richiami CMOS.pdf#page=32]]): PUN = [B–A in serie] ∥ [(A∥B) in serie a C], PDN = [A–B] ∥ [C in serie a (A∥B)]. Tutti gli NMOS $2W_o$, tutti i PMOS $4W_o$. Il MOS comandato da C è quello attaccato all'uscita in entrambe le reti.*

![[lez005-effort-p13-g-cella-carry.png]]
*Figura di [[Lez005-effort.pdf#page=13]]: cella carry con le larghezze e $g_A = g_B = 12/3 = 4$, $g_C = 6/3 = 2$; «logical effort minimo per C: l'ingresso C è privilegiato rispetto ad A e B».*

![[schema-cella-sum.svg]]
*🧩 Schema mio della cella sum di [[Lez005-effort.pdf#page=14]]: rami con 2 MOS in serie a $2W_o$/$4W_o$, ramo con 3 MOS in serie a $3W_o$/$6W_o$. $g_A = g_B = g_C = 15/3 = 5$, $g_{\overline{C_{out}}} = 6/3 = 2$.*

![[lez005-effort-p14-g-cella-sum.png]]
*Figura di [[Lez005-effort.pdf#page=14]]: cella sum con le larghezze; $g_A = g_B = g_C = 15/3 = 5$, $g_{\overline{COUT}} = 6/3 = 2$.*

## Spiegazione

### Cosa misura $g$: due letture equivalenti
> 🧩 Spiegazione mia, dalle formule di [[Lez005-effort.pdf#page=7]]

1. **A parità di resistenza** (porta 1x, $R_{eq} = R_o$): la porta pilota il suo carico **esattamente come un invertitore 1x**, perché $t_p = 0.69R_oC_L$ in entrambi i casi. Il prezzo sta **a monte**: la porta presenta al driver una capacità $g$ volte più grande. Per un singolo stadio 1x vale $g\cdot h = \frac{C_g}{C_{go}}\cdot\frac{C_L}{C_g} = \frac{C_L}{C_{go}}$: $g$ si semplifica. Conta quando si guarda il **cammino**, perché $C_g$ entra nell'$h$ dello stadio precedente ([[ritardo-su-un-cammino]]).
2. **A parità di capacità d'ingresso** ($C_{in} = C_{go}$): la porta va rimpicciolita di $1/g$, quindi $R_{eq} = g\,R_o$. Sullo stesso carico è **$g$ volte più lenta** dell'invertitore. Per questo $g$ si legge come «quanto è peggiore della porta più semplice nel produrre corrente, per unità di capacità d'ingresso».

**Numeri** (dati di [[Lez005-effort.pdf#page=9]]: $t_{p0}$ = 1.8 ps, $C_{go}$ = 0.36 fF), con $C_L$ = 4 fF:
- invertitore 1x: $h = 4/0.36 = 11.1$, $t_p = 1.8\cdot1\cdot11.1 = 20$ ps;
- NAND2 ridotta a $C_{in} = C_{go}$ (fattore 3/4): $h = 11.1$, $t_p = 1.8\cdot\tfrac43\cdot11.1 = 26.7$ ps, cioè $4/3$ volte più lenta.

### Esempio — NAND2 1x e 3x sullo stesso carico
> 🧩 Esempio mio, $C_L$ = 8 fF (il $C_2$ di [[Lez005-effort.pdf#page=9]])

| | $C_{in}$ | $g$ | $h = C_L/C_{in}$ | $f = gh$ | $t_p = f\,t_{p0}$ |
|---|---|---|---|---|---|
| NAND2 1x | $\tfrac43\cdot0.36$ = 0.48 fF | 4/3 | 16.7 | 22.2 | 40 ps |
| NAND2 3x | $3\cdot0.48$ = 1.44 fF | 4/3 | 5.56 | 7.41 | 13.3 ps |

$g$ è lo stesso: il sizing ha agito solo su $h$. Controllo con lo switch-level: $0.69\cdot7.1\,\text{k}\Omega\cdot8\,\text{fF} = 39$ ps per l'1x e un terzo, 13 ps, per il 3x ✓.

### Esempio — Porta complessa $Y = \overline{ABC + DE}$ (appunti)
> 📄 Fonte: [[lezione5_appunti_a_mano.pdf#page=2]]

Negli appunti la porta è dimensionata come equivalente all'invertitore minimo, «quello equivalente: $3C'_o$»:
- PDN: ramo A–B–C (3 in serie → $3W_o$) in parallelo al ramo D–E (2 in serie → $2W_o$);
- PUN: (D∥E) in serie a (A∥B∥C), cammino peggiore di 2 PMOS → $4W_o$ ciascuno.

$$
g_A = g_B = g_C = \frac{4+3}{3} = \frac73,\qquad g_D = g_E = \frac{4+2}{3} = \frac63 = 2
$$
Il 3 al denominatore è quello dell'invertitore equivalente. **Ogni ingresso ha il suo $g$**: «$g$ è una caratteristica intrinseca del segnale».

![[schema-porta-abc-de.svg]]
*🧩 Schema mio della porta degli appunti, con i calcoli di $C_{in}$ e $g$ per gli ingressi A e D.*

![[lez005-appunti-p2-porta-abc-de.png]]
*Appunti [[lezione5_appunti_a_mano.pdf#page=2]]: schema con le larghezze ($4W_o$ nei PMOS; $2W_o$ in D–E, $3W_o$ in A–B–C), $g_A = 7/3 = g_B = g_C$ («per l'invertitore equivalente è 3»), $g_D = g_E = 6/3 = 2$. A destra la porta come blocco 3x con ingresso A ($3\cdot g\,C_{go}$) e carico $C_L = C_{go}\cdot X$, la formula $t_p = t_{p0}\,h\,g$ e le note «$g$ è indipendente dal dimensionamento», «3x: cambia la capacità in ingresso».*

**Il blocco 3x degli appunti**, svolto per esteso (🧩):
$$
\begin{aligned}
\text{1x:}\quad C_{in,A} &= \tfrac73C_{go}, & h &= \frac{XC_{go}}{\tfrac73C_{go}} = \frac{3X}{7}, & t_p &= t_{p0}\cdot\tfrac73\cdot\tfrac{3X}{7} = t_{p0}\,X\\
\text{3x:}\quad C_{in,A} &= 3\cdot\tfrac73C_{go} = 7C_{go}, & h &= \frac{X}{7}, & t_p &= t_{p0}\cdot\tfrac73\cdot\tfrac X7 = t_{p0}\,\frac X3
\end{aligned}
$$
> ⚠️ Negli appunti compare $h = X/(7/3)$ e $t_p = t_{p0}\cdot X$: è il risultato della versione **1x**. Per il blocco **3x** disegnato, la capacità d'ingresso è 3 volte più grande, $h$ è 3 volte più piccolo e $t_p = t_{p0}X/3$. In entrambi i casi $g = 7/3$, che è proprio il messaggio della nota «$g$ è indipendente dal dimensionamento».

### Esempio — Ridurre il $g$ di un segnale: mettere in evidenza A
> 📄 Fonte: [[lezione5_appunti_a_mano.pdf#page=2]] («nella progettazione possiamo utilizzare strategie per ridurre la $g$ di un certo segnale di interesse rispetto agli altri»; «$\overline{AB+AC}$: metto in evidenza A per avvantaggiarla»)

🧩 Svolgimento mio con le regole di dimensionamento della Lez004:

| Forma | Topologia | MOS | $g_A$ | $g_B = g_C$ |
|---|---|---|---|---|
| $\overline{AB+AC}$ | PDN (A–B) ∥ (A–C), $2W_o$; PUN (A∥B) serie (A∥C), $4W_o$ | 8 | $(2+2+4+4)/3 = 4$ | $(2+4)/3 = 2$ |
| $\overline{A(B+C)}$ | PDN A serie (B∥C), $2W_o$; PUN A ∥ (B–C), A $2W_o$, B e C $4W_o$ | 6 | $(2+2)/3 = 4/3$ | $(2+4)/3 = 2$ |

Raccogliere A riduce $g_A$ **da 4 a 4/3**: A diventa un ingresso "leggero", adatto a un segnale critico. In più la porta ha 2 MOS in meno.

![[schema-fattorizzazione-a.svg]]
*🧩 Schemi miei: sopra la forma $\overline{AB+AC}$ (A compare in 4 MOS), sotto $\overline{A(B+C)}$ (A compare in 2 MOS). Stessa funzione logica, $g_A$ tre volte più piccolo.*

### Ingresso critico vicino all'uscita
> 📄 Fonte: [[lezione5_appunti_a_mano.pdf#page=1]] (full-adder con il cammino $C_{in}\to C_{out}$ cerchiato: «percorso critico, potremmo metterlo vicino all'uscita»), [[Lez005-effort.pdf#page=13]] (C privilegiato)

Nel full-adder il cammino critico è quello del riporto, da C a $C_{out}$ ([[addizionatore-ripple-carry]]). La cella carry favorisce C in due modi: ha $g_C = 2$ contro 4 di A e B, e il MOS comandato da C è quello **attaccato al nodo d'uscita** in entrambe le reti.
🧩 Motivo del secondo accorgimento, che va oltre il modello (le capacità interne sono trascurate, [[Lez005-effort.pdf#page=12]]): se C è l'ultimo segnale ad arrivare, i MOS comandati da A e B, già stabili, hanno già caricato o scaricato i nodi interni della serie. Quando C commuta resta da caricare solo il nodo d'uscita.

![[lez005-appunti-p1-percorso-critico.png]]
*Appunti [[lezione5_appunti_a_mano.pdf#page=1]]: blocco full-adder con ingressi A, B, $C_{in}$ e uscite $C_{out}$, S; il cammino $C_{in}\to C_{out}$ è cerchiato: «percorso critico, potremmo metterlo vicino all'uscita».*

![[lez005-appunti-p1-nand-g-h.png]]
*Appunti [[lezione5_appunti_a_mano.pdf#page=1]]: NAND2 ($2W_o$ ovunque) che pilota un invertitore; $t_p = 0.69R_oC_L = 0.69R_oC_{go}\,C_L/C_{go}$ e poi $t_p/t_{p0} = \frac{C_L}{C_{in,A}}\cdot\frac{C_{in,A}}{C_{go}}$ = electrical × logical effort, $f = gh$. Nota: «non è più uscita fratto ingresso, quella di ingresso è diversa». «Aumentando le dimensioni: $R_o/N$ e $C_{in}\cdot N$». In fondo: «calcolo del logical effort delle porte viste all'inizio».*

> 🎯 Esame: definire $g$ (rapporto di capacità d'ingresso a parità di $R$); ricavare $g$ di INV, NAND2/3, NOR2/3 dalle larghezze; dimostrare che $g$ non dipende dal dimensionamento; calcolare $g$ per ingresso in una porta complessa (carry, sum, $\overline{ABC+DE}$); spiegare come favorire un ingresso critico.

## Perché importa

$g$ è l'unico parametro che distingue le porte nel calcolo del ritardo: con $t_{p0}$ e $g$ tabellati, il ritardo di un cammino si scrive con soli rapporti di capacità ([[ritardo-su-un-cammino]]). Il prodotto dei $g$ lungo il cammino ($G$) è fissato dalla logica e limita il ritardo minimo ottenibile ([[effort-complessivo]], [[dimensionamento-ottimo]]).

## Connessioni

- [[electrical-effort]]: $t_p = t_{p0}h$ è il caso $g = 1$.
- [[dimensionamento-porte-complesse]]: fissa le larghezze da cui si calcola $g$.
- [[porte-cmos-complesse]]: la topologia determina $g$; fattorizzare la funzione cambia i $g$ dei singoli ingressi.
- [[full-adder]]: $g$ delle celle carry e sum.
- [[effort-complessivo]]: $G = \prod g_i$.

## Fonti

- [[electrical-logical-effort]], [[appunti-lezione-5]]
- [[Lez005-effort.pdf#page=6]], [[Lez005-effort.pdf#page=7]], [[Lez005-effort.pdf#page=8]], [[Lez005-effort.pdf#page=13]], [[Lez005-effort.pdf#page=14]]
- [[lezione5_appunti_a_mano.pdf#page=1]], [[lezione5_appunti_a_mano.pdf#page=2]]

_Aggiornato: 2026-09-28 — creazione da ingest Lez005-effort.pdf + appunti lezione 5_
