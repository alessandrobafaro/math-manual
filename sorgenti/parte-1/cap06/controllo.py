#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 6. Si ferma con un errore se qualcosa nel testo è sbagliato."""
from math import isqrt

from sympy import (Abs, FiniteSet, Interval, Rational as F, S, Union, div, expand, factor_list, gcd, oo, real_root, simplify, solve, solveset, sqrt,
                   symbols)

x, y, t, a, b, c, d, h, k, m, n, s, v = symbols("x y t a b c d h k m n s v", real=True)
R = S.Reals
fatti = 0


def vero(cond, cosa):
    global fatti
    assert cond, cosa
    fatti += 1


def ug(*coppie, cosa):
    for u, w in coppie:
        assert expand(u - w) == 0, (cosa, u, w)
    vero(True, cosa)


def sol(e, z=x):
    """Soluzioni reali di e = 0."""
    return solveset(e, z, R)


def eq(*casi, cosa):
    """Ogni caso: espressione uguagliata a zero, e le soluzioni reali scritte nel testo."""
    for e, *r in casi:
        assert sol(e, *e.free_symbols) == (FiniteSet(*r) if r else S.EmptySet), (cosa, e, sol(e, *e.free_symbols))
    vero(True, cosa)


def dis(*casi, cosa):
    """Ogni caso: disequazione, e l'insieme delle soluzioni scritto nel testo."""
    for e, r in casi:
        assert solveset(e, *e.free_symbols, R) == r, (cosa, e, solveset(e, *e.free_symbols, R))
    vero(True, cosa)


def D(p, z=x):
    """Discriminante di un trinomio in z."""
    q = expand(p)
    return expand(q.coeff(z, 1) ** 2 - 4 * q.coeff(z, 2) * q.coeff(z, 0))


def razionale(p):
    """Il trinomio si scompone in fattori di primo grado con coefficienti razionali."""
    return sum(j for f, j in factor_list(p)[1]) == 2


def quadrato(z):
    return z >= 0 and isqrt(z) ** 2 == z


T = a * x**2 + b * x + c
I, io, oi, O = Interval, Interval.Lopen, Interval.Ropen, Interval.open

