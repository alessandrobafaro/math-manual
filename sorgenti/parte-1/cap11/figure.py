"""Figure del Capitolo 11. Ogni funzione restituisce un <svg>; nel testo si richiama con <!--FIG:nome-->.

Colori fissi: esponenziale con base maggiore di 1 blu f1, logaritmo verde f4, base tra 0 e 1 rosso f3,
termini di confronto, passi e insiemi delle soluzioni giallo f2.
"""
from math import e, exp, log, log2, log10

from disegno import Piano, circle, freccia, graffa_o, line, n, punta, rect, svg, text


def g(dx, parti, dy=0):
    return f'<g transform="translate({dx},{dy})">' + "".join(parti) + "</g>"


def esp(b, s="x"):
    """Scritta b elevato a s, con l'esponente in alto."""
    return f'{b}<tspan dy="-5" font-size="10">{s}</tspan>'


def banda(p, a, b):
    return p.retta(a, 0, b, 0, "band")


def raddoppi():
    u, x0, y0, w = 10, 30, 190, 40
    p = []
    for k in range(5):
        x, h = x0 + k * 56, 2**k * u
        if k:
            p += [rect(x, y0 - h / 2, w, h / 2, "f1"), rect(x, y0 - h, w, h / 2, "f2")]
        else:
            p.append(rect(x, y0 - h, w, h, "f1"))
        p += [text(x + w / 2, y0 - h - 7, 2**k, "big"), text(x + w / 2, y0 + 17, k, "small")]
    p += [line(x0 - 10, y0, x0 + 4 * 56 + w + 10, y0, "axis"), text(x0 + 4 * 56 + w + 10, y0 + 32, "ore", "small", "end")]
    return svg(310, 230, p, "Colonne alte 1, 2, 4, 8, 16. Ogni colonna è fatta di due metà uguali: quella blu è alta come la colonna precedente, quella gialla è l'aumento.")


def infittire():
    parti, x = [], 0
    for k, (den, nome) in enumerate([(1, "passo 1"), (2, "passo 1/2"), (8, "passo 1/8")]):
        p = Piano(-2, 3, 0, 8, u=20, uy=17, margine=22)
        q = [p.griglia(1, 2), p.assi(tacche_x=(-2, 1, 3) if k == 0 else (1, 3), tacche_y=(4, 8), mid=f"inf-{k}")]
        q += [circle(p.X(i / den), p.Y(2 ** (i / den)), 3.4 if den < 8 else 2.3, "pt1") for i in range(-2 * den, 3 * den + 1)]
        q.append(text(p.X(0.5), p.h + 12, nome))
        parti.append(g(x, q))
        x += p.w + 8
    return svg(x - 8, p.h + 18, parti, "I punti del grafico di 2 alla x con passo 1, poi 1/2, poi 1/8: si infittiscono lungo la stessa curva.")


def grafici_esp():
    p = Piano(-3, 3, 0, 8, u=54, uy=27)
    q = [p.griglia(), p.assi(tacche_x=(-3, -2, -1, 1, 2, 3), tacche_y=(2, 4, 8), mid="ge-1"),
         p.curva(lambda x: 3**x, cls="curve tratt"), p.curva(lambda x: 2**x), p.curva(lambda x: 0.5**x, cls="curve3"),
         p.punto(0, 1), p.punto(1, 2, cls="pt1"), p.punto(1, 3, cls="pt1"), p.punto(1, 0.5, cls="pt3")]
    q += [p.scritta(2.55, 4.5, esp(2), "t1", "start"), p.scritta(1.35, 6.6, esp(3), "t1", "end"),
          p.scritta(-2.2, 6.6, f'(1/2)<tspan dy="-5" font-size="10">x</tspan>', "t3", "start")]
    return svg(p.w, p.h, q, "Grafici di 2 alla x e 3 alla x, crescenti, e di un mezzo alla x, decrescente. Passano tutti per il punto (0, 1).")


