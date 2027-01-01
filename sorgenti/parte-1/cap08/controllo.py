#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 8. Si ferma con un errore se qualcosa nel testo è sbagliato."""
import random
from itertools import product

from sympy import Abs, Eq, Point, Rational as F, Triangle, expand, factor, simplify, solve, sqrt, symbols

x, y, a, b, c, d, m, q, k, t, h, n = symbols("x y a b c d m q k t h n", real=True)
a1, b1, c1, m1, q1, x0, y0 = symbols("a1 b1 c1 m1 q1 x0 y0", real=True)
fatti = 0


def vero(cond, cosa):
    global fatti
    assert cond, cosa
    fatti += 1


def ug(*coppie, cosa):
    for u, v in coppie:
        assert simplify(u - v) == 0, (cosa, u, v)
    vero(True, cosa)


def P(*v):
    return tuple(F(str(w)) if isinstance(w, float) else w for w in v)


def q2(A, B):
    return (B[0] - A[0]) ** 2 + (B[1] - A[1]) ** 2


def det(A, B, C):
    return (B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0])


def pend(A, B):
    return F(B[1] - A[1], B[0] - A[0])


def val(r, A):
    return r.subs({x: A[0], y: A[1]})


def inc(r, s):
    w = solve([r, s], [x, y], dict=True)
    return (w[0][x], w[0][y]) if w else None


def dist(r, A):
    return Abs(val(r, A)) / sqrt(r.coeff(x) ** 2 + r.coeff(y) ** 2)


def stessa(r, s):
    """Due equazioni di primo grado descrivono la stessa retta?"""
    r, s = expand(r), expand(s)
    u, v = [r.coeff(x), r.coeff(y), r.subs({x: 0, y: 0})], [s.coeff(x), s.coeff(y), s.subs({x: 0, y: 0})]
    return all(simplify(u[i] * v[j] - u[j] * v[i]) == 0 for i, j in product(range(3), repeat=2))


def simmetrico(r, A):
    u, v = r.coeff(x), r.coeff(y)
    w = -val(r, A) / (u**2 + v**2)
    H = (A[0] + w * u, A[1] + w * v)
    return H, (A[0] + 2 * w * u, A[1] + 2 * w * v)


def vertici(vincoli):
    """Vertici di una regione limitata da disequazioni e >= 0."""
    out = set()
    for i, r in enumerate(vincoli):
        for s in vincoli[i + 1:]:
            V = inc(r, s)
            if V and all(val(w, V) >= 0 for w in vincoli):
                out.add(V)
    return out


# 1 Coordinate
vero(q2((-3, 1), (5, 7)) == 100 and 5 + 3 == 8 and 7 - 1 == 6, "1.2")
A, B = (1, 1), (7, 4)
vero([(A[0] + F(i, 3) * 6, A[1] + F(i, 3) * 3) for i in (1, 2)] == [(3, 2), (5, 3)], "1.3 terzi")
xa, xb, xc = symbols("xa xb xc")
ug((a + (b - a) / 2, (a + b) / 2), (xa + F(2, 3) * ((xb + xc) / 2 - xa), (xa + xb + xc) / 3), cosa="1.3 medie")
ug(((a + c) * (b + d) - a * b - c * d - 2 * b * c, a * d - b * c), cosa="1.4")
vero(det((1, 1), (6, 2), (3, 5)) == 18 and F(18, 2) == 9 == Triangle(Point(1, 1), Point(6, 2), Point(3, 5)).area, "1.4 esempio")
for _ in range(300):
    T = [(random.randint(-9, 9), random.randint(-9, 9)) for _ in range(3)]
    D = det(*T)
    assert (D == 0) == Point.is_collinear(*[Point(*v) for v in T])
    assert D == 0 or abs(Triangle(*[Point(*v) for v in T]).area) == F(abs(D), 2)
vero(True, "1.4 formula dell'area e allineamento in ogni posizione")
vero(9 + 16 == 25 and 4 + 9 == 13 and 0 + 25 == 25, "1.5")

# 2 La retta
vero(F(12, 100) == F(3, 25) and pend((-4, -1), (-2, 0)) == pend((0, 1), (6, 4)) == F(1, 2), "2.1")
f = lambda v: F(v, 2) + 2
vero(f(4) == 4 and -2 * 0 + 3 == 3 and -2 * 2 + 3 == -1 and pend((0, 5), (1, 5 + 7)) == 7, "2.2")
ug((m * (x + h) + q - (m * x + q), m * h), cosa="2.3")
C = [1000]
for _ in range(3):
    C.append(C[-1] * F(104, 100))
