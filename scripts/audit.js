// Browser audit: phone speed under slow 4G, layout overflow, accessibility (axe) and unused CSS.
// Setup:  npm i playwright axe-core   (then: npx playwright install chromium if needed)
// Usage:  node audit.js http://localhost:8000 / /blog/ /blog/some-guide/
// Serve the site first with compression, like a real host:  node serve_gzip.js <site-folder> 8091   (python's http.server does not gzip and understates speed)
const { chromium } = require('playwright'); const fs = require('fs');
const axeSrc = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const base = process.argv[2], paths = process.argv.slice(3).length ? process.argv.slice(3) : ['/'];
(async () => { const b = await chromium.launch();
  for (const path of paths) {
    const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true });
    const p = await c.newPage(); const cdp = await c.newCDPSession(p);
    await cdp.send('Network.enable');
    await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6 * 1024 * 1024 / 8, uploadThroughput: 750 * 1024 / 8 });
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
    let bytes = 0, reqs = 0; cdp.on('Network.loadingFinished', e => { bytes += e.encodedDataLength; reqs++; });
    await p.addInitScript(() => { window.__l = 0; window.__c = 0; window.__e = '';
      new PerformanceObserver(l => { for (const e of l.getEntries()) { window.__l = e.startTime; const n = e.element; window.__e = n ? (n.tagName + (n.id ? '#' + n.id : '') + (n.className && typeof n.className === 'string' ? '.' + n.className.split(' ')[0] : '') + (n.closest && n.closest('.rv,.reveal') ? ' [inside a reveal animation: remove it from above-the-fold content]' : '')) : ''; } }).observe({ type: 'largest-contentful-paint', buffered: true });
      new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__c += e.value; }).observe({ type: 'layout-shift', buffered: true }); });
    const errs = []; p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.goto(base + path, { waitUntil: 'load' }); await p.waitForTimeout(2500);
    const m = await p.evaluate(() => ({ lcp: Math.round(window.__l), el: window.__e, cls: +window.__c.toFixed(3), over: document.documentElement.scrollWidth - document.documentElement.clientWidth }));
    await p.addStyleTag({ content: '*{transition:none!important;animation:none!important}' });
    await p.evaluate(() => document.querySelectorAll('.rv,.reveal').forEach(e => e.classList.add('in', 'visible'))); await p.waitForTimeout(400);
    await p.addScriptTag({ content: axeSrc });
    const r = await p.evaluate(async () => await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] }));
    console.log(path.padEnd(50), 'LCP', m.lcp + 'ms', '(target < 2500)', 'CLS', m.cls, '(< 0.1)', 'KB', Math.round(bytes / 1024), 'reqs', reqs, 'overflow', m.over, 'console errors', errs.length);
    console.log('   LCP element:', m.el || 'n/a');
    console.log('   accessibility:', r.violations.length ? r.violations.map(v => v.id + '(' + v.nodes.length + ') e.g. ' + v.nodes[0].html.slice(0, 110)).join('\n      ') : 'no violations');
    await c.close(); }
  await b.close(); })();
