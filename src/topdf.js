const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = path.join(__dirname, '..', 'html'), out = path.join(__dirname, '..', 'pdf');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort()) {
    await page.goto('file://' + path.join(dir, f));
    await page.pdf({ path: path.join(out, f.replace('.html', '.pdf')), format: 'A4', printBackground: true,
      displayHeaderFooter: true, headerTemplate: '<span></span>',
      footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#888">Sahil Ansari · Roll No. 047 · Page <span class="pageNumber"></span> of <span class="totalPages"></span></div>' });
    console.log('pdf', f);
  }
  await browser.close();
})();
