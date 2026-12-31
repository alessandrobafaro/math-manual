"""Figure del Capitolo 2. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi: primo termine (x, a) blu f1, prodotti misti giallo f2, secondo termine (b, unità) verde f4,
pezzo tolto o cancellato rosso f3.
"""
from math import cos, radians, sin

from disegno import MENO, _f, circle, freccia, graffa_o, line, path, punta, rect, svg, text

APICI = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def mono(c, g, primo=False):
    """Termine c·x^g con il segno davanti, scritto con gli apici."""
    s = MENO if c < 0 else ("" if primo else "+")
    if g == 0:
        return f"{s}{abs(c)}"
    v = "x" + (str(g).translate(APICI) if g > 1 else "")
    return s + ("" if abs(c) == 1 else str(abs(c))) + v


def tess(x, y, w, h, cls, s="", t=""):
    return rect(x, y, w, h, cls) + (text(x + w / 2, y + h / 2 + 5, s, t) if s else "")


def griglia(xs, ys, nomix, nomiy, celle, x0=44, y0=30):
    """Rettangolo diviso in colonne xs e righe ys; celle[r][c] = (classe, scritta, classe del testo)."""
    p, y = [], y0
    for r, h in enumerate(ys):
        x = x0
        for c, w in enumerate(xs):
            p.append(tess(x, y, w, h, *celle[r][c]))
            if r == 0:
                p.append(text(x + w / 2, y0 - 9, nomix[c]))
            x += w
        p.append(text(x0 - 14, y + h / 2 + 5, nomiy[r]))
        y += h
    return p


def prodotto_area():
    p = griglia([110, 66], [110, 44], ["x", "3"], ["x", "2"],
                [[("f1", "x²", "t1"), ("f2", "3x", "t2")], [("f2", "2x", "t2"), ("f4", "6", "t4")]])
    return svg(236, 194, p, "Rettangolo di lati x+3 e x+2 diviso in quattro: x al quadrato, 3x, 2x e 6.")


def quadrato_somma():
    p = griglia([110, 50], [110, 50], ["a", "b"], ["a", "b"],
                [[("f1", "a²", "t1"), ("f2", "ab", "t2")], [("f2", "ab", "t2"), ("f4", "b²", "t4")]])
    return svg(220, 200, p, "Quadrato di lato a+b diviso in a al quadrato, due rettangoli ab e b al quadrato.")


def quadrato_differenza():
    a, b, x0, y0 = 160, 48, 40, 34
    d = a - b
    p = [tess(x0, y0, d, d, "f1", "(a − b)²", "t1"), rect(x0 + d, y0, b, d, "f2"), rect(x0, y0 + d, d, b, "f2"),
         tess(x0 + d, y0 + d, b, b, "f3", "b²", "t3")]
    p += [text(x0 + d / 2, y0 - 10, "a − b"), text(x0 + d + b / 2, y0 - 10, "b"), text(x0 + a + 10, y0 + a / 2 + 5, "a", "", "start"),
          graffa_o(x0, x0 + a, y0 + a + 5), text(x0 + a / 2, y0 + a + 26, "a")]
    p += [text(x0 + d + b / 2, y0 + d / 2 + 4, "striscia", "small"), text(x0 + d / 2, y0 + d + b / 2 + 4, "striscia", "small")]
    return svg(230, 226, p, "Quadrato di lato a. In alto a sinistra il quadrato di lato a meno b. "
                            "Le due strisce larghe b si sovrappongono nell'angolo di area b al quadrato.")


def somma_differenza():
    a, b, y0 = 116, 40, 30
    d, x1, x2 = a - b, 28, 198
    p = [punta("sd-1"), rect(x1, y0, a, d, "f1"), rect(x1, y0 + d, d, b, "f2"), rect(x1 + d, y0 + d, b, b, "hole"),
         text(x1 + d + b / 2, y0 + d + b / 2 + 5, "b²", "t3")]
    p += [text(x1 + a / 2, y0 - 9, "a"), text(x1 - 6, y0 + d / 2 + 5, "a−b", "small", "end"), text(x1 - 10, y0 + d + b / 2 + 5, "b"),
          text(x1 + d / 2, y0 + a + 17, "a−b", "small")]
    p.append(freccia(x1 + a + 8, y0 + d / 2, x2 - 10, y0 + d / 2, "sd-1"))
    p += [rect(x2, y0, a, d, "f1"), rect(x2 + a, y0, b, d, "f2"), text(x2 + a / 2, y0 - 9, "a"), text(x2 + a + b / 2, y0 - 9, "b"),
          text(x2 + a + b + 6, y0 + d / 2 + 5, "a − b", "", "start"), graffa_o(x2, x2 + a + b, y0 + d + 5), text(x2 + (a + b) / 2, y0 + d + 27, "a + b")]
    return svg(400, 166, p, "A sinistra un quadrato di lato a senza l'angolo b al quadrato, tagliato in due rettangoli. "
                            "A destra gli stessi due rettangoli affiancati: base a+b, altezza a−b.")


