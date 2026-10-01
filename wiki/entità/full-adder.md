---
tipo: entità
categoria: architettura
---

# Full-adder (addizionatore elementare) in CMOS

## Cos'è

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=29]]

L'**addizionatore elementare** (*full-adder*) si usa **molto frequentemente** per realizzare **funzioni aritmetiche** (sommatori, moltiplicatori, ecc.).
- **Ingressi:** tre bit $a$, $b$, $c$. **Uscite:** $C_{out}$ (**riporto**) ed $s$ (**somma**).
- **Considerando i tre ingressi come numeri binari, le due uscite rappresentano la somma dei tre ingressi**: **$s$ ha peso unitario e $C_{out}$ ha peso 2**, cioè $a+b+c = 2\,C_{out} + s$.
- Esempio della slide: $c = 1$, $b = 0$, $a = 1$. La somma dei tre ingressi è 2, che in binario si scrive 10, quindi $C_{out} = 1$, $s = 0$.

![[lez004-cmos-p29-full-adder-tabella.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=29]]: simbolo (un cerchio con ⊕, ingressi $a$, $b$, $c$, uscite $c_{out}$ e $s$) e tabella di verità, riportata sotto. La stessa tabella è ripetuta a [[Lez004-Richiami CMOS.pdf#page=30]].*

| $c$ | $b$ | $a$ | $C_{out}$ | $s$ | 🧩 $a+b+c$ |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 | 0 | 2 |
| 1 | 0 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 1 | 0 | 2 |
| 1 | 1 | 0 | 1 | 0 | 2 |
| 1 | 1 | 1 | 1 | 1 | 3 |

## Funzioni logiche

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=30]]

> 🧮 Formula chiave:
> $$C_{out} = ab+ac+bc = c\,(a+b)+ab$$
> $$S = a\oplus b\oplus c = a\,\overline b\,\overline c+\overline a\,b\,\overline c+\overline a\,\overline b\,c+a\,b\,c$$
> $$S = \overline{C_{out}}\,(a+b+c)+a\,b\,c$$

- **$C_{out}$ si realizza efficacemente con una porta AND-OR-INVERT seguita da un invertitore** ([[porte-cmos-complesse]]).
- **$s$ è l'OR esclusivo (XOR) degli ingressi e non è realizzabile facilmente in CMOS.** Conviene esprimerla **sfruttando $C_{out}$** con la terza formula.

### Derivazione — $C_{out}$
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=30]] («dalla tabella di verità otteniamo immediatamente»)
> 🧩 Passaggi espliciti

1. Dalla tabella, $C_{out} = 1$ nelle righe con **almeno due** ingressi a 1: $\overline a bc$, $a\overline bc$, $ab\overline c$, $abc$ (funzione di **maggioranza**).
2. Ogni coppia di ingressi a 1 basta, qualunque sia il terzo: $C_{out} = ab + ac + bc$. Per esempio $ab = ab\overline c + abc$ copre due righe.
3. Raccolgo $c$ negli ultimi due termini: $ac+bc = c(a+b)$, quindi $C_{out} = c(a+b)+ab$.

### Derivazione — $S$ come somma di mintermini
Dalla tabella, $s = 1$ nelle righe con **un numero dispari** di 1: tre righe con un solo 1 ($a\overline b\overline c$, $\overline ab\overline c$, $\overline a\overline bc$) e la riga $abc$. La somma dei quattro mintermini è la formula di p.30 ed è per definizione $a\oplus b\oplus c$.

### Derivazione — $S = \overline{C_{out}}(a+b+c)+abc$
**Fonte:** [[Lez004-Richiami CMOS.pdf#page=30]] (data senza verifica)
> 🧩 Verifica per casi, secondo il numero $k$ di ingressi a 1

| $k$ | $C_{out}$ | $\overline{C_{out}}(a+b+c)$ | $abc$ | $S$ calcolata | $s$ dalla tabella |
|---|---|---|---|---|---|
| 0 | 0 | $1\cdot0 = 0$ | 0 | 0 | 0 ✓ |
| 1 | 0 | $1\cdot1 = 1$ | 0 | 1 | 1 ✓ |
| 2 | 1 | $0$ | 0 | 0 | 0 ✓ |
| 3 | 1 | $0$ | 1 | 1 | 1 ✓ |

Idea: $\overline{C_{out}}$ significa "al più un 1". Con $(a+b+c)$ seleziona il caso "esattamente un 1"; il termine $abc$ aggiunge il caso "tre 1". Sono esattamente i casi dispari.

## Cella del riporto $\overline{C_{out}}$

### Schema di partenza
> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=31]]

