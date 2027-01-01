"""Figure del Capitolo 10. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi: la funzione di partenza è blu (f1), il passaggio intermedio o la seconda funzione giallo (f2),
il risultato (grafico trasformato, somma, inversa, ciò che passa) verde (f4), ciò che non va o scende rosso (f3).
"""
from math import cbrt, cos, floor, radians, sin, sqrt

from disegno import MENO, Asse, Piano, _f, circle, freccia, graffa_o, graffa_v, line, path, poligono, punta, rect, svg, text

V = lambda x: x * (12 - 2 * x) ** 2
cubica = lambda x: x**3 - 3 * x
palla = lambda t: 20 * t - 5 * t * t


def volo(g):
    """Altezza della palla quando il suo cronometro segna g(t); errore fuori dal volo."""
    def h(t):
        s = g(t)
        if not -1e-9 <= s <= 4 + 1e-9:
            raise ValueError
        return max(palla(s), 0)
    return h


def affianca(pannelli, dist=8, sotto=0, sopra=9):
    """Mette fianco a fianco più disegni (larghezza, altezza, contenuto), allineati in basso."""
    H, x, out = max(h for _, h, _ in pannelli) + sopra, 0, []
    for w, h, c in pannelli:
        out.append(f'<g transform="translate({_f(x)} {_f(H - h)})">{c}</g>')
        x += w + dist
    return x - dist, H + sotto, out


def frec(x1, y1, x2, y2, mid, cls="arc"):
    return freccia(x1, y1, x2, y2, mid, cls)


# --- 1 ------------------------------------------------------------------------------------------------

def scatola(x=2, u=12):
    L, b = 12 * u, (12 - 2 * x) * u
    c, x0, y0 = x * u, 34, 30
    p = [rect(x0 + c, y0, b, c, "f2"), rect(x0 + c, y0 + c + b, b, c, "f2"), rect(x0, y0 + c, c, b, "f2"), rect(x0 + c + b, y0 + c, c, b, "f2"),
         rect(x0 + c, y0 + c, b, b, "f1")]
    p += [rect(x0 + i * (c + b), y0 + j * (c + b), c, c, "hole") for i in (0, 1) for j in (0, 1)]
    p += [text(x0 + c / 2, y0 - 8, "x", "v"), text(x0 - 11, y0 + c / 2 + 5, "x", "v"), text(x0 + c + b / 2, y0 - 8, "12 − 2x"),
          graffa_o(x0, x0 + L, y0 + L + 6), text(x0 + L / 2, y0 + L + 29, "12")]
    # scatola in assonometria, stessa scala
    C, S = cos(radians(30)), sin(radians(30))
    ox, oy = 306, 62
    P = lambda i, j, k: (ox + (i - j) * C, oy + (i + j) * S - k)
    f = lambda q, cls: poligono([P(*v) for v in q], cls)
    p += [f([(0, 0, 0), (b, 0, 0), (b, b, 0), (0, b, 0)], "f1"),
          f([(0, 0, 0), (b, 0, 0), (b, 0, c), (0, 0, c)], "f2"), f([(0, 0, 0), (0, b, 0), (0, b, c), (0, 0, c)], "f2"),
          f([(b, 0, 0), (b, b, 0), (b, b, c), (b, 0, c)], "f2"), f([(0, b, 0), (b, b, 0), (b, b, c), (0, b, c)], "f2")]
    a1, a2 = P(0, b, 0), P(b, b, 0)
    p += [text((a1[0] + a2[0]) / 2 - 22, (a1[1] + a2[1]) / 2 + 18, "12 − 2x"), text(2 * ox - (a1[0] + a2[0]) / 2 + 22, (a1[1] + a2[1]) / 2 + 18, "12 − 2x")]
    q = P(b, 0, 0)
    p += [graffa_v(q[0] + 4, q[1], q[1] - c), text(q[0] + 18, q[1] - c / 2 + 5, "x", "v")]
    return svg(418, 210, p, "A sinistra un foglio quadrato di lato 12 con quattro quadrati di lato x tratteggiati agli angoli. "
                            "A destra la scatola che si ottiene piegando i bordi, con base di lato 12 meno 2x e altezza x.")


def frecce():
    casi = [([(0, 0), (1, 0), (2, 2)], "è una funzione", "", "f4"), ([(0, 0), (1, 1), (1, 2), (2, 2)], "non è una funzione", "due uscite", "f3"),
            ([(0, 0), (2, 1)], "non è una funzione", "nessuna uscita", "f3")]
    pann = []
    for k, (coppie, t1, t2, _) in enumerate(casi):
        ys = [34, 70, 106]
        xa, xb = 24, 106
        c = [punta(f"fr-{k}", "arrowhead1")]
        c += [f'<ellipse class="f0" cx="{x}" cy="70" rx="17" ry="58"/>' for x in (xa, xb)]
        for i, j in coppie:
            male = k == 1 and i == 1
            c.append(frec(xa + 6, ys[i], xb - 7, ys[j], f"fr-{k}r" if male else f"fr-{k}", "arc3" if male else "arc1"))
        if k:
            c.insert(0, punta(f"fr-{k}r", "arrowhead3"))
        c += [circle(xa, y, 4.2, "pt3" if (k and i == 1) else "pt") for i, y in enumerate(ys)] + [circle(xb, y, 4.2) for y in ys]
        c += [text(65, 148, t1, "t4" if k == 0 else "t3"), text(65, 164, t2, "small") if t2 else ""]
        pann.append((130, 172, "".join(c)))
    w, h, out = affianca(pann, 12)
    return svg(w, h, out, "Tre schemi di frecce tra due insiemi. Nel primo ogni partenza ha una freccia. Nel secondo un punto ne ha due. Nel terzo un punto non ne ha.")


