const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const browser = await chromium.launch();
  // Standard 600x480 viewport (or 1200x960 for 2x crisp rendering)
  const page = await browser.newPage({ viewport: { width: 600, height: 480 } });

  const svgPath = path.resolve('public/diagrams/human_skeleton_unlabeled.svg');
  let svgContent = fs.readFileSync(svgPath, 'utf8');

  // Strip xml header if present
  svgContent = svgContent.replace(/<\?xml.*?\?>/g, '');

  const htmlContent = `
    <!DOCTYPE html>
    <html>
      <head>
        <style>
          * { margin: 0; padding: 0; box-sizing: border-box; }
          body {
            margin: 0;
            padding: 0;
            background: #FFFFFF;
            width: 600px;
            height: 480px;
            display: flex;
            justify-content: center;
            align-items: center;
            overflow: hidden;
          }
          svg {
            height: 450px;
            width: auto;
            display: block;
          }
        </style>
      </head>
      <body>
        ${svgContent}
      </body>
    </html>
  `;

  await page.setContent(htmlContent, { waitUntil: 'load' });
  const outPath = path.resolve('public/diagrams/human_skeleton_textbook.jpg');
  await page.screenshot({ path: outPath, type: 'jpeg', quality: 95 });
  console.log(`Rendered textbook plate: ${outPath} (${fs.statSync(outPath).size} bytes)`);

  await browser.close();
})();