![[lez004-cmos-p31-cout-originale.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=31]]: porta AOI per $\overline{C_{out}}$ ottenuta con le regole di [[porte-cmos-complesse]], più l'invertitore finale che dà $C_{out}$ (a destra). PDN: ramo NMOS A in serie a B, in parallelo al ramo NMOS C in serie al parallelo (A ‖ B). PUN: parallelo PMOS (A ‖ B) verso $V_{DD}$, in serie al parallelo tra PMOS C e la serie PMOS A–B. Una linea azzurra tratteggiata evidenzia la rete formata dal parallelo A ‖ B in alto e dalla serie A–B.*

🧩 Topologia ricavata con le regole: $C_{out} = ab + c(a+b)$ ⇒ PDN = [A serie B] ‖ [C serie (A ‖ B)]. La PUN duale è [A ‖ B] serie [C ‖ (A serie B)]. Il cammino A(alto)–A–B ha **tre PMOS in serie**.

**Semplificazione** (p.31): la rete evidenziata **conduce quando A = 0 e inoltre B = 0**. In questo caso **il parallelo dei due PMOS comandati da A e B è in conduzione**, quindi la serie A–B si può collegare **direttamente** a $V_{DD}$, saltando il parallelo in alto.
🧩 Perché la funzione non cambia: la serie A–B conduce solo se A = B = 0, e in quella condizione il parallelo A ‖ B è comunque chiuso. Collegare la serie a monte o a valle del parallelo non cambia quando la PUN conduce.

### Schema ottimizzato e dimensionamento
> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=32]]

- **Le reti di pull-up e pull-down sono identiche** (stessa topologia) e c'è **un numero massimo di due dispositivi in serie** (lo schema originario prevedeva **tre PMOS in serie**).
- La figura riporta il **dimensionamento minimo** della gate: tutti gli NMOS $2W_o$, tutti i PMOS $4W_o$.

![[lez004-cmos-p32-cout-ottimizzato.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=32]]: PUN = [PMOS A ‖ B ($4W_o$ ciascuno)] in serie a PMOS C ($4W_o$), in parallelo alla serie PMOS A–B ($4W_o$) collegata direttamente a $V_{DD}$. PDN = [NMOS A in serie a B] in parallelo a [NMOS C in serie a (A ‖ B)], tutti $2W_o$. A destra l'invertitore che dà $C_{out}$ (dimensioni non indicate).*

🧩 Derivazione delle larghezze ([[dimensionamento-porte-complesse]]): cammino peggiore = 2 MOS in serie in entrambe le reti ⇒ ogni MOS $R/2$ ⇒ NMOS $2\cdot W_o = 2W_o$, PMOS $2\cdot2W_o = 4W_o$. La porta equivale a un invertitore 1x.

🧩 **Perché la PUN può avere la stessa forma della PDN.** La PUN deve realizzare $\overline{C_{out}}$ con i letterali negati. La maggioranza è **autoduale**: $\overline{C_{out}(a,b,c)} = C_{out}(\overline a,\overline b,\overline c) = \overline a\,\overline b+\overline c(\overline a+\overline b)$. È la stessa espressione della PDN con i letterali negati, quindi la stessa topologia di PMOS.

## Cella della somma $\overline S$

### Schema di partenza
> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=33]]

