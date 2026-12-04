let _DYNAMIC_BACKEND = "";
fetch('/api_config').then(r => r.json()).then(d => { _DYNAMIC_BACKEND = d.backend || ""; });

const _origFetch = window.fetch;
window.fetch = function(url, options) {
  if (typeof url === 'string' && (url.startsWith('/start') || url.startsWith('/logs') || url.startsWith('/stop') || url.startsWith('/clear'))) {
    if (_DYNAMIC_BACKEND) {
      url = _DYNAMIC_BACKEND + url;
    }
  }
  return _origFetch(url, options);
};
