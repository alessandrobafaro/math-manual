"""Figure del Capitolo 8. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi: prima retta r (o il segmento dato) blu, seconda retta s verde, triangolo della pendenza
e spostamenti giallo, ciò che si cerca (distanza, intersezione, luogo) rosso.
"""
from math import atan2, cos, degrees, radians, sin

from disegno import Piano, _f, angolo_retto, freccia, graffa_o, line, path, poligono, punta, rect, svg, text


def _punto(p, x, y, nome="", dx=8, dy=-8, cls="pt", anchor="start", ctesto=""):
    return p.punto(x, y, nome, dx, dy, cls, ctesto, anchor)


def _retta(p, a, b, c, cls="curve"):
    """Retta ax + by + c = 0, tagliata sui bordi del riquadro."""
    q = []
    if b:
        q += [(x, -(a * x + c) / b) for x in (p.x0, p.x1)]
    if a:
        q += [(-(b * y + c) / a, y) for y in (p.y0, p.y1)]
    e = 1e-9
    q = sorted({(round(x, 6), round(y, 6)) for x, y in q if p.x0 - e <= x <= p.x1 + e and p.y0 - e <= y <= p.y1 + e})
    return p.retta(*q[0], *q[-1], cls)


def _retto(p, x, y, dx, dy, d=9):
    """Angolo retto in (x, y); (dx, dy) è la direzione del primo lato, il secondo è a 90 gradi antiorari."""
    return angolo_retto(p.X(x), p.Y(y), degrees(atan2(dy, dx)), d)


# ---------- 1 Coordinate

def condizioni():
    p = Piano(-1, 6, -1, 5, u=36)
    return svg(p.w, p.h, [p.griglia(), p.assi(tacche_x=(2,), tacche_y=(4,), mid="co-a"),
                          p.retta(4, -1, 4, 5), p.retta(-1, 2, 6, 2, "curve4"),
                          p.scritta(4, 5, "x = 4", "t1", "start", 6, 10), p.scritta(6, 2, "y = 2", "t4", "end", 0, -8),
                          _punto(p, 4, 2, "P(4, 2)", 8, 18, "pt3", ctesto="t3"), _punto(p, 2, 4, "(2, 4)")],
               "La retta verticale x = 4 e la retta orizzontale y = 2 si incontrano nel punto P(4, 2). Il punto (2, 4) è un altro punto.")


def distanza():
    p = Piano(-4, 6, -1, 8, u=30)
    return svg(p.w, p.h, [p.griglia(), p.poligono([(-3, 1), (5, 1), (5, 7)], "f2"),
                          p.assi(mid="di-a"), p.retta(-3, 1, 5, 7, "curve3"),
                          _retto(p, 5, 1, 0, 1), p.scritta(1.6, 1, "8", "t2", dy=17), p.scritta(5, 4, "6", "t2", "start", 8, 5),
                          p.scritta(1, 4, "10", "t3", "end", -8, -2), _punto(p, -3, 1, "A(−3, 1)", -4, 20, anchor="middle"), _punto(p, 5, 7, "B(5, 7)", -2, -11, anchor="middle")],
               "Triangolo rettangolo con ipotenusa AB, da (−3, 1) a (5, 7): cateti 8 e 6, ipotenusa 10.")


def terzi():
    p = Piano(0, 8, 0, 5, u=38)
    s = [p.griglia(), p.assi(tacche_x=(1, 3, 5, 7), tacche_y=(1, 2, 3, 4), mid="te-a")]
    s += [p.guide(x, y) for x, y in ((1, 1), (3, 2), (5, 3), (7, 4))]
    s += [p.retta(1, 1, 7, 4), _punto(p, 1, 1, "A", -4, -10, anchor="end"), _punto(p, 7, 4, "B", 8, -6),
          _punto(p, 3, 2, "", cls="pt3"), _punto(p, 5, 3, "", cls="pt3"), p.scritta(3, 2, "⅓", "t3", dx=-4, dy=-10), p.scritta(5, 3, "⅔", "t3", dx=-4, dy=-10)]
    return svg(p.w, p.h, s, "Il segmento da A(1, 1) a B(7, 4) diviso in tre parti uguali dai punti (3, 2) e (5, 3), con le proiezioni sugli assi.")


