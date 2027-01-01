"""Figure del Capitolo 4. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi: blu f1 per l'incognita, il primo membro, la prima equazione; giallo f2 per i numeri noti,
il secondo membro, la seconda equazione; verde f4 per le soluzioni; rosso f3 per ciò che manca o si toglie.
"""
from fractions import Fraction as F

from disegno import MENO, Asse, Piano, arco, circle, freccia, graffa_o, graffa_v, line, n, poligono, punta, rect, svg, text


def sposta(dx, dy, parti):
    return f'<g transform="translate({dx} {dy})">' + "".join(parti) + "</g>"


def _spese(alto=0):
    p = Piano(0, 7, 0, 36, u=44, uy=6, margine=37)
    base = [p.griglia(1, 10)]
    rette = [p.retta(0, 0, 7, 35, "curve"), p.retta(0, 12, 7, 26, "curve2"), p.scritta(6.05, 34, "5x", "t1", "end"),
             p.scritta(6.95, 23.4, "2x + 12", "t2", "end", dy=17), p.scritta(7, 0, "ingressi", "small", "end", dy=32)]
    return p, base, rette


def piscina():
    p, base, rette = _spese()
    q = [p.retta(x, 5 * x, x, 2 * x + 12, "segno") + p.scritta(x, (7 * x + 12) / 2, 12 - 3 * x, "small", "end" if x == 3 else "start", dx=-4 if x == 3 else 5, dy=4) for x in range(4)]
    q += [p.guide(4, 20), p.punto(4, 20, cls="pt4"), p.scritta(4, 20, "4 ingressi, 20 €", "t4", "start", dx=9, dy=14)]
    return svg(p.w, p.h, base + [p.assi("", "€", range(1, 8), (10, 20, 30), mid="pi-a")] + rette + q,
               "Due rette che partono da 0 e da 12. La loro distanza verticale è 12, 9, 6, 3 per 0, 1, 2, 3 ingressi, e si annulla a 4 ingressi, dove la spesa è 20 euro.")


def conviene():
    p, base, rette = _spese()
    q = [p.area(lambda x: 5 * x, 4, 7, lambda x: 2 * x + 12, "res")]
    y = p.h + 22
    a = Asse(0, 7, p.X(0), p.X(7), y)
    q2 = [p.retta(4, 0, 4, 20, "guide"), line(p.X(4), p.Y(0) + 22, p.X(4), y - 6, "guide"), p.punto(4, 20, cls="pt4"),
          a.disegna(1, range(8)), line(a.X(4), y, a.X(7) + 12, y, "band4"), circle(a.X(4), y, 5, "vuoto4"), text(a.X(5.5), y - 11, "x &gt; 4", "t4")]
    return svg(p.w, y + 30, base + q + [p.assi("", "€", range(1, 8), (10, 20, 30), mid="co-a")] + rette + q2,
               "Le due rette della spesa. A destra di 4 la retta 5x sta sopra la retta 2x+12. Sotto, sulla linea dei numeri, il tratto a destra di 4, con 4 escluso.")


def bilancia(x=4, u=17):
    """In scala: un blocco x è largo u, il numero v è largo v/x·u."""
    def piatti(cx, sin, des):
        y = 92
        q = [poligono([(cx, y + 3), (cx - 11, y + 24), (cx + 11, y + 24)], "f0"), line(cx - 59, y, cx + 59, y, "segno")]
        for verso, (nx, num) in ((-1, sin), (1, des)):
            x0 = cx + (6 if verso > 0 else -6 - 3 * u)
            giu = y - 1
            if num:
                w = num / x * u
                q += [rect(x0 + (3 * u - w) / 2, giu - u, w, u, "f2"), text(x0 + 1.5 * u, giu - 4.5, num, "t2")]
                giu -= u
            righe = [min(3, nx), max(0, nx - 3)] if not num else [nx]
            for k in righe:
                for i in range(k):
                    xx = x0 + (3 * u - k * u) / 2 + i * u
                    q += [rect(xx, giu - u, u, u, "f1"), text(xx + u / 2, giu - 5, "x", "t1")]
                giu -= u
        return "".join(q)
    X = [64, 220, 376]
    p = [punta("bil-1")]
    p += [piatti(X[0], (5, 0), (2, 12)), piatti(X[1], (3, 0), (0, 12)), piatti(X[2], (1, 0), (0, 4))]
    for x1, x2, s in ((X[0], X[1], f"{MENO} 2x"), (X[1], X[2], ": 3")):
        m = (x1 + x2) / 2
        p += [freccia(m - 14, 92, m + 14, 92, "bil-1"), text(m, 80, s)]
    p += [text(X[0], 138, "5x = 2x + 12"), text(X[1], 138, "3x = 12"), text(X[2], 138, "x = 4", "t4")]
    return svg(440, 148, p, "Tre bilance in equilibrio. Prima cinque blocchi x contro due blocchi x e un 12. Poi tre blocchi x contro 12. Poi un blocco x contro 4.")


