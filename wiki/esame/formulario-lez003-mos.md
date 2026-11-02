---
tipo: formulario
lezione: 3
file_raw: "Lez003-MOS.pdf"
---

# Formulario — Lezione 3, il transistore MOS

Solo per ripetere: tutte le formule di [[Lez003-MOS.pdf]], ognuna con una riga di contesto. La spiegazione completa è in [[lez003-mos]].

---

## Capacità di gate (p.6)
$$C_G = \varepsilon_{ox}\,\frac{WL}{t_{ox}} = WL\,C'_{ox},\qquad C'_{ox} = \frac{\varepsilon_{ox}}{t_{ox}}$$
Gate e canale sono un condensatore piano. $C'_{ox}$ (F/m²) è della tecnologia; $WL$ è del progetto.

## Modello del primo ordine (p.7)
$$I_D = \begin{cases}
0 & V_{GS} < V_T \quad\text{interdizione}\\
K_n\left[(V_{GS}-V_T)V_{DS} - \tfrac12V_{DS}^2\right] & V_{DS} < V_{GS}-V_T \quad\text{triodo}\\
\tfrac12K_n(V_{GS}-V_T)^2 & V_{DS} > V_{GS}-V_T \quad\text{pinch-off}
\end{cases}$$
$$K_n = K'_n\,\frac WL,\qquad K'_n = \mu_nC'_{ox}$$
Vale a canale lungo ($L > 1$ µm). Il confine $V_{DS} = V_{GS}-V_T$ è il massimo della parabola di triodo. Corrente quadratica in $V_{GS}$.

## Effetto body (p.7)
$$V_T \approx V_{TO} + k_\gamma\,V_{SB}$$
La soglia cresce con la tensione source-substrato. $V_{TO}$ = soglia con $V_{SB} = 0$.

## Mobilità e campo (p.13)
$$K = C'_{ox}\,\frac WL\,\mu,\qquad |v| = \mu E,\qquad E \approx \frac{V_{DS}}{L}$$
$\mu$ lega velocità e campo. Cala con $V_{DS}$ (saturazione della velocità) e con $V_{GS}$ (portatori schiacciati contro l'ossido). A parità di tensione, $L$ piccola dà campi intensi.

## Saturazione della velocità (pp. 17–18)
$$v = \begin{cases}\mu E & E < E_c\\ v_{sat} & E \ge E_c\end{cases}$$
Modello a spezzata. Il campo critico si raggiunge a $V_{DS} = V_{sat}$, che è tanto più piccola quanto più $L$ è piccola: la corrente satura **prima** di $V_{GS}-V_T$.

## DIBL (p.22)
$$V_T \approx V_{TO} - \eta\,V_{DS}$$
A canale corto $V_{DS}$ abbassa la soglia, quindi in saturazione la corrente continua a crescere con $V_{DS}$.

## Primo ordine riscritto (p.24)
$$I_{sat} = \tfrac K2(V_{GS}-V_T)^2,\qquad V_{DS,sat} = V_{GS}-V_T,\qquad I_D^{triodo} = I_{sat}\left[2\frac{V_{DS}}{V_{DS,sat}} - \left(\frac{V_{DS}}{V_{DS,sat}}\right)^2\right]$$
Forma equivalente al primo ordine: è il punto di partenza dell'α-power law.

## α-power law (pp. 25–26)
$$I_D = \begin{cases}
0 & V_{GS} < V_T\\
I_{sat} = B\,(V_{GS}-V_T)^{\alpha}(1+\lambda V_{DS}) & V_{DS} > V_{DS,sat}\\
I_{sat}\left[2\dfrac{V_{DS}}{V_{DS,sat}} - \left(\dfrac{V_{DS}}{V_{DS,sat}}\right)^2\right] & V_{DS} < V_{DS,sat}
\end{cases}
\qquad V_{DS,sat} = D\,(V_{GS}-V_T)^{\alpha/2}$$
Modello empirico, con parametri $V_T, \alpha, B, D, \lambda$.
- $1 \le \alpha \le 2$, e $\alpha \to 1$ quando $L$ cala.
- $\alpha = 2$, $B = K/2$, $D = 1$: primo ordine.
- $\alpha = 1$: velocità saturata, corrente lineare in $V_{GS}-V_T$.
- $\alpha < 2$: saturazione della velocità e mobilità che cala con $V_{GS}$.
- $V_{DS,sat} < V_{GS}-V_T$: saturazione anticipata.
- $\lambda$: corrente che cresce in saturazione (DIBL).

**Fit 45 nm (p.27)** ($L$ = 45 nm, $W$ = 450 nm):

| $V_T$ | $\alpha$ | $B$ | $D$ | $\lambda$ |
|---|---|---|---|---|
| 0.36 V | 1.16 | 5.9E-4 | 0.50 | 0.76 |

## $B$ proporzionale a $W$ (p.28)
$$B \propto \frac WL \;\Rightarrow\; B \propto W\quad (L \text{ minima per tutti})$$
Raddoppiare $W$ raddoppia la corrente.

## PMOS (pp. 31–32)
Le stesse equazioni, con $V_{GS} \to V_{SG}$, $V_{DS} \to V_{SD}$, $V_T \to |V_{TP}|$; parametri $B_p, \alpha_p, D_p, \lambda_p$.
$$I_{sat} = B_p\,(V_{SG}-|V_{TP}|)^{\alpha_p}(1+\lambda_pV_{SD}),\qquad V_{SD,satp} = D_p\,(V_{SG}-|V_{TP}|)^{\alpha_p/2}$$
$I_D$ è positiva quando **esce dal drain**: in conduzione tutte le grandezze sono positive.

## Temperatura (p.33)
Se T aumenta:
- $\mu$ e $v$ calano, quindi $I_{sat}$ cala;
- $V_T$ cala, quindi $I_{sat}$ aumenta.

Se prevale il primo effetto, il caso peggiore è la $T$ massima; se prevale il secondo, la $T$ minima. Nelle ultime generazioni tende a prevalere il secondo.

## Corrente sottosoglia (p.39)
$$I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_T}{nV_{th}}}\left(1-e^{\frac{-V_{DS}}{V_{th}}}\right)$$
- $V_{th} = kT/q \approx 26$ mV a temperatura ambiente;
- $n$ fra 1 e 2;
- $I_{D0}$ = corrente con $V_{GS} = V_T$ e $V_{DS} \gg V_{th}$.

