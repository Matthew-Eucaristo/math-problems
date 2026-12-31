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
  // Binary powering modulo the characteristic polynomial of the tail.
  // This approach is independent of count.py, which halves the series index.
  function distantCount(strip, n) {
    const mod = 1000000007n;
    const lag = strip.dataset.lag.split(',').map(BigInt);
    const num = strip.dataset.num.split(',').map(BigInt);
    const r = lag.length;
    const terms = [0n];
    for (let i = 1; i < num.length; ++i) {
      let next = num[i];
      for (let j = 1; j <= Math.min(i-1, r); ++j) next += lag[j-1]*terms[i-j];
      terms.push(next % mod);
    }
    const start = num.length-r;
    function product(a, b) {
      const c = Array(2*r-1).fill(0n);
      for (let i = 0; i < r; i++) for (let j = 0; j < r; j++) c[i+j] += a[i]*b[j];
      for (let i = 2*r-2; i >= r; --i) {
        const t = c[i] % mod;
        for (let j = 1; j <= r; ++j) c[i-j] += lag[j-1]*t;
      }
      return c.slice(0,r).map(x => x % mod);
    }
    let answer = Array(r).fill(0n), power = Array(r).fill(0n);
    answer[0] = 1n;
    if (r === 1) power[0] = lag[0];
    else power[1] = 1n;
    for (let k = n - BigInt(start); k > 0n; k >>= 1n) {
      if (k & 1n) answer = product(answer, power);
      power = product(power, power);
    }
    const value = answer.reduce((sum, v, i) => sum+v*terms[start+i], 0n);
    return (value % mod + mod) % mod;
  }
  document.addEventListener('click', event => {
    const button = event.target.closest('.strip button[data-jump]');
    if (!button) return;
    const strip = button.closest('.strip');
    const n = BigInt(button.dataset.jump);
    strip.querySelector('[data-residue]').textContent =
        'a('+n.toLocaleString('en-US')+') mod 1,000,000,007 = '+distantCount(strip, n);
  });
  const steps = {H:[0,1], V:[1,0], D:[1,1], A:[1,-1]};
  document.addEventListener('click', event => {
    const button = event.target.closest('.strip button[data-bit], .strip button[data-restore]');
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

// The four unit signs are indexed by 01, 12, 23 and 03.
document.addEventListener('click',event => {
  const b = event.target.closest('.viz [data-sign-edge]');
  if (!b) return;
  const fig = b.closest('.viz');
  const value = b.querySelector('strong');
  const sign = value.textContent === '+1' ? '−1' : '+1';
  value.textContent = sign;
  b.setAttribute('aria-label','Edge '+b.firstChild.textContent+' is '+(sign==='+1'?'positive':'negative'));
  fig.querySelector('[data-weight="'+b.dataset.signEdge+'"]').textContent = sign;
  const [a,c,d,f] = [...fig.querySelectorAll('[data-weight]')].map(el => el.textContent==='+1'?1:-1);
  const first = a*d, second = c*f;
  fig.querySelector('output').textContent = '('+(first<0?'−1':'1')+(second<0?' − 1':' + 1')+')² = '+
    (first+second)**2+' · Target 4/3';
});

// Read basic weights on a hexagon and allowed attachments on the three-path graph.
document.addEventListener('click', event => {
  const button = event.target.closest('.viz [data-cycle-vertex],.viz [data-attach]');
  if (!button) return;
  const fig = button.closest('.viz');
  const pressed = b => b.getAttribute('aria-pressed') === 'true';
  button.setAttribute('aria-pressed', String(!pressed(button)));
  const out = fig.querySelector('output');
  const picture = fig.querySelector('svg');
  if (button.hasAttribute('data-cycle-vertex')) {
    const weights = Array.from(fig.querySelectorAll('[data-cycle-vertex]'), b => 1 + Number(pressed(b)));
    weights.forEach((w, i) => {
      fig.querySelector('[data-cycle-dot="'+i+'"]').setAttribute('fill',w === 2 ? '#ffc89f' : '#fff');
      fig.querySelector('[data-cycle-score="'+i+'"]').textContent = w;
    });
    const m = weights.reduce((a,b) => a+b, 0), j = Math.floor((m+1)/3);
    fig.querySelector('[data-cycle-total]').textContent = m;
    out.textContent = (m%3 === 0 ? '2 classes' : '1 class') + ' · ' + j + ' marked edges · chain degree ' + (m-j);
    picture.setAttribute('aria-label','Cycle weights from A to F, '+weights.join(', ')+'. Total '+m+'.');
  } else {
    const roots = [];
    fig.querySelectorAll('[data-attach]').forEach((b,i) => {
      if (pressed(b)) roots.push(b.textContent);
      fig.querySelector('[data-attached="'+i+'"]').style.display = pressed(b) ? '' : 'none';
    });
    const names = roots.join('');
    const bad = ['c','ab','au','bv'].find(s => [...s].every(ch => roots.includes(ch)));
    out.textContent = bad
      ? 'Fails · '+(bad === 'c' ? 'a leaf at c alone gives edge counts 3 and 4.' :
        'leaves at '+bad[0]+' and '+bad[1]+' give edge counts 1 and 2.')
      : 'Passes · '+(names ? 'attached at '+roots.join(' and ') : 'no leaves attached');
    picture.setAttribute('aria-label','Paths ab, acb and auvb. '+(names ? 'Leaves at '+roots.join(', ')+'.' : 'No leaves.'));
  }
  picture.querySelector('title').textContent = picture.getAttribute('aria-label');
});

// Display a checked path before and after one missing edge is added.
(() => {
  function show(box, added) {
    const select = box.querySelector('[data-dm-select]');
    const item = select.selectedOptions[0].dataset;
    const numbers = s => s.split(',').map(Number);
    const names = box.dataset.labels.split(',');
    const pair = numbers(item.added);
    const route = numbers(added ? item.route : box.dataset.before);
    const degree = numbers(box.dataset.degree).map((d,i) => d + Number(added && pair.includes(i)));
    const onPath = ([i,j]) => route.includes(i) && route.includes(j)
      && Math.abs(route.indexOf(i) - route.indexOf(j)) === 1;
    box.querySelectorAll('[data-dm-change]').forEach(b => {
      b.setAttribute('aria-pressed', String(Boolean(Number(b.dataset.dmChange)) === added));
    });
    box.querySelectorAll('[data-dm-edge]').forEach(edge => {
      const active = onPath(numbers(edge.dataset.dmEdge));
      edge.setAttribute('stroke', active ? '#0d6851' : '#94aaa3');
      edge.setAttribute('stroke-width', active ? '5' : '1.7');
    });
    box.querySelectorAll('[data-dm-node]').forEach(dot => {
      const v = Number(dot.dataset.dmNode);
      dot.setAttribute('fill', added && pair.includes(v) ? '#ffc49f' : route.includes(v) ? '#9bd9bb' : 'white');
    });
    const chord = box.querySelector('[data-dm-chord]');
    chord.setAttribute('d', item.arc);
    chord.style.display = added ? '' : 'none';
    chord.setAttribute('stroke-width',onPath(pair) ? '5' : '2.8');
    chord.setAttribute('stroke-dasharray',onPath(pair) ? 'none' : '6 5');
    const sequence = route.map(i => names[i]).join(' → ');
    const scores = route.map(i => degree[i]).join(' ≤ ');
    box.querySelector('[data-dm-route]').textContent = sequence;
    box.querySelector('[data-dm-deg]').textContent = scores;
    box.querySelector('[data-dm-note]').textContent = !added
      ? 'A longest path before insertion.'
      : onPath(pair) ? 'The path uses the new edge.' : 'The new degrees suffice. This path skips the dashed edge.';
    const action = added ? 'Edge '+pair.map(i => names[i]).join(' to ')+' added.' : 'Original graph.';
    const svg = box.querySelector('svg');
    svg.setAttribute('aria-label',action+' Path '+sequence+'. Degrees '+scores+'.');
    svg.querySelector('title').textContent = svg.getAttribute('aria-label');
  }
  document.addEventListener('change', e => {
    if (e.target.matches('[data-dm-select]')) show(e.target.closest('[data-dm-box]'),true);
  });
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-dm-step],[data-dm-change]');
    if (!b) return;
    const box = b.closest('[data-dm-box]');
    if (b.hasAttribute('data-dm-step')) {
      const sel = box.querySelector('[data-dm-select]');
      sel.selectedIndex = (sel.selectedIndex + Number(b.dataset.dmStep) + sel.length) % sel.length;
    }
    show(box, b.dataset.dmChange !== '0');
  });
})();

