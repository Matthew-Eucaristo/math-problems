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
