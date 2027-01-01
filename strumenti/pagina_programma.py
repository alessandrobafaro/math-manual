#!/usr/bin/env python3
"""Scrive la pagina del programma (index.html e index-en.html) e i dati dei progressi (comune/programma.js).

Uso: python3 strumenti/pagina_programma.py

Aggiorna anche l'elenco dei capitoli pronti in README.md, INDICE.md e INDEX.md.

Parte da programma.json. Un capitolo compare quando lì ha "pronto": true; in inglese,
quando esiste anche la pagina tradotta. Ogni capitolo pesa nel programma quanto le sue ore stimate;
dentro il capitolo ogni paragrafo pesa per lunghezza e difficoltà (vedi costruisci.py).
"""
import json
import re
from html import escape

from costruisci import RADICE, pesi, programma

TESTI = {
    "it": {"titolo": "Manuale di Matematica", "sotto": "Da zero alla laurea: a che punto sei",
           "studiate": "ore di studio su", "tot": "del programma", "prep": "da scrivere", "ore": "ore", "parte": "Parte", "cap": "Capitolo",
           "altra": '<a href="index-en.html">English</a>',
           "come": "Come si calcola",
           "come1": "Ogni capitolo pesa sul programma quanto le sue ore stimate. Dentro il capitolo, ogni paragrafo pesa per lunghezza, formule e figure, moltiplicate per la difficoltà: un paragrafo difficile e lungo può valere dieci volte uno breve e facile. Contano anche gli errori tipici, i tre livelli di esercizi e la verifica.",
           "come2": "In fondo a ogni paragrafo c'è la casella «Studiato». Toglierla annulla il segno.",
           "sposta": "Porta i progressi su un'altra copia",
           "sposta1": "I segni restano in questo browser; nella copia su claude.ai si salvano anche nel tuo account. Per passare da una copia all'altra crea il codice qui, incollalo là e premi «Aggiungi». Se le due copie sono diverse, per ogni paragrafo vale il segno più recente.",
           "crea": "Crea e copia il codice", "aggiungi": "Aggiungi", "etich": "Codice dei progressi", "indice": '<a href="https://github.com/alessandrobafaro/math-manual/blob/main/INDICE.md">Indice completo con i contenuti</a>',
           "cerca": "Programma di un manuale di matematica in italiano, dall'aritmetica alla laurea triennale, con la percentuale studiata di ogni capitolo, di ogni parte e del totale. Si apre un capitolo dall'elenco e si riprende dal punto in cui si era rimasti."},
    "en": {"titolo": "Mathematics Manual", "sotto": "From zero to a degree: where you are",
           "studiate": "hours of study out of", "tot": "of the program", "prep": "to be written", "ore": "hours", "parte": "Part", "cap": "Chapter",
           "altra": '<a href="index.html">Italiano</a>',
           "come": "How it is calculated",
           "come1": "Each chapter counts in the program for its estimated hours. Inside a chapter, each section counts for its length, formulas and figures, multiplied by its difficulty: a long, difficult section can count ten times as much as a short, easy one. Common mistakes, the three levels of exercises and the test count too.",
           "come2": "At the end of each section there is a “Studied” box. Clearing it removes the mark.",
           "sposta": "Take your progress to another copy",
           "sposta1": "Your marks stay in this browser; in the copy on claude.ai they are also saved in your account. To move between copies, create the code here, paste it there and press “Add”. If the two copies differ, the most recent mark wins for each section.",
           "crea": "Create and copy the code", "aggiungi": "Add", "etich": "Progress code", "indice": '<a href="https://github.com/alessandrobafaro/math-manual/blob/main/INDEX.md">Full index with contents</a>',
           "cerca": "Program of a mathematics manual, from arithmetic to a bachelor's degree, with the percentage studied of each chapter, each part and the whole. Open a chapter from the list and continue from where you left off."},
}

