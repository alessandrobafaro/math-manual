"""Figure del Capitolo 0. Ogni funzione restituisce un <svg> e si richiama nel testo con <!--FIG:nome-->."""
import math
from fractions import Fraction as F

from disegno import (Asse, arco, circle, frazione, freccia, graffa_o, graffa_v, line, n, path, punta,
                    rect, svg, text)


def linea_somma():
    a = Asse(-6, 6, 24, 336, 78)
    p = [punta("ls-a"), punta("ls-b", "arrowhead3"), a.disegna(1, range(-6, 7))]
    p.append(arco(a.X(2), a.X(5), 70, 34, "ls-a"))
    p.append(text((a.X(2) + a.X(5)) / 2, 44, "+ 3", "t2"))
    p.append(arco(a.X(2), a.X(-3), 70, 60, "ls-b", "arc3"))
    p.append(text((a.X(2) + a.X(-3)) / 2, 30, "− 5", "t3"))
    p += [circle(a.X(2), 78), circle(a.X(5), 78), circle(a.X(-3), 78)]
    return svg(360, 108, p, "Linea dei numeri da meno 6 a 6. Da 2, tre passi a destra portano a 5; "
                            "da 2, cinque passi a sinistra portano a meno 3.")


def differenza():
    a = Asse(-4, 5, 40, 320, 72)
    p = [punta("df-a"), a.disegna(1, range(-4, 6))]
    p.append(arco(a.X(-2), a.X(3), 64, 56, "df-a"))
    p.append(text((a.X(-2) + a.X(3)) / 2, 28, "+ 5", "t2"))
    p += [circle(a.X(-2), 72, cls="pt3"), circle(a.X(3), 72, cls="pt3")]
    return svg(360, 102, p, "Linea dei numeri. Per andare da meno 2 a 3 servono 5 passi verso destra.")


def distributiva():
    c, x0, y0 = 30, 70, 36
    p = [rect(x0, y0, 4 * c, 3 * c, "f1"), rect(x0 + 4 * c, y0, 2 * c, 3 * c, "f2")]
    d = "".join(f"M{x0 + k * c} {y0}v{3 * c}" for k in range(1, 6) if k != 4)
    d += "".join(f"M{x0} {y0 + k * c}h{6 * c}" for k in range(1, 3))
    p.append(path(d, "cells"))
    p += [text(x0 + 2 * c, 26, "4"), text(x0 + 5 * c, 26, "2"), text(x0 - 14, y0 + 1.5 * c + 5, "3")]
    p += [text(x0 + 2 * c, y0 + 1.5 * c + 6, "3 · 4", "big"), text(x0 + 5 * c, y0 + 1.5 * c + 6, "3 · 2", "big")]
    p += [graffa_o(x0, x0 + 6 * c, y0 + 3 * c + 6, 6), text(x0 + 3 * c, y0 + 3 * c + 28, "4 + 2")]
    return svg(320, 166, p, "Un rettangolo alto 3 e largo 4 più 2, diviso in due rettangoli: 3 per 4 e 3 per 2.")


def meno_per_meno():
    a = Asse(-7, 5, 30, 330, 96)
    p = [punta("mm-a"), a.disegna(1, range(-7, 6))]
    prodotti = [(3, "t1"), (2, "t1"), (1, "t1"), (0, ""), (-1, "t3"), (-2, "t3")]
    xs = []
    for i, (k, cls) in enumerate(prodotti):
        v = k * (-2)
        x = a.X(v)
        xs.append(x)
        primo = n(k) if k >= 0 else f"({n(k)})"
        p.append(text(x, 26 if i % 2 else 46, f"{primo}·(−2)", cls))
        p.append(circle(x, 96, cls="pt3" if k < 0 else "pt"))
    for x1, x2 in zip(xs, xs[1:]):
        p.append(arco(x1 + 2, x2 - 2, 88, 26, "mm-a"))
        p.append(text((x1 + x2) / 2, 68, "+2", "tiny"))
    return svg(360, 126, p, "Linea dei numeri con i prodotti 3 per meno 2, 2 per meno 2, 1 per meno 2, 0 per meno 2, "
                            "meno 1 per meno 2, meno 2 per meno 2: valgono meno 6, meno 4, meno 2, 0, 2, 4. "
                            "Ogni volta il risultato aumenta di 2.")