def determinante(a=5, b=1, c=2, d=4, u=44, x0=44, y0=18):
    X, Y = lambda x: x0 + x * u, lambda y: y0 + (b + d - y) * u
    T = lambda pt, cls: poligono([(X(x), Y(y)) for x, y in pt], cls)
    s = [T([(0, 0), (a, 0), (a, b)], "f2"), T([(c, d), (a + c, b + d), (c, b + d)], "f2"),
         T([(0, 0), (c, d), (0, d)], "f2"), T([(a, b), (a + c, b), (a + c, b + d)], "f2"),
         rect(X(a), Y(b), c * u, b * u, "f4"), rect(X(0), Y(b + d), c * u, b * u, "f4"),
         T([(0, 0), (a, b), (a + c, b + d), (c, d)], "f1"),
         line(X(a), Y(b), X(c), Y(d), "guide")]
    s += [text(X(3.55), Y(0) - 7, "½ab", "t2"), text(X(3.45), Y(b + d) + 17, "½ab", "t2"),
          text(X(0.55), Y(2.6), "½cd", "t2"), text(X(6.45), Y(2.3), "½cd", "t2"),
          text(X(a + c / 2), Y(b / 2) + 5, "bc", "t4"), text(X(c / 2), Y(d + b / 2) + 5, "bc", "t4"),
          text(X(4.5), Y(3.1), "ad − bc", "t1")]
    s += [graffa_o(X(0), X(a) - 2, Y(0) + 5), graffa_o(X(a) + 2, X(a + c), Y(0) + 5), text(X(a / 2), Y(0) + 27, "a", "v"), text(X(a + c / 2), Y(0) + 27, "c", "v"),
          text(X(0) - 13, Y(d / 2) + 5, "d", "v"), text(X(0) - 13, Y(d + b / 2) + 5, "b", "v")]
    s += [text(X(0) - 9, Y(0) + 6, "A", "", "end"), text(X(a) - 30, Y(b) - 4, "B"), text(X(c) + 27, Y(d) + 9, "C")]
    return svg(X(a + c) + 16, Y(0) + 36, s, "Parallelogramma di lati (a, b) e (c, d) dentro un rettangolo di base a più c e altezza b più d. "
                                            "Avanzano quattro triangoli e due rettangoli.")


def cerchio():
    p = Piano(-6, 6, -6, 6, u=22)
    return svg(p.w, p.h, [p.griglia(), p.assi(tacche_x=(3,), tacche_y=(4,), mid="ce-a"), p.scritta(5, 0, "5", "small", dx=9, dy=17),
                          p.parametrica(lambda t: 5 * cos(t), lambda t: 5 * sin(t), 0, 6.28319), p.guide(3, 4), p.retta(0, 0, 3, 4, "curve3"),
                          _punto(p, 3, 4, "(3, 4)", 8, -5, "pt3", ctesto="t3"), _punto(p, 2, 3, "(2, 3)", -8, 2, anchor="end")],
               "Circonferenza di centro nell'origine e raggio 5. Il punto (3, 4) sta sulla curva, il punto (2, 3) è interno.")


# ---------- 2 La retta

def pendenza():
    p = Piano(-5, 7, -2, 5, u=30)
    s = [p.griglia(), p.poligono([(-4, -1), (-2, -1), (-2, 0)], "f2"), p.poligono([(0, 1), (6, 1), (6, 4)], "f2"), p.assi(mid="pe-a"),
         _retta(p, 1, -2, 2), _retto(p, -2, -1, 0, 1, 7), _retto(p, 6, 1, 0, 1, 9),
         p.scritta(-3, -1, "2", "t2", dy=16), p.scritta(-2, -0.5, "1", "t2", "start", 6, 5), p.scritta(3, 1, "6", "t2", dy=17), p.scritta(6, 2.5, "3", "t2", "start", 7, 5)]
    s += [_punto(p, *q) for q in ((-4, -1), (-2, 0), (0, 1), (6, 4))]
    return svg(p.w, p.h, s, "Una retta con due triangoli rettangoli: uno con cateti 2 e 1, l'altro con cateti 6 e 3.")