// Follow the two-step obstruction to a double star.
(() => {
  function refresh(root, requested) {
    const n = Number(root.dataset.dsSize);
    const [a,b] = root.querySelector('select').value.split(',').map(Number);
    const color = (x,y) => Number(root.dataset.dsMatrix[x*n+y]);
    const edge = color(a,b);
    const names = ['red','blue','gold'];
    const strokes = ['#a93223','#1766a5','#996100'];
    const label = i => n===25 ? '('+Math.floor(i/5)+','+i%5+')' : String(i);
    const selected = root.querySelector('[data-ds-color][aria-pressed=true]');
    const want = requested ?? Number(selected.dataset.dsColor);
    const k = want===edge ? (edge+1)%3 : want;
    root.querySelectorAll('[data-ds-color]').forEach(button => {
      const v = Number(button.dataset.dsColor);
      button.disabled = v===edge;
      button.style.opacity = v===edge ? '.65' : '';
      button.style.textDecoration = v===edge ? 'line-through' : '';
      button.setAttribute('aria-pressed', String(v===k));
    });
    const vertices = root.querySelectorAll('[data-ds-id]');
    const common = [];
    vertices.forEach((node,i) => {
      const center = i===a || i===b;
      const left = color(i,a)===k, right = color(i,b)===k;
      const hit = left && right;
      if (hit) common.push(i);
      node.setAttribute('fill', center ? '#ffd5af' : hit ? '#b1e8d4' : '#ffffff');
      node.setAttribute('stroke', center ? '#9f410f' : hit ? '#12634c' : '#92aaa1');
      node.setAttribute('stroke-width', center || hit ? '2.5' : '1');
      if (n===25) {
        const tag = i===a ? 'A' : i===b ? 'B' : hit ? 'AB' : left ? 'a' : right ? 'b' : '';
        root.querySelector('[data-ds-tag="'+i+'"]').textContent = tag;
      }
    });
    if (n!==25) {
      function arc(i,j) {
        const x = vertices[i].cx.baseVal.value, y = vertices[i].cy.baseVal.value;
        const u = vertices[j].cx.baseVal.value, v = vertices[j].cy.baseVal.value;
        return 'M'+x+' '+y+'Q'+((x+u)*.36+44.8)+' '+((y+v)*.36+44.8)+' '+u+' '+v;
      }
      root.querySelector('[data-ds-link]').setAttribute('d',arc(a,b));
      root.querySelectorAll('[data-ds-leg]').forEach((leg,i) => {
        const target = common[Math.floor(i/2)];
        leg.setAttribute('d',target===undefined ? '' : arc(i%2===0?a:b,target));
        leg.setAttribute('stroke',strokes[k]);
      });
    }
    const head = 'Centers '+label(a)+' and '+label(b)+'. Their edge is '+names[edge]+'.';
    const msg = 'Blocked in '+names[k]+' by '+common.map(label).join(' and ')+'.';
    root.querySelector('[data-ds-head]').textContent = head;
    root.querySelector('[data-ds-result]').textContent = msg;
    if (n===16) {
      const t = Number(root.querySelector('[data-ds-copies]').value);
      const available = 14*t - 1 - Number(common.includes(0));
      root.querySelector('[data-ds-note]').textContent = t+(t===1?' copy':' copies')+
        ' each, plus one at 0. At most '+available+' leaves. Need '+(14*t)+'.';
    }
    const svg = root.querySelector('svg');
    svg.setAttribute('aria-label',head+' '+msg);
    svg.querySelector('title').textContent = head+' '+msg;
  }
  document.addEventListener('click', e => {
    const button = e.target.closest('[data-ds-color],[data-ds-step]');
    if (!button) return;
    const root = button.closest('[data-ds-size]');
    if (button.hasAttribute('data-ds-color')) {
      refresh(root, Number(button.dataset.dsColor));
    } else {
      const select = root.querySelector('select');
      select.selectedIndex = (select.selectedIndex+select.length+Number(button.dataset.dsStep)) % select.length;
      refresh(root);
    }
  });
  document.addEventListener('change',e => {
    if (e.target.matches('[data-ds-select]')) refresh(e.target.closest('[data-ds-size]'));
  });
  document.addEventListener('input',e => {
    if (e.target.matches('[data-ds-copies]')) refresh(e.target.closest('[data-ds-size]'));
  });
})();

