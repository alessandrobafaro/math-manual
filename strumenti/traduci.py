#!/usr/bin/env python3
"""Prepara e applica le traduzioni di un capitolo.

Estrarre il testo da tradurre:   python3 strumenti/traduci.py estrai cap00
Applicare una traduzione:        python3 strumenti/traduci.py applica cap00 file_traduzione

Il testo si traduce a unità (un paragrafo, una cella, un titolo). Le formule restano fuori:
nel testo compaiono come $1, $2... e tornano al loro posto da sole, così non si possono rovinare.
Le righe F1, F2... sono le scritte delle figure; T1, T2... le parole dentro le formule, in \\text{}.
Marcatori: **grassetto**, __corsivo__, | a capo, [[testo del collegamento]], # numero del paragrafo.
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RADICE / "strumenti"))
FORMULA = re.compile(r"\\\(.+?\\\)|\\\[.+?\\\]", re.S)
BLOCCO = re.compile(r"(<!--FIG:\w+-->|</?(?:p|li|ul|ol|h[1-6]|td|th|tr|table|figcaption|figure|div|summary|details|footer|section)\b[^>]*>)")


PAROLE = {"MCD": "GCD", "mcm": "LCM", "con ": "with ", "per ogni ": "for every ", "quando": "when",
          "mentre": "while", " fattori": " factors", "equivale a": "means", "parte": "part",
          "tasso": "rate", "totale": "whole", "nuovo": "new", "vecchio": "old", "C.E. ": "with "}


MISURE = {"km", "dm", "cm", "mm", "kg", "ml", "km/h", "m/s", "min", "rad"}


def formula_en(f):
    """Convenzioni inglesi: punto decimale, virgola per le migliaia, segno ÷ per la divisione."""
    f = re.sub(r"\\text\{([^}]*)\}", lambda m: "\\text{" + PAROLE.get(m.group(1), m.group(1)) + "}", f)
    # I due punti sono una divisione, tranne nelle scale (1 : 25 000) e dopo un quantificatore.
    # e nelle funzioni f : A \to B, dove comunque nei sorgenti si scrive \colon.
    if not re.search(r"\\exists|\\forall|\\to|\\mapsto|\\mid|\\{|25\\,000", f):
        f = re.sub(r" ?: ?(?!=)", lambda m: r" \div ", f)
    f = re.sub(r"(?<=\d)\{,\}(?=[\d\\])", ".", f)
    f = re.sub(r"(?<=\d)\\,(?=\d{3}(?!\d))", "{,}", f)
    return f


def codifica(u):
    fs, sp, link = [], [], []
    u = FORMULA.sub(lambda m: (fs.append(m.group(0)), f"${len(fs)}$")[1], u)
    u = re.sub(r'<span class="n">.*?</span>', lambda m: (sp.append(m.group(0)), "#")[1], u)
    u = re.sub(r"<a [^>]*>", lambda m: (link.append(m.group(0)), "[[")[1], u).replace("</a>", "]]")
    for a, b in (("<strong>", "**"), ("</strong>", "**"), ("<em>", "__"), ("</em>", "__"), ("<br>", "|")):
        u = u.replace(a, b)
    return u, fs, sp, link


def decodifica(t, fs, sp, link):
    usate = [int(k) for k in re.findall(r"\$(\d+)\$", t)]
    assert sorted(set(usate)) == list(range(1, len(fs) + 1)), f"formule: {usate} su {len(fs)}: {t[:90]}"
    assert t.count("#") == len(sp) and t.count("[[") == len(link) and t.count("**") % 2 == 0 and t.count("__") % 2 == 0, t[:90]
    t = t.replace("|", "<br>")
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"__(.+?)__", r"<em>\1</em>", t)
    for s in sp:
        t = t.replace("#", s, 1)
    for a in link:
        t = t.replace("[[", a, 1).replace("]]", "</a>", 1)
    return re.sub(r"\$(\d+)\$", lambda m: formula_en(fs[int(m.group(1)) - 1]), t)


def ha_testo(u):
    return re.search(r"[A-Za-zÀ-ÿ]", re.sub(r"\$\d+\$|<[^>]+>|&\w+;", "", u)) is not None


def pezzi(html):
    """Divide il file in marcatori di blocco e unità di testo, senza spezzare le formule."""
    fs = []
    h = FORMULA.sub(lambda m: (fs.append(m.group(0)), f"\x00{len(fs) - 1}\x00")[1], html)
    return [re.sub(r"\x00(\d+)\x00", lambda m: fs[int(m.group(1))], x) for x in BLOCCO.split(h)]


def cartella(cap):
    trovate = list((RADICE / "sorgenti").glob(f"parte-*/{cap}"))
    assert len(trovate) == 1, f"{cap}: {trovate}"
    return trovate[0]


def file_capitolo(cap):
    d = cartella(cap)
    conf = json.loads((d / "capitolo.json").read_text(encoding="utf-8"))
    return d, [f for p in conf["pagine"] for f in p["pezzi"]]


def unita(cap):
    d, files = file_capitolo(cap)
    viste = {}
    for f in files:
        for u in pezzi((d / f).read_text(encoding="utf-8")):
            u = u.strip()
            if u and not BLOCCO.fullmatch(u):
                c = codifica(u)
                if ha_testo(c[0]) and u not in viste:
                    viste[u] = len(viste) + 1
    return viste


def etichette(cap):
    d, files = file_capitolo(cap)
    if not (d / "figure.py").exists():
        return []
    spec = importlib.util.spec_from_file_location("fig", d / "figure.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = []
    for f in files:
        for nome in re.findall(r"<!--FIG:(\w+)-->", (d / f).read_text(encoding="utf-8")):
            s = getattr(m, nome)()
            for t in re.findall(r'aria-label="([^"]*)"', s) + re.findall(r"<text[^>]*>([^<]*)</text>", s):
                if re.search(r"[A-Za-zÀ-ÿ]{2}|ª", t) and t not in out:
                    out.append(t)
    return out


def parole(cap):
    """Le parole dentro \\text{...} che non sono già in PAROLE."""
    d, files = file_capitolo(cap)
    out = []
    for f in files:
        for u in FORMULA.findall((d / f).read_text(encoding="utf-8")):
            for t in re.findall(r"\\text\{([^}]*)\}", u):
                if re.search(r"[a-zà-ù]{2}|\b[aeo]\b", t) and t not in PAROLE and t.strip() not in MISURE and t not in out:
                    out.append(t)
    return out


if __name__ == "__main__":
    comando, cap = sys.argv[1:3]
    if comando == "estrai":
        for u, k in unita(cap).items():
            t, fs, _, _ = codifica(u)
            print(f"{k}\t" + re.sub(r"\$(\d+)\$", lambda m: f"${m.group(1)}:" + re.sub(r"\s+", " ", fs[int(m.group(1)) - 1][2:-2].strip()) + "$", t).replace("\n", " "))
        for k, t in enumerate(etichette(cap), 1):
            print(f"F{k}\t{t}")
        for k, t in enumerate(parole(cap), 1):
            print(f"T{k}\t{t}")
    else:
        trad = {}
        for riga in Path(sys.argv[3]).read_text(encoding="utf-8").splitlines():
            if riga.strip():
                k, t = riga.split("\t", 1)
                assert k not in trad, f"doppio {k}"
                trad[k] = t.strip() if k[0] != "T" else t
        viste, et, pa = unita(cap), etichette(cap), parole(cap)
        manca = ([k for k in viste.values() if str(k) not in trad] + [f"F{k}" for k in range(1, len(et) + 1) if f"F{k}" not in trad]
                 + [f"T{k}" for k in range(1, len(pa) + 1) if f"T{k}" not in trad])
        assert not manca, f"mancano: {manca}"
        # Gli spazi attorno alle parole nelle formule restano quelli dell'originale.
        PAROLE.update({t: re.match(r"\s*", t).group() + trad[f"T{k}"].strip() + re.search(r"\s*$", t).group() for k, t in enumerate(pa, 1)})
        d, files = file_capitolo(cap)
        out = RADICE / "sorgenti" / "en" / d.parent.name.replace("parte", "part") / cap.replace("cap", "ch")
        out.mkdir(parents=True, exist_ok=True)
        for f in files:
            res = []
            for u in pezzi((d / f).read_text(encoding="utf-8")):
                s = u.strip()
                if not s or BLOCCO.fullmatch(s):
                    res.append(u)
                    continue
                c, fs, sp, link = codifica(s)
                nuovo = decodifica(trad[str(viste[s])], fs, sp, link) if s in viste else (
                    FORMULA.sub(lambda m: formula_en(m.group(0)), s) if fs else formula_en(re.sub(r"(?<=\d)(?:&nbsp;|[\u00a0\u202f])(?=\d{3}(?!\d))", ",", re.sub(r"(?<=\d),(?=\d)", ".", s))))
                res.append(u.replace(s, nuovo))
            (out / f).write_text("".join(res), encoding="utf-8")
        (out / "figure.json").write_text(json.dumps({t: trad[f"F{k}"] for k, t in enumerate(et, 1)}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{cap}: {len(viste)} unità, {len(et)} etichette, {len(pa)} parole nelle formule")
