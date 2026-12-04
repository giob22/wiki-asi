# Overview — Architettura dei Sistemi Integrati

Corso della LM in Ingegneria Informatica, UNINA.

| | |
|---|---|
| **Docente** | prof. Nicola Petra, DIETI, via Claudio 21, Edificio 2; ricevimento a fine lezione o su Teams, su appuntamento |
| **Materiale** | le slide, sul Team del corso |
| **Testi** | Weste, Harris, *CMOS VLSI Design – A Circuits and Systems Perspective*; Rabaey, *Circuiti integrati digitali, l'ottica del progettista* |
| **Esame** | orale, sugli argomenti del corso **incluse le esercitazioni**; all'esame si porta un sintetico elaborato con le simulazioni e i layout delle esercitazioni |

Il wiki ha **un file per ogni PDF** del corso, nella cartella `lezioni/`. Elenco e ordine di lettura: [[lezioni]].

## Il filo del corso

1. **Il contesto** — [[lez001-introduzione|Lezione 1]]. Un chip contiene miliardi di transistori grazie alla riduzione dei nodi tecnologici. Il suo costo è $C_F/N + C_V$, e il costo di processo cresce rapidamente con l'area per effetto della resa. La tecnica di implementazione (FPGA, structured ASIC, ASIC) si sceglie in base al volume.
2. **Il flusso di progetto** — [[lez002-tecniche-di-progetto|Lezione 2]]. Un ASIC a celle standard si progetta scendendo per livelli di astrazione, dall'RTL alla netlist e al layout, con floorplanning, piazzamento e routing. I parassiti dei fili impongono iterazioni fino alla chiusura del timing.
3. **Il dispositivo** — [[lez003-mos|Lezione 3]]. Il modello quadratico del MOS non vale a canale corto; l'α-power law ne riassume le correzioni per il MOS acceso. Il MOS spento ha una corrente di leakage, misurata dalla subthreshold slope.
4. **Le porte** — [[lez004-richiami-cmos|Lezione 4]]. Con il modello switch-level ($t_p = 0.69\,RC$, $R \propto 1/W$) si stimano i ritardi e si dimensionano invertitori e porte complesse, fino al full-adder.
5. **I cammini** — [[lez005-effort|Lezione 5]] e [[lez005-appunti-a-mano|appunti]]. Il ritardo si scrive $t_p = t_{p0}\,g\,h$. Su un cammino l'effort complessivo $F = GH$ non dipende dal sizing, e il ritardo minimo si ha con stadi di effort uguale.
6. **La memoria** — [[lez006-latch-registri|Lezione 6]]. Latch e flip-flop, il master-slave con setup, hold e clock-to-q, e le architetture avanzate.
7. **Il linguaggio** — [[lez007-verilog-01|Lezione 7]], [[lez007-verilog-02|Lezione 8]], [[lez007-verilog-03|Lezione 9]], [[lez007-verilog-04|Lezione 10]]. Verilog per scrivere l'RTL e i testbench: moduli e segnali, procedure e assegnamento non bloccante, modello di esecuzione, controllo di flusso, task, file e memorie, ritardi, parametri e generate per le descrizioni riconfigurabili.
8. **Le macchine a stati finiti** — [[lez007-verilog-05|Lezione 11]]. Moore e Mealy, registro di stato e funzioni F e G, codifica degli stati, descrizione in Verilog con due o tre blocchi procedurali.

- **I fili** — [[lez008-interconnessioni|Lezione 12]]. Le interconnessioni hanno capacità (d'area, di bordo, laterale) e resistenza di strato; l'Elmore delay dà $	aupprox	frac12R_TC_T\propto L^2$ per una linea distribuita e $	au_{eq}=C_LR_d+C_LR_T+C_TR_d+	frac12R_TC_T$ fra due porte; i ripetitori ($K^*=\sqrt{R_TC_T/(2R_dC_L)}$) rendono lineare il ritardo; il crosstalk altera livelli e ritardi ($t_{p0}$ fino a $t_{p0}(1+4r)$); con lo scaling i fili globali peggiorano.

9. **Il clock e i tempi** — [[lez009-clock|Lezione 13]] e [[lez010-timing|Lezione 14]]. Il clock non arriva a tutti i registri nello stesso istante (skew) e il suo periodo fluttua (jitter). Lo skew si riduce con la struttura della distribuzione: albero ad hoc, griglia, albero ad H, dorsale. Il periodo minimo è $T > t_q + t_{c,max} + t_s + \Delta + 2T_J$, l'hold è $t_q + t_{c,min} > t_h + 2T_J + \Delta$, e il pipelining accorcia il periodo spezzando il cammino critico.
10. **Gli addizionatori** — [[lez011-adder|Lezione 15]]. Il carry ripple ha ritardo proporzionale a $N$. Il carry select (due adder per blocco e un mux) e il carry skip (il riporto salta i blocchi che propagano) lo portano a $\sqrt N$, con blocchi di dimensioni diverse per sfruttare il ritardo dei mux. Il carry lookahead nella forma parallel prefix (Sklansky, Kogge-Stone) lo porta a $\log_2 N$ grazie all'associatività dell'operatore su $(g,p)$. Per più operandi si usa il carry-save con un addizionatore finale.
11. **I moltiplicatori** — [[lez012-multiplier|Lezione 16]]. Moltiplicare vuol dire sommare prodotti parziali. L'array multiplier ha ritardo $(3N-2)\,t_B$; con la tecnica carry-save il riporto scende alla riga sotto e il ritardo diventa $N\,t_B+t_{VMA}$. Per i numeri con segno si complementano a 2 le righe negative e si aggiunge una costante. Gli alberi di Wallace e di Dadda comprimono le colonne con full-adder (compressori 3→2) in $\log_{3/2}N$ livelli, e il recoding di Booth dimezza i prodotti parziali.
12. **Il testing** — [[lez014-testing|Lezione 17]]. I difetti di fabbricazione (resa $Ypprox e^{-AD}$) impongono di testare ogni chip; il test esaustivo costa $2^n/f$ e non è praticabile. Si modellano i guasti (stuck-at, stuck-off/on, bridge) e, con l'ipotesi di guasto singolo S-0/S-1, si cercano i vettori che *manifestano*, *propagano* e rendono *consistente* ogni guasto, misurando la fault coverage. I circuiti ridondanti non sono testabili; per i sequenziali serve la scan chain, e il BIST usa un LFSR come generatore e un analizzatore di firma (probabilità di aliasing $pprox 2^{-R}$).

## Da completare

- Programma ufficiale del corso: non presente nelle slide.
- Materiale delle esercitazioni al calcolatore: fa parte dell'esame.
- Potenza dinamica delle porte CMOS: non ancora trattata.

_Aggiornato: 2026-10-10 — nuova struttura, un file per PDF_
_Aggiornato: 2026-11-03 — aggiunto il punto su clock e timing_
_Aggiornato: 2026-11-29 — aggiunto il punto sugli addizionatori_
_Aggiornato: 2026-12-01 — aggiunto il punto sui moltiplicatori_
_Aggiornato: 2026-12-04 — aggiunto il punto sul testing_
_Aggiornato: 2026-12-02 — aggiunta la lezione 12 (interconnessioni)_
