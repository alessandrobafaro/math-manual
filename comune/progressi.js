/* Progressi di studio.
   Ogni unità segnata sta in  stato[id] = [1 oppure 0, istante].  Gli id non dipendono dalla lingua,
   quindi le pagine italiane e inglesi condividono gli stessi progressi.
   I dati restano nel browser (localStorage). Se la pagina è un artifact di Claude si salvano anche
   nel suo archivio privato, così si ritrovano su un altro dispositivo. Le due copie si fondono
   unità per unità: vale il segno più recente. */
(function () {
  'use strict';
  var CHIAVE = 'manuale-progressi-1';
  var html = document.documentElement, en = html.lang === 'en', radice = html.dataset.radice || '';
  var P = window.PROGRAMMA, stato = leggi(), archivio = null, scrittura = Promise.resolve();

  function valido(o) {
    var r = {};
    Object.keys(o || {}).forEach(function (k) {
      var v = o[k];
      if (/^c\d\d-[\w-]+$/.test(k) && Array.isArray(v) && isFinite(v[1])) r[k] = [v[0] ? 1 : 0, +v[1]];
    });
    return r;
  }
  function leggi() {
    try { return valido(JSON.parse(localStorage.getItem(CHIAVE))); } catch (e) { return {}; }
  }
  function salva() {
    try { localStorage.setItem(CHIAVE, JSON.stringify(stato)); } catch (e) { /* solo per questa visita */ }
  }
  /* Tiene per ogni unità il segno più recente. Restituisce le unità che ha preso da o. */
  function fondi(o) {
    var prese = 0;
    o = valido(o);
    Object.keys(o).forEach(function (k) {
      if (!stato[k] || o[k][1] > stato[k][1]) { stato[k] = o[k]; prese++; }
    });
    return prese;
  }
  function fatta(id) { return !!(stato[id] && stato[id][0]); }
  function percento(f) {
    var p = 100 * f;
    if (p <= 0) return '0%';
    if (p >= 100) return '100%';
    var s = p < 0.1 ? (en ? '< 0.1' : '< 0,1') : p < 10 ? (Math.floor(p * 10) / 10).toFixed(1) : String(Math.floor(p));
    return (en ? s : s.replace('.', ',')) + '%';
  }

  /* Frazione studiata di una voce del programma: somma dei pesi delle unità segnate. */
  function frazione(voce) {
    var tot = 0, f = 0;
    (voce.sez || []).forEach(function (s) { tot += s[1]; if (fatta(voce.id + '-' + s[0])) f += s[1]; });
    return tot ? f / tot : 0;
  }
  function ore(voci) {
    var tot = 0, f = 0;
    voci.forEach(function (v) { tot += v.ore; f += v.ore * frazione(v); });
    return { tot: tot, fatte: f, quota: f / tot };
  }
  function tutte() { return P ? P.parti.reduce(function (a, p) { return a.concat(p.voci); }, []) : []; }
  function metti(id, testo) { var e = document.getElementById(id); if (e) e.textContent = testo; }
  function barra(id, f) { var e = document.getElementById(id); if (e) e.style.width = 100 * f + '%'; }

  var caselle = [].slice.call(document.querySelectorAll('input[data-sez]'));

  function disegna() {
    if (caselle.length) {
      var tot = 0, f = 0;
      caselle.forEach(function (c) {
        var w = +c.dataset.w;
        c.checked = fatta(c.dataset.sez);
        tot += w; if (c.checked) f += w;
      });
      barra('p-cap-barra', f / tot);
      metti('p-cap', (en ? 'Chapter ' : 'Capitolo ') + percento(f / tot) +
        (P ? (en ? ' · Program ' : ' · Programma ') + percento(ore(tutte()).quota) : ''));
      document.querySelectorAll('.toc a[href^="#"]').forEach(function (a) {
        var s = document.getElementById(a.getAttribute('href').slice(1));
        var qui = s ? [].slice.call(s.querySelectorAll('input[data-sez]')) : [];
        if (!qui.length) return;
        var n = qui.filter(function (c) { return c.checked; }).length;
        var e = a.parentNode.querySelector('.parziale');
        if (!e) { e = document.createElement('span'); e.className = 'parziale'; a.parentNode.appendChild(e); }
        e.textContent = n === qui.length ? '✓' : n + (en ? ' of ' : ' di ') + qui.length;
        e.classList.toggle('tutto', n === qui.length);
      });
    }
    if (P && document.getElementById('p-tot')) programma();
  }

  /* Pagina del programma */
  function programma() {
    var t = ore(tutte());
    metti('p-tot', percento(t.quota));
    var arr = function (x) { return (x < 10 ? x.toFixed(1) : String(Math.round(x))).replace('.', en ? '.' : ',').replace(/[.,]0$/, ''); };
    metti('p-ore', arr(t.fatte));
    var ultimo = null, quando = 0;
    P.parti.forEach(function (p) {
      var o = ore(p.voci);
      metti('p-parte-' + p.n, percento(o.quota));
      barra('p-tratto-' + p.n, o.quota);
      p.voci.forEach(function (v) {
        var f = frazione(v), riga = document.getElementById('v-' + v.id);
        if (!v.sez || !riga) return;
        barra('p-b-' + v.id, f);
        metti('p-v-' + v.id, percento(f));
        riga.classList.toggle('finito', f >= 1);
        v.sez.forEach(function (s) {
          var x = stato[v.id + '-' + s[0]];
          if (x && x[0] && x[1] > quando) { quando = x[1]; ultimo = v; }
        });
      });
    });
    /* Riprendi: la prima unità non segnata del capitolo toccato per ultimo, o del primo non finito. */
    var scritti = tutte().filter(function (v) { return v.sez && (!en || v.ha_en); });
    var v = ultimo && frazione(ultimo) < 1 && scritti.indexOf(ultimo) >= 0 ? ultimo : scritti.filter(function (x) { return frazione(x) < 1; })[0];
    var a = document.getElementById('riprendi');
    if (!v) { a.hidden = true; return; }
    var s = v.sez.filter(function (x) { return !fatta(v.id + '-' + x[0]); })[0];
    a.hidden = false;
    a.href = v[en ? 'file_en' : 'file_it'] + '#' + v.id + '-' + s[0];
    a.textContent = (quando ? (en ? 'Continue: ' : 'Riprendi: ') : (en ? 'Start: ' : 'Comincia: ')) +
      (en ? 'Chapter ' : 'Capitolo ') + parseInt(v.id.slice(1), 10) + ', ' + s[en ? 3 : 2];
  }

  /* Archivio privato dell'artifact */
  function arriva(snap) {
    if (snap.exists) {
      var d = snap.data();
      if (fondi(d && d.s)) { salva(); disegna(); }
    }
    if (!snap.metadata.fromCache && !snap.metadata.hasPendingWrites) {
      var la = snap.exists ? valido(snap.data().s) : {};
      var nuovi = Object.keys(stato).filter(function (k) { return !la[k] || la[k][1] < stato[k][1]; });
      archivio.esiste = snap.exists;
      if (nuovi.length) manda(nuovi);
    }
  }
  function manda(chiavi) {
    if (!archivio || archivio.esiste === undefined) return;
    scrittura = scrittura.then(function () {
      var s = {};
      chiavi.forEach(function (k) { s[k] = stato[k]; });
      return archivio.esiste ? archivio.doc.update({ s: s })
        : archivio.doc.set({ s: stato }).then(function () { archivio.esiste = true; });
    }).catch(function () { /* resta nel browser: si riprova alla prossima visita */ });
  }
  async function collega() {
    if (!window.claude || !claude.use) return;
    try {
      var db = await claude.use('db'), utente = await claude.use('user');
      var id = db && utente && await utente.id();
      if (!id) return;
      archivio = { doc: db.collection('data/users/' + id).doc('progressi'), esiste: undefined };
      archivio.doc.onSnapshot(arriva, function () { archivio = null; });
    } catch (e) { archivio = null; }
  }

  document.addEventListener('change', function (e) {
    var id = e.target.dataset && e.target.dataset.sez;
    if (!id) return;
    fondi(leggi()); /* un'altra scheda può aver segnato qualcosa nel frattempo */
    stato[id] = [e.target.checked ? 1 : 0, Date.now()];
    salva(); disegna(); manda([id]);
  });
  addEventListener('storage', function (e) { if (e.key === CHIAVE) { fondi(leggi()); disegna(); } });
  addEventListener('pageshow', function (e) { if (e.persisted) { fondi(leggi()); disegna(); } });

  /* Portare i progressi altrove: un codice da copiare e incollare */
  var codice = document.getElementById('codice');
  if (codice) {
    var esito = function (it, ing) { metti('esito', en ? ing : it); };
    document.getElementById('crea').addEventListener('click', function () {
      codice.value = JSON.stringify(stato);
      codice.select();
      var ok = navigator.clipboard && navigator.clipboard.writeText(codice.value);
      Promise.resolve(ok || Promise.reject()).then(
        function () { esito('Codice copiato. Incollalo nell’altra copia del manuale e premi «Aggiungi».', 'Code copied. Paste it into the other copy of the manual and press “Add”.'); },
        function () { esito('Copia il codice qui sopra e incollalo nell’altra copia del manuale.', 'Copy the code above and paste it into the other copy of the manual.'); });
    });
    document.getElementById('aggiungi').addEventListener('click', function () {
      try {
        var n = fondi(JSON.parse(codice.value));
        salva(); disegna(); manda(Object.keys(stato));
        esito('Fatto: ' + n + ' voci aggiornate.', 'Done: ' + n + ' items updated.');
      } catch (e) { esito('Questo non è un codice dei progressi: copialo per intero, dalla prima all’ultima parentesi.', 'This is not a progress code: copy all of it, from the first bracket to the last.'); }
    });
  }

  /* In fondo al capitolo, il collegamento al successivo */
  if (caselle.length && P) {
    var v = tutte(), k = v.findIndex(function (x) { return x.id === html.dataset.cap; }), dopo = v[k + 1], piede = document.querySelector('footer');
    if (dopo && dopo.sez && (!en || dopo.ha_en) && piede) {
      var p = document.createElement('p'), a = document.createElement('a');
      p.className = 'seguente';
      a.href = radice + dopo[en ? 'file_en' : 'file_it'];
      a.textContent = (en ? 'Next: Chapter ' : 'Avanti: Capitolo ') + parseInt(dopo.id.slice(1), 10) + ', ' + dopo[en ? 'en' : 'it'];
      p.appendChild(a); piede.parentNode.insertBefore(p, piede);
    }
  }
  disegna();
  collega();
})();
