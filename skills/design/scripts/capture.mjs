#!/usr/bin/env node
// Capture rendered evidence for a page: full-page PNGs per width plus evidence.json.
//
//   node capture.mjs <url-or-html-file> [--out <dir>] [--widths 375,1440] [--name <slug>]
//                    [--wait <ms>] [--motion]
//
// By default the page is loaded with reduced motion requested and given a short settle time, so
// a load animation is not caught half way. Pass --motion to capture with animations running, and
// --wait to change the settle time (default 600 ms).
//
// Needs `playwright` or `playwright-core`, resolved from the CURRENT DIRECTORY first (via
// createRequire(process.cwd() + '/')), then from this script's own folder. With playwright-core,
// an installed Chrome or Edge is used. Exit 0 when capture succeeded (even if a check failed;
// checks are data, not a gate), 1 when the package is missing or capture failed, 2 on bad usage.
import { createRequire } from 'node:module';
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

function usage(msg) {
  if (msg) console.error(msg);
  console.error('usage: node capture.mjs <url-or-html-file> [--out <dir>] [--widths 375,1440] [--name <slug>] [--wait <ms>] [--motion]');
  process.exit(2);
}

function parseArgs(argv) {
  const a = { target: null, out: null, widths: [375, 1440], name: null, wait: 600, motion: false };
  for (let i = 0; i < argv.length; i++) {
    const v = argv[i];
    if (v === '--out') a.out = argv[++i];
    else if (v === '--name') a.name = argv[++i];
    else if (v === '--motion') a.motion = true;
    else if (v === '--wait') {
      a.wait = parseInt(String(argv[++i] || ''), 10);
      if (!Number.isInteger(a.wait) || a.wait < 0 || a.wait > 60000) usage('--wait must be 0 to 60000 (ms)');
    } else if (v === '--widths') {
      a.widths = String(argv[++i] || '').split(',').map((s) => parseInt(s.trim(), 10));
    } else if (v === '-h' || v === '--help') usage();
    else if (v.startsWith('--')) usage(`unknown option: ${v}`);
    else if (!a.target) a.target = v;
    else usage(`unexpected argument: ${v}`);
  }
  if (!a.target) usage('missing <url-or-html-file>');
  if (!a.widths.length || a.widths.some((w) => !Number.isInteger(w) || w < 100 || w > 10000)) {
    usage('--widths must be comma-separated integers between 100 and 10000');
  }
  if (a.out === undefined || a.name === undefined) usage('option needs a value');
  return a;
}

function loadPlaywright() {
  const requirers = [createRequire(process.cwd() + '/'), createRequire(import.meta.url)];
  for (const name of ['playwright', 'playwright-core']) {
    for (const req of requirers) {
      try {
        const mod = req(name);
        let version = 'unknown';
        try { version = req(`${name}/package.json`).version; } catch { /* keep unknown */ }
        return { mod, name, version };
      } catch { /* try next */ }
    }
  }
  return null;
}

