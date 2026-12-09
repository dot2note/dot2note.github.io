"""Shared demo layer for Dot2Note HTML tools.

make_demo(src, dst, cfg) copies a product HTML file and adds:
  - a DEMO banner with a button to the Etsy listing
  - a faint "DEMO · dot2note" watermark on the preview pages (so PNG, PDF and print carry it)
    and/or on anything printed from the page
  - blocked buttons (e.g. CSV export, downloads) that open an "in the full version" popup
  - caps on how many items a visitor can add
  - a demo notice at the bottom of the page
"""
import json
from urllib.parse import quote

WM_SVG = ("<svg xmlns='http://www.w3.org/2000/svg' width='380' height='260'>"
          "<text x='190' y='140' text-anchor='middle' font-family='Arial,sans-serif' font-size='30' "
          "font-weight='700' fill='#7f7f7f' fill-opacity='0.2' transform='rotate(-30 190 130)'>"
          "DEMO · dot2note</text></svg>")
WM_URL = 'url("data:image/svg+xml,' + quote(WM_SVG, safe="") + '")'
WM_LAYER = (f"content:'';position:absolute;inset:0;background-image:{WM_URL};background-repeat:repeat;"
            "pointer-events:none;z-index:2147483000;-webkit-print-color-adjust:exact;print-color-adjust:exact")

FONT = "system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"

BASE_CSS = f"""
.d2n-demo-bar{{font-family:{FONT};background:#1A1A2E;color:#fff;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px 14px;padding:10px 16px;text-align:center;font-size:13px;line-height:1.4;position:relative;z-index:30}}
.d2n-demo-bar b{{color:#FFD93D;letter-spacing:1px}}
.d2n-demo-btn{{font-family:{FONT};display:inline-block;background:#FF6B6B;color:#fff!important;text-decoration:none!important;font-weight:800;padding:8px 16px;border-radius:999px;font-size:13px;white-space:nowrap;border:0;line-height:1.3}}
.d2n-demo-foot{{font-family:{FONT};text-align:center;font-size:12px;color:#777;padding:18px 16px 26px;line-height:1.6}}
.d2n-demo-foot a{{color:#D4532E}}
#d2nDemoLock{{position:fixed;inset:0;background:rgba(0,0,0,.42);z-index:2147483600;display:flex;align-items:center;justify-content:center;padding:20px}}
#d2nDemoLock .box{{font-family:{FONT};background:#fff;color:#1A1A2E;border-radius:20px;max-width:360px;width:100%;padding:26px 22px 14px;text-align:center;border-top:5px solid #FF6B6B;box-shadow:0 20px 60px rgba(0,0,0,.25)}}
#d2nDemoLock .big{{font-size:40px;line-height:1.2}}
#d2nDemoLock h3{{font-size:19px;margin:6px 0 8px;line-height:1.3}}
#d2nDemoLock p{{font-size:14px;color:#555;margin:0 0 18px;line-height:1.55}}
#d2nDemoLock .later{{display:block;margin:10px auto 0;background:none;border:0;color:#888;font:inherit;font-size:14px;font-weight:700;cursor:pointer;padding:8px}}
@media print{{.d2n-demo-bar,.d2n-demo-foot,#d2nDemoLock{{display:none!important}}}}
"""

JS = r"""
(function(){
  var C = __CFG__;
  function popup(title, text){
    var old = document.getElementById('d2nDemoLock'); if (old) old.remove();
    var o = document.createElement('div'); o.id = 'd2nDemoLock';
    o.innerHTML = '<div class="box" role="dialog" aria-modal="true"><div class="big">🔒</div><h3></h3><p></p>' +
      '<a class="d2n-demo-btn" target="_blank" rel="noopener"></a><button class="later" type="button">Keep trying the demo</button></div>';
    o.querySelector('h3').textContent = title;
    o.querySelector('p').textContent = text;
    var a = o.querySelector('a'); a.href = C.etsy; a.textContent = C.button;
    o.addEventListener('click', function(e){ if (e.target === o || e.target.classList.contains('later')) o.remove(); });
    document.body.appendChild(o);
  }
  window.d2nDemoLock = popup;
  function count(id){ try { return +localStorage.getItem('d2nDemoCap:' + id) || 0; } catch(e){ return 0; } }
  function bump(id){ try { localStorage.setItem('d2nDemoCap:' + id, count(id) + 1); } catch(e){} }
  // Runs before the tool's own click handlers, so a blocked button never reaches the tool
  window.addEventListener('click', function(e){
    var t = e.target; if (!t || !t.closest) return;
    if (t.closest('#d2nDemoLock')) return;
    for (var i = 0; i < C.blocks.length; i++) {
      var b = C.blocks[i];
      if (t.closest(b.sel)) { e.preventDefault(); e.stopImmediatePropagation(); popup(b.title, b.text); return; }
    }
    for (var j = 0; j < C.caps.length; j++) {
      var c = C.caps[j];
      if (t.closest(c.sel)) {
        if (count(c.id) >= c.max) { e.preventDefault(); e.stopImmediatePropagation(); popup(c.title, c.text); return; }
        bump(c.id); return;
      }
    }
  }, true);
})();
"""


def make_demo(src, dst, cfg):
    html = open(src, encoding="utf-8").read()
    if cfg.get("transform"):                # remove locked content from the page itself
        html = cfg["transform"](html)

    css = BASE_CSS
    for sel in cfg.get("wm", []):           # watermark on preview pages (screen, PNG, PDF, print)
        css += f"{sel}{{position:relative}}{sel}::after{{{WM_LAYER}}}\n"
    if cfg.get("wm_print_body"):            # watermark on anything printed from the page
        css += f"@media print{{body::after{{{WM_LAYER.replace('position:absolute','position:fixed')}}}}}\n"
    css += cfg.get("css", "")
    head_add = f'<style id="d2nDemoStyle">{css}</style>\n'

    h = html.index("</head>")
    html = html[:h] + head_add + html[h:]

    b = html.index("<body")
    b = html.index(">", b) + 1
    banner = (f'\n<div class="d2n-demo-bar" role="note"><span><b>DEMO</b>&nbsp; {cfg["line"]}</span>'
              f'<a class="d2n-demo-btn" href="{cfg["etsy"]}" target="_blank" rel="noopener">{cfg["button"]}</a></div>\n')
    html = html[:b] + banner + html[b:]

    for old, new in cfg.get("replace", []):
        assert html.count(old) == 1, (dst, old[:70], html.count(old))
        html = html.replace(old, new)

    js_cfg = {"etsy": cfg["etsy"], "button": cfg["button"],
              "blocks": cfg.get("blocks", []), "caps": cfg.get("caps", [])}
    tail = (f'\n<div class="d2n-demo-foot">© 2026 Dot2Note · {cfg["name"]} demo, for preview only (not for personal, '
            f'classroom or business use). <a href="{cfg["etsy"]}" target="_blank" rel="noopener">Get the full version</a> · '
            f'<a href="https://dot2note.github.io/" target="_blank" rel="noopener">More Dot2Note tools</a></div>\n'
            f'<script id="d2nDemoScript">{JS.replace("__CFG__", json.dumps(js_cfg, ensure_ascii=False))}'
            f'{cfg.get("js", "")}</script>\n')
    e = html.rindex("</body>")
    html = html[:e] + tail + html[e:]

    if cfg.get("title"):
        import re
        html = re.sub(r"<title>[^<]*</title>", f"<title>{cfg['title']}</title>", html, count=1)

    import os
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, "w", encoding="utf-8").write(html)
    return len(html)
