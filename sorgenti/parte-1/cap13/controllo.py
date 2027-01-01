#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 13. Si ferma con un errore se qualcosa nel testo è sbagliato."""
import cmath
import math

from sympy import I, Rational as F, arg, atan, conjugate, cos, div, expand, factor, factor_list, im, pi, re, simplify, sin, solve, sqrt, symbols

a, b, c, d, e, f, p, q, r, t, u, v = symbols("a b c d e f p q r t u v", real=True)
al, be, th = symbols("alpha beta theta", real=True)
x, y = symbols("x y", real=True)
z, w = symbols("z w")
fatti = 0


def vero(cond, cosa):
    global fatti
    assert cond, cosa
    fatti += 1


def ug(*coppie, cosa):
    for s1, s2 in coppie:
        assert simplify(expand(s1 - s2, complex=True)) == 0, (cosa, s1, s2)
    vero(True, cosa)


def cis(g):
    return cos(g) + I * sin(g)


def quasi(s1, s2, tol=1e-9):
    return abs(complex(s1) - complex(s2)) < tol


def stesse(L1, L2):
    """Due elenchi di numeri complessi con gli stessi elementi, in qualunque ordine."""
    L2 = [complex(s) for s in L2]
    for s in L1:
        k = next((j for j, s2 in enumerate(L2) if abs(s2 - complex(s)) < 1e-9), None)
        if k is None:
            return False
        L2.pop(k)
    return not L2


# 1.1
ug((expand((u + v) ** 3), 3 * u * v * (u + v) + u**3 + v**3), cosa="1.1 cubo")
vero((2 * 2 * 2, 1 + 8, 1 * 8) == (8, 9, 8) and 3**3 == 6 * 3 + 9, "1.1 x^3=6x+9")
vero(stesse(solve(z**2 - 9 * z + 8, z), [1, 8]), "1.1 somma 9 prodotto 8")
vero(4**3 == 64 == 15 * 4 + 4 and 5**3 == 125, "1.1 x=4")
ug((z**2 - 4 * z + 125, (z - 2) ** 2 + 121), ((2 + I) ** 3, 2 + 11 * I), (8 + 12 * I - 6 - I, 2 + 11 * I), ((2 - I) ** 3, 2 - 11 * I),
   ((2 + I) * (2 - I), 5), ((2 + I) + (2 - I), 4), ((11 * I) ** 2, -121), (2 + 11 * I + 2 - 11 * I, 4), ((2 + 11 * I) * (2 - 11 * I), 125), cosa="1.1 Bombelli")
vero(stesse(solve(x**3 - 15 * x - 4, x), [4, -2 - sqrt(3), -2 + sqrt(3)]), "1.1 tre soluzioni")
vero([(m, k) for m in range(1, 6) for k in range(1, 6) if m * m + k * k == 5] == [(1, 2), (2, 1)], "1.1 quadrati con somma 5")
ug(((1 + 2 * I) ** 3, -11 - 2 * I), cosa="1.1 altro tentativo")


# 1.2 le coppie
def per(P, Q):
    return (P[0] * Q[0] - P[1] * Q[1], P[0] * Q[1] + P[1] * Q[0])


def piu(P, Q):
    return (P[0] + Q[0], P[1] + Q[1])


def uguali(P, Q):
    return all(expand(s1 - s2) == 0 for s1, s2 in zip(P, Q))


A, B, C = (a, b), (c, d), (e, f)
vero(uguali(per(per(A, B), C), per(A, per(B, C))) and uguali(per(A, B), per(B, A)) and uguali(per(A, piu(B, C)), piu(per(A, B), per(A, C))), "1.2 regole")
vero(uguali(per(per(A, B), C), (a * c * e - b * d * e - a * d * f - b * c * f, a * c * f - b * d * f + a * d * e + b * c * e)), "1.2 associativa sviluppata")
vero(per((0, 1), (0, 1)) == (-1, 0) and per(A, (1, 0)) == (a, b) and per((a, 0), (c, 0)) == (a * c, 0) and per((b, 0), (0, 1)) == (0, b), "1.2 i")
ug(((a + b * I) * (c + d * I), (a * c - b * d) + (a * d + b * c) * I), cosa="1.2 prodotto")

# 1.3
ug(((3 + 2 * I) + (1 - 5 * I), 4 - 3 * I), ((3 + 2 * I) * (1 - 5 * I), 13 - 13 * I), ((a + b * I) ** 2, a**2 - b**2 + 2 * a * b * I),
   ((a + b * I) * (a - b * I), a**2 + b**2), ((x + 3 * I) * (x - 3 * I), x**2 + 9), ((1 + I) ** 2, 2 * I), cosa="1.3")