def grafico_v():
    p = Piano(0, 6.5, 0, 140, u=50, uy=1.42, margine=36)
    c = [p.griglia(1, 20), p.retta(0, 0, 6, 0, "band"), p.retta(0, 0, 0, 128, "band4"), p.guide(3, 108), p.guide(2, 128),
         p.assi(ny="V", tacche_x=range(1, 7), tacche_y=(50, 108, 128), mid="gv"), p.curva(V, 0, 6), p.vuoto(0, 0), p.vuoto(6, 0)]
    c += [p.punto(x, V(x), cls="pt1") for x in (1, 2, 3, 4, 5)]
    c += [p.scritta(3, 108, "(3, 108)", "t1", "start", 10, 2), p.scritta(2, 128, "(2, 128)", "t1", "start", 8, -6)]
    return svg(p.w, p.h, c, "Grafico del volume della scatola al variare del taglio tra 0 e 6: sale fino a 128 per x uguale 2, poi scende a zero. Dominio e immagine sono evidenziati sugli assi.")


def verticale():
    p = Piano(-6, 6, -6, 6, u=19, margine=22)
    c = [p.griglia(), p.assi(tacche_x=((-5, ""), (5, "")), tacche_y=((-5, ""), (5, "")), mid="ve"), p.retta(3, -6, 3, 6, "curve3 tratt"),
         p.curva(lambda x: sqrt(max(25 - x * x, 0)), -5, 5), p.curva(lambda x: -sqrt(max(25 - x * x, 0)), -5, 5, "curve2"),
         p.punto(3, 4, "(3, 4)", 8, -6, "pt3", "t3"), p.punto(3, -4, "(3, −4)", 8, 16, "pt3", "t3"),
         p.scritta(5, 0, "5", "small", "start", 5, 16), p.scritta(-5, 0, "−5", "small", "end", -5, 16), p.scritta(0, 5, "5", "small", "end", -8, -5), p.scritta(0, -5, "−5", "small", "end", -8, 15)]
    return svg(p.w + 26, p.h, c, "Circonferenza di raggio 5. La retta verticale x uguale 3 la incontra in due punti, di ordinata 4 e meno 4.")


def scaglioni():
    T = lambda x: 0.2 * x if x <= 10 else 2 + 0.3 * (x - 10)
    pann = []
    for k in range(2):
        p = Piano(0, 20, 0, 6, u=7.6, uy=25, margine=24)
        c = [p.griglia(5, 1), p.assi(ny="T", tacche_x=(10, 20), tacche_y=(2,) if k == 0 else (2, 3), mid=f"sc-{k}")]
        c += [p.retta(10, 0, 10, 2 if k == 0 else 3, "guide"), p.retta(0, 2, 10, 2, "guide"), p.curva(T, 0, 10, passi=2)]
        if k == 0:
            c += [p.curva(T, 10, 20, passi=2), p.punto(10, 2, cls="pt1"), p.scritta(4.4, 1.55, "20%", "t1"), p.scritta(14.2, 4.0, "30%", "t1")]
        else:
            c += [p.curva(lambda x: 0.3 * x, 10, 20, "curve3", 2), p.retta(0, 3, 10, 3, "guide"), p.retta(0, 0, 10, 3, "guide"), p.punto(10, 2, cls="pt1"),
                  p.vuoto(10, 3, "var(--f3-line)"), p.scritta(14.0, 5.1, "30% di tutto", "t3", "end", 4)]
        pann.append((p.w, p.h, "".join(c)))
    w, h, out = affianca(pann, 10)
    return svg(w, h, out, "Due grafici dell'imposta in funzione del reddito, in migliaia di euro. A sinistra due segmenti con pendenze diverse che si toccano in 10. A destra un salto da 2 a 3 in corrispondenza di 10.")


def tratti():
    R, U, M = 3, 18, 15
    pann = []
    for k in range(3):
        p = Piano(-R, R, -R, R, u=U, margine=M)
        c = [p.griglia(), p.assi(mid=f"tr-{k}", tacche_x=(2,), tacche_y=(1, 3) if k == 0 else (1,))]
        if k == 0:
            c += [p.retta(-3, 3, 0, 0), p.retta(0, 0, 3, 3)]
        elif k == 1:
            c += [p.retta(-3, -1, 0, -1), p.retta(0, 1, 3, 1), p.vuoto(0, 1), p.vuoto(0, -1), p.punto(0, 0, cls="pt1")]
        else:
            for m in range(-3, 3):
                c += [p.retta(m, m, m + 1, m), p.punto(m, m, cls="pt1"), p.vuoto(m + 1, m)]
        c.append(text(p.w / 2, p.h + 12, ["|x|", "segno di x", "⌊x⌋"][k], "t1"))
        pann.append((p.w, p.h, "".join(c)))
    w, h, out = affianca(pann, 9, 18)
    return svg(w, h, out, "Tre grafici: il valore assoluto, a forma di V; il segno, che salta da meno 1 a 1 passando per 0; la parte intera, una scala di gradini lunghi 1.")


