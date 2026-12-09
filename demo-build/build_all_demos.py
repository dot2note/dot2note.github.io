"""Build every Dot2Note demo into the dot2note.github.io repo."""
import sys
sys.path.insert(0, "/home/claude")
from demo_kit import make_demo
import strip

SITE = "/home/claude/dot2note.github.io"
MEGA = "/home/claude/kidslearningmegabundle/Dot2Note-Mega-Bundle/1-HTML-Templates"
SPROUT = "/home/claude/sproutmathpracticek8/product/Sprout-Math-K8-Kit"
HOST = "/home/claude/hostkit/product/Dot2Note-Host-Kit/1-HTML-Tools"
REST = "/home/claude/restaurantkit/product/Dot2Note-Restaurant-Kit/1-HTML-Tools"

MEGA_ETSY = "https://www.etsy.com/listing/4624698970"
SPROUT_ETSY = "https://www.etsy.com/listing/4631644659"
SHOP = "https://www.etsy.com/shop/Dot2Note"
HOST_ETSY = "https://www.etsy.com/listing/4631626419"
REST_ETSY = "https://www.etsy.com/listing/4631640995"

def csv_block(kit):
    return {"sel": "#bCsv", "title": "CSV export is in the full version",
            "text": f"Export your data to Excel or Google Sheets with the full {kit}. Printing works in the demo, with a DEMO watermark."}

