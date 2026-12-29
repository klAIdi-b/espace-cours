// Parcours d'un élève dans un vrai navigateur, sur docs/ déjà construit. Lancé par la skill /verify.
//   node .claude/skills/verify/parcours.mjs              tout le site
//   node .claude/skills/verify/parcours.mjs <page>       seulement les pages dont le nom contient <page>
// Ne modifie rien dans le dépôt. Code de sortie 1 si un point échoue.
// À installer une fois (node_modules/ est ignoré par git) : npm i --no-save playwright && npx playwright install chromium
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { dirname, extname, join, normalize } from 'node:path';
import { fileURLToPath } from 'node:url';

const RACINE = join(dirname(fileURLToPath(import.meta.url)), '..', '..', '..');
const DOCS = join(RACINE, 'docs');
const filtre = process.argv[2] || '';
let chromium;
try { ({ chromium } = await import('playwright')); } catch {
  console.log('Playwright manque. Lancez : npm i --no-save playwright && npx playwright install chromium');
  process.exit(2);
}
if (!existsSync(join(DOCS, 'index.html'))) { console.log('docs/ manque. Lancez : python outils/construire.py'); process.exit(2); }

const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.json': 'application/json',
  '.webmanifest': 'application/manifest+json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.woff2': 'font/woff2' };
const serveur = createServer(async (q, r) => {
  try {
    let c = normalize(decodeURIComponent(new URL(q.url, 'http://x').pathname));
    if (c.endsWith('/') || c.endsWith('\\')) c += 'index.html';
    const corps = await readFile(join(DOCS, c));
    r.writeHead(200, { 'content-type': TYPES[extname(c)] || 'application/octet-stream' }).end(corps);
  } catch { r.writeHead(404).end(); }
});
await new Promise((ok) => serveur.listen(0, '127.0.0.1', ok));
const BASE = `http://127.0.0.1:${serveur.address().port}/`;

const echecs = [], mesures = [];
let reussis = 0;
const point = (ok, texte, detail = '') => { if (ok) reussis++; else { echecs.push(texte); console.log(`ÉCHEC  ${texte}${detail ? ' : ' + detail : ''}`); } };

const site = JSON.parse(await readFile(join(RACINE, 'src', 'donnees', 'site.json'), 'utf8'));
const cours = site.filieres.flatMap((f) => f.cours);
const publies = cours.filter((c) => !c.archive);
const locales = (c) => c.chapitres.filter((h) => h.visible !== false).flatMap((h) => h.ressources).filter((r) => /^ressources\//.test(r.url || ''));

const nav = await chromium.launch();
// Un téléphone neuf à chaque fois : aucun réglage ni progression d'un essai précédent.
async function telephone() {
  const ctx = await nav.newContext({ viewport: { width: 360, height: 740 }, isMobile: true, hasTouch: true, locale: 'fr-CH', serviceWorkers: 'block' });
  const page = await ctx.newPage();
  const soucis = [];
  page.on('pageerror', (e) => soucis.push('erreur de script, ' + e.message));
  page.on('request', (q) => { if (/^https?:/.test(q.url()) && !q.url().startsWith(BASE)) soucis.push('contact avec un autre site, ' + q.url()); });
  page.on('response', (s) => { if (s.status() >= 400 && s.url().startsWith(BASE)) soucis.push('fichier introuvable, ' + s.url().slice(BASE.length)); });
  return { ctx, page, soucis };
}
const deborde = (page) => page.evaluate(() => Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth));

