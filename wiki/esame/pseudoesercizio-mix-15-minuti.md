---
tipo: esercizio
argomento: un solo pseudoesercizio da 15 minuti che mescola le cinque tipologie della prima prova intercorso (porta complessa, cammino con dimensionamento ottimo, filo con Elmore, ripetitori) per ripassare le formule
difficoltà: bassa
---

# Pseudoesercizio mix — 15 minuti

Un **solo esercizio**, facile, in quattro punti, che tocca in sequenza le formule della prima prova: **porta complessa e logical effort**, **dimensionamento ottimo di un cammino**, **Elmore con un filo**, **ripetitori**. Serve a riprendere in mano le formule, non a fare fatica: i numeri sono scelti perché i conti vengano puliti. Prima la **traccia** (da svolgere con il cronometro: 15 minuti), poi la **soluzione** con tutti i passaggi.

> 🧩 Esercizio e numeri sono inventati da me sul modello della prima prova ([[prima-prova-intercorso]]): **non vengono da un PDF del corso**. Le formule sono quelle del corso, con il link alla pagina accanto a ogni uso. Tutti i risultati numerici sono stati ricalcolati con uno script.

**Convenzioni** (quelle del corso, come nelle serie [[pseudoesercizi-prima-prova]], [[pseudoesercizi-prima-prova-2]] e [[pseudoesercizi-prima-prova-3]], con rapporto NMOS/PMOS pari a 2):

