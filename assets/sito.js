/* Il sito funziona anche senza questo file: qui ci sono solo menu, filtri, schede dei dialoghi e animazioni. */
document.documentElement.classList.add('js');
(function () {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // menu su schermi piccoli
  const apri = $('.apri'), menu = $('.menu');
  if (apri) {
    const metti = su => { menu.classList.toggle('su', su); apri.setAttribute('aria-expanded', su); };
    apri.addEventListener('click', () => metti(!menu.classList.contains('su')));
    menu.addEventListener('click', e => { if (e.target.closest('a')) metti(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') metti(false); });
  }

  // piste del circuito: dal robot alle cinque voci
  const scena = $('.casa .scena');
  if (scena) {
    const svg = $('.piste', scena), chip = $('.chip', scena), voci = $$('.ingressi a', scena), NS = svg.namespaceURI;
    const disegna = () => {
      svg.replaceChildren();
      const s = scena.getBoundingClientRect(), c = chip.getBoundingClientRect();
      if (!s.width || getComputedStyle(svg).display === 'none') return;
      const y0 = c.bottom - s.top;
      voci.forEach((a, i) => {
        const v = a.parentElement, x0 = c.left - s.left + c.width * (.16 + .17 * i), x1 = v.offsetLeft + v.offsetWidth / 2;
        const y1 = $('.ingressi', scena).offsetTop + 46, fine = y1 + 4, corsia = y0 + (y1 - y0) * (.28 + .14 * i);
        const d = Math.sign(x1 - x0), k = Math.min(12, Math.abs(x1 - x0) / 2);
        const via = `M${x0} ${y0}V${corsia - k}l${d * k} ${k}H${x1 - d * k}l${d * k} ${k}V${fine}`;
        ['', 'impulso'].forEach(cl => {
          const p = document.createElementNS(NS, 'path');
          p.setAttribute('d', via); p.setAttribute('pathLength', 100);
          if (cl) { p.setAttribute('class', cl); p.style.animationDelay = (-i * 1.9) + 's'; }
          else { a.onmouseenter = a.onfocus = () => p.classList.add('viva'); a.onmouseleave = a.onblur = () => p.classList.remove('viva'); }
          svg.append(p);
        });
      });
    };
    new ResizeObserver(disegna).observe(scena);
  }

  // dialoghi: una scheda per materia
  $$('[data-dialoghi]').forEach(box => {
    const chat = $$('.chat', box), barra = $('.schede', box);
    barra.setAttribute('role', 'tablist');
    const mostra = n => {
      chat.forEach((c, i) => { c.hidden = i !== n; c.classList.remove('entra'); });
      void chat[n].offsetWidth; chat[n].classList.add('entra');
      $$('button', barra).forEach((b, i) => { b.setAttribute('aria-selected', i === n); b.tabIndex = i === n ? 0 : -1; });
    };
    chat.forEach((c, i) => {
      const b = document.createElement('button');
      b.type = 'button'; b.textContent = c.dataset.nome; b.setAttribute('role', 'tab');
      b.style.setProperty('--c', getComputedStyle(c).getPropertyValue('--t'));
      c.setAttribute('role', 'tabpanel');
      b.onclick = () => mostra(i);
      b.onkeydown = e => {
        const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
        if (d) { const m = (i + d + chat.length) % chat.length; mostra(m); $$('button', barra)[m].focus(); }
      };
      barra.append(b);
    });
    mostra(0);
  });

  // chat registrate: si sceglie la domanda e la risposta compare come nella chat vera (nessuna chiamata a un modello)
  $$('[data-registrate]').forEach(box => {
    const voci = $$('.scegli a', box), chat = $$('.registrata', box), nastro = $('.nastro', box), fermo = matchMedia('(prefers-reduced-motion:reduce)').matches;
    let giro = 0;
    const scopri = (c, n, subito) => {
      const scambi = $$('.scambio', c), s = scambi[n], qui = ++giro, risposta = $('.robot', s);
      $$('.avanti,.scrive', c).forEach(e => e.remove());
      s.hidden = false; s.classList.toggle('arriva', !subito);
      const finito = () => {
        $$('.scrive', s).forEach(e => e.remove());
        risposta.hidden = false;
        $('.lettura', c).hidden = n + 1 < scambi.length;
        if (n + 1 < scambi.length) {
          const b = document.createElement('button');
          b.type = 'button'; b.className = 'avanti'; b.textContent = `Continua la conversazione (${n + 2} di ${scambi.length})`;
          b.onclick = () => { scopri(c, n + 1); nastro.focus({ preventScroll: true }); };
          s.after(b);
        }
      };
      if (subito || fermo) finito();
      else {
        risposta.hidden = true;
        const p = document.createElement('div');
        p.className = 'scrive'; p.setAttribute('aria-hidden', 'true'); p.innerHTML = '<i></i><i></i><i></i>';
        s.append(p); setTimeout(() => { if (qui === giro) finito(); }, 800);
      }
      if (n) {
        if (nastro.scrollHeight > nastro.clientHeight + 2) nastro.scrollTo({ top: s.offsetTop - nastro.offsetTop - 12, behavior: fermo ? 'auto' : 'smooth' });
        else s.scrollIntoView({ block: 'start' });
      }
    };
    const mostra = (n, subito) => {
      voci.forEach((v, i) => i === n ? v.setAttribute('aria-current', 'true') : v.removeAttribute('aria-current'));
      chat.forEach((c, i) => { c.hidden = i !== n; $$('.scambio', c).forEach(s => { s.hidden = true; }); });
      $$('.avanti,.scrive', box).forEach(e => e.remove());
      nastro.scrollTop = 0;
      scopri(chat[n], 0, subito);
    };
    voci.forEach((v, i) => v.addEventListener('click', e => {
      e.preventDefault(); mostra(i);
      const f = $('.finestra', box);
      if (f.getBoundingClientRect().top > innerHeight * .6 || innerWidth <= 940) f.scrollIntoView({ behavior: fermo ? 'auto' : 'smooth' });
    }));
    mostra(Math.max(0, voci.findIndex(v => v.hash === location.hash)), true);
  });

  // filtri del catalogo
  $$('[data-filtri]').forEach(barra => {
    const voci = $$('[data-gruppi]'), blocchi = $$('[data-blocco]');
    const applica = f => {
      $$('button', barra).forEach(b => b.setAttribute('aria-pressed', b.dataset.f === f));
      voci.forEach(v => { v.hidden = f !== 'tutte' && !v.dataset.gruppi.split(' ').includes(f); });
      blocchi.forEach(b => { b.hidden = !$$('[data-gruppi]', b).some(v => !v.hidden); });
    };
    barra.hidden = false;
    barra.onclick = e => { const b = e.target.closest('button'); if (b) applica(b.dataset.f); };
    applica('tutte');
  });

  // banco della parola successiva
  $$('.banco').forEach(banco => {
    const parole = [['divano', 3.1], ['letto', 2.6], ['tappeto', 2.1], ['tetto', 1.2], ['pianoforte', .2]];
    const cursore = $('input', banco), lista = $('.barre', banco), vuoto = $('.frase b', banco);
    const prob = () => { const t = +cursore.value, e = parole.map(p => Math.exp(p[1] / t)), s = e.reduce((a, b) => a + b); return e.map(v => v / s); };
    lista.innerHTML = parole.map(p => `<div class="barra"><span>${p[0]}</span><i></i><span></span></div>`).join('');
    const aggiorna = () => {
      $('output', banco).textContent = cursore.value.replace('.', ',');
      prob().forEach((p, i) => { const r = lista.children[i]; r.children[1].style.width = p * 100 + '%'; r.children[2].textContent = (p * 100).toFixed(0) + '%'; });
    };
    cursore.oninput = aggiorna; aggiorna();
    $('button', banco).onclick = () => { let x = Math.random(), i = 0; const p = prob(); while (i < p.length - 1 && (x -= p[i]) > 0) i++; vuoto.textContent = parole[i][0]; };
  });
})();
