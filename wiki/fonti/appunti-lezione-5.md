---
tipo: fonte
titolo: "Appunti a mano della lezione 5 (electrical & logical effort)"
file_raw: "lezione5_appunti_a_mano.pdf"
pagine: "1-2"
data_ingest: 2026-09-28
formato: appunti
argomenti: [full-adder percorso critico, porte dimensionate, invertitore di riferimento, modello resistivo, t_p0, C_go, sizing, electrical effort, logical effort, porta complessa ABC+DE, fattorizzazione, cammino da intercorso, minimizzazione della somma]
---

# Appunti a mano della lezione 5 — lezione5_appunti_a_mano.pdf

## Sommario

Due pagine di appunti scritti a mano in GoodNotes durante la lezione, sullo stesso argomento delle slide [[electrical-logical-effort]]. Seguono un ordine diverso dalle slide e aggiungono esempi non presenti nel PDF.

**Pagina 1:**
- il cammino critico $C_{in}\to C_{out}$ del full-adder («potremmo metterlo vicino all'uscita»);
- invertitore equivalente, NAND e NOR2 con le larghezze, con $g = 4/3$ e $5/3$;
- la porta di riferimento (invertitore simmetrico ad area minima);
- il richiamo del modello resistivo ($t_p = C(V_{DD}/2)/I_{sat}$, $0.69RC$, $R = V_{DD}/(1.4I_{sat})$);
- $t_{p0} = 0.69R_oC_{go}$ con $C_{go} = 3C'_{ox}W_oL_o$;
- lo scaling del carico e del driver di un fattore $N$;
- una catena di invertitori ×1, ×2, ×4 con $t_{p0}$ = 1 ps (6 ps) e i limiti del modello (valore medio, capacità interne, interconnessioni);
- la NAND2 con $t_p/t_{p0} = (C_L/C_{in,A})(C_{in,A}/C_{go})$ = electrical × logical effort.

**Pagina 2:**
- la porta $\overline{ABC+DE}$ con $g_A = 7/3$ e $g_D = 2$, e la stessa porta come blocco 3x («$g$ è indipendente dal dimensionamento»);
- «$g$ è una caratteristica intrinseca del segnale» e la strategia di mettere in evidenza A in $\overline{AB+AC}$;
- un cammino INV 1x → NAND 3x → NOR 3x → INV 3x su $20C_{go}$ segnato come «possibile esercizio all'intercorso»;
- la produttoria delle $h$ indipendente dal dimensionamento e l'impostazione della minimizzazione della somma con prodotto fisso.

## Punti chiave

1. Il cammino del riporto è il percorso critico del full-adder; l'ingresso C va messo vicino all'uscita ([[lezione5_appunti_a_mano.pdf#page=1]] → [[logical-effort]], [[addizionatore-ripple-carry]]).
2. NAND con $g = 4/3$ e NOR2 con PMOS in serie $4W_o$ e NMOS $W_o$: $g = 5/3$ ([[lezione5_appunti_a_mano.pdf#page=1]] → [[logical-effort]]).
3. Il rapporto $(V_{DD}/2)/I_{sat}$ ha le dimensioni di una resistenza; $R = V_{DD}/(1.4I_{sat})$; «non ho bisogno di conoscere $R$» con il metodo a effort ([[lezione5_appunti_a_mano.pdf#page=1]] → [[electrical-effort]]).
4. $t_{p0} = 0.69R_oC_{go}$ è il tempo intrinseco della tecnologia; $C_{go} = 3C'_{ox}W_oL_o$, e il 3 dipende solo dalla tecnologia (rapporto delle $I_{sat}$) ([[lezione5_appunti_a_mano.pdf#page=1]] → [[electrical-effort]]).
5. Carico ×N: $t_p = t_{p0}N = t_{p0}C_{out}/C_{in}$; driver ×N: $t_p = [0.69R_oC_{go}]\,C_L/(NC_{go})$ ([[lezione5_appunti_a_mano.pdf#page=1]] → [[electrical-effort]]).
6. Catena ×1, ×2, ×4 su $8C_{go}$: $t_p = t_{p0}(2+2+2)$ = 6 ps con $t_{p0}$ = 1 ps ([[lezione5_appunti_a_mano.pdf#page=1]] → [[ritardo-su-un-cammino]]).
7. Si trascurano il valore medio, le capacità interne e le interconnessioni ([[lezione5_appunti_a_mano.pdf#page=1]] → [[ritardo-su-un-cammino]]).
8. $t_p/t_{p0} = h\cdot g$ con $h = C_L/C_{in,A}$ e $g = C_{in,A}/C_{go}$: «non è più uscita fratto ingresso» ([[lezione5_appunti_a_mano.pdf#page=1]] → [[logical-effort]]).
9. $\overline{ABC+DE}$: $g_A = g_B = g_C = 7/3$, $g_D = g_E = 2$; $g$ indipendente dal dimensionamento ([[lezione5_appunti_a_mano.pdf#page=2]] → [[logical-effort]]).
10. $g$ è caratteristica del segnale; si può ridurre il $g$ di un ingresso critico (A in evidenza) ([[lezione5_appunti_a_mano.pdf#page=2]] → [[logical-effort]]).
11. Cammino da intercorso: $t_p = t_{p0}(1\cdot4+\tfrac43\cdot\tfrac54+\tfrac53\cdot\tfrac35+\tfrac{20}3)$ ([[lezione5_appunti_a_mano.pdf#page=2]] → [[ritardo-su-un-cammino]], [[logical-effort-cammini]]).
12. $\prod h$ indipendente dal dimensionamento; minimizzare $\sum f$ con $\prod f$ fisso ([[lezione5_appunti_a_mano.pdf#page=2]] → [[effort-complessivo]], [[dimensionamento-ottimo]]).

## Concetti introdotti

Nessun concetto nuovo rispetto alle slide: gli appunti sono uniti a [[electrical-effort]], [[logical-effort]], [[ritardo-su-un-cammino]], [[effort-complessivo]], [[dimensionamento-ottimo]], [[addizionatore-ripple-carry]].
Esempi propri degli appunti: la catena ×1/×2/×4, la porta $\overline{ABC+DE}$, la fattorizzazione di A, il cammino da intercorso (casi 5, 6, 7 di [[logical-effort-cammini]]).

## Figure estratte

10 ritagli in `raw/assets/lez005-appunti-pN-*.png` (170 dpi, sola parte scritta): p.1 percorso-critico, porte-dimensionate, modello-resistivo, tp0-cgo, sizing-n, esempio-catena, nand-g-h; p.2 porta-abc-de, g-segnale-cammino, minimizzazione. La grande freccia verde che attraversa la pagina 1 collega «calcolo del logical effort delle porte viste all'inizio» alle porte disegnate in alto.

## Incongruenze rilevate (appunti contro slide o calcolo)

> ⚠️ p.1, NAND: «$2W_N = 4W_o$» per gli NMOS in serie → corretto $2W_o$ (con $W_N = W_o$), come in [[Lez005-effort.pdf#page=6]]. Il $g = 4/3$ annotato accanto è coerente con $2W_o$ ([[logical-effort]]).
> ⚠️ p.2, blocco 3x: «$h = X/(7/3)$, $t_p = t_{p0}X$» è il risultato della versione **1x**. Per la 3x: $h = X/7$, $t_p = t_{p0}X/3$; $g$ resta 7/3 ([[logical-effort]]).
> ℹ️ p.2, minimizzazione: «$dS/df_2 = 1 + K/(f_3f_2^2)$» → segno meno; «$f_1+f_2\cdot f_4\cdot f_3 = m^4$» → prodotto $f_1f_2f_3f_4$. Le conclusioni ($f_2^2f_3 = K$) sono corrette ([[dimensionamento-ottimo]]).
> ℹ️ p.2: «$g = \overline{AB+AC}$» → è l'uscita $Y$, non il logical effort.

## Domande aperte

- La nota rossa «non per i dimensionamenti» accanto al modello resistivo (p.1) non è spiegata: probabilmente indica che il modello RC serve a stimare i ritardi, mentre per il dimensionamento si usa il metodo a effort.
- Il cammino «da intercorso» (p.2) è disegnato fra due blocchi grigi senza etichetta: il testo non dice cosa rappresentano.

## Domande da esame

- Le stesse di [[electrical-logical-effort]], più: calcolare $g$ di $\overline{ABC+DE}$; mostrare come fattorizzare una funzione riduce il $g$ di un ingresso; svolgere il cammino INV → NAND2 3x → NOR2 3x → INV 3x su $20C_{go}$ e il suo ottimo.

_Aggiornato: 2026-09-28 — ingest iniziale; revisione di copertura totale vs PDF (testo + figure)_
