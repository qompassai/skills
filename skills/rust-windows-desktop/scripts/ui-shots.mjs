#!/usr/bin/env node
// Screenshot every <dir>/*.html preview page in headless Chromium (Playwright). No window is shown.
//
// Usage:
//   node ui-shots.mjs <dir> [--only <name>] [--size 1280x800] [--min 1100x700]
//                           [--schemes light,dark] [--min-for name1,name2]
//
// Output: <dir>/png/<name>-<scheme>.png for each scheme at --size, plus <name>-min-light.png at the
// --min size for every page (or only the pages named in --min-for).
//
// Playwright is looked up in this order: $PLAYWRIGHT_MODULE (path to the package directory), then
// `playwright`, then `@playwright/test` resolved from the current directory, then from this script's folder.
// Plain Node 18+ ESM, no other dependencies.
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const USAGE =
  'usage: ui-shots.mjs <dir> [--only <name>] [--size 1280x800] [--min 1100x700] [--schemes light,dark] [--min-for a,b]';

// ---- arguments -------------------------------------------------------------------------------
const argv = process.argv.slice(2);
const valueFlags = new Set(['--only', '--size', '--min', '--schemes', '--min-for']);
const opts = {};
let dirArg = null;
for (let i = 0; i < argv.length; i++) {
  const a = argv[i];
  if (valueFlags.has(a)) {
    if (i + 1 >= argv.length) fail(`${a} needs a value`);
    opts[a.slice(2)] = argv[++i];
  } else if (a.startsWith('--')) {
    fail(`unknown option ${a}`);
  } else if (dirArg === null) {
    dirArg = a;
  } else {
    fail(`unexpected argument ${a}`);
  }
}
function fail(msg) {
  console.error(msg + '\n' + USAGE);
  process.exit(2);
}
function parseSize(s, flag) {
  const m = /^(\d+)x(\d+)$/.exec(s);
  if (!m) fail(`${flag} must look like 1280x800`);
  return { width: Number(m[1]), height: Number(m[2]) };
}

if (dirArg === null) fail('missing <dir>');
const dir = path.resolve(dirArg);
if (!fs.existsSync(dir) || !fs.statSync(dir).isDirectory()) fail(`not a directory: ${dir}`);
const size = parseSize(opts.size ?? '1280x800', '--size');
const minSize = parseSize(opts.min ?? '1100x700', '--min');
const schemes = (opts.schemes ?? 'light,dark').split(',').map((s) => s.trim()).filter(Boolean);
for (const s of schemes) if (s !== 'light' && s !== 'dark') fail(`unknown scheme "${s}" (light or dark)`);
const minFor = opts['min-for'] ? new Set(opts['min-for'].split(',').map((s) => s.trim())) : null;

// ---- locate Playwright -----------------------------------------------------------------------
function loadPlaywright() {
  const here = path.dirname(fileURLToPath(import.meta.url));
  const attempts = [];
  if (process.env.PLAYWRIGHT_MODULE) {
    attempts.push(() => createRequire(path.join(process.env.PLAYWRIGHT_MODULE, 'package.json'))(process.env.PLAYWRIGHT_MODULE));
  }
  const bases = [path.join(process.cwd(), 'package.json'), path.join(here, 'package.json')];
  for (const base of bases) {
    for (const name of ['playwright', '@playwright/test']) {
      attempts.push(() => createRequire(base)(name));
    }
  }
  for (const attempt of attempts) {
    try {
      const mod = attempt();
      if (mod && mod.chromium) return mod.chromium;
    } catch {
      /* try the next one */
    }
  }
  console.error(
    'Playwright was not found. Install it next to your project (or anywhere and set PLAYWRIGHT_MODULE):\n' +
      '  npm i -D playwright && npx playwright install chromium'
  );
  process.exit(2);
}
const chromium = loadPlaywright();

// ---- pages -----------------------------------------------------------------------------------
const names = fs
  .readdirSync(dir)
  .filter((f) => f.endsWith('.html'))
  .map((f) => f.slice(0, -5))
  .filter((n) => !opts.only || n === opts.only)
  .sort();
if (!names.length) {
  console.error(`no matching .html files in ${dir}`);
  process.exit(1);
}
const outDir = path.join(dir, 'png');
fs.mkdirSync(outDir, { recursive: true });

const jobs = [];
for (const name of names) {
  for (const scheme of schemes) jobs.push({ name, scheme, size, file: `${name}-${scheme}` });
  if (!minFor || minFor.has(name)) jobs.push({ name, scheme: 'light', size: minSize, file: `${name}-min-light` });
}

// ---- font fidelity ---------------------------------------------------------------------------
// Preview-only: the app CSS asks for Windows system fonts. On Windows they are native. Under WSL,
// map them onto the real files in the Windows font folder. Elsewhere, warn once. Never part of app CSS.
let fontCss = '';
if (process.platform === 'win32') {
  // native fonts, nothing to do
} else if (process.platform === 'linux' && fs.existsSync('/mnt/c/Windows/Fonts/SegUIVar.ttf')) {
  const FONT_DIR = '/mnt/c/Windows/Fonts';
  const has = (f) => fs.existsSync(path.join(FONT_DIR, f));
  for (const fam of ['Segoe UI Variable Text', 'Segoe UI Variable Display', 'Segoe UI Variable', 'Segoe UI']) {
    fontCss += `@font-face{font-family:"${fam}";src:url("file://${FONT_DIR}/SegUIVar.ttf");font-weight:100 900;font-style:normal}\n`;
  }
  const mono = has('CascadiaMono.ttf') ? 'CascadiaMono.ttf' : has('consola.ttf') ? 'consola.ttf' : null;
  if (mono) {
    for (const fam of ['Cascadia Mono', 'Consolas']) {
      fontCss += `@font-face{font-family:"${fam}";src:url("file://${FONT_DIR}/${mono}");font-weight:100 900}\n`;
    }
  }
} else {
  console.warn(
    `warning: Segoe UI Variable is not available on ${os.platform()}; screenshots use a fallback font, ` +
      'so text widths and weights will differ from Windows. Judge layout, not typography.'
  );
}

// ---- run -------------------------------------------------------------------------------------
const browser = await chromium.launch({ headless: true, args: ['--disable-gpu', '--use-gl=swiftshader'] });
try {
  for (const j of jobs) {
    const ctx = await browser.newContext({ viewport: j.size, colorScheme: j.scheme });
    try {
      const page = await ctx.newPage();
      await page.goto(pathToFileURL(path.join(dir, `${j.name}.html`)).href, { timeout: 60000 });
      if (fontCss) await page.addStyleTag({ content: fontCss });
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(700); // let one-shot entrance animations finish
      const out = path.join(outDir, `${j.file}.png`);
      await page.screenshot({ path: out, animations: 'disabled', timeout: 60000 });
      console.log(out);
    } finally {
      await ctx.close();
    }
  }
} finally {
  await browser.close();
}