vero([I**k for k in range(5)] == [1, I, -1, -I, 1] and 2026 % 4 == 2 and 2026 == 4 * 506 + 2 and I**2026 == -1 and I**-1 == -I, "1.3 potenze di i")
quo, res = div(z**3 + 2 * z**2 + 5, z**2 + 1, z)
vero(quo == z + 2 and res == -z + 3 and expand(I**3 + 2 * I**2 + 5) == 3 - I, "1.3 resto")

# 1.4
ug(((8 - I) * (2 - 3 * I), 13 - 26 * I), ((8 - I) / (2 + 3 * I), 1 - 2 * I), ((1 - 2 * I) * (2 + 3 * I), 8 - I),
   (conjugate(a + b * I) * conjugate(c + d * I), conjugate((a + b * I) * (c + d * I))),
   ((a * c - b * d) ** 2 + (a * d + b * c) ** 2, (a**2 + b**2) * (c**2 + d**2)), cosa="1.4")
vero(abs(3 + 4 * I) == 5 and (2 + 3 * I) * (2 - 3 * I) != 0 and expand((2 + 3 * I) * (2 - 3 * I)) == 13, "1.4 modulo")
vero(1 + I**2 == 0, "1.5 somma di quadrati nulla")

# 2.1
ug(((3 + I) + (1 + 2 * I), 4 + 3 * I), cosa="2.1 somma")
# 2.2
ug((2 * cis(pi / 3), 1 + sqrt(3) * I), (sqrt(2) * cis(3 * pi / 4), -1 + I), (sqrt(2) * cis(-3 * pi / 4), -1 - I), cosa="2.2")
vero(abs(3 + 4 * I) == 5 and abs(float(atan(F(4, 3))) - 0.927) < 5e-4 and math.degrees(math.atan(4 / 3)) > 53, "2.2 arctan")
vero(abs(math.pi - math.atan(4 / 3) - 2.214) < 5e-4 and quasi(5 * cmath.exp(1j * (math.pi - math.atan(4 / 3))), -3 + 4j), "2.2 secondo quadrante")
ug((-2 * cis(pi / 3), 2 * cis(pi / 3 + pi)), cosa="2.2 modulo negativo")
# 2.3
ug((I * (a + b * I), -b + a * I), ((2 + I) * (2 + 2 * I), 2 + 6 * I), (2 * (2 + 2 * I), 4 + 4 * I), (I * (2 + 2 * I), -2 + 2 * I), (I * (3 + I), -1 + 3 * I),
   (cis(al) * cis(be), cis(al + be)), ((c + d * I) * z, c * z + d * I * z), cosa="2.3")
ug(((x + I * y) * cis(th), x * cos(th) - y * sin(th) + I * (x * sin(th) + y * cos(th))), cosa="2.3 rotazione")
ug((4 * cis(pi / 3), 2 + 2 * sqrt(3) * I), (4 * cis(pi / 3), 4 * F(1, 2) + 4 * sqrt(3) / 2 * I), cosa="2.3 rotazione di 4")
# 2.4
vero([expand((1 + I) ** k) for k in range(6)] == [1, 1 + I, 2 * I, -2 + 2 * I, -4, -4 - 4 * I] and expand((1 + I) ** 10) == 32 * I and (2 * I) ** 5 == 32 * I, "2.4 (1+i)^10")
ug((32 * cis(10 * pi / 4), 32 * I), (cis(th) ** 3, cis(3 * th)), (cos(3 * th), 4 * cos(th) ** 3 - 3 * cos(th)), (sin(3 * th), 3 * sin(th) - 4 * sin(th) ** 3),
   (cis(th) ** 2, cis(2 * th)), cosa="2.4 De Moivre")
ug((expand((c + I * d) ** 3), c**3 - 3 * c * d**2 + I * (3 * c**2 * d - d**3)), cosa="2.4 cubo")
# 2.5
R8 = [2, -1 + sqrt(3) * I, -1 - sqrt(3) * I]
vero(all(expand(s**3) == 8 for s in R8) and stesse(solve(z**2 + 2 * z + 4, z), R8[1:]) and expand((z - 2) * (z**2 + 2 * z + 4)) == z**3 - 8, "2.5 radici cubiche di 8")
R8i = [sqrt(3) + I, -sqrt(3) + I, -2 * I]
vero(all(expand(s**3) == 8 * I for s in R8i) and stesse([2 * cis(pi / 6 + 2 * k * pi / 3) for k in range(3)], R8i), "2.5 radici cubiche di 8i")
vero(all(quasi(sum(cmath.exp(2j * math.pi * k / n) for k in range(n)), 0) for n in range(2, 13)), "2.5 somma zero")
vero(expand((2 + I) ** 2) == 3 + 4 * I and expand((-2 - I) ** 2) == 3 + 4 * I and solve([p - q - 3, p + q - 5], [p, q]) == {p: 4, q: 1}, "2.5 radici quadrate di 3+4i")
# 2.6
for n, m in [(5, 2.30), (10, 1.60), (40, 1.13)]:
    vero(abs(abs((1 + 1j * math.pi / n) ** n) - m) < 0.005, "2.6 modulo")