# --- 2 ------------------------------------------------------------------------------------------------

def _piano_cubica(mid, **k):
    p = Piano(-2.3, 2.3, -3.2, 3.2, u=62, uy=34, margine=24)
    return p, [p.griglia(), p.assi(mid=mid, **k)]


def segno_cubica():
    r = sqrt(3)
    p, c = _piano_cubica("se", tacche_y=(-2, 2))
    d = 2.1038  # qui la cubica vale 3
    c = [p.area(cubica, -r, 0, cls="f4"), p.area(cubica, r, d, cls="f4"), p.area(cubica, 0, r, cls="f3"), p.area(cubica, -d, -r, cls="f3")] + c
    c += [p.curva(cubica, -2.13, 2.13)] + [p.punto(x, 0, cls="pt1") for x in (-r, 0, r)]
    c += [p.scritta(-r, 0, "−√3", "", "end", -7, -7), p.scritta(r, 0, "√3", "", "end", -3, -8), p.scritta(0, 0, "0", "", "start", 7, -7)]
    c += [p.scritta(-0.93, 0.8, "+", "big"), p.scritta(0.93, -1.05, MENO, "big"), p.scritta(-2.2, -1.6, MENO, "big", "middle", -4), p.scritta(2.2, 1.3, "+", "big", "middle", 2)]
    return svg(p.w, p.h, c, "Grafico di x al cubo meno 3x. Sta sopra l'asse x tra meno radice di 3 e 0 e dopo radice di 3; sta sotto negli altri due tratti.")


def corde():
    p, c = _piano_cubica("co", tacche_x=(-1, (1, "")), tacche_y=(-2, (2, "")))
    c += [p.guide(-1, 2), p.guide(1, -2), p.curva(cubica, -2.13, 2.13)]
    for a, b, cl, pt in ((-2.0, -1.25, "curve4", "pt4"), (-0.7, 0.75, "curve3", "pt3"), (1.2, 2.05, "curve4", "pt4")):
        c += [p.retta(a, cubica(a), b, cubica(b), cl), p.punto(a, cubica(a), cls=pt), p.punto(b, cubica(b), cls=pt)]
    c += [p.scritta(-2.0, 0.6, "sale", "t4", "middle", -4), p.scritta(0.55, 0.9, "scende", "t3"), p.scritta(1.98, 0.5, "sale", "t4", "start", 6),
          p.scritta(0, 2, "2", "small", "start", 8, 4), p.scritta(1, 0, "1", "small", "middle", 0, -8)]
    return svg(p.w + 14, p.h, c, "Grafico di x al cubo meno 3x con tre corde: due che salgono, nei tratti fuori da meno 1 e 1, e una che scende nel tratto centrale.")


def limitata():
    g = lambda x: x * x / (x * x + 1)
    p = Piano(-5, 5, 0, 1.25, u=34, uy=120, margine=26)
    c = [p.area(lambda x: 1, -5, 5, cls="res"), p.griglia(1, 0.5), p.assi(ny="", tacche_x=(-4, -2, 2, 4), mid="li"), p.retta(-5, 1, 5, 1, "curve3 tratt"),
         p.curva(g), p.punto(0, 0, cls="pt1"), p.scritta(4.2, 1, "y = 1", "t3", "middle", 0, -8), p.scritta(0, 1, "1", "small", "end", -7, -6), p.scritta(2.7, 0.66, "g(x)", "t1")]
    return svg(p.w, p.h, c, "Grafico di x al quadrato diviso x al quadrato più 1: parte da 0 e si avvicina alla retta y uguale 1 da entrambe le parti, senza toccarla.")


def pari_dispari():
    fp, fd = (lambda x: x**4 / 4 - x * x), (lambda x: x**3 / 4 - x)
    pann = []
    for k, (f, a) in enumerate(((fp, 2.3), (fd, 2.5))):
        p = Piano(-2.8, 2.8, -2.2, 2.4, u=31, uy=34, margine=18)
        b = -f(a) if k else f(a)
        c = [p.griglia(), p.assi(mid=f"pd-{k}"), p.retta(a, f(a), -a, b, "curve2 tratt"), p.curva(f), p.punto(a, f(a), cls="pt1"), p.punto(-a, b, cls="pt1")]
        c += [p.scritta(a, f(a), "(x, y)", "", "end", -9, 16 if k == 0 else -6),
              p.scritta(-a, b, "(−x, y)" if k == 0 else "(−x, −y)", "", "start", 9, 16)]
        c.append(text(p.w / 2, p.h + 12, "dispari" if k else "pari", "t1"))
        pann.append((p.w, p.h, "".join(c)))
    w, h, out = affianca(pann, 10, 18)
    return svg(w, h, out, "A sinistra un grafico simmetrico rispetto all'asse y, con due punti opposti uniti da un segmento orizzontale. A destra un grafico simmetrico rispetto all'origine, con due punti uniti da un segmento che passa per l'origine.")


