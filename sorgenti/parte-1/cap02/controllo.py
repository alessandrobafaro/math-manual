#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 2. Si ferma con un errore se qualcosa nel testo è sbagliato."""
from sympy import Poly, Rational as F, div, expand, factor, factor_list, factorint, gcd, isprime, lcm, solve, symbols

x, y, z, a, b, c, n, k, p, q, r, s, t = symbols("x y z a b c n k p q r s t")
fatti = 0


def vero(cond, cosa):
    global fatti
    assert cond, cosa
    fatti += 1


def ug(*coppie, cosa):
    for u, v in coppie:
        assert expand(u - v) == 0, (cosa, u, v)
    vero(True, cosa)


def irr(e):
    return sum(m for _, m in factor_list(e)[1]) == 1


# 1-2
ug(((2 * n + 10) / 2 - n, 5), cosa="1.1")
vero([(-3) ** 2, -(-3) ** 2, 2 * 9 + 15] == [9, -9, 33] and (1 + 1) ** 2 == 4, "1.2-1.3")
ug((3 * x**2 * y * (-2 * x * y**3), -6 * x**3 * y**4), ((-2 * x**2 * y) ** 3, -8 * x**6 * y**3), (-3 * x**3 * y * (-4 * x**2 * y), 12 * x**5 * y**2), cosa="2.3")
vero(gcd(12 * x**3 * y, 18 * x**2 * z) == 6 * x**2 and lcm(12 * x**3 * y, 18 * x**2 * z) == 36 * x**3 * y * z, "2.4")
# 3
ug((4 * x - x**3 + 2 + 3 * x, -x**3 + 7 * x + 2), ((3 * x**2 - x + 4) - (x**2 - 5 * x + 1), 2 * x**2 + 4 * x + 3), ((x**2 + x) - (x**2 - 1), x + 1),
   ((x + 3) * (x + 2), x**2 + 5 * x + 6), ((2 * x - 3) * (x**2 + 4 * x - 1), 2 * x**3 + 5 * x**2 - 14 * x + 3), (2 * x * (x**2 - 3 * x + 5), 2 * x**3 - 6 * x**2 + 10 * x), cosa="3")
vero(3 * 4 + 10 + 2 == 24 and (12 - 2 + 4, 4 - 10 + 1) == (14, -5) and 8 + 8 + 3 == 19, "3 valori")
# 4
ug(((3 * x - 2 * y) ** 2, 9 * x**2 - 12 * x * y + 4 * y**2), ((-x + 5) * (-x - 5), x**2 - 25), ((a + b + c) ** 2, a**2 + b**2 + c**2 + 2 * a * b + 2 * a * c + 2 * b * c),
   ((a + b) ** 3, a**3 + 3 * a**2 * b + 3 * a * b**2 + b**3), ((a - b) ** 3, a**3 - 3 * a**2 * b + 3 * a * b**2 - b**3),
   ((a + b) ** 4, a**4 + 4 * a**3 * b + 6 * a**2 * b**2 + 4 * a * b**3 + b**4), ((x + 3) ** 2 - 9, x**2 + 6 * x), ((x + b / 2) ** 2 - (b / 2) ** 2, x**2 + b * x),
   ((x - 2) ** 2 + 3, x**2 - 4 * x + 7), ((a - b) * (a**2 + a * b + b**2), a**3 - b**3), ((a + b) * (a**2 - a * b + b**2), a**3 + b**3), cosa="4")
