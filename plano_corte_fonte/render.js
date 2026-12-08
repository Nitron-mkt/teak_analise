const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 1131 }, deviceScaleFactor: 2 });
  await p.goto('file:///tmp/claude-0/-home-user-teak-analise/93138419-2a12-5faf-9c63-b83edfd5b241/scratchpad/corte/plano.html');
  await p.waitForTimeout(400);
  await p.pdf({ path: 'PLANO_CORTE_JONATHAN.pdf', width: '297mm', height: '210mm',
                printBackground: true, margin: {top:'0',right:'0',bottom:'0',left:'0'} });
  await p.screenshot({ path: 'plano.png', fullPage: true });
  await b.close();
})();