// The matrix examples keep a numeric calculation beside the picture.
(() => {
  function describe(root, message) {
    const svg = root.querySelector('svg');
    svg.setAttribute('aria-label',message);
    svg.querySelector('title').textContent = message;
  }
  function columns(root) {
    const cells = Array.from(root.querySelectorAll('[data-mx-entry]'));
    const selected = Array.from(root.querySelectorAll('[data-mx-col]')).reduce((v,b,i) =>
      b.getAttribute('aria-pressed')==='true' ? v+(1<<i) : v,0);
    const cutoff = Number(root.querySelector('[data-mx-min]')?.value || 1);
    if (root.querySelector('[data-mx-cut]')) root.querySelector('[data-mx-cut]').textContent=cutoff;
    const sums = mask => [0,1,2].map(i => cells.slice(4*i,4*i+4).reduce((s,r,j) =>
      mask & (1<<j) ? s+Number(r.dataset.mxEntry) : s,0));
    const values = sums(selected);
    const count = mask => 2**sums(mask).filter(s=>s>=cutoff).length-1;
    const r = values.filter(x=>x>=cutoff).length;
    const ways = count(selected);
    const label = r+' eligible row'+(r===1?'':'s')+' · '+ways+' choice'+(ways===1?'':'s')+'.';
    cells.forEach((cell,j)=>cell.setAttribute('fill',selected & (1<<(j%4))?'#cde6fc':'white'));
    root.querySelectorAll('[data-mx-sum]').forEach((node,i)=>node.textContent=values[i]);
    root.querySelectorAll('[data-mx-cell]').forEach((node,i)=>
      node.setAttribute('fill',values[i]>=cutoff?'#a9e4ca':'#ffdcc3'));
    root.querySelector('[data-mx-out]').textContent=label;
    root.querySelector('[data-mx-all]').textContent=Array.from({length:15},(_,j)=>count(j+1)).reduce((a,b)=>a+b);
    describe(root,'Row sums '+values.join(', ')+'. '+label);
  }
  function partition(root) {
    const select = root.querySelector('select');
    const blocks = select.value.split(',').map(Number);
    const separate = root.querySelector('[data-mx-mode="2"]').getAttribute('aria-pressed')==='true';
    const supports = separate ? [3,5] : [7];
    const palette = ['#b4e7d0','#ffddb5','#bce1f8','#e8d0f2'];
    const index = i => blocks.findIndex(x=>x&(1<<i));
    const name = j => 'ABCD'[j];
    root.querySelectorAll('[data-mx-letter]').forEach((node,i)=>node.textContent=name(index(i)));
    root.querySelectorAll('[data-mx-group]').forEach((node,i)=>node.setAttribute('fill',palette[index(i)]));
    const hits = supports.map(s => blocks.flatMap((b,j)=>(b&s)===b ? [name(j)] : []));
    const essential = new Set(hits.filter(x=>x.length===1).flat());
    const result = hits.map((list,j)=>(separate?'C'+(j+1):'C1 + C2')+
      (list.length?' uses '+list.join(' or '):' has no witness')+'.').join(' ');
    const valid = hits.every(x=>x.length);
    const status = !valid ? 'Fails' : 'Feasible'+(essential.size>=blocks.length-1?' · maximal':'')+
      (blocks.length===2?' · fewest blocks':'');
    root.querySelector('[data-mx-witness]').textContent=result;
    root.querySelector('[data-mx-status]').textContent=status;
    describe(root,result+' '+status);
  }
  function advance(root) {
    const k = Number(root.querySelector('[data-mx-time]').value);
    const mask = Number(root.dataset.mxMasks.split(',')[k]);
    const live = [];
    root.querySelectorAll('[data-mx-side="1"]').forEach((dot,i) => {
      const active = mask & (1<<i);
      if (active) live.push(i.toString(16).toUpperCase());
      dot.setAttribute('fill',active?'#9be1c2':'white');
    });
    root.querySelector('[data-mx-step]').textContent='Step '+k;
    const current = root.dataset.mxWord[k-1] || 'start';
    const line = 'Step '+k+' · '+current+' · '+live.length+' occupied position'+(live.length===1?'':'s')+'.';
    root.querySelector('[data-mx-run]').textContent=line;
    root.querySelector('[data-mx-done]').textContent=live.length===1 ? 'Every row reaches column 0.' :
      current==='T' ? 'Two tokens in the first block still need R.' : 'No column is positive yet.';
    describe(root,'At 100, positions 0 and 5. '+line+' Occupied at '+live.join(', ')+'.');
  }
  document.addEventListener('click',e=>{
    const b=e.target.closest('[data-mx-col],[data-mx-next],[data-mx-mode],[data-mx-jump]');
    if (!b) return;
    if (b.hasAttribute('data-mx-col')) {
      b.setAttribute('aria-pressed',String(b.getAttribute('aria-pressed')!=='true'));
      columns(b.closest('[data-mx-box]'));
    } else if (b.hasAttribute('data-mx-jump')) {
      const root=b.closest('[data-mx-counter]');
      root.querySelector('input').value=b.dataset.mxJump;
      advance(root);
    } else {
      const root=b.closest('[data-mx-part]');
      if (b.hasAttribute('data-mx-mode')) {
        root.querySelectorAll('[data-mx-mode]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
      } else {
        const s=root.querySelector('select');
        s.selectedIndex=(s.selectedIndex+s.length+Number(b.dataset.mxNext))%s.length;
      }
      partition(root);
    }
  });
  document.addEventListener('input',e=>{
    if (e.target.matches('[data-mx-time]')) advance(e.target.closest('[data-mx-counter]'));
    if (e.target.matches('[data-mx-min]')) columns(e.target.closest('[data-mx-box]'));
  });
  document.addEventListener('change',e=>{
    if (e.target.matches('[data-mx-parts]')) partition(e.target.closest('[data-mx-part]'));
  });
})();

// Hypergraph paths, width obstructions and the tricyclic change of maximizer.
(() => {
  function refresh(root) {
    const value = Number(root.querySelector('input').value);
    root.querySelectorAll('button').forEach(b => {
      b.setAttribute('aria-pressed', String(value === Number(b.dataset.tripletGo ?? b.dataset.radiusGo)));
    });
    const out = root.querySelector('output');
    if (root.hasAttribute('data-triplet')) {
      const states = root.dataset.triplet.split(',');
      const colors = root.dataset.tripletColors.split(',');
      const now = states[value], before = states[value-1] ?? now;
      const moved = Array.from(now).findIndex((c,i)=>before[i]!==c);
      root.querySelectorAll('[data-triplet-dot]').forEach((dot,i)=>{
        dot.setAttribute('fill',colors[Number(now[i])]);
        dot.setAttribute('stroke-width',moved===i?'4':'1.5');
      });
      root.querySelectorAll('[data-triplet-code]').forEach((t,i)=>t.textContent=now[i]);
      const label = !value?'Start':value===8?'Goal · 8 moves':'Move '+value;
      root.querySelector('[data-triplet-state]').textContent=label+' · all 18 triples legal';
      root.querySelector('[data-triplet-detail]').textContent=[
        'A direct switch in either row would match one anchor and the other row.',
        'Lend color 2 to the first anchor. No anchor now has color 0.',
        'The first B vertex can switch to 0. It cannot match both an A vertex and an anchor.',
        'Another B vertex can now switch to 0.',
        'Both rows have color 0. The anchors have colors 2 and 1, so every triple is safe.',
        'Switch the first A vertex to 1. No B vertex has that color.',
        'The second A vertex follows. Row B stays at 0.',
        'The last A vertex switches to 1. Now the rows have distinct colors again.',
        'Restore the anchor to 0. Six row moves and two anchor moves suffice.'
      ][value];
      root.querySelector('svg').setAttribute('aria-label',
        'A '+now.slice(0,3).split('').join(' ')+', B '+now.slice(3,6).split('').join(' ')+
        ', anchors '+now.slice(6).split('').join(' ')+'.');
    } else {
      const data = root.dataset.radii.split(',').map(Number);
      const pair = data.slice((value-5)*2,(value-5)*2+2);
      root.querySelectorAll('[data-radius-leaves]').forEach((node,i)=>{
        const count = value-4-Math.floor(i/2);
        node.textContent = '+'+Math.floor((count+1-i%2)/2);
      });
      root.querySelectorAll('[data-radius-value]').forEach((node,i)=>{
        node.textContent = (pair[i]/10000).toFixed(4);
      });
      root.querySelector('[data-radius-mark]').setAttribute('x',15+(value-5)*11);
      root.querySelector('[data-radius-result]').textContent =
        value+' vertices · the '+(pair[1]>pair[0]?'book':'clique')+' wins.';
      root.querySelector('svg').setAttribute('aria-label',
        'Clique '+pair[0]/10000+', book '+pair[1]/10000+'.');
    }
    root.querySelector('input').setAttribute('aria-valuetext',out.querySelector('strong').textContent);
  }
  document.addEventListener('input', e=>{
    if(e.target.matches('[data-triplet-step],[data-radius-size]')) {
      refresh(e.target.closest('[data-triplet],[data-radii]'));
    }
  });
  document.addEventListener('click', e=>{
    const b=e.target.closest('[data-triplet-go],[data-radius-go],[data-hub-try]');
    if(!b) return;
    if(!b.hasAttribute('data-hub-try')) {
      const root = b.closest('[data-triplet],[data-radii]');
      root.querySelector('input').value = b.dataset.tripletGo ?? b.dataset.radiusGo;
      refresh(root);
      return;
    }
    const root=b.closest('[data-hub-test]');
    const c=Number(b.dataset.hubTry), x=c%2?c:c-1;
    root.querySelectorAll('button').forEach(t=>t.setAttribute('aria-pressed',String(t===b)));
    root.querySelectorAll('[data-hub-box]').forEach((box,i)=>
      box.setAttribute('fill',i===x-1?'#ffcf94':'white'));
    root.querySelectorAll('[data-hub-edge]').forEach((edge,i)=>
      edge.setAttribute('stroke',2*i+1===x?'#ac5122':'#6b9085'));
    root.querySelector('[data-hub-code]').textContent = '6 → '+c+' → 1';
    root.querySelector('[data-hub-result]').textContent =
      c%2?c+' is already on x'+x+' before it moves.':c+' is needed by x'+x+' for its move.';
  });
})();

// A polygon dissection, a planar neighborhood and the star matching test.
(() => {
  function output(root, title, body, alt) {
    root.querySelector('output strong').textContent = title;
    root.querySelector('output span').textContent = body;
    root.querySelector('svg').setAttribute('aria-label', alt);
  }
  function trace(input) {
    const root = input.closest('[data-cycle-rings]');
    const k = Number(input.value);
    const [path, indices] = JSON.parse(root.dataset.cycleRings)[k-1] ?? ['', []];
    const lines = root.querySelectorAll('[data-cycle-color]');
    const colors = indices.map(j => lines[j].dataset.cycleColor);
    lines.forEach((line,i) => {
      line.setAttribute('opacity', !k || indices.includes(i) ? '1' : '0.12');
      line.setAttribute('stroke-width', indices.includes(i) ? '6' : '4');
    });
    const labels = k ? ['Cycle '+k+' of 7', colors.join('   '), 'All distinct'] :
      ['22 edges','6 colors','7 four-cycles'];
    root.querySelectorAll('[data-cycle-text]').forEach((t,i)=>t.textContent=labels[i]);
    root.querySelectorAll('[data-cycle-go]').forEach(b=>
      b.setAttribute('aria-pressed', String(Number(b.dataset.cycleGo)===k)));
    const msg = k?'Colors in order · '+colors.join(' → '):'Choose a cycle to read its colors in order.';
    const title = k?path:'All edges · six colors';
    output(root,title,msg,k?title+'. '+msg:'The 13 vertices in boundary order. The central square is ABCD.');
    input.setAttribute('aria-valuetext',k?'Cycle '+k+', '+path:'All edges');
  }
  document.addEventListener('input', ev=>{
    if (ev.target.matches('[data-cycle-step]')) trace(ev.target);
  });
  document.addEventListener('click', ev=>{
    const btn = ev.target.closest('[data-cycle-go],[data-face-mode],[data-hall-stage]');
    if (!btn) return;
    if (btn.hasAttribute('data-cycle-go')) {
      const input = btn.closest('[data-cycle-rings]').querySelector('input');
      input.value = btn.dataset.cycleGo;
      trace(input);
      return;
    }
    const root = btn.closest('[data-face-ring],[data-hall-demo]');
    root.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));
    if (btn.hasAttribute('data-face-mode')) {
      const mode = Number(btn.dataset.faceMode);
      root.querySelector('[data-face-spokes]').setAttribute('visibility',mode?'visible':'hidden');
      root.querySelectorAll('[data-face-node]').forEach(circle=>{
        circle.setAttribute('fill',mode===10?'#a1e6c0':'#e9ebef');
        circle.nextElementSibling.textContent = mode?'10':'5';
      });
      const [title,body] = !mode ? ['12 vertices of degree five.',
        'The original icosahedron has 20 triangular faces. Five meet at each vertex.'] :
        mode===9 ? ['0 of 3 neighbors qualify.',
          'All old vertices have degree ten. There are no vertices of degree four or five.'] :
        ['3 of 3 neighbors qualify.',
          'All 20 new vertices now satisfy the first alternative. One qualifying neighbor would suffice.'];
      output(root,title,body,!mode?'A vertex of degree five with five triangular faces.':
        'Each new vertex has three neighbors of degree ten. '+title);
      return;
    }
    const stage = Number(btn.dataset.hallStage);
    const lists = ['AB','AB',stage?'ABC':'AB','CD'];
    root.querySelectorAll('[data-hall-square]').forEach(square=>{
      const [i,j] = square.dataset.hallSquare.split('').map(Number);
      const c = 'ABCDE'[j], allowed = lists[i].includes(c);
      const chosen = stage===2 && i===j;
      const accent = !stage && i<3 && allowed;
      const addition = stage===1 && i===2 && j===2;
      const mark = square.nextElementSibling;
      mark.textContent = chosen?c:allowed?'●':j===4?'×':'·';
      square.setAttribute('fill',chosen || addition?'#a1e6c0':accent?'#ffedce':j===4?'#e8ebed':'white');
    });
    const [title,body] = [
      ['3 edges, only 2 colors','Edges 1, 2 and 3 all need A or B. At least two would have to share.'],
      ['Edge 3 can now take C','The first three rows have three choices between them. Try the matching.'],
      ['4 edges, 4 different colors','A, B, C and D work in order. E stays on the old edge.']
    ][stage];
    output(root,title,body,'Row choices '+lists.join(', ')+'. '+title+'. '+body);
  });
})();