vero([round(float(C[i + 1] - C[i]), 2) for i in range(3)] == [40.0, 41.6, 43.26], "2.3 composto")
vero(F(212 - 32, 100) == F(9, 5) and F(9, 5) * 10 + 32 == 50 and F(9, 5) * 20 + 32 == 68, "2.3 Fahrenheit")
vero(pend((1, 5), (4, -1)) == -2 and stessa(y - 5 + 2 * (x - 1), y + 2 * x - 7) and -2 * 4 + 7 == -1, "2.4")
ug((m * (x - x0) + y0, m * x + (y0 - m * x0)), cosa="2.4 forme")
vero(stessa(2 * x - 3 * y + 6, -4 * x + 6 * y - 12) and stessa(3 * x + 4 * y - 12, x / 4 + y / 3 - 1), "2.5")
ug((solve(a * x + b * y + c, y)[0], -a / b * x - c / b), cosa="2.5 pendenza")
ug((solve(Eq(m * x + q, m1 * x + q1), x)[0], (q1 - q) / (m - m1)), cosa="2.6")
vero([f(v) + 1 - (F(v, 2) + 1) for v in (1, 2, 3, 4)] == [2] * 4 and [F(v, 2) + 3 - (v + 1) for v in range(5)] == [2, F(3, 2), 1, F(1, 2), 0], "2.6 dislivelli")
vero(3 * 2 + 4 * 3 == 18 and 4 * 2 - 3 * 3 == -1 and F(1, 2) * -2 == -1, "2.6-2.7 esempi")
ug((m * (-1 / m), -1), ((-a / b) * (b / a), -1), cosa="2.7")

# 3 Più rette
vero(solve(1000 + 40 * n - 1200 - 20 * n, n) == [10] and 1000 + 400 == 1400 == 1200 + 200, "3.1 accordi")
r, s = x + 2 * y - 8, 3 * x - 2 * y
vero(inc(r, s) == (2, 3) and expand(r + s) == 4 * x - 8 and expand(3 * r - s) == 8 * y - 24, "3.1 riduzione")
Q = (5, 1)
vero((val(r, Q), val(s, Q)) == (-1, 13) and expand(13 * r + s) == 16 * x + 24 * y - 104 and stessa(13 * r + s, 2 * x + 3 * y - 13), "3.2 metodo")
vero(val(2 * x + 3 * y - 13, Q) == 0 == val(2 * x + 3 * y - 13, (2, 3)), "3.2 controllo")
fa = (k + 1) * x + (k - 2) * y - 3
ug((fa, (x - 2 * y - 3) + k * (x + y)), cosa="3.2 fascio")
vero(inc(x + y, x - 2 * y - 3) == (1, -1) and expand(val(fa, (1, -1))) == 0, "3.2 base")
vero([stessa(fa.subs(k, v), e) for v, e in ((0, 2 * y - x + 3), (F(1, 2), y - x + 2), (1, y - 2 * x + 3), (2, x - 1), (5, y + 2 * x - 1), (-1, y + 1), (-4, x + 2 * y + 1))] == [True] * 7, "3.2 figura")
vero(0 < 3 and 2 * 0 - 0 < 3 and all((2 * u - v < 3) == (v > 2 * u - 3) for u in range(-5, 6) for v in range(-9, 10)), "3.3")
V = vertici([x, y, 8 - x - 2 * y, 12 - 3 * x - 2 * y])
vero(V == {(0, 0), (4, 0), (2, 3), (0, 4)} and inc(8 - x - 2 * y, y) == (8, 0) and val(12 - 3 * x - 2 * y, (8, 0)) < 0, "3.3 regione")
vero([50 * u + 40 * v for u, v in ((0, 0), (4, 0), (2, 3), (0, 4))] == [0, 200, 220, 160], "3.4")
ug((50 * (x + t * a) + 40 * (y + t * b) - 50 * x - 40 * y, t * (50 * a + 40 * b)), cosa="3.4 spostamento")

