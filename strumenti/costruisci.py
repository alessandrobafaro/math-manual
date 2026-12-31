#!/usr/bin/env python3
"""Costruisce le pagine HTML di un capitolo a partire dai sorgenti.

Uso:  python3 strumenti/costruisci.py sorgenti/parte-1/cap00
      python3 strumenti/costruisci.py sorgenti/en/part-1/ch00      (versione inglese)
      python3 strumenti/costruisci.py CARTELLA --indirizzi FILE.json USCITA
        come sopra, ma i collegamenti tra le pagine usano gli indirizzi web elencati in FILE.json
        (nome del file: indirizzo) e le pagine finiscono nella cartella USCITA

Nella cartella del capitolo servono:
  capitolo.json   titoli, cartella di uscita ed elenco dei pezzi di ogni pagina
  figure.py       una funzione per figura; nel testo si richiama con <!--FIG:nome-->
  *.html          i pezzi di testo, nell'ordine indicato in capitolo.json

Ogni pagina prodotta è un file unico, con lo stile dentro: si apre da sola nel
browser e si pubblica così com'è come artifact.
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RADICE / "strumenti"))

TESTA = """<!DOCTYPE html>
<html lang="{lingua}">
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
<main class="page">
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
        return m.group(1) + t + m.group(3)
    svg = re.sub(r"(<text[^>]*>)([^<]*)(</text>)", scritta, svg)
    return re.sub(r'aria-label="([^"]*)"', lambda m: f'aria-label="{etichette.get(m.group(1), m.group(1))}"', svg)


def costruisci(cartella, indirizzi=None, uscita=None):
    cartella = Path(cartella).resolve()
    conf = json.loads((cartella / "capitolo.json").read_text(encoding="utf-8"))
    css = (RADICE / "stile" / "manuale.css").read_text(encoding="utf-8")

    lingua = conf.get("lingua", "it")
    etichette = {}
    if lingua == "en":
        css = css.replace('"Passo "', '"Step "').replace('"Esercizio "', '"Exercise "')
        etichette = json.loads((cartella / "figure.json").read_text(encoding="utf-8"))

    figure = None
    sorgente_figure = RADICE / conf["figure"] if "figure" in conf else cartella / "figure.py"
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

    uscita = Path(uscita).resolve() if uscita else RADICE / conf["uscita"]
    uscita.mkdir(parents=True, exist_ok=True)
    for pagina in conf["pagine"]:
        corpo = "\n".join((cartella / p).read_text(encoding="utf-8") for p in pagina["pezzi"])
        corpo = re.sub(r"<!--FIG:(\w+)-->", metti_figura, corpo)
        for chiave, valore in conf.get("collegamenti", {}).items():
            corpo = corpo.replace("{{" + chiave + "}}", (indirizzi or {}).get(valore, valore))
        corpo = re.sub(r"\\\((.+?)\\\)", spezza, corpo)
        resto = re.findall(r"\{\{\w+\}\}", corpo)
        if resto:
            sys.exit(f"Segnaposto non risolti in {pagina['file']}: {sorted(set(resto))}")
        html = TESTA.format(lingua=lingua, titolo=pagina["titolo"], cerca=pagina["cerca"], css=css) + corpo + "\n</main>\n</body>\n</html>\n"
        (uscita / pagina["file"]).write_text(html, encoding="utf-8")
        print(f"{uscita / pagina['file']}  ({len(html) // 1024} KB)")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        costruisci(sys.argv[1])
    elif len(sys.argv) == 5 and sys.argv[2] == "--indirizzi":
        costruisci(sys.argv[1], json.loads(Path(sys.argv[3]).read_text(encoding="utf-8")), sys.argv[4])
    else:
        sys.exit(__doc__)