fin = [(1 + 1j * math.pi / n) ** n for n in (100, 1000, 10000)]
vero(abs(fin[0] - (-1.051 + 0.001j)) < 1e-3 and abs(fin[1] + 1.005) < 1e-4 and abs(fin[2] + 1) < 6e-4, "2.6 verso -1")
ug(((cis(th) + cis(-th)) / 2, cos(th)), ((cis(th) - cis(-th)) / (2 * I), sin(th)), cosa="2.6 Eulero")

# 3.1
vero(stesse(solve(z**2 - 6 * z + 13, z), [3 + 2 * I, 3 - 2 * I]) and 36 - 52 == -16 and expand((x - 3) ** 2 + 4) == x**2 - 6 * x + 13, "3.1")
ug(((3 + t * I) ** 2 - 6 * (3 + t * I) + 13, 4 - t**2), ((3 + 2 * I) * (3 - 2 * I), 13), cosa="3.1 lungo la verticale")
vero(stesse(solve(4 - (x - 3) ** 2, x), [1, 5]), "3.1 parabola ribaltata")
ug(((4 + 3 * I) ** 2 - 4 * (1 + 5 * I), 3 + 4 * I), cosa="3.1 discriminante")
vero(stesse([s for s in (3 + 2 * I, 1 + I)], [((4 + 3 * I) + s * (2 + I)) / 2 for s in (1, -1)]), "3.1 coefficienti complessi")
ug(((3 + 2 * I) + (1 + I), 4 + 3 * I), ((3 + 2 * I) * (1 + I), 1 + 5 * I), cosa="3.1 somma e prodotto")
vero(expand((3 - 2 * I) ** 2 - (4 + 3 * I) * (3 - 2 * I) + 1 + 5 * I) != 0, "errore: la coniugata non è soluzione")


# 3.2: quanti giri fa P(z) = z^2 + z + 2 intorno a zero
def giri(P, R, N=4000):
    tot, prec = 0, P(R)
    for k in range(1, N + 1):
        cur = P(R * cmath.exp(2j * math.pi * k / N))
        tot += cmath.phase(cur / prec)
        prec = cur
    return round(tot / (2 * math.pi))


P2 = lambda s: s * s + s + 2
vero(giri(P2, 0.6) == 0 and giri(P2, 2.0) == 2 and quasi(abs(complex(solve(z**2 + z + 2, z)[0])), math.sqrt(2)), "3.2 giri")
vero(stesse(solve(z**2 + z + 2, z), [(-1 + sqrt(7) * I) / 2, (-1 - sqrt(7) * I) / 2]), "3.2 radici")
# 3.3
ug(((x - (a + b * I)) * (x - (a - b * I)), x**2 - 2 * a * x + a**2 + b**2), ((2 * a) ** 2 - 4 * (a**2 + b**2), -4 * b**2), cosa="3.3 fattore reale")
R4 = [1 + I, 1 - I, -1 + I, -1 - I]
vero(all(expand(s**4) == -4 for s in R4), "3.3 radici di x^4+4")
ug(((x - 1 - I) * (x - 1 + I), x**2 - 2 * x + 2), ((x + 1 - I) * (x + 1 + I), x**2 + 2 * x + 2), ((x**2 - 2 * x + 2) * (x**2 + 2 * x + 2), x**4 + 4), cosa="3.3 x^4+4")
vero(expand((2 + I) ** 3 - 5 * (2 + I) ** 2 + 9 * (2 + I) - 5) == 0 and expand((x**2 - 4 * x + 5) * (x - 1)) == x**3 - 5 * x**2 + 9 * x - 5, "3.3 cubica")
# 3.4
ug(((x - 3) ** 2 + (y - 1) ** 2 - ((x + 1) ** 2 + (y + 1) ** 2), -8 * x - 4 * y + 8), cosa="3.4 asse")
ug((2 + I + ((5 + 2 * I) - (2 + I)) * I, 1 + 4 * I), cosa="3.4 rotazione intorno a un punto")
# 3.5
om = cis(2 * pi / 3)
U = [2 + I, (2 + I) * om, (2 + I) * om**2]
vero(all(simplify(expand(s**3) - 2 - 11 * I) == 0 for s in U) and stesse([2 * re(expand(s)) for s in U], [4, -2 - sqrt(3), -2 + sqrt(3)]), "3.5 tre radici")
ug((U[1], -1 - sqrt(3) / 2 + (sqrt(3) - F(1, 2)) * I), (U[2], -1 + sqrt(3) / 2 - (sqrt(3) + F(1, 2)) * I), cosa="3.5 forma algebrica")
for s in (-2 - sqrt(3), -2 + sqrt(3)):
    ug((s**3, 15 * s + 4), cosa="3.5 sostituzione")
