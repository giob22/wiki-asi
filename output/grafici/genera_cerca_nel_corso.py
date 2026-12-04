# -*- coding: utf-8 -*-
"""
Genera output/cerca-nel-corso.html: una pagina HTML autonoma con una barra di ricerca
sull'intero corso (tutte le lezioni di wiki/lezioni/ più il ripasso sulle interconnessioni).

Ogni lezione viene divisa in sezioni (titoli ## e ###); la pagina contiene il testo di
tutte le sezioni e cerca direttamente nel browser, senza server. Un risultato mostra la
lezione, il titolo della sezione e un estratto; un clic apre la sezione completa (con
formule, tabelle, immagini e link alla pagina del PDF).

Uso:  python genera_cerca_nel_corso.py
"""
import html as html_lib
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
WIKI = ROOT / "wiki"
ASSETS = ROOT / "raw" / "assets"
GRAFICI = ROOT / "output" / "grafici"
OUT = ROOT / "output" / "cerca-nel-corso.html"

# (chiave, percorso, numero, titolo breve)
SOURCES = [
    ("lez001-introduzione", "lezioni/lez001-introduzione.md", "1", "Introduzione al corso"),
    ("lez002-tecniche-di-progetto", "lezioni/lez002-tecniche-di-progetto.md", "2", "Tecniche di progetto VLSI"),
    ("lez003-mos", "lezioni/lez003-mos.md", "3", "Il transistore MOS"),
    ("lez004-richiami-cmos", "lezioni/lez004-richiami-cmos.md", "4", "Richiami sulle logiche CMOS"),
    ("lez005-effort", "lezioni/lez005-effort.md", "5", "Electrical e logical effort"),
    ("lez005-appunti-a-mano", "lezioni/lez005-appunti-a-mano.md", "5b", "Appunti a mano sull'effort"),
    ("lez006-latch-registri", "lezioni/lez006-latch-registri.md", "6", "Latch e registri"),
    ("lez007-verilog-01", "lezioni/lez007-verilog-01.md", "7", "Verilog 1"),
    ("lez007-verilog-02", "lezioni/lez007-verilog-02.md", "8", "Verilog 2"),
    ("lez007-verilog-03", "lezioni/lez007-verilog-03.md", "9", "Verilog 3"),
    ("lez007-verilog-04", "lezioni/lez007-verilog-04.md", "10", "Verilog 4"),
    ("lez007-verilog-05", "lezioni/lez007-verilog-05.md", "11", "Verilog 5: macchine a stati finiti"),
    ("ripasso-porte-ritardi-memorie-interconnessioni", "esame/ripasso-porte-ritardi-memorie-interconnessioni.md",
     "12", "Interconnessioni (dal ripasso)"),
    ("lez008-interconnessioni", "lezioni/lez008-interconnessioni.md", "12", "Interconnessioni"),
    ("lez009-clock", "lezioni/lez009-clock.md", "13", "Distribuzione del clock"),
    ("lez010-timing", "lezioni/lez010-timing.md", "14", "Temporizzazione dei sistemi sequenziali"),
    ("lez011-adder", "lezioni/lez011-adder.md", "15", "Addizionatori"),
    ("lez012-multiplier", "lezioni/lez012-multiplier.md", "16", "Moltiplicatori"),
    ("lez014-testing", "lezioni/lez014-testing.md", "17", "Testing"),
]
KEYS = {k: (n, t) for k, _, n, t in SOURCES}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# --------------------------------------------------------------------------
# Convertitore Markdown -> HTML (sottoinsieme usato nelle lezioni)
# --------------------------------------------------------------------------
class MD:
    def __init__(self):
        self.fences, self.codes, self.maths = [], [], []
        self.missing_images = []

    # ---- protezione di codice e formule
    def protect(self, text):
        def fence(m):
            self.fences.append((m.group(1), m.group(2)))
            return f"\n@@F{len(self.fences)-1}@@\n"
        text = re.sub(r"^```([\w+-]*)\n(.*?)^```[ \t]*$", fence, text, flags=re.S | re.M)
        return text

    def protect_inline(self, text):
        def code(m):
            self.codes.append(m.group(1))
            return f"@@C{len(self.codes)-1}@@"

        def d(m):
            self.maths.append(("D", m.group(1)))
            return f"@@M{len(self.maths)-1}@@"

        def i(m):
            self.maths.append(("I", m.group(1)))
            return f"@@M{len(self.maths)-1}@@"
        text = re.sub(r"`([^`\n]+)`", code, text)
        text = re.sub(r"\$\$(.+?)\$\$", d, text, flags=re.S)
        text = re.sub(r"\$([^$\n]+?)\$", i, text)
        return text

    def restore(self, s):
        def f(m):
            lang, body = self.fences[int(m.group(1))]
            return f'<pre><code>{esc(body.rstrip(chr(10)))}</code></pre>'
        s = re.sub(r"@@F(\d+)@@", f, s)
        s = re.sub(r"@@C(\d+)@@", lambda m: f"<code>{esc(self.codes[int(m.group(1))])}</code>", s)

        def r(m):
            kind, body = self.maths[int(m.group(1))]
            return (f"$${esc(body)}$$" if kind == "D" else f"${esc(body)}$")
        return re.sub(r"@@M(\d+)@@", r, s)

    # ---- inline
    def link(self, m):
        target, alias = m.group(1).strip(), m.group(2)
        pm = re.match(r"(.+?)\.pdf(?:#page=(\d+))?$", target)
        if pm:
            stem, page = pm.group(1), pm.group(2)
            vm = re.match(r"Lez\d+_(Verilog\d+)", stem)
            lm = re.match(r"(Lez\d+)", stem)
            label = vm.group(1) if vm else (lm.group(1) if lm else stem)
            text = alias if alias else (f"{label} p. {page}" if page else label)
            href = "../raw/" + quote(stem + ".pdf") + (f"#page={page}" if page else "")
            return f'<a class="pdf" href="{href}" target="_blank" rel="noopener">{esc(text)}</a>'
        if target in KEYS:
            n, t = KEYS[target]
            text = alias if alias else f"Lezione {n}"
            return f'<a href="#" class="lk" data-lez="{target}">{esc(text)}</a>'
        return f'<span class="ref">{esc(alias if alias else target.replace("-", " "))}</span>'

    def inline(self, s):
        s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        s = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", self.link, s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?![\*\w])", r"<em>\1</em>", s)
        return s

    # ---- blocchi
    def img(self, name):
        name = name.strip()
        if "#" in name or name.endswith(".pdf"):
            return None
        if (ASSETS / name).exists():
            src = "../raw/assets/" + quote(name)
        elif (GRAFICI / name).exists():
            src = "grafici/" + quote(name)
        else:
            self.missing_images.append(name)
            return f'<p class="ref">[immagine non trovata: {esc(name)}]</p>'
        return f'<img loading="lazy" src="{src}" alt="{esc(name)}">'

    def list_html(self, items):
        out, stack = [], []

        def close_to(indent):
            while stack and stack[-1][0] > indent:
                out.append("</li></%s>" % stack[-1][1]); stack.pop()
        for indent, kind, text in items:
            close_to(indent)
            if stack and stack[-1][0] == indent:
                if stack[-1][1] != kind:
                    out.append("</li></%s>" % stack[-1][1]); stack.pop()
                    out.append(f"<{kind}>"); stack.append((indent, kind))
                else:
                    out.append("</li>")
            else:
                out.append(f"<{kind}>"); stack.append((indent, kind))
            out.append("<li>" + self.inline(text))
        close_to(-1)
        return "".join(out)

    def blocks(self, lines):
        out, i, para = [], 0, []

        def flush():
            nonlocal para
            if para:
                t = " ".join(p.strip() for p in para)
                if re.fullmatch(r"@@M\d+@@", t) and self.maths[int(t[3:-2])][0] == "D":
                    out.append(f'<div class="eq">{t}</div>')
                else:
                    out.append(f"<p>{self.inline(t)}</p>")
                para = []

        while i < len(lines):
            ln = lines[i]
            if not ln.strip():
                flush(); i += 1; continue
            if re.fullmatch(r"@@F\d+@@", ln.strip()):
                flush(); out.append(ln.strip()); i += 1; continue
            if ln.strip() == "---" or ln.startswith("_Aggiornato"):
                flush(); i += 1; continue
            m = re.match(r"(#{4,6}) (.*)", ln)
            if m:
                flush(); out.append(f"<h5>{self.inline(m.group(2))}</h5>"); i += 1; continue
            m = re.match(r"!\[\[(.+?)\]\]\s*$", ln.strip())
            if m:
                flush()
                tag = self.img(m.group(1))
                cap = ""
                j = i + 1
                if j < len(lines) and re.fullmatch(r"\*[^*].*\*", lines[j].strip()):
                    cap = f"<figcaption>{self.inline(lines[j].strip()[1:-1])}</figcaption>"; i = j
                if tag:
                    out.append(f"<figure>{tag}{cap}</figure>")
                i += 1; continue
            if ln.startswith(">"):
                flush(); paras, cur = [], []
                while i < len(lines) and lines[i].startswith(">"):
                    t = lines[i][1:].strip()
                    if not t:
                        if cur:
                            paras.append(" ".join(cur)); cur = []
                    else:
                        cur.append(t)
                    i += 1
                if cur:
                    paras.append(" ".join(cur))
                out.append("<blockquote>" + "".join(f"<p>{self.inline(p)}</p>" for p in paras) + "</blockquote>"); continue
            if ln.startswith("|"):
                flush(); rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    rows.append(lines[i]); i += 1
                html = ['<div class="tw"><table>']
                for k, r in enumerate(rows):
                    if re.fullmatch(r"\|[\s\-:|]+\|", r.strip()):
                        continue
                    cells = [c.strip() for c in r.strip().strip("|").split("|")]
                    tag = "th" if k == 0 else "td"
                    html.append("<tr>" + "".join(f"<{tag}>{self.inline(c)}</{tag}>" for c in cells) + "</tr>")
                html.append("</table></div>")
                out.append("".join(html)); continue
            if re.match(r"^\s*([-*]|\d+\.)\s+", ln):
                flush(); items = []
                while i < len(lines):
                    cur = lines[i]
                    lm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", cur)
                    if lm:
                        items.append([len(lm.group(1)), "ol" if lm.group(2)[0].isdigit() else "ul", lm.group(3)]); i += 1; continue
                    if not cur.strip():
                        j = i + 1
                        while j < len(lines) and not lines[j].strip():
                            j += 1
                        if j < len(lines) and re.match(r"^\s*([-*]|\d+\.)\s+", lines[j]):
                            i = j; continue
                        break
                    if re.match(r"^\s+\S", cur) and not re.match(r"^\s*(@@F|\|)", cur):
                        items[-1][2] += " " + cur.strip(); i += 1; continue
                    break
                out.append(self.list_html(items)); continue
            para.append(ln); i += 1
        flush()
        return "\n".join(out)

    # ---- testo semplice per la ricerca
    def plain(self, lines):
        s = "\n".join(lines)

        def fence(m):
            return self.fences[int(m.group(1))][1]
        s = re.sub(r"@@F(\d+)@@", fence, s)
        s = re.sub(r"@@C(\d+)@@", lambda m: self.codes[int(m.group(1))], s)

        def math(m):
            kind, body = self.maths[int(m.group(1))]
            if kind == "D":      # le formule in display non entrano nel testo cercabile
                return " "
            body = re.sub(r"\\([a-zA-Z]+)", r" \1 ", body)
            return " " + re.sub(r"[{}^_\\&$]", " ", body) + " "
        s = re.sub(r"@@M(\d+)@@", math, s)
        s = re.sub(r"!\[\[[^\]]*\]\]", " ", s)

        def wl(m):
            target, alias = m.group(1).strip(), m.group(2)
            if alias:
                return alias
            pm = re.match(r"(.+?)\.pdf(?:#page=(\d+))?$", target)
            if pm:
                return pm.group(1).split("_")[-1] + (f" p {pm.group(2)}" if pm.group(2) else "")
            return KEYS[target][1] if target in KEYS else target.replace("-", " ")
        s = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", wl, s)
        s = re.sub(r"^\s*>+\s?", "", s, flags=re.M)
        s = re.sub(r"\*+", "", s)
        s = re.sub(r"[|#]", " ", s)
        s = re.sub(r"^\s*[-]\s+", "", s, flags=re.M)
        s = re.sub(r"\s+", " ", s).strip()
        s = re.sub(r"\s+([,.;:!?)])", r"", s)
        return re.sub(r"\(\s+", "(", s)