DEMOS = [
    # ---------- Kids Learning Mega Bundle ----------
    dict(src=f"{MEGA}/crayontalk.html", dst="crayontalk", name="CrayonTalk",
         title="DEMO · CrayonTalk Crayon Illustrations · Dot2Note",
         etsy=MEGA_ETSY, button="Get the full bundle on Etsy",
         line="Explore and recolor 29 free drawings. All 136, with SVG and PNG downloads, come with the full Mega Bundle.",
         transform=strip.crayontalk,
         blocks=[{"sel": "[data-dl], #dlSvgBtn, #dlPngBtn", "title": "Downloads are in the full version",
                  "text": "Recolor the free drawings here. Download all 136 as SVG and PNG with the Kids Learning Mega Bundle."}],
         js=r"""
(function(){
  var locked = {};
  illustrations.forEach(function(i){ if (i.draw('#000').indexOf('data-d2n-lock') !== -1) locked[i.id] = 1; });
  function hit(e){
    var c = e.target && e.target.closest && e.target.closest('.illus-card');
    if (!c || !locked[c.dataset.id]) return;
    if (e.type === 'keydown' && e.key !== 'Enter' && e.key !== ' ') return;
    e.preventDefault(); e.stopImmediatePropagation();
    d2nDemoLock('This drawing is in the full version', 'The demo has 29 free drawings to explore and recolor. Get all 136 crayon drawings, with SVG and PNG downloads, in the Kids Learning Mega Bundle.');
  }
  window.addEventListener('click', hit, true);
  window.addEventListener('keydown', hit, true);
})();
"""),
    dict(src=f"{MEGA}/crayontalk-printables.html", dst="printables", name="CrayonTalk Printables",
         title="DEMO · CrayonTalk Printables · Dot2Note",
         etsy=MEGA_ETSY, button="Get the full bundle on Etsy",
         line="Make worksheets, cards and charts. Demo pages carry a DEMO watermark; the full version prints clean.",
         wm=[".sheet"]),

    # ---------- Sprout Math ----------
    dict(src=f"{SPROUT}/Sprout-Math-App.html", dst="sprout-math", name="Sprout Math",
         title="DEMO · Sprout Math K–8 Practice App · Dot2Note",
         etsy=SPROUT_ETSY, button="Get all 50 skills on Etsy",
         transform=strip.sprout,
         line="2 free skills in every grade. The full kit has all 50 skills plus 100 printable worksheets.",
         replace=[(
             "<script>\n{\nconst {S,GRADES,rng}=SM;",
             # Demo: first 2 skills per grade are open. Locked skills borrow an open skill's
             # problems, so "Today's ten" mixed review only ever uses the free skills.
             "<script>(function(){var by={};window.D2N_OPEN={};SM.S.forEach(function(s){(by[s.g]=by[s.g]||[]).push(s)});"
             "Object.keys(by).forEach(function(g){var open=by[g].slice(0,2);open.forEach(function(s){D2N_OPEN[s.id]=1});"
             "by[g].slice(2).forEach(function(s,i){s.gen=open[i%open.length].gen})})})();</script>\n"
             "<script>\n{\nconst {S,GRADES,rng}=SM;")],
         css=".go[data-demo-lock]{background:#eee!important;color:#777!important;border-color:#ddd!important}",
         blocks=[{"sel": "[data-demo-lock]", "title": "This skill is in the full version",
                  "text": "The demo has 2 free skills in every grade. Get all 50 skills (K to Grade 8) and 100 printable worksheets with answer keys in the full Sprout Math kit."}],
         js=r"""
(function(){
  function mark(){
    document.querySelectorAll('#grid .go[data-s]').forEach(function(b){
      if (!window.D2N_OPEN || D2N_OPEN[b.dataset.s]) return;
      if (b.dataset.demoLock) return;
      b.setAttribute('data-demo-lock', '1'); b.textContent = '🔒 Full version';
    });
    var p = document.getElementById('featP');
    if (p && !p.dataset.demo) { p.dataset.demo = 1; p.textContent = 'Ten problems from the free skills in this grade. Great for a daily warm-up.'; }
  }
  var g = document.getElementById('grid');
  if (g) new MutationObserver(mark).observe(g, {childList: true});
  mark();
})();
"""),

    # ---------- Host Kit ----------
    dict(src=f"{HOST}/welcome-book.html", dst="welcome-book", name="Welcome Book Builder",
         title="DEMO · Welcome Book Builder for Airbnb Hosts · Dot2Note",
         etsy=HOST_ETSY, button="Get the Host Kit on Etsy",
         line="Build your welcome book free. Demo pages carry a DEMO watermark; the full Host Kit prints and saves clean.",
         wm=[".pg"]),
    dict(src=f"{HOST}/sign-maker.html", dst="sign-maker", name="Sign Maker",
         title="DEMO · Wi-Fi & House Sign Maker for Hosts · Dot2Note",
         etsy=HOST_ETSY, button="Get the Host Kit on Etsy",
         line="Design your Wi-Fi and house signs free. Demo signs carry a DEMO watermark; the full Host Kit prints clean.",
         wm=[".face"]),
    dict(src=f"{HOST}/booking-tracker.html", dst="booking-tracker", name="Booking & Profit Tracker",
         title="DEMO · Booking & Profit Tracker for Hosts · Dot2Note",
         etsy=HOST_ETSY, button="Get the Host Kit on Etsy",
         line="Explore the tracker with example bookings. Add up to 5 of your own; the full Host Kit has no limits and CSV export.",
         wm_print_body=True,
         blocks=[csv_block("Host Kit")],
         caps=[{"sel": "[data-act='addB']", "id": "host-bookings", "max": 5, "title": "Demo limit reached",
                "text": "The demo lets you add 5 bookings. Track every booking, expense and cleaning with the full Host Kit."},
               {"sel": "[data-act='addE']", "id": "host-expenses", "max": 5, "title": "Demo limit reached",
                "text": "The demo lets you add 5 expenses. Track everything with the full Host Kit."}]),

    # ---------- Restaurant Kit ----------
    dict(src=f"{REST}/menu-maker.html", dst="menu-maker", name="Menu Maker",
         title="DEMO · Menu Maker for Restaurants & Cafés · Dot2Note",
         etsy=REST_ETSY, button="Get the Restaurant Kit on Etsy",
         line="Design your menu free. Demo menus carry a DEMO watermark; the full Restaurant Kit prints and saves clean.",
         wm=[".sheet"]),
    dict(src=f"{REST}/food-cost-calculator.html", dst="food-cost", name="Food Cost Calculator",
         title="DEMO · Food Cost Calculator · Dot2Note",
         etsy=REST_ETSY, button="Get the Restaurant Kit on Etsy",
         line="Try it with the example dishes and add up to 3 of your own. The full Restaurant Kit has no limits and CSV export.",
         wm_print_body=True,
         blocks=[csv_block("Restaurant Kit")],
         caps=[{"sel": "#bAdd, #bDup", "id": "rest-dishes", "max": 3, "title": "Demo limit reached",
                "text": "The demo lets you add 3 dishes. Cost your whole menu with the full Restaurant Kit."}]),
    dict(src=f"{REST}/tip-out-calculator.html", dst="tip-out", name="Tip-Out Calculator",
         title="DEMO · Tip-Out Calculator · Dot2Note",
         etsy=REST_ETSY, button="Get the Restaurant Kit on Etsy",
         line="Try the tip pool with the example team and add up to 3 people. The full Restaurant Kit has no limits and CSV export.",
         wm_print_body=True,
         blocks=[csv_block("Restaurant Kit")],
         caps=[{"sel": "[data-act='staffAdd'], [data-act='srvAdd']", "id": "rest-staff", "max": 3, "title": "Demo limit reached",
                "text": "The demo lets you add 3 people. Split tips for your whole team with the full Restaurant Kit."}]),
]

for d in DEMOS:
    n = make_demo(d["src"], f"{SITE}/{d['dst']}/index.html", d)
    print(f"{d['dst']:16s} {n//1024} KB")
