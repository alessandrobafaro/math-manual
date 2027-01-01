#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 7. Si ferma con un errore se qualcosa nel testo è sbagliato.

I teoremi si provano con SymPy quando l'identità è algebrica, altrimenti su molte figure prese a caso
(punti come numeri complessi). Le prove numeriche non sostituiscono le dimostrazioni: scoprono gli errori di enunciato.
"""
import random
import sys
from cmath import exp, phase
from math import acos, atan2, cos, degrees, isclose, pi, radians, sin, sqrt
from pathlib import Path

from sympy import Rational as F, Symbol, expand, simplify, solve, sqrt as rq, symbols

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "strumenti"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figure import cerchi, circocentro, cis, incentro, inter, medio, piede, ribalta, su, _secante  # noqa: E402

fatti = 0
random.seed(7)


def vero(cond, cosa):
    global fatti
    assert cond, cosa
    fatti += 1


def eq(a, b, e=1e-7):
    return abs(a - b) < e


def ang(a, v, b):
    """Angolo avb in gradi, tra 0 e 180."""
    w = (a - v).conjugate() * (b - v)
    return abs(degrees(atan2(w.imag, w.real)))


def area(*p):
    return abs(sum((p[k - 1].conjugate() * p[k]).imag for k in range(len(p)))) / 2


def caso():
    return complex(random.uniform(-5, 5), random.uniform(-5, 5))


def triangolo():
    while True:
        t = caso(), caso(), caso()
        if area(*t) > 2:
            return t


def rettangolo():
    C, u = caso(), cis(1, random.uniform(0, 360))
    return C + random.uniform(1, 5) * u, C + random.uniform(1, 5) * 1j * u, C


def molte(f, cosa, n=200):
    vero(all(f() for _ in range(n)), cosa)


# ---------- 1. Triangoli ----------
def _t1():
    A, B, C = triangolo()
    a, b, c = abs(B - C), abs(A - C), abs(A - B)
    al, be, ga = ang(B, A, C), ang(A, B, C), ang(A, C, B)
    return eq(al + be + ga, 180) and (a > b) == (al > be) and a < b + c and a > abs(b - c) and 180 - ga > max(al, be) and eq(180 - ga, al + be)


molte(_t1, "1.6, 2.2: somma degli angoli, lato e angolo maggiore, disuguaglianza triangolare, angolo esterno")


def _asse():
    A, B = caso(), caso()
    M = medio(A, B)
    P = M + 1j * (B - A) * random.uniform(-2, 2)
    Q = P + 0.3 * (B - A)
    return eq(abs(P - A), abs(P - B)) and not eq(abs(Q - A), abs(Q - B))


molte(_asse, "1.5 asse")


def _bis():
    O, w, g = caso(), random.uniform(0, 360), random.uniform(20, 160)
    P = O + cis(3, w + g / 2)
    Q = O + cis(3, w + g / 3)
    d = lambda p, h: abs(p - piede(p, O, O + cis(1, h)))
    return eq(d(P, w), d(P, w + g)) and not eq(d(Q, w), d(Q, w + g), 1e-3)


molte(_bis, "1.5 bisettrice")


def _lla(ab, bc, g):
    """Quanti triangoli hanno AB = ab, BC = bc e angolo g in A (C sulla semiretta, non in A)."""
    d = bc**2 - (ab * sin(radians(g))) ** 2
    return 0 if d < 0 else sum(x > 1e-9 for x in {ab * cos(radians(g)) + s * sqrt(d) for s in (1, -1)})


vero(_lla(7, 5, 35) == 2 and _lla(7, 5, 40) == 2 and _lla(7, 8, 40) == 1, "1.3 ed es 9: due lati e un angolo non compreso")
vero((8 - 5, 8 + 5) == (3, 13) and 3 + 4 < 8, "1.6 numeri")
A, B, C = 1.5 + 3.5j, 0j, 5 + 0j
D = 2 * medio(A, C) - B
vero(eq(ang(A, C, D), ang(B, A, C)) and eq(abs(C - D), abs(A - B)), "1.6 costruzione dell'angolo esterno")

# ---------- 2. Parallele, costruzioni ----------
vero((3 * 180, 360 // 5, 180 - 72, 3 * 108, 360 - 324) == (540, 72, 108, 324, 36), "2.2 pentagono")
vero(all(180 * k - 180 * (k - 2) == 360 for k in range(3, 30)), "2.2 esterni")
A, B, r = 0j, 4 + 0j, 2.7
P, Q = cerchi(A, r, B, r)
vero(eq(inter(P, Q, A, B), 2) and eq(ang(P, 2 + 0j, B), 90), "2.4 asse")
A, B = cis(2.7, 0), cis(2.7, 54)
vero(eq(degrees(phase(max(cerchi(A, 2.2, B, 2.2), key=abs))), 27), "2.4 bisettrice")
P, A, B = 1.1 + 2.1j, 0j, 3 + 0j
vero(any(eq(z, P + B) for z in cerchi(P, 3, B, abs(P))), "2.4 parallela")


# ---------- 3. Quadrilateri ----------
def _par():
    A, B, D = triangolo()
    C = B + D - A
    return eq(medio(A, C), medio(B, D)) and eq(ang(B, A, D), ang(B, C, D)) and eq(ang(B, A, D) + ang(A, B, C), 180) and eq(ang(B, A, C), ang(D, C, A))


molte(_par, "3.1")


def _med():
    A, B, C = rettangolo()
    T = triangolo()
    M, N = medio(T[0], T[1]), medio(T[0], T[2])
    return eq(abs(C - medio(A, B)), abs(A - B) / 2) and eq(N - M, (T[2] - T[1]) / 2)


molte(_med, "3.2 mediana all'ipotenusa, 3.4 segmento dei punti medi")
A, B, C, D = 0j, 8 + 0j, 6 + 3.2j, 2 + 3.2j
vero(eq(ang(B, A, D), ang(A, B, C)) and eq(abs(C - A), abs(D - B)) and (16 - 10) / 2 == 3 and sqrt(25 - 9) == 4, "3.3")

# ---------- 4. Aree, Pitagora, Euclide, Erone ----------
a, b, c, x, l, m, n, p, d, r_ = symbols("a b c x l m n p d r", positive=True)
vero(2 * 18 / 9 == 4 and 6 * 6 / 2 == 18, "4.1 altezza")
vero(expand((a + b) ** 2 - 4 * a * b / 2 - (a**2 + b**2)) == 0, "4.2")
vero(rq(25 + 144) == 13 and rq(289 - 64) == 15 and 9 + 16 == 25, "4.2 numeri")
vero(expand(b**2 - x**2 + (a - x) ** 2 - (a**2 + b**2 - 2 * a * x)) == 0 and expand(b**2 - x**2 + (a + x) ** 2 - (a**2 + b**2 + 2 * a * x)) == 0, "4.3")
vero(expand((2 * m * n) ** 2 + (m**2 - n**2) ** 2 - (m**2 + n**2) ** 2) == 0, "4.3 terne")
vero([(2 * u * v, u * u - v * v, u * u + v * v) for u, v in ((2, 1), (3, 2), (4, 1), (4, 3))] == [(4, 3, 5), (12, 5, 13), (8, 15, 17), (24, 7, 25)], "4.3 tabella")


def _tipo():
    A, B, C = triangolo()
    k = abs(A - B) ** 2 - abs(A - C) ** 2 - abs(B - C) ** 2
    return (k > 0) == (ang(A, C, B) > 90)


molte(_tipo, "4.3 acuto o ottuso")
vero(simplify(rq(l**2 - l**2 / 4) - l * rq(3) / 2) == 0 and simplify(l * (l * rq(3) / 2) / 2 - l**2 * rq(3) / 4) == 0, "4.4")
vero(4 * rq(3) / 2 == 2 * rq(3) and round(2 * sqrt(3), 2) == 3.46 and 4 / 2 == 2, "4.4 scala")


def _euc():
    A, B, C = rettangolo()
    H = piede(C, A, B)
    ok = eq(abs(A - C) ** 2, abs(A - B) * abs(A - H)) and eq(abs(C - H) ** 2, abs(A - H) * abs(H - B))
    s = 1 if ((C - A).conjugate() * (B - A)).imag < 0 else -1          # quadrati costruiti verso l'esterno
    E, G = A + s * 1j * (C - A), A - s * 1j * (B - A)
    return ok and eq(area(E, A, B), abs(A - C) ** 2 / 2) and eq(area(C, A, G), abs(A - B) * abs(A - H) / 2) and eq(abs(E - B), abs(C - G))


molte(_euc, "4.5: teoremi di Euclide e triangoli della dimostrazione")
vero(F(36, 10) + F(64, 10) == 10 and F(36, 10) * F(64, 10) == F(2304, 100) == F(48, 10) ** 2 and 6 * 8 == 10 * F(48, 10), "4.5 numeri")
X = (a**2 + b**2 - c**2) / (2 * a)
vero(simplify(b + X - (a + b + c) * (a + b - c) / (2 * a)) == 0 and simplify(b - X - (c + a - b) * (c - a + b) / (2 * a)) == 0, "4.6 fattori")
P_ = (a + b + c) / 2
vero(simplify(a**2 * (b**2 - X**2) / 4 - P_ * (P_ - a) * (P_ - b) * (P_ - c)) == 0, "4.6 Erone")


def erone(a, b, c):
    s = F(a + b + c, 2)
    return rq(s * (s - a) * (s - b) * (s - c))


vero(erone(13, 14, 15) == 84 and 21 * 8 * 7 * 6 == 7056 and F(196 + 169 - 225, 28) == 5 and rq(169 - 25) == 12 and 14 * 12 / 2 == 84, "4.6 numeri")
vero(F(15, 2) * F(9, 2) * F(7, 2) * F(-1, 2) < 0, "4.6: 3, 4, 8 non si chiude")


# ---------- 5. Similitudine ----------
def _tal():
    A, B, C = triangolo()
    k = random.uniform(0.1, 0.9)
    D, E = A + k * (B - A), A + k * (C - A)
    K = su(B, C, abs(B - C) * abs(A - B) / (abs(A - B) + abs(A - C)))
    M, N, G = medio(A, C), medio(A, B), inter(B, medio(A, C), C, medio(A, B))
    return (eq(area(D, B, E), area(D, C, E)) and eq(abs(D - E) / abs(B - C), k) and eq(area(A, D, E), k * k * area(A, B, C))
            and eq(ang(B, A, K), ang(K, A, C), 1e-5) and eq(G, (A + B + C) / 3) and eq(abs(B - G), 2 * abs(G - M)))


molte(_tal, "5.1, 5.4, 5.5: Talete, aree, bisettrice, baricentro")
k = Symbol("k", positive=True)
vero(simplify(k / (k + 1) - 1 + 1 / (k + 1)) == 0 and 10 * F(3, 5) == 6, "5.1")
vero(F(3, 2) * 8 / 2 == 6, "5.2 lampione")
vero(1 + 3 + 5 == 9 and 45 * F(4, 9) == 20 and 45 - 20 == 25, "5.4")
vero((F(6, 15) * 10, F(9, 15) * 10) == (4, 6) and F(4, 6) == F(6, 9), "5.5 numeri")
B, C, A = 0j, 10 + 0j, 2.75 + sqrt(36 - 2.75**2) * 1j
vero(eq(abs(A - B), 6) and eq(abs(A - C), 9) and eq(ang(B, A, 4 + 0j), ang(4 + 0j, A, C)), "5.5 figura")


# ---------- 6. Circonferenza ----------
def _cerchio():
    g = sorted(random.uniform(0, 360) for _ in range(4))
    if min((g[k] - g[k - 1]) % 360 for k in range(4)) < 8:
        return True
    A, B, C, D = (cis(1, w) for w in g)
    al = (g[1] - g[0])                       # arco AB senza C e D
    t = ang(A + 1j * A, A, B)                # semitangente verso l'arco AB
    return (eq(ang(A, C, B), al / 2) and eq(ang(A, D, B), al / 2) and eq(t, al / 2) and eq(ang(A, B, C) + ang(A, D, C), 180)
            and eq(abs(A - B) ** 2 / 4 + abs(medio(A, B)) ** 2, 1))


molte(_cerchio, "6.1, 6.3, 6.4: corda, angolo alla circonferenza, corda e tangente, quadrilatero inscritto", 400)


def _pot():
    P, r = cis(random.uniform(0.2, 6), random.uniform(0, 360)), 2
    if eq(abs(P), r, 0.1):
        return True
    w = degrees(phase(-P)) + random.uniform(-15, 15)
    if abs(piede(0j, P, P + cis(1, w))) > r * 0.99:
        return True
    A, B = _secante(P, w, r)
    return eq(abs(P - A) * abs(P - B), abs(abs(P) ** 2 - r * r))


molte(_pot, "6.5 potenza di un punto", 400)


def _circoscritto():
    t = sorted(random.uniform(0, 360) for _ in range(4))
    d = [((t[(j + 1) % 4] - t[j]) % 360) / 2 for j in range(4)]
    if max(d) > 80 or min(d) < 5:
        return True
    V = [cis(1 / cos(radians(d[j])), t[j] + d[j]) for j in range(4)]
    L = [abs(V[j] - V[j - 1]) for j in range(4)]
    return eq(L[0] + L[2], L[1] + L[3])


molte(_circoscritto, "6.4 circoscritto", 2000)


def _notevoli():
    A, B, C = triangolo()
    a, b, c, S = abs(B - C), abs(A - C), abs(A - B), area(A, B, C)
    O, I, G = circocentro(A, B, C), incentro(A, B, C), (A + B + C) / 3
    H = inter(A, piede(A, B, C), B, piede(B, A, C)) if not eq(A, piede(A, B, C), 1e-3) and not eq(B, piede(B, A, C), 1e-3) else 3 * G - 2 * O
    K = B + C - A, A + C - B, A + B - C
    di = [abs(I - piede(I, u, v)) for u, v in ((A, B), (B, C), (C, A))]
    return (eq(abs(O - A), abs(O - C)) and eq(di[0], di[1]) and eq(di[1], di[2]) and eq(di[0], 2 * S / (a + b + c), 1e-6) and eq(a * b * c, 4 * abs(O - A) * S, 1e-5)
            and eq(circocentro(*K), H, 1e-5) and eq(H - G, 2 * (G - O), 1e-5))


molte(_notevoli, "6.6 e 7.2: punti notevoli, raggi, retta di Eulero")
vero(2 * rq(169 - 25) == 24 and F(24, 4) == 6 and F(84, 21) == 4 and F(13 * 14 * 15, 4 * 84) == F(65, 8) and 13 * 14 * 15 == 2730 and 4 * 84 == 336, "6.1, 6.5, 6.6 numeri")
vero(simplify(expand((d - r_) * (d + r_)) - d**2 + r_**2) == 0, "6.5 secante per il centro")
s_ = Symbol("s", positive=True)
mm = rq(1 - s_**2 / 4)
vero(simplify(s_**2 / 4 + (1 - mm) ** 2 - (2 - rq(4 - s_**2))) == 0, "6.7 raddoppio")
s, N, righe = 1.0, 6, []
while N <= 96:
    ins = N * s / 2
    righe.append((N, f"{ins:.4f}", f"{ins / sqrt(1 - s * s / 4):.4f}"))
    assert ins < pi < ins / sqrt(1 - s * s / 4)
    s, N = sqrt(2 - sqrt(4 - s * s)), 2 * N
vero(righe == [(6, "3.0000", "3.4641"), (12, "3.1058", "3.2154"), (24, "3.1326", "3.1597"), (48, "3.1394", "3.1461"), (96, "3.1410", "3.1427")], "6.7 tabella")
vero(round(4 * pi - 8, 2) == 4.57 and 360 / 90 == 4 and isclose(2 * pi * 4 / 4, 2 * pi) and isclose(2 * pi * 4 / 2, 4 * pi), "6.7 settore")
for nn, la, ap, ar in ((3, rq(3), F(1, 2), 3 * rq(3) / 4), (4, rq(2), rq(2) / 2, 2), (6, 1, rq(3) / 2, 3 * rq(3) / 2)):
    assert isclose(2 * sin(pi / nn), la) and isclose(cos(pi / nn), ap) and isclose(nn * sin(2 * pi / nn) / 2, ar) and isclose(nn * la * ap / 2, ar)
vero(True, "6.8 tabella")


# ---------- 7. Movimenti ----------
def _rif():
    P = caso()
    a1, a2, g = random.uniform(-3, 3), random.uniform(-3, 3), random.uniform(5, 85)
    T = ribalta(ribalta(P, a1 + 0j, a1 + 1j), a2 + 0j, a2 + 1j)
    R = ribalta(ribalta(P, 0j, 1 + 0j), 0j, cis(1, g))
    return eq(T - P, 2 * (a2 - a1)) and eq(R, P * cis(1, 2 * g))


molte(_rif, "7.1 due simmetrie")


def _tre():
    """Il metodo del teorema: al massimo tre simmetrie ricostruiscono un'isometria qualsiasi."""
    w, v, rovescia = cis(1, random.uniform(0, 360)), caso(), random.random() < 0.5
    f = lambda z: w * (z.conjugate() if rovescia else z) + v
    T, U = list(triangolo()), None
    Z = caso()
    T.append(Z)
    U = [f(z) for z in T]
    mosse = 0
    for j in range(3):
        if not eq(T[j], U[j]):
            M, e = medio(T[j], U[j]), 1j * (U[j] - T[j])
            T = [ribalta(z, M, M + e) for z in T]
            mosse += 1
    return mosse <= 3 and all(eq(u, z, 1e-6) for u, z in zip(T, U))


