#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 14. Si ferma con un errore se qualcosa nel testo è sbagliato."""
import sys
from itertools import combinations, permutations, product
from math import isclose
from pathlib import Path

from sympy import Matrix as M, Rational as F, acos, cbrt, cos, deg, expand, integrate, pi, rad, simplify, sin, solve, sqrt, symbols

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "strumenti"))
import figure  # le figure usano gli stessi numeri del testo

x, y, z, t, s, a, b, c, k, h, r, R = symbols("x y z t s a b c k h r R", real=True)
fatti = 0


def vero(cond, cosa):
    global fatti
    assert bool(cond), cosa
    fatti += 1


def V(*q):
    return M([F(v) if isinstance(v, int) else v for v in q])


def mod(v):
    return sqrt(v.dot(v))


def ug(*coppie, cosa):
    for p, q in coppie:
        d = (p - q) if not hasattr(p, "shape") else (p - q).applyfunc(simplify)
        assert (simplify(d) == 0) if not hasattr(p, "shape") else d.is_zero_matrix, (cosa, p, q)
    vero(True, cosa)


def gradi(c):
    return float(deg(acos(c)))


X = V(x, y, z)
piano = lambda n, d: V(*n).dot(X) - d          # n·P − d, si annulla sul piano n·P = d
su = lambda e, p: expand(e.subs(dict(zip((x, y, z), p)), simultaneous=True))

# --- 1 Vettori
vero(mod(V(3, 0) + V(0, 4)) == 5, "1.1")
ug((V(4, 3) - V(1, 2), V(3, 1)), (V(3, 4) / mod(V(3, 4)), V(F(3, 5), F(4, 5))), cosa="1.2")
ux, uy, uz, vx, vy, vz, wx, wy, wz = symbols("u_x u_y u_z v_x v_y v_z w_x w_y w_z", real=True)
u2, v2, u3, v3, w3 = M([ux, uy]), M([vx, vy]), M([ux, uy, uz]), M([vx, vy, vz]), M([wx, wy, wz])
ug((mod(t * v2) ** 2, t**2 * mod(v2) ** 2), cosa="1.2 |tv|")
ug((F(-3, 2) * V(6, -4), V(-9, 6)), cosa="1.3 paralleli")
vero(6 * 6 - (-4) * (-9) == 0, "1.3 prodotto in croce")
O, A, B, C = (M(symbols(f"{n}1:4")) for n in "oabc")
ug((A + F(1, 2) * (B - A), F(1, 2) * (A + B)), (A + F(2, 3) * ((B + C) / 2 - A), (A + B + C) / 3), (A + t * (B - A), (1 - t) * A + t * B), cosa="1.3 punto medio, baricentro")
vero(solve([3 * a + b - 5, a + 2 * b - 5], [a, b]) == {a: 1, b: 2} and 3 * 2 - 1 * 1 == 5, "1.3 combinazione")
u, v = V(4, 2), V(1, 3)
ug((mod(v2 - u2) ** 2, mod(u2) ** 2 + mod(v2) ** 2 - 2 * (ux * vx + uy * vy)), cosa="1.4 sviluppo")
vero(u.dot(v) == 10 and mod(u) == sqrt(20) and mod(v) == sqrt(10) and simplify(u.dot(v) / mod(u) / mod(v) - 1 / sqrt(2)) == 0, "1.4 esempio")
vero(v - u == V(-3, 1) and mod(v - u) == sqrt(10) and simplify(sqrt(20) - sqrt(2) * sqrt(10)) == 0, "1.4 controllo")
ug((t * u2.dot(u2), u2.dot(t * u2)), (mod(u3 + v3) ** 2, mod(u3) ** 2 + 2 * u3.dot(v3) + mod(v3) ** 2), (u3.dot(v3 + w3), u3.dot(v3) + u3.dot(w3)), cosa="1.4 regole")
T = u.dot(v) / u.dot(u)
vero(M([a, b]).dot(M([-b, a])) == 0 and T == F(1, 2) and T * u == V(2, 1) and v - T * u == V(-1, 2) and (v - T * u).dot(u) == 0, "1.5")
vero(10 * 5 * cos(rad(60)) == 25 and simplify(M([1, a]).dot(M([1, b])) - (1 + a * b)) == 0, "1.5 lavoro, rette")

