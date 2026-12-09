"""Turn the full Kids Learning Journal into a public demo build.

Demo limits: banner + Etsy button, only this month and next month open,
"DEMO" watermark on every PDF/print, demo notice in the footer.
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import strip
html = open(src, encoding="utf-8").read()
html = strip.journal(html)  # only the 2 free months' content goes into the demo

ETSY = "https://www.etsy.com/listing/4624698970"
SHOP = "https://www.etsy.com/shop/Dot2Note"

def replace_once(text, old, new):
    assert text.count(old) == 1, f"expected exactly one match for: {old[:60]!r} (found {text.count(old)})"
    return text.replace(old, new)

# ---------- <head> ----------
html = replace_once(html,
    "<title>Element 8 — Kids' Learning Journal</title>",
    "<title>DEMO · Kids' Learning Journal · Dot2Note</title>\n"
    '<meta name="description" content="Try the Dot2Note Kids\' Learning Journal free in your browser. Demo preview. Full version on Etsy.">')

DEMO_CSS = """
<style id="demoStyle">
  .demo-bar{background:#1A1A2E;color:#fff;font-family:'Poppins',sans-serif;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px 14px;padding:10px 16px;text-align:center;font-size:13px;line-height:1.4}
  .demo-bar b{color:#FFD93D;letter-spacing:1px}
  .demo-btn{display:inline-block;background:#FF6B6B;color:#fff!important;text-decoration:none;font-weight:800;padding:8px 16px;border-radius:999px;font-size:13px;white-space:nowrap}
  .demo-btn:active{transform:scale(.97)}
  .month-card.demo-locked{opacity:.45;filter:grayscale(.8);position:relative}
  .demo-lock{display:block;margin-top:4px;font-size:11px;font-weight:800;color:#1A1A2E}
  .demo-note{background:#FFF3DC;border:2px dashed #FF9A3C;border-radius:12px;padding:8px 12px;font-size:12px;font-weight:700;color:#7A4A00;margin:0 0 14px}
  .demo-foot{margin-top:14px;font-size:13px}
  .demo-foot a{color:#FFD93D}
  #demoLock{position:fixed;inset:0;background:rgba(0,0,0,.4);z-index:10000;display:flex;align-items:center;justify-content:center;padding:20px}
  #demoLock .box{background:#fff;border-radius:20px;max-width:360px;width:100%;padding:28px 24px;text-align:center;font-family:'Poppins',sans-serif;border-top:5px solid #FF6B6B}
  #demoLock .big{font-size:44px}
  #demoLock h3{font-size:20px;margin:6px 0 8px;color:#1A1A2E}
  #demoLock p{font-size:14px;color:#555;margin-bottom:18px;line-height:1.6}
  #demoLock .later{display:block;margin:12px auto 0;background:none;border:0;color:#888;font:inherit;font-weight:700;cursor:pointer;padding:8px}
  /* phone tidy-ups */
  @media (max-width:600px){
    .masthead{padding:8px 14px!important;font-size:10px!important;letter-spacing:1px!important}
    .masthead span:last-child{display:none}
    .action-toolbar{padding:10px 14px!important;gap:8px!important}
    .toolbar-label{display:none}
    #activeTopicBadge{margin-left:0!important;width:100%}
    .cover-header{padding:0 18px!important}
    .achievements{padding:0 16px 24px!important}
    .gen-form-row{grid-template-columns:1fr!important}
    .month-grid{grid-template-columns:repeat(2,1fr)!important}
    .demo-bar{font-size:12px}
  }
  /* a browser print of the page itself is watermarked too */
  @media print{
    .demo-bar{display:none}
    body::after{content:"";position:fixed;inset:0;background-image:WM_URL;background-repeat:repeat;pointer-events:none;z-index:99999;-webkit-print-color-adjust:exact;print-color-adjust:exact}
  }
</style>
"""

# Watermark tile (also reused from JS for the generated PDFs)
from urllib.parse import quote
WM_SVG = ("<svg xmlns='http://www.w3.org/2000/svg' width='380' height='260'>"
          "<text x='190' y='140' text-anchor='middle' font-family='Arial,sans-serif' font-size='30' "
          "font-weight='700' fill='#000' fill-opacity='0.09' transform='rotate(-30 190 130)'>"
          "DEMO · dot2note</text></svg>")
WM_URL = 'url("data:image/svg+xml,' + quote(WM_SVG, safe="") + '")'
DEMO_CSS = DEMO_CSS.replace("WM_URL", WM_URL)

_h = html.index("</head>")  # the page's own head (later ones are inside print templates)
html = html[:_h] + DEMO_CSS + html[_h:]

# ---------- banner at the top ----------
BANNER = f"""<body>
<!-- DEMO BANNER -->
<div class="demo-bar" role="note">
  <span><b>DEMO PREVIEW</b> &nbsp;Try it free! The full version has all 12 months and watermark-free PDFs.</span>
  <a class="demo-btn" href="{ETSY}" target="_blank" rel="noopener">Get the full version on Etsy</a>
</div>
"""
html = replace_once(html, "<body>\n\n<!-- MASTHEAD -->", BANNER + "\n<!-- MASTHEAD -->")

# ---------- notes in the worksheet tool and journal ----------
html = replace_once(html,
    '<p class="gen-subtitle">Generate a printable worksheet based on the current month\'s articles and content.</p>',
    '<p class="gen-subtitle">Generate a printable worksheet based on the current month\'s articles and content.</p>\n'
    '    <p class="demo-note">Demo: worksheet PDFs include a "DEMO" watermark. The full version prints clean pages.</p>')

# ---------- footer ----------
html = replace_once(html,
    "<p style=\"margin-top:6px\">Made with love for curious kids everywhere ✏️ 🌈 🚀</p>",
    "<p style=\"margin-top:6px\">Made with love for curious kids everywhere ✏️ 🌈 🚀</p>\n"
    f"  <p class=\"demo-foot\">© 2026 Dot2Note. Demo for preview only, not for personal or classroom use. "
    f"<a href=\"{ETSY}\" target=\"_blank\" rel=\"noopener\">Get the full version on Etsy</a> · "
    f"<a href=\"{SHOP}\" target=\"_blank\" rel=\"noopener\">More from Dot2Note</a></p>")

# ---------- demo behaviour ----------
DEMO_JS = r"""
<script id="demoScript">
(function(){
  var ETSY = '__ETSY__';
  var WM_URL = '__WM_URL__';
  // Months open in the demo: this month and next month
  var OPEN = [currentMonth, (currentMonth + 1) % 12];

  function lockPopup(title, text){
    var old = document.getElementById('demoLock'); if (old) old.remove();
    var o = document.createElement('div'); o.id = 'demoLock';
    o.innerHTML = '<div class="box"><div class="big">🔒</div><h3></h3><p></p>' +
      '<a class="demo-btn" href="' + ETSY + '" target="_blank" rel="noopener">Get the full version on Etsy</a>' +
      '<button class="later" type="button">Keep trying the demo</button></div>';
    o.querySelector('h3').textContent = title;
    o.querySelector('p').textContent = text;
    o.addEventListener('click', function(e){ if (e.target === o || e.target.classList.contains('later')) o.remove(); });
    document.body.appendChild(o);
  }
  window.demoLockPopup = lockPopup;

  // Month grid: show locked months
  var _renderMonthGrid = window.renderMonthGrid;
  window.renderMonthGrid = function(){
    _renderMonthGrid.apply(this, arguments);
    document.querySelectorAll('.month-card').forEach(function(c){
      var i = parseInt(c.id.replace('mc_', ''), 10);
      if (OPEN.indexOf(i) === -1) {
        c.classList.add('demo-locked');
        c.insertAdjacentHTML('beforeend', '<span class="demo-lock">🔒 Full version</span>');
      }
    });
  };

  // Picking a locked month opens the unlock popup instead
  var _selectMonth = window.selectMonth;
  window.selectMonth = function(idx){
    if (OPEN.indexOf(idx) === -1) {
      var t = monthlyTopics[idx] || {topic:'', emoji:''};
      lockPopup(MONTH_NAMES[idx] + ': ' + t.emoji + ' ' + t.topic,
        'This month is in the full version. The demo includes ' + MONTH_NAMES[OPEN[0]] + ' and ' + MONTH_NAMES[OPEN[1]] + '. Get all 12 monthly themes with the full journal.');
      return;
    }
    return _selectMonth.apply(this, arguments);
  };

  // Every generated PDF (journal entry + worksheets) gets a DEMO watermark and a footer line
  var WM_CSS = 'html,body{position:relative}body::after{content:"";position:absolute;left:0;top:0;right:0;bottom:0;' +
    'background-image:' + WM_URL + ';background-repeat:repeat;pointer-events:none;z-index:99999;' +
    '-webkit-print-color-adjust:exact;print-color-adjust:exact}';
  var FOOT = '<p style="margin-top:24px;text-align:center;font-family:Arial,sans-serif;font-size:11px;color:#999;">' +
    'Demo version · Full version: etsy.com/shop/Dot2Note</p>';
  var _savePdf = window.czSavePdf;
  window.czSavePdf = function(html, name){
    html = String(html).replace('</head>', '<style>' + WM_CSS + '</style></head>');
    var i = html.lastIndexOf('</body>');
    if (i !== -1) html = html.slice(0, i) + FOOT + html.slice(i);
    return _savePdf.call(this, html, String(name || 'page.pdf').replace(/\.pdf$/, '-demo.pdf'));
  };
})();
</script>
"""
DEMO_JS = DEMO_JS.replace("__ETSY__", ETSY).replace("__WM_URL__", WM_URL.replace("'", "\\'"))
idx = html.rfind("</body>")
html = html[:idx] + DEMO_JS + html[idx:]

open(dst, "w", encoding="utf-8").write(html)
print("written", dst, len(html), "bytes")
