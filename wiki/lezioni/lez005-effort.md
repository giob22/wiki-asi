---
tipo: lezione
file_raw: "Lez005-effort.pdf"
lezione: 5
pagine: "1-40"
---

# Lezione 5 — Sistemi combinatori: electrical & logical effort

> PDF: [[Lez005-effort.pdf]]. Il numero stampato sulle slide coincide con la pagina del PDF. Gli appunti a mano della stessa lezione sono in [[lez005-appunti-a-mano]].

Il metodo dell'**electrical & logical effort** serve a due cose (p.2):
- **stimare con semplicità il ritardo** di un cammino fatto da più porte in cascata;
- trovare il **dimensionamento ottimo** delle porte del cammino, cioè quello che **minimizza il ritardo complessivo**.

Il punto di partenza è il modello switch-level della [[lez004-richiami-cmos|Lezione 4]]: $t_p = 0.69\,RC$.

---

## 1. Electrical effort e ritardo intrinseco (pp. 3–5)

### L'invertitore di riferimento (p.3)
- Si prende un **invertitore simmetrico** con l'NMOS di dimensione minima $W_o$ (e il PMOS $2W_o$). $R_o$ è la resistenza equivalente dei suoi MOS.
- $C_L$ è la capacità di carico totale: le porte a valle più le interconnessioni.
- La capacità d'ingresso dell'invertitore è quella dei due gate, $W_o$ e $2W_o$:
$$C_{go} = 3\,C'_{ox}W_oL$$

Il ritardo si scrive moltiplicando e dividendo per $C_{go}$:
$$t_p = 0.69\,R_o\,C_L = 0.69\,R_oC_{go}\cdot\frac{C_L}{C_{go}}$$

Si definiscono due grandezze:

> 🧮 $$t_{p0} = 0.69\,R_oC_{go}\quad\text{(ritardo intrinseco)},\qquad h = \frac{C_L}{C_{go}}\quad\text{(electrical effort)},\qquad t_p = h\,t_{p0}$$

![[lez005-effort-p3-electrical-effort-inverter.png]]
*p.3: l'invertitore minimo e il suo carico.*

### Che cosa sono $t_{p0}$ e $h$ (p.4)
- **$h$, electrical effort** (impegno elettrico): il rapporto fra la **capacità di carico** e la **capacità d'ingresso** della porta. Dice quanto la porta è «caricata» rispetto alle sue dimensioni.
- **$t_{p0}$, ritardo intrinseco:** il ritardo di un invertitore che ha come carico **un invertitore identico**, senza contare i fili ($h = 1$). È un **parametro caratteristico della tecnologia** e **non dipende da $W_o$**.
- Poiché il FO4 è il ritardo con 4 invertitori identici ($h = 4$):

> 🧮 $$t_{p0} = \frac{FO4}{4}$$

![[lez005-effort-p4-tp0-fo4.png]]
*p.4: $t_{p0}$ e il FO4.*

### Cosa succede ingrandendo la porta (p.5)
Si ingrandiscono i dispositivi dell'invertitore di un fattore $x$ (*sizing*):
- la resistenza diminuisce: $R_o \to R_o/x$;
- la capacità d'ingresso aumenta: $C_{go} \to x\,C_{go}$.

$$t_p = 0.69\,\frac{R_o}{x}\,C_L = 0.69\,\frac{R_o}{x}\,(x\,C_{go})\,\frac{C_L}{x\,C_{go}} = 0.69\,R_oC_{go}\,\frac{C_L}{C_{in}} = t_{p0}\,h$$

dove $C_{in} = x\,C_{go}$ è la nuova capacità d'ingresso.
- La formula **resta la stessa**.
- **$t_{p0}$ non dipende dal sizing**: è della tecnologia.
- **$h = C_L/C_{in}$ dipende dal sizing**, e **diminuisce** quando $x$ cresce. Ingrandire una porta la rende più veloce perché riduce il suo $h$, ma aumenta il carico di chi la pilota.

---

## 2. Logical effort (pp. 6–8)

