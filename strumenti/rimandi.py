#!/usr/bin/env python3
"""Controlla che ogni paragrafo citato esista: «paragrafo 2.4», «Capitolo 5, paragrafi 1.2 e 1.3».

Uso: python3 strumenti/rimandi.py [capNN ...]     (senza argomenti: tutti i capitoli)
"""
import json
import re
import sys

from costruisci import RADICE

NUM = r"\d+\.\d+"
ELENCO = rf"{NUM}(?:(?:, | e | o |-|–| ed? )(?:(?:il |al |del |i |dal )?(?:paragraf[oi] )?)?{NUM})*"


def testo(d, tutto=True):
    conf = json.loads((d / "capitolo.json").read_text(encoding="utf-8"))
    pezzi = [p for pag in conf["pagine"] for p in pag["pezzi"]] if tutto else conf["pagine"][0]["pezzi"]
    return "\n".join((d / p).read_text(encoding="utf-8") for p in pezzi)


def completo(d):
    """Un capitolo ancora a metà non si legge: per i suoi paragrafi fa fede PIANO.md."""
    if not (d / "capitolo.json").exists():
        return False
    return all((d / p).exists() for pag in json.loads((d / "capitolo.json").read_text(encoding="utf-8"))["pagine"] for p in pag["pezzi"])


cartelle = {int(d.name[3:]): d for d in RADICE.glob("sorgenti/parte-*/cap*") if completo(d)}
esiste = {n: set(re.findall(rf'<h3><span class="n">({NUM})</span>', testo(d, False))) for n, d in cartelle.items()}
piano, n = {}, None
for r in (RADICE / "sorgenti" / "PIANO.md").read_text(encoding="utf-8").splitlines():
    if m := re.match(r"## Capitolo (\d+)", r):
        n = int(m[1]); piano[n] = set()
    elif n and (m := re.match(rf"- ({NUM}) ", r)):
        piano[n].add(m[1])

male = 0
for n, d in sorted(cartelle.items()):
    if len(sys.argv) > 1 and d.name not in sys.argv[1:]:
        continue
    if n in piano and (manca := piano[n] - esiste[n]):
        male += 1
        print(f"{d.name}: mancano rispetto al piano {sorted(manca)}")
    t = re.sub(r"<[^>]+>", "", testo(d)).replace("\n", " ")
    t = re.sub(r"\s+", " ", t)
    fuori = []
    # Citazioni con il capitolo davanti: «Capitolo 5, paragrafo 1.3», «Capitolo 5, 1.3», «paragrafo 1.3 del Capitolo 5».
    for m in re.finditer(rf"Capitolo (\d+)(?:,? \(?(?:al |il |nel |ai |i )?paragraf[oi]|,| \() ({ELENCO})", t):
        fuori.append(m.span()); c = int(m[1])
        for x in re.findall(NUM, m[2]):
            if x not in esiste.get(c, piano.get(c, set())):
                male += 1; print(f"{d.name}: «{m[0]}»: il {x} non c'è nel Capitolo {c}")
    for m in re.finditer(rf"paragraf[oi] ({ELENCO}) del Capitolo (\d+)", t):
        fuori.append(m.span()); c = int(m[2])
        for x in re.findall(NUM, m[1]):
            if x not in esiste.get(c, piano.get(c, set())):
                male += 1; print(f"{d.name}: «{m[0]}»: il {x} non c'è nel Capitolo {c}")
    for m in re.finditer(rf"(?:[Pp]aragraf[oi]|Da rivedere:|\brivedere:?) ({ELENCO})", t):
        if any(a <= m.start() < b for a, b in fuori):
            continue
        for x in re.findall(NUM, m[1]):
            if x not in esiste[n]:
                male += 1; print(f"{d.name}: «{t[max(0, m.start() - 40):m.end()]}»: il {x} non c'è in questo capitolo")
print("rimandi a posto" if not male else f"{male} da guardare")