# --------------------------------------------------------------------------
def strip_front(text):
    return re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)


def build_data():
    sections, lezioni = [], []
    missing = []
    for order, (key, rel, num, short) in enumerate(SOURCES):
        raw = strip_front((WIKI / rel).read_text(encoding="utf-8"))
        md = MD()
        text = md.protect(raw)
        text = md.protect_inline(text)
        lines = text.split("\n")
        h1 = next((re.match(r"# (.*)", l).group(1) for l in lines if re.match(r"# ", l)), short)
        units, cur, h2 = [], {"t": "Introduzione alla lezione", "lines": []}, ""
        for ln in lines:
            m2 = re.match(r"## (.*)", ln)
            m3 = re.match(r"### (.*)", ln)
            if re.match(r"# ", ln):
                continue
            if m2:
                units.append(cur); h2 = m2.group(1).strip(); cur = {"t": h2, "lines": []}
            elif m3:
                units.append(cur); cur = {"t": f"{h2} › {m3.group(1).strip()}", "lines": []}
            else:
                cur["lines"].append(ln)
        units.append(cur)
        count = 0
        for u in units:
            body = md.blocks(u["lines"])
            plain = md.plain(u["lines"])
            if not body.strip() and not plain:
                continue
            title_html = md.restore(md.inline(u["t"]))
            title = re.sub(r"<[^>]+>", "", title_html)
            title = re.sub(r"\$([^$]*)\$", r"\1", title)
            sections.append({
                "i": len(sections), "k": key, "n": num, "t": title,
                "r": plain, "h": md.restore(body),
            })
            count += 1
        lezioni.append({"k": key, "n": num, "t": short, "h1": md.restore(md.inline(h1)), "c": count})
        missing += md.missing_images
    return sections, lezioni, missing