def esp_potenza():
    p = Piano(0, 6, 0, 36, u=56, uy=7.2)
    q = [p.griglia(1, 4), p.assi(tacche_x=(1, 2, 3, 4, 5, 6), tacche_y=(4, 16, 32), mid="ep-1"),
         p.curva(lambda x: x * x, cls="curve2"), p.curva(lambda x: 2**x), p.punto(2, 4), p.punto(4, 16)]
    q += [p.scritta(4.72, 31, esp(2), "t1", "end"), p.scritta(5.55, 26.5, "x²", "t2", "start")]
    return svg(p.w, p.h, q, "Grafici di 2 alla x e di x al quadrato: si incontrano per x uguale a 2 e a 4, poi 2 alla x sta sopra.")


def raddoppio():
    T = log(2) / log(1.07)
    p = Piano(0, 32, 0, 9, u=10.4, uy=26, margine=34)
    f = lambda t: 1.07**t
    q = [p.assi("t", "", tacche_x=(10, 20, 30), tacche_y=((1, "C"), (2, "2C"), (4, "4C"), (8, "8C")), mid="ra-1"), p.curva(f)]
    for k in range(3):
        a, b = k * T, (k + 1) * T
        q += [p.retta(a, f(a), b, f(a), "arc"), p.retta(b, f(a), b, f(b), "arc"),
              p.scritta((a + b) / 2, f(a), "T", "t2", dy=-5 if k else 15), p.scritta(b, (f(a) + f(b)) / 2, "× 2", "t2", "start", 6, 4)]
    q += [p.punto(k * T, 2**k) for k in range(4)] + [p.scritta(32, 0, "anni", "small", "end", dy=29)]
    return svg(p.w, p.h, q, "Curva esponenziale con tre gradini larghi T, circa 10,2 anni: l'altezza passa da C a 2C, da 2C a 4C, da 4C a 8C.")


def spezzate():
    p = Piano(0, 1, 1, 2.8, u=270, uy=150)
    q = [p.assi("", "€", tacche_x=((0, "0"), (0.5, "1/2"), (1, "1")), tacche_y=((1.5, "1,5"), (2, "2"), (2.5, "2,5")), mid="sp-1"), p.curva(exp)]
    for m in (1, 2, 4):
        pt = [(i / m, (1 + 1 / m) ** i) for i in range(m + 1)]
        q += [p.retta(*pt[i], *pt[i + 1], "curve2") for i in range(m)] + [p.punto(*c, cls="pt2") for c in pt[1:]]
        v = pt[-1][1]
        q.append(p.scritta(1, v, f"{m} accredit{'o' if m == 1 else 'i'}: {n(round(v, 2))}", "t2", "start", 9, 4))
    q += [p.scritta(1, 1, "anni", "small", "start", 16, 17), p.punto(1, e, cls="pt1"), p.punto(0, 1), p.scritta(1, e, "di continuo: 2,718…", "t1", "start", 9, 2)]
    return svg(p.w + 118, p.h, q, "Tre spezzate che partono da 1 e dopo un anno arrivano a 2, a 2,25 e a 2,44; sopra, la curva limite, che arriva a circa 2,718.")


def pendenza():
    u = 82
    s = Piano(-1.15, 1.15, 0, 3.1, u=u, margine=20)
    r = lambda p, a, b: p.retta(a, 1 + a, b, 1 + b, "curve2")
    q = [s.assi(tacche_x=(-1, 1), tacche_y=(2, 3), mid="pe-1"), r(s, -1, 1.15)]
    q += [s.curva(lambda x, b=b: b**x, cls=c) for b, c in ((2, "curve tratt"), (3, "curve tratt"), (e, "curve"))]
    q += [s.punto(0, 1), rect(s.X(-0.11), s.Y(1.11), 0.22 * u, 0.22 * u, "outline")]
    a, h = 0.11, 10 * u
    d = Piano(-a, a, 1 - a, 1 + a, u=h, margine=8)
    z = [rect(d.X(-a), d.Y(1 + a), 2 * a * h, 2 * a * h, "f0"), r(d, -a, a)]
    z += [d.curva(lambda x, b=b: b**x, cls=c) for b, c in ((2, "curve tratt"), (3, "curve tratt"), (e, "curve"))]
    z += [d.punto(0, 1), d.scritta(a, 2**a, esp(2), "t1", "start", 6, 7), d.scritta(a, e**a, esp("e"), "t1", "start", 6, 6), d.scritta(a, 3**a, esp(3), "t1", "start", 6, 0)]
    yz = (s.h - d.h) / 2
    lega = [line(s.X(0.11), s.Y(1.11), s.w + 22 + d.X(-a), yz + d.Y(1 + a), "guide"), line(s.X(0.11), s.Y(0.89), s.w + 22 + d.X(-a), yz + d.Y(1 - a), "guide")]
    et = [s.scritta(0.97, 3.05, esp(3), "t1", "end"), s.scritta(1.0, 1.5, esp(2), "t1")]
    return svg(s.w + 22 + d.w + 22, s.h, lega + [g(0, q + et), g(s.w + 22, z, yz)],
               "A sinistra 2 alla x, e alla x, 3 alla x e la retta 1 più x, tutte per il punto (0, 1). A destra l'ingrandimento vicino a quel punto: la retta coincide quasi con e alla x.")


