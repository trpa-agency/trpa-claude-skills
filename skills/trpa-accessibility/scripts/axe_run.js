// Run axe-core against the page that is open in the browser, for WCAG 2.2 A and AA.
// Paste the whole file into the built-in browser's javascript tool, or the DevTools console.
// It loads axe-core from a pinned CDN version, runs it, and returns a compact summary.
// If the page's Content Security Policy blocks the script, run Lighthouse in Chrome DevTools instead.
(async () => {
  const AXE = 'https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.2/axe.min.js';
  if (!window.axe) {
    // ArcGIS SDK pages define an AMD loader; hide it so axe attaches to window
    const amd = window.define;
    window.define = undefined;
    try {
      await new Promise((ok, fail) => {
        const s = document.createElement('script');
        s.src = AXE; s.onload = ok; s.onerror = () => fail(new Error('axe-core blocked or unreachable'));
        document.head.appendChild(s);
      });
    } finally {
      window.define = amd;
    }
  }
  const r = await axe.run(document, {
    runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] },
    resultTypes: ['violations', 'incomplete']
  });
  const pack = list => list.map(v => ({
    id: v.id,
    impact: v.impact,
    sc: v.tags.filter(t => /^wcag\d{3,4}$/.test(t)).map(t => { const d = t.slice(4); return `${d[0]}.${d[1]}.${d.slice(2)}`; }),
    help: v.help,
    count: v.nodes.length,
    targets: v.nodes.slice(0, 5).map(n => n.target.join(' ')),
    why: v.nodes[0] && (v.nodes[0].failureSummary || '').split('\n').slice(0, 3).join(' | ')
  }));
  return {
    url: location.href,
    axe: axe.version,
    violations: pack(r.violations),
    needsReview: pack(r.incomplete).map(({ id, help, count }) => ({ id, help, count }))
  };
})();
