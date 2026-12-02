"""Genera wiki/corso-completo.md da wiki/lezioni/*.md.

Ordine e numeri delle lezioni: tabella di wiki/lezioni.md. Per ogni lezione concatena i file indicati (la lezione 5 ne ha due),
adatta il formato al template (modelli/lezione-corso-completo.md): sezione `## Lezione N — titolo`, riga *Fonte*,
titoli `###`/`####` con i riferimenti alle pagine dei PDF solo nei titoli. NON modifica i contenuti.
La lezione 12 (Interconnessioni) usa wiki/lezioni/lez008-interconnessioni.md se esiste, altrimenti il ripasso
wiki/esame/ripasso-porte-ritardi-memorie-interconnessioni.md (fonte provvisoria).
Uso: python output/genera_corso_completo.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
W = ROOT / "wiki"
RAW = ROOT / "raw"
RIPASSO = W / "esame" / "ripasso-porte-ritardi-memorie-interconnessioni.md"
PROVVISORIA = 12
DOMINIO_PDF = {p.name for p in RAW.glob("*.pdf")}


def pdf_da_prefisso(pref):
    """'Lez004' -> 'Lez004-Richiami CMOS.pdf' (primo PDF di raw/ che inizia così)."""
    c = sorted(n for n in DOMINIO_PDF if n.lower().startswith(pref.lower()))
    return c[0] if c else None


def lezioni_da_indice():
    """Elenco (n, titolo, [stem file]) dalla tabella di wiki/lezioni.md."""
    out = []
    for r in (W / "lezioni.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|", r)
        if m:
            out.append((int(m.group(1)), m.group(2), re.findall(r"\[\[([^\]|#]+)\]\]", m.group(3))))
    return out


def riferimenti(blocco, pdf):
    """'pp. 2–5, 8' (con eventuale prefisso LezNNN) -> catena di link. None se non riconosciuto."""
    parti, corrente = [], pdf
    for tok in re.split(r"\s*,\s*|\s+e\s+", blocco):
        m = re.match(r"(?:(Lez\d+)\s+)?(?:appunti\s+)?pp?\.?\s*(\d+)(?:\s*[–-]\s*(\d+))?$", tok.strip()) or \
            re.match(r"()(\d+)(?:\s*[–-]\s*(\d+))?$", tok.strip())
        if not m:
            return None
        if m.group(1):
            corrente = pdf_da_prefisso(m.group(1))
        a, b = m.group(2), m.group(3)
        if corrente is None:
            return None
        if b:
            parti.append(f"[[{corrente}#page={a}|p. {a}]]–[[{corrente}#page={b}|{b}]]")
        else:
            parti.append(f"[[{corrente}#page={a}|p. {a}]]")
    return ", ".join(parti)


def titolo_con_pagine(testo, pdf):
    """'Titolo (pp. 2–3, slide 2)' -> 'Titolo · [[pdf#page=2|p. 2]]–[[pdf#page=3|3]]'."""
    m = re.match(r"^(.*?)\s*\(([^()]*)\)\s*$", testo)
    if not m or "$" in m.group(2):
        return testo
    blocco = re.sub(r",?\s*slides?\s*[\d–-]+", "", m.group(2)).strip()
    ref = riferimenti(blocco, pdf)
    return f"{m.group(1)} · {ref}" if ref else testo


def converti(stem_o_path, titolo_lezione=None):
    path = stem_o_path if isinstance(stem_o_path, pathlib.Path) else W / "lezioni" / f"{stem_o_path}.md"
    t = path.read_text(encoding="utf-8")
    fm = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    meta = dict(re.findall(r'^(\w+):\s*"?(.*?)"?\s*$', fm.group(1), re.M)) if fm else {}
    if fm:
        t = t[fm.end():]
    pdf = meta.get("file_raw") or None
    righe, out, in_cod = t.split("\n"), [], False
    for r in righe:
        if r.strip().startswith("```"):
            in_cod = not in_cod
        h = None if in_cod else re.match(r"^(#{1,5}) (.*)$", r)
        if h:
            lv, txt = len(h.group(1)), h.group(2)
            if lv == 1:
                continue                       # il titolo della lezione lo scrive il generatore
            out.append("#" * (lv + 1) + " " + titolo_con_pagine(txt, pdf))
        else:
            out.append(r)
    corpo = "\n".join(out).strip("\n")
    # riferimenti ai PDF fuori dai titoli: solo testo
    def fuori(m):
        return m.group(2) or m.group(1)
    nuovo = []
    for r in corpo.split("\n"):
        if not r.startswith("#"):
            r = re.sub(r"\[\[([^\]|#]+\.pdf)(?:#page=(\d+))?(?:\|([^\]]*))?\]\]",
                       lambda m: m.group(3) or (f"{m.group(1)} p. {m.group(2)}" if m.group(2) else m.group(1)), r)
        nuovo.append(r)
    return "\n".join(nuovo), pdf, meta


def fonte_riga(pdfs_meta):
    parti = [f"{p} ({m.get('pagine','?')} pagine)" if p else "ripasso del wiki" for p, m in pdfs_meta]
    return "*Fonte: " + "; ".join(parti) + ".*"


def main():
    lezioni = lezioni_da_indice()
    indice, sezioni = [], []
    for n, titolo, stems in lezioni:
        titolo = re.sub(r"[\*`]", "", titolo).strip()
        titolo_breve = titolo
        blocchi, pm, note = [], [], ""
        stems = [s for s in stems if (W / "lezioni" / f"{s}.md").exists()]
        if n == PROVVISORIA:
            if stems:
                pass
            else:
                stems = [RIPASSO]
                note = ("> ❓ Lezione provvisoria: `raw/Lez008-interconnessioni.pdf` non è ancora stata ingerita; il testo viene dal ripasso "
                        "[[ripasso-porte-ritardi-memorie-interconnessioni]] (fonte provvisoria, non una lezione ingerita).\n\n")
        for k, s in enumerate(stems):
            corpo, pdf, meta = converti(s)
            if k > 0:
                corpo = f"### Appunti a mano della lezione\n\n" + corpo
                corpo = re.sub(r"^###(#*) (Pagina \d+)", r"####\1 \2", corpo, flags=re.M)
            blocchi.append(corpo)
            pm.append((pdf, meta))
        pdf_names = ", ".join(p for p, _ in pm if p) or "(ripasso)"
        indice.append(f"| {n} | [[#Lezione {n} — {titolo}\|{titolo_breve}]] | {pdf_names} |")
        sezioni.append(f"## Lezione {n} — {titolo}\n\n{fonte_riga(pm)}\n\n{note}" + "\n\n".join(blocchi))
    testa = ("# Architettura dei Sistemi Integrati — corso completo\n\n"
             "> File **generato** da `output/genera_corso_completo.py` a partire da `wiki/lezioni/*.md`: non modificarlo a mano.\n\n"
             "Testo unico di studio del corso (LM Ingegneria Informatica, UNINA). Contiene ciò che sta nei PDF delle lezioni, nell'ordine delle slide. "
             "Il riferimento al PDF compare solo nel titolo di ogni sezione (`p. N` apre la pagina).\n\n"
             "## Indice\n\n| # | Lezione | PDF sorgente |\n|---|---|---|\n" + "\n".join(indice) + "\n\n")
    (W / "corso-completo.md").write_text(testa + "\n\n".join(sezioni) + "\n", encoding="utf-8")
    print(f"corso-completo.md: {len(lezioni)} lezioni")


if __name__ == "__main__":
    main()