def ventaglio():
    p = Piano(-0.6, 2.4, -2.3, 2.3, u=72, margine=30)
    s = [p.assi(tacche_y=(-2, -1, 1, 2), mid="ve-a"), p.scritta(1, 0, "1", "small", dx=9, dy=17), p.retta(1, -2.3, 1, 2.3, "guide")]
    for m, n in ((2, "2"), (1, "1"), (0.5, "½"), (0, "0"), (-0.5, "−½"), (-1, "−1"), (-2, "−2")):
        x = min(2.1, 2.3 / abs(m)) if m else 2.1
        s += [p.curva(lambda t, m=m: m * t, -0.5, x, passi=2) if m else p.retta(-0.5, 0, x, 0), _punto(p, 1, m, cls="pt3"),
              p.scritta(x, m * x, f"m = {n}", "t1", "start", 6, 5 if m else -7)]
    return svg(p.w + 20, p.h, s, "Rette per l'origine con pendenza 2, 1, un mezzo, 0, meno un mezzo, −1 e −2. All'ascissa 1 ogni retta è all'altezza m.")


def verticale():
    p = Piano(-1, 8, -1, 7, u=34)
    return svg(p.w, p.h, [p.griglia(), p.assi(tacche_y=(4,), mid="vt-a"), p.scritta(4, 0, "4", "small", dx=9, dy=17), p.retta(4, -1, 4, 7, "guide"),
                          _retta(p, 1, -2, 4), p.guide(4, 4), _punto(p, 0, 2, "(0, q)", -8, -10, "pt1", "end"),
                          _punto(p, 4, 4, "y = ½x + 2", 10, 18, "pt3", ctesto="t3"), _punto(p, 4, 5.6, "y > ½x + 2", 10, 1),
                          _punto(p, 4, 1.4, "y &lt; ½x + 2", 10, 4), p.scritta(8, 6, "r", "v", dx=-8, dy=-8)],
               "La retta y = ½x + 2 incontra la verticale x = 4 solo all'altezza 4. I punti sopra hanno y maggiore, quelli sotto y minore.")


def interesse():
    p = Piano(0, 15, 900, 1700, u=22, uy=0.33, margine=44)
    f, g = (lambda n: 1000 + 40 * n), (lambda n: 1200 + 20 * n)
    s = [p.griglia(5, 200), p.assi("n", "€", tacche_x=(0, 5, 10, 15), tacche_y=(1000, 1200, 1400, 1600), mid="in-a"),
         p.curva(f, 0, 15, passi=2), p.curva(g, 0, 15, "curve4", passi=2)]
    s += [p.punto(n, f(n), cls="pt1") + p.punto(n, g(n), cls="pt4") for n in range(16)]
    s += [p.guide(10, 1400), _punto(p, 10, 1400, "", cls="pt3"), p.scritta(5.6, f(5.6), "1000 + 40n", "t1", "start", 6, 26),
          p.scritta(5.4, g(5.4), "1200 + 20n", "t4", "end", 0, -14), p.scritta(10, 1400, "1400", "t3", "start", 7, 21)]
    return svg(p.w, p.h, s, "Due rette: 1000 più 40n e 1200 più 20n. Si incontrano per n = 10, a 1400 euro.")