### La NAND2 (p.6)
Si ripete il ragionamento per una porta diversa, la **NAND a due ingressi**.
- La porta è dimensionata per avere ritardi simmetrici e la **stessa resistenza dell'invertitore minimo**, $R_{eq} = R_o$:
  - i due NMOS sono **in serie**: ognuno deve avere $R_o/2$, quindi larghezza **$2W_o$**;
  - i due PMOS sono **in parallelo**: nel caso peggiore ne conduce uno solo, che deve avere $R_o$ da solo, quindi larghezza **$2W_o$**.
- Un ingresso della NAND pilota un NMOS e un PMOS, entrambi $2W_o$. La sua capacità d'ingresso è:
$$C_{g,nand} = (2W_oL + 2W_oL)\,C'_{ox} = 4\,W_oLC'_{ox}$$
- Nell'invertitore $C_{go} = 3\,W_oLC'_{ox}$, quindi:
$$C_{g,nand} = \tfrac43\,C_{go}$$

A parità di resistenza, la NAND presenta **più capacità** in ingresso dell'invertitore.

![[lez005-effort-p6-nand2-logical-effort.png]]
*p.6: la NAND2 dimensionata come l'invertitore minimo.*

### Il ritardo di una porta qualsiasi (p.7)
Si scrive il ritardo moltiplicando e dividendo per $C_{go}$ e per $C_{g,nand}$:
$$t_p = 0.69\,R_{eq}C_L = (0.69\,R_{eq}C_{go})\cdot\frac{C_{g,nand}}{C_{go}}\cdot\frac{C_L}{C_{g,nand}}$$

> 🧮 $$t_p = t_{p0}\cdot g\cdot h = t_{p0}\cdot f,\qquad f = g\,h$$

| Termine | Nome | Da cosa dipende |
|---|---|---|
| $t_{p0} = 0.69\,R_{eq}C_{go}$ | ritardo intrinseco | **solo dalla tecnologia**; $t_{p0} = FO4/4$ |
| $h = C_L/C_{g,nand}$ | electrical effort | dal **dimensionamento** della porta e dal **carico** |
| $g = C_{g,nand}/C_{go}$ | **logical effort** (impegno logico) | **solo dalla funzione logica**; per la NAND2 $g = 4/3$ |
| $f = g\,h$ | effort totale dello stadio | |

**Definizione:** il logical effort è il rapporto fra la **capacità d'ingresso della porta** e la **capacità d'ingresso di un invertitore** con la **stessa resistenza equivalente**. Misura quanto una porta è «peggiore» di un invertitore nel pilotare un carico: per dare la stessa corrente, presenta $g$ volte più capacità.

### La tabella (p.8)

| Porta | $g$ |
|---|---|
| Invertitore | 1 |
| NAND2 | 4/3 |
| NAND3 | 5/3 |
| NOR2 | 5/3 |
| NOR3 | 7/3 |

Da dove vengono i valori, con lo stesso ragionamento della NAND2:
- **NAND3:** 3 NMOS in serie da $3W_o$, PMOS da $2W_o$. Ogni ingresso vede $3 + 2 = 5$ unità: $g = 5/3$.
- **NOR2:** 2 PMOS in serie da $4W_o$, NMOS da $W_o$. Ogni ingresso vede $4 + 1 = 5$: $g = 5/3$.
- **NOR3:** 3 PMOS in serie da $6W_o$, NMOS da $W_o$. Ogni ingresso vede $6 + 1 = 7$: $g = 7/3$.

Le NOR hanno $g$ più alto delle NAND perché i PMOS in serie devono essere molto larghi.

![[lez005-effort-p8-tabella-g.png]]
*p.8: la tabella dei logical effort.*

---

## 3. Esempi numerici e limiti (pp. 9–12)

Si usano i dati della Lezione 4: $t_{p0} = FO4/4 = 1.8$ ps e $C_{go}$ = 0.36 fF.

