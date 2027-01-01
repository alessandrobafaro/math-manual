"""Figure del Capitolo 13. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi: z blu, il numero per cui si moltiplica (w, i) giallo, il risultato verde, le soluzioni e le radici rosse.
"""
from cmath import exp
from math import atan, cos, degrees, pi, sin, sqrt

from disegno import MENO, Piano, angolo_retto, arco_angolo, circle, freccia, graffa_o, graffa_v, line, path, poligono, punta, svg, text


def cis(t):
    return exp(1j * t)


class PC(Piano):
    """Piano complesso: i punti sono numeri complessi."""

    def fr(self, a, b, mid, cls="arc1"):
        a, b = complex(a), complex(b)
        return freccia(self.X(a.real), self.Y(a.imag), self.X(b.real), self.Y(b.imag), mid, cls)

    def seg(self, a, b, cls="guide"):
        a, b = complex(a), complex(b)
        return self.retta(a.real, a.imag, b.real, b.imag, cls)

    def pu(self, a, nome="", dx=8, dy=-8, cls="pt", ct="", anchor="start"):
        a = complex(a)
        return self.punto(a.real, a.imag, nome, dx, dy, cls, ct, anchor)

    def pol(self, punti, cls="f1"):
        return self.poligono([(complex(q).real, complex(q).imag) for q in punti], cls)

    def cerchio(self, c, r, cls="disco"):
        c = complex(c)
        return circle(self.X(c.real), self.Y(c.imag), r * self.u, cls)

    def linea(self, punti, cls="curve"):
        return path("M" + "L".join(f"{self.X(complex(q).real):.2f} {self.Y(complex(q).imag):.2f}" for q in punti), cls)

    def ax(self, mid, re=(), im=()):
        imm = [(v, ("" if abs(v) == 1 else str(abs(v))) + "i") for v in im]
        imm = [(v, (MENO if v < 0 else "") + e) for v, e in imm]
        return self.assi("Re", "Im", re, imm, mid=mid)


def gruppo(dx, dy, parti):
    return f'<g transform="translate({dx} {dy})">' + "".join(parti) + "</g>"


def cubica():
    p = Piano(-5, 5, -80, 80, u=32, uy=1.45)
    s = [p.griglia(1, 20), p.assi(tacche_x=(), tacche_y=(-60, -20, 20, 60), mid="cub"), p.curva(lambda x: x**3), p.curva(lambda x: 15 * x + 4, cls="curve2")]
    for x, e, dx, dy, a in [(-2 - sqrt(3), "−3,73", 0, -7, "middle"), (-2 + sqrt(3), "−0,27", -5, -7, "end"), (4, "4", 0, 17, "middle")]:
        if abs(x) > 1:
            s.append(p.retta(x, 0, x, x**3, "guide"))
        s += [p.punto(x, x**3, cls="pt3"), text(p.X(x) + dx, p.Y(0) + dy, e, "t3", a)]
    s += [p.scritta(2.75, 5, "y = x³", "t1", "start"), p.scritta(0.25, 66, "y = 15x + 4", "t2", "start")]
    return svg(p.w, p.h, s, "Grafico di y uguale x al cubo e della retta y uguale 15x più 4. Si incontrano in tre punti, con x circa −3,73, circa −0,27 e 4.")


def somma():
    p, z, w = PC(-1, 5, -1, 4, u=48), 3 + 1j, 1 + 2j
    s = [punta("so1", "arrowhead1"), punta("so2"), punta("so4", "arrowhead4"), p.griglia(), p.ax("so0", (1, 2, 3, 4), (1, 2, 3)),
         p.seg(w, z + w, "guide"), p.fr(z, z + w, "so2", "arc"), p.fr(0, z, "so1"), p.fr(0, w, "so2", "arc"), p.fr(0, z + w, "so4", "arc4"),
         p.scritta(3, 1, "z = 3 + i", "t1", "start", 8, 14), p.scritta(1, 2, "w = 1 + 2i", "t2", "middle", -8, -16), p.scritta(4, 3, "z + w = 4 + 3i", "t4", "middle", 0, -10),
         p.scritta(3.5, 2, "w", "t2", "start", 9, 4)]
    return svg(p.w, p.h, s, "Piano complesso con le frecce z = 3 + i e w = 1 + 2i. La freccia w, spostata in fondo a z, arriva in z + w = 4 + 3i.")