# 4 Usare le coordinate
r, A = 3 * x - 4 * y + 7, (3, 9)
H, S = simmetrico(r, A)
vero(val(r, A) == -20 and val(r, (3, 4)) == 0 == val(r, (-5, -2)) and dist(r, A) == 4 and 5 * F(8, 10) == 4 and sqrt(64 + 36) == 10, "4.1")
vero(H == P(5.4, 5.8) and val(r, H) == 0 and q2(A, H) == 16 and S == P(7.8, 2.6), "4.1 H, 4.4 simmetrico")
xv, yv = symbols("xv yv", real=True)
ug((Abs(yv - (-a / b) * xv - (-c / b)), Abs(a * xv + b * yv + c) / Abs(b)), (sqrt(1 + (a / b) ** 2), sqrt(a**2 + b**2) / Abs(b)), cosa="4.1 forma generale")
ug((a * (x0 + t * a) + b * (y0 + t * b) + c, a * x0 + b * y0 + c + t * (a**2 + b**2)), cosa="4.1 cammino")
for _ in range(200):
    u, v, w, xx, yy = [random.randint(-7, 7) for _ in range(5)]
    if u or v:
        e = u * x + v * y + w
        H, _s = simmetrico(e, (xx, yy))
        assert val(e, H) == 0 and q2((xx, yy), H) == dist(e, (xx, yy)) ** 2
vero(True, "4.1 formula contro piede della perpendicolare, anche con rette verticali")
vero(stessa((x + 1) ** 2 + (y - 1) ** 2 - (x - 5) ** 2 - (y - 3) ** 2, 3 * x + y - 8) and expand((x + 1) ** 2 + (y - 1) ** 2 - x**2 - y**2) == 2 * x - 2 * y + 2
     and expand((x - 5) ** 2 + (y - 3) ** 2 - x**2 - y**2) == -10 * x - 6 * y + 34, "4.2 asse")
vero(val(3 * x + y - 8, (2, 2)) == 0 and pend((-1, 1), (5, 3)) == F(1, 3) and q2((1, 5), (-1, 1)) == 20 == q2((1, 5), (5, 3)) and val(3 * x + y - 8, (1, 5)) == 0, "4.2 controllo")
s = 4 * x - 3 * y
vero(solve(s - 5 * y, y) == [x / 2] and solve(s + 5 * y, y) == [-2 * x] and dist(s, (4, 2)) == 2 and (F(4, 3) + 0) / 2 == F(2, 3), "4.2 bisettrici")
vero(dist(s, (2, -4)) == 4, "4.2 seconda bisettrice")
ug(((a - a1) * (a + a1) + (b - b1) * (b + b1), a**2 + b**2 - a1**2 - b1**2), cosa="4.2 perpendicolari")
p4 = symbols("p1:5")
ug((((p4[0] + p4[1]) / 2 + (p4[2] + p4[3]) / 2) / 2, sum(p4) / 4), (((p4[1] + p4[2]) / 2 + (p4[3] + p4[0]) / 2) / 2, sum(p4) / 4), cosa="4.3 quadrilatero")
alt = -b * x + c * y + a * b
ug((val(alt, (a, 0)), 0), (solve(alt.subs(x, 0), y)[0], -a * b / c), (-b * b + 0 * c, -b * b), cosa="4.3 altezze")
vero((-a * b / c).subs({a: -3, b: 5, c: 5}) == 3, "4.3 ortocentro")
vero(expand(2 * (x - 3) + 1) == 2 * x - 5 and solve(x - 2 * y, y) == [x / 2], "4.4 rette")
ug(((x - y) / (y - x), -1), cosa="4.4 y = x")
mov = [lambda u, v: (u + 3, v + 1), lambda u, v: (u, -v), lambda u, v: (-u, v), lambda u, v: (-u, -v), lambda u, v: (2 * 3 - u, 2 * 1 - v),
       lambda u, v: (2 * 3 - u, v), lambda u, v: (v, u), lambda u, v: (-v, u)]
xa, ya, xb, yb = symbols("xa ya xb yb")
ug(*[(q2(g(xa, ya), g(xb, yb)), q2((xa, ya), (xb, yb))) for g in mov], cosa="4.4 distanze conservate")