def mcd_piastrelle():
    u, x0, y0 = 14, 40, 32
    p = [rect(x0 + i * 6 * u, y0 + j * 6 * u, 6 * u, 6 * u, "f1") for i in range(3) for j in range(2)]
    d = "".join(f"M{x0 + k * u} {y0}v{12 * u}" for k in range(1, 18) if k % 6)
    d += "".join(f"M{x0} {y0 + k * u}h{18 * u}" for k in range(1, 12) if k % 6)
    p.append(path(d, "cells"))
    p += [text(x0 + 9 * u, 22, "18"), text(x0 - 16, y0 + 6 * u + 5, "12")]
    p.append(text(x0 + 3 * u, y0 + 3 * u + 6, "6 × 6", "big"))
    return svg(320, 214, p, "Un rettangolo 18 per 12 ricoperto esattamente da sei piastrelle quadrate di lato 6.")


def frazione_viste():
    x0, w = 40, 280
    p = [rect(x0 + k * w / 4, 24, w / 4, 34, "f1" if k < 3 else "f0") for k in range(4)]
    a = Asse(0, 1, x0, x0 + w, 112)
    p.append(a.disegna(F(1, 4)))
    p += [text(a.X(0), 136, "0"), text(a.X(1), 136, "1")]
    for k in (1, 2, 3):
        p.append(frazione(a.X(F(k, 4)), 134, k, 4, "t1" if k == 3 else ""))
    p.append(line(a.X(F(3, 4)), 58, a.X(F(3, 4)), 106, "guide"))
    p.append(circle(a.X(F(3, 4)), 112, cls="pt1"))
    return svg(360, 156, p, "Una barra divisa in 4 parti uguali con 3 parti colorate, e sotto la linea dei numeri "
                            "da 0 a 1 con il punto tre quarti allineato alla fine della parte colorata.")


def equivalenti():
    x0, w = 60, 270
    p = []
    for riga, (parti, prese) in enumerate([(2, 1), (4, 2), (6, 3)]):
        y = 14 + riga * 40
        p += [rect(x0 + k * w / parti, y, w / parti, 28, "f1" if k < prese else "f0") for k in range(parti)]
        p.append(frazione(30, y + 13, prese, parti))
    p.append(line(x0 + w / 2, 6, x0 + w / 2, 130, "guide"))
    return svg(360, 136, p, "Tre barre uguali: una divisa in 2 parti con 1 colorata, una in 4 con 2 colorate, "
                            "una in 6 con 3 colorate. La parte colorata è la stessa.")


def somma_frazioni():
    x0, w = 64, 270
    s = w / 6
    sesti = "".join(f"M{x0 + k * s} {{y}}v28" for k in range(1, 6))
    p = []
    p += [rect(x0, 14, w / 2, 28, "f1"), rect(x0 + w / 2, 14, w / 2, 28, "f0"), path(sesti.format(y=14), "cells")]
    p += [rect(x0, 54, w / 3, 28, "f2"), rect(x0 + w / 3, 54, w / 3, 28, "f0"), rect(x0 + 2 * w / 3, 54, w / 3, 28, "f0"),
          path(sesti.format(y=54), "cells")]
    p += [rect(x0 + k * s, 104, s, 28, "f1" if k < 3 else "f2" if k < 5 else "f0") for k in range(6)]
    p += [frazione(36, 27, 1, 2), frazione(36, 67, 1, 3), frazione(36, 117, 5, 6)]
    p += [text(14, 72, "+"), text(14, 122, "=")]
    return svg(360, 146, p, "Un mezzo e un terzo ridisegnati in sesti: un mezzo è 3 sesti, un terzo è 2 sesti. "
                            "Insieme fanno 5 sesti.")