# --- 2 Lo spazio
P = V(2, 6, 3)
vero(mod(P) == 7 and P[0] ** 2 + P[1] ** 2 == 40 and 40 + 9 == 49, "2.4 diagonale")
vero(round(float(deg(acos(sqrt(40) / 7))), 1) == 25.4, "2.3 angolo della diagonale con la base")
# diedro di 90°: con semirette oblique l'angolo prende ogni valore tra 0° e 180°
al, be = symbols("alpha beta")
ug((V(cos(al), sin(al), 0).dot(M([cos(be), 0, sin(be)])), cos(al) * cos(be)), cosa="2.3 diedro")
d1, d2 = V(1, 1, 1), V(0, 1, 1) - V(1, 0, 0)
vero(d2 == V(-1, 1, 1) and d1.dot(d2) / (mod(d1) * mod(d2)) == F(1, 3) and round(gradi(F(1, 3)), 1) == 70.5, "2.4 cubo")
n3 = u3.cross(v3)
ug((n3, M([uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx])), cosa="2.5 formula")
ug((n3.dot(u3), 0 * x), (n3.dot(v3), 0 * x), (n3.dot(n3), mod(u3) ** 2 * mod(v3) ** 2 - u3.dot(v3) ** 2), (v3.cross(u3)[0], -n3[0]), cosa="2.5 perpendicolare, Lagrange")
nx, ny, nz = symbols("n_x n_y n_z")
e1, e2 = u3.dot(M([nx, ny, nz])), v3.dot(M([nx, ny, nz]))
ug((expand(vy * e1 - uy * e2), expand((ux * vy - uy * vx) * nx - (uy * vz - uz * vy) * nz)), (expand(ux * e2 - vx * e1), expand((ux * vy - uy * vx) * ny - (uz * vx - ux * vz) * nz)), cosa="2.5 riduzione")
A, B, C = V(6, 0, 0), V(0, 4, 0), V(0, 0, 2)
N = (B - A).cross(C - A)
vero(B - A == V(-6, 4, 0) and C - A == V(-6, 0, 2) and N == V(8, 12, 24) and mod(N) == 28 and mod(V(2, 3, 6)) == 7, "2.5 esempio, area 14")
i, j, kk = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)
vero(i.cross(j) == kk and i.cross(i).cross(j) == V(0, 0, 0) and i.cross(i.cross(j)) == -j, "2.5 versori")

# --- 3 Equazioni
alfa = piano((2, -1, 2), 3)
ug((V(2, -1, 2).dot(X - V(1, 1, 1)), alfa), (2 * (x - 6) + 3 * y + 6 * z, piano((2, 3, 6), 12)), cosa="3.1")
vero(all(su(piano((2, 3, 6), 12), p) == 0 for p in (A, B, C)), "3.1 tre punti")
A0, dv = V(3, 1, 1), V(-1, 2, 1)
rt = A0 + t * dv
vero(rt.subs(t, 1) == V(2, 3, 2) and rt.subs(t, 2) == V(1, 5, 3), "3.2 punti della retta")
sol = solve([x + y + z - 6, x - y + z - 2], [x, y])
vero(sol == {x: 4 - z, y: 2} and V(1, 1, 1).cross(V(1, -1, 1)) == V(2, 0, -2) == -2 * V(-1, 0, 1), "3.2 due piani")
vero(expand(su(alfa, rt) + 3) == 7 - 2 * t and solve(su(alfa, rt), t) == [2] and V(2, -1, 2).dot(dv) == -2, "3.3 retta e piano")
B0, dw = V(0, 3, 3), V(1, 0, 1)
vero(solve([3 - t - s, 1 + 2 * t - 3], [t, s]) == {t: 1, s: 2} and 1 + 1 == 2 and 3 + 2 == 5 and solve(list(rt - B0 - s * dw), [t, s]) == [], "3.3 sghembe")
tre = [x + y + z - 6, x - y + z - 2]
vero(solve(tre + [z - 1], [x, y, z]) == {x: 3, y: 2, z: 1} and solve(tre + [x + z - 4], [x, y, z]) == {x: 4 - z, y: 2} and solve(tre + [x + z - 5], [x, y, z]) == [], "3.3 tre piani")
n = V(2, -1, 2)
P = V(4, -3, 5)
vero(mod(n) == 3 and su(alfa, P) == 18 and P - V(1, 1, 1) == V(3, -4, 4) and n.dot(P - V(1, 1, 1)) == 18 and P - 2 * n == V(0, -1, 1) and su(alfa, P - 2 * n) == 0, "3.4 punto e piano")
P = V(3, 4, 1)
AP = P - A0
vero(AP == V(0, 3, 0) and AP.cross(dv) == V(3, 0, 3) and simplify(mod(AP.cross(dv)) / mod(dv) - sqrt(3)) == 0, "3.4 punto e retta")
vero(AP.dot(dv) / dv.dot(dv) == 1 and rt.subs(t, 1) - P == V(-1, -1, 1) and mod(rt.subs(t, 1) - P) == sqrt(3), "3.4 controllo")
nn = dv.cross(dw)
vero(nn == V(2, 2, -2) and B0 - A0 == V(-3, 2, 2) and (B0 - A0).dot(nn) == -6 and simplify(6 / mod(nn) - sqrt(3)) == 0, "3.4 sghembe")
q = ((rt - B0 - s * dw).dot(rt - B0 - s * dw))
m = solve([q.diff(t), q.diff(s)], [t, s])
vero(simplify(q.subs(m) - 3) == 0, "3.4 sghembe, minimo")
ug(((x - 1) ** 2 + (y + 2) ** 2 + z**2 - 25, x**2 + y**2 + z**2 - 2 * x + 4 * y - 20), cosa="3.5 completamento")
vero(abs(n.dot(V(1, -2, 0)) - 13) / mod(n) == 3 and 25 - 9 == 16 and mod(V(1, 2, 2)) == 3 and V(1, 2, 2).dot(V(1, 2, 2)) == 9, "3.5 piano e sfera")