def dente():
    p = Piano(-2, 4, 0, 1.35, u=58, uy=90, margine=24)
    c = [p.griglia(1, 1), p.assi(tacche_x=(-2, -1, 1, 2, 3, 4), mid="de"), punta("de-1")]
    for m in range(-2, 4):
        c += [p.retta(m, 0, m + 1, 1), p.punto(m, 0, cls="pt1"), p.vuoto(m + 1, 1)]
    c += [frec(p.X(1.3), p.Y(0.3), p.X(2.3) - 3, p.Y(0.3), "de-1"), p.punto(1.3, 0.3, cls="pt"), p.punto(2.3, 0.3, cls="pt"), p.scritta(1.86, 0.3, "+1", "t2", "middle", 0, -7),
          p.scritta(0, 1, "1", "small", "start", 10, 4)]
    return svg(p.w, p.h, c, "Grafico a denti di sega: in ogni intervallo tra due interi sale da 0 a 1, poi ricomincia da 0.")


def potenze():
    pann = []
    for k, (a, b, na, nb) in enumerate(((2, 4, "x²", "x⁴"), (3, 5, "x³", "x⁵"))):
        p = Piano(-1.6, 1.6, -2, 2, u=54, uy=44, margine=20)
        y = 2
        c = [p.griglia(), p.assi(tacche_x=(-1, 1), tacche_y=(-1, 1), mid=f"po-{k}"), p.curva(lambda x: x**a), p.curva(lambda x: x**b, cls="curve2"),
             p.punto(1, 1, cls="pt"), p.punto(-1, (-1) ** a, cls="pt")]
        c += [p.scritta(1.5, 1.72 if k == 0 else 1.85, na, "t1", "start", 0), p.scritta(1.05, 1.72 if k == 0 else 1.85, nb, "t2", "end", 0)]
        pann.append((p.w, p.h, "".join(c)))
    w, h, out = affianca(pann, 10)
    return svg(w, h, out, "A sinistra x al quadrato e x alla quarta, a destra x al cubo e x alla quinta. Tra 0 e 1 la potenza con l'esponente maggiore sta sotto, dopo 1 sta sopra.")


def reciproche_radici():
    pann = []
    p = Piano(-4, 4, -3, 4, u=22, uy=26, margine=20)
    c = [p.griglia(), p.assi(tacche_x=(1, 4), tacche_y=(1,), mid="rr-0")]
    for s in (-1, 1):
        c += [p.curva(lambda x: 1 / x, *sorted((s * 0.25, s * 4))), p.curva(lambda x: 1 / x**2, *sorted((s * 0.5, s * 4)), cls="curve2")]
    c += [p.punto(1, 1, cls="pt"), p.scritta(-2.1, 1.0, "1/x²", "t2"), p.scritta(-1.9, -1.4, "1/x", "t1")]
    pann.append((p.w, p.h, "".join(c)))
    p = Piano(-4, 4, -3, 4, u=22, uy=26, margine=20)
    c = [p.griglia(), p.assi(tacche_x=(1, 4), tacche_y=(2,), mid="rr-1"), p.curva(sqrt, 0, 4, passi=400), p.curva(cbrt, passi=401, cls="curve2"), p.punto(1, 1, cls="pt"),
         p.scritta(3.3, 2.25, "√x", "t1"), p.scritta(-3.0, -2.15, "∛x", "t2")]
    pann.append((p.w, p.h, "".join(c)))
    w, h, out = affianca(pann, 10)
    return svg(w, h, out, "A sinistra i grafici di 1 su x e 1 su x al quadrato, a destra quelli della radice quadrata e della radice cubica.")


def livelli():
    p, c = _piano_cubica("lv", tacche_x=(-1, 1))
    sol = {1: [-1.532, -0.347, 1.879], 2: [-1, 2], 3: [2.1038]}
    for k, t in ((3, "k = 3: una"), (2, "k = 2: due"), (1, "k = 1: tre")):
        c += [p.retta(-2.3, k, 2.3, k, "curve2 tratt"), p.scritta(2.3, k, t, "t2", "start", 8, 5)]
    c.append(p.curva(cubica, -2.14, 2.14))
    for k, xs in sol.items():
        for x in xs:
            assert abs(cubica(x) - k) < 4e-3
            c.append(p.punto(x, k, cls="pt"))
    return svg(p.w + 62, p.h, c, "Grafico di x al cubo meno 3x tagliato da tre rette orizzontali: ad altezza 3 un punto comune, ad altezza 2 due, ad altezza 1 tre.")