### Esempio 1 (p.9)
Una NAND2 1x pilota, attraverso un filo $C_1$ = 2 fF, un invertitore 3x, che a sua volta pilota un filo $C_2$ = 8 fF.
- **Stadio 1 (NAND2 1x):** il carico è l'ingresso dell'invertitore 3x ($3C_{go}$) più il filo.
$$C_{L1} = 3 \times 0.36 + 2 = 3.1\ \text{fF},\qquad t_{p1} = t_{p0}\,g_1h_1 = t_{p0}\,\frac43\,\frac{C_{L1}}{\frac43C_{go}} = 1.8 \times 1.3 \times \frac{3.1}{0.48} = 15\ \text{ps}$$
- **Stadio 2 (invertitore 3x):** capacità d'ingresso $3C_{go}$ = 1.1 fF.
$$C_{L2} = C_2 = 8\ \text{fF},\qquad t_{p2} = t_{p0}\cdot1\cdot\frac{8}{1.1} = 13\ \text{ps}$$

### Esempio 2 (p.10)
Come l'esempio 1, ma il secondo stadio è una **NAND3 3x**, la cui capacità d'ingresso è $3 \cdot \frac53 C_{go} = 5\,C_{go}$.
- **Stadio 1:** il carico aumenta, perché la NAND3 presenta più capacità dell'invertitore.
$$C_{L1} = 5 \times 0.36 + 2 = 3.8\ \text{fF},\qquad t_{p1} = 1.8 \times 1.3 \times \frac{3.8}{0.48} = 18\ \text{ps}$$
- **Stadio 2:**
$$t_{p2} = t_{p0}\,\frac53\,\frac{8}{3\cdot\frac53\cdot0.36} = 1.8 \times \frac53 \times \frac{8}{1.1 \cdot \frac53} = 13\ \text{ps}$$

Il ritardo dello stadio 2 non cambia: il $g$ più alto della NAND3 è compensato dalla sua capacità d'ingresso più grande. Il prezzo lo paga lo **stadio 1**, che deve pilotare un carico maggiore.

![[lez005-effort-p10-esempio2.png]]
*p.10: l'esempio 2.*

### I limiti del metodo (pp. 11–12)
I risultati sono **molto approssimati**, per diversi motivi:
- si suppone che gli ingressi delle porte **cambino istantaneamente**, mentre hanno tempi di salita e discesa tutt'altro che trascurabili;
- si trascurano le **capacità parassite interne** delle porte, dovute alle diffusioni di source e drain.

![[lez005-effort-p12-capacita-interne.png]]
*p.12: le capacità interne delle porte, legate alle diffusioni, che il metodo trascura.*

---

## 4. Logical effort delle celle del full-adder (pp. 13–14)

Si usano le celle ottimizzate della Lezione 4, con il dimensionamento minimo. Il logical effort di un ingresso è la **somma delle larghezze dei gate** che quell'ingresso pilota, divisa per $3W_o$ (quella dell'invertitore minimo).

**Cella carry** ($C_{out} = c(a+b) + ab$; NMOS $2W_o$, PMOS $4W_o$):
- A e B pilotano due NMOS e due PMOS: $(2+2+4+4)/3 = 12/3$, quindi **$g_A = g_B = 4$**;
- C pilota un NMOS e un PMOS: $(2+4)/3 = 6/3$, quindi **$g_C = 2$**.

**L'ingresso C ha il logical effort minimo: è privilegiato** rispetto ad A e B.

![[lez005-effort-p13-g-cella-carry.png]]
*p.13: logical effort della cella carry.*

**Cella sum** ($S = \overline{C_{out}}(a+b+c) + abc$):
- A, B, C pilotano ciascuno un NMOS $2W_o$, un NMOS $3W_o$, un PMOS $4W_o$ e un PMOS $6W_o$: $15/3$, quindi **$g_A = g_B = g_C = 5$**;
- $\overline{C_{out}}$ pilota un NMOS $2W_o$ e un PMOS $4W_o$: **$g_{\overline{C_{out}}} = 6/3 = 2$**.

![[lez005-effort-p14-g-cella-sum.png]]
*p.14: logical effort della cella sum.*

---

## 5. Il ritardo su un cammino (p.15)

Il ritardo di un cammino è la **somma dei ritardi degli stadi**:

> 🧮 $$t_p = t_{p0}\sum_i h_i\,g_i = t_{p0}\sum_i f_i$$

**Esempio:** INV → NAND3 → NOR2 → INV, tutti 1x, con carico finale $5C_{go}$. Per ogni stadio $h$ è la capacità d'ingresso dello stadio successivo divisa per la propria:

