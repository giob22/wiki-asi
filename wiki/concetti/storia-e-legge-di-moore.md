---
tipo: concetto
importanza_esame: media
prerequisiti: ["sistemi-vlsi"]
fonti_pdf: ["Lez001-introduzione.pdf#page=13", "Lez001-introduzione.pdf#page=14", "Lez001-introduzione.pdf#page=15", "Lez001-introduzione.pdf#page=16", "Lez001-introduzione.pdf#page=17", "Lez001-introduzione.pdf#page=18", "Lez001-introduzione.pdf#page=19", "Lez001-introduzione.pdf#page=20", "Lez001-introduzione.pdf#page=21", "Lez001-introduzione.pdf#page=22", "Lez001-introduzione.pdf#page=23"]
---

# Storia del circuito integrato, legge di Moore e nodi tecnologici

## Definizione

> 📄 Fonte: [[Lez001-introduzione.pdf#page=16]]

**Legge di Moore**: enunciata nel **1965** da **Gordon Moore** (allora a capo della R&D della Fairchild Semiconductor, poi nel 1969 co-fondatore di Intel). Osservando il numero di componenti integrati su chip fra il **1959 e il 1965**, Moore postulò un **aumento esponenziale del numero di dispositivi integrati** anche negli anni a venire.

**Nodo tecnologico** ([[Lez001-introduzione.pdf#page=18]]): uno dei parametri più usati per descrivere e confrontare le tecnologie di fabbricazione. È la **minima distanza che separa due linee di interconnessione**.

## Formule

🧩 La legge di Moore in forma matematica (lettura mia del grafico di p.17, dove l'asse è $\log_2$ del numero di componenti):
$$N(t) \approx N_0\cdot 2^{(t - t_0)/T_2}$$
con $N$ = numero di componenti per chip, $t$ = anno, $T_2$ = tempo di raddoppio. Nel grafico originale si passa da $2^0$ (1959) a $2^6$ (1965): **6 raddoppi in 6 anni**, quindi $T_2 \approx 1$ anno. Moore estrapolava fino a $2^{16} \approx 65\,000$ componenti nel 1975.

## Derivazioni

### Il numero di dispositivi cresce come l'inverso del quadrato del nodo
> 🧩 Derivazione mia, che spiega la frase di p.18 («l'aumento esponenziale è dovuto alla progressiva riduzione delle dimensioni»)

Se tutte le dimensioni lineari si riducono di un fattore $s$ (nodo da $\lambda$ a $\lambda/s$), l'area di un dispositivo scala come $1/s^2$:
$$\frac{N_{nuovo}}{N_{vecchio}}\bigg|_{\text{stessa area di chip}} = s^2$$
**Numeri** (dai nodi di p.19): da 10 µm (≈1971) a 14 nm (≈2015), $s = 10\,000/14 \approx 714$, quindi $s^2 \approx 5\cdot10^5$ volte più dispositivi per unità di area. È il «circa tre ordini di grandezza» della riduzione lineare di p.19 che diventa quasi **sei** in densità.

## Spiegazione

### Gli inventori e i primi circuiti integrati
> 📄 Fonte: [[Lez001-introduzione.pdf#page=13]] – [[Lez001-introduzione.pdf#page=15]]

- **Jack Kilby**; **Andy Grove, Robert Noyce e Gordon Moore** (fotografati con il layout dell'Intel 8080).
- **Il circuito integrato di Kilby**: un *die* di semiconduttore con un **dispositivo attivo** e **contatti elettrici** saldati a fili.
- **I primi circuiti integrati**: logica **bipolare** degli anni '60, per esempio una **porta ECL a 3 ingressi** (Motorola, 1966), con i resistori ($R$, $R_{c1}$, $R_{c2}$, $R_e$), i transistori e i pad ($V_{cc}$, $V_{bb}$, GND, ingressi A e B, uscite $v_{o1}$, $v_{o2}$).

![[lez001-intro-p13-inventori.png]]
*Figura di [[Lez001-introduzione.pdf#page=13]]: Jack Kilby; Grove, Noyce e Moore con il layout dell'Intel 8080.*

![[lez001-intro-p14-kilby-ic.png]]
*Figura di [[Lez001-introduzione.pdf#page=14]]: il circuito integrato di Kilby, con «semiconductor die», «active device» ed «electrical contacts».*

![[lez001-intro-p15-ecl-motorola.png]]
*Figura di [[Lez001-introduzione.pdf#page=15]]: layout di una porta ECL a 3 ingressi (Motorola, 1966): pochi transistori bipolari e resistori, pad di alimentazione e I/O.*

### Crescita esponenziale
> 📄 Fonte: [[Lez001-introduzione.pdf#page=16]], [[Lez001-introduzione.pdf#page=17]]

Il circuito integrato è stato inventato nel **1958**. Da allora **la produzione mondiale di transistori è più che raddoppiata ogni anno**, con un aumento vertiginoso del numero di dispositivi su un singolo chip.

![[lez001-intro-p17-legge-moore.png]]
*Figura di [[Lez001-introduzione.pdf#page=17]]. Sinistra: il grafico dell'articolo originale (Electronics, 1965), $\log_2$ del numero di componenti per funzione integrata dal 1959 al 1975: punti misurati fino al 1965 (≈ 0, 3, 4, 5, 6) e una retta tratteggiata fino a 16 nel 1975. Destra: la legge applicata alle memorie DRAM, densità in bit/chip da $10^1$ a $10^{12}$ fra il 1960 e il 2020 in scala log (dati ISSCC e obiettivi ITRS), con una retta fucsia di tendenza.*

### Nodi tecnologici
> 📄 Fonte: [[Lez001-introduzione.pdf#page=18]] – [[Lez001-introduzione.pdf#page=20]]

- L'aumento esponenziale è dovuto alla **progressiva riduzione delle dimensioni dei dispositivi**.
- In pochi decenni il nodo si è ridotto di **circa tre ordini di grandezza**, **da alcuni µm a pochi nm**.

| Nodo (p.19) | 10 µm | 6 µm | 3 µm | 1.5 µm | 1 µm | 0.8 µm | 0.35 µm | 0.25 µm | 180 nm | 130 nm | 90 nm | 65 nm | 45 nm | 28 nm | 14 nm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| anno ≈ | 1971 | 1974 | 1978 | 1982 | 1989 | 1991 | 1995 | 1998 | 1999 | 2002 | 2004 | 2005 | 2007 | 2010 | 2015 |

(anni letti dal grafico, 🧩 ±1 anno)

![[lez001-intro-p19-nodi-tecnologici.png]]
*Figura di [[Lez001-introduzione.pdf#page=19]]: nodo tecnologico (µm, scala log da 0.01 a 10) in funzione dell'anno: punti da 10 µm (≈1971) a 14 nm (≈2015), su una retta in scala log, cioè una riduzione esponenziale.*

![[lez001-intro-p20-nodi-tsmc.png]]
*Figura di [[Lez001-introduzione.pdf#page=20]] (dal sito TSMC): evoluzione dei nodi TSMC dal 1987 (3 µm) al 2020 (5 nm), con le immagini al microscopio dei transistori: planari fino a 28 nm, poi strutture a pinna (FinFET) da 16/12 nm in giù ([[finfet]], [[nuove-generazioni-mos]]).*

### Perché conviene ridurre le dimensioni
> 📄 Fonte: [[Lez001-introduzione.pdf#page=21]]

1. Al ridursi del nodo si possono **impacchettare più dispositivi in un chip**, aumentando la complessità delle funzioni realizzate.
2. Nodo più piccolo significa **lunghezza di canale $L$ più piccola**, e i MOS **commutano più velocemente e con minor dispendio energetico**.

🧩 Collegamento con le lezioni successive: $L$ minore riduce la resistenza equivalente ($R \propto L/W$) e la capacità di gate ($C_G = WLC'_{ox}$), quindi il ritardo $0.69\,RC$ ([[dimensionamento-dei-dispositivi]], [[modello-switch-level]]). Ma a $L$ piccole compaiono gli effetti di canale corto e il leakage ([[effetti-di-canale-corto]], [[correnti-di-leakage]]).

### Dal 4004 a oggi
> 📄 Fonte: [[Lez001-introduzione.pdf#page=22]], [[Lez001-introduzione.pdf#page=23]]

| | Intel 4004 (1971) | Intel Core 10ª generazione |
|---|---|---|
| Transistori | **2300 MOS** | (miliardi, 📚 non indicato nella slide) |
| Clock | **1 MHz** | **> 5 GHz** |
| Core | 1 | **8** |
| Layout | **progettato manualmente** | progettato con CAD ([[livelli-di-astrazione]]) |

🧩 Il clock è cresciuto di oltre **5000 volte** ($5\,\text{GHz}/1\,\text{MHz}$).

![[lez001-intro-p22-intel-4004-vs-core.png]]
*Figura di [[Lez001-introduzione.pdf#page=22]]: foto del die dell'Intel 4004 (bianco e nero, con i pad di bonding sul bordo) e del die di un Intel Core di 10ª generazione (colorato, con i core ripetuti).*

![[lez001-intro-p23-schema-4004.png]]
*Figura di [[Lez001-introduzione.pdf#page=23]]: parte dello schema elettrico dell'Intel 4004 (registro indirizzi, incrementatore e registro indice), disegnato a mano. Link: 4004.com e intel.com/Assets/PDF/General/4004_schematic.pdf.*

> 🎯 Esame: enunciare la legge di Moore e dire da cosa dipende (riduzione delle dimensioni); definizione di nodo tecnologico; vantaggi della riduzione delle dimensioni.

## Perché importa

Spiega perché la progettazione deve essere automatizzata (miliardi di dispositivi, [[livelli-di-astrazione]]) e perché ogni nuovo nodo porta nuovi problemi di dispositivo (Lez003).

## Connessioni

- [[nuove-generazioni-mos]], [[finfet]], [[gaafet]]: le strutture dei nodi più recenti (28 nm ultimo planare).
- [[dimensionamento-dei-dispositivi]]: $L$ minima della tecnologia.
- [[intel-4004]]: primo microprocessore, esempio di approccio full-custom.

## Fonti

- [[introduzione-al-corso]]
- [[Lez001-introduzione.pdf#page=13]] – [[Lez001-introduzione.pdf#page=23]]

_Aggiornato: 2026-10-02 — creazione da ingest Lez001-introduzione.pdf_
