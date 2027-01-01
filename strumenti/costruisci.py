#!/usr/bin/env python3
"""Costruisce le pagine HTML di un capitolo a partire dai sorgenti.

Uso:  python3 strumenti/costruisci.py sorgenti/parte-1/cap00
      python3 strumenti/costruisci.py sorgenti/en/part-1/ch00      (versione inglese)
      python3 strumenti/costruisci.py tutto                        (ogni capitolo, poi il programma)

Nella cartella del capitolo servono:
  capitolo.json   titoli, cartella di uscita, elenco dei pezzi di ogni pagina, difficoltà dei paragrafi
  figure.py       una funzione per figura; nel testo si richiama con <!--FIG:nome-->
  *.html          i pezzi di testo, nell'ordine indicato in capitolo.json

Ogni pagina prodotta ha lo stile e le figure dentro. Dalla cartella comune/ carica i due
file dei progressi; se mancano, la pagina si legge lo stesso.

Segnaposto nel testo: {{CAP7}} è l'indirizzo del Capitolo 7, {{SOLUZIONI}} quello delle soluzioni.
"""
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RADICE / "strumenti"))

TESTA = """<!DOCTYPE html>
<html lang="{lingua}" data-radice="{radice}" data-cap="{cap}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{titolo}</title>
<meta name="claude:search" content="{cerca}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;700&family=Literata:ital,wght@0,400;0,600;1,400&display=swap">
<style>
{css}</style>
<script>
window.MathJax = {{
  tex: {{ inlineMath: [['\\\\(', '\\\\)']], displayMath: [['\\\\[', '\\\\]']] }},
  svg: {{ fontCache: 'global' }},
  options: {{ enableMenu: false }},
  startup: {{
    pageReady: function () {{
      return MathJax.startup.defaultPageReady().then(function () {{
        /* Tiene la punteggiatura attaccata alla formula. */
        document.querySelectorAll('mjx-container:not([display="true"])').forEach(function (m) {{
          var n = m.nextSibling;
          var hit = n && n.nodeType === 3 && n.data.match(/^[.,;:?!)»”’]+/);
          var q = m.previousSibling;
          var apre = q && q.nodeType === 3 && /[«“(]$/.test(q.data);
          if (!hit && !apre) return;
          var s = document.createElement('span');
          s.style.whiteSpace = 'nowrap';
          m.parentNode.insertBefore(s, m);
          if (apre) {{ s.appendChild(document.createTextNode(q.data.slice(-1))); q.data = q.data.slice(0, -1); }}
          s.appendChild(m);
          if (hit) {{ s.appendChild(document.createTextNode(hit[0])); n.data = n.data.slice(hit[0].length); }}
        }});
      }});
    }}
  }}
}};
</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-svg.min.js" defer></script>
</head>
<body>
{barra}<main class="page">
"""


def spezza(m):
    """Divide una formula in linea troppo lunga dopo ogni «=» esterno, così il testo può andare a capo."""
    f = m.group(1)
    visibile = re.sub(r"\\[a-zA-Z]+|&\w+;|[{}^_\\\s]", lambda t: "x" if t.group(0)[0] in "\\&" else "", f)
    if len(visibile) < 22 or "\\begin" in f:
        return m.group(0)
    pezzi, prof, inizio = [], 0, 0
    for i, ch in enumerate(f):
        prof += (ch in "{([") - (ch in "})]")
        if ch == "=" and prof == 0 and f[i - 1] == " " and f[i + 1 : i + 2] == " ":
            pezzi.append(f[inizio : i + 1])
            inizio = i + 2
    pezzi.append(f[inizio:])
    return " ".join(f"\\({p.strip()}\\)" for p in pezzi)


def figura_en(svg, etichette):
    """Traduce le scritte di una figura e passa alle convenzioni inglesi (punto decimale, segno ÷)."""
    def scritta(m):
        t = etichette.get(m.group(2), m.group(2))
        t = re.sub(r"^: (?=\d)", "÷ ", re.sub(r"(?<=\d),(?=\d)", ".", t))
        t = re.sub(r"(\d[\d. \u00a0]*\d|\d) €", lambda e: "€" + re.sub(r"[ \u00a0](?=\d{3})", ",", e.group(1)), t)
        return m.group(1) + t + m.group(3)
    svg = re.sub(r"(<text[^>]*>)([^<]*)(</text>)", scritta, svg)
    return re.sub(r'aria-label="([^"]*)"', lambda m: f'aria-label="{etichette.get(m.group(1), m.group(1))}"', svg)