def dislivello():
    p, q = Piano(0, 5, 0, 6, u=32), Piano(0, 5, 0, 6, u=32)
    r = lambda x: x / 2 + 3
    s1 = [p.griglia(), p.assi(mid="ds-a"), p.curva(r, passi=2), p.curva(lambda x: x / 2 + 1, cls="curve4", passi=2)]
    s1 += [p.retta(x, x / 2 + 1, x, r(x), "curve3") + p.scritta(x, x / 2 + 2, "2", "t3", "start", 5, 5) for x in (1, 2, 3, 4)]
    s2 = [q.griglia(), q.assi(mid="ds-b"), q.curva(r, passi=2), q.curva(lambda x: x + 1, cls="curve4", passi=2)]
    s2 += [q.retta(x, x + 1, x, r(x), "curve3") for x in (1, 2, 3)] + [q.scritta(1, 2.75, "1,5", "t3", "end", -5, 5), q.scritta(2, 3.5, "1", "t3", "end", -5, 5), q.scritta(3, 4.5, "0,5", "t3", "middle", 0, -8)]
    s2 += [_punto(q, 4, 5, "0", 0, 20, "pt3", "middle", "t3")]
    return svg(2 * p.w + 12, p.h, s1 + [f'<g transform="translate({p.w + 12} 0)">'] + s2 + ["</g>"],
               "A sinistra due rette parallele con dislivello sempre uguale a 2. A destra due rette con pendenze diverse: il dislivello cala di un mezzo a ogni passo e diventa zero.")


def rotazione():
    p = Piano(-4, 6, -2, 6, u=34, margine=14)
    a, r = degrees(atan2(2, 4)), 1.7 * p.u
    P = lambda g: f"{_f(p.X(0) + r * cos(radians(g)))} {_f(p.Y(0) - r * sin(radians(g)))}"
    s = [punta("ro-1"), p.griglia(), p.poligono([(0, 0), (4, 0), (4, 2)], "f2"), p.poligono([(0, 0), (0, 4), (-2, 4)], "f2"),
         _retta(p, 1, -2, 0), _retta(p, 2, 1, 0, "curve4"), _retto(p, 4, 0, 0, 1), _retto(p, 0, 4, -1, 0),
         angolo_retto(p.X(0), p.Y(0), a, 13, "segno"), path(f"M{P(a + 4)}A{r} {r} 0 0 0 {P(a + 86)}", "arc", ' marker-end="url(#ro-1)"'),
         p.scritta(2, 0, "4", "t2", dy=18), p.scritta(4, 1, "2", "t2", "start", 8, 5), p.scritta(0, 2.4, "4", "t2", "start", 7, 5), p.scritta(-1, 4, "2", "t2", dy=-8),
         p.scritta(1.35, 1.35, "90°", "", "start", 0, 0), _punto(p, 0, 0, "P", -4, 21, anchor="middle"),
         p.scritta(6, 3, "r", "v", dx=-10, dy=-10), p.scritta(-3, 6, "s", "v", dx=20, dy=12)]
    return svg(p.w, p.h, s, "Il triangolo di cateti 4 e 2 sulla retta r, ruotato di 90 gradi intorno a P, dà un triangolo con cateto verticale 4 e cateto orizzontale 2 verso sinistra, sulla retta s.")


# ---------- 3 Più rette

def riduzione():
    p = Piano(-1, 9, -1, 6, u=34)
    return svg(p.w, p.h, [p.griglia(), p.assi(mid="ri-a"), _retta(p, 1, 2, -8), _retta(p, 3, -2, 0, "curve4"),
                          p.retta(2, -1, 2, 6, "curve3 tratt"), p.retta(-1, 3, 9, 3, "curve3 tratt"), _punto(p, 2, 3, "(2, 3)", 22, -7, "pt3", ctesto="t3"),
                          p.scritta(6, 1, "x + 2y = 8", "t1", "start", 2, -8), p.scritta(4, 6, "3x − 2y = 0", "t4", "start", 0, 14),
                          p.scritta(2, 6, "x = 2", "t3", "end", -6, 12), p.scritta(9, 3, "y = 3", "t3", "end", 0, -8)],
               "Le rette x + 2y = 8 e 3x − 2y = 0 e, tratteggiate, le rette x = 2 e y = 3: passano tutte per (2, 3).")


