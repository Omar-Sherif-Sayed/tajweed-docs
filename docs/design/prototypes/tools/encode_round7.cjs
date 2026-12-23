/** Encode the two panels of Design 7's original PNGs using the browser already used for preview tests.
 * From the workspace root run node tajweed-docs/docs/design/prototypes/tools/encode_round7.cjs.
 * Add painting names (mamdud nur) to encode only those and leave the other files as they are.
 * Sources stay untouched. No network requests or extra image dependencies.
 */
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require(path.resolve(__dirname, '../../../../../tajweed-frontend/node_modules/playwright'));
const root = path.resolve(__dirname, '../../elements/design-7/paintings');
const out = path.join(root, 'web');

/** Encode a single panel at three pixel densities. Reject browser PNG fallback. */
async function encode(page, name) {
  const src = fs.readFileSync(path.join(root, 'source', name)).toString('base64');
  const panels = await page.evaluate(async data => {
    const image = new Image();
    image.src = 'data:image/png;base64,' + data;
    await image.decode();
    if (image.naturalWidth !== 1536 || image.naturalHeight !== 1024) throw Error('Expected a 1536 x 1024 diptych');
    const results = {};
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d', {alpha: false});
    // Some painted transitions stray a few pixels from the nominal midline. Keep those
    // rows out of both previews, including the unmasked thumbnails. Never modify the PNG.
    const inset = 4;
    for (const [theme, y] of [['day', 0], ['night', 512 + inset]]) {
      for (const width of [384, 768, 1536]) {
        canvas.width = width;
        canvas.height = width / 3;
        ctx.imageSmoothingQuality = 'high';
        ctx.drawImage(image, 0, y, 1536, 512 - inset, 0, 0, width, width / 3);
        const url = canvas.toDataURL('image/webp', 0.89);
        if (!url.startsWith('data:image/webp;base64,')) throw Error('Missing WebP encoder');
        results[theme + '-' + width] = url.split(',')[1];
      }
    }
    return results;
  }, src);
  for (const [suffix, bytes] of Object.entries(panels)) {
    fs.writeFileSync(path.join(out, path.basename(name, '.png') + '-' + suffix + '.webp'), Buffer.from(bytes, 'base64'));
  }
}

/** Rebuild the preview assets offline: the paintings named on the command line, or all of them. */
async function main() {
  const only = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  try {
    const page = await browser.newPage({ offline: true });
    for (const name of fs.readdirSync(path.join(root, 'source')).filter(n => n.endsWith('.png') && (!only.length || only.includes(path.basename(n, '.png'))))) {
      await encode(page, name);
      console.log(name);
    }
  } finally {
    await browser.close();
  }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
