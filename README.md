# wiki-asi — Architettura dei Sistemi Integrati

Wiki personale del corso *Architettura dei Sistemi Integrati* (LM Ingegneria Informatica, UNINA): vault Obsidian mantenuto con Claude Code,
sul template [`giob22/wiki-template`](https://github.com/giob22/wiki-template) (stesso schema delle wiki sorelle).

## Come è organizzato

| Percorso | A cosa serve |
|---|---|
| `CLAUDE.md` | schema del wiki: ruolo, operazioni (INGEST, QUERY, ESERCIZIO, ESAME, SITO, LINT), tracciabilità sui PDF, espansione dei calcoli |
| `raw/` | PDF delle lezioni e immagini estratte (`raw/assets/`): immutabili |
| `wiki/lezioni/` | **sorgente dei contenuti**: un `.md` per ogni PDF (elenco e numeri in `wiki/lezioni.md`) |
| `wiki/corso-completo.md` | testo di studio **generato** da `wiki/lezioni/` con `python output/genera_corso_completo.py` (non si modifica a mano) |
| `wiki/index.md`, `log.md`, `overview.md`, `lezioni.md` | indicizzazione e registro |
| `wiki/concetti/`, `entità/`, `fonti/`, `esercizi/`, `esame/` | pagine concetto, entità, fonte, esercizi, materiale d'esame |
| `modelli/` | modelli delle pagine per Obsidian |
| `corso.toml` | dati del corso e configurazione del sito |
| `output/` | script (sito, controlli, grafici), pagina di ricerca `cerca-nel-corso.html`, pseudoesercizi in HTML |
| `.github/workflows/sito.yml` | a ogni push su `main` ricostruisce il sito di studio e lo pubblica su GitHub Pages |

## Il sito di studio

Una pagina per ogni lezione di `wiki/corso-completo.md`, con formule KaTeX, figure, tema chiaro/scuro. Contiene il contenuto dei PDF
(più le marcature ✍️ 🧩 📚 ❓ 🎯 delle lezioni). La lezione 12 (Interconnessioni) usa provvisoriamente il ripasso del wiki, perché il PDF
non è ancora stato ingerito come lezione.

```powershell
pip install -r requirements.txt
python output/genera_corso_completo.py    # rigenera wiki/corso-completo.md da wiki/lezioni/
python output/controlla_corso.py          # controlli di integrità
python output/crea_sito.py                # genera _site/
python -m http.server -d _site 8000       # anteprima su http://localhost:8000
```
