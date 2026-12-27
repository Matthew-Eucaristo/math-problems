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