def prodotto_frazioni():
    x0, y0, cw, ch = 90, 48, 40, 50
    p = []
    for r in range(3):
        for c in range(5):
            cls = "f0" if c == 4 else ("f1" if r < 2 else "f2")
            p.append(rect(x0 + c * cw, y0 + r * ch, cw, ch, cls))
    p += [graffa_o(x0, x0 + 4 * cw, 44, -6), frazione(x0 + 2 * cw, 16, 4, 5)]
    p += [graffa_v(x0 - 6, y0, y0 + 2 * ch, -6), frazione(x0 - 28, y0 + ch, 2, 3)]
    return svg(340, 212, p, "Un quadrato diviso in 5 colonne e 3 righe, 15 caselle. Quattro colonne sono colorate: "
                            "sono i quattro quinti. Di queste, le due righe in alto, 8 caselle, sono i due terzi dei quattro quinti.")


def divisione_frazioni():
    x0, s = 30, 50
    cls = ["f1", "f1", "f2", "f2", "f3", "f3"]
    p = [rect(x0 + k * s, 44, s, 34, cls[k]) for k in range(6)]
    p.append(line(x0 + 3 * s, 40, x0 + 3 * s, 82, "outline"))
    for g in range(3):
        p += [graffa_o(x0 + 2 * g * s + 3, x0 + 2 * (g + 1) * s - 3, 38, -6), frazione(x0 + (2 * g + 1) * s, 14, 2, 3)]
    p += [text(x0, 100, "0"), text(x0 + 3 * s, 100, "1"), text(x0 + 6 * s, 100, "2")]
    return svg(360, 108, p, "Una barra lunga 2, divisa in 6 terzi. I terzi sono raggruppati a due a due: "
                            "tre gruppi da due terzi.")


def decimali_zoom():
    dec1 = lambda v: n(float(v))
    dec2 = lambda v: f"{float(v):.2f}".replace(".", ",")
    su = Asse(0, 1, 30, 330, 34)
    giu = Asse(F(3, 10), F(4, 10), 30, 330, 118)
    p = [su.disegna(F(1, 10), [F(k, 10) for k in range(11)], dy=18, fmt=dec1)]
    p.append(line(su.X(F(3, 10)), 34, su.X(F(4, 10)), 34, "band"))
    p += [line(su.X(F(3, 10)), 60, 30, 110, "guide"), line(su.X(F(4, 10)), 60, 330, 110, "guide")]
    p.append(giu.disegna(F(1, 100), [F(k, 100) for k in range(30, 41)], dy=18, fmt=dec2))
    x = giu.X(F(37, 100))
    p += [circle(x, 118, cls="pt3"), text(x, 104, "0,37", "t3")]
    return svg(360, 146, p, "In alto la linea da 0 a 1 divisa in decimi. Il tratto tra 0,3 e 0,4 è ingrandito in basso "
                            "e diviso in centesimi: il punto 0,37 è il settimo centesimo dopo 0,3.")


def resti_ciclo():
    den, r = 7, 1
    resti, cifre = [], []
    while r not in resti:
        resti.append(r)
        cifra, r = divmod(10 * r, den)
        cifre.append(cifra)
    cx, cy, R, k = 180, 106, 68, len(resti)
    pos = [(cx + R * math.cos(math.radians(-90 + i * 360 / k)), cy + R * math.sin(math.radians(-90 + i * 360 / k)))
           for i in range(k)]
    p = [punta("rc-a")]
    for i in range(k):
        (x1, y1), (x2, y2) = pos[i], pos[(i + 1) % k]
        d = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        p.append(freccia(x1 + 19 * ux, y1 + 19 * uy, x2 - 19 * ux, y2 - 19 * uy, "rc-a"))
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dm = math.hypot(mx - cx, my - cy)
        p.append(text(mx + 17 * (mx - cx) / dm, my + 17 * (my - cy) / dm + 5, str(cifre[i]), "t2 big"))
    for i, (x, y) in enumerate(pos):
        p += [circle(x, y, 15, "f2" if i == 0 else "f1"), text(x, y + 5, str(resti[i]))]
    return svg(360, 212, p, "Il ciclo dei resti nella divisione 1 diviso 7: dal resto 1 si passa a 3, poi 2, 6, 4, 5 "
                            "e di nuovo 1. Sulle frecce le cifre del quoziente: 1, 4, 2, 8, 5, 7.")


