// Contents list, mail buttons and the working examples. No data leaves the page.
{
  const h = (tag, props = {}, ...kids) => {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(props)) {
      if (k.startsWith('on')) n.addEventListener(k.slice(2), v);
      else if (v === true) n.setAttribute(k, '');
      else if (v !== false && v != null) n.setAttribute(k, v);
    }
    n.append(...kids.flat().filter(k => k != null && k !== false));
    return n;
  };

  // Marks the section being read in the contents list beside the page
  const links = [...document.querySelectorAll('.toc a')];
  if (links.length) {
    const sections = links.map(a => document.querySelector(a.getAttribute('href')));
    let clicked = -1;
    const mark = () => {
      let now = 0;
      sections.forEach((s, i) => { if (s.getBoundingClientRect().top < innerHeight * 0.4) now = i; });
      if (clicked >= 0) now = clicked;
      links.forEach((a, i) => i === now ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
    };
    links.forEach((a, i) => a.addEventListener('click', () => { clicked = i; mark(); }));
    for (const type of ['wheel', 'touchmove', 'keydown', 'pointerdown']) addEventListener(type, () => { clicked = -1; }, { passive: true });
    addEventListener('scroll', mark, { passive: true });
    mark();
  }

  document.querySelectorAll('.menu').forEach(m => {
    document.addEventListener('click', ev => { if (!m.contains(ev.target)) m.open = false; });
    m.addEventListener('keydown', ev => { if (ev.key === 'Escape') { m.open = false; m.firstElementChild.focus(); } });
  });

  document.querySelectorAll('[data-copy]').forEach(b => {
    const label = b.textContent;
    b.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = b.dataset.done; setTimeout(() => { b.textContent = label; }, 2000); } catch { /* the address is visible beside the button */ }
    });
  });

  document.querySelectorAll('form.ask').forEach(f => f.addEventListener('submit', ev => {
    ev.preventDefault();
    const d = new FormData(f);
    location.href = `mailto:${f.dataset.to}?subject=${encodeURIComponent(f.dataset.subject + ': ' + d.get('topic'))}&body=${encodeURIComponent(d.get('msg'))}`;
  }));

  const demos = {
    calls(box, t) {
      let rows = t.rows.map(([what, where, status, urgent]) => ({ what, where, status, urgent }));
      let filter = -1, adding = false;
      const draw = focus => {
        const shown = rows.filter(r => filter < 0 || r.status === filter);
        const tab = (name, i) => h('button', { type: 'button', 'aria-pressed': String(filter === i), id: 'f' + i, onclick: () => { filter = i; draw('f' + i); } }, name, h('span', {}, String(i < 0 ? rows.length : rows.filter(r => r.status === i).length)));
        const what = h('input', { name: 'what', required: true, maxlength: 60, id: 'what' });
        const where = h('input', { name: 'where', maxlength: 40 });
        const urgent = h('input', { type: 'checkbox' });
        box.replaceChildren(h('div', { class: 'dc calls' },
          h('div', { class: 'top' }, h('h3', {}, t.title), !adding && h('button', { type: 'button', class: 'go', id: 'new', onclick: () => { adding = true; draw('what'); } }, t.add)),
          adding && h('form', { onsubmit: ev => { ev.preventDefault(); if (!what.value.trim()) return; rows = [{ what: what.value.trim(), where: where.value.trim(), status: 0, urgent: urgent.checked }, ...rows]; adding = false; filter = -1; draw('s0'); } },
            h('label', {}, t.what, what), h('label', {}, t.where, where), h('label', { class: 'ck' }, urgent, t.urgent),
            h('div', { class: 'acts' }, h('button', { class: 'go' }, t.save), h('button', { type: 'button', class: 'pl', onclick: () => { adding = false; draw('new'); } }, t.cancel))),
          h('div', { class: 'tabs' }, tab(t.all, -1), t.status.map(tab)),
          shown.length ? h('ul', { class: 'rows' }, shown.map(r => { const i = rows.indexOf(r); return h('li', {},
            h('span', { class: 'wt' }, r.what, r.urgent && r.status < 2 ? h('em', {}, t.urgent) : null), h('span', { class: 'wh' }, r.where),
            h('button', { type: 'button', class: 'sts s' + r.status, id: 's' + i, 'aria-label': `${t.advance} ${r.what}, ${t.status[r.status]}`, onclick: () => { r.status = (r.status + 1) % 3; draw('s' + i); } }, t.status[r.status])); })) : h('p', { class: 'empty' }, t.none)));
        if (focus) (box.querySelector('#' + CSS.escape(focus)) || box.querySelector('[aria-pressed=true]')).focus({ preventScroll: true });
      };
      draw();
    },
    steps(box, t) {
      let done = 0;
      const draw = move => {
        const n = t.steps.length;
        box.replaceChildren(h('div', { class: 'dc steps' },
          h('div', { class: 'top' }, h('h3', {}, t.title), h('span', { role: 'status' }, `${done}/${n} ${t.of}`)),
          h('div', { class: 'bar' }, h('i', { style: `width:${done / n * 100}%` })),
          h('ol', {}, t.steps.map(([text, warn], i) => h('li', { class: i < done ? 'ok' : i === done ? 'now' : 'lock' },
            warn && i === done ? h('p', { class: 'warn' }, warn) : null,
            h('label', {}, (() => { const c = h('input', { type: 'checkbox', disabled: i > done || i < done - 1 }); c.checked = i < done; c.addEventListener('change', () => { done = c.checked ? i + 1 : i; draw(true); }); return c; })(), h('span', {}, text))))),
          done === n && h('div', { class: 'fin' }, h('p', {}, t.done), h('button', { type: 'button', class: 'go', onclick: () => { done = 0; draw(true); } }, t.again))));
        if (move) (box.querySelector('.now input') || box.querySelector('.fin button')).focus({ preventScroll: true });
      };
      draw();
    },
    quiz(box, t) {
      let at = 0, right = 0, pick = -1;
      const draw = focus => {
        const n = t.items.length;
        if (at === n) box.replaceChildren(h('div', { class: 'dc quiz' }, h('div', { class: 'top' }, h('h3', {}, t.title)), h('p', { class: 'score', role: 'status' }, h('b', {}, `${right}/${n}`), ' ' + t.score), h('button', { type: 'button', class: 'go', id: 'nx', onclick: () => { at = right = 0; pick = -1; draw('.q'); } }, t.again)));
        else {
          const [q, options, good, why] = t.items[at];
          box.replaceChildren(h('div', { class: 'dc quiz' },
            h('div', { class: 'top' }, h('h3', {}, t.title), h('span', {}, `${t.q} ${at + 1}/${n}`)),
            h('p', { class: 'q', tabindex: '-1' }, q),
            h('div', { class: 'opts' }, options.map((o, i) => h('button', { type: 'button', 'aria-disabled': pick >= 0 ? 'true' : null, class: pick < 0 ? '' : i === good ? 'good' : i === pick ? 'bad' : 'off', onclick: () => { if (pick >= 0) return; pick = i; if (i === good) right++; draw('#nx'); } }, o))),
            pick >= 0 && h('div', { class: 'why' }, h('p', { role: 'status' }, h('b', {}, pick === good ? t.yes : t.no), ' ' + why), h('button', { type: 'button', class: 'go', id: 'nx', onclick: () => { at++; pick = -1; draw(at === n ? '#nx' : '.q'); } }, at === n - 1 ? t.end : t.next))));
        }
        if (focus) box.querySelector(focus).focus({ preventScroll: true });
      };
      draw();
    },
    choice(box, t) {
      const say = h('p', { class: 'say', role: 'status' }), dot = h('i');
      const inputs = t.items.map(([q]) => h('input', { type: 'range', min: 1, max: 5, value: 3, 'aria-label': q }));
      const count = () => {
        const sum = inputs.reduce((s, x, i) => s + (x.value - 3) * t.items[i][3], 0);
        dot.style.insetInlineStart = (sum + 8) / 16 * 100 + '%';
        say.textContent = t.out[sum < -1 ? 0 : sum > 1 ? 2 : 1];
      };
      inputs.forEach(x => x.addEventListener('input', count));
      box.replaceChildren(h('div', { class: 'dc choice' }, h('div', { class: 'top' }, h('h3', {}, t.title)),
        h('div', { class: 'qs' }, t.items.map(([q, lo, hi], i) => h('div', {}, h('p', {}, q), inputs[i], h('div', { class: 'ends', 'aria-hidden': 'true' }, h('span', {}, lo), h('span', {}, hi))))),
        h('div', { class: 'lean' }, h('div', { class: 'ends' }, h('b', {}, t.buy), h('b', {}, t.build)), h('div', { class: 'rail', 'aria-hidden': 'true' }, dot), say)));
      count();
    },
    plan(box, t) {
      // Each stage starts when the one before it ends, minus an overlap
      const len = t.rows.map(r => r[1]);
      const lay = l => { let end = 0; return l.map((n, i) => { const s = Math.max(0, end - t.rows[i][2]); end = Math.max(end, s + n); return [s, end]; }); };
      const base = lay(len).at(-1)[1], scale = 20;
      const total = h('b'), diff = h('span');
      const bars = t.rows.map(() => h('i')), nums = t.rows.map(() => h('span', { class: 'n' }));
      const step = (i, d, sign, label) => h('button', { type: 'button', 'aria-label': `${label} ${t.rows[i][0]}`, onclick: () => { len[i] = Math.min(9, Math.max(1, len[i] + d)); if (lay(len).at(-1)[1] > scale) len[i] -= d; draw(); } }, sign);
      const draw = () => {
        const p = lay(len), end = p.at(-1)[1];
        p.forEach(([s], i) => { bars[i].style.marginInlineStart = s / scale * 100 + '%'; bars[i].style.width = len[i] / scale * 100 + '%'; nums[i].textContent = len[i]; });
        total.textContent = `${t.end} ${end}.`;
        diff.textContent = end === base ? t.base + '.' : `${Math.abs(end - base) === 1 ? t.one : `${Math.abs(end - base)} ${t.week}`} ${end > base ? t.late : t.early}.`;
        diff.className = end > base ? 'late' : '';
      };
      box.replaceChildren(h('div', { class: 'dc plan' }, h('div', { class: 'top' }, h('h3', {}, t.title), h('p', { role: 'status' }, total, ' ', diff)),
        h('ul', {}, t.rows.map(([name], i) => h('li', {}, h('span', { class: 'nm2' }, name), h('div', { class: 'ctl' }, step(i, -1, '−', t.less), nums[i], step(i, 1, '+', t.more), h('span', { class: 'wk' }, t.week)), h('div', { class: 'tr' }, bars[i]))))));
      draw();
    },
  };
  document.querySelectorAll('[data-demo]').forEach(d => demos[d.dataset.demo](d.querySelector('.stage'), JSON.parse(d.querySelector('script').textContent)));
}