ug(*[((a - b) * sum(a ** (m - 1 - i) * b**i for i in range(m)), a**m - b**m) for m in range(2, 8)], cosa="4.7")
vero(98**2 == 10000 - 400 + 4 == 9604 and 47 * 53 == 2491 and all(sum(2**i for i in range(m)) == 2**m - 1 for m in range(1, 20)), "4 numeri")
# 5
ug((3 * x * (2 * x**2 - 3 * x + 1), 6 * x**3 - 9 * x**2 + 3 * x), cosa="5.1")
vero(div(2 * x**3 - 3 * x**2 + 4 * x + 5, x**2 - x + 2, x) == (2 * x - 1, -x + 7), "5.2")
ug(((x**2 - x + 2) * (2 * x - 1), 2 * x**3 - 3 * x**2 + 5 * x - 2), cosa="5.2 controllo")
vero(8 - 4 + 5 == 9 and -8 + 4 + 5 == 1 and div(x**3 - 2 * x + 5, x - 2, x)[1] == 9 and div(x**3 - 2 * x + 5, x + 2, x)[1] == 1, "5.4")
ug(((x - a) * (p * x**2 + q * x + r) + s, p * x**3 + (q - a * p) * x**2 + (r - a * q) * x + (s - a * r)), cosa="5.5")
vero(div(2 * x**3 - 7 * x**2 + 5, x - 3, x) == (2 * x**2 - x - 3, -4) and 54 - 63 + 5 == -4, "5.5 esempio")
# 6
ug((3 * x**2 * y * (2 * x - 3 * y + 1), 6 * x**3 * y - 9 * x**2 * y**2 + 3 * x**2 * y), ((x - 2) * (x**2 + 3), x**3 - 2 * x**2 + 3 * x - 6), ((2 * x + 5) * (2 * x - 5), 4 * x**2 - 25),
   ((x - 2) * (x**2 + 2 * x + 4), x**3 - 8), ((3 * x + 2) ** 2, 9 * x**2 + 12 * x + 4), ((x + 4) * (x - 2), (x + 1) ** 2 - 9), ((x + 5) * (x - 3), x**2 + 2 * x - 15),
   ((x - 2) * (x - 3), x**2 - 5 * x + 6), ((x + 3) * (2 * x + 1), 2 * x**2 + 7 * x + 3), ((x + 1) * (x - 2) * (x - 3), x**3 - 4 * x**2 + x + 6),
   ((2 * x - 1) * (x**2 + x + 1), 2 * x**3 + x**2 + x - 1), ((x**2 - 1) * (x**2 - 4), x**4 - 5 * x**2 + 4), ((x**2 + 1 + x) * (x**2 + 1 - x), x**4 + x**2 + 1),
   ((x**2 + 4) * (x**2 - 4), x**4 - 16), ((x + F(1, 2)) ** 2 + F(3, 4), x**2 + x + 1), cosa="6")
P = lambda v: v**3 - 4 * v**2 + v + 6
vero(P(1) == 4 and P(-1) == 0 and div(P(x), x + 1, x) == (x**2 - 5 * x + 6, 0) and div(2 * x**3 + x**2 + x - 1, x - F(1, 2), x) == (2 * x**2 + 2 * x + 2, 0), "6.6")
vero(all(irr(e) for e in (x**2 + 9, x**2 + x + 1, x**2 - 2, x**2 + 3, 9 * x**2 + 10 * x + 4)), "6.8 irriducibili")
vero(gcd(x**2 - 4, x**2 + 4 * x + 4) == x + 2 and expand(lcm(x**2 - 4, x**2 + 4 * x + 4) - (x + 2) ** 2 * (x - 2)) == 0, "6.9")
# errori
vero((16, 10) == ((1 + 3) ** 2, 1 + 9) and 2 * 2 + 3 * 4 == 16 and 5 * 8 == 40 and 9 + 3 == 12 and -27 + 21 + 6 == 0, "errori")
# esercizi
vero(-(-2) ** 2 + 3 * -2 + 5 == -5, "es 1")
ug((3 * x**2 * y - 5 * x**2 * y + x**2 * y, -x**2 * y), ((-2 * x * y**3) ** 3, -8 * x**3 * y**9), (-3 * x**2 * (-4 * x**2 * y**3), 12 * x**4 * y**3), cosa="es 3")
vero(gcd(8 * a**3 * b, 12 * a**2 * c) == 4 * a**2 and lcm(8 * a**3 * b, 12 * a**2 * c) == 24 * a**3 * b * c, "es 3d")
ug(((x**2 - 3 * x + 2) - (2 * x**2 - x - 5) + x * (x + 2), 7), cosa="es 4")
ug(((5 * x - 3) ** 2, 25 * x**2 - 30 * x + 9), ((x**2 + 4) * (x**2 - 4), x**4 - 16), ((2 * x + 1) ** 3, 8 * x**3 + 12 * x**2 + 6 * x + 1),
   ((x + y - 1) ** 2, x**2 + y**2 + 1 + 2 * x * y - 2 * x - 2 * y), cosa="es 5")
