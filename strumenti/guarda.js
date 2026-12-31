/* Controlla e fotografa una pagina del manuale, a larghezza computer e telefono.

   Uso: node strumenti/guarda.js PAGINA.html PREFISSO [CARTELLA_DEL_BROWSER]
   Serve Playwright e una copia di MathJax 3 (npm install mathjax@3), indicata nella variabile MATHJAX
   come percorso di es5/tex-svg.js, perché il browser di prova può non raggiungere la rete.

   Scrive un resoconto (formule in errore, elementi che sbordano, ancore rotte) e le immagini
   PREFISSO_1.png, PREFISSO_2.png... : la pagina a 760 pixel, tagliata in colonne affiancate,
   da leggere nell'ordine sinistra-destra. Poi PREFISSO_tel.png, l'inizio della pagina a 375 pixel, tema scuro. */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [pagina, prefisso] = process.argv.slice(2);
const mj = fs.readFileSync(process.env.MATHJAX || '/tmp/claude-0/s/416817652202/scratchpad/node_modules/mathjax/es5/tex-svg.js');
const ALTEZZA = 1500, COLONNE = 3;

async function apri(b, larghezza, tema) {
  const p = await b.newPage({ viewport: { width: larghezza, height: 900 }, colorScheme: tema });
  p.on('pageerror', (e) => console.log('ERRORE SCRIPT', e.message));
  await p.route('**/*', (r) => {
    const u = r.request().url();
    if (u.startsWith('file:') || u.startsWith('data:')) return r.continue();
    if (/mathjax/i.test(u)) return r.fulfill({ body: mj, contentType: 'text/javascript' });
    return r.abort();
  });
  await p.goto('file://' + path.resolve(pagina));
  await p.waitForFunction(() => !document.querySelector('script[src*=mathjax]') || (window.MathJax && MathJax.startup && MathJax.startup.promise), null, { timeout: 60000 });
  await p.evaluate(async () => { if (window.MathJax && MathJax.startup) await MathJax.startup.promise; });
  await p.evaluate(() => { document.querySelectorAll('details').forEach((d) => { d.open = true; }); const n = document.querySelector('.avanza'); if (n) n.style.position = 'static'; });
  await p.waitForTimeout(300);
  return p;
}
(async () => {
  const b = await chromium.launch();
  const tel = await apri(b, 375, 'dark');
  console.log('telefono', JSON.stringify(await tel.evaluate(() => {
    const W = document.documentElement.clientWidth, el = (e) => e.closest('svg, mjx-assistive-mml');
    const dentro = (e) => { for (let q = e.parentElement; q; q = q.parentElement) if (/auto|scroll|hidden/.test(getComputedStyle(q).overflowX)) return true; return false; };
    return {
      formule: document.querySelectorAll('mjx-container').length,
      formule_in_errore: [...document.querySelectorAll('[data-mml-node=merror]')].map((e) => e.closest('p,li,div,td')?.textContent.slice(0, 80)),
      larghezza: document.documentElement.scrollWidth,
      sbordano: [...document.querySelectorAll('main *')].filter((e) => !el(e) && e.getBoundingClientRect().right > W + 1 && !dentro(e)).slice(0, 8).map((e) => e.tagName + ' ' + e.textContent.trim().slice(0, 70)),
      formule_larghe: [...document.querySelectorAll('mjx-container[display=true]')].filter((e) => e.scrollWidth > e.clientWidth + 2).map((e) => (e.previousElementSibling?.textContent || '').trim().slice(-60) + ' [+' + (e.scrollWidth - e.clientWidth) + 'px]'),
      ancore_rotte: [...document.querySelectorAll('a[href^="#"]')].map((a) => a.getAttribute('href').slice(1)).filter((i) => i && !document.getElementById(i)),
      id_doppi: [...document.querySelectorAll('[id]')].map((e) => e.id).filter((i, k, a) => a.indexOf(i) !== k),
    };
  }), null, 1));
  if (prefisso) {
    await tel.screenshot({ path: prefisso + '_tel.png', clip: { x: 0, y: 0, width: 375, height: 1600 }, fullPage: true });
    const p = await apri(b, 760, 'light');
    /* Scritte delle figure che escono dal disegno o si toccano */
    console.log('figure', JSON.stringify(await p.evaluate(() => {
      const out = [];
      document.querySelectorAll('figure').forEach((f) => f.querySelectorAll('svg').forEach((s) => {
        const S = s.getBoundingClientRect(), nome = (s.getAttribute('aria-label') || '').slice(0, 50);
        const T = [...s.querySelectorAll('text')].map((t) => [t.textContent, t.getBoundingClientRect()]).filter((x) => x[1].width);
        T.forEach(([t, r]) => { if (r.left < S.left - 1 || r.right > S.right + 1 || r.top < S.top - 2 || r.bottom > S.bottom + 2) out.push('ESCE «' + t + '» in ' + nome); });
        for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) {
          const a = T[i][1], c = T[j][1], x = Math.min(a.right, c.right) - Math.max(a.left, c.left), y = Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top);
          if (x > 2 && y > 5) out.push('SI TOCCANO «' + T[i][0] + '» «' + T[j][0] + '» in ' + nome);
        }
      }));
      return out;
    }), null, 1));
    const h = await p.evaluate(() => document.documentElement.scrollHeight), n = Math.ceil(h / ALTEZZA);
    await p.screenshot({ path: prefisso + '_tutta.png', fullPage: true });
    const q = await b.newPage();
    const dati = 'data:image/png;base64,' + fs.readFileSync(prefisso + '_tutta.png').toString('base64');
    await q.setContent('<style>body{margin:0}</style><canvas></canvas>');
    for (let k = 0; k * COLONNE < n; k++) {
      const c = Math.min(COLONNE, n - k * COLONNE);
      const png = await q.evaluate(async ([src, y, col, H]) => {
        window.im = window.im || await new Promise((ok) => { const i = new Image(); i.onload = () => ok(i); i.src = src; });
        const v = document.querySelector('canvas'); v.width = col * 780; v.height = H;
        const x = v.getContext('2d'); x.fillStyle = '#888'; x.fillRect(0, 0, v.width, H);
        for (let i = 0; i < col; i++) { const hh = Math.min(H, im.height - y - i * H); if (hh > 0) x.drawImage(im, 0, y + i * H, 760, hh, i * 780, 0, 760, hh); }
        return v.toDataURL('image/png').split(',')[1];
      }, [k ? '' : dati, k * COLONNE * ALTEZZA, c, ALTEZZA]);
      fs.writeFileSync(prefisso + '_' + (k + 1) + '.png', Buffer.from(png, 'base64'));
    }
    fs.unlinkSync(prefisso + '_tutta.png');
    console.log('immagini: ' + Math.ceil(n / COLONNE));
  }
  await b.close();
})();