def quadrato_trinomio():
    L, N = [88, 58, 36], "abc"
    celle = [[(("f1" if r == c else "f2"), N[c] + "²" if r == c else "".join(sorted(N[r] + N[c])), "t1" if r == c else "t2")
              for c in range(3)] for r in range(3)]
    return svg(240, 222, griglia(L, L, N, N, celle), "Quadrato di lato a+b+c diviso in nove: a², b², c² sulla diagonale e due volte ab, ac, bc.")


def _scatola(ox, oy, x, y, z, dx, dy, dz, cls):
    c, s = cos(radians(30)), sin(radians(30))
    P = lambda i, j, k: f"{_f(ox + (i - j) * c)} {_f(oy + (i + j) * s - k)}"
    X, Y, Z = x + dx, y + dy, z + dz
    facce = [[(x, y, Z), (X, y, Z), (X, Y, Z), (x, Y, Z)], [(x, Y, z), (X, Y, z), (X, Y, Z), (x, Y, Z)], [(X, y, z), (X, Y, z), (X, Y, Z), (X, y, Z)]]
    return "".join(path("M" + "L".join(P(*q) for q in f) + "Z", cls) for f in facce)


def cubo(a=62, b=30):
    p, ox, oy = [], 195, 104
    # la parte a sta davanti e in basso; b dietro e in alto
    X, Z = [(0, b), (b, a)], [(0, a), (a, b)]
    cl = {3: "f1", 2: "f2", 1: "f4", 0: "f3"}
    for k in range(2):
        for i in range(2):
            for j in range(2):
                (x, dx), (y, dy), (z, dz) = X[i], X[j], Z[k]
                p.append(_scatola(ox, oy, x, y, z, dx, dy, dz, cl[[dx, dy, dz].count(a)]))
    p.append(text(ox + 104, oy - 40, "(a + b)³", "", "start"))
    y1 = 268
    s = 0.62
    for cx, (dx, dy, dz), cls, q, t, tc in [(52, (a, a, a), "f1", "1", "a³", "t1"), (152, (a, a, b), "f2", "3", "a²b", "t2"),
                                          (252, (a, b, b), "f4", "3", "ab²", "t4"), (342, (b, b, b), "f3", "1", "b³", "t3")]:
        dx, dy, dz = dx * s, dy * s, dz * s
        h = (dx + dy) * 0.5
        p.append(_scatola(cx - (dx - dy) * cos(radians(30)) / 2, y1 - h, 0, 0, 0, dx, dy, dz, cls))
        p.append(text(cx, y1 + 22, f"{q} × {t}", tc))
    return svg(390, 298, p, "Un cubo di spigolo a+b tagliato in otto pezzi: uno a³, tre a²b, tre ab², uno b³.")


def tartaglia(righe=6):
    p, r = [], [1]
    dx, dy, cx = 44, 31, 215
    for i in range(righe):
        y = 24 + i * dy
        p.append(text(54, y + 5, f"(a + b){str(i).translate(APICI)}", "small"))
        for j, v in enumerate(r):
            x = cx + (j - i / 2) * dx
            if i:
                if j < i:
                    p.append(line(x + dx / 2 - 6, y - dy + 9, x + 7, y - 10, "tick"))
                if j > 0:
                    p.append(line(x - dx / 2 + 6, y - dy + 9, x - 7, y - 10, "tick"))
            if i == 4 and j == 2:
                p.append(circle(x, y, 13, "f2"))
            if i == 3 and j in (1, 2):
                p.append(circle(x, y, 11, "f1"))
            p.append(text(x, y + 5, v, "big" if v > 1 else ""))
        r = [1] + [r[k] + r[k + 1] for k in range(len(r) - 1)] + [1]
    return svg(350, 200, p, "Triangolo di Tartaglia fino alla quinta riga: 1; 1 1; 1 2 1; 1 3 3 1; 1 4 6 4 1; 1 5 10 10 5 1. Evidenziato 3 più 3 uguale 6.")


def completa():
    p = griglia([110, 48], [110, 48], ["x", "3"], ["x", "3"], [[("f1", "x²", "t1"), ("f2", "3x", "t2")], [("f2", "3x", "t2"), ("hole", "9", "t3")]])
    return svg(220, 198, p, "Quadrato di lato x+3: x al quadrato e due strisce 3x sono colorati, l'angolo di area 9 è tratteggiato.")


def catena():
    p, X = [], [142, 206, 270, 334]
    p += [text(20, 32, "a · (…)", "t1", "start"), text(20, 68, "−b · (…)", "t2", "start"), line(16, 84, 372, 84, "axis"), text(20, 108, "somma", "", "start")]
    p += [rect(x - 28, y, 56, 24, "f3") for x in X[1:3] for y in (15, 51)]
    for x, t in zip(X, ["a³", "+ a²b", "+ ab²"]):
        p.append(text(x, 32, t))
    for x, t in zip(X[1:], ["− a²b", "− ab²", "− b³"]):
        p.append(text(x, 68, t))
    p += [text(X[0], 108, "a³", "big"), text(X[3], 108, "− b³", "big")]
    return svg(388, 120, p, "Due righe di prodotti incolonnati: a³ + a²b + ab² e sotto −a²b − ab² − b³. Al centro si cancellano, resta a³ − b³.")


