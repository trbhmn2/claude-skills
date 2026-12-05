// Format I renderer: node render-cover.mjs spec.json out.png
// Run from a folder that has node_modules with @fontsource/bebas-neue, @fontsource/barlow-condensed and playwright.
// The 3:4 grid preview is a separate ffmpeg crop (see SKILL.md, format I).
import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url'; import { createRequire } from 'module';
const { chromium } = createRequire(path.resolve('x.js'))('playwright'); // from the cwd's node_modules, not the skill folder
const [specFile, out] = process.argv.slice(2);
const spec = JSON.parse(fs.readFileSync(specFile, 'utf8'));
spec.photo = pathToFileURL(path.resolve(path.dirname(specFile), spec.photo)).href;
const tpl = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), 'reel-cover.html'), 'utf8');
const tmp = path.resolve('.reel-cover.tmp.html');
fs.writeFileSync(tmp, tpl.replace('<script>', `<script>window.SPEC=${JSON.stringify(spec)};</script><script>`));
const exe = process.env.CHROME || undefined; // e.g. ~/.cache/ms-playwright/chromium-*/chrome-linux/chrome if the bundled one is missing
const b = await chromium.launch(exe ? { executablePath: exe } : {});
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(tmp).href);
await p.waitForSelector('body[data-ready]');
await p.screenshot({ path: out });
await b.close(); fs.unlinkSync(tmp);