def due_grafici():
    p = Piano(-0.5, 6, -2.4, 4, u=46, uy=32, margine=24)
    c = [p.griglia(), p.assi(tacche_x=(1, 4), tacche_y=(-1, 2), mid="dg"), p.curva(sqrt, 0, 6, passi=400), p.curva(lambda x: -sqrt(x), 0, 5.6, "curve3 tratt", 400), p.curva(lambda x: x - 2, -0.4, 6, "curve2"),
         p.guide(4, 2), p.punto(4, 2, "(4, 2)", -8, -10, "pt4", "t4", "end"), p.punto(1, -1, "(1, −1)", -6, 30, "pt3", "t3")]
    c += [p.scritta(1.3, 1.1, "√x", "t1", "middle", 0, -12), p.scritta(5.1, -2.05, "−√x", "t3", "middle", 0, 0), p.scritta(5.35, 3.55, "x − 2", "t2", "end", -4)]
    return svg(p.w, p.h, c, "Grafici di radice di x e della retta x meno 2, che si incontrano in (4, 2). La retta incontra in (1, −1) il grafico tratteggiato di meno radice di x.")


# --- 3 ------------------------------------------------------------------------------------------------

def _piano_palla(mid, xmax=8, tx=(1, 2, 3, 4, 5, 6, 7)):
    p = Piano(0, xmax, 0, 24, u=44, uy=7.4, margine=26)
    return p, [p.griglia(1, 5), p.assi("t", "", tacche_x=tx, tacche_y=(10, 20), mid=mid)]


def sposta():
    p, c = _piano_palla("sp")
    c += [punta("sp-1"), p.curva(palla, 0, 4), p.curva(lambda t: palla(t - 3), 3, 7, "curve4")]
    for a in (1, 2):
        y = p.Y(palla(a))
        c += [frec(p.X(a) + 5, y, p.X(a + 3) - 6, y, "sp-1"), p.punto(a, palla(a), cls="pt1"), p.punto(a + 3, palla(a), cls="pt4"), text(p.X(a + 1.5), y - 6, "+3", "t2")]
    c += [p.scritta(0.3, 9, "f(t)", "t1", "start", 20), p.scritta(6.5, 11, "f(t − 3)", "t4", "start", 2)]
    return svg(p.w + 20, p.h, c, "Due archi uguali: l'altezza della prima palla, da 0 a 4 secondi, e quella della seconda, da 3 a 7. Ogni punto è spostato di 3 verso destra.")


def stringi():
    p, c = _piano_palla("st")
    c += [punta("st-1"), p.curva(lambda t: palla(t / 2), 0, 8, "curve2"), p.curva(palla, 0, 4), p.curva(lambda t: palla(2 * t), 0, 2, "curve4")]
    y = p.Y(20)
    c += [frec(p.X(2) - 5, y - 9, p.X(1) + 2, y - 9, "st-1"), frec(p.X(2) + 5, y - 9, p.X(4) - 2, y - 9, "st-1"), text(p.X(1.5), y - 15, ": 2", "t2"), text(p.X(3), y - 15, "· 2", "t2")]
    c += [p.punto(1, 20, cls="pt4"), p.punto(2, 20, cls="pt1"), p.punto(4, 20, cls="pt2")]
    c += [p.scritta(0.55, 3, "f(2t)", "t4", "start", 2), p.scritta(2.0, 6.5, "f(t)", "t1", "start", 18), p.scritta(6.9, 12, "f(t/2)", "t2", "start", 2)]
    return svg(p.w, p.h, c, "Tre archi alti 20: quello del lancio, lungo 4 secondi; quello a velocità doppia, lungo 2; quello al rallentatore, lungo 8.")


def quattro():
    p = Piano(-5, 5, -2.9, 2.9, u=36, uy=36, margine=22)
    c = [p.griglia(), p.assi(tacche_x=(-4, 4), tacche_y=(-2, 2), mid="qu")]
    for sx, sy, cl, pt, t, tc in ((1, 1, "curve", "pt1", "√x", "t1"), (-1, 1, "curve2", "pt2", "√(−x)", "t2"), (1, -1, "curve4", "pt4", "−√x", "t4"), (-1, -1, "curve3", "pt3", "−√(−x)", "t3")):
        c += [p.parametrica(lambda s: sx * s * s, lambda s: sy * s, 0, sqrt(5), cl), p.punto(4 * sx, 2 * sy, cls=pt), p.scritta(2.2 * sx, sy * 2.15, t, tc, "middle", 0, 5)]
    return svg(p.w, p.h, c, "Quattro rami di parabola orizzontali che partono dall'origine, uno per quadrante: radice di x, radice di meno x e i loro opposti.")


def moduli():
    f = lambda x: x * x - 4 * x
    pann = []
    for k in range(3):
        p = Piano(-5, 5, -4.6, 5.4, u=14, uy=15, margine=17)
        c = [p.griglia(), p.assi(tacche_x=(-4, 4), tacche_y=(4,) if k == 1 else (), mid=f"mo-{k}")]
        if k == 0:
            c.append(p.curva(f, passi=300))
        elif k == 1:
            c += [p.curva(f, 0, 4, "curve3 tratt"), p.curva(f, -1.05, 0), p.curva(f, 4, 5), p.curva(lambda x: -f(x), 0, 4, "curve4")]
        else:
            c += [p.curva(f, -1.2, 0, "curve3 tratt"), p.curva(f, 0, 5), p.curva(lambda x: f(-x), -5, 0, "curve4")]
        c.append(text(p.w / 2, p.h + 12, ["f(x)", "|f(x)|", "f(|x|)"][k], "t1" if k == 0 else "t4"))
        pann.append((p.w, p.h, "".join(c)))
    w, h, out = affianca(pann, 8, 18)
    return svg(w, h, out, "Tre grafici. Una parabola con zeri 0 e 4. La stessa con la parte sotto l'asse x ribaltata sopra. La metà destra copiata a specchio a sinistra, a forma di W.")


