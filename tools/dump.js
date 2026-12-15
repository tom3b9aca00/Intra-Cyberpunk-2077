// Dump d'une page de l'intra, au format des fichiers *_dump.txt.
// À coller dans la console du navigateur (F12 → Console), page chargée.
// Télécharge <chemin_de_la_page>_dump.txt (ou le copie si DOWNLOAD = false).
(() => {
  const ROOT = 'main';      // 'body' pour toute la page (menu compris)
  const DOWNLOAD = true;    // false : copie dans le presse-papiers
  const ANON = true;        // masque login, identifiants (UUID) et poste
  const LOGIN = '';         // ton login, si la détection automatique échoue

  const KEEP = /^(href|src|role|type|aria-label|aria-current|aria-expanded|aria-selected|data-[\w-]+)$/;
  const DROP = new Set(['data-html']);   // HTML recopié par Intra+ : du bruit
  const SKIP = new Set(['SCRIPT', 'STYLE', 'NOSCRIPT', 'TEMPLATE']);

  // Le login est lu sur le Home, puis gardé pour anonymiser les autres pages.
  const homeLogin = location.pathname === '/student/home'
    && document.querySelector('main h1 span')?.textContent.trim();
  if (homeLogin) localStorage.setItem('dump-login', homeLogin);
  const login = LOGIN || homeLogin || localStorage.getItem('dump-login') || '';

  const anon = s => !ANON ? s : s
    .replace(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/gi, '<uuid>')
    .replace(/\bc\d+r\d+s\d+\b/gi, '<poste>')
    // logins des autres étudiants dans les corrections
    .replace(/(corrig\S*\s+(?:par\s+)?)(?!<)([a-z][\w-]{1,15})(\s+sur\b)/gi, '$1<login-autre>$3')
    .replace(/\b(?!Tu\b)([a-z][\w-]{1,15})(\s+va\s+te\s+corriger)/gi, '<login-autre>$2')
    .replace(login ? new RegExp(`\\b${login.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\b`, 'gi') : /$^/, '<login>');

  const attr = v => v.startsWith('data:')
    ? v.slice(0, 40) + '…'
    : v.length > 300 ? v.slice(0, 300) + '…' : v;

  const lines = [location.href, ''];
  const walk = (el, d) => {
    if (SKIP.has(el.tagName)) return;
    let s = '<' + el.tagName.toLowerCase();
    for (const c of el.classList) s += '.' + c;
    for (const a of el.attributes)
      if (KEEP.test(a.name) && !DROP.has(a.name)) s += ` ${a.name}="${attr(a.value)}"`;
    s += '>';
    // morceaux de texte séparés par une espace (sinon « M2 » + « 22 jours » = « M222 jours »)
    const t = [...el.childNodes].filter(n => n.nodeType === 3)
      .map(n => n.textContent.replace(/\s+/g, ' ').trim()).filter(Boolean).join(' ');
    if (t) s += ` "${t.length > 200 ? t.slice(0, 200) + '…' : t}"`;
    lines.push('  '.repeat(d) + anon(s));
    if (el.tagName.toLowerCase() === 'svg') return;   // pas le détail des icônes
    for (const c of el.children) walk(c, d + 1);
  };
  walk(document.querySelector(ROOT) || document.body, 0);
  lines[0] = anon(lines[0]);

  const out = lines.join('\n');
  const name = (location.pathname.replace(/^\/|\/$/g, '').replace(/\//g, '_') || 'home') + '_dump.txt';
  if (!DOWNLOAD) { copy(out); console.log(`Dump copié : ${lines.length} lignes`); return; }
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([out], { type: 'text/plain' }));
  a.download = anon(name);
  a.click();
  console.log(`Dump : ${lines.length} lignes → ${a.download}`);
})();