STILE = """
.page { max-width: 46rem; }
.lingua { font-family: var(--font-ui); font-size: 0.92rem; }
.totale { display: flex; align-items: baseline; flex-wrap: wrap; gap: 0.3rem 0.9rem; font-family: var(--font-ui); }
.totale b { font-family: var(--font-display); font-size: clamp(3rem, 14vw, 4.6rem); line-height: 1; font-variant-numeric: tabular-nums; }
.totale span { color: var(--muted); }
/* La strada: ogni tratto è largo quanto le ore della parte */
.strada { display: flex; gap: 3px; font-family: var(--font-ui); font-size: 0.8rem; color: var(--muted); }
.strada > div { min-width: 0; display: flex; flex-direction: column; gap: 0.3rem; }
.strada .binario { flex: none; height: 14px; border-radius: 3px; }
.vai { align-self: flex-start; font-family: var(--font-ui); font-weight: 700; background: var(--accent); color: var(--bg); text-decoration: none; padding: 0.7rem 1.1rem; border-radius: 6px; }
.vai[hidden] { display: none; }
h2 .quota { float: right; font-size: 1rem; color: var(--muted); font-variant-numeric: tabular-nums; line-height: 1.8; }
.voci { list-style: none; padding: 0; gap: 0; font-family: var(--font-ui); }
.voci li { display: grid; grid-template-columns: 2rem minmax(0, 1fr) 6.5rem 3.4rem; align-items: center; gap: 0.7rem; min-height: 44px; padding: 0.3rem 0; border-bottom: 1px solid var(--rule); line-height: 1.3; }
.voci .num { color: var(--muted); font-variant-numeric: tabular-nums; }
.voci .h { display: block; font-size: 0.82rem; color: var(--muted); }
.voci .cifra { text-align: right; font-variant-numeric: tabular-nums; font-size: 0.92rem; }
.voci .manca { grid-column: 3 / 5; text-align: right; font-size: 0.88rem; color: var(--muted); }
.voci .finito .cifra { color: var(--ok); font-weight: 700; }
textarea { width: 100%; min-height: 5rem; font: 16px/1.4 ui-monospace, monospace; background: var(--bg); color: var(--ink); border: 1px solid var(--rule); border-radius: 6px; padding: 0.5rem; }
.tasti { display: flex; flex-wrap: wrap; gap: 0.6rem; }
button { font: 500 1rem var(--font-ui); min-height: 44px; padding: 0 1rem; border: 1px solid var(--accent); border-radius: 6px; background: none; color: var(--accent); cursor: pointer; }
@media (max-width: 34rem) { .voci li { grid-template-columns: 1.6rem minmax(0, 1fr) 3.6rem 3.2rem; gap: 0.5rem; } }
"""


def dati():
    """programma.json più, per i capitoli scritti, le unità: [id, peso, titolo italiano, titolo inglese]."""
    p = programma()
    for parte in p["parti"]:
        for v in parte["voci"]:
            d = RADICE / "sorgenti" / parte["cartella"] / ("cap" + v["id"][1:])
            if not v.pop("pronto", False):
                continue
            titoli = {}
            if (RADICE / v["file_en"]).exists():
                h = (RADICE / v["file_en"]).read_text(encoding="utf-8")
                titoli = {i: t for i, t in re.findall(rf'<h[23] id="{v["id"]}-([\w-]+)">(.*?)</h[23]>', h, re.S)}
            pulito = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", re.sub(r'(<span class="n">[^<]*)</span>', r"\1 ", t))).strip()
            v["sez"] = [[i, w, pulito(t), pulito(titoli.get(i, t))] for i, (w, _, t) in pesi(d).items()]
            v["ha_en"] = bool(titoli)
    return p