- invertitore di riferimento: NMOS $W_o$, PMOS $2W_o$ (perché $I_{sat,n}/I_{sat,p}=2$), resistenza di uscita $R_o$, capacità d'ingresso $C_{go}=3\,C_0$ → [[Lez005-effort.pdf#page=3]], [[Lez005-effort.pdf#page=7]];
- una cella «$k\times$» ha $C_{in}=k\,g\,C_{go}$ e resistenza di uscita $R_o/k$; $g=C_{in}/C_{go}$ → [[Lez005-effort.pdf#page=7]];
- $t_p=t_{p0}\sum_i f_i$ con $f_i=g_ih_i$ e $t_{p0}=0.69\,R_oC_{go}$, trascurando la capacità parassita di uscita → [[Lez005-effort.pdf#page=15]];
- fili: $R=r\,L$, $C=c\,L$, modello a π, $R_T$ trascurabile se $\lesssim20\,\%$ di $R_{driver}$ → [[ripasso-porte-ritardi-memorie-interconnessioni]] §20.

| Punto | Tipologia | Tempo |
|---|---|---|
| 1 | A — porta complessa e logical effort | 3 min |
| 2 | B + D — cammino e dimensionamento ottimo | 5 min |
| 3 | C — filo, Elmore, π | 4 min |
| 4 | E — ripetitori | 3 min |

---

# Parte 1 — Traccia

## Esercizio — Dal gate al filo (mix di tutte le tipologie)

**Tempo a disposizione: 15 minuti.**

Dati: $I_{sat,n}/I_{sat,p}=2$ (a $V_{GS_n}=V_{SG_p}$), $C_0=0.1\ \text{fF}$ (capacità di un MOS di area minima $W_o=L_o$), $R_o=10\ \text{k}\Omega$ (resistenza dell'invertitore di riferimento), $R_\square=0.1\ \Omega/\square$, $W=50\ \text{nm}$ (larghezza dei fili), $c=0.2\ \text{fF}/\mu\text{m}$.

Un segnale $X$ attraversa, nell'ordine: un invertitore **minimo 1×** (taglia fissa), la porta
$$y=\overline{A+B\cdot C}$$
(entra dall'ingresso $B$) e un invertitore finale. L'ultimo stadio carica $C_L=32\,C_{go}$. Le taglie di $y$ e dell'invertitore finale sono libere.

1. **(3 min)** Progetta la porta $y$ in CMOS completo con tempi di propagazione simmetrici (caso peggiore): larghezza di ogni MOS in funzione di $W_o$. Calcola il logical effort $g$ di ogni ingresso, $C_{go}$ e la capacità d'ingresso di ogni ingresso in fF.
2. **(5 min)** Trascurando i fili: ricava $t_{p0}$; calcola $F$, $n$ e $f_{opt}$; ricava le taglie di $y$ e dell'invertitore finale e il ritardo del cammino $X\to C_L$. Quanto varrebbe il ritardo con tutte le porte minime (1×)?
3. **(4 min)** Tra l'invertitore finale e $C_L$ viene inserito un filo lungo $L=80\ \mu\text{m}$. Mantenendo le taglie del punto 2: calcola $R_T$, $C_T$ e $R_{driver}$; dì se puoi trascurare $R_T$; calcola $\tau$ (Elmore) e $t_p$ dell'ultimo stadio e del cammino intero. Di quanto sbagli, nel valore di $\tau$, trascurando $R_T$?
4. **(3 min)** *Variante indipendente dai punti 2 e 3.* L'invertitore finale (**8×**) pilota con un filo di $L=600\ \mu\text{m}$ un altro invertitore **8×**. Eventuali ripetitori sono **invertitori 8×, uguali al driver**. Conviene inserirli? Quanti? Calcola $\tau$ senza e con ripetitori.

---

# Parte 2 — Soluzione

## Soluzione — Dal gate al filo

### Punto 1 — porta $y=\overline{A+B\,C}$ e logical effort
> 📄 Fonte: dimensionamento sul cammino in serie più lungo (caso peggiore) → [[Lez004-Richiami CMOS.pdf#page=25]]; $R=V_{DD}/(1.4\,I_{sat})$ e $R\propto1/W$ → [[Lez004-Richiami CMOS.pdf#page=10]], [[Lez004-Richiami CMOS.pdf#page=11]]; $g=C_{in}/C_{go}$ → [[Lez005-effort.pdf#page=7]].

**Reti.** Pull-down: $A$ in parallelo alla serie $B$–$C$. Pull-up (duale): $A$ in serie al parallelo $B\parallel C$. Ogni MOS si dimensiona sul **cammino in serie più lungo** a cui appartiene:

- NMOS: il cammino di $A$ ha 1 MOS $\Rightarrow$ $W_A=W_o$; il cammino $B$–$C$ ha 2 MOS in serie $\Rightarrow$ $W_B=W_C=2W_o$;
- PMOS: il PMOS di riferimento vale $2W_o$ (rapporto 2); ogni cammino del pull-up ha 2 PMOS in serie $A$–$B$ oppure $A$–$C$ $\Rightarrow$ tutti i PMOS $=2\cdot2W_o=4W_o$.

**Capacità d'ingresso** (si sommano i MOS pilotati dall'ingresso, in unità di $C_0$ per ogni $W_o$ di larghezza):
$$
\begin{aligned}
C_{go}&=(1+2)\,C_0=3\,C_0=3\cdot0.1=0.3\ \text{fF} && \text{invertitore: NMOS } W_o \text{ e PMOS } 2W_o\\
C_{in,A}&=(1+4)\,C_0=0.5\ \text{fF}, & g_A&=\frac{0.5}{0.3}=\frac53 && \text{NMOS } A=W_o,\ \text{PMOS } A=4W_o\\
C_{in,B}&=(2+4)\,C_0=0.6\ \text{fF}, & g_B&=\frac{0.6}{0.3}=2 && \text{NMOS } B=2W_o,\ \text{PMOS } B=4W_o\\
C_{in,C}&=C_{in,B}=0.6\ \text{fF}, & g_C&=2 && \text{stessi MOS di } B
\end{aligned}
$$
**Sanity check:** $g$ di una NOR2 a rapporto 2 è $5/3$, e qui $A$ ha la stessa struttura di un ingresso NOR2; $B$ e $C$ pesano di più perché stanno in serie nel pull-down e hanno PMOS $4W_o$.

### Punto 2 — cammino e dimensionamento ottimo
> 📄 Fonte: $F=GH$ → [[Lez005-effort.pdf#page=22]]; $f_{opt}=F^{1/n}$ → [[Lez005-effort.pdf#page=24]]; $t_p=t_{p0}\sum f_i$ → [[Lez005-effort.pdf#page=15]]; $t_{p0}=0.69R_oC_{go}$ → [[Lez005-effort.pdf#page=3]].

$$t_{p0}=0.69\,R_oC_{go}=0.69\cdot10\ \text{k}\Omega\cdot0.3\ \text{fF}=2.07\ \text{ps}\qquad(1\ \text{k}\Omega\cdot1\ \text{fF}=1\ \text{ps})$$
$$
\begin{aligned}
G&=g_{inv}\,g_B\,g_{inv}=1\cdot2\cdot1=2 && \text{la porta è attraversata dall'ingresso } B\\
H&=\frac{C_L}{C_{in,1}}=\frac{32\,C_{go}}{1\,C_{go}}=32 && \text{l'invertitore 1× ha } C_{in}=C_{go}\\
F&=G\,H=2\cdot32=64\\
n&=3 && \text{inv, } y\text{, inv; } C_L \text{ non si conta}\\
f_{opt}&=F^{1/n}=\sqrt[3]{64}=4
\end{aligned}
$$
**Taglie** (da $f=g\,h$ e $C_{in}$ dello stadio successivo $=h\cdot C_{in}$ dello stadio):
$$
\begin{aligned}
h_1&=\frac f{g_1}=\frac41=4 &&\Rightarrow C_{in,y}=4\cdot1\,C_{go}=4\,C_{go}=1.2\ \text{fF}\ \Rightarrow\ \text{taglia}=\frac{4}{g_B}=\frac42=2\times\\
h_2&=\frac f{g_B}=\frac42=2 &&\Rightarrow C_{in,inv}=2\cdot4\,C_{go}=8\,C_{go}=2.4\ \text{fF}\ \Rightarrow\ \text{taglia}=8\times\\
h_3&=\frac f{g_3}=\frac41=4 &&\Rightarrow C_L=4\cdot8\,C_{go}=32\,C_{go}\ \checkmark
\end{aligned}
$$
(la taglia $k$ è $C_{in}/(g\,C_{go})$: per $y$ viene $4\,C_{go}/(2\,C_{go})=2$). **Ritardo:**
$$T_p=t_{p0}\sum f_i=2.07\ \text{ps}\cdot(4+4+4)=24.84\ \text{ps}$$
**Tutte le porte minime (1×):** $C_{in,y}=g_B\,C_{go}=2\,C_{go}$ e $C_{in,inv}=1\,C_{go}$, quindi
$$
\begin{aligned}
f_1&=g_1h_1=1\cdot\tfrac{2}{1}=2, & f_2&=g_Bh_2=2\cdot\tfrac12=1, & f_3&=g_3h_3=1\cdot\tfrac{32}{1}=32\\
T_p^{min}&=2.07\cdot(2+1+32)=2.07\cdot35=72.45\ \text{ps}
\end{aligned}
$$
Il dimensionamento ottimo è $72.45/24.84\approx2.9$ volte più veloce: tutto il lavoro è fare **passi di uguale effort** invece di far pilotare $32\,C_{go}$ da un invertitore minimo.

**Sanity check:** $f_{opt}=4$ è vicino all'effort ottimo tipico (3–5); $F^{1/n}$ è la media geometrica degli effort e minimizza $\sum f_i$ a parità di prodotto $\prod f_i=F$.
**Ipotesi:** capacità parassite di uscita trascurate; nessun filo; $g$ del caso peggiore.

### Punto 3 — filo $L=80\ \mu\text{m}$ tra l'invertitore finale e $C_L$
> 📄 Fonte: Elmore $\tau_i=\sum_kC_kR_{k,i}$ e $t_p\approx0.69\,\tau$ → [[Lez008-interconnessioni.pdf#page=28]]; modello a π e $\tau_{eq}$ → [[Lez008-interconnessioni.pdf#page=33]], [[Lez008-interconnessioni.pdf#page=41]]; soglia 20 % ✍️ → [[Lez008-interconnessioni.pdf#page=38]], [[ripasso-porte-ritardi-memorie-interconnessioni]] §20.

**Dati del filo e del driver:**
$$
\begin{aligned}
r&=\frac{R_\square}{W}=\frac{0.1\ \Omega}{0.05\ \mu\text{m}}=2\ \Omega/\mu\text{m}\\
R_T&=r\,L=2\cdot80=160\ \Omega, & C_T&=c\,L=0.2\cdot80=16\ \text{fF}\\
R_{driver}&=\frac{R_o}{8}=\frac{10\ \text{k}\Omega}{8}=1.25\ \text{k}\Omega && \text{invertitore finale 8×}
\end{aligned}
$$
**Posso trascurare $R_T$?**
$$\frac{R_T}{R_{driver}}=\frac{160}{1250}=12.8\,\%<20\,\%\ \Rightarrow\ \text{sì}$$
**Elmore con $R_T$ trascurata** (il filo diventa un'unica capacità sul nodo del driver, $X\equiv Y$):
$$
\begin{aligned}
\tau&\approx R_{driver}\,(C_T+C_L)&& \text{tutte le capacità passano da } R_{driver}\\
&=1250\ \Omega\cdot(16+9.6)\ \text{fF}=1250\cdot25.6\ \text{fs}=32.0\ \text{ps} && C_L=32\cdot0.3=9.6\ \text{fF}\\
t_{p,3}&\approx0.69\cdot32.0=22.08\ \text{ps}
\end{aligned}
$$
**Ritardo del cammino intero.** Gli stadi 1 e 2 non cambiano (il carico di $y$ è ancora l'ingresso dell'inverter 8×): $t_{p,1}+t_{p,2}=2\cdot4\cdot2.07=16.56\ \text{ps}$. Quindi
$$T_p^{filo}=16.56+22.08=38.64\ \text{ps}\quad(\text{contro }24.84\ \text{ps senza filo: }+13.8\ \text{ps})$$
**Sanity check:** senza filo l'ultimo stadio darebbe $0.69\cdot R_{driver}C_L=0.69\cdot12\ \text{ps}=8.28\ \text{ps}=f\,t_{p0}$ ✓. Il filo aggiunge $0.69\cdot R_{driver}C_T=0.69\cdot20=13.8\ \text{ps}$, cioè esattamente la differenza.

**Errore trascurando $R_T$.** Con $R_T$ tenuta, i quattro termini di $\tau_{eq}$ (da [[Lez008-interconnessioni.pdf#page=33]]) sono:
$$
\begin{aligned}
\tau_{eq}&=C_LR_{driver}+C_TR_{driver}+C_LR_T+\tfrac12R_TC_T\\
&=9.6\cdot1250+16\cdot1250+9.6\cdot160+\tfrac12\cdot160\cdot16 && \text{in fs}\\
&=12.0+20.0+1.54+1.28=34.82\ \text{ps}
\end{aligned}
$$
$$\text{errore}=\frac{34.82-32.0}{34.82}=8.1\,\%\ \text{(per difetto)}$$
I due termini che dipendono da $R_T$ ($C_LR_T$ e $\tfrac12R_TC_T$, in tutto $2.8\ \text{ps}$) sono l'$8\,\%$ di $\tau$: trascurarli è lecito, come dice il criterio del $20\,\%$. Con il valore esatto $t_p=0.69\cdot34.82=24.02\ \text{ps}$ e $T_p=40.58\ \text{ps}$.

### Punto 4 — ripetitori su $L=600\ \mu\text{m}$
> 📄 Fonte: $\tau(K)=R_dC_T+R_TC_L+K\,R_dC_L+\tfrac{R_TC_T}{2K}$ → [[Lez008-interconnessioni.pdf#page=58]]; $K^*=\sqrt{R_TC_T/(2R_dC_L)}$ e condizione $a>2$ → [[Lez008-interconnessioni.pdf#page=57]], [[Lez008-interconnessioni.pdf#page=59]].

Qui $K$ è il numero di tratti uguali (ripetitori inseriti $=K-1$). Il ricevitore è un altro invertitore 8×: $C_L=8\,C_{go}=2.4\ \text{fF}$; i ripetitori sono uguali al driver (stessa $R_d=1.25\ \text{k}\Omega$ e stesso $C_{in}=2.4\ \text{fF}$), come richiede la formula del corso.
$$
\begin{aligned}
R_T&=2\cdot600=1200\ \Omega, & C_T&=0.2\cdot600=120\ \text{fF}\\
R_dC_L&=1250\cdot2.4\ \text{fs}=3\ \text{ps}, & R_TC_T&=1200\cdot120\ \text{fs}=144\ \text{ps}\\
a&=\frac{\tfrac12R_TC_T}{R_dC_L}=\frac{72\ \text{ps}}{3\ \text{ps}}=24>2 && \text{conviene}
\end{aligned}
$$
**Numero ottimo.**
$$K^*=\sqrt{\frac{R_TC_T}{2R_dC_L}}=\sqrt{\frac{144}{6}}=\sqrt{24}\approx4.90$$
Non è intero: si calcola $\tau(K)=R_dC_T+R_TC_L+K\,R_dC_L+\tfrac{R_TC_T}{2K}=150+2.88+3K+\tfrac{72}{K}\ \text{ps}$ (con $R_dC_T=1250\cdot120\ \text{fs}=150\ \text{ps}$ e $R_TC_L=1200\cdot2.4\ \text{fs}=2.88\ \text{ps}$):

| $K$ | 1 (senza) | 2 | 3 | 4 | **5** | 6 |
|---|---|---|---|---|---|---|
| $\tau$ [ps] | 227.88 | 194.88 | 185.88 | 182.88 | **182.28** | 182.88 |

Scelta: **$K=5$ tratti, cioè 4 ripetitori**; il ritardo scende da $227.9\ \text{ps}$ a $182.3\ \text{ps}$ ($-20\,\%$), cioè $t_p\approx0.69\tau$ da $157.2$ a $125.8\ \text{ps}$.
**Sanity check:** il passaggio da $K$ a $K+1$ conviene se $a>K(K+1)$ ([[Lez008-interconnessioni.pdf#page=57]]): $a=24>20=4\cdot5$ ma $24<30=5\cdot6$, quindi si ferma a $K=5$ ✓. Con la formula chiusa $\tau^*=R_dC_T+R_TC_L+\sqrt{2R_dC_L\cdot R_TC_T}=152.88+\sqrt{864}=182.27\ \text{ps}$ ✓ ($K=5$ è vicino a $K^*$, il minimo è piatto).
**Ipotesi:** ripetitori uguali al driver (nessuna taglia da scegliere); linea singola distribuita; resistenza di uscita dei ripetitori $R_d$ costante.

## Cosa ricordare

1. **Porta complessa:** ogni MOS prende la larghezza del cammino in serie più lungo; PMOS di riferimento $=\dfrac{I_{sat,n}}{I_{sat,p}}W_o$; $g=C_{in}/C_{go}$ con $C_{go}=(1+\text{rapporto})\,C_0$.
2. **Cammino:** $F=GH$, $n$ senza $C_L$, $f_{opt}=F^{1/n}$, $h=f/g$, $C_{in}$ dello stadio $=h$ per quello a valle, $T_p=t_{p0}\sum f$.
3. **Filo:** $R=rL$, $C=cL$, $\tau_{eq}=C_LR_d+C_TR_d+C_LR_T+\tfrac12R_TC_T$; si trascura $R_T$ se $\lesssim20\,\%$ di $R_d$ e $t_p\approx0.69\tau$.
4. **Ripetitori:** $a=\dfrac{\tfrac12R_TC_T}{R_dC_L}>2$ per il primo; $K^*=\sqrt{R_TC_T/(2R_dC_L)}$; $K\to K+1$ se $a>K(K+1)$; con i ripetitori $\tau$ cresce linearmente con $L$.

_Aggiornato: 2026-11-11 — creato il pseudoesercizio mix da 15 minuti_
