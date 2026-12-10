MODAL_CSS = r"""
  a.book { display:block; background:none; color:inherit; text-decoration:none; cursor:pointer; }
  a.book .cover { aspect-ratio:3/4; display:flex; justify-content:center; align-items:flex-end; }
  a.book img { display:block; height:100%; width:auto; max-width:100%; transition:box-shadow .2s; }
  a.book:hover img { box-shadow:0 12px 30px rgba(0,0,0,.28); }
  a.book:focus-visible { outline:2px solid var(--ink); outline-offset:3px; }
  .meta p { display:-webkit-box; -webkit-line-clamp:5; -webkit-box-orient:vertical; overflow:hidden; }
  .isbn { display:flex; justify-content:space-between; gap:8px; }
  .more { color:var(--ink); font-weight:600; white-space:nowrap; }
  dialog#book { border:none; padding:0; width:min(1240px, 94vw); height:min(780px, 92vh); max-height:none; overflow:hidden; background:var(--bg); color:var(--ink);
                box-shadow:0 30px 80px rgba(0,0,0,.35); }
  dialog#book::backdrop { background:rgba(29,29,27,.55); }
  .dlg { display:grid; grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr); height:100%; }
  .dlg-media { background:#e8e5df; padding:32px; display:flex; flex-direction:column; gap:16px; overflow:hidden; min-height:0; }
  .dlg-main { display:flex; align-items:center; justify-content:center; min-height:0; flex:1; }
  .dlg-main { position:relative; }
  .dlg-main img { max-width:100%; max-height:100%; object-fit:contain; box-shadow:0 10px 30px rgba(0,0,0,.2); }
  .dlg-main img { flex:none; }
  .thumbs { display:flex; gap:8px; flex-wrap:nowrap; overflow-x:auto; overflow-y:hidden; flex:none; }
  .tstrip { display:flex; align-items:center; gap:4px; flex:none; }
  .tstrip:has(.thumbs:empty) { display:none; }
  .thumbs { scrollbar-width:none; scroll-snap-type:x mandatory; }
  .thumbs::-webkit-scrollbar { display:none; }
  .thumbs button { scroll-snap-align:start; }
  .tscroll { flex:none; height:72px; width:24px; border:none; padding:0; background:none; cursor:pointer; color:var(--ink); display:flex; align-items:center; justify-content:center; transition:color .15s; }
  .tscroll svg { width:8px; height:14px; }
  .tscroll:hover { color:var(--hover); }
  .tscroll:disabled { visibility:hidden; cursor:default; }
  .tstrip.fits .tscroll { display:none; }
  .thumbs button { border:2px solid transparent; padding:0; background:none; cursor:pointer; width:72px; height:72px; flex:none; box-sizing:border-box; }
  .thumbs button img { width:100%; height:100%; object-fit:cover; display:block; }
  .thumbs button[aria-current="true"] { border-color:var(--ink); }
  .dlg-text { padding:26px 44px 22px; overflow:auto; display:flex; flex-direction:column; }
  .dlg-text .band { display:flex; align-items:center; gap:10px; font-size:12px; letter-spacing:.06em; text-transform:uppercase; color:var(--mute); }
  .dlg-text .band .vol { color:var(--ink); font-weight:700; }
  .dlg-text .band .ser { font-weight:600; color:var(--ink); }
  .dlg-text .band span + span::before { content:'/'; margin-right:10px; color:var(--mute); font-weight:400; }
  .dlg-text h2 { font-size:28px; line-height:1.15; margin:6px 0 0; font-weight:400; }
  .dlg-text h2 .t1 { display:block; font-weight:700; }
  .dlg-text h2 .t2 { display:block; }
  .dlg-text .authors { font-size:16px; color:var(--mute); margin-top:18px; }
  .dlg-text p.desc { font-size:16px; line-height:1.55; margin:0; }
  .dlg-text h4 { font-size:11px; text-transform:uppercase; letter-spacing:.08em; color:var(--mute); margin:0 0 5px; font-weight:600; }
  .dlg-top { flex:1; min-height:0; overflow:hidden; }
  .dlg-top > div { margin-top:24px; }
  .dlg-top > .dlg-head { margin-top:0; }
  .dlg-bottom { margin-top:auto; padding:16px 0 8px; display:flex; flex-direction:column; gap:14px; }
  .dlg-bottom .sect-facts { background:#fff; padding:16px 20px 18px; }
  .dlg-bottom .facts { grid-template-columns:112px minmax(0,1fr); }
  .facts dd.links { display:flex; flex-wrap:wrap; gap:4px 18px; }
  .facts { display:grid; grid-template-columns:max-content 1fr; gap:4px 20px; margin:0; font-size:13px; }
  .facts dt { color:var(--mute); }
  .facts dd { margin:0; }
  .dlg-text ul { margin:0; padding:0; list-style:none; font-size:13px; line-height:1.55; }
  .dlg-text ul.notes, .dlg-text ul.contents { font-size:16px; line-height:1.55; }
  .dlg-text ul.notes li + li { margin-top:6px; }
  .dlg-text ul.contents li { display:inline; }
  .dlg-text ul.contents li + li::before { content:' '; }
  .links { display:flex; flex-wrap:wrap; gap:6px 22px; font-size:13px; }
  .links a { color:var(--ink); }
  .links a, .dlg-close, .dlg-nav button { transition:color .15s; }
  .links a:hover, .dlg-close:hover, .dlg-nav button:hover { color:var(--hover); }
  dialog#book:focus { outline:none; }
  .dlg-close { position:absolute; top:14px; right:14px; width:40px; height:40px; padding:0; border:none; background:transparent; cursor:pointer; color:var(--ink); display:flex; align-items:center; justify-content:center; }
  .dlg-close svg { display:block; width:16px; height:16px; }
  .dlg-nav { display:flex; justify-content:space-between; padding-top:12px; font-size:14px; }
  .dlg-nav button { background:none; border:none; cursor:pointer; font:inherit; font-weight:700; color:var(--ink); padding:4px 0; }
  .dlg-nav button:disabled { visibility:hidden; }
  .dlg-nav button { display:inline-flex; align-items:center; gap:8px; }
  .dlg-nav button svg { width:7px; height:12px; display:block; }
  @media (max-height:847px) { .dlg-top { flex:none; overflow:visible; } .dlg-bottom { height:auto; margin-top:24px; padding-bottom:16px; } .dlg-nav { margin-top:auto; } }
  @media (max-width:860px) { .dlg { grid-template-columns:1fr; max-height:none; } dialog#book { overflow:auto; }
    .dlg-main { min-height:260px; } .dlg-text { padding:28px 22px; } }
"""