def fascio():
    p = Piano(-4, 7, -6, 4, u=32)
    s = [p.griglia(), p.assi(mid="fa-a")]
    for k in (0, 0.5, 1, 2, 5, -4, -1):
        s.append(_retta(p, k + 1, k - 2, -3))
    s.append(_retta(p, 1, 1, 0, "curve3 tratt"))
    s += [p.scritta(7, 2, "k = 0", "t1", "end", 0, -7), p.scritta(5.6, 3.6, "k = ½", "t1", "start", 10, 10), p.scritta(3.5, 4, "k = 1", "t1", "start", 3, 8), p.scritta(1, 4, "k = 2", "t1", "start", 5, 6),
          p.scritta(-1.5, 4, "k = 5", "t1", "start", 13, 18), p.scritta(7, -1, "k = −1", "t1", "end", 0, 16), p.scritta(7, -4, "k = −4", "t1", "end", 0, 15),
          p.scritta(-4, 4, "x + y = 0", "t3", "start", 14, 7), _punto(p, 1, -1, cls="pt3"), p.scritta(1, -1, "(1, −1)", "t3 alone", "end", -16, 22)]
    return svg(p.w, p.h, s, "Sette rette del fascio per il punto (1, −1), con i valori di k, e la retta tratteggiata x + y = 0 che nessun k produce.")


def _regione(p):
    return p.poligono([(0, 0), (4, 0), (2, 3), (0, 4)], "f2")


def regione():
    p = Piano(-1, 9, -1, 7, u=32)
    return svg(p.w, p.h, [p.griglia(), _regione(p), p.assi(tacche_x=(4, 8), tacche_y=(6,), mid="re-a"), p.scritta(0, 4, "4", "small", "end", -8, 14), _retta(p, 1, 2, -8), _retta(p, 3, 2, -12, "curve4"),
                          p.scritta(6, 1, "x + 2y = 8", "t1", "start", 2, -8), p.scritta(1, 4.5, "3x + 2y = 12", "t4", "start", 8, -8),
                          _punto(p, 0, 0), _punto(p, 4, 0), _punto(p, 2, 3, "(2, 3)", 10, -4), _punto(p, 0, 4), p.vuoto(8, 0, "var(--muted)")],
               "Quadrilatero di vertici (0, 0), (4, 0), (2, 3), (0, 4), delimitato dagli assi e dalle rette x + 2y = 8 e 3x + 2y = 12.")


def livelli():
    p = Piano(-1, 8, -1, 7, u=34)
    G = lambda g, c: _retta(p, 50, 40, -g, c)
    return svg(p.w, p.h, [p.griglia(), _regione(p), p.assi(tacche_x=(4,), mid="li-a"), G(120, "guide"), G(300, "guide"), G(220, "curve3"),
                          p.scritta(1.2, 1.5, "120 €", "small", "start", 7, 0), p.scritta(1.2, 6, "300 €", "small", "start", 8, 0), p.scritta(3.6, 1, "220 €", "t3", "start", 8, 0),
                          _punto(p, 0, 0), _punto(p, 4, 0), _punto(p, 2, 3, "(2, 3)", 10, -4, "pt3"), _punto(p, 0, 4)],
               "La regione dei vincoli e tre rette parallele di guadagno 120, 220 e 300 euro. Quella da 220 tocca la regione nel vertice (2, 3), quella da 300 non la tocca.")


# ---------- 4 Usare le coordinate