def ordine():
    righe = [("sposta di 6, poi stringi", (6, 10), (3, 5), "f4"), ("stringi, poi sposta di 3", (0, 2), (3, 5), "f4"), ("stringi, poi sposta di 6", (0, 2), (6, 8), "f3")]
    c, H = [], 46
    arcoP = lambda A, y, a, b: "M" + "L".join(f"{_f(A.X(round(a + (b - a) * k / 40, 6)))} {_f(y - H * palla(4 * k / 40) / 20)}" for k in range(41))
    for r, (t, m, e, col) in enumerate(righe):
        y = 86 + r * 104
        A = Asse(0, 10, 24, 384, y)
        n = col[-1]
        c.append(text(24, y - H - 16, t, "t" + n, "start"))
        for (a, b), cl in (((0, 4), "1"), (m, "2"), (e, n)):
            d = arcoP(A, y, a, b)
            c.append(path(d, {"1": "curve", "2": "curve2 tratt", "3": "curve3", "4": "curve4"}[cl]))
        c.append(A.disegna(1, (0, 2, 3, 4, 5, 6, 8, 10)))
    return svg(408, 318, c, "Tre righe con archi sull'asse dei tempi. Nelle prime due l'arco da 0 a 4 finisce tra 3 e 5, passando per 6-10 oppure per 0-2. Nella terza finisce tra 6 e 8.")


def esempio_radice():
    g = lambda x: 2 * sqrt(max(4 - x, 0)) - 1
    p = Piano(-1.6, 6, -1.6, 4, u=46, uy=40, margine=24)
    c = [p.griglia(), p.assi(tacche_x=(1, (4, "")), tacche_y=(-1, 1, (3, "")), mid="er"), p.parametrica(lambda s: s * s, lambda s: s, 0, sqrt(6)), p.parametrica(lambda s: 4 - s * s, lambda s: 2 * s - 1, 0, sqrt(5.6), "curve4"),
         p.scritta(4, 0, "4", "small", "start", 6, 16), p.scritta(0, 3, "3", "small", "end", -8, 14)]
    for (x, y), n in (((0, 0), "A"), ((1, 1), "B"), ((4, 2), "C")):
        X, Y = 4 - x, 2 * y - 1
        assert abs(g(X) - Y) < 1e-9
        c += [p.punto(x, y, n, 9 if n != "C" else 6, 16 if n != "C" else -9, "pt1", "t1"), p.punto(X, Y, n + "′", 9, 14 if n == "A" else -5, "pt4", "t4")]
    return svg(p.w, p.h, c, "Grafico di radice di x, con i punti A (0,0), B (1,1), C (4,2), e grafico di 2 per radice di 4 meno x, meno 1, con i punti corrispondenti (4,−1), (3,1), (0,3).")


# --- 4 ------------------------------------------------------------------------------------------------

def somma():
    s = lambda x: x + 1 / x
    p = Piano(0, 4.8, 0, 5.2, u=44, margine=24)
    c = [p.griglia(), p.assi(tacche_x=(1, 2, 3, 4), tacche_y=(2, 4), mid="so"), p.curva(lambda x: x), p.curva(s, 0.19, 4.8, "curve4", 400)]
    c += [p.retta(x, x, x, s(x), "band") for x in (0.25, 0.5, 1, 2, 3, 4)]
    c += [p.punto(1, 2, "(1, 2)", -12, -18, "pt4", "t4")] + [p.scritta(3.9, 3.9, "y = x", "t1", "start", -12, 30)]
    return svg(p.w + 6, p.h, c, "Grafico di x più 1 su x per x positivo. Sopra la retta y uguale x sono appoggiati segmenti verticali alti 1 su x, sempre più corti verso destra.")


def dominio_composta():
    f = lambda x: 4 - x * x
    p = Piano(-3.3, 3.3, -4.6, 5, u=50, uy=24, margine=24)
    c = [p.poligono([(-3.3, 0), (3.3, 0), (3.3, 5), (-3.3, 5)], "res"), p.griglia(), p.retta(-2, 0, 2, 0, "band4"), p.assi(tacche_x=((-2, ""), 1, (2, "")), tacche_y=(3,), mid="dc"), p.curva(f), p.guide(1, 3),
         p.retta(2.5, 0, 2.5, -2.25, "guide"), p.retta(0, -2.25, 2.5, -2.25, "guide"), p.punto(1, 3, cls="pt4"), p.punto(2.5, -2.25, cls="pt3"), p.punto(-2, 0, cls="pt4"), p.punto(2, 0, cls="pt4")]
    c += [p.scritta(0, -2.25, "−2,25", "small", "end", -8, 4), p.scritta(2.5, 0, "2,5", "small", "middle", 2, -7), p.scritta(1, 3, "passa", "t4", "start", 9, 0), p.scritta(2.5, -2.25, "si ferma", "t3", "end", -8, 18),
          p.scritta(-2, 0, "−2", "small", "start", 3, 17), p.scritta(2, 0, "2", "small", "end", -5, 17),
          p.scritta(-3.2, 4.3, "uscite che entrano in √", "small", "start")]
    return svg(p.w + 12, p.h, c, "Parabola 4 meno x al quadrato con la fascia y maggiore o uguale a zero evidenziata. Gli ingressi tra −2 e 2 danno uscite dentro la fascia.")


