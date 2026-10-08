---
tipo: concetto
importanza_esame: media
prerequisiti: ["flip-flop-master-slave"]
fonti_pdf: ["Lez006-latch-registri.pdf#page=22", "Lez006-latch-registri.pdf#page=23", "Lez006-latch-registri.pdf#page=24"]
---

# Reset sincrono e asincrono

## Definizione

> 📄 Fonte: [[Lez006-latch-registri.pdf#page=22]] (slide 17)

Il **reset** porta il registro in uno **stato predefinito** ($Q = 0$).
- **Reset sincrono:** il comando di reset **non è efficace immediatamente**, ma in corrispondenza del **successivo fronte attivo del clock**.
- **Reset asincrono:** cambia lo stato del registro portando $Q = 0$ **indipendentemente dal clock**.

## Spiegazione

### Reset sincrono: un multiplexer davanti a D
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=22]] (slide 17)

Un multiplexer comandato da *reset* sceglie fra D (ingresso 0) e massa (ingresso 1). Con reset = 1 il flip-flop vede D = 0 e lo memorizza al fronte successivo.
Annotazione a mano sulla slide: «**non devo cambiare l'architettura interna del circuito**». Il reset sincrono si aggiunge **fuori** dal flip-flop, con logica normale.

![[lez006-latch-p22-reset-sincrono.png]]
*Figura di [[Lez006-latch-registri.pdf#page=22]] (slide 17): definizioni e schema del reset sincrono (mux reset 0/1, con l'ingresso 1 a massa, davanti al D del flip-flop). A mano: «non devo cambiare l'architettura interna del circuito».*

### Reset asincrono: si modifica il registro
> 📄 Fonte: [[Lez006-latch-registri.pdf#page=23]], [[Lez006-latch-registri.pdf#page=24]] (slide 18–19)

Il reset asincrono **richiede modifiche alla struttura interna del registro**. Annotazione a mano: «il comportamento deve dipendere da S, R».
La slide 18 mostra lo **stato dei nodi interni quando D = Q = 0**: dopo l'invertitore d'ingresso 1, QM = 0, nodo di retroazione del master 1; nello slave 1, Q = 0, retroazione 1. **Per effettuare il reset asincrono bisogna:**
- **spezzare i loop di reazione**;
- **portare lo stato dei nodi interni ai valori in figura.**

Annotazione a fondo slide: «**non posso ottenere l'asincronia esternamente a un flip-flop sincrono**». Qualunque logica messa davanti a D agisce solo al fronte del clock.

**Soluzione (slide 19):** gli invertitori in avanti di master e slave sono sostituiti da **porte NOR** con un ingresso *Reset*. I **nodi QM e Q sono portati a '0' quando il reset è alto, indipendentemente dal clock.**

### Derivazione — perché la NOR fa da invertitore e da reset
> 🧩 Derivazione mia

$$\text{NOR}(x, \text{Reset}) = \overline{x + \text{Reset}} = \begin{cases}\overline{x} & \text{Reset} = 0\ \ (\text{si comporta come l'invertitore originale})\\ 0 & \text{Reset} = 1\ \ (\text{uscita forzata a 0})\end{cases}$$
La NOR sta **dentro** l'anello di ciascun latch. Con Reset = 1 forza a 0 il nodo QM (master) e il nodo Q (slave), qualunque sia lo stato delle porte di trasmissione. Quando Reset torna a 0, gli anelli mantengono i valori della slide 18.

![[lez006-latch-p23-reset-asincrono-nodi.png]]
*Figura di [[Lez006-latch-registri.pdf#page=23]] (slide 18): registro master-slave con i valori dei nodi per D = Q = 0 (0, 1, 0 nel master con retroazione a 1; 1, 0 nello slave con retroazione a 1); «spezzare i loop di reazione, portare lo stato dei nodi interni ai valori in figura». A mano: «il comportamento deve dipendere da S, R» e «non posso ottenere l'asincronia esternamente a un flip-flop sincrono».*

![[lez006-latch-p24-reset-asincrono-nor.png]]
*Figura di [[Lez006-latch-registri.pdf#page=24]] (slide 19): stesso registro con due NOR a due ingressi (uno è Reset) al posto degli invertitori in avanti; frecce rosse su QM e Q: «nodi portati a '0' quando il reset è alto, indipendentemente dal clock».*

> 🎯 Esame: differenza fra reset sincrono (mux esterno, attivo al fronte) e asincrono (modifica interna, NOR negli anelli); perché l'asincrono non si può fare fuori dal flip-flop.

### In Verilog: il modello del registro
> 📄 Fonte: [[Lez007_Verilog03.pdf#page=5]]

```verilog
always @ (posedge clk or posedge arst)   // arst nella lista: asincrono; rst no: sincrono
begin
  if (arst)        Q <= 8'd0;            // priorità massima, anche su un fronte di clk
  else if (rst)    Q <= 8'd0;            // qui si arriva solo per un fronte di clk
  else             Q <= D;
end
```
Il reset **sincrono** è il multiplexer davanti a D: agisce solo al fronte. Quello **asincrono** agisce subito, perché è un evento della procedura. Spiegazione completa in [[controllo-di-flusso-verilog]].

## Perché importa

All'accensione lo stato dei bistabili è casuale: serve un modo per inizializzare il sistema.

## Connessioni

- [[flip-flop-master-slave]]: il registro da modificare.
- [[porte-cmos-complesse]]: la NOR al posto dell'invertitore.
- [[caricamento-condizionale]]: altra funzione realizzata con un mux davanti a D.

## Fonti

- [[latch-e-registri]]
- [[Lez006-latch-registri.pdf#page=22]], [[Lez006-latch-registri.pdf#page=23]], [[Lez006-latch-registri.pdf#page=24]] (slide 17–19, con annotazioni a mano)

_Aggiornato: 2026-10-01 — creazione da ingest Lez006-latch-registri.pdf_
_Aggiornato: 2026-10-08 — collegamenti alla Lez007_Verilog03 (parte 3)_
