// Runs before the VoiceStudio app loads. It tells the app where its backend is,
// because GitHub Pages / Cloudflare Pages can only host the web page, not the AI models.
//
// Ways to set the backend (first one found wins):
//   1. Open the site once with ?backend=https://YOUR-SPACE.hf.space  (remembered in this browser)
//   2. The BACKEND_URL repository variable, baked in at build time (below)
(function () {
  var DEFAULT_BACKEND = "__BACKEND_URL__";
  try {
    var params = new URLSearchParams(location.search);
    var fromQuery = params.get("backend");
    if (fromQuery) {
      localStorage.setItem("ov_backend_url", fromQuery.replace(/\/+$/, ""));
      params.delete("backend");
      var rest = params.toString();
      history.replaceState(null, "", location.pathname + (rest ? "?" + rest : "") + location.hash);
    }
  } catch (e) {}
  var stored = "";
  try { stored = localStorage.getItem("ov_backend_url") || ""; } catch (e) {}
  var base = stored || (DEFAULT_BACKEND.indexOf("__") === 0 ? "" : DEFAULT_BACKEND);
  if (base) window.__OMNIVOICE_API_BASE__ = base.replace(/\/+$/, "");
})();