def scala_potenze():
    valori = [(3, "8"), (2, "4"), (1, "2"), (0, "1"), (-1, "1/2"), (-2, "1/4")]
    p = [punta("sp-a")]
    for i, (e, v) in enumerate(valori):
        y = 10 + i * 38
        p.append(rect(90, y, 120, 28, "f1" if e > 0 else "f2"))
        p.append(f'<text x="150" y="{y + 19}" text-anchor="middle">2<tspan dy="-6" font-size="10">{n(e)}</tspan>'
                 f'<tspan dy="6"> = {v}</tspan></text>')
        if i < len(valori) - 1:
            p.append(path(f"M214 {y + 16} Q238 {y + 33} 214 {y + 50}", "arc", ' marker-end="url(#sp-a)"'))
            p.append(text(244, y + 38, ": 2", "t2", "start"))
    return svg(320, 244, p, "Una scala di potenze di 2: 2 alla terza uguale 8, 2 alla seconda uguale 4, 2 alla prima uguale 2, "
                            "2 alla zero uguale 1, 2 alla meno 1 uguale un mezzo, 2 alla meno 2 uguale un quarto. "
                            "Ogni gradino in discesa divide per 2.")


def doppia_linea():
    su = Asse(0, 6, 70, 330, 40)
    giu = Asse(0, 900, 70, 330, 96)
    p = [su.disegna(1, range(7), dy=-12), giu.disegna(150, range(0, 901, 150), dy=20)]
    p += [text(8, 44, "uova", "small", "start"), text(8, 100, "farina (g)", "small", "start")]
    for uova, cls in ((1, "guide"), (2, "guide"), (5, "guide")):
        p.append(line(su.X(uova), 40, giu.X(150 * uova), 96, cls))
        p += [circle(su.X(uova), 40, cls="pt1"), circle(giu.X(150 * uova), 96, cls="pt1")]
    return svg(360, 128, p, "Due linee parallele allineate: sopra le uova da 0 a 6, sotto i grammi di farina da 0 a 900. "
                            "1 uovo corrisponde a 150 grammi, 2 uova a 300, 5 uova a 750.")


def inversa():
    u, base_y = 9, 128
    p, x = [], 50
    for b, h in [(2, 12), (3, 8), (4, 6), (6, 4)]:
        p.append(rect(x, base_y - h * u, b * u, h * u, "f1"))
        d = "".join(f"M{x + k * u} {base_y - h * u}v{h * u}" for k in range(1, b))
        d += "".join(f"M{x} {base_y - k * u}h{b * u}" for k in range(1, h))
        p.append(path(d, "cells"))
        p.append(text(x + b * u / 2, base_y + 18, f"{b} × {h}"))
        x += b * u + 40
    return svg(360, 156, p, "Quattro rettangoli in scala, tutti di area 24: 2 per 12, 3 per 8, 4 per 6, 6 per 4. "
                            "Quando la base cresce, l'altezza cala.")


def griglia_percento():
    c, x0, y0 = 17, 95, 10
    p = [rect(x0 + col * c, y0 + r * c, c, c, "f1" if col * 10 + r < 37 else "f0") for col in range(10) for r in range(10)]
    return svg(360, 190, p, "Un quadrato diviso in 100 caselle, 37 delle quali colorate: tre colonne intere e 7 caselle della quarta.")


