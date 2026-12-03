// Mede a altura de cada <section> e devolve uma distribuição por página que não estoura.
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + __dirname + '/politica.html', { waitUntil: 'networkidle' });

  const data = await page.evaluate(() => {
    const MM = 96 / 25.4;
    const pg = document.querySelectorAll('.page')[1];
    const cs = getComputedStyle(pg);
    const padT = parseFloat(cs.paddingTop), padB = parseFloat(cs.paddingBottom);
    const rh = pg.querySelector('.rh').getBoundingClientRect().height
             + parseFloat(getComputedStyle(pg.querySelector('.rh')).marginBottom);
    const avail = (297 * MM) - padT - padB - rh;

    const secs = [...document.querySelectorAll('section')].map(el => {
      const r = el.getBoundingClientRect().height;
      const mb = parseFloat(getComputedStyle(el).marginBottom);
      return r + mb;
    });
    return { avail, secs, MM };
  });

  // empacotamento guloso
  const pages = [];
  let cur = [], used = 0;
  data.secs.forEach((h, i) => {
    if (cur.length && used + h > data.avail) { pages.push(cur); cur = []; used = 0; }
    cur.push(i + 1); used += h;
  });
  if (cur.length) pages.push(cur);

  console.log(JSON.stringify({
    avail_mm: +(data.avail / data.MM).toFixed(1),
    alturas_mm: data.secs.map(h => +(h / data.MM).toFixed(1)),
    paginas: pages
  }));

  await browser.close();
})();