def tangenti():
    p = Piano(-1.6, 2.35, 0, 8, u=84, uy=32)
    q = [p.assi(tacche_x=(-1, 1, 2), tacche_y=((e, "e"), (e * e, "e²")), mid="ta-1"), p.scritta(0, 1, "1", "small", "end", -7, -8)]
    for k, a in enumerate((0, 1, 2)):
        y = exp(a)
        q += [p.poligono([(a - 1, 0), (a, 0), (a, y)], "f2"), p.retta(a - 1, 0, a + 0.3 / (1 + 2 * k), y + 0.3 * y / (1 + 2 * k), "arc")]
        q.append(p.scritta(a - 0.5, 0, "1", "t2", dy=-4 if k else -3))
    q += [p.curva(exp)] + [p.punto(a, exp(a), cls="pt1") for a in (0, 1, 2)]
    q.append(p.scritta(1.62, 5.9, esp("e"), "t1", "end"))
    return svg(p.w, p.h, q, "Grafico di e alla x con le tangenti nei punti di ascissa 0, 1 e 2. Ogni tangente taglia l'asse x esattamente 1 unità prima del punto.")


def due_letture():
    p = Piano(-1, 4, 0, 9, u=64, uy=26)
    X, Y, v = p.X, p.Y, log2(5)
    f = lambda a, b, c, d, m, cl: freccia(X(a), Y(b), X(c), Y(d), m, cl)
    q = [punta("dl-1", "arrowhead1"), '<defs><marker id="dl-4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
         '<path class="p4" style="fill:var(--f4-line)" d="M0 0L10 5L0 10z"/></marker></defs>',
         p.griglia(), p.assi(tacche_x=(1, 3), tacche_y=(2, 5, 8), mid="dl-0"), p.curva(lambda x: 2**x)]
    q += [f(3, 0, 3, 7.85, "dl-1", "arc1"), f(3, 8, 0.06, 8, "dl-1", "arc1")]
    v4 = f(0, 5, v - 0.05, 5, "dl-4", "arc1") + f(v, 5, v, 0.1, "dl-4", "arc1")
    q.append(v4.replace('class="arc1"', 'class="arc1" style="stroke:var(--f4-line)"'))
    q += [p.punto(3, 8, cls="pt1"), p.punto(v, 5, cls="pt4"), p.scritta(1.5, 8, "2³ = ?", "t1", dy=-6), p.scritta(1.1, 5, f'{esp(2, "?")}<tspan dy="5"> = 5</tspan>', "t4", dy=-6)]
    q += [p.scritta(v, 0, "2,32…", "t4", dy=17, dx=-2)]
    return svg(p.w, p.h, q, "Il grafico di 2 alla x. Una freccia blu parte da x = 3 e arriva all'altezza 8; una freccia verde parte dall'altezza 5 e scende a x = 2,32.")