def aumento_sconto():
    k, x0, h = 2.2, 24, 26
    p = []
    p += [text(x0, 16, "Prezzo iniziale", "small", "start"), rect(x0, 22, 100 * k, h, "f0"),
          text(x0 + 100 * k + 60, 41, "100", "big", "start")]
    p += [text(x0, 68, "Dopo l'aumento del 20%", "small", "start"), rect(x0, 74, 100 * k, h, "f0"),
          rect(x0 + 100 * k, 74, 20 * k, h, "f1"), text(x0 + 110 * k, 92, "+20", "t1"),
          text(x0 + 100 * k + 60, 93, "120", "big", "start")]
    p += [text(x0, 120, "Dopo lo sconto del 20%", "small", "start"), rect(x0, 126, 96 * k, h, "f0"),
          rect(x0 + 96 * k, 126, 24 * k, h, "hole"), text(x0 + 108 * k, 144, "−24", "t3"),
          text(x0 + 100 * k + 60, 145, "96", "big", "start")]
    p.append(line(x0 + 100 * k, 18, x0 + 100 * k, 158, "guide"))
    return svg(360, 162, p, "Tre barre in scala. La prima vale 100. La seconda vale 120: 100 più un pezzo di 20. "
                            "La terza vale 96: dalla barra di 120 è stato tolto un pezzo di 24.")


def specchio():
    a = Asse(-6, 6, 24, 336, 74)
    p = [punta("sp-1"), punta("sp-2", "arrowhead3"), a.disegna(1, range(-6, 7))]
    p += [arco(a.X(2), a.X(-2), 66, 50, "sp-1"), arco(a.X(5), a.X(-5), 66, 112, "sp-2", "arc3")]
    p += [line(a.X(0), 12, a.X(0), 74, "guide")]
    p += [circle(a.X(2), 74, cls="pt1"), circle(a.X(-2), 74, cls="pt1"), circle(a.X(5), 74, cls="pt3"), circle(a.X(-5), 74, cls="pt3")]
    return svg(360, 100, p, "Linea dei numeri ribaltata intorno allo zero: 2 va in meno 2 e 5 va in meno 5. "
                            "2 sta a sinistra di 5, ma meno 2 sta a destra di meno 5.")


def resto(a=47, b=7):
    q, r = divmod(a, b)
    u, x0 = 6.6, 24
    p = [rect(x0 + k * b * u, 26, b * u, 30, "f1") for k in range(q)] + [rect(x0 + q * b * u, 26, r * u, 30, "f2")]
    p.append(path("".join(f"M{x0 + k * u:.1f} 26v30" for k in range(1, a) if k % b), "cells"))
    p += [text(x0 + (k + 0.5) * b * u, 18, b, "t1") for k in range(q)] + [text(x0 + (q * b + r / 2) * u, 18, r, "t2")]
    p += [text(x0, 74, 0, "small"), text(x0 + q * b * u, 74, q * b, "small"), text(x0 + a * u, 74, a, "small")]
    return svg(360, 82, p, f"Una barra di {a} caselle: {q} gruppi da {b} e un avanzo di {r}.")


def euclide(a=48, b=18):
    u, x0, y0 = 6.4, 26, 22
    p, x, y, w, h, i = [], x0, y0, a, b, 0
    while w and h:
        lato = min(w, h)
        p += [rect(x, y, lato * u, lato * u, ("f1", "f2", "f4")[min(i, 2)]), text(x + lato * u / 2, y + lato * u / 2 + 5, lato, "big")]
        if w >= h:
            x, w = x + lato * u, w - lato
        else:
            y, h = y + lato * u, h - lato
        prossimo = min(w, h) if w and h else 0
        if prossimo and prossimo != lato:
            i += 1
    p += [text(x0 + a * u / 2, 15, a), text(12, y0 + b * u / 2 + 5, b)]
    return svg(350, 146, p, "Un rettangolo 48 per 18 riempito con due quadrati di lato 18, uno di lato 12 e due di lato 6.")