# --- 5 ------------------------------------------------------------------------------------------------

def orizzontale():
    pann = []
    for k, (f, t) in enumerate(((lambda x: x**3, "x³: iniettiva"), (cubica, "x³ − 3x: no"))):
        p = Piano(-2.3, 2.3, -2.7, 2.7, u=37, uy=34, margine=18)
        c = [p.griglia(), p.assi(tacche_y=(), mid=f"oz-{k}"), p.retta(-2.3, 1, 2.3, 1, "curve2"), p.curva(f, passi=400)]
        for x in ([1.0] if k == 0 else [-1.532, -0.347, 1.879]):
            c.append(p.punto(x, 1, cls="pt4" if k == 0 else "pt3"))
        c.append(text(p.w / 2, p.h + 12, t, "t3" if k else "t4"))
        pann.append((p.w, p.h, "".join(c)))
    w, h, out = affianca(pann, 10, 18)
    return svg(w, h, out, "La retta orizzontale di altezza 1 incontra il grafico di x al cubo in un punto e quello di x al cubo meno 3x in tre punti.")


def lettura():
    f, M = (lambda x: x * x / 2 + 1), 6
    pann = []
    p = Piano(0, M, 0, M, u=27, margine=22)
    X, Y = p.X(2), p.Y(3)
    c = [p.griglia(), p.assi(tacche_x=(2,), tacche_y=(1, 3), mid="le-0"), punta("le-b", "arrowhead1"), p.curva(f, 0, M)]
    c += [frec(X - 4, p.Y(0), X - 4, Y + 5, "le-b", "arc1"), frec(X - 5, Y + 4, p.X(0) + 2, Y + 4, "le-b", "arc1")]
    c += ['<defs><marker id="le-v" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path class="p4" style="fill:var(--f4-line)" d="M0 0L10 5L0 10z"/></marker></defs>',
          f'<line style="stroke:var(--f4-line);stroke-width:1.6" x1="{_f(p.X(0))}" y1="{_f(Y - 5)}" x2="{_f(X - 3)}" y2="{_f(Y - 5)}" marker-end="url(#le-v)"/>',
          f'<line style="stroke:var(--f4-line);stroke-width:1.6" x1="{_f(X + 5)}" y1="{_f(Y + 4)}" x2="{_f(X + 5)}" y2="{_f(p.Y(0) - 2)}" marker-end="url(#le-v)"/>']
    c += [p.punto(2, 3, cls="pt"), p.punto(0, 1, cls="pt1"), p.scritta(2, 1.4, "f⁻¹", "t4", "start", 11), p.scritta(2, 1.4, "f", "t1", "end", -10)]
    pann.append((p.w, p.h, "".join(c)))
    p = Piano(0, M, 0, M, u=27, margine=22)
    c = [p.griglia(), p.assi(tacche_x=(1, 3), tacche_y=(1, 3), mid="le-1"), p.retta(0, 0, M, M, "guide"), p.curva(f, 0, M), p.parametrica(f, lambda t: t, 0, sqrt(10), "curve4")]
    for a in (0, 1, 2, 3):
        c += [p.retta(a, f(a), f(a), a, "curve2"), p.punto(a, f(a), cls="pt1"), p.punto(f(a), a, cls="pt4")]
    c += [p.scritta(2.2, 5.2, "f", "t1", "end"), p.scritta(5.1, 1.9, "f⁻¹", "t4", "middle", 4), p.scritta(5.55, 5.55, "y = x", "small", "end", -2, -8)]
    pann.append((p.w, p.h, "".join(c)))
    w, h, out = affianca(pann, 10)
    return svg(w, h, out, "A sinistra il grafico di una funzione, letto dall'asse x all'asse y e poi al contrario. A destra lo stesso grafico e quello dell'inversa, simmetrici rispetto alla retta y uguale x, con quattro coppie di punti corrispondenti.")


