// Fill Google Scholar numbers from data/scholar.json (updated weekly by a GitHub Action).
// The numbers already in the page stay as a fallback if the file can't be loaded.
(function () {
  fetch('data/scholar.json', { cache: 'no-cache' })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (d) {
      if (!d) return;
      document.querySelectorAll('[data-scholar]').forEach(function (el) {
        var k = el.getAttribute('data-scholar');
        if (d[k] !== undefined && d[k] !== null && d[k] !== '') el.textContent = d[k];
      });
    })
    .catch(function () {});
})();
