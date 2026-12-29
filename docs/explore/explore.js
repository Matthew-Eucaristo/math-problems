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

// Jump thresholds and two-color stacks
(() => {
  function marks(layer, w) {
    const found = [];
    for (let a = 0; a < layer.length/w; a++)
      for (let b = a+1; b < layer.length/w; b++)
        for (let i = 0; i < w; i++)
          for (let j = i+1; j < w; j++) {
            const value = layer[a*w+i];
            if (value === layer[a*w+j] && value === layer[b*w+i] && value === layer[b*w+j])
              found.push([a, b, i, j, value]);
          }
    return found;
  }
  document.addEventListener('input', event => {
    const target = event.target;
    if (target.matches('.viz [data-discount]')) {
      const fig = target.closest('.viz'), discount = Number(target.value)/100;
      const a = 4/discount-4, d1 = 1+4*a+a*a, p2 = (3+a)*(1+a/2)-2;
      const d2 = (3+a)*p2-2*(1+a/2);
      const lower = 2/((4+a)*d2-2*p2);
      const x = 24+272*d1/d2, start = 24+272*lower*d1;
      for (const [selector, pos, size] of [['[data-first]',x,296-x],['[data-second]',start,x-start]]) {
        const line = fig.querySelector(selector);
        line.setAttribute('x', pos);
        line.setAttribute('width', size);
      }
      for (const attr of ['x1','x2']) fig.querySelector('[data-join]').setAttribute(attr,x);
      fig.querySelector('[data-touch]').textContent = 'Shared endpoint · '+(1/d2).toFixed(5);
      fig.querySelector('[data-end]').textContent = (1/d1).toFixed(3);
      fig.querySelector('output').textContent = 'λ = '+discount.toFixed(2)+' · the two ranges meet at '+(1/d2).toFixed(5);
    }
    if (target.matches('.viz [data-triples]')) {
      const t = Number(target.value), fig = target.closest('.viz'), total = 51+2*t;
      fig.querySelector('output').textContent = t+' triples and '+(51-t)+' pairs give '+total+
        ' marks · '+Math.abs(136-total)+(total < 136 ? ' short' : ' over');
    }
    if (!target.matches('.viz [data-level], .viz [data-mark]')) return;
    const root = target.closest('[data-layers]'), layers = root.dataset.layers.split(',');
    const level = Number(root.querySelector('[data-level]').value), layer = layers[level-1];
    const slots = marks(layer, Number(root.dataset.cols)), pick = root.querySelector('[data-mark]');
    pick.max = slots.length;
    const index = Number(pick.value);
    const [a,b,i,j,value] = slots[index-1];
    root.querySelectorAll('g[data-cell]').forEach(cell => {
      const bit = layer[Number(cell.dataset.cell)];
      cell.querySelector('rect').setAttribute('fill', bit === '1' ? '#17614f' : '#f9fffa');
      const label = cell.querySelector('text');
      label.textContent = bit;
      label.style.fill = bit === '1' ? 'white' : '#13243a';
    });
    const frame = root.querySelector('[data-frame]');
    for (const [key, v] of Object.entries({x:29+40*i, y:29+40*a, width:35+40*(j-i), height:35+40*(b-a)}))
      frame.setAttribute(key,v);
    const summary = 'Layer '+level+' of '+layers.length+' · rectangle '+index+' of '+slots.length+
      ' · rows '+a+' and '+b+' · columns '+i+' and '+j+' · color '+value;
    root.querySelector('output').textContent = summary;
    root.querySelector('svg').setAttribute('aria-label', summary);
    root.querySelector('title').textContent = summary;
  });
  document.addEventListener('click', event => {
    const button = event.target.closest('[data-test-stack]');
    if (!button) return;
    const root = button.closest('[data-layers]'), used = new Set();
    let repeats = 0;
    for (const layer of root.dataset.layers.split(',')) {
      for (const slot of marks(layer, Number(root.dataset.cols))) {
        const key = slot.join(',');
        if (used.has(key)) repeats++;
        used.add(key);
      }
    }
    root.querySelector('[data-result]').textContent =
      used.size+' distinct colored rectangles · '+repeats+' repeats';
  });
})();

