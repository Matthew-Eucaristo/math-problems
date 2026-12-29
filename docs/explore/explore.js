(() => {
  const button = document.querySelector('#copy-url');
  if (!button) return;
  const url = document.querySelector('[rel=canonical]').href;
  button.hidden = false;
  button.onclick = async () => {
    try {
      await navigator.clipboard.writeText(url);
      button.textContent = 'Link copied';
      setTimeout(() => button.textContent = 'Copy link', 2300);
    } catch {
      const field = document.querySelector('#address');
      field.hidden = false;
      field.value = url;
      field.select();
    }
  };
  const share = document.querySelector('#share');
  if (navigator.share) {
    share.hidden = false;
    share.onclick = async () => {
      try { await navigator.share({title: document.title, url}); }
      catch (err) { if (err.name !== 'AbortError') button.click(); }
    };
  }
})();

(() => {
  document.addEventListener('input', event => {
    const slider = event.target.closest('.viz input[data-sums]');
    if (!slider) return;
    const k = slider.value;
    slider.closest('.viz').querySelector('output').textContent =
      'k = ' + k + ' · b(k) = ' + slider.dataset.terms.split(',')[k] +
      ' · sum ≈ ' + slider.dataset.sums.split(',')[k];
  });
  document.addEventListener('click', event => {
    const button = event.target.closest('.viz button');
    if (!button) return;
    const fig = button.closest('.viz');
    const output = fig.querySelector('output');
    if (button.hasAttribute('data-panel')) {
      fig.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
      fig.querySelectorAll('.vpanel').forEach((panel,i) => panel.hidden = i !== Number(button.dataset.panel));
    } else if (button.dataset.color) {
      const color = button.dataset.color;
      const cells = fig.querySelectorAll('button');
      let count = 0;
      for (const cell of cells) {
        const active = cell.dataset.color === color;
        if (active) count++;
        cell.setAttribute('aria-pressed', String(active));
      }
      output.textContent = count + ' squares × ' + color + ' = ' + (count * Number(color)) +
        ' of the total cost ' + [...cells].reduce((sum, el) => sum + Number(el.dataset.color), 0) + '.';
    } else if (button.dataset.groups) {
      fig.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
      const groups = Number(button.dataset.groups);
      const size = 12 / groups;
      const a = Math.ceil(4 / size), b = Math.ceil(7 / size);
      output.textContent = 'Size ' + size + ' · Need ' + a + ' + ' + b + ' = ' + (a+b) + ' classes. ' +
        (a+b <= groups ? 'The 12 completes the last class.' : 'Only four are available. This split is impossible.');
    }
  });
})();

// Count relative to the printed row and column axes, including edge cells.
(() => {
  const steps = {H:[0,1], V:[1,0], D:[1,1], A:[1,-1]};
  document.addEventListener('click', event => {
    const button = event.target.closest('.strip button');
    if (!button || button.disabled) return;
    const strip = button.closest('.strip');
    const rule = strip.dataset, width = Number(rule.cols);
    const allowed = rule.allowed.split(',').map(Number);
    const cells = [...strip.querySelectorAll('[data-bit]')];
    const bits = button.hasAttribute('data-restore')
      ? [...rule.initial].map(Number)
      : cells.map(b => Number(b.dataset.bit) ^ Number(b === button));
    let bad = 0;
    cells.forEach((b,i) => {
      const row = Math.floor(i / width), col = i % width;
      let count = 0;
      for (const move of rule.moves) for (const sign of [-1,1]) {
        const [dr,dc] = steps[move];
        const x = row + sign*dr, y = col + sign*dc;
        if (x < 0 || x >= Number(rule.rows) || y < 0 || y >= width) continue;
        if ((bits[x*width+y] ^ bits[i]) === Number(rule.diff)) count++;
      }
      const fail = !allowed.includes(count);
      if (fail) bad++;
      b.dataset.bit = bits[i];
      b.querySelector('b').textContent = bits[i];
      b.querySelector('small').textContent = (fail ? '×' : '') + count;
      b.setAttribute('aria-pressed', String(Boolean(bits[i])));
      b.classList.toggle('outside',fail);
      b.setAttribute('aria-label','Row '+(row+1)+', column '+(col+1)+', bit '+bits[i]+
        ', count '+count+(fail ? ', outside rule' : ''));
    });
    strip.querySelector('output').textContent = bad
      ? bad + (bad === 1 ? ' cell fails.' : ' cells fail.')
      : 'All '+cells.length+' cells pass.';
  });
  document.addEventListener('input', event => {
    const input = event.target.closest('.strip input[data-length]');
    if (!input) return;
    const strip = input.closest('.strip');
    const c = strip.dataset.lag.split(',').map(BigInt);
    const num = strip.dataset.num.split(',').map(BigInt);
    const n = Number(input.value), a = [0n];
    for (let i = 1; i <= n; ++i) {
      let next = num[i] ?? 0n;
      for (let j = 1; j <= Math.min(i-1,c.length); ++j) next += c[j-1]*a[i-j];
      a.push(next);
    }
    strip.querySelector('.stripvalue').textContent = 'a('+n+') = '+a[n];
  });
})();

// December paper examples
(() => {
  document.addEventListener('click', event => {
    const button = event.target.closest('.viz button[data-vertex]');
    if (!button) return;
    const box = button.closest('.viz');
    button.setAttribute('aria-pressed', button.getAttribute('aria-pressed') !== 'true');
    const selected = Array.from(box.querySelectorAll('[data-vertex][aria-pressed=true]'),
                                b => Number(b.dataset.vertex));
    const valid = selected.length <= 1;
    box.querySelectorAll('circle').forEach((dot,i) => dot.setAttribute('fill',
      selected.includes(i + 1) ? (valid ? '#94dfba' : '#ffac93') : 'white'));
    box.querySelector('output').textContent =
      (selected.length ? '{'+selected.join(', ')+'}' : 'Empty set') +
      (valid ? ' · valid basis '+((selected[0] || 0)+1)+' of 5' : ' · invalid, two selected vertices share an edge');
  });
  document.addEventListener('input', event => {
    const slider = event.target.closest('.viz input[data-run], .viz input[data-hub]');
    if (!slider) return;
    const box = slider.closest('.viz'), t = Number(slider.value);
    const out = box.querySelector('output');
    if (slider.hasAttribute('data-run')) {
      out.textContent = '+++ '+'−'.repeat(t)+' +++ · order '+(t <= 3 ? 8 : t+2);
      return;
    }
    const first = slider.dataset.hub === 'D';
    const den = first ? 3 : 1, upper = first ? 3+10*t : 1+2*t, lower = first ? 3+9*t : 1+t;
    const fmt = n => n%den === 0 ? String(n/den) : n+'/'+den;
    box.querySelectorAll('.vrow').forEach((row,i) => {
      const numerator = i === 0 ? upper : lower;
      row.querySelector('strong').textContent = fmt(numerator);
      row.querySelector('u').style.width = (100*numerator/upper)+'%';
    });
    out.textContent = t+(t===1?' copy':' copies')+' · '+((first?17:11)*t+3)+' vertices · gap '+fmt(upper-lower);
  });
})();