def simmetrie():
    p, z = PC(-4, 4, -3, 3, u=42), 3 + 2j
    g = degrees(atan(2 / 3))
    s = [punta("si1", "arrowhead1"), punta("si2"), p.griglia(), p.ax("si0"), p.seg(z, z.conjugate()), p.fr(0, z, "si1"), p.fr(0, -z, "si1"), p.fr(0, z.conjugate(), "si1"),
         p.pu(z, "z", cls="pt1", ct="t1"), p.pu(-z, "−z", -8, 16, "pt1", "t1", "end"), p.pu(z.conjugate(), "z̄", 8, 14, "pt1", "t1"),
         arco_angolo(p.X(0), p.Y(0), 34, g, g + 180, "arc"), p.scritta(-0.75, 0.75, "mezzo giro", "t2", "end"), p.scritta(1.6, 1.07, "|z|", "t1", "end", -3, -8),
         p.scritta(2.3, 0, "a", "", "middle", 0, 16), p.scritta(3, 1, "b", "", "start", 7, 4)]
    return svg(p.w, p.h, s, "Il punto z = a + bi, il suo opposto dalla parte opposta dell'origine e il suo coniugato, riflesso rispetto all'asse reale.")


def polare():
    p, z = PC(-0.7, 4.4, -0.7, 3.1, u=66), 3.2 + 2.4j
    X, Y = p.X, p.Y
    s = [punta("po1", "arrowhead1"), p.ax("po0"), p.seg(z.real, z, "guide"), p.fr(0, z, "po1"), p.pu(z, "z", cls="pt1", ct="t1"),
         arco_angolo(X(0), Y(0), 44, 0, degrees(atan(0.75)), "arc", "θ", "t2", 58), angolo_retto(X(3.2), Y(0), 90),
         p.scritta(1.6, 1.2, "r", "t1", "middle", -8, -8), graffa_o(X(0), X(3.2), Y(0) + 8), p.scritta(1.6, 0, "a = r cos θ", "", "middle", 0, 32),
         graffa_v(X(3.2) + 8, Y(0), Y(2.4)), p.scritta(3.2, 1.2, "b = r sin θ", "", "start", 20, 5)]
    return svg(p.w + 34, p.h, s, "Triangolo rettangolo con vertici 0, a e z. L'ipotenusa è r, l'angolo in 0 è θ, i cateti sono r cos θ e r sin θ.")


def quarto_di_giro():
    p, z = PC(-4, 4, -4, 4, u=38), 3 + 1j
    g = degrees(atan(1 / 3))
    s = [punta("qg1", "arrowhead1"), punta("qg4", "arrowhead4"), punta("qg2"), p.griglia(), p.ax("qg0")]
    nomi = [("z = 3 + i", 6, -9, "t1", "middle"), ("iz = −1 + 3i", -8, -8, "t4", "middle"), ("i²z = −3 − i", -4, 18, "t4", "middle"), ("i³z = 1 − 3i", 9, 16, "t4", "start")]
    for k, (e, dx, dy, ct, a) in enumerate(nomi):
        q = z * 1j**k
        s += [p.fr(0, q, "qg4" if k else "qg1", "arc4" if k else "arc1"), p.scritta(q.real, q.imag, e, ct, a, dx, dy)]
        if k < 3:
            a1, a2 = g + 90 * k + 5, g + 90 * k + 85
            r = 46
            P = lambda t: (p.X(0) + r * cos(t * pi / 180), p.Y(0) - r * sin(t * pi / 180))
            (xa, ya), (xb, yb) = P(a1), P(a2)
            s.append(path(f"M{xa:.1f} {ya:.1f}A{r} {r} 0 0 0 {xb:.1f} {yb:.1f}", "arc", ' marker-end="url(#qg2)"'))
            xm, ym = (p.X(0) + 62 * cos((a1 + a2) * pi / 360), p.Y(0) - 62 * sin((a1 + a2) * pi / 360))
            s.append(text(xm, ym + 4, "· i", "t2"))
    return svg(p.w, p.h, s, "La freccia z = 3 + i e le frecce iz, i²z e i³z: a ogni moltiplicazione per i la freccia gira di un quarto di giro.")