molte(_tre, "7.1 tre simmetrie")
vero(eq(abs(3j - (15 - 5j)), 17) and eq(inter(3j, 15 - 5j, 0j, 1 + 0j), 5.625) and min(sqrt(9 + t * t / 1e4) + sqrt(25 + (15 - t / 100) ** 2) for t in range(1501)) >= 17 - 1e-9, "7.1 ed es 18")

# ---------- Errori ----------
vero(rq(100 - 36) == 8 and (180 - 50, 260 / 2, 360 - 100) == (130, 130, 260), "errori")

# ---------- Esercizi ----------
t = Symbol("t")
vero(solve(3 * t + 10 - (5 * t - 30), t) == [20] and 3 * 20 + 10 == 70 and solve(3 * t + 10 + 5 * t - 30 - 180, t) == [25] and (3 * 25 + 10, 5 * 25 - 30) == (85, 95), "es 1")
vero((180 - 40) / 2 == 70 and 180 - 80 == 100 and (180 - 100) / 2 == 40 and 360 / 24 == 15 and 360 % 50 != 0, "es 2-3")
vero(rq(25 + 144) == 13 and 10 * 24 / 2 == 120 and round(120 / 13, 2) == 9.23, "es 4")
vero(simplify(12 / rq(3) - 4 * rq(3)) == 0 and simplify(4 * rq(3) * 6 / 2 - 12 * rq(3)) == 0, "es 5")
vero(rq(36) == 6 and rq(52) == 2 * rq(13) and rq(117) == 3 * rq(13) and 13 * 6 / 2 == 39 and 2 * rq(13) * 3 * rq(13) / 2 == 39, "es 6")
vero(9 * F(4, 6) == 6 and 15 * F(4, 10) == 6 and 10 + 15 > 15, "es 7")
vero(round(6 * pi - 9 * sqrt(3), 2) == 3.26 and 36 * rq(3) / 4 == 9 * rq(3), "es 8")
vero(25 + 64 == 89 and 64 - 25 == 39 and 3 < sqrt(39) < 13 and 3 < sqrt(89) < 13, "es 10")