ug(((x - 4) * (x**2 + 4 * x + 1), x**3 - 15 * x - 4), cosa="3.5 Ruffini")
vero(abs(-2 - math.sqrt(3) + 3.73) < 0.005 and abs(-2 + math.sqrt(3) + 0.27) < 0.005 and abs(1 + math.sqrt(3) / 2 - 1.87) < 0.005 and abs(1 - math.sqrt(3) / 2 - 0.13) < 0.005, "3.5 decimali")

# errori
vero((2 * I) * (3 * I) == -6 and abs(3 - 4 * I) == 5 and expand((3 + 2 * I) ** 2) == 5 + 12 * I, "errori")

# esercizi
ug(((4 - 3 * I) + (-1 + 5 * I), 3 + 2 * I), ((4 - 3 * I) * (2 + I), 11 - 2 * I), ((1 - 2 * I) ** 2, -3 - 4 * I), cosa="es 1")
vero(I**35 == -I and I**-6 == -1 and sum(I**k for k in range(100, 104)) == 0 and 35 == 4 * 8 + 3, "es 2")
ug(((9 + 2 * I) * (1 + 2 * I), 5 + 20 * I), ((9 + 2 * I) / (1 - 2 * I), 1 + 4 * I), ((1 + 4 * I) * (1 - 2 * I), 9 + 2 * I), cosa="es 3")
ug((5 * cis(-pi / 2), -5 * I), (2 * cis(-5 * pi / 6), -sqrt(3) - I), cosa="es 4")
vero(quasi(5 * cmath.exp(1j * math.atan(3 / 4)), 4 + 3j) and abs(math.atan(0.75) - 0.644) < 5e-4, "es 4c")
ug((8 * cis(5 * pi / 12 + pi / 12), 8 * I), (2 * cis(5 * pi / 12 - pi / 12), 1 + sqrt(3) * I), cosa="es 5")
vero(stesse(solve(2 * z**2 - 2 * z + 5, z), [F(1, 2) + F(3, 2) * I, F(1, 2) - F(3, 2) * I]) and 4 - 40 == -36 and F(1, 4) + F(9, 4) == F(5, 2), "es 6")
vero(stesse([2 * cis(pi / 4 + k * pi / 2) for k in range(4)], [s1 * sqrt(2) + s2 * sqrt(2) * I for s1 in (1, -1) for s2 in (1, -1)]) and expand((sqrt(2) + sqrt(2) * I) ** 4) == -16, "es 7")
# es 8: numeri a + b j con j^2 = 1
pj = lambda P, Q: (P[0] * Q[0] + P[1] * Q[1], P[0] * Q[1] + P[1] * Q[0])
vero(pj((1, 1), (1, -1)) == (0, 0) and pj((0, 1), (0, 1)) == (1, 0), "es 8")
ug(((2 + I) * (3 + 2 * I), 4 + 7 * I), ((2 + I) * (3 - 2 * I), 8 - I), cosa="es 9")
vero(16 + 49 == 65 == 64 + 1 == 5 * 13, "es 9 somme")
vero(abs(3 - 4 * I) == 5 and I**2 == -1 and abs(I) ** 2 == 1, "es 10")
ug((I * (3 + I), -1 + 3 * I), (4 + 2 * I + (-1 + 3 * I), 3 + 5 * I), (1 + I + (-1 + 3 * I), 4 * I), (4 + 2 * I - (-1 + 3 * I), 5 - I), (1 + I - (-1 + 3 * I), 2 - 2 * I), cosa="es 11")
ug((2 * cis(pi / 6), sqrt(3) + I), cosa="es 12")
vero([n for n in range(1, 25) if im(expand((sqrt(3) + I) ** n)) == 0] == [6, 12, 18, 24] and expand((sqrt(3) + I) ** 6) == -64 and expand((sqrt(3) + I) ** 12) == 4096, "es 12 potenze")
ug((cos(th) ** 3, (3 * cos(th) + cos(3 * th)) / 4), cosa="es 13")
P4 = x**4 - 2 * x**3 + 3 * x**2 + 4 * x - 10
vero(expand(P4.subs(x, 1 + 2 * I)) == 0 and expand((x**2 - 2 * x + 5) * (x**2 - 2) - P4) == 0, "es 14")
ug(((x - 3) ** 2 + y**2 - 4 * (x**2 + y**2), -3 * ((x + 1) ** 2 + y**2 - 4)), cosa="es 15 b")
vero(3**2 - 2**2 == 5, "es 15 c")
vero(expand((2 + 3 * I) ** 2) == -5 + 12 * I and solve([p - q + 5, p + q - 13], [p, q]) == {p: 4, q: 9}, "es 16")
ug(((z - 2) ** 2 - (-5 + 12 * I), z**2 - 4 * z + 9 - 12 * I), (2 + (2 + 3 * I), 4 + 3 * I), (2 - (2 + 3 * I), -3 * I), cosa="es 16 equazione")
ug(((1 + I) * (1 + 2 * I), -1 + 3 * I), ((-1 + 3 * I) * (1 + 3 * I), -10), cosa="es 17")
vero(abs(math.atan(1) + math.atan(2) + math.atan(3) - math.pi) < 1e-12, "es 17 somma")
bb, cc = symbols("bb cc")
vero(expand((I * cc - bb) * I - (-I * bb - cc)) == 0, "es 18")
q2, r2 = div(x**2026 + 3 * x**5 + 2, x**2 + 1, x)
vero(r2 == 3 * x + 1 and I**5 == I, "es 19")
for n in range(2, 13):
    pr = 1
    for k in range(1, n):
        pr *= abs(1 - cmath.exp(2j * math.pi * k / n))
    assert abs(pr - n) < 1e-9