def prodotto():
    p, z, w = PC(-1, 5, -1, 7, u=40), 2 + 2j, 2 + 1j
    s = [punta("pr1", "arrowhead1"), punta("pr2"), punta("pr4", "arrowhead4"), p.griglia(), p.ax("pr0", (2, 4), (2, 4, 6)),
         p.pol([0, 2, w], "f2"), p.pol([0, 2 * z, w * z], "f2"),
         angolo_retto(p.X(2), p.Y(0), 90), angolo_retto(p.X(4), p.Y(4), 135),
         p.fr(0, 2 * z, "pr1"), p.fr(2 * z, w * z, "pr1"), p.fr(0, w * z, "pr4", "arc4"), p.fr(0, w, "pr2", "arc"), p.pu(z, "z", 8, 12, "pt1", "t1"),
         p.scritta(2, 1, "w = 2 + i", "t2", "start", 8, 2), p.scritta(4, 4, "2z", "t1", "start", 8, 6), p.scritta(3, 5, "iz", "t1", "start", 6, -6),
         p.scritta(2, 6, "wz = 2 + 6i", "t4", "middle", 14, -10)]
    return svg(p.w, p.h, s, "Il triangolo rettangolo di w, con cateti 2 e 1, e lo stesso triangolo ingrandito e appoggiato sulla freccia z: i cateti sono 2z e iz, l'ipotenusa è wz.")


def spirale():
    p, z = PC(-5, 3, -5, 3, u=38), 1 + 1j
    Q = [z**k for k in range(6)]
    s = [p.griglia(), p.ax("sp0")]
    for a, b in zip(Q, Q[1:]):
        s += [p.pol([0, a, b], "lieve"), p.seg(0, b, "tick")]
    s.append(p.linea(Q, "curve4"))
    for q, e, dx, dy, a in zip(Q, ["1", "z = 1 + i", "z² = 2i", "z³ = −2 + 2i", "z⁴ = −4", "z⁵ = −4 − 4i"], [6, 8, 7, 4, -7, 14], [16, 2, -8, -9, -8, 18],
                               ["start", "start", "start", "middle", "end", "middle"]):
        s.append(p.pu(q, e, dx, dy, "pt1" if e.startswith("z =") else "pt4", "t1" if e.startswith("z =") else "t4", a))
    return svg(p.w, p.h, s, "Le potenze di 1 + i: 1, 1 + i, 2i, −2 + 2i, −4, −4 − 4i. Ognuna è la precedente girata di 45 gradi e allungata di radice di 2; insieme formano una spirale.")


def radici_cubiche():
    p = PC(-3, 3, -3, 3, u=48)
    R = [2 * cis(pi / 6 + 2 * k * pi / 3) for k in range(3)]
    X0, Y0 = p.X(0), p.Y(0)
    s = [p.griglia(), p.cerchio(0, 2), p.pol(R, "f3"), p.ax("rc0", (), ())]
    s += [p.seg(0, q, "tick") for q in R]
    s += [arco_angolo(X0, Y0, 34, 0, 30, "arc", "π/6", "t2", 50), arco_angolo(X0, Y0, 111, 40, 140, "arc4"), p.scritta(0.12, 2.48, "⅓ di giro", "t4", "start")]
    s += [p.pu(R[0], "√3 + i", 8, -6, "pt3", "t3"), p.pu(R[1], "−√3 + i", -8, -6, "pt3", "t3", "end"), p.pu(R[2], "−2i", 8, 16, "pt3", "t3"), p.scritta(2, 0, "2", "small", "start", 5, 14)]
    return svg(p.w, p.h, s, "Circonferenza di raggio 2 con le tre radici cubiche di 8i ai vertici di un triangolo equilatero: agli angoli di 30, 150 e 270 gradi.")


def poligoni():
    r, s = 44, []
    for j, n in enumerate((3, 4, 5, 6)):
        cx, cy = 62 + j * 118, 64
        P = [(cx + r * cos(2 * pi * k / n), cy - r * sin(2 * pi * k / n)) for k in range(n)]
        s += [circle(cx, cy, r, "disco"), poligono(P, "f3"), line(cx - r - 8, cy, cx + r + 8, cy, "tick"), line(cx, cy - r - 8, cx, cy + r + 8, "tick")]
        s += [circle(x, y, 3.6, "pt3") for x, y in P]
        s += [text(cx + r + 6, cy - 6, "1", "small", "start"), text(cx, cy + r + 26, f"zⁿ = 1, n = {n}")]
    return svg(478, 142, s, "Le radici terze, quarte, quinte e seste di 1, ai vertici di un triangolo, un quadrato, un pentagono e un esagono regolari. Un vertice è sempre in 1.")


