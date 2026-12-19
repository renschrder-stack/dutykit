// DutyKit: Herkunft der Besucher (nur Domain) und Kopierknopf.
// Kein Cookie, kein Speicher im Browser, keine fremden Dienste. Braucht script-src 'self' (deploy/Caddyfile).
(function () {
  var bild = document.querySelector('img[src*="/mcp/z.gif?s="]');
  var treffer = bild && /[?&]s=([a-z0-9-]+)/.exec(bild.getAttribute('src'));
  var seite = treffer ? treffer[1] : '';

  // Herkunft: nur die Domain der verweisenden Seite, nie die volle Adresse.
  try {
    var domain = document.referrer ? new URL(document.referrer).hostname.toLowerCase().replace(/^www\./, '') : '';
    if (domain && domain !== location.hostname.replace(/^www\./, '')) {
      new Image().src = '/mcp/h?d=' + encodeURIComponent(domain);
    }
  } catch (e) { /* Zählung darf die Seite nie stören */ }

  // Kopierknopf für den Verbindungsbefehl und die Adresse.
  if (!navigator.clipboard) return;
  var bloecke = document.querySelectorAll('aside.next pre, pre[data-copy]');
  Array.prototype.forEach.call(bloecke, function (pre) {
    var knopf = document.createElement('button');
    knopf.type = 'button';
    knopf.textContent = 'Copy';
    knopf.setAttribute('aria-label', 'Copy to clipboard');
    knopf.style.cssText = 'font:inherit;font-size:14px;padding:3px 12px;margin:-0.6em 0 1em;cursor:pointer;' +
      'border:1px solid var(--line,#ccc);border-radius:6px;background:var(--code,#f1efe9);color:inherit';
    knopf.addEventListener('click', function () {
      navigator.clipboard.writeText(pre.textContent.trim()).then(function () {
        knopf.textContent = 'Copied';
        if (seite) new Image().src = '/mcp/c?s=' + seite;
        setTimeout(function () { knopf.textContent = 'Copy'; }, 2000);
      }, function () { knopf.textContent = 'Select and copy'; });
    });
    pre.parentNode.insertBefore(knopf, pre.nextSibling);
  });
})();