# --- 4 Solidi
vero(2 * 6 * 3 == 36, "4.1")
ug((integrate(b * y**2 / h**2, (y, 0, h)), b * h / 3), (integrate(y**2, (y, 0, h)), h**3 / 3), (b / h**2 * h**3 / 3, b * h / 3), cosa="4.2")
g = [(p, q, w) for p, q, w in product(range(12), repeat=3) if len({p, q, w}) == 3]
vero(len({sum(1 for v_ in g if max(v_) == v_[e]) for e in range(3)}) == 1, "4.2 tre piramidi uguali")
vero(230**2 * 147 == 3 * 2592100, "4.2 Cheope")
vero(pi * 9 * 4 == 36 * pi and pi * 16 * 3 == 48 * pi, "4.3")
ug((pi * R**2 - pi * (R**2 - y**2), pi * y**2), (pi * R**3 - pi * R**3 / 3, F(2, 3) * pi * R**3), (integrate(pi * (R**2 - y**2), (y, -R, R)), F(4, 3) * pi * R**3), (3 * F(4, 3) * pi * R**3 / R, 4 * pi * R**2), (2 * pi * R * 2 * R, 4 * pi * R**2), cosa="4.4-4.5 sfera")
vero(F(4, 3) * 27 == 36 and round(float(36 * pi), 1) == 113.1 and sqrt(9 + 16) == 5 and F(3, 5) * 360 == 216, "4.4-4.5 numeri")
for p, q, facce, lati in ((3, 3, 4, 3), (3, 4, 8, 3), (3, 5, 20, 3), (4, 3, 6, 4), (5, 3, 12, 5)):
    f = symbols("f")
    vero(solve(F(p) * f / q - F(p) * f / 2 + f - 2, f) == [facce] and q * (180 - F(360, p)) < 360, f"4.6 {p},{q}")