def capitale():
    p = PC(-2.6, 1.5, -0.3, 2.1, u=90)
    s = [punta("ca2"), p.ax("ca0"), p.linea([cis(pi * k / 60) for k in range(61)], "guide")]
    for n, cls, ct, dx, dy, a in [(5, "curve", "t1", 0, 18, "middle"), (10, "curve2", "t2", -5, -7, "end"), (40, "curve4", "t4", -5, 16, "end")]:
        Q = [(1 + 1j * pi / n) ** k for k in range(n + 1)]
        s.append(p.linea(Q, cls))
        s += [circle(p.X(q.real), p.Y(q.imag), 2.2, {"t1": "pt1", "t2": "pt2"}[ct]) for q in Q] if n < 40 else [p.pu(Q[-1], cls="pt4")]
        s.append(p.scritta(Q[-1].real, Q[-1].imag, f"n = {n}", ct, a, dx, dy))
    s += [p.pu(1, "1", 6, 16), p.pu(-1, "−1", 4, 17), p.scritta(0, 0, "0", "small", "end", -5, 14)]
    return svg(p.w, p.h, s, "Tre spezzate che partono da 1 e girano intorno all'origine, con 5, 10 e 40 passi perpendicolari alla freccia. Più i passi sono piccoli, più la spezzata si avvicina alla semicirconferenza che arriva in −1.")


def ribaltata():
    p = Piano(-0.5, 6.6, -3, 9, u=24, uy=18)
    s = [p.assi(tacche_x=(3,), tacche_y=(4,), mid="ri0"), p.retta(3, 0, 3, 4, "guide"), p.retta(0, 4, 3, 4, "guide"), p.curva(lambda x: (x - 3) ** 2 + 4),
         p.curva(lambda x: 4 - (x - 3) ** 2, cls="curve2 tratt"), p.punto(1, 0, "1", -7, -5, "pt2", "t2", "end"), p.punto(5, 0, "5", 7, -5, "pt2", "t2"),
         p.scritta(3, 9, "y = x² − 6x + 13", "t1", "middle", 0, -8), p.scritta(3, -3, "ribaltata", "t2", "middle", 0, 16)]
    q = PC(-0.5, 6.6, -3, 3, u=24)
    X, Y = q.X(3), q.Y(0)
    A = lambda g1, g2, r=48: path(f"M{X + r * cos(g1 * pi / 180):.1f} {Y - r * sin(g1 * pi / 180):.1f}A{r} {r} 0 0 0 {X + r * cos(g2 * pi / 180):.1f} {Y - r * sin(g2 * pi / 180):.1f}", "arc", ' marker-end="url(#ri2)"')
    t = [punta("ri2"), q.griglia(), q.ax("ri1", (), (-2, 2)), q.scritta(3, 0, "3", "small", "start", 5, 14), q.seg(3 - 2j, 3 + 2j, "guide"), A(6, 82), A(186, 262),
         q.pu(1, "1", -7, -5, "pt2", "t2", "end"), q.pu(5, "5", 7, -5, "pt2", "t2"), q.pu(3 + 2j, "3 + 2i", 0, -9, "pt3", "t3", "middle"), q.pu(3 - 2j, "3 − 2i", 0, 19, "pt3", "t3", "middle")]
    return svg(p.w * 2, p.h, [gruppo(0, 0, s), gruppo(p.w, 42, t)], "A sinistra la parabola y = x² − 6x + 13, che non tocca l'asse, e la stessa ribaltata intorno al vertice, che lo taglia in 1 e 5. "
               "A destra il piano complesso: 1 e 5, girati di un quarto di giro intorno a 3, danno 3 + 2i e 3 − 2i.")


def giri():
    p = PC(-3, 9, -5, 5, u=30)
    P = lambda z: z * z + z + 2
    s = [p.griglia(), p.ax("gi0")]
    for R, cls in [(2, "curve"), (sqrt(2), "curve3"), (0.6, "curve4")]:
        s.append(p.linea([P(R * cis(2 * pi * k / 240)) for k in range(241)], cls))
    s += [p.pu(0, "0", -8, 16, anchor="end"), p.scritta(6.9, 4, "R = 2", "t1", "start"), p.scritta(5.55, 1, "R = 1,41", "t3", "start"), p.scritta(2.55, 0.85, "0,6", "t4", "start"), p.pu(2, "2", 5, 14)]
    return svg(p.w, p.h, s, "Le curve descritte da P(z) quando z percorre circonferenze di raggio 0,6, radice di 2 e 2. La prima non gira intorno a 0, la seconda passa per 0, la terza gli gira intorno due volte.")


