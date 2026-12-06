#!/usr/bin/env python3
"""Build biathlon.ai: shared menu, footer, explainer pages, sitemap.

Run from anywhere: python3 _build/site.py
Jekyll skips folders that start with "_", so this file is not published.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import PAGES  # noqa: E402

GC = '<script data-goatcounter="https://biathlon.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'

# Menu groups: (heading, [(path, label)])
MENU = [
    ("Play", [("/", "Today's race")]),
    ("Season", [("/schedule/", "Race schedule 2026/27"),
                ("/le-grand-bornand/", "Le Grand-Bornand 2026")]),
    ("Learn biathlon", [("/biathlon-rules/", "Rules for beginners"),
                        ("/race-formats/", "Race formats"),
                        ("/penalty-loop/", "The penalty loop"),
                        ("/biathlon-shooting/", "Shooting and targets"),
                        ("/biathlon-rifle/", "The biathlon rifle"),
                        ("/biathlon-relay/", "Relays explained"),
                        ("/biathlon-bibs/", "Bib colours and armbands"),
                        ("/why-biathletes-drool/", "Why biathletes drool"),
                        ("/biathlon-army/", "Why so many are soldiers"),
                        ("/biathlon-glossary/", "Glossary")]),
    ("For teachers and parents", [("/biathlon-games-for-kids/", "Biathlon games for kids")]),
]

MENU_CSS = """.top .menu-btn{display:inline-flex;flex-direction:column;justify-content:center;align-items:stretch;gap:4px;width:44px;height:44px;padding:0 11px;border:1px solid var(--line);border-radius:10px;background:transparent;cursor:pointer}
.top .menu-btn span{display:block;width:20px;height:2px;border-radius:2px;background:var(--ink)}
.top .menu-btn:focus-visible,.menu a:focus-visible,.menu-close:focus-visible{outline:3px solid var(--bib);outline-offset:2px}
.menu-scrim{position:fixed;inset:0;background:#0008;opacity:0;visibility:hidden;transition:opacity .2s;z-index:40}
.menu{position:fixed;inset:0 auto 0 0;width:min(320px,86vw);background:var(--bg);border-right:1px solid var(--line);overflow-y:auto;padding:14px 18px 28px;transform:translateX(-100%);visibility:hidden;transition:transform .2s,visibility .2s;z-index:41;font:16px/1.4 Barlow,system-ui,sans-serif}
.menu.open{transform:none;visibility:visible}.menu-scrim.open{opacity:1;visibility:visible}
.menu-head{display:flex;align-items:center;justify-content:space-between;margin-bottom:6px}
.menu-head b{font:800 24px/1 "Barlow Condensed",sans-serif}
.menu-close{width:44px;height:44px;border:1px solid var(--line);border-radius:10px;background:transparent;color:var(--ink);font-size:22px;cursor:pointer}
.menu h2{font:600 13px/1 Barlow,sans-serif;text-transform:uppercase;letter-spacing:.08em;color:var(--mut);margin:18px 0 6px}
.menu ul{list-style:none;margin:0;padding:0}
.menu a{display:block;padding:8px 10px;margin:0 -10px;border-radius:8px;text-decoration:none;color:var(--ink)}
.menu a:hover{background:color-mix(in srgb,var(--bib) 18%,transparent)}
.menu a[aria-current=page]{font-weight:600;box-shadow:inset 3px 0 0 var(--bib)}
.top .logo i{flex:none}
@media(max-width:430px){.top{gap:8px}.top .logo{font-size:22px}.top .play{padding:0 10px;font-size:16px}}"""

MENU_JS = """<script>
(()=>{const b=document.getElementById('menu-btn'),m=document.getElementById('site-menu'),s=document.getElementById('menu-scrim'),c=m.querySelector('.menu-close');
const set=o=>{m.classList.toggle('open',o);s.classList.toggle('open',o);b.setAttribute('aria-expanded',o);m.setAttribute('aria-hidden',!o);if(o)c.focus();else b.focus()};
b.addEventListener('click',()=>set(!m.classList.contains('open')));s.addEventListener('click',()=>set(false));c.addEventListener('click',()=>set(false));
addEventListener('keydown',e=>{if(e.key==='Escape'&&m.classList.contains('open')){e.stopPropagation();set(false)}},true);})();
</script>"""

BTN = ('<button class="menu-btn" id="menu-btn" aria-label="Open menu" aria-expanded="false" '
       'aria-controls="site-menu"><span></span><span></span><span></span></button>')

FOOT_CSS = """footer{border-top:1px solid var(--line);padding:18px max(4vw,16px);text-align:center;font-size:14px;color:var(--mut)}
.learn{display:flex;flex-wrap:wrap;gap:6px 18px;justify-content:center;margin:0 auto 10px;max-width:900px;font-weight:600}"""


def menu_html(current):
    out = ['<div class="menu-scrim" id="menu-scrim"></div>',
           '<nav class="menu" id="site-menu" aria-label="Site menu" aria-hidden="true">',
           '<div class="menu-head"><b>biathlon.ai</b><button class="menu-close" aria-label="Close menu">×</button></div>']
    for head, items in MENU:
        out.append(f'<h2>{head}</h2><ul>')
        for path, label in items:
            cur = ' aria-current="page"' if path == current else ''
            out.append(f'<li><a href="{path}"{cur}>{label}</a></li>')
        out.append('</ul>')
    out.append('</nav>')
    return "\n".join(out)


def footer_html():
    links = [(p, l) for _, items in MENU[1:] for p, l in items]
    nav = '<nav class="learn" aria-label="All pages">' + "".join(f'<a href="{p}">{l}</a>' for p, l in links) + '</nav>'
    return ('<footer>' + nav + '© 2026 biathlon.ai · Fan-made. Not affiliated with the IBU. · '
            'Contact: <a href="mailto:hello@webulous.ch">hello@webulous.ch</a> · No cookies. Anonymous visit stats by '
            '<a href="https://www.goatcounter.com">GoatCounter</a>.</footer>')


PAGE_CSS = """:root{color-scheme:light dark;--bg:light-dark(#f3f6f9,#0b1512);--ink:light-dark(#10201b,#e8efec);--mut:light-dark(#4d5f58,#9fb3ab);--pine:#0e3a2c;--snow:#f4f8fb;--bib:#ffd400;--line:light-dark(#d6e0e6,#22332d);--card:light-dark(#fff,#12201b)}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 Barlow,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:"Barlow Condensed",Barlow,sans-serif;letter-spacing:.01em;line-height:1.1;text-wrap:balance}
a{color:inherit}
.top{display:flex;align-items:center;gap:10px;padding:14px max(4vw,16px);max-width:1100px;margin:auto}
.logo{font:800 26px/1 "Barlow Condensed",sans-serif;display:flex;align-items:center;gap:8px;text-decoration:none}
.logo i{width:22px;height:22px;border-radius:50%;background:#111;box-shadow:0 0 0 4px var(--snow),0 0 0 5px var(--line)}
.top .sp{flex:1}
.play{display:inline-flex;align-items:center;height:44px;border-radius:10px;padding:0 14px;background:var(--bib);color:#111;font:800 18px/1 "Barlow Condensed",sans-serif;text-decoration:none;white-space:nowrap}
.play:focus-visible,.cta a:focus-visible{outline:3px solid var(--ink);outline-offset:2px}
article{max-width:720px;margin:auto;padding:0 max(4vw,16px) 24px}
.crumb{font-size:14px;color:var(--mut);margin:6px 0 0}
.crumb a{color:var(--mut)}
article h1{font-size:clamp(34px,6vw,52px);margin:6px 0 10px}
.answer{font-size:19px;background:var(--card);border-left:4px solid var(--bib);border-radius:12px;padding:14px 18px;margin:0 0 26px}
article h2{font-size:30px;margin:34px 0 8px}
article h3{font-size:22px;margin:22px 0 4px}
article p,article li{margin:0 0 12px}
article ul,article ol{padding-left:1.2em}
.tbl{overflow-x:auto;margin:0 0 14px}
table{width:100%;border-collapse:collapse;background:var(--card);border-radius:12px;overflow:hidden;font-size:15px}
th,td{padding:10px 12px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
th{font-weight:600;color:var(--mut);font-size:14px}
dl dt{font-weight:600;margin-top:12px}dl dd{margin:2px 0 0}
figure{margin:8px 0 18px}
figcaption{font-size:14px;color:var(--mut);margin-top:6px}
.cta{background:var(--pine);color:#fff;border-radius:18px;padding:clamp(18px,3vw,28px);margin:34px 0 10px}
.cta h2{margin:0 0 6px;color:var(--bib)}
.cta p{margin:0 0 14px;opacity:.92}
.cta a{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;border-radius:12px;background:var(--bib);color:#111;font:800 20px/1 "Barlow Condensed",sans-serif;text-decoration:none}
.related{margin-top:26px}.related ul{columns:2;column-gap:24px}@media(max-width:560px){.related ul{columns:1}}
.src{font-size:14px;color:var(--mut);margin-top:24px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}"""


def build_page(p):
    slug = p["slug"]
    url = f"https://biathlon.ai/{slug}/"
    path = f"/{slug}/"
    related = [x for x in PAGES if x["slug"] in p.get("related", [])]
    rel = ""
    if related:
        rel = ('<section class="related"><h2>Keep reading</h2><ul>' +
               "".join(f'<li><a href="/{r["slug"]}/">{r["h1"]}</a></li>' for r in related) + '</ul></section>')
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon-192.png" type="image/png" sizes="192x192">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="article">
<meta property="og:title" content="{p['h1']}">
<meta property="og:description" content="{p['desc']}">
<meta property="og:url" content="{url}">
<meta name="theme-color" content="#0e3a2c">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;800&family=Barlow:wght@400;600&display=swap">
<style>
{PAGE_CSS}
{MENU_CSS}
{FOOT_CSS}
</style>
</head>
<body>
<header class="top">
  {BTN}
  <a class="logo" href="/"><i aria-hidden="true"></i>biathlon.ai</a>
  <span class="sp"></span>
  <a class="play" href="/">Play today's race</a>
</header>
{menu_html(path)}
<article>
<p class="crumb"><a href="/">biathlon.ai</a> › {p['h1']}</p>
<h1>{p['h1']}</h1>
<p class="answer">{p['answer']}</p>
{p['body']}
<section class="cta">
  <h2>Try it yourself</h2>
  <p>{p['cta']}</p>
  <a href="/">Play today's race</a>
</section>
{rel}
<p class="src">Sources: {p['sources']}. Checked {p.get('checked', '5 December 2026')}. Rules can change, so the <a href="https://www.biathlonworld.com/discover-biathlon/how-it-works/rules-overview">IBU rules overview</a> has the final word.</p>
</article>
{footer_html()}
{MENU_JS}
{GC}
</body>
</html>
"""
    d = os.path.join(ROOT, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(html)


def patch_static(rel, current, right_html):
    """Swap header, menu, footer and their CSS/JS into a hand-made page."""
    fp = os.path.join(ROOT, rel)
    h = open(fp).read()
    h = re.sub(r'<header class="top">.*?</header>\n(?:<div class="menu-scrim".*?</nav>\n)?',
               '<header class="top">\n  ' + BTN + '\n  <a class="logo" href="/"><i aria-hidden="true"></i>biathlon.ai</a>\n'
               '  <span class="sp"></span>\n  ' + right_html + '\n</header>\n' + menu_html(current) + '\n',
               h, count=1, flags=re.S)
    h = re.sub(r'<footer>.*?</footer>', footer_html(), h, count=1, flags=re.S)
    h = re.sub(r'/\* menu:start \*/.*?/\* menu:end \*/\n', '', h, flags=re.S)
    h = h.replace('</style>\n</head>', '/* menu:start */\n' + MENU_CSS + '\n/* menu:end */\n</style>\n</head>', 1)
    h = re.sub(r'<script>\n\(\(\)=>\{const b=document.getElementById\(\'menu-btn\'\).*?</script>\n', '', h, flags=re.S)
    h = h.replace(GC, MENU_JS + '\n' + GC, 1)
    open(fp, "w").write(h)


def sitemap():
    urls = ["", "schedule/"] + [p["slug"] + "/" for p in PAGES]
    body = "".join(f"  <url><loc>https://biathlon.ai/{u}</loc><lastmod>2026-12-05</lastmod></url>\n" for u in urls)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '</urlset>\n')


if __name__ == "__main__":
    for p in PAGES:
        build_page(p)
    patch_static("index.html", "/", '<button id="snd" aria-pressed="true">Sound: on</button>')
    patch_static("schedule/index.html", "/schedule/", '<a class="play" href="/">Play today\'s race</a>')
    sitemap()
    print(len(PAGES), "pages built")