def specchio():
    p = Piano(-3, 8, -3, 8, u=30)
    q = [p.griglia(), p.assi(tacche_x=(-2, 2, 4, 8), tacche_y=(-2, 2, 4, 8), mid="sc-1"), p.retta(-3, -3, 8, 8, "guide"),
         p.curva(lambda x: 2**x), p.curva(log2, 0.001, 8, cls="curve4", passi=1200)]
    for a in (-1, 1, 2, 3):
        b = 2**a
        q += [p.retta(a, b, b, a, "guide"), p.punto(a, b, cls="pt1"), p.punto(b, a, cls="pt4")]
    q += [p.scritta(3, 8, "(3, 8)", "small", "start", 8, 4), p.scritta(8, 3, "(8, 3)", "small", "middle", 0, 18),
          p.scritta(1.35, 5, esp(2), "t1", "end"), p.scritta(5.6, 1.7, "log₂ x", "t4"), p.scritta(6.2, 6.85, "y = x", "small", "end")]
    return svg(p.w, p.h, q, "Il grafico di 2 alla x e quello di logaritmo in base 2 di x, simmetrici rispetto alla retta y = x. Il punto (3, 8) corrisponde a (8, 3).")


def regolo():
    x0, L, y = 20, 380, 96
    X = lambda v: x0 + L * log10(v)
    p = [line(x0 - 6, y, x0 + L + 6, y, "axis")]
    p += [line(X(v), y - 5, X(v), y + 5) + text(X(v), y + 21, v, "big" if v in (1, 2, 3, 6) else "") for v in range(1, 11)]
    p += [rect(X(1), y - 54, X(2) - X(1), 18, "f4"), rect(X(2), y - 54, X(3) - X(1), 18, "f2"),
          line(X(1), y - 36, X(1), y - 6, "guide"), line(X(6), y - 36, X(6), y - 6, "guide")]
    p += [text((X(1) + X(2)) / 2, y - 62, "log₁₀ 2 = 0,301", "t4"), text((X(2) + X(6)) / 2, y - 62, "log₁₀ 3 = 0,477", "t2"), text((X(1) + X(6)) / 2, y - 17, "0,301 + 0,477 = 0,778", "small")]
    return svg(422, 126, p, "Scala logaritmica da 1 a 10. Il segmento da 1 a 2 e, di seguito, un segmento lungo come quello da 1 a 3 arrivano al 6.")


def due_unita():
    x0, L, y = 24, 380, 62
    X = lambda v: x0 + L * log10(v) / 3.0103
    p = [line(x0 - 8, y, x0 + L + 8, y, "axis")]
    for k in range(11):
        p += [line(X(2**k), y - 9, X(2**k), y, "arc1"), text(X(2**k), y - 15, 2**k, "small")]
    for k in range(4):
        p += [line(X(10**k), y, X(10**k), y + 11, "arc3"), text(X(10**k), y + 26, 10**k, "")]
    p += [text(x0 - 8, 16, "ogni passo: per 2", "t1", "start"), graffa_o(X(1), X(10), y + 34), text(X(10**0.5), y + 55, "3,32 passi «per 2»", "small"), text(X(300), y + 55, "ogni passo: per 10", "t3")]
    p = [s.replace('class="arc3"', 'class="arc"').replace('class="t3"', 'class="t2"') for s in p]
    return svg(430, 126, p, "Una sola linea da 1 a 1024. Sopra le tacche delle potenze di 2, sotto quelle delle potenze di 10: un passo per 10 è lungo 3,32 passi per 2.")


def scale():
    cose = [("batterio", 2e-6), ("formica", 5e-3), ("persona", 1.7), ("Everest", 8849), ("Terra", 12.742e6)]
    x0, L = 30, 370
    p, y = [], 46
    X = lambda v: x0 + L * v / 13e6
    p += [line(x0 - 8, y, x0 + L + 8, y, "axis")] + [line(X(k * 1e6), y - 4, X(k * 1e6), y + 4) for k in range(14)]
    p += [text(X(k * 1e6), y + 18, k, "small") for k in (0, 5, 10)] + [text(x0 + L + 8, y + 32, "milioni di metri", "small", "end")]
    p += [circle(X(v), y, 4.5, "pt1") for _, v in cose] + [text(X(0) - 8, y - 12, "gli altri quattro", "", "start"), text(X(12.742e6), y - 12, "Terra")]
    y = 138
    Z = lambda v: x0 + L * (log10(v) + 6) / 14
    p += [line(x0 - 8, y, x0 + L + 8, y, "axis")] + [line(Z(10.0**k), y - 4, Z(10.0**k), y + 4) for k in range(-6, 9)]
    et = {-6: "−6", -3: "−3", 0: "0", 3: "3", 6: "6"}
    p += [text(Z(10.0**k), y + 20, f'10<tspan dy="-5" font-size="9">{s}</tspan>', "small") for k, s in et.items()] + [text(x0 + L + 8, y + 34, "metri", "small", "end")]
    for s, v in cose:
        p += [circle(Z(v), y, 4.5, "pt1"), text(Z(v), y - 12, s)]
    return svg(440, 180, p, "Le stesse cinque lunghezze su due righe. Su quella normale quattro punti coincidono con lo zero e uno sta in fondo. Su quella logaritmica sono ben separati.")


