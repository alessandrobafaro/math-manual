#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 9. Si ferma con un errore se qualcosa nel testo è sbagliato."""
from math import isclose
from sympy import (Abs, Eq, Poly, Rational as F, apart, discriminant, expand, factor, pi, simplify, solve, solveset, sqrt,
                   symbols, together, S)

x, y, m, q, t, u, v, X, Y = symbols("x y m q t u v X Y", real=True)
a, b, c, d, r, p, k, h = symbols("a b c d r p k h", positive=True)
fatti = 0


def vero(cond, cosa):
    global fatti
    assert bool(cond), cosa
    fatti += 1


def ug(*coppie, cosa):
    """Uguaglianze tra espressioni."""
    for s, w in coppie:
        assert simplify(s - w) == 0, (cosa, s, w)
    vero(True, cosa)


def dist(P, Q):
    return sqrt((P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2)


def dr(P, A, B, C):
    """Distanza di P dalla retta Ax + By + C = 0."""
    return Abs(A * P[0] + B * P[1] + C) / sqrt(A**2 + B**2)


def su(eq, *punti):
    """Tutti i punti annullano eq."""
    return all(simplify(eq.subs({x: P[0], y: P[1]})) == 0 for P in punti)


def sist(*eq):
    return {tuple(s) for s in solve(eq, [x, y])}


# 1.2: PO = 2 PA, con A(3, 0)
ug((4 * ((x - 3) ** 2 + y**2) - (x**2 + y**2), 3 * (x**2 - 8 * x + 12 + y**2)), (x**2 + y**2 - 8 * x + 12, (x - 4) ** 2 + y**2 - 4), cosa="1.2")
for P in ((2, 0), (6, 0), (4, 2), (5, sqrt(3))):
    vero(su((x - 4) ** 2 + y**2 - 4, P) and dist(P, (0, 0)) == 2 * dist(P, (3, 0)), "1.2 punti")

# 2.1-2.4: centro (2, 1), raggio 5
G = (x - 2) ** 2 + (y - 1) ** 2 - 25
ug((G, x**2 + y**2 - 4 * x - 2 * y - 20), cosa="2.1")
vero(su(G, (5, 5), (6, 4), (6, -2), (7, 1), (-3, 1), (2, 6), (2, -4)) and (6 - 2) ** 2 + (-3 - 1) ** 2 == 32 > 25, "2.1 punti")
vero((G + 25).subs({x: 5, y: -2}) == 18, "2.1 interno")
ug((x**2 + y**2 - 6 * x + 4 * y + 4, (x - 3) ** 2 + (y + 2) ** 2 - 9), (x**2 + y**2 - 6 * x + 4 * y + 13, (x - 3) ** 2 + (y + 2) ** 2),
   (x**2 + y**2 - 6 * x + 4 * y + 20, (x - 3) ** 2 + (y + 2) ** 2 + 7), cosa="2.2")
vero(sist(G, x - 2 * y + 5) == {(-3, 1), (5, 5)}, "2.3 sistema")
ug((G.subs(x, 2 * y - 5), 5 * y**2 - 30 * y + 25), (dr((2, 1), 1, -2, 5), sqrt(5)), (dist((-3, 1), (5, 5)), 4 * sqrt(5)), (2 * sqrt(25 - 5), 4 * sqrt(5)), cosa="2.3")
eqr = expand(x**2 + (m * x + q) ** 2 - r**2)
ug((eqr, (1 + m**2) * x**2 + 2 * m * q * x + q**2 - r**2), (discriminant(eqr, x) / 4, r**2 * (1 + m**2) - q**2), cosa="2.3 discriminante")
# 2.4
x0, y0 = symbols("x0 y0", real=True)
ug(((x - x0) * (x0 - h) + (y - y0) * (y0 - k) + (x0 - h) ** 2 + (y0 - k) ** 2, (x0 - h) * (x - h) + (y0 - k) * (y - k)), cosa="2.4 formula")
ug((3 * (x - 2) + 4 * (y - 1) - 25, 3 * x + 4 * y - 35), (dr((2, 1), 3, 4, -35), 5), cosa="2.4 in (5,5)")
vero(set(solve((1 - 7 * m) ** 2 - 25 * (m**2 + 1), m)) == {F(4, 3), F(-3, 4)}, "2.4 da E(9,2)")
ug(((1 - 7 * m) ** 2 - 25 * (m**2 + 1), 2 * (12 * m**2 - 7 * m - 12)), cosa="2.4 equazione")
vero(discriminant(12 * m**2 - 7 * m - 12, m) == 625 and dist((9, 2), (2, 1)) ** 2 == 50 and dist((9, 2), (5, 5)) == dist((9, 2), (6, -2)) == 5, "2.4 tratti")
vero(sist(G, 3 * x + 4 * y - 35) == {(5, 5)} and sist(G, 4 * x - 3 * y - 30) == {(6, -2)}, "2.4 punti di contatto")
vero(all(e.subs({x: 9, y: 2}) == 0 for e in (3 * x + 4 * y - 35, 4 * x - 3 * y - 30)), "2.4 passano per E")
vero(solve(expand((10 - 5 * m) ** 2 - 25 * (m**2 + 1)), m) == [F(3, 4)] and dr((2, 1), 1, 0, -7) == 5, "2.4 da (7,11)")
ug(((2 - 7) * m + 11 - 1, 10 - 5 * m), (expand((10 - 5 * m) ** 2 - 25 * (m**2 + 1)), 75 - 100 * m), (y - 11 - F(3, 4) * (x - 7), (4 * y - 3 * x - 23) / 4), cosa="2.4 verticale")
vero(sist(G, 4 * y - 3 * x - 23) == {(-1, 5)}, "2.4 contatto della seconda")
# 2.5
s = solve([c * 0 + t, 36 + 6 * u + t, 32 + 4 * u + 4 * v + t], [u, v, t], dict=True)[0]
vero((s[u], s[v], s[t]) == (-6, -2, 0), "2.5 tre punti")
ug((x**2 + y**2 - 6 * x - 2 * y, (x - 3) ** 2 + (y - 1) ** 2 - 10), cosa="2.5")
G1, G2 = x**2 + y**2 - 25, x**2 + y**2 - 12 * x - 6 * y + 35
ug((G2, (x - 6) ** 2 + (y - 3) ** 2 - 10), (G1 - G2, 12 * x + 6 * y - 60), (G1.subs(y, 10 - 2 * x), 5 * (x**2 - 8 * x + 15)), cosa="2.5 due circonferenze")
vero(sist(G1, G2) == {(3, 4), (5, 0)} and 5 - sqrt(10) < sqrt(45) < 5 + sqrt(10), "2.5 punti")
vero(isclose(float(sqrt(45)), 6.7, abs_tol=.05) and isclose(float(5 + sqrt(10)), 8.2, abs_tol=.05) and isclose(float(5 - sqrt(10)), 1.8, abs_tol=.05), "2.5 approssimazioni")

D_, r1, r2 = symbols("D_ r1 r2", positive=True)
ug((expand(r1**2 - ((D_**2 + r1**2 - r2**2) / (2 * D_)) ** 2) * 4 * D_**2, ((D_ + r1) ** 2 - r2**2) * (r2**2 - (D_ - r1) ** 2)), cosa="2.5 quando si toccano")

# 3.1
ug((x**2 + (y - p) ** 2 - (y + p) ** 2, x**2 - 4 * p * y), cosa="3.1")
vero(all(dist((X0, F(X0**2, 4)), (0, 1)) == F(X0**2, 4) + 1 for X0 in (-4, -2, 0, 2, 3, 4)) and dist((4, 4), (0, 1)) == 5, "3.1 p=1")
# 3.2
P2 = x**2 / 4 - 2 * x + 2
ug((P2, F(1, 4) * (x - 4) ** 2 - 2), (a * x**2 + v * x + t, a * (x + v / (2 * a)) ** 2 - (v**2 - 4 * a * t) / (4 * a)), cosa="3.2")
vero(P2.subs(x, 0) == P2.subs(x, 8) == 2 and P2.subs(x, 4) == -2, "3.2 simmetria")
for X0 in (0, 1, 4, 6, 10):
    vero(dist((X0, P2.subs(x, X0)), (4, -1)) == P2.subs(x, X0) + 3, "3.2 fuoco e direttrice")
# 3.3
ug((y**2 - 2 * y - 3, (y - 1) ** 2 - 4), cosa="3.3")
vero(all(dist(((Y0 - 1) ** 2 - 4, Y0), (F(-15, 4), 1)) == (Y0 - 1) ** 2 - 4 + F(17, 4) for Y0 in range(-3, 5)), "3.3 fuoco (-15/4, 1), direttrice x = -17/4")
vero(set(solve(y**2 - 2 * y - 3, y)) == {-1, 3}, "3.3 tagli")
# 3.4
f = a * x**2 + v * x + t
ug((f - (f.subs(x, x0) + m * (x - x0)), (x - x0) * (a * (x + x0) + v - m)), cosa="3.4 fattore")
ug((f - (f.subs(x, x0) + (2 * a * x0 + v) * (x - x0)), a * (x - x0) ** 2), (2 * a * x0 * x - a * x0**2, a * x0**2 + 2 * a * x0 * (x - x0)), cosa="3.4 tangente")
ug((P2 - (x - 7), F(1, 4) * (x - 6) ** 2), (discriminant(P2 - x - q, x), 7 + q), cosa="3.4 esempio")
vero(P2.subs(x, 6) == -1 and set(solve(P2 - (x - 6), x)) == {4, 8} and solve(P2 - (x - 9), x) == [], "3.4 rette parallele")
ug((discriminant(P2 - (m * (x - 3) - 4), x), m**2 + m - 2), cosa="3.4 da E(3,-4)")
vero(set(solve(m**2 + m - 2, m)) == {1, -2} and solve(P2 - (-2 * x + 2), x) == [0], "3.4 le due tangenti")
ug((m * (x - 3) - 4 + 3 * m + 4 - m * x, 0), (P2 - (m * (x - 3) - 4), x**2 / 4 - (2 + m) * x + 6 + 3 * m), cosa="3.4 passaggio")
# 3.5
vero(F(9, 900) == F(1, 100) and 1 / (4 * F(1, 100)) == 25, "3.5 antenna")
# 3.6
ug(((x - 2) ** 2 - 1, x**2 - 4 * x + 3), (2 * (x + 1) * (x - 3), 2 * x**2 - 4 * x - 6), cosa="3.6")
vero(((4 - 2) ** 2 - 1, 2 * 2 * (1 - 3)) == (3, -8), "3.6 punti")
s = solve([u - v + t - 6, u + v + t - 2, 4 * u + 2 * v + t - 3], [u, v, t], dict=True)[0]
vero((s[u], s[v], s[t]) == (1, -2, 3), "3.6 tre punti")

# 4.1
d1q, d2q = (x + c) ** 2 + y**2, (x - c) ** 2 + y**2
ug((d1q - d2q, 4 * c * x), (d1q - (a + c * x / a) ** 2, (1 - c**2 / a**2) * x**2 + y**2 - (a**2 - c**2)), (d2q - (a - c * x / a) ** 2, (1 - c**2 / a**2) * x**2 + y**2 - (a**2 - c**2)), cosa="4.1")
E = x**2 / 25 + y**2 / 16 - 1
ug((((x + 3) ** 2 + y**2 - (5 + F(3, 5) * x) ** 2), 16 * E), cosa="4.1 numeri")
P = (3, F(16, 5))
vero(su(E, P) and dist(P, (-3, 0)) == F(34, 5) == 5 + F(9, 5) and dist(P, (3, 0)) == F(16, 5) == 5 - F(9, 5), "4.1 controllo")
# 4.2
ug((9 * x**2 + 25 * y**2 - 225, 225 * (x**2 / 25 + y**2 / 9 - 1)), cosa="4.2")
vero(sqrt(1 - F(3, 5) ** 2) == F(4, 5) and isclose(149.6 * 0.0167, 2.5, abs_tol=.01) and isclose((1 - 0.0167**2) ** .5, 0.99986, abs_tol=1e-5), "4.2 Terra")
vero(isclose((1 - .81) ** .5, 0.44, abs_tol=.005), "4.2 e = 0,9")
# 4.3
ug(((X**2 + Y**2 - a**2).subs({X: x, Y: a * y / b}), a**2 * (x**2 / a**2 + y**2 / b**2 - 1)), (pi * a**2 * b / a, pi * a * b), cosa="4.3")
# 4.4
ug(((x0 * x + (a / b * y0) * (a / b * y) - a**2) / a**2, x0 * x / a**2 + y0 * y / b**2 - 1), cosa="4.4 formula")
ug((3 * x / 25 + F(16, 5) * y / 16 - 1, (3 * x + 5 * y - 25) / 25), cosa="4.4 esempio")
vero(sist(E, 3 * x + 5 * y - 25) == {P}, "4.4 contatto")
E6 = x**2 + 2 * y**2 - 6
ug((E6.subs(y, q - x), 3 * x**2 - 4 * q * x + 2 * q**2 - 6), (discriminant(E6.subs(y, q - x), x) / 4, 18 - 2 * q**2), cosa="4.4 pendenza data")
vero(sist(E6, x + y - 3) == {(2, 1)} and sist(E6, x + y + 3) == {(-2, -1)}, "4.4 contatti")
ug((4 * x**2 + 9 * y**2 - 16 * x + 18 * y - 11, 4 * (x - 2) ** 2 + 9 * (y + 1) ** 2 - 36), cosa="4.4 traslata")

# 5.1
ug((d1q - (c * x / a + a) ** 2, (1 - c**2 / a**2) * x**2 + y**2 - (a**2 - c**2)), (d2q - (c * x / a - a) ** 2, (1 - c**2 / a**2) * x**2 + y**2 - (a**2 - c**2)), cosa="5.1")
I = x**2 / 9 - y**2 / 16 - 1
P = (5, F(16, 3))
vero(su(I, P) and dist(P, (-5, 0)) == F(34, 3) and dist(P, (5, 0)) == F(16, 3) and F(34, 3) - F(16, 3) == 6, "5.1 controllo")
vero(340 * 2 == 680, "5.1 scoppio")
# 5.2
ug(((x / a - y / b) * (x / a + y / b), x**2 / a**2 - y**2 / b**2), cosa="5.2 fattori")
for X0, retta, curva, diff in ((5, 6.667, 5.333, 1.333), (10, 13.333, 12.719, 0.614), (100, 133.333, 133.273, 0.060), (1000, 1333.333, 1333.327, 0.006)):
    vv = 4 / 3 * (X0**2 - 9) ** .5
    vero(isclose(4 / 3 * X0, retta, abs_tol=6e-4) and isclose(vv, curva, abs_tol=6e-4) and isclose(4 / 3 * X0 - vv, diff, abs_tol=6e-4), "5.2 tabella")
ug((b / a * x - b / a * sqrt(x**2 - a**2), a * b / (x + sqrt(x**2 - a**2))), cosa="5.2 distanza")
vero(sist(I, y - F(4, 3) * x) == set() and len(sist(I, y - F(4, 3) * x + 4)) == 1, "5.2 parallela a un asintoto")
ug((144 * I.subs(y, F(4, 3) * x - 4), 96 * x - 288), cosa="5.2 parallela, calcolo")
# 5.3
ug(((x - y) / sqrt(2) * (x + y) / sqrt(2), (x**2 - y**2) / 2), cosa="5.3")
for P in ((1, 2), (2, 1), (4, F(1, 2)), (F(1, 2), 4)):
    vero(P[0] * P[1] == 2 and abs(dist(P, (2, 2)) - dist(P, (-2, -2))) == 4, "5.3 xy = 2")
# 5.4
ug((2 + 3 / (x - 1), (2 * x + 1) / (x - 1)), ((x - 1) * ((2 * x + 1) / (x - 1) - 2), 3), cosa="5.4")
A, B, C, D = symbols("A B C D", nonzero=True)
ug(((A * x + B) / (C * x + D), A / C + (B * C - A * D) / (C * (C * x + D))), ((x + D / C) * ((A * x + B) / (C * x + D) - A / C), (B * C - A * D) / C**2), cosa="5.4 generale")
om = (2 * x + 1) / (x - 1)
vero([om.subs(x, i) for i in (2, 4, 0, -2)] == [5, 3, -1, 1] and om.subs(x, F(-1, 2)) == 0, "5.4 punti")
ug(((2 * x + 6) / (x + 3), 2), cosa="5.4 caso escluso")

# 6.1
ug((a - c * x / a, c / a * (a**2 / c - x)), (c * x / a - a, c / a * (x - a**2 / c)), cosa="6.1")
e = symbols("e", positive=True)
ug((x**2 + y**2 - e**2 * (x + 3) ** 2, (1 - e**2) * x**2 + y**2 - 6 * e**2 * x - 9 * e**2), cosa="6.1 famiglia")
ug((4 * (x**2 + y**2 - F(1, 4) * (x + 3) ** 2), 3 * (x - 1) ** 2 + 4 * y**2 - 12), (x**2 + y**2 - (x + 3) ** 2, y**2 - 6 * x - 9), (x**2 + y**2 - 4 * (x + 3) ** 2, -(3 * (x + 4) ** 2 - y**2 - 12)), cosa="6.1 tre curve")
ug(((1 - e**2) * (x - 3 * e**2 / (1 - e**2)) ** 2 + y**2 - 9 * e**2 / (1 - e**2), (1 - e**2) * x**2 + y**2 - 6 * e**2 * x - 9 * e**2), cosa="6.1 mai degenere")
# 6.2
ug((4 * x**2 - y**2 - 8 * x - 4 * y - 4, 4 * (x - 1) ** 2 - (y + 2) ** 2 - 4), (x**2 + 4 * y**2 - 2 * x + 1, (x - 1) ** 2 + 4 * y**2), (x**2 - 4 * y**2, (x - 2 * y) * (x + 2 * y)),
   (y**2 - 4 * y + 3, (y - 1) * (y - 3)), cosa="6.2")
# 6.3
An, Cn, Dn, En, Fn = symbols("An Cn Dn En Fn", real=True)
Q = lambda s, w: An * s**2 + Cn * w**2 + Dn * s + En * w + Fn
ug((expand(Q(x0 + u, y0 + v) - Q(x0, y0)), An * u**2 + Cn * v**2 + (2 * An * x0 + Dn) * u + (2 * Cn * y0 + En) * v), cosa="6.3 origine spostata")
P = (5, F(16, 3))
ug((2 * 16 * 5 * (x - 5) - 2 * 9 * F(16, 3) * (y - F(16, 3)), 32 * (5 * x - 3 * y - 9)), (144 * I, 16 * x**2 - 9 * y**2 - 144), (5 * x / 9 - F(16, 3) * y / 16 - 1, (5 * x - 3 * y - 9) / 9), cosa="6.3 tangente")
vero(sist(I, 5 * x - 3 * y - 9) == {P}, "6.3 contatto")
vero(sist(y - x**2 + 1, x**2 + y**2 - 13) == {(2, 3), (-2, 3)} and set(solve(y**2 + y - 12, y)) == {3, -4}, "6.3 sistema")
vero(4 * sqrt(1 - F(9, 25)) == F(16, 5) and 4 - F(4, 25) * 9 == F(64, 25), "6.3 gallerie")

# errori
ug(((x + 3) ** 2 + (y - 2) ** 2 - 16, x**2 + y**2 + 6 * x - 4 * y - 3), (4 * x**2 - 16 * x, 4 * (x - 2) ** 2 - 16), (x**2 + y**2 - 2 * x + 4 * y + 8, (x - 1) ** 2 + (y + 2) ** 2 + 3), (4 * (x - 2) ** 2 - 4, 4 * x**2 - 16 * x + 12), cosa="errori")
vero((x**2 - 4 * x + 5).subs(x, 3) == 2 and 1 / (4 * F(2)) == F(1, 8), "errori parabola")

vero(dist((1, 2), (0, F(1, 8))) == F(17, 8) == 2 + F(1, 8), "errori fuoco")
ug((x**2 - 4 * x + 5 - (2 * x - 4), (x - 3) ** 2), cosa="errori tangente in (3, 2)")

ug((-2 * x + 4 + (x + 1) * (x - 1), x**2 - 2 * x + 3), cosa="3.6 retta piu' correzione")
z_, t_ = symbols("z_ t_", positive=True)
ug(((z_ - D_) ** 2 + t_**2 * z_**2 - D_**2 * t_**2 / (1 + t_**2), (1 + t_**2) * (z_ - D_ / (1 + t_**2)) ** 2), cosa="6.4 distanza dal centro alla quota z")

# esercizi, livello 1
vero(dist((1, 5), (-2, 1)) == dist((1, 5), (4, 9)) == 5 and 1 + 25 == 26, "es 1")
ug(((x - 1) ** 2 + (y - 5) ** 2 - 25, x**2 + y**2 - 2 * x - 10 * y + 1), cosa="es 1 sviluppo")
ug((x**2 + y**2 - 8 * x + 2 * y + 8, (x - 4) ** 2 + (y + 1) ** 2 - 9), (x**2 + y**2 + 2 * x - 6 * y + 10, (x + 1) ** 2 + (y - 3) ** 2), (x**2 + y**2 - 4 * x + 5, (x - 2) ** 2 + y**2 + 1),
   (2 * x**2 + 2 * y**2 - 2 * x, 2 * ((x - F(1, 2)) ** 2 + y**2 - F(1, 4))), cosa="es 2")
f3 = -x**2 / 2 + 3 * x - F(5, 2)
ug((f3, -(x - 3) ** 2 / 2 + 2), cosa="es 3")
vero(set(solve(f3, x)) == {1, 5} and all(dist((i, f3.subs(x, i)), (3, F(3, 2))) == F(5, 2) - f3.subs(x, i) for i in range(-2, 8)), "es 3 fuoco")
vero(9 - 4 == 5 and dist((0, 3), (0, sqrt(5))) + dist((0, 3), (0, -sqrt(5))) == 6 and dist((2, 0), (0, sqrt(5))) == 3, "es 4")
vero(isclose(5**.5 / 3, 0.745, abs_tol=.001), "es 4 eccentricità")
vero(dist((0, 2), (0, -sqrt(5))) - dist((0, 2), (0, sqrt(5))) == 4, "es 5")
ug((3 - 7 / (x + 2), (3 * x - 1) / (x + 2)), cosa="es 6")
ug((x**2 + 4 * y**2 - 6 * x + 16 * y + 21, (x - 3) ** 2 + 4 * (y + 2) ** 2 - 4), (y**2 + 2 * y, (y + 1) ** 2 - 1), (x**2 - 9 * y**2 + 4 * x + 4, (x + 2 - 3 * y) * (x + 2 + 3 * y)), cosa="es 7")
# livello 2
ug(((x + 2) ** 2 + y**2 + (x - 2) ** 2 + y**2, 2 * (x**2 + y**2) + 8), cosa="es 8")
ug((expand((x**2 + (2 * x + q) ** 2 - 20)), 5 * x**2 + 4 * q * x + q**2 - 20), (discriminant(5 * x**2 + 4 * q * x + q**2 - 20, x), 400 - 4 * q**2), cosa="es 9")
vero(sist(x**2 + y**2 - 20, y - 2 * x - 10) == {(-4, 2)} and sist(x**2 + y**2 - 20, y - 2 * x + 10) == {(4, -2)}, "es 9 punti")
vero(set(solve((2 - r) ** 2 + (1 - r) ** 2 - r**2, r)) == {1, 5}, "es 10")
ug(((2 - t) ** 2 + (1 - t) ** 2 - t**2, t**2 - 6 * t + 5), cosa="es 10")
ug(((x - 2) ** 2 - 1, x**2 - 4 * x + 3), cosa="es 11")
vero(((x - 2) ** 2 - 1).subs(x, 0) == 3 == ((x - 2) ** 2 - 1).subs(x, 4), "es 11")
vero(simplify(dr((2, 4), 4, -1, -7) - 3 / sqrt(17)) == 0 and solve(x**2 - 4 * x + 7, x) == [] and isclose(3 / 17**.5, 0.73, abs_tol=.005), "es 12")
ug((x**2 - 4 * x + 7, (x - 2) ** 2 + 3), cosa="es 12")
vero(isclose(17.8 * (1 - .967), 0.59, abs_tol=.005) and isclose(17.8 * 1.967, 35.0, abs_tol=.05) and isclose(17.8 * (1 - .967**2) ** .5, 4.5, abs_tol=.05), "es 14 Halley")
vero(isclose(35.0 / 0.59, 59, abs_tol=1) and isclose(float(pi / 4), 0.785, abs_tol=.001), "es 14-15")
vero(500**2 - 340**2 == 134400 and 500 - 340 == 160 and 340 * 3 == 1020 > 1000, "es 16")
ug((x**2 + y**2 + 4 * x - 6 * y, (x + 2) ** 2 + (y - 3) ** 2 - 13), cosa="es 17")
# livello 3
ug((-p - (x0 * t / (2 * p) - x0**2 / (4 * p)), (x0**2 - 2 * t * x0 - 4 * p**2) / (4 * p)), (-4 * p**2 / (2 * p) ** 2, -1), cosa="es 18")
ug(((3 * x / 2) ** 2 + (3 * y) ** 2 - 9, 9 * (x**2 / 4 + y**2 - 1)), ((2 * x) ** 2 + (2 * y) ** 2 - 9, 4 * (x**2 + y**2 - F(9, 4))), cosa="es 19")
vero((6 / 2) ** 2 - 1 == 8, "es 20")
ug((discriminant(m * x**2 + q * x - k, x), q**2 + 4 * m * k), cosa="es 21")
ug((k / x + (-k / x**2) * (2 * x - x), 0), (F(1, 2) * (2 * x) * (2 * k / x), 2 * k), cosa="es 21 area")

# verifica
vero(dist((3, -1), (0, 3)) == 5 and dist((3, -1), (7, 1)) ** 2 == 20, "v1")
ug((x**2 + y**2 + 10 * x - 4 * y + 20, (x + 5) ** 2 + (y - 2) ** 2 - 9), cosa="v2")
vero(set(solve((2 - 4 * m) ** 2 - 10 * (1 + m**2), m)) == {3, F(-1, 3)} and sist(x**2 + y**2 - 10, y - 3 * x + 10) == {(3, -1)} and sist(x**2 + y**2 - 10, x + 3 * y - 10) == {(1, 3)}, "v3")
ug((x**2 + (y - 3) ** 2 - (y - 1) ** 2, x**2 - 4 * y + 8), cosa="v4")
g = x**2 - 6 * x + 5
ug((g, (x - 3) ** 2 - 4), cosa="v5")
vero(all(dist((i, g.subs(x, i)), (3, F(-15, 4))) == g.subs(x, i) + F(17, 4) for i in range(-1, 7)) and set(solve(g, x)) == {1, 5}, "v5")
ug((discriminant(x**2 - 4 * x + 1 - 2 * x - q, x) / 4, 8 + q), cosa="v6")
vero(solve(x**2 - 6 * x + 9, x) == [3] and 2 * 3 - 8 == -2 == 9 - 12 + 1, "v6")
vero(5**2 - 4**2 == 9, "v8")
ug((4 * x**2 + y**2 - 8 * x + 4 * y + 4, 4 * (x - 1) ** 2 + (y + 2) ** 2 - 4), cosa="v9")
vero(4 + 12 == 16 and sqrt(F(12, 4)) == sqrt(3), "v10")
ug((2 + 1 / (x + 1), (2 * x + 3) / (x + 1)), ((2 * x + 2) / (x + 1), 2), cosa="v11")
vero(sist(x**2 + y**2 - 10, x * y - 3) == {(1, 3), (3, 1), (-1, -3), (-3, -1)}, "v12")

print(f"Capitolo 9: {fatti} controlli superati.")