# 1.1
eq((3 * x**2 - 12, 2, -2), (x**2 - 7, sqrt(7), -sqrt(7)), (2 * x**2 + 6,), ((x - 1) ** 2 - 9, 4, -2), (x**2 - 5 * x, 0, 5), cosa="1.1")
# 1.2
vero([z * z + 6 * z for z in (1, 3, 2, -8)] == [7, 27, 16, 16] and 16 + 9 == 5**2 and 4 + 6 + 6 == 16, "1.2")
ug((x**2 + 6 * x + 9, (x + 3) ** 2), ((x + b / 2) ** 2 - (b / 2) ** 2, x**2 + b * x), cosa="1.2 quadrato")
# 1.3: i sette passi con i numeri, poi con le lettere
ug((2 * ((x + F(3, 4)) ** 2 - F(25, 16)), 2 * x**2 + 3 * x - 2), cosa="1.3 numeri")
eq((2 * x**2 + 3 * x - 2, F(1, 2), -2), (x**2 + 6 * x - 16, 2, -8), cosa="1.3 soluzioni")
vero(F(3, 4) ** 2 == F(9, 16) and F(9, 16) + 1 == F(25, 16) and 9 - 4 * 2 * (-2) == 25 and D(x**2 + 6 * x - 16) == 100 and (-3 + 5, -3 - 5) == (2, -8), "1.3 conti")
ug((a * ((x + b / (2 * a)) ** 2 - (b**2 - 4 * a * c) / (4 * a**2)), T), (4 * a * T, (2 * a * x + b) ** 2 - (b**2 - 4 * a * c)), (4 * a * T, 4 * a**2 * x**2 + 4 * a * b * x + 4 * a * c), cosa="1.3 lettere")
vero(all(simplify(T.subs(x, (-b + e * sqrt(b**2 - 4 * a * c)) / (2 * a))) == 0 for e in (1, -1)), "1.3 formula")
# 1.4
vero([D(x**2 + 6 * x + z) for z in (-16, 5, 9, 10)] == [100, 16, 0, -4] and D(7 * x**2 + 123 * x - 5) > 0, "1.4")
eq((x**2 + 6 * x + 5, -5, -1), (x**2 + 6 * x + 9, -3), (x**2 + 6 * x + 10,), cosa="1.4 soluzioni")
# 1.5
ug((6 * (x**2 / 2 - x / 3 - F(1, 6)), 3 * x**2 - 2 * x - 1), cosa="1.5")
eq((3 * x**2 - 2 * x - 1, 1, -F(1, 3)), (7 * x**2 - 40 * x - 12, 6, -F(2, 7)), (x**2 - 6 * x + 4, 3 + sqrt(5), 3 - sqrt(5)), (x**2 - (1 + sqrt(2)) * x + sqrt(2), sqrt(2), 1), cosa="1.5 soluzioni")
vero(400 + 84 == 484 == 22**2 and 1600 + 336 == 1936 == 44**2 and abs(3 + 5**0.5 - 5.24) < 0.005 and abs(3 - 5**0.5 - 0.76) < 0.005 and expand((1 + sqrt(2)) ** 2 - 4 * sqrt(2) - (sqrt(2) - 1) ** 2) == 0, "1.5 conti")
vero(all(simplify((a * x**2 + 2 * k * x + c).subs(x, (-k + e * sqrt(k**2 - a * c)) / a)) == 0 for e in (1, -1)), "1.5 ridotta")
# 1.6
ug((x * (x + 1) - 2 * (x - 2) - 6, x**2 - x - 2), cosa="1.6")
eq((x**2 - x - 2, 2, -1), ((x + 1) / (x - 2) - 2 / x - 6 / (x * (x - 2)), -1), cosa="1.6 soluzioni")
# 2.1
x1, x2 = [(-b + e * sqrt(b**2 - 4 * a * c)) / (2 * a) for e in (1, -1)]
vero(simplify(x1 + x2 + b / a) == 0 and simplify(x1 * x2 - c / a) == 0, "2.1")
eq((5 * x**2 - 8 * x + 3, 1, F(3, 5)), (x**2 - x + 3,), cosa="2.1 soluzioni")
vero(D(x**2 - 7 * x + 3) == 37 and expand(sum(r**2 for r in solve(x**2 - 7 * x + 3, x))) == 43 and D(x**2 - x + 3) == -11, "2.1 somma dei quadrati")
# 2.2
ug(((2 * x - 1) * (x + 2), 2 * x**2 + 3 * x - 2), ((2 * x - 3) ** 2, 4 * x**2 - 12 * x + 9), ((x - 3 - sqrt(5)) * (x - 3 + sqrt(5)), x**2 - 6 * x + 4), cosa="2.2")
# 2.3: il teorema, per tutti i trinomi con coefficienti tra -7 e 7
for A in [z for z in range(-7, 8) if z]:
    for B in range(-7, 8):
        for C in range(-7, 8):
            dd = B * B - 4 * A * C
            interi = quadrato(dd)
            coppia = any(u * (B - u) == A * C for u in range(-60, 61))
            assert interi == coppia == razionale(A * x**2 + B * x + C), ("2.3", A, B, C)
            if interi:
                r = isqrt(dd)
                assert (B + r) % 2 == 0 and ((B + r) // 2) * ((B - r) // 2) == A * C
                M, N = (B + r) // 2, (B - r) // 2
                H = int(gcd(A, M))
                assert N % (A // H) == 0, ("2.3 frazioni", A, B, C)
                A1, M1, N1 = A // H, M // H, N // (A // H)
                assert C == M1 * N1 and expand((A1 * x + M1) * (H * x + N1) - (A * x**2 + B * x + C)) == 0
vero(True, "2.3 teorema")
ug(((a * x + m) * (a * x + n), a**2 * x**2 + a * (m + n) * x + m * n), ((4 * x + 7) * (3 * x - 4), 12 * x**2 + 5 * x - 28), cosa="2.3 identità")
vero(12 * -28 == -336 and 25 + 1344 == 1369 == 37**2 and (21 - 16, 21 * -16) == (5, -336) and D(12 * x**2 + 5 * x - 29) == 1417 and 37**2 < 1417 < 38**2 == 1444 and not razionale(12 * x**2 + 5 * x - 29), "2.3 esempi")
# 2.4
eq((t**2 - 13 * t + 40, 8, 5), (t**2 - 13 * t + 45,), cosa="2.4")
ug(((s / 2 + d) * (s / 2 - d), s**2 / 4 - d**2), cosa="2.4 prodotto")
vero(F(13, 2) ** 2 == F(169, 4) and F(169, 4) - F(3, 2) ** 2 == 40 and float(F(169, 4)) == 42.25, "2.4 conti")
# 2.5
vero(D(x**2 + k * x + 9) == k**2 - 36 and D(k * x**2 - 6 * x + 1) / 4 == 9 - k and sol(-6 * x + 1) == {F(1, 6)} and sol(x**2 - 12 * x + 32) == {4, 8}, "2.5")
# 3.1
vero([(j + 1) ** 2 - j**2 for j in range(4)] == [1, 3, 5, 7] and F(1, 10) ** 2 == F(1, 100), "3.1")
ug(((x - 2) ** 2 - 1, x**2 - 4 * x + 3), (((2 + d) - 2) ** 2 - 1, d**2 - 1), (a * (x + b / (2 * a)) ** 2 - (b**2 - 4 * a * c) / (4 * a), T), cosa="3.1 vertice")
eq((x**2 - 4 * x + 3, 1, 3), cosa="3.1 radici")
# 3.2
vero(D(x**2 + x + 1) == -3 and D(-2 * x**2 + 3 * x - 5) == -31, "3.2")
# 3.3
dis((x**2 - 2 * x > 8, O(-oo, -2) + O(4, oo)), (x**2 - 2 * x - 8 < 0, O(-2, 4)), (-x**2 + 4 * x - 1 >= 0, I(2 - sqrt(3), 2 + sqrt(3))), (x**2 - 6 * x + 9 > 0, R - FiniteSet(3)), (x**2 - 6 * x + 9 <= 0, FiniteSet(3)),
    (x**2 - 6 * x + 9 >= 0, R), (x**2 - 6 * x + 9 < 0, S.EmptySet), (x**2 + 2 * x + 5 > 0, R), (x**2 + 2 * x + 5 <= 0, S.EmptySet), (x**2 < 9, O(-3, 3)), (x**2 > 9, O(-oo, -3) + O(3, oo)),
    (x**2 - 2 * x - 8 >= 0, I(-oo, -2) + I(4, oo)), cosa="3.3")
ug(((x + 1) ** 2 + 4, x**2 + 2 * x + 5), cosa="3.3 quadrato")
# 3.4
dis(((x**2 - 3 * x - 4) / (x**2 - 4) <= 0, io(-2, -1) + io(2, 4)), (x**2 - 1 >= 0, I(-oo, -1) + I(1, oo)), cosa="3.4")
vero(O(-2, 4) & (I(-oo, -1) + I(1, oo)) == io(-2, -1) + oi(1, 4), "3.4 sistema")
# 4.1
ug(((x - 2) * (x**2 - 2 * x - 2), x**3 - 4 * x**2 + 2 * x + 4), cosa="4.1")
eq((x**3 - 4 * x**2 + 2 * x + 4, 2, 1 + sqrt(3), 1 - sqrt(3)), (x**3 - 4 * x, -2, 0, 2), cosa="4.1 soluzioni")
vero(D(x**2 - 2 * x - 2) == 12, "4.1 discriminante")
# 4.2
eq((t**2 - 5 * t - 36, 9, -4), (x**4 - 5 * x**2 - 36, 3, -3), (t**2 - 7 * t - 8, 8, -1), (t**2 - 2 * t - 8, 4, -2), (x**2 - 3 * x - 4, 4, -1), (x**2 - 3 * x + 2, 1, 2), ((x**2 - 3 * x) ** 2 - 2 * (x**2 - 3 * x) - 8, 4, -1, 1, 2), cosa="4.2")
vero(solve(x**6 - 7 * x**3 - 8, x) == [-1, 2], "4.2 cubi")
# 4.3
P = (x + 2) * (x - 1) ** 2 * (x - 3)
dis((P > 0, O(-oo, -2) + O(3, oo)), (P >= 0, I(-oo, -2) + FiniteSet(1) + I(3, oo)), (x**3 - 8 > 0, O(2, oo)), cosa="4.3")
ug(((x - 2) * (x**2 + 2 * x + 4), x**3 - 8), cosa="4.3 cubo")
# 4.4
q5 = lambda z: z**5 - z - 1
vero(4**3 == 15 * 4 + 4 and abs(q5(1.1) + 0.49) < 0.005 and abs(q5(1.2) - 0.29) < 0.005 and F(4, 2) ** 2 - F(15, 3) ** 3 < 0, "4.4")
# 5.1
eq((x**2 - x - 6, 3, -2), (sqrt(x + 6) - x, 3), (sqrt(x + 6) + x, -2), cosa="5.1")
vero(real_root(-7 - 1, 3) == -2, "5.1 cubo")
# 5.2
ug((2 * x + 3 - (6 - x) ** 2, -(x**2 - 14 * x + 33)), cosa="5.2")
eq((x**2 - 14 * x + 33, 3, 11), (sqrt(2 * x + 3) - (x - 6), 11), cosa="5.2 soluzioni")
vero([z + sqrt(2 * z + 3) for z in (3, 11)] == [6, 16], "5.2 controllo")
# 5.3
vero([sqrt(2 * z + 3) - sqrt(z + 1) for z in (-1, 3)] == [1, 1] and sol((x + 1) ** 2 - 4 * (x + 1)) == {-1, 3}, "5.3")
ug((2 * x + 3 - (x + 1) - 1, x + 1), ((x + 1) ** 2 - 4 * (x + 1), (x + 1) * (x + 1 - 4)), cosa="5.3 passaggi")


def radice(A, B, segno):
    """Soluzioni di sqrt(A) < B oppure > B con la regola del 5.4."""
    dove = solveset(A >= 0, x, R)
    if segno == "<":
        return dove & solveset(B > 0, x, R) & solveset(A < B**2, x, R)
    return (dove & solveset(B < 0, x, R)) + (solveset(B >= 0, x, R) & solveset(A > B**2, x, R))


def a_tappeto(A, B, segno, insieme):
    """La disuguaglianza, provata numero per numero, è vera esattamente nell'insieme."""
    for j in range(-400, 401):
        z = F(j, 20)
        r = A.subs(x, z)
        ok = bool(r >= 0) and bool(sqrt(r) < B.subs(x, z) if segno == "<" else sqrt(r) > B.subs(x, z))
        assert ok == bool(insieme.contains(z)), ("5.4", z)


# 5.4
for A, B, g, r in ((x + 6, x, ">", oi(-6, 3)), (x + 6, x, "<", O(3, oo)), (2 * x + 15, x, "<", O(5, oo)), (2 * x + 15, x, ">", oi(F(-15, 2), 5))):
    assert radice(A, B, g) == r, ("5.4", A, g, radice(A, B, g))
    a_tappeto(A, B, g, r)
vero(True, "5.4 ed esercizio 18")
# 6.1
eq((Abs(x - 5) - 3, 2, 8), (Abs(x - 5) + 1,), cosa="6.1")
dis((Abs(x - 5) < 3, O(2, 8)), (Abs(x - 5) > 3, O(-oo, 2) + O(8, oo)), (Abs(x + 2) < 1, O(-3, -1)), (Abs(2 * x - 5) < 1, O(2, 3)), cosa="6.1 disequazioni")
# 6.2
eq((x**2 - 3 * x - 4, 4, -1), (x**2 + 3 * x - 4, 1, -4), (Abs(x**2 - 4) - 3 * x, 1, 4), (Abs(x - 1) + Abs(x - 4) - 5, 0, 5), cosa="6.2")
ug(((1 - x) + (4 - x), 5 - 2 * x), ((x - 1) + (4 - x), 3), ((x - 1) + (x - 4), 2 * x - 5), cosa="6.2 zone")
# 6.3
dis((Abs(x**2 - 5) < 4, O(-3, -1) + O(1, 3)), cosa="6.3")
vero(all(abs(u + w) <= abs(u) + abs(w) and abs(abs(u) - abs(w)) <= abs(u - w) and (abs(u + w) == abs(u) + abs(w)) == (u * w >= 0) for u in range(-9, 10) for w in range(-9, 10)), "6.3 triangolare")
# 7.1
vero(set(solve([x**2 + y**2 - 25, y - x - 1], [x, y])) == {(3, 4), (-4, -3)} and expand(x**2 + (x + 1) ** 2 - 25 - 2 * (x**2 + x - 12)) == 0, "7.1")
vero(set(solve([x + y - 7, x**2 + y**2 - 29], [x, y])) == {(2, 5), (5, 2)} and F(49 - 29, 2) == 10 and set(solve([x**2 + y**2 - 13, x * y - 6], [x, y])) == {(2, 3), (3, 2), (-2, -3), (-3, -2)}, "7.1 simmetrici")
# 7.2
eq((240 / v - 240 / (v + 20) - 1, 60, -80), (20 * t - 5 * t**2 - 15, 1, 3), (20 * t - 5 * t**2 - 25,), cosa="7.2")
vero(100 + 4800 == 70**2 and 240 / 60 - 240 / 80 == 1 and max(20 * F(j, 10) - 5 * F(j, 10) ** 2 for j in range(41)) == 20 == 20 * 2 - 5 * 4 and D(t**2 - 4 * t + 5, t) == -4, "7.2 conti")
phi = (1 + sqrt(5)) / 2
vero(simplify(phi**2 - phi - 1) == 0 and simplify(1 / phi - phi + 1) == 0 and abs(phi - 1.618) < 5e-4 and 1 < phi < 2, "7.2 numero aureo")
# errori tipici
eq((x**2 - 5 * x + 6, 2, 3), (x**2 - 7 * x, 0, 7), cosa="errori")
vero(D(x**2 + 6 * x - 16) == 36 + 64 and (-6 + 5, -6 - 5) == (-1, -11), "errori 2-3")
ug(((x - 2) * (3 * x + 1), 3 * x**2 - 5 * x - 2), cosa="errori 5")
dis((1 / x < 2, O(-oo, 0) + O(F(1, 2), oo)), (Abs(x) > 3, O(-oo, -3) + O(3, oo)), cosa="errori disequazioni")
# esercizi 1-11
eq((4 * x**2 - 9, F(3, 2), -F(3, 2)), (3 * x**2 - 7 * x, 0, F(7, 3)), (2 * x**2 + 8,), ((x + 2) ** 2 - 5, -2 + sqrt(5), -2 - sqrt(5)), cosa="es. 1")
eq((x**2 - 10 * x + 13, 5 + 2 * sqrt(3), 5 - 2 * sqrt(3)), cosa="es. 2")
eq((6 * x**2 + x - 2, F(1, 2), -F(2, 3)), (9 * x**2 - 6 * x + 1, F(1, 3)), (2 * x**2 - 3 * x + 4,), cosa="es. 3")
vero([D(p) for p in (6 * x**2 + x - 2, 9 * x**2 - 6 * x + 1, 2 * x**2 - 3 * x + 4)] == [49, 0, -23], "es. 3 discriminanti")
eq((x**2 / 2 - 2 * x / 3 - F(1, 6), (2 + sqrt(7)) / 3, (2 - sqrt(7)) / 3), cosa="es. 4")
eq((x**2 - 3 * (x - 3) - 9, 0, 3), (x / (x - 3) - 3 / x - 9 / (x * (x - 3)),), cosa="es. 5")
ug(((2 * x - 3) * (5 * x - 2), 10 * x**2 - 19 * x + 6), ((x - 1 - sqrt(2)) * (x - 1 + sqrt(2)), x**2 - 2 * x - 1), cosa="es. 6")
vero(D(10 * x**2 - 19 * x + 6) == 121 and D(x**2 - 2 * x - 1) == 8 and not razionale(x**2 - 2 * x - 1), "es. 6 discriminanti")
dis((x**2 + x <= 12, I(-4, 3)), (-x**2 + 6 * x - 9 < 0, R - FiniteSet(3)), (x**2 > 2 * x - 3, R), (6 / x >= x - 1, I(-oo, -2) + io(0, 3)), cosa="es. 7-8")
vero(D(x**2 - 2 * x + 3) == -8, "es. 7c")
eq((4 * x**4 - 13 * x**2 + 9, 1, -1, F(3, 2), -F(3, 2)), (t**2 - t - 6, 3, -2), (sqrt(3 * x + 4) - x + 2, 7), (sqrt(3 * x + 4) + x - 2, 0), (Abs(x - 4) - 9, -5, 13), cosa="es. 9-11")
vero([z - sqrt(z) - 6 for z in (9, 4)] == [0, -4], "es. 9b")
dis((Abs(x + 1) >= 3, I(-oo, -4) + I(2, oo)), (Abs(2 * x - 3) < 5, O(-1, 4)), cosa="es. 11 b-c")
# esercizi 12-22
eq(((x - 3) * (x + 2) - 2 * (x - 3), 0, 3), cosa="es. 12")
dis(((x + 1) / (x - 2) > 1, O(2, oo)), cosa="es. 12b")
vero(simplify((x + 1) / (x - 2) - 1 - 3 / (x - 2)) == 0 and F(1, -2) == -F(1, 2), "es. 12b conti")
r = solve(x**2 - 5 * x + 2, x)
vero(D(x**2 - 5 * x + 2) == 17 and all(z > 0 for z in r) and simplify(sum(z**2 for z in r)) == 21 and simplify(sum(1 / z for z in r)) == F(5, 2) and all(simplify(2 / z**2 - 5 / z + 1) == 0 for z in r), "es. 13")
vero(expand(D(x**2 - 2 * k * x + k + 6) / 4 - (k**2 - k - 6)) == 0 and solveset(k**2 - k - 6 < 0, k, R) == O(-2, 3), "es. 14")
vero(max((z * (40 - 2 * z), z) for z in range(21)) == (200, 10), "es. 15")
dis((x**3 >= x**2, FiniteSet(0) + I(1, oo)), cosa="es. 16")
vero(sol(x**2 + 9 - x**2) == S.EmptySet and I(5, oo) & I(-oo, 3) == S.EmptySet, "es. 17")
vero(12 + 5 + 13 == 30 and 12**2 + 5**2 == 13**2 and F(17**2 - 169, 2) == 60 and sol(t**2 - 17 * t + 60, t) == {12, 5} and D(t**2 - 17 * t + 60, t) == 49, "es. 19")
vero(not any(quadrato(B * B - 4 * A * C) for A in range(-25, 26, 2) for B in range(-25, 26, 2) for C in range(-25, 26, 2)) and not razionale(7 * x**2 + 13 * x + 5), "es. 20")
Q = 2 * x**4 - 7 * x**3 + 9 * x**2 - 7 * x + 2
eq((Q, 2, F(1, 2)), (2 * t**2 - 7 * t + 5, 1, F(5, 2)), (2 * x**2 - 5 * x + 2, 2, F(1, 2)), (x**2 - x + 1,), cosa="es. 21")
vero(simplify(Q / x**2 - (2 * (x + 1 / x) ** 2 - 7 * (x + 1 / x) + 5)) == 0, "es. 21 sostituzione")
somma = lambda z, case: sum(abs(z - w) for w in case)
g = [F(j, 10) for j in range(-50, 200)]
m3, m4 = [min(somma(z, w) for z in g) for w in ((1, 4, 9), (1, 4, 9, 11))]
vero(m3 == 8 and [z for z in g if somma(z, (1, 4, 9)) == 8] == [4] and m4 == 15 and {z for z in g if somma(z, (1, 4, 9, 11)) == 15} == {z for z in g if 4 <= z <= 9}, "es. 22")
# verifica
eq((5 * x**2 - 2 * x, 0, F(2, 5)), (3 * x**2 - 10, sqrt(30) / 3, -sqrt(30) / 3), cosa="ver. 1")
eq((x**2 + 12 * x - 13, 1, -13), (3 * x**2 - 2 * x - 8, 2, -F(4, 3)), cosa="ver. 2 e 4")
vero(13 + 36 == 49 and D(3 * x**2 - 2 * x - 8) == 100 and 2 - F(4, 3) == F(2, 3) and 2 * -F(4, 3) == -F(8, 3), "ver. 2 e 4 conti")
ug(((4 * x + 7) * (2 * x - 1), 8 * x**2 + 10 * x - 7), cosa="ver. 5")
vero(D(8 * x**2 + 10 * x - 7) == 324 == 18**2 and (14 - 4, 14 * -4) == (10, 8 * -7) and D(8 * x**2 + 10 * x - 5) == 260 and 16**2 < 260 < 17**2, "ver. 5 discriminanti")
vero(D(k * x**2 - 4 * x + 2) == 16 - 8 * k and solveset(16 - 8 * k > 0, k, R) == O(-oo, 2), "ver. 6")
dis((2 * x**2 <= 5 * x, I(0, F(5, 2))), (-x**2 + 2 * x + 15 > 0, O(-3, 5)), (x**2 - 2 * x + 4 <= 0, S.EmptySet), ((x - 1) ** 2 * (x - 4) / (x + 2) >= 0, O(-oo, -2) + FiniteSet(1) + I(4, oo)), cosa="ver. 7-8")
vero(D(x**2 - 2 * x + 4) == -12, "ver. 7c")
ug(((x - 4) * (x**2 - 2 * x - 1), x**3 - 6 * x**2 + 7 * x + 4), cosa="ver. 9")
eq((x**3 - 6 * x**2 + 7 * x + 4, 4, 1 + sqrt(2), 1 - sqrt(2)), (x**4 - 3 * x**2 - 4, 2, -2), (sqrt(x + 10) - x + 2, 6), (sqrt(x + 10) + x - 2, -1), cosa="ver. 9-10")
dis((Abs(x - 5) < 2, O(3, 7)), (Abs(2 * x + 1) >= 7, I(-oo, -4) + I(3, oo)), cosa="ver. 11")
eq((480 / n - 480 / (n + 2) - 8, 10, -12), cosa="ver. 12")
vero((480 / 10, 480 / 12) == (48, 40), "ver. 12 conti")

print(f"Capitolo 6: {fatti} gruppi di risultati controllati, tutti corretti.")