def macchina():
    scatole = [("x", 7, 34), (f"x {MENO} 3", 4, 58), (f"2(x {MENO} 3)", 8, 72), (f"2(x {MENO} 3) + 5", 13, 96)]
    ops = [(f"{MENO} 3", "+ 3"), ("· 2", ": 2"), ("+ 5", f"{MENO} 5")]
    p, x, y = [punta("mac-1"), punta("mac-2", "arrowhead1")], 6, 46
    for k, (s, v, w) in enumerate(scatole):
        p += [rect(x, y, w, 36, "f0"), text(x + w / 2, y + 23, s), text(x + w / 2, y + 62, v, "t4" if k == 0 else "t2" if k == 3 else "")]
        x += w
        if k < 3:
            a, b = x + 5, x + 49
            p += [freccia(a, y + 10, b, y + 10, "mac-2", "arc1"), freccia(b, y + 26, a, y + 26, "mac-1"),
                  text((a + b) / 2, y - 1, ops[k][0], "t1"), text((a + b) / 2, y + 46, ops[k][1], "t2")]
            x += 54
    p += [text(6, 18, "andata: si calcola", "small", "start"), text(x, 128, "ritorno: si scioglie", "small", "end")]
    return svg(x + 6, 136, p, "Da x si passa a x−3, a 2(x−3), a 2(x−3)+5 togliendo 3, moltiplicando per 2, aggiungendo 5. All'indietro da 13 si toglie 5, si divide per 2, si aggiunge 3: 13, 8, 4, 7.")


def tre_casi():
    casi = [("3x = x + 4", "una soluzione", lambda x: 3 * x, lambda x: x + 4), (f"2(x + 3) = 2x + 2", "nessuna", lambda x: 2 * x + 6, lambda x: 2 * x + 2),
            (f"3(x {MENO} 1) = 3x {MENO} 3", "tutti i numeri", lambda x: 3 * x - 3, lambda x: 3 * x - 3)]
    p = []
    for k, (eq, ris, f, g) in enumerate(casi):
        q = Piano(-1, 3, -4, 10, u=27, uy=9, margine=16)
        parti = [q.assi("x", "", mid=f"tc-{k}"), q.curva(f, cls="curve"), q.curva(g, cls="curve2" + (" tratt" if k == 2 else ""))]
        if k == 0:
            parti.append(q.punto(2, 6, cls="pt4"))
        parti += [text(q.w / 2, q.h + 12, eq), text(q.w / 2, q.h + 30, ris, "t3" if k == 1 else "t4")]
        p.append(sposta(4 + k * 148, 0, parti))
    return svg(440, 194, p, "Tre grafici. Due rette che si incrociano in un punto; due rette parallele; due rette sovrapposte.")


def eta(u=78):
    x0, p = 90, []
    for y, nome, pezzi in ((14, "3x + 10", "xx0x"), (62, "2(x + 10)", "xx00")):
        p.append(text(x0 - 8, y + 21, nome, "", "end"))
        for i, c in enumerate(pezzi):
            p += [rect(x0 + i * u, y, u, 32, "f1" if c == "x" else "f2"), text(x0 + (i + 0.5) * u, y + 21, "x" if c == "x" else 10, "t1" if c == "x" else "t2")]
    xs = x0 + 3 * u
    p += [line(xs, 4, xs, 104, "guide"), graffa_o(x0 + 2, xs - 2, 100), text((x0 + xs) / 2, 121, "in comune: 2x + 10", "small"), text(xs + u / 2, 121, "x = 10", "t4")]
    return svg(410, 130, p, "Due barre lunghe uguali. Sopra: tre blocchi x e un blocco 10. Sotto: due blocchi x e due blocchi 10. Tolti i blocchi in comune restano x sopra e 10 sotto.")


