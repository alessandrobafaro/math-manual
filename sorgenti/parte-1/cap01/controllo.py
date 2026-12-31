#!/usr/bin/env python3
"""Controllo dei risultati del Capitolo 1. Si ferma con un errore se qualcosa nel testo è sbagliato."""
from itertools import combinations, product

from sympy import isprime

fatti = 0


def vero(cond, cosa):
    global fatti
    assert cond, cosa
    fatti += 1


def div(k):
    return {d for d in range(1, k + 1) if k % d == 0}


def parti(s):
    s = list(s)
    return [set(c) for r in range(len(s) + 1) for c in combinations(s, r)]


imp = lambda p, q: (not p) or q
B2 = list(product([True, False], repeat=2))
R = range(-300, 301)

# teoria
vero({3, 1, 2, 2} == {1, 2, 3} and {x for x in R if x * x < 10} == set(range(-3, 4)), "1.1")
vero(all(len(parti(range(k))) == 2**k for k in range(8)), "1.4")
vero(all(set() <= s for s in parti("abc")), "1.3 vuoto")
vero(18 + 14 - 6 == 26 and 30 - 26 == 4 and 12 + 6 + 8 == 26, "2.2")
M = lambda k: {x for x in R if x % k == 0}
vero(M(2) & M(3) == M(6) and M(4) & M(6) == M(12) != M(24), "2.3")
P3 = parti(range(4))
U = set(range(4))
vero(all(U - (a | b) == (U - a) & (U - b) and U - (a & b) == (U - a) | (U - b) for a in P3 for b in P3), "De Morgan")
vero(all(a & (b | c) == (a & b) | (a & c) for a in P3 for b in P3 for c in P3), "distributiva")
vero(all((not (p and q)) == ((not p) or (not q)) and (not (p or q)) == ((not p) and (not q)) for p, q in B2), "3.3")
vero(all((not (2 <= x / 4 < 5)) == (x / 4 < 2 or x / 4 >= 5) for x in R), "3.3 intervallo")
vero(all(imp(x % 4 == 0, x % 2 == 0) for x in R) and 6 % 2 == 0 and 6 % 4, "3.4")
vero(all(imp(p, q) == imp(not q, not p) and (not imp(p, q)) == (p and not q) for p, q in B2), "3.5")
vero({x for x in R if x * x == 9} == {3, -3} and {x for x in R if x * x == 5 * x} == {0, 5}, "3.6")
f = lambda k: k * k + k + 41
vero(all(isprime(f(k)) for k in range(40)) and f(40) == 1681 == 41 * 41 and f(0) == 41 and f(1) == 43 and f(2) == 47 and f(39) == 1601, "4.2")
# esercizi
A, B = div(12), div(18)
vero((A | B, A & B, A - B, B - A) == ({1, 2, 3, 4, 6, 9, 12, 18}, {1, 2, 3, 6}, {4, 12}, {9, 18}), "es1")
vero({x for x in range(100) if 2 * x + 1 < 10} == {0, 1, 2, 3, 4}, "es3")
vero(len(parti(range(5))) == 32, "es4")
vero(all(imp(x % 10 == 0, x % 5 == 0) for x in R) and 15 % 5 == 0 and 15 % 10, "es8")
vero(40 - 5 == 35 and 25 + 18 - 35 == 8 and 25 - 8 == 17 and 18 - 8 == 10 and 17 + 8 + 10 + 5 == 40, "es9")
vero(all((a & b == a) == (a <= b) and (a | b == a) == (b <= a) for a in P3 for b in P3), "es10")
vero(all(imp(x % 6 == 0, x % 2 == 0) for x in R) and 2 % 6 and all(imp(x > 0, x * x > 0) for x in R), "es13")
Z = range(-20, 21)
vero(all(any(x + y == 0 for y in Z) for x in Z) and not any(all(x + y == 0 for x in Z) for y in Z)
     and any(all(x * y == 0 for x in Z) for y in Z) and not any(2 * y == 1 for y in Z), "es15")