vero(div(x**4 - 3 * x**2 + x + 5, x**2 + 2 * x - 1, x) == (x**2 - 2 * x + 2, -5 * x + 7), "es 6")
ug((x**4 - 3 * x**2 + x + 5 - (x**4 + 2 * x**3 - x**2), -2 * x**3 - 2 * x**2 + x + 5), (-2 * x**3 - 2 * x**2 + x + 5 - (-2 * x**3 - 4 * x**2 + 2 * x), 2 * x**2 - x + 5), cosa="es 6 passi")
ug((5 * a**2 * b * (2 * a - 3 * b), 10 * a**3 * b - 15 * a**2 * b**2), ((3 * x + 7) * (3 * x - 7), 9 * x**2 - 49), ((x - 4) * (x + 3), x**2 - x - 12),
   ((x + 5) * (x**2 - 2), x**3 + 5 * x**2 - 2 * x - 10), ((4 * x - 3) ** 2, 16 * x**2 - 24 * x + 9), ((3 * x + 1) * (9 * x**2 - 3 * x + 1), 27 * x**3 + 1), cosa="es 7")
vero(irr(9 * x**2 - 3 * x + 1), "es 7f")
ug(((n + 3) ** 2 - n**2 - 9, 6 * n), (x * (x - 1) * (x - 2), x**3 - (3 * x**2 - 2 * x)), ((x + 4) * (x + 8) - x * (x + 4), 8 * x + 32), ((x - 5) ** 2 + 7, x**2 - 10 * x + 32), cosa="es 8-12")
vero(27 - 18 - 6 + 0 == 3 and 3 * 9 - 6 == 21 and solve(8 + 4 * k - 10 + 6, k) == [-1] and 3 + 7 == 10 and 9 + 49 == 58, "es 9, 11, 13")
ug(((x + 5) * (x - 2), x**2 + 3 * x - 10), ((3 * x - 2) * (2 * x + 1), 6 * x**2 - x - 2), ((x - 1) * (x + 3) * (x - 2), x**3 - 7 * x + 6), ((x - 1) * (x**2 + x - 6), x**3 - 7 * x + 6),
   ((2 * k + 3) ** 2 - (2 * k + 1) ** 2, 8 * (k + 1)), ((x**2 + 2 * x + 2) * (x**2 - 2 * x + 2), x**4 + 4), ((n - 1) ** 2 + 1, n**2 - 2 * n + 2), cosa="es 14-21")
vero([(2 * m + 1) for m in (1, 2)] == [3, 5] and all((7**m - 1) % 6 == 0 for m in range(1, 30)) and factorint(2**15 - 1) == {7: 1, 31: 1, 151: 1}, "es 18-20")
vero(not any(isprime(m**4 + 4) for m in range(2, 300)) and isprime(5), "es 21")
for m in range(1, 9):
    cf = Poly((x + 1) ** m, x).all_coeffs()
    assert sum(cf) == 2**m and sum(v * (-1) ** i for i, v in enumerate(cf)) == 0
vero(True, "es 19")
# verifica
vero(2 * 9 + 27 + 6 == 51, "v 1")
ug((-2 * a**3 * b * 4 * a**3 * b**2, (-2 * a**2 * b) ** 3), ((x - 4) ** 2 - (x + 3) * (x - 3), -8 * x + 25), ((2 * x - 1) ** 3, 8 * x**3 - 12 * x**2 + 6 * x - 1), ((x + 4) ** 2 - 6, x**2 + 8 * x + 10), cosa="v 2-6")
vero(div(x**3 - 2 * x**2 + 5, x + 1, x) == (x**2 - 3 * x + 3, 2) and solve(-8 + 2 * k + 2, k) == [3], "v 7-8")
ug((6 * a**2 * b * (2 * a - 3 * b), 12 * a**3 * b - 18 * a**2 * b**2), ((5 * x + 4) * (5 * x - 4), 25 * x**2 - 16), ((x + 6) * (x - 3), x**2 + 3 * x - 18),
   ((x + 3) * (x + 2) * (x - 2), x**3 + 3 * x**2 - 4 * x - 12), ((x + 1) * (x + 2) * (x - 3), x**3 - 7 * x - 6),
   ((n - 1) ** 2 + n**2 + (n + 1) ** 2, 3 * n**2 + 2), (n**2 + (n + 1) ** 2 + (n + 2) ** 2 - 2, 3 * (n**2 + 2 * n + 1)), (x * (x - 1) * (x + 1), x**3 - x), cosa="v 9-12")
print(f"Capitolo 2: {fatti} gruppi di risultati controllati, tutti corretti.")