// Kneser families. The two constructions in Q361 omit equally many sets.
document.addEventListener('input', event => {
  const input = event.target.closest('.viz input[data-kneser-colors]');
  if (!input) return;
  const r = Number(input.value), fig = input.closest('.viz');
  const scale = 3**(r-2), total = (r+3)*3*scale;
  const large = r*3*scale, small = (2*r+1)*scale;
  const fmt = x => x.toLocaleString('en-US');
  [small, large].forEach((n, i) => {
    fig.querySelector('[data-freq-bar="'+i+'"]').setAttribute('width', (300*n/total).toFixed(3));
    const label = fig.querySelector('[data-freq-text="'+i+'"]');
    label.style.fontSize = r >= 21 ? '13px' : '16px';
    label.textContent = fmt(n)+' of '+fmt(total);
  });
  fig.querySelector('output').textContent = r+' colors · '+(3*r+1)+' points · a gap of '+fmt(large-small);
});
document.addEventListener('click', event => {
  const button = event.target.closest('.viz button[data-triple-rule],.viz button[data-letter]');
  if (!button) return;
  const fig = button.closest('.viz');
  for (const b of button.parentElement.querySelectorAll('button')) {
    b.setAttribute('aria-pressed', String(button === b));
  }
  const star = fig.querySelector('[data-triple-rule="Star"]').getAttribute('aria-pressed') === 'true';
  const letter = fig.querySelector('[data-letter][aria-pressed="true"]').dataset.letter;
  const pairs = star ? ['du','eu','fu'] : ['de','df','ef'];
  let count = 0;
  pairs.forEach((pair,j) => {
    fig.querySelector('[data-omitted-pair="'+j+'"]').textContent = pair;
    [...'abc'].forEach((a,i) => {
      const index = 3*i+j;
      const triple = a+pair, hit = triple.includes(letter);
      fig.querySelector('[data-triple="'+index+'"]').textContent = triple;
      fig.querySelector('[data-missing="'+index+'"]').setAttribute('fill',hit ? '#bfe1d3' : '#ebeff2');
      if (hit) ++count;
    });
  });
  fig.querySelector('output').textContent = count+' of the 9 missing triples contain '+letter+'.';
});

// Anonymous distance sensors. Keep the same interactions in the stand-alone guides and the reader.
document.addEventListener('click', event => {
  const button = event.target.closest('.viz button[data-sensor], .viz button[data-preset], .viz button[data-free]');
  if (!button) return;
  const fig = button.closest('.viz');
  const output = fig.querySelector('output');
  const pressed = b => b.getAttribute('aria-pressed') === 'true';
  if (button.dataset.free) {
    button.setAttribute('aria-pressed', String(!pressed(button)));
    const edge = fig.querySelector('[data-freeline="'+button.dataset.free+'"]');
    edge.setAttribute('opacity', pressed(button) ? '1' : '.36');
    edge.setAttribute('stroke-dasharray', pressed(button) ? 'none' : '4 5');
    const count = fig.querySelectorAll('[data-free][aria-pressed="true"]').length;
    output.textContent = count+(count === 1 ? ' edge' : ' edges')+' selected · 6 binary choices · 64 possible graphs';
    return;
  }
  const graph = fig.querySelector('[data-network]');
  const cells = [...fig.querySelectorAll('button[data-sensor]')];
  const names = cells.map(b => b.dataset.sensor);
  const initial = graph.dataset.start.split(' ');
  const links = names.map(() => []);
  for (const edge of graph.dataset.network.split(',')) {
    const [i,j] = edge.split(' ').map(x => names.indexOf(x));
    links[i].push(j);
    links[j].push(i);
  }
  const selected = [];
  cells.forEach((b,i) => {
    const name = names[i];
    const active = button.dataset.preset ? (button.dataset.preset === 'initial' && initial.includes(name))
      : b === button ? !pressed(b) : pressed(b);
    b.setAttribute('aria-pressed', String(active));
    fig.querySelector('[data-dot="'+name+'"]').setAttribute('fill', active ? '#12624c' : '#fff');
    fig.querySelector('[data-ink="'+name+'"]').style.fill = active ? 'white' : '#13243a';
    if (active) selected.push(i);
  });
  const seen = new Map();
  let firstTie;
  for (let i = 0; i < names.length; i++) {
    const queue = [i], d = names.map(() => -1);
    d[i] = 0;
    for (const v of queue) {
      for (const w of links[v]) {
        if (d[w] < 0) {
          d[w] = d[v]+1;
          queue.push(w);
        }
      }
    }
    const code = selected.map(j => d[j]).sort((a,b) => a-b).join(', ');
    if (seen.has(code) && !firstTie) firstTie = seen.get(code)+' and '+names[i]+' both report ['+code+'].';
    seen.set(code,names[i]);
  }
  output.textContent = selected.length+(selected.length === 1 ? ' sensor' : ' sensors')+' · '+
    seen.size+' of '+names.length+' distinct reports. '+(firstTie || 'Every vertex is identified.');
});