| Stadio | $g$ | Carico | $C_{in}$ | $h$ | $f = gh$ |
|---|---|---|---|---|---|
| INV | 1 | NAND3: $\frac53C_{go}$ | $C_{go}$ | 5/3 | 5/3 |
| NAND3 | 5/3 | NOR2: $\frac53C_{go}$ | $\frac53C_{go}$ | 1 | 5/3 |
| NOR2 | 5/3 | INV: $C_{go}$ | $\frac53C_{go}$ | 3/5 | 1 |
| INV | 1 | $5C_{go}$ | $C_{go}$ | 5 | 5 |

$$T_p = t_{p0}\left[\tfrac53 + \tfrac53 + 1 + 5\right] = \tfrac{28}{3}\,t_{p0} = 9.33\,t_{p0}$$

![[lez005-effort-p15-ritardo-cammino.png]]
*p.15: il cammino e i suoi effort.*

---

## 6. Effort complessivo e dimensionamento ottimo (pp. 16–26)

### Il problema (pp. 16–17)
Nello stesso cammino, l'invertitore d'ingresso è minimo, mentre NAND3, NOR2 e l'invertitore d'uscita si possono ingrandire con fattori $X_2$, $X_3$, $X_4$. **Qual è il dimensionamento ottimo?**

Le capacità d'ingresso diventano $\frac53C_{go}X_2$, $\frac53C_{go}X_3$, $C_{go}X_4$, e gli effort:

| Stadio | $g$ | $h$ | $f$ |
|---|---|---|---|
| 1 | 1 | $\frac53X_2$ | $\frac53X_2$ |
| 2 | 5/3 | $X_3/X_2$ | $\frac53\,X_3/X_2$ |
| 3 | 5/3 | $\frac35\,X_4/X_3$ | $X_4/X_3$ |
| 4 | 1 | $5/X_4$ | $5/X_4$ |

$$t_p = t_{p0}\left[\tfrac53X_2 + \tfrac53\frac{X_3}{X_2} + \frac{X_4}{X_3} + \frac{5}{X_4}\right]$$

Bisogna minimizzare questa somma rispetto a $X_2$, $X_3$, $X_4$. **La somma non sembra facile da minimizzare.** Si vede invece che il **prodotto** degli effort si calcola facilmente, e che conoscerlo basta a trovare l'ottimo.

![[lez005-effort-p17-cammino-dimensionabile.png]]
*p.17: il cammino con i fattori di sizing.*

### Logical effort complessivo (pp. 18–19)

> 🧮 $$G = \prod_i g_i$$

Nell'esempio $G = 1 \cdot \frac53 \cdot \frac53 \cdot 1 = \frac{25}{9}$. Evidentemente **$G$ non dipende dal dimensionamento**: contiene solo le funzioni logiche.

### Electrical effort complessivo (pp. 20–21)

> 🧮 $$H = \prod_i h_i = \frac{C_{out}}{C_{in}}$$

Nell'esempio:
$$H = \tfrac53X_2 \cdot \frac{X_3}{X_2} \cdot \tfrac35\frac{X_4}{X_3} \cdot \frac{5}{X_4} = 5$$