vero(all(imp(x * x % 2 == 0, x % 2 == 0) for x in R), "es17")
vero(sum("a" in s for s in parti("abcde")) == 16 and sum("a" in s and "b" not in s for s in parti("abcde")) == 8, "es19")
vero([(a, b) for a, b in B2 if a == ((not a) or (not b))] == [(True, False)], "es20")
vero(f(41) == 41 * 43 and 40 * 41 + 41 == 41 * 41, "es22")
# verifica
vero({x for x in R if x * x == 4} == {2, -2}, "v2")
vero(len(parti(range(6))) == 64 and sum(0 in s for s in parti(range(6))) == 32, "v3")
vero(32 + 15 - 12 == 35 and 50 - 35 == 15, "v4")
vero(all(imp(x % 9 == 0, x % 3 == 0) for x in R) and 6 % 3 == 0 and 6 % 9, "v7")
vero(12 % 6 == 0 and 12 % 4 == 0 and 12 % 24, "v8")
vero([imp(p, q) for p, q in B2] == [(not p) or q for p, q in B2] == [True, False, True, True], "v9")
# paragrafi aggiunti
from itertools import product as _p
vero(all(a & (b | c) == (a & b) | (a & c) and a | (b & c) == (a | b) & (a | c) and a | (a & b) == a and a - b == a & (U - b)
         and a ^ b == (a - b) | (b - a) == (a | b) - (a & b) and not (a - b) & (b - a) for a in P3 for b in P3 for c in P3), "2.5")
z = dict(a=30 - 10 - 8 + 3, b=25 - 10 - 7 + 3, c=20 - 8 - 7 + 3, ab=7, ac=5, bc=4, abc=3)
vero((z["a"], z["b"], z["c"]) == (15, 11, 8) and sum(z.values()) == 53 == 75 - 25 + 3 and 60 - 53 == 7, "2.6")
vero([(p or q) and not p for p, q in B2] == [False, False, True, False] and all(imp((p or q) and not p, q) and imp(p, q) == ((not p) or q) for p, q in B2), "3.7")
vero(all(imp(imp(p, q) and imp(q, r), imp(p, r)) for p, q, r in _p([True, False], repeat=3)), "3.9 catena")
vero(all(imp(imp(p, q) and p, q) and imp(imp(p, q) and not q, not p) for p, q in B2)
     and not all(imp(imp(p, q) and q, p) for p, q in B2) and not all(imp(imp(p, q) and not p, not q) for p, q in B2), "3.9")
vero(all((2 * a + 1 + 2 * b + 1) == 2 * (a + b + 1) for a in R for b in range(9)) and all((x * x + x) % 2 == 0 for x in R), "5.1 e 5.4")
vero(all(imp(x * x % 3 != 0, x % 3 != 0) for x in R), "5.2")
vero(2 * 3 * 5 * 7 * 11 * 13 + 1 == 30031 == 59 * 509 and isprime(59) and isprime(509), "5.3")
Q = [x / 4 for x in range(-60, 61)]
vero(all(((-1 < x <= 4) and (2 <= x < 6)) == (2 <= x <= 4) and ((-1 < x <= 4) or (2 <= x < 6)) == (-1 < x < 6)
         and ((-1 < x <= 4) and not (2 <= x < 6)) == (-1 < x < 2) and (not (-1 < x <= 4)) == (x <= -1 or x > 4) for x in Q), "es: intervalli")
vero(all(((-3 < x <= 7) and (2 <= x < 9)) == (2 <= x <= 7) and (not (-3 < x <= 7)) == (x <= -3 or x > 7) for x in Q), "verifica: intervalli")
vero((1 + 3) % 4 != 2 and all((6 * a + 4 * b) % 2 == 0 for a in range(-9, 9) for b in range(-9, 9)) and 15 % 6 and 20 % 3, "verifica: dimostrazione")
vero(all((1 <= x < 6 and 3 < x <= 8) == (3 < x < 6) and (not (2 <= x < 5)) == (x < 2 or x >= 5) for x in Q), "3.3 intervalli")
print(f"Capitolo 1: {fatti} gruppi di risultati controllati, tutti corretti.")