def due_grafici():
    p = Piano(-4, 4, 0, 9, u=42, uy=25)
    a, b = 2.444907554610207, -2.8625003712202988
    q = [p.griglia(), p.assi(tacche_x=(-3, 2, 3), tacche_y=(5, 8), mid="dg-1"), p.curva(lambda x: 2**x), p.curva(lambda x: x + 3, cls="curve2")]
    for x in (a, b):
        q += [p.retta(x, 0, x, x + 3, "guide"), p.punto(x, x + 3)]
    q += [p.scritta(2.8, 7.9, esp(2), "t1", "end", -4), p.scritta(3.35, 5.75, "x + 3", "t2", "start", -2, 4)]
    return svg(p.w + 20, p.h, q, "I grafici di 2 alla x e di x + 3 si incontrano in due punti, di ascissa circa −2,86 e 2,44.")


def _verso(nomi, curve, k, sol, riq, tacche_x, tacche_y, mid, vuoti, lab):
    parti, x = [], 0
    for j in range(2):
        p = Piano(*riq, u=34 if riq[1] - riq[0] < 6 else 29, uy=22 if riq[3] > 4 else 30, margine=22)
        q = [p.griglia(), p.assi(tacche_x=tacche_x[j], tacche_y=tacche_y, mid=f"{mid}-{j}"), p.retta(min(0, riq[0]) if riq[0] < -1 else 0, k, riq[1], k, "guide")]
        if riq[0] < -1:
            q.append(p.scritta(0, k, k, "small", "end", -5, -5))
        q += [banda(p, *sol[j]), p.curva(curve[j][0], *(curve[j][2:] or (None, None)), cls=curve[j][1], passi=900)]
        q += [p.retta(v, 0, v, k, "guide") for v in vuoti[j] if curve[j][0](v or 9) == k] + [p.vuoto(v, 0, "var(--f2-line)") for v in vuoti[j]]
        q.append(p.scritta(*lab[j], nomi[j], "t1" if curve[j][1] == "curve" else "t4" if curve[j][1] == "curve4" else "t3"))
        parti.append(g(x, q))
        x += p.w + 10
    return x - 10, p.h, parti


def verso():
    m = '(1/2)<tspan dy="-5" font-size="10">x</tspan>'
    w, h, q = _verso([esp(2), m], [(lambda x: 2.0**x, "curve"), (lambda x: 0.5**x, "curve3")], 4, [(-3, 2), (-2, 3)], (-3, 3, 0, 8), [(1, 2), (-2, -1)], (8,), "ve",
                     [(2,), (-2,)], [(1.9, 6.6), (-1.55, 6.6)])
    return svg(w, h, q, "A sinistra 2 alla x sta sotto 4 per x minore di 2. A destra un mezzo alla x sta sotto 4 per x maggiore di −2.")


def verso_log():
    w, h, q = _verso(["log₂ x", '<tspan>log</tspan><tspan font-size="9" dy="3">1/2</tspan><tspan dy="-3"> x</tspan>'],
                     [(log2, "curve4", 0.001, 5), (lambda x: -log2(x), "curve3", 0.001, 5)], 1, [(0, 2), (0.5, 5)], (-0.4, 5, -3, 3), [(2, 4), ((0.5, "1/2"), 4)], (1,), "vl",
                     [(0, 2), (0.5,)], [(3.9, 2.35), (3.9, -2.55)])
    return svg(w, h, q, "A sinistra il logaritmo in base 2 sta sotto 1 tra 0 e 2. A destra quello in base un mezzo sta sotto 1 per x maggiore di un mezzo.")