vero(quasi(1 * 1 * math.sqrt(3) ** 2 * 2, 6), "es 20")
ug((1 - cis(2 * pi / 6), F(1, 2) - sqrt(3) / 2 * I), cosa="es 20 lato")

# verifica
ug(((3 - 2 * I) ** 2, 5 - 12 * I), ((1 + I) * (4 - I), 5 + 3 * I), ((3 - 2 * I) ** 2 - (1 + I) * (4 - I), -15 * I), cosa="v 1")
ug(((3 + I) / (1 + I), 2 - I), (I**23, -I), ((3 + I) / (1 + I) + I**23, 2 - 2 * I), cosa="v 2")
ug((4 * cis(2 * pi / 3), -2 + 2 * sqrt(3) * I), ((-2 + 2 * sqrt(3) * I) ** 3, 64), cosa="v 5")
ug((2 * (1 + I), 2 + 2 * I), ((2 + I) * (1 + I), 1 + 3 * I), (sqrt(2) * cis(pi / 4), 1 + I), cosa="v 6")
R27 = [3 * I, 3 * sqrt(3) / 2 - F(3, 2) * I, -3 * sqrt(3) / 2 - F(3, 2) * I]
vero(all(expand(s**3) == -27 * I for s in R27) and stesse([3 * cis(-pi / 6 + 2 * k * pi / 3) for k in range(3)], R27), "v 7")
vero(stesse(solve(z**4 + 3 * z**2 - 4, z), [1, -1, 2 * I, -2 * I]) and factor(x**4 + 3 * x**2 - 4) == (x - 1) * (x + 1) * (x**2 + 4), "v 8")
ug(((x - 3) * (x**2 - 2 * x + 2), x**3 - 5 * x**2 + 8 * x - 6), ((x - 1 + I) * (x - 1 - I), x**2 - 2 * x + 2), cosa="v 9")
ug(((x - 1) ** 2 + y**2 - (x**2 + (y + 1) ** 2), -2 * x - 2 * y), cosa="v 10")
vero((2 * I) * (5 * I) == -10, "v 11")
ug(((-1 + I) ** 3, 2 + 2 * I), ((-1 + I) * (-1 - I), 2), ((z - 2) ** 2 + 4, z**2 - 4 * z + 8), ((x + 2) * (x**2 - 2 * x - 2), x**3 - 6 * x - 4), cosa="v 12")
vero(stesse(solve(x**3 - 6 * x - 4, x), [-2, 1 + sqrt(3), 1 - sqrt(3)]) and -8 == 6 * -2 + 4, "v 12 soluzioni")
print(f"Capitolo 13: {fatti} gruppi di risultati controllati, tutti corretti.")