function slugify(s) {
  const out = String(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
  return out || 'page';
}

function deriveSlug(target, isUrl) {
  if (!isUrl) return slugify(path.basename(target, path.extname(target)));
  try {
    const u = new URL(target);
    const segs = u.pathname.split('/').filter(Boolean);
    const last = segs.length ? segs[segs.length - 1].replace(/\.[a-z0-9]+$/i, '') : '';
    return slugify(last || u.hostname);
  } catch {
    return 'page';
  }
}

async function launch(chromium) {
  const errors = [];
  for (const opts of [{}, { channel: 'chrome' }, { channel: 'msedge' }]) {
    try {
      return { browser: await chromium.launch(opts), via: opts.channel || 'bundled chromium' };
    } catch (e) {
      errors.push(`${opts.channel || 'bundled chromium'}: ${String(e.message).split('\n')[0]}`);
    }
  }
  throw new Error('could not launch a browser:\n  ' + errors.join('\n  '));
}

const PLACEHOLDERS = [/lorem ipsum/i, /\bTODO\b/, /\bFIXME\b/, /\[PLACEHOLDER\]/i];

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const isUrl = /^[a-z][a-z0-9+.-]*:\/\//i.test(args.target);
  let url = args.target;
  if (isUrl && !/^(https?|file):\/\//i.test(args.target)) usage('only http:, https: and file: targets are accepted');
  if (!isUrl) {
    const abs = path.resolve(args.target);
    if (!fs.existsSync(abs)) usage(`file not found: ${args.target}`);
    url = pathToFileURL(abs).href;
  }

  const pw = loadPlaywright();
  if (!pw) {
    console.error('Playwright not found. Install it with: npm i -D playwright  then  npx playwright install chromium');
    console.error('Or, to use an installed Chrome or Edge instead: npm i -D playwright-core');
    process.exit(1);
  }

  const slug = args.name ? slugify(args.name) : deriveSlug(args.target, isUrl);
  const outDir = path.resolve(args.out || path.join('_workspace', 'design_evidence', slug));
  // Never write through a link: a project could point the evidence folder, or a file in it,
  // somewhere else.
  const isLink = (p) => { try { return fs.lstatSync(p).isSymbolicLink(); } catch { return false; } };
  const refuseLink = (p) => {
    if (isLink(p)) throw new Error(`refusing to write: ${p} is a symbolic link`);
  };
  refuseLink(outDir);
  fs.mkdirSync(outDir, { recursive: true });

  const { browser, via } = await launch(pw.mod.chromium);
  const screenshots = [];
  const placeholderHits = [];
  try {
    for (const width of args.widths) {
      const context = await browser.newContext({
        viewport: { width, height: 900 },
        reducedMotion: args.motion ? 'no-preference' : 'reduce',
      });
      const page = await context.newPage();
      await page.goto(url, { waitUntil: 'load', timeout: 45000 });
      await page.waitForLoadState('networkidle', { timeout: 15000 }).catch(() => {});
      if (args.wait) await page.waitForTimeout(args.wait);
      const file = `${width}.png`;
      refuseLink(path.join(outDir, file));
      const buf = await page.screenshot({ path: path.join(outDir, file), fullPage: true });
      const horizontal = await page.evaluate(
        () => document.documentElement.scrollWidth > document.documentElement.clientWidth);
      // Content can run past the edge without the page scrolling (a parent with overflow hidden
      // clips it). List what sticks out, so a clipped layout is not reported as clean.
      const pastEdge = await page.evaluate(() => {
        const vw = document.documentElement.clientWidth;
        const out = [];
        for (const el of document.body ? document.body.querySelectorAll('*') : []) {
          const r = el.getBoundingClientRect();
          if (r.width < 2 || r.height < 2) continue;
          const cs = getComputedStyle(el);
          if (cs.visibility === 'hidden' || cs.display === 'none' || cs.position === 'fixed') continue;
          if (r.right > vw + 1 || r.left < -1) {
            const cls = typeof el.className === 'string' && el.className.trim()
              ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '';
            // The page controls these strings; keep only safe characters and cap the length.
            out.push(`${el.tagName.toLowerCase()}${el.id ? '#' + el.id : ''}${cls}`
              .replace(/[^A-Za-z0-9_#.-]/g, '').slice(0, 64));
            if (out.length >= 5) break;
          }
        }
        return out;
      });
      const text = await page.evaluate(() => (document.body ? document.body.innerText : ''));
      for (const re of PLACEHOLDERS) {
        const m = text.match(re);
        if (m) placeholderHits.push({ width, text: m[0] });
      }
      screenshots.push({
        width, file, sha256: createHash('sha256').update(buf).digest('hex'),
        horizontal_scroll: horizontal, past_edge: pastEdge,
      });
      await context.close();
    }
  } finally {
    await browser.close();
  }

  const evidence = {
    target: args.target,
    captured_at: new Date().toISOString(),
    tool: `${pw.name} ${pw.version}`,
    reduced_motion: !args.motion,
    wait_ms: args.wait,
    screenshots,
    placeholder_hits: placeholderHits,
    checks: {
      no_horizontal_scroll: screenshots.some((s) => s.horizontal_scroll) ? 'FAIL' : 'PASS',
      // LOOK is not a failure: something extends past the edge. It may be clipped content or a
      // deliberate bleed. Open the screenshot and decide.
      nothing_past_edge: screenshots.some((s) => s.past_edge.length) ? 'LOOK' : 'PASS',
      no_placeholders: placeholderHits.length ? 'FAIL' : 'PASS',
      contrast: 'NOT_TESTED',
      token_drift: 'NOT_TESTED',
    },
  };
  const evPath = path.join(outDir, 'evidence.json');
  refuseLink(evPath);
  const tmpPath = path.join(outDir, `.evidence-${process.pid}.tmp`);
  fs.writeFileSync(tmpPath, JSON.stringify(evidence, null, 2) + '\n');
  fs.renameSync(tmpPath, evPath);
  console.log(`captured ${screenshots.length} width(s) with ${via} into ${outDir}`);
  console.log(`checks: ${JSON.stringify(evidence.checks)}`);
}

main().catch((e) => {
  console.error(`capture failed: ${e && e.message ? e.message : e}`);
  process.exit(1);
});