def raffreddamento():
    p = Piano(0, 40, 0, 100, u=9, uy=2.2, margine=32)
    f, t = lambda x: 20 + 70 * (5 / 7) ** (x / 5), 5 * log(2 / 7) / log(5 / 7)
    q = [p.assi("t", "", tacche_x=(5, 10, 20, 30), tacche_y=(20, 40, 70, 90), mid="rf-1"), p.retta(0, 20, 40, 20, "curve2 tratt"), p.curva(f, cls="curve3")]
    for a, b in ((5, 70), (t, 40)):
        q += [p.guide(a, b), p.punto(a, b, cls="pt3")]
    q += [p.punto(0, 90, cls="pt3"), p.scritta(40, 20, "stanza", "t2", "end", 0, 16), p.scritta(8.5, 66, "caffè", "t3", "start"), p.scritta(t, 40, "18,6 minuti", "small", "start", 8, -5),
          p.scritta(40, 0, "minuti", "small", "end", 0, 30), p.scritta(0, 100, "°C", "small", "end", -8, 2)]
    return svg(p.w, p.h, q, "Temperatura del caffè: 90 gradi all'inizio, 70 dopo 5 minuti, 40 dopo circa 18,6 minuti. La curva si avvicina a 20 senza raggiungerlo.")


DATI = [(0, 5.0), (1, 6.4), (3, 11.1), (4, 14.2), (6, 24.2)]


def linearizza():
    s = Piano(0, 6.5, 0, 26, u=25, uy=6.6, margine=27)
    q = [s.griglia(1, 5), s.assi("x", "y", tacche_x=(1, 3, 4, 6), tacche_y=(5, 10, 20), mid="li-0"), s.curva(lambda x: 5 * 1.3**x, 0, 6.2, cls="curve tratt")]
    q += [s.punto(*c, cls="pt1") for c in DATI]
    d = Piano(0, 6.5, 0, 3.5, u=25, uy=49, margine=27)
    r = [d.griglia(1, 0.5), d.assi("x", "", tacche_x=(1, 3, 4, 6), tacche_y=(1, 2, 3), mid="li-1"), d.scritta(0, 3.5, "ln y", "v", "end", -8, -8), d.retta(0, log(5), 6.3, log(5) + 6.3 * log(1.3), "curve4 tratt")]
    r += [d.punto(x, log(y), cls="pt4") for x, y in DATI]
    return svg(s.w + d.w + 6, s.h, [g(0, q), g(s.w + 6, r)], "Cinque misure. A sinistra stanno su una curva che sale sempre più in fretta; a destra, con il logaritmo naturale di y in verticale, sono allineate.")


PIANETI = [("Mercurio", 0.387, 0.241), ("Venere", 0.723, 0.615), ("Terra", 1, 1), ("Marte", 1.524, 1.881), ("Giove", 5.203, 11.86), ("Saturno", 9.537, 29.45)]


def keplero():
    p = Piano(-0.6, 1.2, -0.85, 1.7, u=125, margine=36)
    x0, y0 = p.x0, p.y0
    tx, ty = (0.3, 0.5, 1, 2, 5, 10), (0.2, 0.5, 1, 2, 5, 10, 20)
    q = [p.retta(log10(v), y0, log10(v), p.y1, "gridline") for v in tx] + [p.retta(x0, log10(v), p.x1, log10(v), "gridline") for v in ty]
    q += [p.retta(x0, y0, p.x1, y0, "axis"), p.retta(x0, y0, x0, p.y1, "axis")]
    q += [p.scritta(log10(v), y0, n(v), "small", dy=16) for v in tx] + [p.scritta(x0, log10(v), n(v), "small", "end", -7, 4) for v in ty]
    q.append(p.retta(-0.56, -0.84, 1.1, 1.65, "curve2"))
    for s, a, t in PIANETI:
        q += [p.punto(log10(a), log10(t), cls="pt1"), p.scritta(log10(a), log10(t), s, "", "start", 9, 12)]
    q += [p.scritta(p.x1, y0, "distanza d", "small", "end", 0, 30), p.scritta(x0, p.y1, "periodo T", "small", "start", -28, -12)]
    return svg(p.w + 14, p.h, q, "Sei pianeti in un grafico con scale logaritmiche: distanza dal Sole in orizzontale, durata dell'anno in verticale. Stanno tutti su una retta di pendenza tre mezzi.")