def coppie():
    p = PC(-2.6, 2.6, -1.9, 1.7, u=62)
    s = [p.ax("co0"), p.cerchio(0, sqrt(2))]
    for a, f in ((-1, "x² + 2x + 2"), (1, "x² − 2x + 2")):
        s += [p.seg(a + 1j, a - 1j, "arc3"), p.pu(a + 1j, ("−1" if a < 0 else "1") + " + i", 9 * a, -8, "pt3", "t3", "end" if a < 0 else "start"),
              p.pu(a - 1j, ("−1" if a < 0 else "1") + " − i", 9 * a, 16, "pt3", "t3", "end" if a < 0 else "start"), p.scritta(a * 1.55, -1.9, f, "", "middle", 0, 12)]
    return svg(p.w, p.h, s, "Le quattro radici di x⁴ + 4 ai vertici di un quadrato. Ogni radice sopra l'asse reale sta in verticale con la sua coniugata; le due coppie danno i fattori x² + 2x + 2 e x² − 2x + 2.")


def luoghi():
    p = PC(-2, 4, -2.4, 3, u=30)
    c, r = 2 + 1j, 1.5
    a = c + r * cis(2.3)
    s = [p.griglia(), p.cerchio(c, r, "f1"), p.ax("lu0"), p.seg(c, a, "tick"), p.pu(c, "2 + i", 6, 14, "pt"), p.pu(a, "z", -6, -5, "pt1", "t1", "end"), p.scritta(1, -2.4, "|z − (2 + i)| ≤ 1,5", "", "middle", 0, 21)]
    q = PC(-2, 4, -2.4, 3, u=30)
    A, B, z = 3 + 1j, -1 - 1j, 0 + 2j
    t = [q.griglia(), q.ax("lu1"), q.seg(A, B, "guide"), q.retta(-0.5, 3, 2.2, -2.4, "curve"), q.seg(z, A, "tick"), q.seg(z, B, "tick"),
         angolo_retto(q.X(1), q.Y(0), degrees(atan(0.5)), 8),
         q.pu(A, "3 + i", 7, -6, "pt"), q.pu(B, "−1 − i", -2, 17, "pt", "", "middle"), q.pu(z, "z", 9, -3, "pt1", "t1"), q.scritta(1, -2.4, "|z − (3 + i)| = |z − (−1 − i)|", "", "middle", 0, 21)]
    return svg(p.w * 2 - 4, p.h, [gruppo(0, 0, s), gruppo(p.w - 4, 0, t)], "A sinistra il cerchio di centro 2 + i e raggio 1,5. A destra l'asse del segmento tra 3 + i e −1 − i: ogni suo punto z ha la stessa distanza dai due estremi.")


def tre_soluzioni():
    p = PC(-4.4, 4.6, -2.7, 2.7, u=42)
    U = [(2 + 1j) * cis(2 * k * pi / 3) for k in range(3)]
    s = [p.cerchio(0, sqrt(5)), p.pol(U, "f1"), p.ax("ts0")]
    s += [p.seg(u, u.conjugate(), "guide") for u in U]
    s += [p.vuoto(u.real, -u.imag) for u in U]
    s += [p.pu(U[0], "u₀ = 2 + i", 8, -7, "pt1", "t1"), p.pu(U[1], "u₁", -8, -7, "pt1", "t1", "end"), p.pu(U[2], "u₂", -9, 16, "pt1", "t1", "end")]
    for u, e, dx, a in zip(U, ["4", "−3,73", "−0,27"], [0, 0, -4], ["middle", "middle", "end"]):
        s += [p.pu(2 * u.real, cls="pt3"), p.scritta(2 * u.real, 0, e, "t3", a, dx, -9)]
    return svg(p.w, p.h, s, "Le tre radici cubiche di 2 + 11i ai vertici di un triangolo equilatero, con le loro coniugate. Le soluzioni dell'equazione, 4, −3,73 e −0,27, sono sull'asse reale, al doppio dell'ascissa di ciascuna.")


def due_quadrati():
    p, b, c = PC(-3.2, 4.8, -4.3, 3.9, u=36, margine=16), 4 + 0.5j, 1 + 2.6j
    e, f = -1j * b, 1j * c
    s = [p.pol([0, b, b + e, e], "f0"), p.pol([0, c, c + f, f], "f0"), p.pol([0, b, c], "f1"), p.seg(b, f, "curve3"), p.seg(c, e, "curve4")]
    s += [p.pu(0, "A", -9, 14, anchor="end"), p.pu(b, "B", 9, 4), p.pu(c, "C", 8, -5), p.pu(e, "D", -9, 6, anchor="end"), p.pu(f, "E", -9, 6, anchor="end")]
    return svg(p.w, p.h, s, "Un triangolo ABC con un quadrato costruito all'esterno su AB e uno su AC. D è il vertice del primo quadrato vicino ad A, E quello del secondo. I segmenti BE e CD si incrociano ad angolo retto.")