def punto_retta():
    p = Piano(-6, 8, -3, 10, u=27)
    return svg(p.w, p.h, [p.griglia(), p.poligono([(-5, -2), (3, -2), (3, 4)], "f2"), p.poligono([(3, 9), (3, 4), (5.4, 5.8)], "f3"), p.assi(mid="pr-a"), _retta(p, 3, -4, 7),
                          _retto(p, 3, -2, 0, 1), _retto(p, 5.4, 5.8, -3, 4), p.scritta(-1, -2, "8", "t2", dy=17), p.scritta(3, 1, "6", "t2", "start", 8, 5),
                          p.scritta(-1.4, 0.7, "10", "t2", "end", -4, -6), p.scritta(3, 6.5, "5", "t3", "end", -7, 5), p.scritta(4.2, 7.4, "4", "t3", "start", 7, -2),
                          _punto(p, -5, -2), _punto(p, 3, -2, "B", 8, 14), _punto(p, 3, 4, "Q", 10, 14), _punto(p, 3, 9, "P(3, 9)", 9, -3, "pt3"),
                          _punto(p, 5.4, 5.8, "H", 7, 16, "pt3"), p.scritta(8, 7.75, "r", "v", dx=-8, dy=-6)],
               "La retta 3x − 4y + 7 = 0, il punto P(3, 9), il segmento verticale PQ lungo 5 e la distanza PH lunga 4. Sotto, il triangolo della pendenza con lati 8, 6 e 10.")


def asse():
    p = Piano(-2, 6, -1, 7, u=36)
    return svg(p.w, p.h, [p.griglia(), p.assi(mid="as-a"), p.retta(-1, 1, 5, 3), _retta(p, 3, 1, -8, "curve3"), p.retta(1, 5, -1, 1, "guide"), p.retta(1, 5, 5, 3, "guide"),
                          _retto(p, 2, 2, 3, 1), _punto(p, -1, 1, "A(−1, 1)", 0, 20, "pt1", "middle"), _punto(p, 5, 3, "B(5, 3)", 0, 20, "pt1", "middle"),
                          _punto(p, 2, 2, "M", -5, 21, "pt", "end"), _punto(p, 1, 5, "P(1, 5)", 9, -4, "pt3"), p.scritta(0, 3, "√20", "", "end", -8, 4), p.scritta(3, 4, "√20", "", "start", 4, -6)],
               "Il segmento da A(−1, 1) a B(5, 3) e il suo asse, perpendicolare nel punto medio M(2, 2). Il punto P(1, 5) dell'asse ha la stessa distanza da A e da B.")


def bisettrici():
    p = Piano(-4, 7, -4, 5, u=33)
    return svg(p.w, p.h, [p.griglia(), p.assi(mid="bi-a"), p.retta(-4, 0, 7, 0), _retta(p, 4, -3, 0, "curve4"), _retta(p, 1, -2, 0, "curve3"), _retta(p, 2, 1, 0, "curve3"),
                          p.retta(4, 2, 4, 0, "band"), p.retta(4, 2, 2.4, 3.2, "band"), _retto(p, 4, 0, 1, 0), _retto(p, 2.4, 3.2, 3, 4), _retto(p, 0, 0, 2, 1, 11),
                          _punto(p, 4, 2, "(4, 2)", 6, 18, "pt3"), p.scritta(4, 1, "2", "t2", "end", -7, 5), p.scritta(3.2, 2.6, "2", "t2", "start", 5, -7),
                          p.scritta(3.75, 5, "4x − 3y = 0", "t4", "start", 6, 10), p.scritta(7, 0, "y = 0", "t1", "end", -14, 16),
                          p.scritta(7, 3.5, "y = ½x", "t3", "end", 0, -4), p.scritta(1.6, -3.2, "y = −2x", "t3", "start", 7, 4)],
               "Le rette y = 0 e 4x − 3y = 0 e le loro due bisettrici, y = ½x e y = −2x, perpendicolari tra loro. Il punto (4, 2) dista 2 da entrambe le rette.")


def quadrilatero():
    p = Piano(-0.4, 8.4, -0.4, 8.4, u=36, margine=12)
    V, M = [(0, 2), (8, 0), (6, 6), (2, 8)], [(4, 1), (7, 3), (4, 7), (1, 5)]
    s = [p.poligono(V, "f0"), p.poligono(M, "f1"), p.retta(4, 1, 4, 7, "guide"), p.retta(7, 3, 1, 5, "guide")]
    s += [_punto(p, *v, nome, dx, dy, anchor=an) for v, nome, dx, dy, an in zip(V, "ABCD", (0, -4, 10, -9), (20, 20, 4, 0), ("middle", "end", "start", "end"))]
    s += [_punto(p, *m, cls="pt1") for m in M] + [_punto(p, 4, 4, cls="pt3")]
    return svg(p.w, p.h, s, "Un quadrilatero irregolare ABCD e il parallelogramma formato dai punti medi dei suoi lati, con le diagonali che si dividono a metà.")