![[lez004-cmos-p33-somma-originale.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=33]]: porta per $\overline S$ con invertitore finale ($S$, a destra). PDN: NMOS $\overline{C_{out}}$ in serie al parallelo di NMOS A, B, C, in parallelo alla serie NMOS A–B–C. PUN: parallelo PMOS A ‖ B ‖ C verso $V_{DD}$, in serie al parallelo tra PMOS $\overline{C_{out}}$ e la serie PMOS C–B–A. Una linea punteggiata evidenzia il parallelo A ‖ B ‖ C e la serie C–B–A.*

🧩 Topologia: $S = \overline{C_{out}}(a+b+c)+abc$ ⇒ PDN = [$\overline{C_{out}}$ serie (A ‖ B ‖ C)] ‖ [A serie B serie C]. PUN duale = [A ‖ B ‖ C] serie [$\overline{C_{out}}$ ‖ (A serie B serie C)]: **quattro PMOS in serie** nel cammino peggiore.

**Semplificazione** (p.33): **la rete evidenziata conduce quando A, B, C sono 0.** In questo caso **il parallelo dei PMOS comandati da A, B, C è sempre in conduzione**: questa osservazione consente di semplificare la gate (la serie C–B–A si collega direttamente a $V_{DD}$, stesso ragionamento del riporto).

### Cella somma ottimizzata e dimensionamento
> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=34]]

- **Le reti di pull-up e pull-down sono identiche** e c'è **un numero massimo di tre dispositivi in serie** (lo schema originario prevedeva **4 PMOS in serie**).
- La figura riporta il **dimensionamento minimo** della gate.

![[lez004-cmos-p34-somma-ottimizzata.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=34]]: PUN = [PMOS A ‖ B ‖ C ($4W_o$) in serie a PMOS $\overline{C_{out}}$ ($4W_o$)] in parallelo alla serie PMOS C–B–A ($6W_o$ ciascuno) collegata a $V_{DD}$. PDN = [NMOS $\overline{C_{out}}$ ($2W_o$) in serie a NMOS A ‖ B ‖ C ($2W_o$)] in parallelo alla serie NMOS A–B–C ($3W_o$ ciascuno). A destra l'invertitore che dà $S$.*

🧩 Derivazione delle larghezze ([[dimensionamento-porte-complesse]]):

| Ramo | MOS in serie $n$ | Resistenza per MOS | NMOS ($nW_o$) | PMOS ($2nW_o$) |
|---|---|---|---|---|
| $\overline{C_{out}}$ + (A‖B‖C) | 2 | $R/2$ | $2W_o$ | $4W_o$ |
| A–B–C | 3 | $R/3$ | $3W_o$ | $6W_o$ |

Nel parallelo A ‖ B ‖ C nel caso peggiore conduce un solo MOS, quindi ciascuno va dimensionato per $R/2$ da solo.

🧩 La forma identica della PUN si spiega come per il riporto: anche la somma (XOR di tre variabili) è autoduale, $\overline{S(a,b,c)} = S(\overline a,\overline b,\overline c)$, e $\overline{C_{out}}$ si trasforma in $C_{out}$, che è il segnale che accende il PMOS comandato da $\overline{C_{out}}$.

## Schema a porte e rappresentazione a blocchi