def resto_del_resto():
    x0, w, h = 24, 312, 34
    p = [rect(x0, 24, w / 3, h, "f3"), rect(x0 + w / 3, 24, w / 6, h, "f2"), rect(x0 + w / 2, 24, w / 2, h, "f1")]
    p.append(path("".join(f"M{x0 + w * k / 6:.1f} 24v{h}" for k in range(1, 6)), "cells"))
    p += [text(x0 + w / 6, 46, "1ª spesa", "t3"), text(x0 + w * 5 / 12, 46, "2ª", "t2"), text(x0 + w * 3 / 4, 46, "60 €", "t1")]
    p += [graffa_o(x0 + w / 3, x0 + w, 64), text(x0 + w * 2 / 3, 86, "resto dopo la 1ª spesa: 2/3", "small"),
          text(x0 + w / 6, 86, "1/3", "small")]
    return svg(360, 94, p, "Una barra divisa in sesti. Due sesti sono la prima spesa, un sesto è la seconda, "
                           "cioè un quarto dei quattro sesti rimasti. Restano tre sesti, che valgono 60 euro.")


def metro_quadrato():
    c, x0, y0 = 16, 80, 24
    p = [rect(x0, y0, 10 * c, 10 * c, "f1"), rect(x0, y0 + 9 * c, 10 * c, c, "f2"), rect(x0, y0 + 9 * c, c, c, "f3")]
    p.append(path("".join(f"M{x0 + k * c} {y0}v{10 * c}M{x0} {y0 + k * c}h{10 * c}" for k in range(1, 10)), "cells"))
    p += [text(x0 + 5 * c, 16, "1 m = 10 dm"), text(x0 - 30, y0 + 5 * c + 5, "1 m"),
          text(x0 + c / 2, y0 + 10 * c + 17, "1 dm²", "t3"), text(x0 + 7 * c, y0 + 10 * c + 17, "una fila: 10 dm²", "t2")]
    return svg(320, 208, p, "Un quadrato di un metro di lato diviso in 10 file da 10 quadretti di un decimetro di lato: 100 quadretti.")


def quote(tot=1200, parti=(2, 3, 5)):
    x0, u = 24, 31.2
    p, x, uno = [], x0, tot // sum(parti)
    for k, cls in zip(parti, ("1", "2", "4")):
        p += [rect(x + j * u, 26, u, 34, "f" + cls) for j in range(k)]
        p += [text(x + k * u / 2, 17, f"{k} quote", "t" + cls), graffa_o(x + 2, x + k * u - 2, 64), text(x + k * u / 2, 88, f"{k * uno} €")]
        x += k * u
    return svg(360, 96, p, "Una barra di 10 quote uguali divisa in gruppi da 2, 3 e 5: 240, 360 e 600 euro.")


def interesse(c=1000, t=0.04, anni=30):
    x0, y0, w, h, vmax = 46, 186, 300, 162, 3500  # asse da zero
    X = lambda a: x0 + a * w / anni
    Y = lambda v: y0 - v * h / vmax
    p = [line(x0, Y(v), x0 + w, Y(v), "gridline") for v in range(500, 3501, 500)]
    p += [text(x0 - 6, Y(v) + 4, n(v), "small", "end") for v in range(0, 3501, 500)]
    p += [line(x0, y0, x0 + w, y0, "axis")] + [text(X(a), y0 + 16, a, "small") for a in range(0, anni + 1, 5)]
    p += [circle(X(a), Y(c * (1 + t * a)), 2.8, "pt1") for a in range(anni + 1)]
    p += [circle(X(a), Y(c * (1 + t) ** a), 2.8, "pt2") for a in range(anni + 1)]
    p += [text(X(23), Y(c * 1.04**23) - 14, "composto", "t2", "end"), text(X(24), Y(c * 1.96) + 22, "semplice", "t1", "start"),
          text(x0 + w, y0 + 30, "anni", "small", "end")]
    return svg(360, 220, p, "Capitale in euro negli anni. Con l'interesse semplice da 1000 a 2200 in 30 anni, su una linea retta. "
                            "Con quello composto da 1000 a circa 3243, su una curva che sale sempre più in fretta.")