Tutti i fattori di sizing **si semplificano**, perché ognuno compare una volta al numeratore (come carico dello stadio precedente) e una volta al denominatore (come capacità d'ingresso del proprio stadio). Resta il rapporto fra il **carico finale** $C_{out} = 5C_{go}$ e la **capacità d'ingresso del cammino** $C_{in} = C_{go}$. **Anche $H$ non dipende dal dimensionamento.**

![[lez005-effort-p21-H-cout-cin.png]]
*p.21: $H = C_{out}/C_{in}$.*

### Effort complessivo (p.22)

> 🧮 $$F = \prod_i f_i = \prod_i g_i\,h_i = G\,H$$

Anche **$F$ non dipende dal dimensionamento**, ed è **facilissimo da calcolare**. Nell'esempio $F = GH = \frac{25}{9} \cdot 5 = \frac{125}{9}$.

### Minimizzare la somma con il prodotto fisso (pp. 23–24)
Il ritardo da minimizzare è $T_p = t_{p0}\,(f_1 + f_2 + f_3 + f_4)$, e si sa che $f_1f_2f_3f_4 = F = 125/9$. Il problema diventa:

**minimizzare la somma di $n$ numeri sapendo che il loro prodotto è costante.**

La slide lo risolve con **tre numeri**: minimizzare $x + y + z$ con $xyz = K$.
1. Si ricava $z = K/(xy)$, quindi la funzione da minimizzare è $f(x,y) = x + y + \dfrac{K}{xy}$.
2. Si annullano le derivate:
$$\frac{\partial f}{\partial x} = 1 - \frac{K}{x^2y} = 0,\qquad \frac{\partial f}{\partial y} = 1 - \frac{K}{xy^2} = 0$$
3. Dalle due equazioni $x^2y = K$ e $xy^2 = K$, quindi $x = y$. Sostituendo, $x^3 = K$.
4. Risultato: $x = y = z = K^{1/3}$.

**L'ottimo si ha quando i valori sono tutti uguali.** In generale, per $N$ stadi:

> 🧮 $$f_{opt} = F^{1/N},\qquad T_{p,min} = N\,F^{1/N}\,t_{p0}$$

![[lez005-effort-p24-minimo-somma-prodotto.png]]
*p.24: il minimo della somma a prodotto fisso.*

### Il risultato sull'esempio (pp. 25–26)
$$f_{opt} = F^{1/4} = \left(\tfrac{125}{9}\right)^{1/4} = 1.93,\qquad T_p = t_{p0}\,(f_1 + f_2 + f_3 + f_4) = 4 \times 1.93\,t_{p0} = 7.72\,t_{p0}$$

Senza ottimizzare ($X_2 = X_3 = X_4 = 1$) il ritardo era $9.33\,t_{p0}$.

> ⚠️ La slide di p.25 scrive «avevamo inizialmente $T_p = 9.93\,t_{p0}$»: il valore calcolato a p.15 è **9.33**.

**Con il dimensionamento ottimo tutti gli stadi hanno lo stesso effort, quindi lo stesso ritardo.**

I fattori di sizing si ricavano imponendo che ogni $f_i$ valga 1.93 (p.26):
- $f_1 = \frac53X_2 = 1.93$, quindi $X_2 = 1.16$;
- $f_2 = \frac53\,X_3/X_2 = 1.93$, quindi $X_3 = 1.34$;
- $f_3 = X_4/X_3 = 1.93$, quindi $X_4 = 2.59$;
- verifica con l'ultimo stadio: $f_4 = 5/X_4 = 5/2.59 = 1.93$.

Le porte crescono andando verso il carico grande.

![[lez005-effort-p26-ottimo-x.png]]
*p.26: i fattori di sizing ottimi.*

---

## 7. L'addizionatore ripple-carry (pp. 27–32)

### Come funziona (pp. 27–29)
- Si vogliono sommare due numeri binari $A$ e $B$ di $n$ bit. Esistono diverse architetture di addizionatori: alcune semplici, altre più complicate ma più veloci.
- La tecnica **più semplice, ma anche più lenta**, somma le cifre **una alla volta**, **propagando il riporto** da una cifra alla successiva, come nella somma in colonna.
- In hardware è l'addizionatore a propagazione del riporto (*carry ripple*): **$n$ full-adder in cascata**, con il riporto uscente di ognuno che entra nel successivo.
- Ogni full-adder (Lezione 4) ha due porte complesse che calcolano $\overline{C_{out}}$ e $\overline S$ da $A_i$, $B_i$, $C_i$, e due invertitori che danno $C_{out}$ e $S$.
- **Il ritardo complessivo è $n$ volte il ritardo $c \to C_{out}$** del full-adder: il riporto deve attraversare tutte le celle.
- **Obiettivo:** dimensionare in modo ottimo la **cella carry** e il suo invertitore, per minimizzare il ritardo fra riporto entrante e riporto uscente.

![[lez005-effort-p27-somma-binaria.png]]
*p.27: la somma in colonna con il riporto.*

![[lez005-effort-p29-ripple-cascata.png]]
*p.29: la cascata di full-adder, con $C_0 = 0$.*

### Il dimensionamento della cella carry (pp. 30–32)
- La cella carry ha tutte le larghezze moltiplicate per un fattore $X_c$ (NMOS $2W_oX_c$, PMOS $4W_oX_c$). Con $X_c = 1$ ha la stessa resistenza di un invertitore minimo.
- L'invertitore d'uscita ha fattore $X_i$ (NMOS $W_oX_i$, PMOS $2W_oX_i$). Con $X_i = 1$ è minimo.
- Logical effort: **$g_{carry} = 2$** (l'ingresso C), **$g_{inv} = 1$**.

Si ha la cascata di **due celle che si ripete** a ogni bit. Si trascurano, per semplicità, le capacità dei fili e quelle della cella sum.

| Stadio | $g$ | Capacità d'ingresso | Carico | $h$ | $f$ |
|---|---|---|---|---|---|
| cella carry (ingresso C) | 2 | $2C_{go}X_c$ | invertitore: $C_{go}X_i$ | $X_i/(2X_c)$ | $X_i/X_c$ |
| invertitore | 1 | $C_{go}X_i$ | ingresso C della cella successiva: $2C_{go}X_c$ | $2X_c/X_i$ | $2X_c/X_i$ |

Per un bit:
$$G = g_{carry}\,g_{inv} = 2,\qquad H = \frac{C_{output}}{C_{input}} = \frac{2C_{go}X_c}{2C_{go}X_c} = 1,\qquad F = GH = 2$$

Con $n = 2$ stadi per bit:

> 🧮 $$f_{opt} = F^{1/n} = \sqrt2,\qquad T_{min} = n\,F^{1/n}\,t_{p0} = 2\sqrt2\,t_{p0}\ \text{per bit}$$

Imponendo $f_{carry} = X_i/X_c = \sqrt2$:

> 🧮 $$X_i = \sqrt2\,X_c$$

**L'invertitore deve essere $\sqrt2$ volte più grande della cella carry.** Conta solo il **rapporto** fra i due: il valore assoluto di $X_c$ non entra nel ritardo del riporto.

![[lez005-effort-p31-carry-h-g-f.png]]
*p.31: la cella che si ripete, con $g$, $h$, $f$ dei due stadi.*

![[lez005-effort-p32-carry-xi-xc.png]]
*p.32: $X_i = \sqrt2\,X_c$.*

---

## 8. Cammini con diramazioni o capacità aggiuntive (pp. 33–40)

### Quando $H = C_{out}/C_{in}$ non vale (pp. 33–35)
Le formule
$$G = \prod g_i,\qquad H = \frac{C_{out}}{C_{in}},\qquad F = G\,\frac{C_{out}}{C_{in}},\qquad f_i = F^{1/n}$$
valgono solo per un cammino «pulito». **La relazione $H = C_{out}/C_{in}$ NON vale** se il cammino ha **diramazioni** o **capacità aggiuntive** dei fili, oltre a quelle delle porte.

**Esempio (p.34):** lo stesso cammino di prima, con un filo di $3C_{go}$ all'uscita della NAND3 e uno di $2C_{go}$ all'uscita della NOR2. Gli effort diventano:
$$h_2 = \frac{\frac53C_{go}X_3 + 3C_{go}}{\frac53C_{go}X_2},\qquad h_3 = \frac{C_{go}X_4 + 2C_{go}}{\frac53C_{go}X_3}$$

Moltiplicando gli $h_i$, i fattori di sizing **non si semplificano più**: al numeratore ci sono $\frac53X_3 + 3$ e $X_4 + 2$ invece di $\frac53X_3$ e $X_4$.
$$H = \tfrac53X_2 \cdot \frac{\frac53X_3 + 3}{\frac53X_2} \cdot \frac{X_4 + 2}{\frac53X_3} \cdot \frac{5}{X_4} \neq 5$$

**$H$ dipende dal dimensionamento**, quindi anche $F$: non si può più usare la scorciatoia $f_{opt} = F^{1/N}$.

![[lez005-effort-p35-h-non-vale.png]]
*p.35: con i fili $H$ non è più $C_{out}/C_{in}$.*

### Soluzione numerica (pp. 36–37)
Si scrive il ritardo e lo si **minimizza numericamente**:
$$\frac{t_p}{t_{p0}} = \tfrac53X_2 + \frac{\frac53X_3 + 3}{X_2} + \frac{X_4 + 2}{X_3} + \frac{5}{X_4} = \min!$$

La slide usa la funzione `fminsearch` di MATLAB, partendo da $X = [1\ 1\ 1]$. Il risultato:
- $X_2 = 2.117$, $X_3 = 2.682$, $X_4 = 3.662$;
- $f_1 = 3.53$, $f_2 = 3.53$, $f_3 = 2.11$, $f_4 = 1.37$.

**Gli effort all'ottimo non sono più tutti uguali.**

![[lez005-effort-p37-fminsearch-fili.png]]
*p.37: la funzione MATLAB e il risultato di `fminsearch`.*

### Il caso generale: reconvergent fanout (pp. 38–40)
Il metodo si estende a sistemi più complessi, in cui **più cammini si diramano e poi si ricongiungono** (*reconvergent fanout*).

**Il circuito (p.38):**
- un invertitore minimo pilota **due** porte: una NAND2 ($x_2$) e una NOR2 ($x_3$);
- le loro uscite entrano, insieme a un terzo ingresso, in una **NOR3** ($x_4$);
- la NOR3 ha sull'uscita una capacità $c_4 = 10$ e un invertitore ($x_5$), che pilota $c_5 = 12$.

**Gli effort (p.39):**
- **stadio 1:** l'invertitore pilota **entrambe** le porte, quindi il suo carico è la somma delle due capacità d'ingresso: $f_1 = 1 \cdot \left(\frac43x_2 + \frac53x_3\right)$;
- **stadio 2:** $f_2 = \frac43 \cdot \dfrac{\frac73x_4}{\frac43x_2}$, la NAND2 pilota un ingresso della NOR3;
- **stadio 3:** $f_3 = \frac53 \cdot \dfrac{\frac73x_4}{\frac53x_3}$, la NOR2 pilota un altro ingresso della NOR3;
- **stadio 4:** $f_4 = \frac73 \cdot \dfrac{10 + x_5}{\frac73x_4}$;
- **stadio 5:** $f_5 = 12/x_5$.

I rami 2 e 3 lavorano **in parallelo**: la NOR3 commuta quando arriva il segnale **più lento**. Il ritardo da minimizzare è quindi:

> 🧮 $$f_1 + \max(f_2, f_3) + f_4 + f_5$$

**Il risultato (p.40):** con `fminsearch` partendo da $[1\ 1\ 1\ 1]$:
- $x_2 = 1.6186$, $x_3 = 1.6186$, $x_4 = 3.3686$, $x_5 = 6.3577$;
- **$d_{opt} = 16.45$** (in unità di $t_{p0}$).

![[lez005-effort-p38-reconvergent-fanout.png]]
*p.38: il circuito con diramazione e ricongiungimento.*

![[lez005-effort-p40-reconvergent-ottimo.png]]
*p.40: la funzione MATLAB con il `max` e il risultato ottimo.*

---

## Domande da esame

- $t_p = t_{p0}h$ per l'invertitore; significato di $t_{p0}$ e di $h$; $t_{p0} = FO4/4$; effetto del sizing.
- $t_p = t_{p0}gh$: definizione di logical effort; ricavare $g$ della NAND2 e delle altre porte; la tabella.
- Gli esempi numerici e i limiti del metodo.
- Logical effort delle celle carry e sum; perché l'ingresso C è privilegiato.
- Ritardo di un cammino: $t_p = t_{p0}\sum f_i$.
- $G$, $H$, $F$: definizioni e perché non dipendono dal dimensionamento.
- Dimensionamento ottimo: minimizzare la somma a prodotto fisso; $f_{opt} = F^{1/N}$; ricavare i fattori di sizing.
- Ripple-carry: ritardo $n$ volte quello della cella; $X_i = \sqrt2\,X_c$; $T_{min} = 2\sqrt2\,t_{p0}$ per bit.
- Perché con fili o diramazioni $H \neq C_{out}/C_{in}$; impostare la minimizzazione numerica; reconvergent fanout con il $\max$.

_Aggiornato: 2026-10-10 — file unico per il PDF_