def js_json(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return s.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


PAGE = r"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cerca nel corso</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">
<style>
:root{
  --bg:#f5f6f8; --card:#ffffff; --ink:#1b1f24; --muted:#5b6470; --line:#d7dce3;
  --accent:#0b6bcb; --soft:#eaf2fc; --mark:#ffe58a; --code:#eef0f3;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --bg:#12151a; --card:#1a1f26; --ink:#e8ebef; --muted:#9aa4b2; --line:#2b333d;
    --accent:#6cb2ff; --soft:#1b2a3a; --mark:#6b5a12; --code:#222a33;
  }
}
:root[data-theme="dark"]{
  --bg:#12151a; --card:#1a1f26; --ink:#e8ebef; --muted:#9aa4b2; --line:#2b333d;
  --accent:#6cb2ff; --soft:#1b2a3a; --mark:#6b5a12; --code:#222a33;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:980px;margin:0 auto;padding:0 16px 64px}
header.top{padding:28px 0 8px}
header.top h1{font-size:clamp(1.5rem,4vw,2rem);line-height:1.2;margin:0 0 6px}
header.top p{margin:0;color:var(--muted)}
.bar{position:sticky;top:0;z-index:10;background:var(--bg);padding:12px 0 10px;border-bottom:1px solid var(--line)}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
#q{flex:1 1 280px;min-width:0;font:inherit;font-size:1.1rem;padding:12px 14px;border-radius:12px;
  border:2px solid var(--line);background:var(--card);color:var(--ink)}