document.addEventListener('input', event => {
  const input = event.target.closest('.viz input[data-sensor-scale]');
  if (!input) return;
  const n = Number(input.value), fig = input.closest('.viz'), output = fig.querySelector('output');
  if (input.dataset.sensorScale === 'chain') {
    const k = Math.floor((n-1)/11);
    let extra = n-11*k;
    const sizes = Array(k).fill(11);
    for (let i = k-1; extra > 0; i--) {
      const step = Math.min(extra, 2);
      sizes[i] += step;
      extra -= step;
    }
    fig.querySelectorAll('[data-block]').forEach((block,i) => {
      block.style.display = i < k ? '' : 'none';
      block.querySelector('text').textContent = sizes[i] || '';
      block.querySelector('rect').setAttribute('fill', sizes[i] === 11 ? '#bfe1d3' : '#ffddc8');
    });
    output.textContent = n+' vertices · '+k+' blocks · diameter '+(k+1);
  } else {
    const j = n < 5 ? 0 : Math.floor((n-1)/2);
    // Measure directly from each half-edge to all selected originals and midpoints.
    const result = [[1,j],[0,j+2]].map(([u,v], i) => {
      const counts = [0,0,0,0];
      for (let x = 0; x < n; x++) {
        if (2*x >= n) counts[x === u ? 0 : x === v ? 1 : 2]++;
        for (let y = x+1; y < n; y++) {
          if (x+y < n) continue;
          const left = x === u || y === u, right = x === v || y === v;
          counts[left && right ? 0 : left ? 1 : right ? 2 : 3]++;
        }
      }
      fig.querySelector('[data-half="'+i+'"]').textContent = u+' → '+v;
      counts.forEach((c, k) => fig.querySelector('[data-reading="'+i+'-'+k+'"]').textContent = c);
      return counts;
    });
    const tied = result[0].every((value,k) => value === result[1][k]);
    output.textContent = 'n = '+n+' · '+result[0].reduce((x,y) => x+y, 0)+' sensors · '+
      (tied ? 'identical counts' : 'different counts');
  }
});

// Spectral graph examples. Slider values illustrate the exact formulas in the notes.
document.addEventListener('input', event => {
  const input = event.target.closest('.viz input[data-spectral]');
  if (!input) return;
  const fig = input.closest('.viz'), output = fig.querySelector('output');
  const n = Number(input.value), kind = input.dataset.spectral;
  if (kind === 'edges') {
    output.textContent = 'Width '+n+' · '+(2*n+6)+' vertices · multiplicity '+n+' at −3';
  } else if (kind === 'width') {
    const dq = n === 1 ? 2 : Math.floor(3*n/2);
    const q = n === 1 ? 1 : dq - Number(n >= 4 && n%2 === 0);
    output.textContent = 'Width '+n+' · Q has '+q+' · DQ has '+dq;
  } else if (kind === 'distance' || kind === 'ecc') {
    let lo = 0, hi = 1/(2*n+1);
    for (let i = 0; i < 45; i++) {
      const t = (lo+hi)/2;
      if (t**3-t**2-(2*n+1)*t+1 > 0) lo = t;
      else hi = t;
    }
    const t = (lo+hi)/2, x = 2+(kind === 'distance' ? t : 2*t);
    fig.querySelector('[data-spectral-point]').setAttribute('cx', (300-280*t/0.35).toFixed(3));
    output.textContent = n+(n === 1 ? ' edge' : ' edges')+' · '+(4*n+5)+' vertices · eigenvalue ≈ −'+x.toFixed(5);
  }
});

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