def _vari():
    Q = [caso() for _ in range(4)]
    M = [medio(Q[j], Q[(j + 1) % 4]) for j in range(4)]
    return eq(M[0] - M[1], M[3] - M[2]) and eq(M[1] - M[0], (Q[2] - Q[0]) / 2)


molte(_vari, "es 12")
vero(erone(10, 17, 21) == 84 and 24 * 14 * 7 * 3 == 7056 and F(168, 21) == 8 and F(84, 24) == F(7, 2) and 21**2 == 441 and 100 + 289 == 389, "es 14")
vero(round(1 / sqrt(2), 2) == 0.71, "es 15")
T = cis(5, degrees(acos(5 / 13)))
vero(eq(abs(13 - T), 12) and eq(2 * T.imag, 120 / 13) and round(120 / 13, 2) == 9.23, "es 16")
A, B = -1 + 0j, 1 + 0j
C, D = cis(1, 180 - 2 * 65), cis(1, 150)
vero(eq(ang(A, B, C), 65) and eq(ang(A, C, B), 90) and eq(ang(B, A, C), 25) and eq(ang(A, D, C), 115) and eq(ang(C + 1j * C, C, A), 65), "es 17")


def _hkm():
    A, B, C = rettangolo()
    H, M = piede(C, A, B), medio(A, B)
    if eq(H, M, 1e-3):
        return True
    K = su(A, B, abs(A - B) * abs(A - C) / (abs(A - C) + abs(B - C)))
    return eq(ang(H, C, K), ang(K, C, M), 1e-5) and eq(ang(A, C, H), ang(A, B, C), 1e-5)