def rami():
    p = Piano(-2.5, 2.5, 0, 5, u=34, uy=34, margine=20)
    a = "".join([p.griglia(), p.assi(tacche_x=(-2, 2), tacche_y=(4,), mid="ra-0"), p.curva(lambda x: x * x, 0, sqrt(5)), p.curva(lambda x: x * x, -sqrt(5), 0, "curve2"),
                 p.punto(2, 4, cls="pt1"), p.punto(-2, 4, cls="pt2"), p.punto(0, 0, cls="pt")])
    q = Piano(0, 5, -2.5, 2.5, u=34, uy=34, margine=20)
    b = "".join([q.griglia(), q.assi(tacche_x=(4,), tacche_y=(-2, 2), mid="ra-1"), q.parametrica(lambda s: s * s, lambda s: s, 0, sqrt(5)), q.parametrica(lambda s: s * s, lambda s: -s, 0, sqrt(5), "curve2"),
                 q.punto(4, 2, cls="pt1"), q.punto(4, -2, cls="pt2"), q.punto(0, 0, cls="pt"), q.scritta(2.2, 2.0, "√x", "t1"), q.scritta(2.2, -2.25, "−√x", "t2")])
    w, h, out = affianca([(p.w, p.h, a), (q.w, q.h, b)], 14)
    return svg(w, h, out, "A sinistra una parabola con la metà destra blu e la metà sinistra gialla. A destra la stessa curva con gli assi scambiati: sopra radice di x, sotto meno radice di x.")


# --- 6 ------------------------------------------------------------------------------------------------

def scale(n=6, u=25):
    x0, y0, p = 40, 12, []
    for k in range(1, n + 1):
        for r in range(n + 1):
            sotto = r >= n + 1 - k
            p.append(rect(x0 + (k - 1) * u, y0 + r * u, u, u, "f1" if sotto else "f2"))
    d = f"M{x0} {y0 + n * u}" + "".join(f"h{u}v{-u}" for _ in range(n))
    p.append(path(d, "segno"))
    p += [text(x0 + (k - 0.5) * u, y0 + (n + 1) * u + 17, k) for k in range(1, n + 1)]
    p += [graffa_v(x0 - 5, y0, y0 + (n + 1) * u, -6), text(x0 - 20, y0 + (n + 1) * u / 2 + 5, n + 1)]
    p += [text(x0 + n * u + 12, y0 + (n + 1) * u - 6, "la somma", "t1", "start"), text(x0 + n * u + 12, y0 + 18, "la copia", "t2", "start"), text(x0 + n * u + 12, y0 + 33, "capovolta", "t2", "start")]
    return svg(x0 + n * u + 84, y0 + (n + 1) * u + 26, p, "Due scale di sei gradini, una blu e una gialla capovolta, formano un rettangolo di 6 per 7 quadretti.")


def slitta():
    T = ["1", "q", "q²", "…", "qⁿ", "qⁿ⁺¹"]
    x0, W, h = 46, 54, 30
    p = [punta("sl-1")]
    for r, (nome, off) in enumerate((("S", 0), ("qS", 1))):
        y = 16 + r * 66
        p.append(text(x0 - 12, y + 20, nome, "big", "end"))
        for i in range(5):
            j = i + off
            cl = "f1" if j == 0 else "f4" if j == 5 else "f2"
            p += [rect(x0 + j * W, y, W - 4, h, cl), text(x0 + j * W + (W - 4) / 2, y + 20, T[j], "t" + cl[1])]
    for i in range(5):
        xc = x0 + i * W + (W - 4) / 2
        p.append(frec(xc + 4, 16 + h + 2, xc + W - 6, 16 + 66 - 3, "sl-1"))
    p.append(text(x0 + 4, 16 + h + 24, "· q", "t2"))
    return svg(x0 + 6 * W + 4, 120, p, "Due file di riquadri. La prima è 1, q, q², fino a qⁿ. La seconda è la stessa moltiplicata per q, spostata di un posto: comincia da q e finisce con qⁿ⁺¹.")


def meta(L=168):
    x, y, w, h, p = 8, 8, L, L, []
    for k in range(1, 6):
        cl = ("f1", "f2", "f4")[(k - 1) % 3]
        if k % 2:
            p.append(rect(x, y, w / 2, h, cl)); cx, cy = x + w / 4, y + h / 2
            x, w = x + w / 2, w / 2
        else:
            p.append(rect(x, y, w, h / 2, cl)); cx, cy = x + w / 2, y + h / 4
            y, h = y + h / 2, h / 2
        if k < 5:
            p.append(text(cx, cy + 5, f"1/{2**k}", "t" + cl[1]))
    p.append(rect(x, y, w, h, "hole"))
    return svg(L + 16, L + 16, p, "Quadrato di area 1 riempito da rettangoli di area un mezzo, un quarto, un ottavo, un sedicesimo, un trentaduesimo. Resta un pezzo grande come l'ultimo.")


# --- esercizi -----------------------------------------------------------------------------------------

def leggi():
    p = Piano(-5, 8, -2.6, 3.6, u=27, uy=30, margine=22)
    c = [p.griglia(), p.assi(tacche_x=(-4, -2, 1, 2, 4, 5, 6, 7), tacche_y=(-2, 1, 3), mid="lg"), p.retta(-4, -2, 1, 3), p.retta(1, 3, 5, -1), p.retta(5, -1, 7, 1), p.punto(-4, -2, cls="pt1"), p.vuoto(7, 1)]
    return svg(p.w, p.h, c, "Grafico fatto di tre segmenti: da (−4, −2), compreso, a (1, 3), poi a (5, −1), poi a (7, 1), escluso.")