def altezze():
    p = Piano(-4, 6, -1, 6, u=36)
    a, b, c = -3, 5, 5
    # piedi delle altezze da A (su BC) e da B (su AC)
    k = (a * -b + 0 * c + a * b)  # l'altezza da A passa per (a, 0)
    assert k == 0
    F = (1, 4)
    E = (-15 / 17, 60 / 17)
    assert abs(F[0] + F[1] - 5) < 1e-9 and abs(5 * E[0] - 3 * E[1] + 15) < 1e-9 and abs(3 * E[0] + 5 * E[1] - 15) < 1e-9
    return svg(p.w, p.h, [p.poligono([(a, 0), (b, 0), (0, c)], "f1"), p.assi(mid="al-a"), p.retta(a, 0, *F, "curve4"), p.retta(b, 0, *E, "curve4"), p.retta(0, 0, 0, c, "curve4"),
                          _retto(p, *F, -1, -1), _retto(p, *E, 5, -3), _retto(p, 0, 0, 1, 0), _punto(p, a, 0, "A(a, 0)", 0, 20, anchor="middle"), _punto(p, b, 0, "B(b, 0)", 0, 20, anchor="middle"),
                          _punto(p, 0, c, "C(0, c)", 9, -4), _punto(p, 0, 3, "(0, 3)", 12, 5, "pt3", ctesto="t3")],
               "Triangolo con A e B sull'asse x e C sull'asse y. Le tre altezze passano per il punto (0, 3) dell'asse y.")


def scambio():
    p = Piano(-1, 7, -1, 7, u=36)
    return svg(p.w, p.h, [p.griglia(), p.guide(5, 2), p.guide(2, 5), p.assi(tacche_x=(2, 5), tacche_y=(2, 5), mid="sc-a"), _retta(p, 1, -1, 0), p.retta(5, 2, 2, 5, "curve3 tratt"),
                          _retto(p, 3.5, 3.5, 1, 1), _punto(p, 5, 2, "(5, 2)", 9, 4), _punto(p, 2, 5, "(2, 5)", -2, -10, "pt3", ctesto="t3"), p.scritta(7, 7, "y = x", "t1", "end", -16, 8)],
               "La retta y = x e i punti simmetrici (5, 2) e (2, 5). Il segmento che li unisce è perpendicolare alla retta ed è diviso a metà.")


def traslazione():
    p = Piano(-1, 7, -1, 6, u=38)
    F = lambda x, y, k: freccia(p.X(x) + 4, p.Y(y) - 1.4, p.X(x + 3) - 6, p.Y(y + 1) + 2, "tr-1")
    s = [punta("tr-1"), p.griglia(), p.assi(tacche_x=(3,), tacche_y=(1,), mid="tr-a"), _retta(p, 2, -1, 0), _retta(p, 2, -1, -5, "curve4")]
    s += [F(x, 2 * x, 0) for x in (0, 1, 2)]
    s += [_punto(p, x, 2 * x, cls="pt1") + _punto(p, x + 3, 2 * x + 1, cls="pt4") for x in (0, 1, 2)]
    s += [p.scritta(3, 6, "y = 2x", "t1", "end", -12, 14), p.scritta(5, 5, "(x, y)", "t4", "start", 9, 6), p.scritta(2, 4, "(x − 3, y − 1)", "t1 alone", "end", -10, 2)]
    return svg(p.w, p.h, s, "La retta y = 2x e la stessa retta spostata di 3 a destra e 1 in alto. Tre frecce portano i punti della prima in quelli della seconda.")