molte(_hkm, "es 19")
vero(solve(6 * t - 12 * (6 - t), t) == [4], "es 20")
S3 = lambda q: pi * q * q / 8
aa, bb, cc = 3, 4, 5
vero(isclose(S3(aa) + S3(bb), S3(cc)) and isclose(aa * bb / 2 + S3(aa) + S3(bb) - S3(cc), 6), "es 21")
A, B, C, D, E = (cis(1, w) for w in (162, 90, 18, -54, -126))
P = inter(A, C, B, E)
vero(all(eq(u, v) for u, v in ((ang(B, A, P), 36), (ang(A, B, P), 36), (ang(A, P, B), 108), (ang(B, C, P), 36), (ang(C, B, P), 72), (ang(B, P, C), 72)))
     and eq(abs(C - P), abs(C - B)) and eq(abs(A - C) / abs(A - B), (1 + sqrt(5)) / 2) and round((1 + sqrt(5)) / 2, 3) == 1.618, "es 22")
vero(simplify(((1 + rq(5)) / 2) ** 2 - (1 + rq(5)) / 2 - 1) == 0, "es 22 equazione")

# ---------- Verifica ----------
vero(4 + 7 < 12 and 8 + 15 > 17 and 64 + 225 == 289 == 17**2 and 6 + 7 > 10 and 36 + 49 == 85 < 100, "v 1")
vero((180 - 110, 180 - 135, 180 - 115) == (70, 45, 65), "v 2")