def treni():
    x0, y = 30, 62
    p = [punta("tr-1", "arrowhead1"), punta("tr-2"), rect(x0, y, 200, 14, "f1"), rect(x0 + 200, y, 180, 14, "f2")]
    p += [freccia(x0 + 4, y - 9, x0 + 194, y - 9, "tr-1", "arc1"), freccia(x0 + 376, y - 9, x0 + 206, y - 9, "tr-2")]
    p += [text(x0 + 100, y - 32, "80 km/h per 2,5 ore"), text(x0 + 100, y - 16, "200 km", "t1"), text(x0 + 290, y - 32, "120 km/h per 1,5 ore"), text(x0 + 290, y - 16, "180 km", "t2")]
    p += [circle(x0 + 200, y + 7, 5, "pt4"), text(x0 + 200, y + 34, "incontro, ore 11:30", "t4"), text(x0, y + 34, "parte alle 9", "small", "start"), text(x0 + 380, y + 34, "parte alle 10", "small", "end")]
    return svg(440, 104, p, "Un segmento di 380 km diviso nel punto d'incontro: 200 km percorsi dal primo treno, 180 dal secondo.")


def miscuglio():
    x0, y0, k, h = 48, 186, 0.8, 4
    X, Y = lambda g: x0 + k * g, lambda c: y0 - h * c
    p = [punta("mi-1", "arrowhead3"), rect(X(0), Y(10), 300 * k, 10 * h, "f1"), rect(X(300), Y(40), 150 * k, 40 * h, "f2"),
         rect(X(0), Y(20), 300 * k, 10 * h, "hole"), rect(X(300), Y(40), 150 * k, 20 * h, "hole"),
         line(X(0) - 6, Y(20), X(450) + 8, Y(20), "curve4")]
    p += [text(X(0) - 10, Y(10) + 4, "10%", "small", "end"), text(X(0) - 10, Y(20) + 4, "20%", "t4", "end"), text(X(300) - 8, Y(40) + 11, "40%", "small", "end")]
    p += [text(X(150), Y(15) + 5, "vuoto: 300 · 10", "t3"), text(X(375), Y(30) + 5, "x · 20", "t3"), text(X(150), Y(5) + 5, "sale: 300 · 10%", "t1")]
    p += [f'<path class="arc3" d="M{X(300) + 14} {Y(34)} Q{X(265)} {Y(38)} {X(240)} {Y(21)}" marker-end="url(#mi-1)"/>']
    p += [graffa_o(X(0) + 1, X(300) - 1, y0 + 4), graffa_o(X(300) + 1, X(450) - 1, y0 + 4), text(X(150), y0 + 26, "300 g"), text(X(375), y0 + 26, "x grammi")]
    return svg(424, 218, p, "Due rettangoli affiancati: base 300 e altezza 10 per cento, base x e altezza 40 per cento. Una linea al 20 per cento: ciò che sporge sopra il secondo riempie il vuoto sopra il primo.")


def lavoro():
    p, w, s = [], 96, 11
    for k in range(3):
        x0, y0 = 14 + k * 124, 14
        fatti = ["f1"] * 2 + (["f1"] * 2 + ["f2"] * 3) * k
        for i in range(12):
            p.append(rect(x0, y0 + (11 - i) * s, w, s, fatti[i] if i < len(fatti) else "tick"))
        p += [text(x0 + w / 2, y0 + 12 * s + 20, f"dopo {k + 1} or{'a' if k == 0 else 'e'}", "small"), text(x0 + w / 2, y0 + 12 * s + 38, f"{len(fatti)} su 12", "t4" if k == 2 else "")]
    return svg(372, 192, p, "Tre vasche divise in 12 strati. Dopo un'ora 2 strati pieni, dopo due ore 7, dopo tre ore 12. In ogni ora 2 strati vengono dal primo rubinetto e, dalla seconda ora, 3 dal secondo.")