# errori tipici
vero(pend((2, 0), (0, 3)) == F(-3, 2) and 2 * -2 == -4 and sqrt(64 + 36) == 10 and dist(2 * x - y + 3, (4, 1)) == 2 * sqrt(5) and 0 + 3 + 3 == 6, "errori")
vero(((2 + 8) // 2, (3 + 5) // 2) == (5, 4) and val(y - 2 * (x - 3), (3, 0)) == 0, "errori 2")

# esercizi
T = [(1, 1), (5, 3), (3, 7)]
vero((q2(T[0], T[1]), q2(T[1], T[2]), q2(T[2], T[0])) == (20, 20, 40) and F(det(*T), 2) == 10 == F(20, 2), "es 1")
vero((F(-4 + 8, 2), F(5 - 1, 2)) == (2, 2) and (-4 + 4, 5 - 2) == (0, 3) and (8 + 12, -1 - 6) == (20, -7) and (F(-4 + 8 + 2, 3), F(5 - 1 + 5, 3)) == (2, 3), "es 2")
vero(solve(det((1, 2), (3, 5), (k, 11)), k) == [7] and F(det((1, 2), (3, 5), (1, 11)), 2) == 9, "es 3")
vero(expand(3 * (x - 2) - 1) == 3 * x - 7 and pend((-3, 4), (1, 2)) == F(-1, 2) and -F(1, 2) * -3 + F(5, 2) == 4 and -F(1, 2) + F(5, 2) == 2 and pend((-2, 0), (0, 6)) == 3, "es 4")
r = 2 * x - 3 * y + 12
vero(solve(r, y) == [2 * x / 3 + 4] and val(r, (-6, 0)) == 0 and val(2 * x - 3 * y - 3, (3, 1)) == 0 == val(3 * x + 2 * y - 11, (3, 1)), "es 5")
vero(dist(5 * x + 12 * y - 6, (4, 1)) == 2 and dist(2 * x - y + 1, (0, -9)) == 2 * sqrt(5), "es 6")
z = [y, 2 * x - y, 6 - x - y]
vero(vertici(z) == {(0, 0), (6, 0), (2, 4)} and F(6 * 4, 2) == 12 and [all(val(w, V) >= 0 for w in z) for V in ((1, 1), (3, 3), (1, 3), (4, -1))] == [True, True, False, False], "es 7")
ug((x**2 - y**2, (x + y) * (x - y)), cosa="es 8")
tab = [((0, 2, 5, 9), (7, 13, 22, 34)), ((1, 2, 4, 8), (10, 12, 16, 24)), ((0, 1, 2, 3), (5, 6, 8, 11))]
vero([[F(v[i + 1] - v[i], u[i + 1] - u[i]) for i in range(3)] for u, v in tab] == [[3] * 3, [2] * 3, [1, 2, 3]] and all(3 * u + 7 == v for u, v in zip(*tab[0])) and all(2 * u + 8 == v for u, v in zip(*tab[1])), "es 9")
vero(pend((1, 17), (3, 13)) == -2 and 19 - 2 == 17 and 19 - 6 == 13 and solve(19 - 2 * t, t) == [F(19, 2)] and 19 - 24 == -5, "es 10")
r, s = (k - 1) * x + 2 * y - 3, 3 * x + k * y + 1
ug((r.coeff(x) * k - 3 * 2, (k - 3) * (k + 2)), cosa="es 11")
vero(solve(3 * (k - 1) + 2 * k, k) == [F(3, 5)] and not any(stessa(r.subs(k, v), s.subs(k, v)) for v in (3, -2)) and expand(r.subs(k, 3)) == 2 * x + 2 * y - 3 and expand(r.subs(k, -2)) == -3 * x + 2 * y - 3, "es 11b")
A, B, C = (-1, 0), (5, 2), (4, 5)
som = lambda U, W, Z: (U[0] + W[0] - Z[0], U[1] + W[1] - Z[1])
vero(som(A, C, B) == (-2, 3) and som(A, B, C) == (0, -3) and som(B, C, A) == (10, 7) and pend(A, B) * pend(B, C) == -1 and pend(A, B) == F(1, 3), "es 12")
vero(all(pend(u, v) * pend(v, w) != -1 for u, v, w in ((A, C, B), (C, B, (0, -3)), (A, B, (10, 7))) if (u, v, w) != (A, B, C)), "es 12: solo uno è un rettangolo")
fa = (k + 2) * x + (1 - k) * y - (k + 5)
ug((fa, (2 * x + y - 5) + k * (x - y - 1)), cosa="es 13")
vero(inc(2 * x + y - 5, x - y - 1) == (2, 1) and expand(fa.subs(k, 1)) == 3 * x - 6 and expand(fa.subs(k, -5)) == -3 * x + 6 * y, "es 13b")
ug(((1 + m**2) + (1 + m1**2) - (m - m1) ** 2, 2 + 2 * m * m1), cosa="es 14")
vero(val(3 * x - y - 4, (2, 5)) == -3 and 5 > 3 * 2 - 4 and not stessa(3 * x - 2 * y, 6 * x - 4 * y - 5), "es 15")
A, B, C = (-2, 4), (5, 5), (2, -4)
eq = lambda U: expand((x - U[0]) ** 2 + (y - U[1]) ** 2 - x**2 - y**2)
vero([eq(U) for U in (A, B, C)] == [4 * x - 8 * y + 20, -10 * x - 10 * y + 50, -4 * x + 8 * y + 20] and stessa(eq(A) - eq(B), 7 * x + y - 15) and stessa(eq(A) - eq(C), x - 2 * y)
     and inc(7 * x + y - 15, x - 2 * y) == (2, 1) and [q2((2, 1), U) for U in (A, B, C)] == [25] * 3, "es 16")
vero(dist(3 * x - 4 * y + 1, (3, 0)) == 2 and val(3 * x - 4 * y - 9, (3, 0)) == 0 and val(3 * x - 4 * y + 11, (-1, 2)) == 0 and dist(3 * x - 4 * y + 1, (-1, 2)) == 2, "es 17")
L = lambda v: sqrt(q2((1, 2), (v, 0))) + sqrt(q2((v, 0), (7, 4)))
vero(pend((1, -2), (7, 4)) == 1 and 3 - 3 == 0 and simplify(L(3) - 6 * sqrt(2)) == 0 and round(float(6 * sqrt(2)), 2) == 8.49 and all(float(L(F(i, 10))) > float(L(3)) for i in range(-50, 120) if i != 30), "es 18")
vero([(u, v) for u in range(50) for v in range(20) if 3 * u + 5 * v == 47] == [(4, 7), (9, 4), (14, 1)] and not [1 for u in range(-60, 60) for v in range(-60, 60) if 6 * u + 9 * v == 10], "es 19")
ug(((a + b) ** 2 + c**2 + (b - a) ** 2 + c**2, 2 * a**2 + 2 * (b**2 + c**2)), cosa="es 20")

# verifica
vero(q2((-1, 2), (3, 5)) == 25 and (F(-1 + 3, 2), F(7, 2)) == (1, F(7, 2)) and (3 + 4, 5 + 3) == (7, 8) and (F(3 + 1, 2), F(5 - 2, 2)) == (2, F(3, 2)), "v 1")
vero(det((1, 1), (7, 3), (3, 8)) == 38 and det((-2, 0), (4, 2), (13, 5)) == 0 and pend((-2, 0), (4, 2)) == F(1, 3) == pend((4, 2), (13, 5)), "v 2")
vero(pend((-2, 5), (4, 2)) == F(-1, 2) and all(val(x + 2 * y - 8, W) == 0 for W in ((-2, 5), (4, 2), (8, 0), (0, 4))), "v 3")
vero(val(3 * x - 2 * y - 20, (6, -1)) == 0 == val(2 * x + 3 * y - 9, (6, -1)) and F(3, 2) * F(-2, 3) == -1, "v 5")
vero(solve(120 - 5 * t - 30 - 4 * t, t) == [10] and 120 - 50 == 70 == 30 + 40 and F(120, 5) == 24, "v 7")
fa = (k + 1) * x + (2 * k - 1) * y - 7 * k - 1
ug((fa, (x - y - 1) + k * (x + 2 * y - 7)), cosa="v 8")
vero(inc(x - y - 1, x + 2 * y - 7) == (3, 2) and expand(fa.subs(k, -1)) == -3 * y + 6, "v 8b")
r = 4 * x + 3 * y - 9
H, S = simmetrico(r, (2, -3))
vero(val(r, (2, -3)) == -10 and dist(r, (2, -3)) == 2 and H == P(3.6, -1.8) and S == P(5.2, -0.6) and val(r, H) == 0, "v 9")
V = vertici([x, y, 6 - x - y, 10 - 2 * x - y])
vero(V == {(0, 0), (5, 0), (4, 2), (0, 6)} and [3 * u + 2 * v for u, v in ((0, 0), (5, 0), (4, 2), (0, 6))] == [0, 15, 16, 12], "v 10")
e = eq((1, -2)) - eq((5, 4))
vero(eq((1, -2)) == -2 * x + 4 * y + 5 and eq((5, 4)) == -10 * x - 8 * y + 41 and stessa(e, 2 * x + 3 * y - 9) and solve(2 * x - 9, x) == [F(9, 2)] and val(2 * x + 3 * y - 9, (3, 1)) == 0, "v 11")
ug((q2((2 * a, 0), (0, 2 * b)), 4 * q2((0, 0), (a, b))), cosa="v 12")
print(f"Capitolo 8: {fatti} gruppi di risultati controllati, tutti corretti.")
