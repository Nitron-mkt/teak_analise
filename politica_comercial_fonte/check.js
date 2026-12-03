const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + __dirname + '/politica.html', { waitUntil: 'networkidle' });
  const r = await p.evaluate(() => {
    const mm = 96/25.4;
    return [...document.querySelectorAll('.page')].map((el,i) => {
      const last = el.querySelector('section:last-of-type');
      const foot = el.querySelector('.rf');
      if (!last || !foot) return {p:i+1, ok:true};
      const lb = last.getBoundingClientRect().bottom;
      const fb = foot.getBoundingClientRect().top;
      return {p:i+1, folga_mm: +((fb-lb)/mm).toFixed(1)};
    });
  });
  console.log(JSON.stringify(r));
  await b.close();
})();
