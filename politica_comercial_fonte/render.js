const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + __dirname + '/politica.html', { waitUntil: 'networkidle' });

  await page.pdf({
    path: __dirname + '/POLITICA_COMERCIAL_TEAK_BRAZIL_2026.pdf',
    format: 'A4',
    printBackground: true,
    margin: { top: '0', bottom: '0', left: '0', right: '0' }
  });

  await page.setViewportSize({ width: 827, height: 1169 });
  const pages = await page.$$('.page');
  for (let i = 0; i < pages.length; i++) {
    await pages[i].screenshot({ path: __dirname + '/p' + (i + 1) + '.png', scale: 'css' });
  }

  await browser.close();
  console.log('rendered ' + pages.length + ' pages');
})();