def verso(u=20):
    p = []
    for k, c in enumerate((2, -2)):
        cx, a, b = 110 + k * 220, 40, 130
        q = [punta(f"ve-{k}g", "grigio"), punta(f"ve-{k}1", "arrowhead1"), punta(f"ve-{k}2")]
        for y in (a, b):
            q.append(line(cx - 4.7 * u, y, cx + 4.7 * u, y, "axis"))
            q += [line(cx + v * u, y - 4, cx + v * u, y + 4) for v in range(-4, 5)]
        for v in (-1, 0, 1, 2):
            t = {1: "1", 2: "2"}.get(v, "g")
            q.append(freccia(cx + v * u, a + 5, cx + c * v * u, b - 6, f"ve-{k}{t}", {1: "arc1", 2: "arc"}.get(v, "tick")))
            tc = {1: "t1", 2: "t2"}.get(v, "small")
            q += [text(cx + v * u, a - 9, n(v), tc), text(cx + c * v * u, b + 19, n(c * v), tc)]
        q.append(text(cx, 14, "si moltiplica per " + n(c), "big"))
        p += q
    p += [text(110, 172, "1 &lt; 2 diventa 2 &lt; 4"), text(330, 172, f"1 &lt; 2 diventa {MENO}2 &gt; {MENO}4")]
    return svg(440, 182, p, "Due coppie di linee dei numeri. A sinistra 1 e 2 vanno in 2 e 4, nello stesso ordine. A destra vanno in −2 e −4, in ordine scambiato.")


def sistema_dis():
    p, X0, X1 = [], 96, 380
    v0, v1 = -5, 6
    righe = [(34, "x &gt; −2", "1", [(-2, 6.4)], [(-2, "vuoto")], "t1"), (76, "x ≤ 3", "2", [(-5.4, 3)], [(3, "pieno")], "t2"), (124, "insieme", "4", [(-2, 3)], [(-2, "vuoto"), (3, "pieno")], "t4")]
    X = Asse(v0, v1, X0, X1, 0).X
    p += [line(X(v), 22, X(v), 124, "guide") for v in (-2, 3)]
    for y, nome, c, tratti, punti, tc in righe:
        a = Asse(v0, v1, X0, X1, y)
        p.append(a.disegna(1, range(v0, v1 + 1) if c == "4" else (), tacca=3))
        p += [line(X(F(str(s))), y, X(F(str(t))), y, "band" if c == "2" else f"band{c}") for s, t in tratti]
        p += [circle(X(v), y, 5, f"{t}{c}") for v, t in punti] + [text(8, y + 5, nome, tc, "start")]
    return svg(404, 152, p, "Tre linee dei numeri. Sopra il tratto a destra di −2, in mezzo il tratto fino a 3 compreso, sotto la parte comune: da −2 escluso a 3 compreso.")


def _schema(zeri, righe, finale, buoni, estremi, esclusi=(), x0=96, w=82, nome="prodotto", descr=""):
    """Schema dei segni. righe: (nome, segni per tratto, zero annullato); buoni: tratti che danno la soluzione."""
    N = len(zeri) + 1
    xb = [x0 + w * (i + 1) for i in range(len(zeri))]
    X = lambda i: x0 + w * (i + 0.5)
    fine = x0 + w * N
    dy, y = 32, 34
    ultimo = y + dy * len(righe)
    p = [rect(x0 + w * i, ultimo + 6, w, dy - 2, "res") for i in buoni]
    p += [line(x0 - 4, y, fine + 8, y, "axis")] + [text(x, y - 12, n(z), "") for x, z in zip(xb, zeri)]
    p += [line(x, y - 5, x, ultimo + dy + 6, "tick") for x in xb]
    for k, (s, segni, z) in enumerate(righe):
        yy = y + dy * k + 24
        p.append(text(6, yy, s, "", "start"))
        p += [text(X(i), yy, "+" if v > 0 else MENO, "big") for i, v in enumerate(segni)]
        p += [circle(xb[z], yy - 5, 8, "f0"), text(xb[z], yy - 0.5, "0", "small")]
    p.append(line(6, ultimo + 6, fine + 8, ultimo + 6, "axis"))
    yy = ultimo + 27
    p.append(text(6, yy, nome, "t4", "start"))
    p += [text(X(i), yy, "+" if v > 0 else MENO, "big") for i, v in enumerate(finale)]
    for i, x in enumerate(xb):
        p += [circle(x, yy - 5, 8, "f0"), text(x, yy - 0.5, "×" if i in esclusi else "0", "small")]
    return svg(fine + 14, ultimo + dy + 12, p, descr)


def segni_prodotto():
    f = [lambda x: x + 2, lambda x: x - 1, lambda x: 4 - x]
    prove = [-3, 0, 2, 5]
    s = [[1 if g(v) > 0 else -1 for v in prove] for g in f]
    fin = [a * b * c for a, b, c in zip(*s)]
    return _schema([-2, 1, 4], [("x + 2", s[0], 0), (f"x {MENO} 1", s[1], 1), (f"4 {MENO} x", s[2], 2)], fin, [i for i, v in enumerate(fin) if v > 0], None,
                   descr="Schema dei segni di x+2, x−1 e 4−x nei quattro tratti separati da −2, 1 e 4. Il prodotto è positivo a sinistra di −2 e tra 1 e 4.")