vero([(p, q) for p in range(3, 40) for q in range(3, 40) if q * (180 - F(360, p)) < 360] == [(3, 3), (3, 4), (3, 5), (4, 3), (5, 3)], "4.6 solo cinque")
vero([360 - q * (180 - 360 // p) for p, q in ((3, 3), (3, 4), (3, 5), (4, 3), (5, 3))] == [180, 120, 60, 90, 36], "4.6 angoli vuoti")
vero(F(5, 3) - F(5, 2) + 1 == F(1, 6), "4.6 dodecaedro")
conti = {"tetraedro": (4, 6, 4), "cubo": (8, 12, 6), "ottaedro": (6, 12, 8), "dodecaedro": (20, 30, 12), "icosaedro": (12, 30, 20)}
for nome, W in figure._solidi():
    G = figure.facce_convesse(W)
    E = {frozenset(e) for f in G for e in zip(f, f[1:] + f[:1])}
    lung = [figure.mod(figure.meno(W[p], W[q])) for p, q in map(tuple, E)]
    vero((len(W), len(E), len(G)) == conti[nome] and max(lung) - min(lung) < 1e-9 and len(W) - len(E) + len(G) == 2, f"4.6 {nome}")
fi = (1 + sqrt(5)) / 2
ico = [V(*p) for e1 in (1, -1) for e2 in (1, -1) for p in ((0, e1, e2 * fi), (e1, e2 * fi, 0), (e2 * fi, 0, e1))]
vero(all(sum(1 for q in ico if isclose(float(mod(p - q)), 2, abs_tol=1e-9)) == 5 for p in ico), "4.6 icosaedro: ogni vertice ha cinque vicini a distanza 2")
ug((h * r / (R - r) + h, h * R / (R - r)), (pi / 3 * (R**2 * h * R / (R - r) - r**2 * h * r / (R - r)), pi * h / 3 * (R**2 + R * r + r**2)), cosa="4.7 tronco")
vero(24 * (225 + 150 + 100) == 3 * 3800 and round(float(3800 * pi)) == 11938 and round(float(cbrt(2)), 2) == 1.26, "4.7 secchio")
vero(A.cross(B) == V(0, 0, 24) and A.cross(B).dot(C) == 48 and F(48, 6) == 8 == F(12 * 2, 3), "4.8 tetraedro")
vero(F(12, 7) * 14 / 3 == 8, "4.8 controllo incrociato")

# --- Errori tipici
vero(V(2, 3).dot(V(4, 1)) == 11 and mod(V(3, 0) + V(0, 4)) != 7, "errori: prodotto scalare")
vero(F(1, 3) * 36 * 4 == 48 and sqrt(16 + 9) == 5 and F(1, 3) * 36 * 5 == 60, "errori: altezza e apotema")
vero(V(3, 5) - V(1, 1) == V(2, 4) and V(1, 1) + V(2, 4) == V(3, 5), "errori: arrivo meno partenza")

# --- Esercizi
A, B = V(-1, 2), V(5, -6)
AB = B - A
vero(AB == V(6, -8) and mod(AB) == 10 and AB / 10 == V(F(3, 5), F(-4, 5)) and -AB / 2 == V(-3, 4) and A + AB / 4 == V(F(1, 2), 0), "es 1")
vero(solve([2 * a - b - 1, a + 2 * b - 8], [a, b]) == {a: 2, b: 3} and 2 * 2 - 1 * (-1) == 5, "es 2")
vero(expand(M([2, k, -1]).dot(M([k, 3, 5]))) == 5 * k - 5 and solve([k + 10, 3 + 5 * k], k) == [], "es 3")
f, sp = V(2, 11), V(3, 4)
vero(f.dot(sp) == 50 and f.dot(sp) / sp.dot(sp) == 2 and 2 * sp == V(6, 8) and f - 2 * sp == V(-4, 3) and V(-4, 3).dot(sp) == 0, "es 4")
P, Q, S = V(1, 0, 2), V(3, 1, 2), V(1, 2, 3)
nn = (Q - P).cross(S - P)
vero(Q - P == V(2, 1, 0) and S - P == V(0, 2, 1) and nn == V(1, -2, 4) and all(nn.dot(p) == 9 for p in (P, Q, S)) and mod(nn) == sqrt(21), "es 5")
rr = V(1, 0, 2) + t * V(1, 2, 1)
vero(V(2, 2, 3) - V(1, 0, 2) == V(1, 2, 1) and expand(rr.dot(V(1, 1, -1))) == 2 * t - 1 and rr.subs(t, 2) == V(3, 4, 4) and 3 + 4 - 4 == 3, "es 6")
ug(((x - 2) ** 2 + y**2 + (z + 1) ** 2 - 9, x**2 + y**2 + z**2 - 4 * x + 2 * z - 4), cosa="es 7")
n = V(2, -2, 1)
vero(abs(n.dot(V(2, 0, -1)) - 12) / mod(n) == 3 and V(2, 0, -1) + n == V(4, -2, 0) and n.dot(V(4, -2, 0)) == 12, "es 7 tangente")
A, B, C, D = (M(symbols(f"{n_}1:4")) for n_ in "abcd")
ug(((B + C) / 2 - (A + B) / 2, (C - A) / 2), ((C + D) / 2 - (D + A) / 2, (C - A) / 2), cosa="es 8")
ug((mod(u3 + v3) ** 2 - mod(u3 - v3) ** 2, 4 * u3.dot(v3)), cosa="es 9")
vero(sqrt(64 + 36) == 10 and sqrt(100 + 24**2) == 26, "es 11")
H4 = [V(1, 1, 1), V(1, -1, -1), V(-1, 1, -1), V(-1, -1, 1)]
vero(all(p.dot(q) / 3 == F(-1, 3) for p, q in combinations(H4, 2)) and round(gradi(F(-1, 3)), 1) == 109.5, "es 12")
vero(expand((x + 2 * y - z) + (2 * x - y + z)) == 3 * x + y and solve([x + 2 * y - z - 1, 2 * x - y + z - 3, 3 * x + y - 5], [x, y, z]) == [] and 1 + 3 == 4, "es 13")
ret = solve([x + 2 * y - z - 1, 2 * x - y + z - 3], [y, z])
vero(ret == {y: 4 - 3 * x, z: 7 - 5 * x}, "es 13 retta")
vero(3 * 4 * 10 * sin(rad(30)) == 60, "es 14")
vero(F(1, 2) ** 3 == F(1, 8) and round(float(cbrt(F(1, 2))), 2) == 0.79, "es 15")
vero(2 * pi * 5 == pi * 10 and simplify(sqrt(100 - 25) - 5 * sqrt(3)) == 0 and simplify(pi / 3 * 25 * 5 * sqrt(3) - 125 * sqrt(3) * pi / 3) == 0 and round(float(125 * sqrt(3) * pi / 3)) == 227, "es 16")
fac, lati = 12 + 20, 12 * 5 + 20 * 6
vero(lati == 180 and lati // 2 == 90 and lati // 3 == 60 and 60 - 90 + fac == 2 and 108 + 120 + 120 == 348, "es 17")
Rq = sqrt(6 / (4 * pi))
vero(simplify(F(4, 3) * pi * Rq**3 - sqrt(6 / pi)) == 0 and round(float(sqrt(6 / pi)), 2) == 1.38 and round(float(Rq), 2) == 0.69, "es 18")
vero(1 - 4 * F(1, 6) == F(1, 3), "es 19")
p0, p1, p2, p3 = V(0, 0, 0), V(1, 1, 0), V(1, 0, 1), V(0, 1, 1)
vero(abs(p1.cross(p2).dot(p3)) == 2 and all(mod(p - q) == sqrt(2) for p, q in combinations((p0, p1, p2, p3), 2)), "es 19 prodotto misto")
ug((integrate(pi * (R**2 - y**2), (y, R - h, R)), pi * h**2 * (3 * R - h) / 3), (pi * R**2 * h - pi / 3 * (R**3 - (R - h) ** 3), pi * h**2 * (3 * R - h) / 3), cosa="es 20")
vero(100 * 5 * 3 - (1000 - 125) == 625 and F(625, 2000) == F(5, 16) and round(float(625 * pi / 3)) == 654 and 5 / 16 == 0.3125, "es 20 numeri")
vero(V(1, 1, 0).cross(V(0, 1, 1)) == V(1, -1, 1) and V(1, 0, 0).dot(V(1, -1, 1)) == 1 and mod(V(1, -1, 1)) == sqrt(3), "es 21")

# --- Verifica
A, B = V(2, -1, 3), V(4, 1, 4)
vero(B - A == V(2, 2, 1) and mod(B - A) == 3 and B + (B - A) == V(6, 3, 5), "v 1")
u, v = V(2, 1, 1), V(1, -1, 2)
vero(u.dot(v) == 3 and u.dot(u) == v.dot(v) == 6 and acos(F(1, 2)) == pi / 3, "v 2")
u, v = V(1, 1, 1), V(1, 5, 3)
vero(u.dot(v) == 9 and u.dot(v) / u.dot(u) == 3 and v - 3 * u == V(-2, 2, 0) and (v - 3 * u).dot(u) == 0, "v 4")
vero(V(2, 3, -1).dot(V(1, -2, 3)) == -7 and V(2, 3, -1).dot(V(0, 0, 7)) == -7, "v 5")
ra, sa = V(1, 2, 3) + t * V(1, -1, 2), V(3, 2, 4) + s * V(1, 1, -1)
vero(solve(list(ra - sa), [t, s]) == {t: 1, s: -1} and ra.subs(t, 1) == sa.subs(s, -1) == V(2, 1, 5), "v 6")
ug((x**2 + (y - 1) ** 2 + (z - 2) ** 2 - 13, x**2 + y**2 + z**2 - 2 * y - 4 * z - 8), cosa="v 7")
vero(abs(V(2, 2, -1).dot(V(0, 1, 2)) - 9) / 3 == 3 and sqrt(13 - 9) == 2, "v 7 sezione")
vero(F(1, 3) * 100 * 12 == 400 and sqrt(144 + 25) == 13 and F(1, 2) * 40 * 13 == 260, "v 9")
vero(F(4, 3) * 27 == 36 and 36 / F(36) == 1, "v 10")
vero(F(3, 4) - F(3, 2) + 1 == F(1, 4) and 2 / F(1, 4) == 8, "v 11")
vero(2 * 5**3 == 250 and 40 * 25 == 1000, "v 12")
print(f"Capitolo 14: {fatti} gruppi di risultati controllati, tutti corretti.")