MODAL_JS = r"""
<dialog id="book" aria-labelledby="dlg-title" tabindex="-1">
  <button class="dlg-close" aria-label="Close"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 2L14 14M14 2L2 14" stroke="currentColor" stroke-width="2.2" stroke-linecap="square"/></svg></button>
  <div class="dlg">
    <div class="dlg-media"><div class="dlg-main"><img alt=""></div><div class="tstrip"><button type="button" class="tscroll l" aria-label="Scroll thumbnails left"><svg viewBox="0 0 8 14" aria-hidden="true"><path d="M7 1L1 7l6 6" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><div class="thumbs"></div><button type="button" class="tscroll r" aria-label="Scroll thumbnails right"><svg viewBox="0 0 8 14" aria-hidden="true"><path d="M1 1l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2"/></svg></button></div></div>
    <div class="dlg-text">
      <div class="dlg-top">
        <div class="dlg-head">
          <div class="band"></div>
          <div class="authors"></div>
          <h2 id="dlg-title"></h2>
        </div>
        <div class="sect-desc"><h4>About the book</h4><p class="desc"></p></div>
        <div class="sect-contents"><h4>Contents</h4><ul class="contents"></ul></div>
        <div class="sect-notes"><h4>Notes</h4><ul class="notes"></ul></div>
      </div>
      <div class="dlg-bottom">
        <div class="sect-facts"><dl class="facts"></dl></div>
      </div>
      <div class="dlg-nav"><button class="prev"><svg viewBox="0 0 8 14" aria-hidden="true"><path d="M7 1L1 7l6 6" fill="none" stroke="currentColor" stroke-width="2"/></svg>Previous</button><button class="next">Next<svg viewBox="0 0 8 14" aria-hidden="true"><path d="M1 1l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2"/></svg></button></div>
    </div>
  </div>
</dialog>
<script>
(() => {
  const head = document.querySelector('.bar');
  const onScroll = () => head.classList.toggle('stuck', scrollY > 30);
  addEventListener('scroll', onScroll, {passive: true}); onScroll();

  const BOOKS = JSON.parse(document.getElementById('books-data').textContent);
  const order = [...document.querySelectorAll('a.book')].map(a => a.dataset.id);
  const dlg = document.getElementById('book');
  const $ = s => dlg.querySelector(s);
  const el = (tag, props = {}, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };
  let current = null;

  const TW = 80;
  function updTs() {
    const strip = $('.tstrip'), t = $('.thumbs'), n = t.children.length;
    if (!n || !strip.clientWidth) return;
    const fits = n * TW - 8 <= strip.clientWidth;
    strip.classList.toggle('fits', fits);
    if (fits) { t.style.width = ''; return; }
    const k = Math.max(1, Math.floor((strip.clientWidth - 2 * 28 + 8) / TW));
    t.style.width = (k * TW - 8) + 'px';
    const max = t.scrollWidth - t.clientWidth;
    $('.tscroll.l').disabled = t.scrollLeft <= 1;
    $('.tscroll.r').disabled = t.scrollLeft >= max - 1;
  }
  const page = d => { const t = $('.thumbs'); t.scrollBy({left: d * (t.clientWidth + 8), behavior: 'smooth'}); };
  $('.thumbs').addEventListener('scroll', updTs);
  addEventListener('resize', updTs);
  $('.tscroll.l').onclick = () => page(-1);
  $('.tscroll.r').onclick = () => page(1);
  function fitMain() {
    const main = $('.dlg-main img'), box = $('.dlg-main');
    if (!main.naturalWidth || !box.clientHeight) return;
    const strip = $('.tstrip'), hasStrip = getComputedStyle(strip).display !== 'none';
    const h = box.clientHeight - (hasStrip ? 0 : 72 + 16);
    const k = Math.min(box.clientWidth / main.naturalWidth, h / main.naturalHeight);
    main.style.width = Math.floor(main.naturalWidth * k) + 'px';
    main.style.height = Math.floor(main.naturalHeight * k) + 'px';
  }
  addEventListener('resize', fitMain);
  function show(img, title) {
    const main = $('.dlg-main img'); main.onload = fitMain; main.src = img; main.alt = title;
    if (main.complete) fitMain();
    $('.thumbs').querySelectorAll('button').forEach(b => { b.setAttribute('aria-current', b.dataset.src === img); if (b.dataset.src === img) b.scrollIntoView({block: 'nearest', inline: 'nearest'}); });
  }
  function render(id) {
    const b = BOOKS[id]; if (!b) return false;
    current = id;
    $('.band').replaceChildren(el('span', {className: 'ser', textContent: b.series}), el('span', {className: 'vol', textContent: b.label.split(' · ')[0]}), el('span', {textContent: b.label.split(' · ').slice(1).join(' · ')}));
    const parts = b.title.split(' · ');
    $('#dlg-title').replaceChildren(el('span', {className: 't1', textContent: parts[0]}), ...parts.slice(1).map(p => el('span', {className: 't2', textContent: p})));
    $('.authors').textContent = b.authors;
    $('.desc').textContent = b.desc;
    const imgs = [b.cover, ...b.gallery].filter(Boolean);
    const thumbs = $('.thumbs'); if (thumbs.contains(document.activeElement)) dlg.focus(); thumbs.replaceChildren();
    if (imgs.length > 1) imgs.forEach((src, i) => {
      const btn = el('button', {type: 'button', title: i ? 'Photo ' + i : 'Cover'}, el('img', {src, alt: '', loading: 'lazy'}));
      btn.dataset.src = src; btn.onclick = () => show(src, b.title); thumbs.append(btn);
    });
    show(imgs[0] || '', b.title);
    thumbs.scrollLeft = 0; updTs();
    const facts = $('.facts'); facts.replaceChildren();
    Object.entries(b.facts).forEach(([k, v]) => facts.append(el('dt', {textContent: k}), el('dd', {textContent: v})));
    if (b.links.length) facts.append(el('dt', {textContent: 'Links'}), el('dd', {className: 'links'}, ...b.links.map(([t, href]) => el('a', {href, textContent: t + ' ↗', target: '_blank', rel: 'noopener'}))));
    $('.sect-facts').hidden = !Object.keys(b.facts).length && !b.links.length;
    for (const key of ['contents', 'notes']) {
      $('.' + key).replaceChildren(...b[key].map(t => el('li', {textContent: key === 'contents' && !/[.?!]$/.test(t) ? t + '.' : t})));
      $('.sect-' + key).hidden = !b[key].length;
    }
    const i = order.indexOf(id);
    $('.prev').disabled = i <= 0; $('.next').disabled = i >= order.length - 1;
    $('.dlg-text').scrollTop = 0; $('.dlg-media').scrollTop = 0;
    return true;
  }
  function open(id, push) {
    if (!render(id)) return;
    if (!dlg.open) { dlg.showModal(); dlg.focus(); }
    fitMain(); updTs();
    if (push) history.pushState(null, '', '#' + id); else history.replaceState(null, '', '#' + id);
  }
  function close() { if (dlg.open) dlg.close(); }
  dlg.addEventListener('close', () => { if (BOOKS[location.hash.slice(1)]) history.pushState(null, '', location.pathname + location.search); });
  document.querySelectorAll('a.book').forEach(a => a.addEventListener('click', ev => { ev.preventDefault(); open(a.dataset.id, true); }));
  $('.dlg-close').onclick = close;
  dlg.addEventListener('click', ev => { if (ev.target === dlg) close(); });
  const step = d => { const i = order.indexOf(current) + d; if (order[i]) open(order[i], false); };
  $('.prev').onclick = () => step(-1); $('.next').onclick = () => step(1);
  document.addEventListener('keydown', ev => {
    if (!dlg.open || ev.altKey || ev.ctrlKey || ev.metaKey) return;
    if (ev.key === 'ArrowLeft') { ev.preventDefault(); step(-1); }
    if (ev.key === 'ArrowRight') { ev.preventDefault(); step(1); }
  });
  const fromHash = () => { const id = location.hash.slice(1); if (BOOKS[id]) open(id, false); else close(); };
  window.addEventListener('popstate', fromHash);
  fromHash();
})();
</script>
"""