Sotto soglia la corrente è esponenziale in $V_{GS}$.

## Sottosoglia con DIBL ed effetto body (p.40)
$$V_T = V_{TO} - \eta V_{DS} + k_\gamma V_{SB}\;\Rightarrow\; I_D \approx I_{D0}\,e^{\frac{V_{GS}-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}$$
La parentesi $(1-e^{-V_{DS}/V_{th}})$ vale circa 1 per $V_{DS}$ di qualche centinaio di mV: con 100 mV, $e^{-100/26} \approx 0.02$.

## Corrente di OFF (p.42)
$$I_{OFF} \approx I_{D0}\,e^{\frac{-V_{TO}+\eta V_{DS}-k_\gamma V_{SB}}{nV_{th}}}$$
È la corrente con $V_{GS} = 0$, cioè a MOS spento. Causa potenza statica.

## Subthreshold slope (p.43)
$$S = nV_{th}\ln 10 \approx 60\,n\ \text{mV}$$
$S$ è l'aumento di $V_{GS}$ che moltiplica la corrente per 10. Con $n \approx 1.7$, $S \approx 100$ mV. Si ricava imponendo $I''_D/I'_D = e^{S/(nV_{th})} = 10$.

## Corrente in base 10 (p.44)
$$I_D \approx I_{D0}\,10^{\frac{V_{GS}-V_T}{S}},\qquad I_{OFF} = I_{D0}\,10^{\frac{-V_T}{S}},\qquad I_{D0} = I_{OFF}\,10^{\frac{V_T}{S}}$$
Si ottiene sostituendo $nV_{th} = S/\ln 10$.

## Rapporto acceso/spento (pp. 45–46)
$$\frac{I_{D0}}{I_{OFF}} = 10^{\frac{V_T}{S}}$$
Deve essere più grande possibile, perché il MOS sia un buon interruttore. Esempio con $V_T$ = 250 mV:
- $S$ = 100 mV: $10^{2.5} \approx 316$;
- $S$ = 70 mV: $10^{3.57} \approx 3700$.

Ridurre $S$ di 30 mV vale più di un fattore 10.

## $I_{OFF}$ e temperatura (p.47)
$$I_{OFF} = I_{D0}\,e^{\frac{-V_T}{nV_{th}}}$$
Con T in aumento, $I_{OFF}$ cresce **esponenzialmente**, per due motivi:
- $V_{th} \propto T$, quindi l'esponente diventa meno negativo;
- $V_T$ cala.

## Leakage di gate (p.37)
$$K_p \propto \frac{\varepsilon_{ox}}{t_{ox}}$$
Ridurre $t_{ox}$ aumenta la corrente ma fa crescere il tunneling di gate. Gli ossidi ad alta $\varepsilon_{ox}$ aumentano $K_p$ senza ridurre $t_{ox}$.

## FinFET (p.55)
$$W = 2W_1 + W_2$$
$W_1$ = altezza della pinna (due lati), $W_2$ = spessore (il lato in alto). In un singolo FinFET $W$ è fissata dalla tecnologia: per averne di più si mettono più fin in parallelo.

_Aggiornato: 2026-11-02 — creato_