PAROLE = {
    "it": {"indice": "Programma", "studiato": "Studiato", "errori": "Letti e capiti", "esercizi": "Esercizi svolti",
           "verifica": "Verifica superata, almeno 10 su 12", "peso": "del capitolo", "diff": "difficoltà {} su 3", "capitolo": "Capitolo"},
    "en": {"indice": "Program", "studiato": "Studied", "errori": "Read and understood", "esercizi": "Exercises done",
           "verifica": "Test passed, at least 10 out of 12", "peso": "of the chapter", "diff": "difficulty {} out of 3", "capitolo": "Chapter"},
}
FATTORE = {1: 1.0, 2: 1.5, 3: 2.1}            # quanto pesa la difficoltà di un paragrafo
MINUTI_ESERCIZIO = {1: 4, 2: 8, 3: 14}        # minuti per esercizio, secondo il livello
FORMULA = re.compile(r"\\\(.+?\\\)|\\\[.+?\\\]", re.S)


def sezioni(corpo):
    """Le unità che si possono segnare come studiate: (inizio, fine, id, genere).

    Sono i paragrafi numerati, gli errori tipici, i tre livelli di esercizi e la verifica.
    """
    out = []
    for s in re.finditer(r'<section id="([\w-]+)">(.*?)</section>', corpo, re.S):
        nome, a, b = s.group(1), s.start(2), s.end(2)
        if nome in ("errori", "verifica"):
            out.append((a, b, nome[:3], nome))
        elif nome == "esercizi":
            h = [a + m.start() for m in re.finditer(r"<h3>", s.group(2))] + [b]
            out += [(h[k], h[k + 1], f"es{k + 1}", "esercizi") for k in range(len(h) - 1)]
        else:
            h = [(a + m.start(), m.group(1)) for m in re.finditer(r'<h3><span class="n">([\d.]+)</span>', s.group(2))]
            fini = [x for x, _ in h[1:]] + [b]
            out += [(x, y, i.replace(".", "-"), "studiato") for (x, i), y in zip(h, fini)]
    return out


def minuti(pezzo, genere, chiave, livello):
    """Stima del tempo di studio di un'unità: lunghezza, formule e figure, per la difficoltà."""
    if genere == "esercizi":
        return len(re.findall(r'class="q"', pezzo)) * MINUTI_ESERCIZIO[int(chiave[2:])]
    if genere == "verifica":
        return 6 * len(re.findall(r"<li>", pezzo))
    formule = FORMULA.findall(pezzo)
    righe = sum(1 + f.count(r"\\") for f in formule if f.startswith(r"\["))
    in_linea = sum(1 for f in formule if f.startswith(r"\("))
    parole = len(re.sub(r"<[^>]+>", " ", FORMULA.sub(" ", pezzo)).split())
    m = parole / 110 + 0.12 * in_linea + 0.8 * righe + 1.5 * pezzo.count("<!--FIG:") + 0.3 * pezzo.count("<tr>")
    return m * FATTORE[livello]


def pesi(cartella_it):
    """Peso di ogni unità del capitolo, calcolato sempre sull'originale italiano: {id: (minuti, livello, titolo)}."""
    conf = json.loads((cartella_it / "capitolo.json").read_text(encoding="utf-8"))
    corpo = "\n".join((cartella_it / p).read_text(encoding="utf-8") for p in conf["pagine"][0]["pezzi"])
    livelli = {i.replace(".", "-"): int(k) for k, v in conf.get("difficolta", {}).items() for i in v.split()}
    out = {}
    for a, b, i, genere in sezioni(corpo):
        if genere == "studiato" and i not in livelli:
            sys.exit(f"{cartella_it.name}: manca la difficoltà del paragrafo {i.replace('-', '.')} in capitolo.json")
        titolo = re.search(r"<h[23]>(.*?)</h[23]>", corpo[a:b], re.S).group(1)
        out[i] = (round(minuti(corpo[a:b], genere, i, livelli.get(i, 2)), 1), livelli.get(i), titolo)
    return out


def metti_segni(corpo, cap, peso, lingua):
    """Aggiunge in fondo a ogni unità la casella per segnarla come studiata."""
    w, tot = PAROLE[lingua], sum(p for p, _, _ in peso.values())
    trovate = sezioni(corpo)
    if [i for _, _, i, _ in trovate] != list(peso):
        sys.exit(f"{cap}: le sezioni della pagina non corrispondono a quelle dell'originale")
    for a, b, i, genere in reversed(trovate):
        p, livello, _ = peso[i]
        quota = 100 * p / tot
        nota = f"{quota:.0f}% {w['peso']}" if quota >= 1 else f"&lt; 1% {w['peso']}"
        if livello:
            nota = w["diff"].format(livello) + " · " + nota
        casella = (f'<label class="fatto"><input type="checkbox" data-sez="{cap}-{i}" data-w="{p}">'
                   f'<span>{w[genere]}</span><span class="peso">{nota}</span></label>\n')
        testa = re.compile(r"<h([23])>").search(corpo, a)
        corpo = (corpo[:testa.start()] + f'<h{testa.group(1)} id="{cap}-{i}">' + corpo[testa.end():b] + casella + corpo[b:])
    return corpo