def _v3():
    A, B, C = triangolo()
    D = 2 * medio(B, C) - A
    return eq(D - C, B - A)


molte(_v3, "v 3")
vero(rq(169 - 25) == 12 and (20 + 10) * 12 / 2 == 180 and rq(144 + 225) == 3 * rq(41) and 20**2 + 12**2 == 544, "v 5")
A, B, C = 4j, -4 + 0j, 4 * sqrt(3) + 0j
vero(eq(ang(A, B, C), 45) and eq(ang(A, C, B), 30) and eq(abs(A - B), 4 * sqrt(2)) and eq(abs(A - C), 8) and eq(area(A, B, C), 8 + 8 * sqrt(3)), "v 6")
vero(rq(225 + 400) == 25 and 15 * 20 / 25 == 12 and 225 / 25 == 9 and 400 / 25 == 16 and 9 * 16 == 144, "v 7")
A, B, C, D = 0j, 9 + 0j, 7.3 + 10j, 1.3 + 10j
P = inter(A, C, B, D)
vero(eq(P.imag, 6) and eq(area(A, B, P), 27) and eq(area(C, D, P), 12) and F(27, 12) == F(3, 2) ** 2, "v 8")
vero(rq(64 + 36) == 10 and rq(26**2 - 100) == 24 and 576 / 18 == 32 and 32 - 18 < 20, "v 9")
vero(360 / 60 == 6 and 12 * F(-3, 2) ** 2 == 27, "v 11")
vero(6 * 36 * rq(3) / 4 == 54 * rq(3) and round(36 * pi - 54 * sqrt(3), 1) == 19.6, "v 12")
print(f"Capitolo 7: {fatti} gruppi di risultati controllati, tutti corretti.")
