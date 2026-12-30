import assert from 'node:assert/strict';
import { mkdir, readFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';

const root = new URL('../', import.meta.url);
const read = (file) => readFile(new URL(file, root), 'utf8');
const rigs = JSON.parse((await read('Astra/Rigging/layers.json')).replace(/^\uFEFF/, ''));
const scenes = Object.keys(rigs).filter((name) => /^0[1-6]_/.test(name)).sort();
assert.equal(scenes.length, 6);
const sheets = {
  Woman: 'Characters', Sheep: 'Characters', Singer: 'Characters', Man: 'Characters',
  Village_Layered: 'Backgrounds',
};
assert.equal(Object.keys(rigs).length, scenes.length + Object.keys(sheets).length);

const out = new URL('out/svg-smoke/', root);
await mkdir(out, { recursive: true });
const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
try {
  const page = await browser.newPage({ viewport: { width: 960, height: 540 } });
  await page.route('**/*', (route) => route.abort());
  for (const [name, folder] of Object.entries({
    ...Object.fromEntries(scenes.map((scene) => [scene, 'Scenes'])), ...sheets,
  })) {
    const svg = await read(`Astra/${folder}/${name}.svg`);
    await page.setContent(
      '<!doctype html><meta charset="utf-8"><style>body{margin:0;background:#403a36}svg{display:block;width:100vw;height:100vh}</style>',
    );
    const failures = await page.evaluate(({ svg, ids }) => {
      const parsed = new DOMParser().parseFromString(svg, 'image/svg+xml');
      if (parsed.querySelector('parsererror')) return ['Invalid SVG XML'];
      document.body.replaceChildren(document.importNode(parsed.documentElement, true));
      const failures = Object.keys(ids).filter((id) => !document.getElementById(id));
      for (const use of document.querySelectorAll('use')) {
        const ref = use.getAttribute('href') ?? use.getAttributeNS('http://www.w3.org/1999/xlink', 'href');
        if (!ref?.startsWith('#') || !document.getElementById(ref.slice(1))) failures.push(ref);
      }
      return failures;
    }, { svg, ids: rigs[name] });
    assert.deepEqual(failures, [], `Missing rig IDs or internal uses in ${name}`);
    if (folder === 'Scenes') {
      const preview = new URL(`${name}.png`, out);
      const neutral = await page.screenshot({ path: fileURLToPath(preview) });
      if (name === '05_SwayLeft') {
        const [x, y] = rigs[name]['arm-left'].pivot;
        await page.locator('#arm-left').evaluate((arm, [x, y]) => {
          arm.setAttribute('transform', `rotate(2 ${x} ${y}) ${arm.getAttribute('transform') ?? ''}`);
        }, [x, y]);
        const posed = await page.screenshot({ path: fileURLToPath(new URL('05_pivot_probe.png', out)) });
        assert(!neutral.equals(posed), 'The arm pivot must change rendered pixels');
      }
    }
    console.log(`PASS ${folder}/${name}`);
  }
} finally {
  await browser.close();
}