// Distances between words and the two dimension bounds.
(() => {
  const three = new Set([8,10,12,14,16,18,22,26,36,40]);

  document.addEventListener('click',event => {
    const b = event.target.closest('.viz button[data-ham-digit],.viz button[data-rook]');
    if (!b) return;
    const fig = b.closest('.viz'), out = fig.querySelector('output');
    if (b.hasAttribute('data-ham-digit')) {
      const k = +b.dataset.hamDigit, v = (+b.textContent+1)%3;
      b.textContent = v;
      b.setAttribute('aria-label','Digit '+(k+1)+' is '+v);
      const word = ['0','0','0'], path = ['000'];
      fig.querySelectorAll('[data-ham-digit]').forEach((digit,i) => {
        if (digit.textContent === '0') return;
        word[i] = digit.textContent;
        path.push(word.join(''));
      });
      const d = path.length-1;
      fig.querySelectorAll('[data-layer]').forEach((bar,i) => bar.setAttribute('fill',i===d?'#fdc59a':'#bfe1d3'));
      out.textContent = path.join(' → ')+' · '+d+(d===1?' move':' moves');
      return;
    }
    const selected = +b.dataset.rook, r = Math.floor(selected/5), c = selected%5;
    fig.querySelectorAll('[data-rook]').forEach((square,i) => {
      const row = Math.floor(i/5), col = i%5, d = Number(row!==r)+Number(col!==c);
      square.textContent = d;
      square.style.background = d===1?'#bfe1d3':'';
      square.setAttribute('aria-pressed',String(!d));
      square.setAttribute('aria-label','Row '+(row+1)+', column '+(col+1)+', distance '+d);
    });
    out.textContent = 'Row '+(r+1)+', column '+(c+1)+' · Distance sum 8 × 1 + 16 × 2 = 40';
  });

  function bounds(fig,q) {
    const old = q*(q-2)/2, mult = three.has(q)?3:2, current = q*mult;
    [old,current].forEach((n,i) => {
      fig.querySelector('[data-ham-bar="'+i+'"]').setAttribute('width',300*n/old);
      fig.querySelector('[data-ham-num="'+i+'"]').textContent = n.toLocaleString('en-US');
    });
    const gap = old===current?'Equal bounds':(old-current).toLocaleString('en-US')+' fewer positions';
    fig.querySelector('output').textContent = gap+' · '+mult+' × '+q+' = '+current;
  }

  function lengths(fig) {
    const q = +fig.querySelector('[data-ham="alphabet"]').value, slider = fig.querySelector('[data-ham="length"]');
    slider.max = 4*q-1;
    const d = +slider.value, w = 312/q;
    const status = n => {
      if (n%q>1) return 0;
      const r = Math.floor(n/q);
      return r===1 || (r===2 && three.has(q)) ? 1 : 2;
    };
    fig.querySelectorAll('[data-dimension]').forEach(tile => {
      const n = +tile.dataset.dimension;
      tile.style.display = n>=4*q?'none':'';
      tile.setAttribute('transform','translate('+(4+(n%q)*w)+','+(4+36*Math.floor(n/q))+')');
      const rect = tile.querySelector('rect');
      rect.setAttribute('stroke',n===d?'#12364f':'none');
      rect.setAttribute('fill',['#dfe6e9','#ffd4b0','#b4dfc9'][status(n)]);
      rect.setAttribute('width',w-4);
      tile.querySelector('text').setAttribute('x',w/2);
    });
    const answer = ['Impossible.','Undecided here.','Attained by construction.'][status(d)];
    fig.querySelector('output').textContent = 'd = '+d+' · Bound '+Math.floor(2*d*(q-1)/q)+' · '+answer;
  }
  document.addEventListener('input',event => {
    const input = event.target.closest('.viz input[data-ham]');
    if (!input) return;
    const fig = input.closest('.viz');
    if (input.dataset.ham==='bound') bounds(fig,+input.value);
    else lengths(fig);
    fig.querySelectorAll('[data-ham]').forEach(el => {
      fig.querySelector('[data-ham-value="'+el.dataset.ham+'"]').textContent = el.value;
    });
  });
})();