def segni_fratta():
    prove = [0, 3, 5]
    s = [[1 if g(v) > 0 else -1 for v in prove] for g in (lambda x: 7 - 2 * x, lambda x: x - 2)]
    fin = [a * b for a, b in zip(*s)]
    return _schema([2, F(7, 2)], [(f"7 {MENO} 2x", s[0], 1), (f"x {MENO} 2", s[1], 0)], fin, [i for i, v in enumerate(fin) if v > 0], None, esclusi=(0,), w=96, nome="frazione",
                   descr="Schema dei segni di 7−2x e x−2 nei tre tratti separati da 2 e 7/2. La frazione è positiva solo tra 2 e 7/2, e in 2 non esiste.")


r1 = lambda x: (12 - 2 * x) / 3
r2 = lambda x: 14 - 4 * x


def retta():
    p = Piano(-1, 8, -1, 5, u=40)
    q = [p.griglia(), p.assi(tacche_x=(3, 6), tacche_y=(2,), mid="re-a")]
    q += [p.retta(-1, r1(-1), 0, 4, "curve tratt"), p.retta(0, 4, 6, 0, "curve"), p.retta(6, 0, 7.5, -1, "curve tratt")]
    q += [punta("re-1"), freccia(p.X(0) + 5, p.Y(4), p.X(3), p.Y(4), "re-1"), freccia(p.X(3), p.Y(4), p.X(3), p.Y(2) - 6, "re-1"),
          freccia(p.X(3) + 5, p.Y(2), p.X(6), p.Y(2), "re-1"), freccia(p.X(6), p.Y(2), p.X(6), p.Y(0) - 6, "re-1")]
    q += [p.scritta(2, 4, "+3", "t2", dy=-7), p.scritta(3, 3, f"{MENO}2", "t2", "start", dx=7, dy=4), p.scritta(4.5, 2, "+3", "t2", dy=-7), p.scritta(6, 1, f"{MENO}2", "t2", "start", dx=7, dy=4)]
    q += [p.punto(x, r1(x), cls="pt1") for x in (0, 1.5, 3, 4.5, 6)]
    q += [p.scritta(0, 4, "(0, 4)", "t1", "start", dx=8, dy=-9), p.scritta(3, 2, "(3, 2)", "t1", "end", dx=-4, dy=18), p.scritta(6, 0, "(6, 0)", "t1", "start", dx=9, dy=-8)]
    return svg(p.w, p.h, q, "Le coppie (0,4), (3,2), (6,0) e altre stanno su una stessa retta che scende: ogni 3 unità a destra scende di 2.")


def _due(extra=()):
    p = Piano(-1, 7, -1, 6, u=42)
    q = [p.griglia(), p.assi(tacche_x=(1, 2, 4, 5, 6) if extra else (1, 2, 3, 4, 5, 6), tacche_y=(1, 3, 4, 5) if extra else (1, 2, 3, 4, 5), mid="du-" + ("b" if extra else "a"))]
    q += list(extra[0](p)) if extra else []
    q += [p.retta(-1, r1(-1), 7, r1(7), "curve"), p.retta(2, 6, 3.75, -1, "curve2")]
    return p, q


def incontro():
    p, q = _due()
    q += [p.scritta(5.1, r1(5.1), "2x + 3y = 12", "t1", "start", dx=2, dy=-9), p.scritta(2.25, 5, "4x + y = 14", "t2", "start", dx=10, dy=4), p.guide(3, 2), p.punto(3, 2, "(3, 2)", 10, -4, "pt4", "t4")]
    return svg(p.w, p.h, q, "Due rette nel piano, 2x+3y=12 e 4x+y=14. Si incontrano nel punto (3, 2).")


def fascio():
    p, q = _due((lambda p: [p.retta(1.7, 3.95, 5, -1, "guide")],))
    q += [p.retta(3, -1, 3, 6, "curve4"), p.retta(-1, 2, 7, 2, "curve4"), p.punto(3, 2, cls="pt4")]
    q += [p.scritta(5.1, r1(5.1), "2x + 3y = 12", "t1", "start", dx=2, dy=-9), p.scritta(2.2, 5.2, "4x + y = 14", "t2", "end", dx=-7, dy=4), p.scritta(6.9, 2, "y = 2", "t4", "end", dy=-8),
          p.scritta(3, 5.6, "x = 3", "t4", "start", dx=8, dy=4), p.scritta(5, -0.9, "6x + 4y = 26", "small", "start", dx=5)]
    return svg(p.w, p.h, q, "Cinque rette che passano tutte per (3, 2): le due del sistema, la loro somma, la retta orizzontale y=2 e quella verticale x=3.")