// 1. Objectif du site : une révision en moins de trois clics, depuis l'accueil, sur un téléphone neuf.
if (!filtre) {
  const { ctx, page } = await telephone();
  await page.goto(BASE);
  const classes = await page.locator('button.g-classe').allInnerTexts();
  await ctx.close();
  point(classes.length >= 6, 'L\'accueil propose les classes', `${classes.length} trouvée(s)`);
  for (const [i, texte] of classes.entries()) {
    const nom = texte.split('\n')[0].trim();
    const { ctx, page, soucis } = await telephone();
    let clics = 0, arrivee = '';
    try {
      await page.goto(BASE);
      await page.locator('button.g-classe').nth(i).click(); clics++;
      const carte = page.locator('main a[href*="ressources/"]:visible');
      await page.waitForTimeout(400);
      if (await carte.count()) { await carte.first().click(); clics++; }
      else {
        await page.locator('main a[href^="#"]:visible').filter({ hasText: /Commencer|Continuer/ }).first().click({ timeout: 5000 }); clics++;
        await page.waitForTimeout(400);
        const lien = page.locator('main a[href*="ressources/"]:visible');
        if (await lien.count()) { await lien.first().click(); clics++; }
        else if (await page.locator('main a[href^="https://klaidi-b.github.io/"]:visible').count()) { clics++; arrivee = 'site ami'; }
      }
      if (!arrivee) { await page.waitForURL(/ressources\//, { timeout: 5000 }); arrivee = page.url().slice(BASE.length); }
    } catch (e) { arrivee = ''; }
    // Une classe qui n'a que des liens vers un site ami (maturité) passe forcément par la page du cours.
    point(arrivee && clics <= (arrivee === 'site ami' ? 3 : 2), `${nom} : une activité en moins de trois clics`, arrivee ? `${clics} clics` : `aucune activité atteinte après ${clics} clic(s)`);
    if (arrivee) console.log(`       ${nom} : ${clics} clic(s), ${arrivee}`);
    point(!soucis.length, `${nom} : parcours sans erreur`, soucis[0]);
    await ctx.close();
  }

  // Mesure de l'objectif sur CHAQUE révision (et pas seulement la première proposée), classe déjà choisie :
  // cours, puis chapitre s'il est replié, puis révision. C'est une mesure à suivre, elle ne bloque pas.
  for (const [i, texte] of classes.entries()) {
    const nom = texte.split('\n')[0].trim();
    const { ctx, page } = await telephone();
    await page.goto(BASE); await page.locator('button.g-classe').nth(i).click(); await page.waitForTimeout(300);
    const ids = await page.locator('main a[href^="#"]:visible').evaluateAll((a) => [...new Set(a.map((x) => x.getAttribute('href').slice(1)))]);
    // 29.12.2026 : les numéros sous chaque cours ouvrent directement le chapitre, sa révision est alors à deux clics.
    const directs = await page.locator('.g-chaps a').evaluateAll((a) => a.map((x) => x.getAttribute('href').slice(1) + '|' + x.title));
    const nb = [];
    for (const c of publies.filter((x) => ids.includes(x.id))) {
      await page.goto(BASE + '#' + c.id); await page.waitForTimeout(200);
      for (const [h, r] of c.chapitres.filter((h) => h.visible !== false).flatMap((h) => h.ressources.map((x) => [h, x])).filter(([, x]) => x.type === 'revision' && /^ressources\//.test(x.url || ''))) {
        const visible = await page.locator(`main a[href^="${r.url}"]:visible`).count();
        nb.push(visible || directs.includes(c.id + '|' + h.titre) ? 2 : 3);
      }
    }
    if (nb.length) mesures.push(`${nom} : ${nb.filter((n) => n < 3).length} révision(s) sur ${nb.length} en moins de trois clics`);
    await ctx.close();
  }

  // 2. Chaque cours s'affiche, sans rien qui dépasse, et ce qui est caché reste caché.
  const caches = cours.flatMap((c) => c.chapitres.filter((h) => c.archive || h.visible === false).map((h) => h.titre)).filter((t) => t.length > 5);
  const t = await telephone();
  for (const c of publies) {
    t.soucis.length = 0;
    await t.page.goto(BASE + '#' + c.id); await t.page.waitForTimeout(150);
    const texte = await t.page.locator('main').innerText();
    point(texte.length > 40, `${c.id} : la page du cours s'affiche`);
    point((await deborde(t.page)) === 0, `${c.id} : rien ne dépasse à 360 px`);
    const vu = caches.find((x) => texte.includes(x));
    point(!vu, `${c.id} : contenu caché absent`, vu);
    point(!t.soucis.length, `${c.id} : sans erreur`, t.soucis[0]);
  }
  await t.ctx.close();
}

// 3. Chaque ressource citée s'ouvre sans erreur, tient sur un téléphone et ramène au site.
const urls = [...new Set(publies.flatMap(locales).map((r) => r.url))].filter((u) => u.includes(filtre));
if (filtre && !urls.length) point(false, `Aucune ressource ne contient « ${filtre} »`);
for (const u of urls) {
  const { ctx, page, soucis } = await telephone();
  try {
    await page.goto(BASE + u, { waitUntil: 'load' }); await page.waitForTimeout(250);
    point((await page.locator('body').innerText()).trim().length > 40, `${u} : la page a un contenu`);
    point((await page.locator('#ec-retour').count()) === 1, `${u} : barre de retour présente`);
    const d = await deborde(page); point(d === 0, `${u} : rien ne dépasse à 360 px`, `${d} px de trop`);
  } catch (e) { point(false, `${u} : s'ouvre`, e.message.split('\n')[0]); }
  point(!soucis.length, `${u} : sans erreur`, soucis[0]);
  await ctx.close();
}

await nav.close(); serveur.close();
if (mesures.length) console.log('\nMESURE, classe déjà choisie sur l\'appareil (sans bloquer)\n  ' + mesures.join('\n  '));
console.log(`\n${reussis} point(s) réussi(s), ${echecs.length} échec(s), ${urls.length} ressource(s) ouverte(s).`);
console.log(echecs.length ? 'NE PAS PUBLIER avant d\'avoir corrigé.' : 'PARCOURS RÉUSSI.');
process.exit(echecs.length ? 1 : 0);