> 📄 Fonte: [[Lez004-Richiami CMOS.pdf#page=35]], [[Lez004-Richiami CMOS.pdf#page=36]]

Il full-adder è realizzato come **«AOI + inverter»** due volte: una porta complessa per $\overline{C_{out}}$ seguita da un invertitore, e una porta complessa per $\overline S$ che usa $\overline{C_{out}}$, seguita da un invertitore.

![[lez004-cmos-p35-full-adder-porte.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=35]]: equivalente a porte. Sopra: OR(A, B) → AND con C → NOR con AND(A, B) ⇒ $\overline{C_{out}}$ → invertitore → $C_{out}$. Sotto: OR(A, B, C) → AND con $\overline{C_{out}}$ → NOR con AND(A, B, C) ⇒ $\overline S$ → invertitore → $S$. Accanto le formule $C_{out} = c(a+b)+ab$, $S = \overline{C_{out}}(a+b+c)+abc$ e la scritta «AOI + inverter».*

![[lez004-cmos-p36-full-adder-blocchi.png]]
*Figura di [[Lez004-Richiami CMOS.pdf#page=36]]: lo schema a porte (in piccolo) si trasforma nella **rappresentazione semplificata**: un blocco con ingressi A, B, C e uscita $\overline{C_{out}}$ (seguito da un invertitore → $C_{out}$), e un secondo blocco con ingressi $\overline{C_{out}}$, A, B, C e uscita $\overline S$ (seguito da un invertitore → $S$).*

🧩 Conteggio dei transistori dalle figure: cella del riporto 5 NMOS + 5 PMOS = 10, cella della somma 7 + 7 = 14, più due invertitori (4): **28 transistori** in tutto.

## Logical effort delle celle (Lez005)

> 📄 Fonte: [[Lez005-effort.pdf#page=13]], [[Lez005-effort.pdf#page=14]]

Con il dimensionamento minimo di sopra, il logical effort di ogni ingresso è la somma delle larghezze dei gate collegati, divisa per $3W_o$ (l'invertitore minimo, [[logical-effort]]):

| Cella | $g_A$ | $g_B$ | $g_C$ | $g_{\overline{C_{out}}}$ |
|---|---|---|---|---|
| carry | 12/3 = 4 | 12/3 = 4 | 6/3 = **2** | — |
| sum | 15/3 = 5 | 15/3 = 5 | 15/3 = 5 | 6/3 = 2 |

- Nella cella carry **l'ingresso C è privilegiato** rispetto ad A e B: ha il logical effort minimo. È l'ingresso del riporto entrante, cioè del cammino critico dell'[[addizionatore-ripple-carry]].
- Negli appunti di lezione il cammino $C_{in}\to C_{out}$ è indicato come «percorso critico», da mettere «vicino all'uscita» ([[lezione5_appunti_a_mano.pdf#page=1]]). Nella cella carry il MOS comandato da C è infatti quello collegato al nodo d'uscita.

![[schema-cella-carry.svg]]
*🧩 Schema mio della cella carry con larghezze e calcolo di $g_A$, $g_B$, $g_C$.*

![[schema-cella-sum.svg]]
*🧩 Schema mio della cella sum con larghezze e calcolo di $g_A$ e $g_{\overline{C_{out}}}$.*

## Come si usa nel corso

È l'esempio completo che mette insieme tutta la lezione: funzione logica → porte complesse ([[porte-cmos-complesse]]) → semplificazione per ridurre i MOS in serie → dimensionamento sul caso peggiore ([[dimensionamento-porte-complesse]]). Serve come blocco base per sommatori e moltiplicatori (p.29). Nella Lez005 diventa la cella del ripple-carry, dimensionata con il metodo a effort ([[addizionatore-ripple-carry]]).

> 🎯 Esame: tabella di verità e funzioni $C_{out}$, $S$; perché si usa $S = \overline{C_{out}}(a+b+c)+abc$; disegnare le celle ottimizzate, spiegare la semplificazione (rete che conduce solo con ingressi a 0) e ricavare le $W$ minime.

## Link ai concetti correlati

- [[porte-cmos-complesse]]: sintesi di PDN/PUN.
- [[dimensionamento-porte-complesse]]: regola del cammino peggiore.
- [[invertitore-cmos]]: invertitori finali e fattore 2 del PMOS.
- [[sintesi-dimensionamento-porte-cmos]]: esercizi (casi 3 e 4).
- [[logical-effort]], [[addizionatore-ripple-carry]]: logical effort delle celle e dimensionamento del cammino del riporto (Lez005).

## Fonti

- [[richiami-logiche-cmos]]
- [[Lez004-Richiami CMOS.pdf#page=29]] – [[Lez004-Richiami CMOS.pdf#page=36]]
- [[electrical-logical-effort]]: [[Lez005-effort.pdf#page=13]], [[Lez005-effort.pdf#page=14]]; appunti [[lezione5_appunti_a_mano.pdf#page=1]]

_Aggiornato: 2026-09-24 — creazione da ingest Lez004-Richiami CMOS.pdf_
_Aggiornato: 2026-09-28 — logical effort delle celle (Lez005) e percorso critico dagli appunti_