#q:focus{outline:none;border-color:var(--accent)}
select{max-width:100%}
select,button{font:inherit;font-size:.92rem;padding:8px 12px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
button:hover,select:hover{border-color:var(--accent)}
label.chk{font-size:.9rem;color:var(--muted);display:flex;gap:6px;align-items:center;cursor:pointer}
.hints{margin-top:8px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:.88rem;color:var(--muted)}
.hint{padding:3px 10px;border:1px solid var(--line);border-radius:999px;background:var(--card);cursor:pointer;color:var(--accent)}
.hint:hover{border-color:var(--accent)}
#info{margin:14px 0 6px;color:var(--muted);font-size:.92rem}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;margin:10px 0;overflow:hidden}
.card>header{display:flex;gap:10px;align-items:flex-start;padding:12px 14px;cursor:pointer}
.card>header:hover{background:var(--soft)}
.chip{flex:none;font-size:.78rem;font-weight:700;padding:3px 9px;border-radius:999px;color:#fff;margin-top:3px;white-space:nowrap}
.c0{background:#0b6bcb}.c1{background:#0f7b45}.c2{background:#b45309}.c3{background:#7c3aed}.c4{background:#be185d}
.card h3{margin:0;font-size:1.02rem;line-height:1.35;flex:1}
.chev{flex:none;color:var(--muted);transition:transform .15s}
.card.open .chev{transform:rotate(90deg)}
.lez-name{font-size:.82rem;color:var(--muted);font-weight:400}
.snip{margin:0;padding:0 14px 12px 14px;color:var(--muted);font-size:.9rem}
.card.open .snip{display:none}
.body{padding:2px 18px 16px;border-top:1px solid var(--line)}
.body img{max-width:100%;height:auto;display:block;margin:10px auto;border:1px solid var(--line);border-radius:8px;background:#fff}
.body figure{margin:12px 0;text-align:center}
.body figcaption{font-size:.86rem;color:var(--muted)}
.body blockquote{margin:10px 0;border-left:4px solid var(--accent);background:var(--soft);padding:2px 14px;border-radius:0 8px 8px 0}
.body blockquote p{margin:6px 0}
.body table{border-collapse:collapse;font-size:.92rem;margin:10px 0}
.body th,.body td{border:1px solid var(--line);padding:5px 9px;text-align:left;vertical-align:top}
.body th{background:var(--soft)}
.tw{overflow-x:auto}
.body pre{background:var(--code);padding:10px 12px;border-radius:8px;overflow-x:auto;font-size:.86rem;line-height:1.45}
.body code{background:var(--code);padding:1px 5px;border-radius:5px;font-size:.9em}
.body pre code{padding:0;background:none}
.eq{overflow-x:auto}
.body a.pdf{white-space:nowrap}
.body .ref{color:var(--muted)}
mark{background:var(--mark);color:inherit;border-radius:3px;padding:0 1px}
.index{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px;margin-top:14px}
.lcard{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 14px}
.lcard h2{margin:0 0 6px;font-size:1rem;display:flex;gap:8px;align-items:center}
.lcard ul{margin:0;padding-left:1.1rem;font-size:.88rem}
.lcard li{margin:2px 0}
.lcard a{color:var(--ink);text-decoration:none}
.lcard a:hover{color:var(--accent);text-decoration:underline}
.lcard .all{font-size:.84rem;color:var(--accent);cursor:pointer;margin-top:6px;display:inline-block}
.more{display:block;margin:14px auto}
.empty{padding:22px;text-align:center;color:var(--muted)}
.katex{font-size:1.03em}
@media (max-width:600px){.body{padding:2px 12px 14px}}
</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <h1>Cerca nel corso</h1>
  <p>Architettura dei Sistemi Integrati — scrivi un argomento e trovi la lezione e la sezione giuste.</p>
</header>
<div class="bar">
  <div class="row">
    <input id="q" type="search" placeholder="Cerca un argomento: assegnazione, ripple carry, setup e hold…" autocomplete="off" aria-label="Cerca nel corso">
    <select id="lez" aria-label="Filtra per lezione"></select>
    <label class="chk"><input type="checkbox" id="tit"> solo titoli</label>
    <button id="clr" type="button">Cancella</button>
  </div>
  <div class="hints" id="hints"><span>Prova:</span></div>
</div>
<div id="info"></div>
<div id="out"></div>
</div>
<script id="data" type="application/json">@@DATA@@</script>
<script id="lezs" type="application/json">@@LEZ@@</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
<script>
(function () {
  var DATA = JSON.parse(document.getElementById('data').textContent);
  var LEZ = JSON.parse(document.getElementById('lezs').textContent);
  var BYK = {}; LEZ.forEach(function (l, ix) { l.ci = ix % 5; BYK[l.k] = l; });
  function norm(s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); }
  function wordsOf(s) { return norm(s).match(/[a-z0-9]+/g) || []; }

  // ---- indice
  var vocab = {};
  DATA.forEach(function (d) {
    d.nt = norm(d.r); d.aligned = (d.nt.length === d.r.length);
    d.ws = {}; d.tw = {};
    wordsOf(d.r).forEach(function (w) { d.ws[w] = (d.ws[w] || 0) + 1; vocab[w] = 1; });
    wordsOf(d.t).forEach(function (w) { d.tw[w] = 1; d.ws[w] = (d.ws[w] || 0) + 3; vocab[w] = 1; });
  });
  var VOC = Object.keys(vocab);

  // sinonimi essenziali (inglese/italiano e termini del corso)
  var SYN = {
    structural: ['struttur'], architectural: ['architettur', 'comportament', 'rtl'], architecture: ['architettur'],
    behavioral: ['comportament'], behavioural: ['comportament'], assignment: ['assegnazion'],
    register: ['registr'], delay: ['ritard'], adder: ['addizionator'], carry: ['riport'],
    clock: ['clock'], skew: ['skew'], wire: ['filo', 'fili', 'interconness'], interconnect: ['interconness'],
    leakage: ['leakage', 'sottosoglia'], subthreshold: ['sottosoglia'], repeater: ['ripetitor'],
    state: ['stat'], machine: ['macchin'], finite: ['finit'], flipflop: ['flip'], flip: ['flip'],
    blocking: ['bloccant'], nonblocking: ['non bloccant'], sizing: ['dimension'], fanout: ['fan'],
    gate: ['port'], pipeline: ['pipelin'], setup: ['setup'], hold: ['hold']
  };
  var SYNK = Object.keys(SYN);

  function lev1(a, b) {
    if (Math.abs(a.length - b.length) > 1) return false;
    var i = 0, j = 0, e = 0;
    while (i < a.length && j < b.length) {
      if (a[i] === b[j]) { i++; j++; continue; }
      if (++e > 1) return false;
      if (a.length > b.length) i++; else if (a.length < b.length) j++; else { i++; j++; }
    }
    return e + (a.length - i) + (b.length - j) <= 1;
  }
  var cache = {};
  function variants(t) {
    if (cache[t]) return cache[t];
    var V = {}, pre = [];
    SYNK.forEach(function (k) {
      if (k === t || (t.length >= 4 && k.indexOf(t) === 0) || (t.length >= 5 && lev1(k, t))) pre = pre.concat(SYN[k]);
    });
    var stem = t.length >= 9 ? t.slice(0, 6) : null;   // es. assegnazione -> assegn (assegnamento)
    VOC.forEach(function (w) {
      if (w.indexOf(t) === 0 || (t.length >= 3 && w.indexOf(t) >= 0) || (t.length >= 5 && w.length >= 4 && lev1(w, t)) || (stem && w.indexOf(stem) === 0)) V[w] = 1;
      else for (var p = 0; p < pre.length; p++) if (w.indexOf(pre[p]) === 0) { V[w] = 1; break; }
    });
    return (cache[t] = Object.keys(V));
  }

  function tokensOf(q) { return norm(q).split(/[^a-z0-9]+/).filter(function (t) { return t.length >= 2; }); }

  function search(q, lez, onlyTitle) {
    var toks = tokensOf(q);
    if (!toks.length) return null;
    var vars = toks.map(variants);
    var words = {};
    vars.forEach(function (V) { V.forEach(function (w) { words[w] = 1; }); });
    var res = [];
    DATA.forEach(function (d) {
      if (lez && d.k !== lez) return;
      var score = 0;
      for (var a = 0; a < vars.length; a++) {
        var V = vars[a], tf = 0, title = false, exact = false;
        for (var b = 0; b < V.length; b++) {
          var w = V[b];
          if (d.tw[w]) { title = true; tf += 3; }
          else if (!onlyTitle) tf += (d.ws[w] || 0);
          if (w === toks[a] && (d.tw[w] || (!onlyTitle && d.ws[w]))) exact = true;
        }
        if (!tf) return;
        score += (title ? 10 : 0) + Math.min(tf, 6) + (exact ? 3 : 0);
      }
      res.push({ d: d, s: score });
    });
    res.sort(function (x, y) { return y.s - x.s || x.d.i - y.d.i; });
    return { res: res, words: Object.keys(words) };
  }

  // ---- evidenziazione
  function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function wordRe(words) {
    if (!words.length) return null;
    var ws = words.slice().sort(function (a, b) { return b.length - a.length; }).slice(0, 400);
    return new RegExp(ws.map(function (w) { return w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('|'), 'g');
  }
  function markText(raw, nt, re, aligned) {
    if (!re || !aligned) return esc(raw);
    var out = '', last = 0, m;
    re.lastIndex = 0;
    while ((m = re.exec(nt)) !== null) {
      if (!m[0].length) { re.lastIndex++; continue; }
      out += esc(raw.slice(last, m.index)) + '<mark>' + esc(raw.slice(m.index, m.index + m[0].length)) + '</mark>';
      last = m.index + m[0].length;
    }
    return out + esc(raw.slice(last));
  }
  function snippet(d, re) {
    var first = -1;
    if (re && d.aligned) { re.lastIndex = 0; var m = re.exec(d.nt); if (m) first = m.index; }
    var s = Math.max(0, first < 0 ? 0 : first - 70), e = Math.min(d.r.length, s + 230);
    if (s > 0) { var sp = d.r.indexOf(' ', s); if (sp > 0 && sp < s + 20) s = sp + 1; }
    var raw = d.r.slice(s, e), nt = d.nt.slice(s, e);
    return (s > 0 ? '… ' : '') + markText(raw, nt, re, d.aligned) + (e < d.r.length ? ' …' : '');
  }
  function highlightDom(root, re) {
    if (!re) return;
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        for (var p = n.parentNode; p && p !== root; p = p.parentNode) {
          if (p.classList && (p.classList.contains('katex') || p.classList.contains('katex-display'))) return NodeFilter.FILTER_REJECT;
        }
        return n.nodeValue.trim() ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT;
      }
    });
    var nodes = [], n;
    while ((n = w.nextNode())) nodes.push(n);
    nodes.forEach(function (t) {
      var raw = t.nodeValue, nt = norm(raw);
      if (nt.length !== raw.length) return;
      re.lastIndex = 0;
      if (!re.test(nt)) return;
      var span = document.createElement('span');
      span.innerHTML = markText(raw, nt, re, true);
      t.parentNode.replaceChild(span, t);
    });
  }

  // ---- stato e interfaccia
  var $q = document.getElementById('q'), $lez = document.getElementById('lez'), $tit = document.getElementById('tit');
  var $out = document.getElementById('out'), $info = document.getElementById('info');
  var shown = 40, current = { words: [], re: null };

  $lez.innerHTML = '<option value="">Tutte le lezioni</option>' + LEZ.map(function (l) {
    return '<option value="' + l.k + '">Lez. ' + l.n + ' · ' + esc(l.t) + '</option>';
  }).join('');
  var hints = ['assegnazione', 'ripple carry', 'setup hold', 'ripetitori', 'sottosoglia', 'fork join', 'logical effort', 'skew'];
  var $h = document.getElementById('hints');
  hints.forEach(function (h) {
    var b = document.createElement('span'); b.className = 'hint'; b.textContent = h;
    b.onclick = function () { $q.value = h; $lez.value = ''; update(true); $q.focus(); };
    $h.appendChild(b);
  });

  function chip(d) { var l = BYK[d.k]; return '<span class="chip c' + l.ci + '" title="' + esc(l.t) + '">Lez. ' + d.n + '</span>'; }

  function card(d, re) {
    var l = BYK[d.k];
    var t = markText(d.t, norm(d.t), re, norm(d.t).length === d.t.length);
    var el = document.createElement('article');
    el.className = 'card'; el.id = 's' + d.i; el.dataset.i = d.i;
    el.innerHTML = '<header>' + chip(d) + '<h3>' + t + '<br><span class="lez-name">' + esc(l.t) + '</span></h3><span class="chev">▸</span></header>' +
      '<p class="snip">' + snippet(d, re) + '</p><div class="body" hidden></div>';
    el.firstChild.onclick = function () { toggle(el); };
    return el;
  }

  function toggle(el, force) {
    var open = force === undefined ? !el.classList.contains('open') : force;
    var body = el.querySelector('.body');
    if (open && !body.dataset.done) {
      var d = DATA[+el.dataset.i];
      body.innerHTML = d.h; body.dataset.done = '1';
      wireLinks(body);
      if (window.renderMathInElement) {
        try { renderMathInElement(body, { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }], throwOnError: false }); } catch (e) {}
      }
      highlightDom(body, current.re);
    }
    el.classList.toggle('open', open); body.hidden = !open;
    if (open) { var m = body.querySelector('mark'); (m || el).scrollIntoView({ block: m ? 'center' : 'start' }); }
  }

  function wireLinks(root) {
    root.querySelectorAll('a.lk').forEach(function (a) {
      a.onclick = function (ev) { ev.preventDefault(); $q.value = ''; $lez.value = a.dataset.lez; update(true); window.scrollTo(0, 0); };
    });
  }

  function indexView() {
    var h = '<div class="index">';
    LEZ.forEach(function (l) {
      var secs = DATA.filter(function (d) { return d.k === l.k; });
      h += '<section class="lcard"><h2><span class="chip c' + l.ci + '">Lez. ' + l.n + '</span>' + esc(l.t) + '</h2><ul>';
      var seen = {}, tops = [];
      secs.forEach(function (d) { var p = d.t.split(' › ')[0]; if (!seen[p]) { seen[p] = 1; tops.push({ i: d.i, t: p }); } });
      tops.slice(0, 7).forEach(function (d) { h += '<li><a href="#" data-open="' + d.i + '">' + esc(d.t) + '</a></li>'; });
      h += '<li style="list-style:none"><span class="all" data-lez="' + l.k + '">tutte le ' + secs.length + ' sezioni →</span></li>';
      h += '</ul></section>';
    });
    $out.innerHTML = h + '</div>';
    $info.textContent = 'Scrivi nella barra per cercare in tutto il corso, oppure sfoglia le lezioni qui sotto.';
    $out.querySelectorAll('a[data-open]').forEach(function (a) {
      a.onclick = function (ev) { ev.preventDefault(); openSection(+a.dataset.open); };
    });
    $out.querySelectorAll('.all').forEach(function (s) {
      s.onclick = function () { $lez.value = s.dataset.lez; update(true); };
    });
  }

  function openSection(i) {
    var d = DATA[i]; $q.value = ''; $lez.value = d.k; update(true, i);
  }

  function update(resetShown, openId) {
    if (resetShown) shown = 40;
    var q = $q.value.trim(), lez = $lez.value;
    try { history.replaceState(null, '', (q || lez) ? '#q=' + encodeURIComponent(q) + '&l=' + encodeURIComponent(lez) : location.pathname); } catch (e) {}
    var r = search(q, lez, $tit.checked);
    var list, re = null;
    if (r) { list = r.res.map(function (x) { return x.d; }); current.words = r.words; re = current.re = wordRe(r.words); }
    else {
      current.words = []; current.re = null;
      if (!lez) { indexView(); return; }
      list = DATA.filter(function (d) { return d.k === lez; });
    }
    $out.innerHTML = '';
    if (!list.length) {
      $info.textContent = '';
      $out.innerHTML = '<div class="empty">Nessun risultato per «' + esc(q) + '». Prova con meno parole, con la radice del termine (es. «assegn») o togli il filtro sulla lezione.</div>';
      return;
    }
    $info.textContent = (r ? list.length + (list.length === 1 ? ' sezione trovata' : ' sezioni trovate') : BYK[lez].t + ': ' + list.length + ' sezioni') +
      (lez && r ? ' in «' + BYK[lez].t + '»' : '') + (r ? '. Clic su una sezione per aprirla.' : '. Clic su una sezione per aprirla.');
    var frag = document.createDocumentFragment();
    list.slice(0, shown).forEach(function (d) { frag.appendChild(card(d, re)); });
    $out.appendChild(frag);
    if (list.length > shown) {
      var b = document.createElement('button'); b.className = 'more'; b.type = 'button';
      b.textContent = 'Mostra altri risultati (' + (list.length - shown) + ')';
      b.onclick = function () { shown += 40; update(false); };
      $out.appendChild(b);
    }
    if (openId !== undefined) {
      var el = document.getElementById('s' + openId);
      if (!el) { shown = list.length; update(false, openId); return; }
      toggle(el, true);
    }
  }

  var timer;
  $q.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(function () { update(true); }, 120); });
  $lez.addEventListener('change', function () { update(true); });
  $tit.addEventListener('change', function () { update(true); });
  document.getElementById('clr').onclick = function () { $q.value = ''; $lez.value = ''; $tit.checked = false; update(true); $q.focus(); };
  document.addEventListener('keydown', function (e) {
    if (e.key === '/' && document.activeElement !== $q) { e.preventDefault(); $q.focus(); $q.select(); }
    else if (e.key === 'Escape' && document.activeElement === $q) { $q.value = ''; update(true); }
  });

  // stato iniziale da #q=...&l=...
  var m = location.hash.match(/q=([^&]*)(?:&l=(.*))?/);
  if (m) { try { $q.value = decodeURIComponent(m[1]); $lez.value = decodeURIComponent(m[2] || ''); } catch (e) {} }
  update(true);
  window.__cerca = { search: search, DATA: DATA };
  $q.focus();
})();
</script>
</body>
</html>
"""


def build():
    sections, lezioni, missing = build_data()
    html = PAGE.replace("@@DATA@@", js_json(sections)).replace("@@LEZ@@", js_json(lezioni))
    OUT.write_text(html, encoding="utf-8")
    left = sum(1 for s in sections if "@@" in s["h"] or "@@" in s["r"])
    print("sezioni:", len(sections), "| lezioni:", len(lezioni), "| dimensione:", len(html) // 1024, "KiB")
    print("segnaposto non risolti:", left, "| immagini mancanti:", sorted(set(missing))[:5], len(missing))


if __name__ == "__main__":
    build()