def casi_rette():
    parti = []
    for k in range(2):
        p = Piano(-1, 7, -1, 5, u=22, margine=18)
        g = [p.griglia(), p.assi(mid=f"cr-{k}"), p.retta(-1, r1(-1), 7, r1(7), "curve")]
        g.append(p.retta(-1, 11 / 3, 6, -1, "curve2") if k == 0 else p.retta(-1, r1(-1), 7, r1(7), "curve2 tratt"))
        g += [p.scritta(1.6, r1(1.6), "2x + 3y = 12", "t1", "start", dx=4, dy=-6)] if k == 0 else [p.scritta(1.2, r1(1.2), "2x + 3y = 12", "t1", "start", dx=5, dy=-22), p.scritta(1.2, r1(1.2), "4x + 6y = 24", "t2", "start", dx=5, dy=-6)]
        if k == 0:
            g.append(p.scritta(4.9, -0.75, "4x + 6y = 18", "t2", "end"))
        g.append(text(p.w / 2, p.h + 12, ("nessuna soluzione", "infinite soluzioni")[k], "t4" if k else "t3"))
        parti.append(sposta(4 + k * 220, 7, g))
    return svg(436, 196, parti, "A sinistra due rette parallele senza punti in comune. A destra due rette sovrapposte.")


def determinante(a=5, b=1, c=2, d=3, u=46):
    x0, y0 = 34, 214
    P = lambda x, y: (x0 + x * u, y0 - y * u)
    pol = lambda cls, *v: poligono([P(*q) for q in v], cls)
    T = lambda x, y, s, cls="", anc="middle", dx=0, dy=0: text(P(x, y)[0] + dx, P(x, y)[1] + dy, s, cls, anc)
    p = [punta("de-1", "p1"), punta("de-2", "p2")]
    p += [pol("f3", (a, 0), (a + c, 0), (a + c, b), (a, b)), pol("f3", (0, d), (c, d), (c, b + d), (0, b + d)),
          pol("f1", (0, 0), (a, 0), (a, b)), pol("f1", (c, d), (a + c, b + d), (c, b + d)),
          pol("f2", (0, 0), (c, d), (0, d)), pol("f2", (a, b), (a + c, b), (a + c, b + d)),
          pol("f4", (0, 0), (a, b), (a + c, b + d), (c, d))]
    p += [T(a + c / 2, b / 2, "bc", "t3", dy=5), T(c / 2, d + b / 2, "bc", "t3", dy=5), T(a * 0.72, b * 0.3, "ab : 2", "t1", dy=5), T(c + a * 0.28, d + b * 0.7, "ab : 2", "t1", dy=5),
          T(c * 0.32, d * 0.68, "cd : 2", "t2", dy=5), T(a + c * 0.68, b + d * 0.32, "cd : 2", "t2", dy=5), T((a + c) / 2, (b + d) / 2, "ad − bc", "big", dy=5)]
    (ox, oy), (ax, ay), (cx, cy) = P(0, 0), P(a, b), P(c, d)
    p += [f'<line class="curve" x1="{ox}" y1="{oy}" x2="{ax}" y2="{ay}" marker-end="url(#de-1)"/>', f'<line class="curve2" x1="{ox}" y1="{oy}" x2="{cx}" y2="{cy}" marker-end="url(#de-2)"/>']
    p += [T(a / 2, 0, "a", "v", dy=18), T(a + c / 2, 0, "c", "v", dy=18), T(a + c, b / 2, "b", "v", "start", 8, 5), T(a + c, b + d / 2, "d", "v", "start", 8, 5),
          T(0, d / 2, "d", "v", "end", -8, 5), T(0, d + b / 2, "b", "v", "end", -8, 5), T(c / 2, b + d, "c", "v", dy=-8), T(c + a / 2, b + d, "a", "v", dy=-8)]
    return svg(x0 + (a + c) * u + 28, y0 + 26, p, "Un rettangolo di lati a+c e b+d. Dentro, il parallelogramma costruito sulle due frecce. Fuori dal parallelogramma: due rettangoli bc, due triangoli di area ab mezzi, due di area cd mezzi.")