// Parking. Keep the visual examples independent of any live service.
(() => {
  const fmt = n => n.toLocaleString('en-US');
  const minima = [0,1,2,4,8,17,36,75,160,351,726,1600,3365,7326,15731,33817,73305];
  const orders = ['', '1', '12 21', '213 231 321', '3214 3241', '43215 43251 43521',
    '435216 435261','5463217 5463271','65473218 65473281','654873219 654873291',
    '765984321A 76598432A1','876A954321B 876A95432B1','876A954B3C21','987BA654C3D21','987BA65DC2E431','A98CB765ED2F431','BA98DC765FE2G431'];
  const runs = [15511,26324,39677,55862,74894,96532,120236,145040,169558,191216,208012,208012,208012];

  function showOrder(fig,rare,n) {
    const list = rare ? orders[n].split(' ').map(w => [...w].map(c => parseInt(c,17))) :
      [Array.from({length:12},(_,i) => i < n ? i+1 : 12+n-i)];
    const row = list[0];
    fig.querySelectorAll('[data-park-bar]').forEach((bar,i) => {
      const label = fig.querySelector('[data-park-label="'+i+'"]');
      label.textContent = row[i] || '';
      bar.style.display = row[i] ? '' : 'none';
      if (!row[i]) return;
      const x = (i+.5)*320/row.length, y = 166-(rare ? 9 : 10)*row[i];
      bar.setAttribute('x',x-9);
      bar.setAttribute('y',y);
      bar.setAttribute('height',166-y);
      bar.setAttribute('fill', rare || i < n ? '#bfe1d3' : '#ffdbbb');
      label.setAttribute('x',x);
      label.setAttribute('y',y-5);
    });
    let text = fmt(runs[n] || 0)+' preference lists';
    if (rare) {
      text = fmt(minima[n])+(n === 1 ? ' list' : ' lists')+' · ';
      text += list.length === 1 ? 'one minimizing order' :
        'also tied · '+list.slice(1).map(r => r.join(' ')).join(' and ');
    }
    fig.querySelector('output').textContent = text;
  }

  function compare(fig) {
    const get = name => fig.querySelector('[data-parking="'+name+'"]');
    const n = +get('cars').value;
    get('first').max = get('second').max = n-1;
    const x = +get('first').value, y = +get('second').value;
    let ways = 1, M = 0;
    for (let k=2;k<=n;++k) ways *= k;
    // Ordered destinations j < i. A spot used as an earlier origin cannot be i.
    for (let i=2;i<=n;++i) for (let j=1;j<i;++j) {
      for (const [s,t] of x === y ? [[x,y]] : [[x,y],[y,x]]) {
        for (const p of [j+s,j-s]) for (const q of [i+t,i-t]) {
          if (p < 1 || p > n || q < 1 || q > n || p === i) continue;
          const extra = new Set([p,q].filter(v => v > i)).size;
          M += ways / ((j+Number(p>j))*(i+extra));
        }
      }
    }
    // Clifton, Harris and Khaqan, Theorem 1.16.
    const a = n-Math.max(x,y), b = n-Math.min(x,y);
    const B = a === b ? ways*(3*a*a-11*a+4*Math.min(n,2*a))/12
                       : ways*(3*a*b-8*a-4*b+4*Math.min(n,a+b))/6;
    [M,B].forEach((v,i) => {
      fig.querySelector('[data-park-count="'+i+'"]').textContent = fmt(v);
      fig.querySelector('[data-compare-rule="'+i+'"]').setAttribute('width',300*v/Math.max(1,M,B));
    });
    const gap = Math.abs(M-B);
    fig.querySelector('output').textContent = M === B ?
      (M ? 'A tie at '+fmt(M)+' lists each.' : 'Neither rule allows this pair.') :
      (M > B ? 'M' : 'B')+' leads by '+fmt(gap)+(gap === 1 ? ' list.' : ' lists.');
  }

  document.addEventListener('input',event => {
    const input = event.target.closest('.viz input[data-parking]');
    if (!input) return;
    const fig = input.closest('.viz'), mode = input.dataset.parking;
    if (mode === 'rare' || mode === 'run') showOrder(fig,mode === 'rare',+input.value);
    else compare(fig);
    for (const v of fig.querySelectorAll('[data-parking]')) {
      fig.querySelector('[data-parking-value="'+v.dataset.parking+'"]').textContent = v.value;
    }
  });

  function park(prefs,m,bump) {
    const slots = Array(m).fill(0);
    let bad = 0;
    prefs.forEach((p,i) => {
      const old = slots[p-1];
      if (old && !bad && prefs.indexOf(p) === i) bad = i+1;
      if (old) slots[slots.indexOf(0)] = bump ? old : i+1;
      if (!old || bump) slots[p-1] = i+1;
    });
    const moves = prefs.map((p,i) => Math.abs(slots.indexOf(i+1)+1-p)).filter(v => v).sort((a,b) => a-b);
    return {slots,moves,bad};
  }
  document.addEventListener('click',event => {
    const button = event.target.closest('.viz [data-street] button[data-request]');
    if (!button) return;
    const fig = button.closest('.viz'), m = +button.parentElement.dataset.street;
    const value = button.querySelector('strong');
    value.textContent = Number(value.textContent)%m+1;
    const prefs = [...fig.querySelectorAll('[data-request] strong')].map(s => Number(s.textContent));
    const rows = [park(prefs,m,false),park(prefs,m,true)];
    rows.forEach(({slots},i) => slots.forEach((n,j) => {
      const k = i+'-'+j;
      fig.querySelector('[data-park-car="'+k+'"]').textContent = n || '–';
      const color = !n ? '#e3e9eb' : prefs[n-1] === j+1 ? '#bfe1d3' : '#ffdbbb';
      fig.querySelector('[data-park-slot="'+k+'"]').setAttribute('fill',color);
    }));
    const out = fig.querySelector('output');
    if (m === 4) {
      const [a,b] = rows;
      const list = v => v.length ? v.join(', ') : 'none';
      out.textContent = a.bad ?
        'Distances differ. M gives '+list(a.moves)+' and B gives '+list(b.moves)+'. Spot '+prefs[a.bad-1]+
        ' was full before car '+a.bad+' made its first request there.' :
        'Same distances · '+list(a.moves)+'. Every first request found its spot empty.';
    } else {
      const target = rows[1].slots, totals = [0,0];
      for (let i=1;i<=m;++i) for (let j=1;j<=m;++j) for (let k=1;k<=m;++k) {
        for (const r of [0,1]) {
          if (park([i,j,k],m,r).slots.every((x,t) => x === target[t])) totals[r]++;
        }
      }
      out.textContent = 'First gap at spot '+(target.indexOf(0)+1)+
        '. The bottom row comes from '+totals[0]+(totals[0] === 1 ? ' list' : ' lists')+
        ' under M and '+totals[1]+' under B.';
    }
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
