---
tipo: concetto
importanza_esame: alta
prerequisiti: ["invertitore-cmos"]
fonti_pdf: ["Lez006-latch-registri.pdf#page=3", "Lez006-latch-registri.pdf#page=11", "Lez006-latch-registri.pdf#page=31"]
---

# Bistabile e metastabilità

## Definizione

> 📄 Fonte: appunti [[Lez006-latch-registri.pdf#page=3]] («II) meccanismo di feedback»)

Due invertitori in cascata con l'uscita riportata all'ingresso (retroazione) formano un **bistabile**:
- ha **2 stati stabili**, **0 logico** e **1 logico**;
- **il terzo stato è instabile**: è il punto **metastabile**, in cui il nodo non è né 0 né 1, una condizione «non sensata in logica digitale».

È il meccanismo con cui un latch statico mantiene il dato ([[latch-statico]]).

## Formule

Si studiano insieme (appunti p.3) la **funzione di trasferimento dell'anello aperto**, cioè i due invertitori in cascata $V_o = f(f(V_i))$, e il **vincolo del filo di retroazione** $V_o = V_i$. I punti in cui il circuito può stare sono quelli che soddisfano **entrambi** i vincoli:
$$f(f(V)) = V$$
Le soluzioni sono **tre**: $V = 0$, $V = V_{DD}$ e un punto intermedio (circa $V_{DD}/2$ per invertitori simmetrici).

## Derivazioni

### Perché il punto centrale è instabile
> 🧩 Derivazione mia: gli appunti lo affermano («è un punto di lavoro instabile»)

Vicino a un punto di equilibrio $V^*$, un piccolo scostamento $\delta$ all'ingresso dell'anello torna all'ingresso moltiplicato per la pendenza della curva, $A = \left.\frac{d f(f(V))}{dV}\right|_{V^*}$:
- **agli estremi** ($0$ e $V_{DD}$) gli invertitori sono saturi, la curva è piatta e $A < 1$: il disturbo si smorza, quindi lo stato è **stabile**;
- **al centro** entrambi gli invertitori sono nella zona di massimo guadagno, la curva è ripidissima e $A \gg 1$: il disturbo si amplifica a ogni giro e il nodo "scivola" verso 0 o verso 1, quindi lo stato è **instabile**.

![[grafico-bistabile-vtc.svg]]
*🧩 Grafico mio, ricostruzione qualitativa di quello disegnato negli appunti ([[Lez006-latch-registri.pdf#page=3]]): curva verde = due invertitori in cascata (modello qualitativo con guadagno 8), retta tratteggiata = vincolo $V_o = V_i$. Tre intersezioni: «0» e «1» stabili, il punto centrale metastabile.*

![[lez006-appunti-p3-bistabile.png]]
*Appunti [[Lez006-latch-registri.pdf#page=3]]: due invertitori in anello («bistabile»; 2 stati stabili, 0 logico e 1 logico; il 3° stato è instabile). A destra la curva $V_o(V_i)$ con la retta: «3 punti che soddisfano entrambi i vincoli ⇒ punti in cui il circuito può funzionare»; il punto cerchiato: «il circuito è metastabile → non è zero né uno → non sensato in logica digitale», «è un punto di lavoro instabile».*

## Spiegazione

### Quando si finisce nel punto metastabile
- **Violazione di setup o hold.** Se D cambia troppo vicino al fronte del clock, il latch può catturare un valore intermedio: «se non rispettate [$t_s$, $t_h$] si va in **metastabilità**» (appunti [[Lez006-latch-registri.pdf#page=3]], [[parametri-di-timing-flip-flop]]).
- **Latch SRAM single-transistor-clocked.** «Durante l'overlap fra D e $\overline D$ si può rendere metastabile il latch» ([[Lez006-latch-registri.pdf#page=31]], slide 26; [[latch-sram]]).

🧩 Dal punto metastabile il bistabile prima o poi esce, perché il punto è instabile, ma il **tempo necessario non è limitato a priori**. Nel frattempo l'uscita ha un valore non valido.

### Bistabile e latch
Un bistabile da solo **memorizza** ma non si può **scrivere**: «devo fare in modo di modificare a piacimento lo stato ⇒ devo agire sulla retroazione, ovvero **tagliarla** quando si va in memorizzazione» (appunti p.3, [[latch-statico]]). Le alternative al "taglio" sono forzare i nodi con reti più forti ([[latch-sram]]) o togliere l'alimentazione al lato da scrivere ([[latch-sris]]).

> 🎯 Esame: perché due invertitori in anello hanno due stati stabili e uno instabile; analisi grafica con la retta $V_o = V_i$; cos'è la metastabilità e quando si verifica.

## Perché importa

Tutti i latch statici e i registri della lezione sono costruiti attorno a un bistabile. La metastabilità è il motivo per cui setup e hold vanno rispettati.

## Connessioni

- [[invertitore-cmos]]: la caratteristica dell'invertitore che genera la curva.
- [[latch-statico]], [[latch-sram]], [[latch-sris]]: modi diversi di scrivere il bistabile.
- [[parametri-di-timing-flip-flop]]: violare $t_s$/$t_h$ porta alla metastabilità.

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=3]] (appunti), [[Lez006-latch-registri.pdf#page=11]] (slide 6), [[Lez006-latch-registri.pdf#page=31]] (slide 26)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
