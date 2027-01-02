#!/usr/bin/env node
/* Trasforma le esportazioni dei DidaBot nelle chat registrate del sito.

   Uso:  npm install --prefix /tmp/chat katex marked
         NODE_PATH=/tmp/chat/node_modules node _sorgente/chat/importa.mjs CARTELLA_DELLE_ESPORTAZIONI
         python3 _sorgente/genera.py

   scelta.json dice quali domande mostrare: "n" è il numero della domanda nel file, "scambi" quante
   domande di seguito. Il testo delle risposte non viene cambiato: si rimettono a posto soltanto gli
   elenchi e i titoli che l'esportazione scrive male, e le formule diventano MathML. */
import { createRequire } from 'node:module';
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const chiedi = createRequire(path.join(process.env.NODE_PATH || '.', 'x.js'));
const katex = chiedi('katex'), { marked } = chiedi('marked');
const qui = path.dirname(fileURLToPath(import.meta.url)), cartella = process.argv[2];
const sciogli = s => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/&amp;/g, '&');
const proteggi = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

function messaggi(file) {
  const s = fs.readFileSync(path.join(cartella, file), 'utf8');
  return s.slice(s.indexOf('<body')).split(/<div class="message (?=m)/).slice(1).map(m => ({
    chi: /^[^"]*user/.test(m) ? 'alunno' : 'robot',
    html: m.replace(/^[\s\S]*?class="(?:msg|message)-content">/, '').replace(/<\/div>\s*<\/div>(?![\s\S]*<\/div>\s*<\/div>)[\s\S]*$/, '').split(/<div class="(?:footer|ai-disclosure)/)[0]
  }));
}

function rendi(h) {
  const tasca = [], metti = (x, blocco) => { tasca.push(x); return blocco ? `§§${tasca.length - 1}§§` : `§${tasca.length - 1}§`; };
  // blocchi di codice e codice in linea: fuori dalla portata delle formule
  h = h.replace(/<pre><code[^>]*>([\s\S]*?)<\/code><\/pre>/g, (_, c) => `\n\n${metti(`<pre>${c.trimEnd()}</pre>`)}\n\n`);
  h = h.replace(/<code>([\s\S]*?)<\/code>/g, (_, c) => metti(`<code>${c}</code>`));
  const formula = (t, blocco) => katex.renderToString(sciogli(t).trim(), { output: 'mathml', displayMode: blocco, throwOnError: true, strict: false }).replace(/<annotation[\s\S]*?<\/annotation>/g, '');
  h = h.replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => metti(`<span class="formula">${formula(t, true)}</span>`));
  h = h.replace(/\$([^$\n]+?)\$/g, (_, t) => metti(formula(t, false)));
  // le tabelle restano come sono, con l'intestazione al suo posto
  h = h.replace(/<div class="table-wrapper">\s*(<table[\s\S]*?<\/table>)\s*<\/div>/g, '$1');
  h = h.replace(/<table>([\s\S]*?)<\/table>/g, (_, t) => {
    if (!/<thead>/.test(t)) t = t.replace(/<tr>([\s\S]*?)<\/tr>/, '<thead><tr>$1</tr></thead><tbody>') + '</tbody>';
    t = t.replace(/<(?!\/?(table|thead|tbody|tr|th|td|strong|em|br)\b)[^>]*>/g, '').replace(/\n/g, '');
    t = t.replace(/<tr>\s*<td>([\s\S]*?)<\/td>/g, '<tr><th scope="row">$1</th>').replace(/<th>/g, '<th scope="col">');
    return `\n\n${metti(`<div class="scorri"><table>${t}</table></div>`)}\n\n`;
  });
  // si torna al testo con asterischi e trattini che il modello aveva scritto
  h = h.replace(/<\/?em>(?=   )/g, '*').replace(/<strong>\s*([\s\S]*?)\s*<\/strong>/g, '**$1**').replace(/<em>([^<]*)<\/em>/g, '*$1*')
    .replace(/<h[1-6]>([\s\S]*?)<\/h[1-6]>/g, (_, t) => `\n\n#### ${t}\n\n`)
    .replace(/<ul>([\s\S]*?)<\/ul>/g, (_, t) => '\n\n' + t.replace(/\s*<li>([\s\S]*?)<\/li>\s*/g, '- $1\n') + '\n')
    .replace(/<ol>([\s\S]*?)<\/ol>/g, (_, t) => '\n' + t.replace(/\s*<li>([\s\S]*?)<\/li>\s*/g, '1. $1\n') + '\n')
    .replace(/<br>\n?/g, '\n').replace(/<\/?p>/g, '\n\n').replace(/^---$/gm, '').replace(/<\/?em>/g, '');
  const resto = h.match(/<[a-z/][^>]*>/i); if (resto) throw new Error('marcatura non prevista: ' + resto[0]);
  h = sciogli(h).replace(/</g, '&lt;').replace(/\n{3,}/g, '\n\n');
  let r = marked.parse(h, { breaks: true, gfm: true });
  r = r.replace(/(?:<br>)?\s*(§\d+§)\s*(?:<br>)?/g, (x, t) => tasca[+t.slice(1, -1)].startsWith('<span class="formula"') ? t : x);
  for (let giro = 0; giro < 3; giro++) r = r.replace(/§(\d+)§/g, (_, i) => tasca[i]);
  return r.replace(/<p>\s*(<(?:pre|div)[\s\S]*?<\/(?:pre|div)>)\s*<\/p>/g, '$1').replace(/<li><p>(\s*)/g, '<li><p>').replace(/<p>\s+/g, '<p>').trim();
}

const scelta = JSON.parse(fs.readFileSync(path.join(qui, 'scelta.json'), 'utf8')), esito = {};
for (const [bot, b] of Object.entries(scelta)) {
  esito[bot] = b.domande.map(d => {
    const m = messaggi(d.file || b.file), da = m.map((x, i) => x.chi === 'alunno' ? i : -1).filter(i => i >= 0)[d.n - 1];
    const scambi = [];
    for (let k = 0; k < (d.scambi || 1); k++) scambi.push({ domanda: rendi(m[da + 2 * k].html), risposta: rendi(m[da + 2 * k + 1].html) });
    return { titolo: d.titolo, tipo: d.tipo, nota: d.nota, data: d.data || b.data, precedente: !!d.precedente, scambi };
  });
  console.log(bot, esito[bot].map(x => x.scambi.length).join(' '));
}
fs.writeFileSync(path.join(qui, 'registrazioni.json'), JSON.stringify(esito, null, 1) + '\n');
