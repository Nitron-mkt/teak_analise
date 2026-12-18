const { chromium } = require('playwright');
const arq = process.argv[2], saida = process.argv[3];
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 1131 }, deviceScaleFactor: 2 });
  await p.goto('file://' + process.cwd() + '/' + arq);
  await p.waitForTimeout(500);
  await p.pdf({ path: saida, width: '297mm', height: '210mm',
                printBackground: true, margin: {top:'0',right:'0',bottom:'0',left:'0'} });
  await b.close();
  console.log('pdf ok');
})();