def scala(A=(2, -3, 4, 5), B=(1, -1, 2)):
    A, n = list(A), len(A)
    X = lambda i: 46 + i * 50
    p, Q, y = [], [], 28
    p += [text(X(i), y, mono(c, n - 1 - i, i == 0)) for i, c in enumerate(A)]
    xb = X(n - 1) + 34
    for i in range(n - len(B) + 1):
        q = A[i] // B[0]
        assert q * B[0] == A[i]
        Q.append(q)
        y += 25
        for j, c in enumerate(B):
            p.append(text(X(i + j), y, mono(-q * c, n - 1 - i - j, j == 0), "t2"))
            A[i + j] -= q * c
        p.append(line(X(i) - 24, y + 8, X(n - 1) + 20, y + 8, "tick"))
        y += 27
        ultimo = i == n - len(B)
        inizio = True
        for j in range(i + 1, n):
            if A[j] or not ultimo and j > i + 1:
                s = mono(A[j], n - 1 - j, inizio) if A[j] else "+0" + mono(1, n - 1 - j)[1:]
                p.append(text(X(j), y, s, "t3" if ultimo else ""))
                inizio = False
    p += [line(xb, 12, xb, 72, "axis"), line(xb, 40, xb + 132, 40, "axis")]
    p += [text(xb + 24 + 42 * j, 28, mono(c, len(B) - 1 - j, j == 0), "t1") for j, c in enumerate(B)]
    p += [text(xb + 24 + 42 * j, 60, mono(c, len(Q) - 1 - j, j == 0), "t4") for j, c in enumerate(Q)]
    p += [text(xb + 66, 84, "quoziente", "small"), text(X(n - 1) + 34, y, "resto", "small", "start")]
    return svg(370, y + 14, p, "Divisione in colonna di 2x³−3x²+4x+5 per x²−x+2: quoziente 2x−1, resto −x+7.")


def ruffini(C=(2, -7, 0, 5), a=3):
    X = [96, 156, 216, 292]
    m = lambda v: str(v).replace("-", MENO)
    p, b = [punta("ruf-1")], [C[0]]
    p += [text(x, 30, m(c), "big") for x, c in zip(X, C)] + [text(36, 74, m(a), "t2")]
    p += [line(60, 12, 60, 122, "axis"), line(254, 12, 254, 122, "axis"), line(20, 90, 326, 90, "axis")]
    for i in range(1, 4):
        k = b[-1] * a
        p += [text(X[i], 74, m(k), "t2"), freccia(X[i - 1] + 13, 102, X[i] - 15, 78, "ruf-1"), text((X[i - 1] + X[i]) / 2 - 8, 86 if i < 3 else 84, f"·{a}", "small")]
        b.append(C[i] + k)
    p.append(text(X[0], 114, m(b[0]), "t1"))
    p += [text(X[i], 114, m(b[i]), "t1" if i < 3 else "t3") for i in range(1, 4)]
    p += [text(X[1], 142, "quoziente", "small"), text(X[3], 142, "resto", "small")]
    return svg(346, 152, p, "Schema di Ruffini. Coefficienti 2, −7, 0, 5; numero 3. Riga sotto: 2, −1, −3, resto −4.")


def ricomporre():
    X, u, y, p = 54, 17, 26, [punta("ri-1")]
    x = 8
    p.append(tess(x, y + 8, X, X, "f1", "x²", "t1"))
    x += X + 8
    for i in range(5):
        p.append(rect(x + i * (u + 4), y + 8, u, X, "f2"))
    x += 5 * (u + 4)
    for i in range(6):
        p.append(rect(8 + i * (u + 5), y + X + 18, u, u, "f4"))
    p.append(freccia(x + 4, y + 40, x + 34, y + 40, "ri-1"))
    x0 = x + 62
    p += [tess(x0, y, X, X, "f1", "x²", "t1")] + [rect(x0 + X + i * u, y, u, X, "f2") for i in range(3)]
    p += [rect(x0, y + X + j * u, X, u, "f2") for j in range(2)] + [rect(x0 + X + i * u, y + X + j * u, u, u, "f4") for i in range(3) for j in range(2)]
    p += [text(x0 + X / 2, y - 8, "x"), text(x0 + X + 1.5 * u, y - 8, "3"), text(x0 - 10, y + X / 2 + 5, "x"), text(x0 - 10, y + X + u + 5, "2")]
    return svg(350, 132, p, "Un quadrato x², cinque rettangoli x e sei quadratini si ricompongono in un rettangolo di lati x+3 e x+2.")