def programma():
    return json.loads((RADICE / "programma.json").read_text(encoding="utf-8"))


def costruisci(cartella):
    cartella = Path(cartella).resolve()
    conf = json.loads((cartella / "capitolo.json").read_text(encoding="utf-8"))
    css = (RADICE / "stile" / "manuale.css").read_text(encoding="utf-8")
    cap = "c" + re.sub(r"\D", "", cartella.name)

    lingua = conf.get("lingua", "it")
    etichette = {}
    if lingua == "en":
        css = css.replace('"Passo "', '"Step "').replace('"Esercizio "', '"Exercise "')
        etichette = json.loads((cartella / "figure.json").read_text(encoding="utf-8"))

    figure = None
    sorgente_figure = RADICE / conf["figure"] if "figure" in conf else cartella / "figure.py"
    originale = sorgente_figure.parent
    if (originale / "stile.css").exists():
        css += (originale / "stile.css").read_text(encoding="utf-8")
    if sorgente_figure.exists():
        spec = importlib.util.spec_from_file_location("figure_capitolo", sorgente_figure)
        figure = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(figure)

    def metti_figura(m):
        nome = m.group(1)
        if figure is None or not hasattr(figure, nome):
            sys.exit(f"Figura mancante: {nome}")
        svg = getattr(figure, nome)()
        return figura_en(svg, etichette) if lingua == "en" else svg

    uscita = RADICE / conf["uscita"]
    uscita.mkdir(parents=True, exist_ok=True)
    radice = os.path.relpath(RADICE, uscita) + "/"
    collegamenti = {f"CAP{int(v['id'][1:])}": os.path.relpath(RADICE / v["file_" + lingua], uscita)
                    for p in programma()["parti"] for v in p["voci"] if v["id"].startswith("c")}
    collegamenti["SOLUZIONI"] = conf["pagine"][-1]["file"]
    peso = pesi(originale)
    for k, pagina in enumerate(conf["pagine"]):
        corpo = "\n".join((cartella / p).read_text(encoding="utf-8") for p in pagina["pezzi"])
        if k == 0:
            corpo = metti_segni(corpo, cap, peso, lingua)
        corpo = re.sub(r"<!--FIG:(\w+)-->", metti_figura, corpo)
        for chiave, valore in collegamenti.items():
            corpo = corpo.replace("{{" + chiave + "}}", valore)
        accenti = re.findall(r"\\text(?:bf|it)?\{[^}]*[àèéìòùÀÈÉ][^}]*\}", corpo)
        if accenti:
            sys.exit(f"{pagina['file']}: lettere accentate dentro una formula, MathJax non le mostra: {accenti}")
        corpo = re.sub(r"\\\((.+?)\\\)", spezza, corpo)
        resto = re.findall(r"\{\{\w+\}\}", corpo)
        if resto:
            sys.exit(f"Segnaposto non risolti in {pagina['file']}: {sorted(set(resto))}")
        indice = radice + ("index.html" if lingua == "it" else "index-en.html")
        destra = (f'<span class="binario"><i id="p-cap-barra"></i></span><span id="p-cap" class="cifra"></span>' if k == 0
                  else f'<a href="{conf["pagine"][0]["file"]}">{PAROLE[lingua]["capitolo"]} {int(cap[1:])}</a>')
        barra = f'<nav class="avanza"><a href="{indice}">{PAROLE[lingua]["indice"]}</a>{destra}</nav>\n'
        html = (TESTA.format(lingua=lingua, titolo=pagina["titolo"], cerca=pagina["cerca"], css=css, radice=radice, cap=cap, barra=barra)
                + corpo + f'\n</main>\n<script src="{radice}comune/programma.js"></script>\n<script src="{radice}comune/progressi.js"></script>\n</body>\n</html>\n')
        (uscita / pagina["file"]).write_text(html, encoding="utf-8")
        print(f"{(uscita / pagina['file']).relative_to(RADICE)}  ({len(html) // 1024} KB)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "tutto":
        for f in sorted(RADICE.glob("sorgenti/**/capitolo.json")):
            costruisci(f.parent)
        import pagina_programma
        pagina_programma.scrivi()
    else:
        costruisci(sys.argv[1])