def pagina(p, lingua):
    t = TESTI[lingua]
    num = lambda x: f"{x:,}".replace(",", "." if lingua == "it" else ",")
    totale = sum(v["ore"] for q in p["parti"] for v in q["voci"])
    strada = "".join(
        f'<div style="flex: {sum(v["ore"] for v in q["voci"])} 1 0"><span class="binario"><i id="p-tratto-{q["n"]}"></i></span><span>{q["n"]}</span></div>'
        for q in p["parti"])
    corpo = []
    for q in p["parti"]:
        righe = []
        for v in q["voci"]:
            numero = str(int(v["id"][1:])) if v["id"].startswith("c") else ""
            nome = escape(v[lingua])
            h = f'<span class="h">{v["ore"]} {t["ore"]}</span>'
            if "sez" in v and (lingua == "it" or v["ha_en"]):
                righe.append(f'<li id="v-{v["id"]}"><span class="num">{numero}</span><span><a href="{v["file_" + lingua]}">{nome}</a>{h}</span>'
                             f'<span class="binario"><i id="p-b-{v["id"]}"></i></span><span class="cifra" id="p-v-{v["id"]}">0%</span></li>')
            else:
                righe.append(f'<li><span class="num">{numero}</span><span>{nome}{h}</span><span class="manca">{t["prep"]}</span></li>')
        corpo.append(f'<section><h2><span class="quota" id="p-parte-{q["n"]}">0%</span>{t["parte"]} {q["n"]}. {escape(q[lingua])}</h2>\n<ol class="voci">' + "\n".join(righe) + "</ol></section>")
    css = (RADICE / "stile" / "manuale.css").read_text(encoding="utf-8") + STILE
    return f"""<!DOCTYPE html>
<html lang="{lingua}" data-radice="">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t["titolo"]}</title>
<meta name="claude:search" content="{escape(t["cerca"])}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;700&family=Literata:ital,wght@0,400;0,600;1,400&display=swap">
<style>
{css}</style>
</head>
<body>
<main class="page">
<p class="lingua">{t["altra"]}</p>
<h1>{t["titolo"]}</h1>
<p class="lead">{t["sotto"]}</p>
<div class="totale"><b id="p-tot">0%</b><span>{t["tot"]}<br><span id="p-ore">0</span> {t["studiate"]} {num(totale)}</span></div>
<div class="strada" aria-hidden="true">{strada}</div>
<a class="vai" id="riprendi" href="#" hidden></a>
{chr(10).join(corpo)}
<section>
<details><summary>{t["come"]}</summary><div><p>{t["come1"]}</p><p>{t["come2"]}</p></div></details>
<details><summary>{t["sposta"]}</summary><div><p>{t["sposta1"]}</p><label for="codice">{t["etich"]}</label><textarea id="codice" spellcheck="false" autocomplete="off"></textarea>
<div class="tasti"><button type="button" id="crea">{t["crea"]}</button><button type="button" id="aggiungi">{t["aggiungi"]}</button></div><p id="esito" role="status"></p></div></details>
</section>
<footer>{t["indice"]}</footer>
</main>
<script src="comune/programma.js"></script>
<script src="comune/progressi.js"></script>
</body>
</html>
"""


def elenchi(p):
    """Aggiorna le parti generate di README, INDICE e INDEX, tra <!-- capitoli --> e <!-- /capitoli -->."""
    voci = [v for q in p["parti"] for v in q["voci"] if "sez" in v]
    sol = {"it": lambda f: re.sub(r"(cap\d\d)-.*", r"\1-soluzioni-verifica.html", f), "en": lambda f: re.sub(r"(ch\d\d)-.*", r"\1-test-solutions.html", f)}
    tabella = ["| Capitolo | Italiano | English |", "| --- | --- | --- |"]
    it, en = [], []
    for v in voci:
        n, a, b = int(v["id"][1:]), v["file_it"], v["file_en"]
        inglese = f"[{v['en']}]({b}) · [solutions]({sol['en'](b)})" if v["ha_en"] else "being translated"
        tabella.append(f"| {n} | [{v['it']}]({a}) · [soluzioni]({sol['it'](a)}) | {inglese} |")
        it.append(f"- Capitolo {n}, {v['it']}: [{a}]({a}) (soluzioni della verifica: [{sol['it'](a)}]({sol['it'](a)}))")
        if v["ha_en"]:
            en.append(f"- Chapter {n}, {v['en']}: [{b}]({b}) (test solutions: [{sol['en'](b)}]({sol['en'](b)}))")
    for nome, righe in (("README.md", tabella), ("INDICE.md", it), ("INDEX.md", en)):
        f = RADICE / nome
        t = f.read_text(encoding="utf-8")
        nuovo = re.sub(r"(<!-- capitoli -->\n).*?(<!-- /capitoli -->)", lambda m: m[1] + "\n" + "\n".join(righe) + "\n\n" + m[2], t, flags=re.S)
        assert nuovo.count("<!-- capitoli -->") == 1, nome
        f.write_text(nuovo, encoding="utf-8")


def scrivi():
    p = dati()
    elenchi(p)
    (RADICE / "index.html").write_text(pagina(p, "it"), encoding="utf-8")
    (RADICE / "index-en.html").write_text(pagina(p, "en"), encoding="utf-8")
    righe = json.dumps(p, ensure_ascii=False, separators=(",", ":")).replace('{"id"', '\n{"id"').replace("<", "\\u003c")
    (RADICE / "comune" / "programma.js").write_text(
        "/* Generato da strumenti/pagina_programma.py: non modificare a mano. */\nwindow.PROGRAMMA = " + righe + ";\n", encoding="utf-8")
    print("index.html, index-en.html, comune/programma.js, elenchi in README, INDICE, INDEX")


if __name__ == "__main__":
    scrivi()
