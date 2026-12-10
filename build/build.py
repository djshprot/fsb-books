"""Build output/fsb-books/index.html from the JSON data files in this folder."""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]  # path to output/fsb-books
COVERS = os.path.join(OUT, "covers")

def load(name):
    p = os.path.join(HERE, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []

def ver(path):
    import hashlib
    return hashlib.md5(open(path, "rb").read()).hexdigest()[:8]

def cover_src(prefix, book):
    local = f"{prefix}{book['band']:02d}.jpg"
    path = os.path.join(COVERS, local)
    if os.path.exists(path):
        return "covers/" + local + "?v=" + ver(path)
    return book.get("cover_url") or ""

sys.path.insert(0, HERE)
from modal_parts import MODAL_CSS, MODAL_JS
COPYRIGHT = "2026 Pavel Paulau"
EN = json.load(open(os.path.join(HERE, "en.json"), encoding="utf-8"))
LOGO = re.sub(r'width="[^"]*" height="[^"]*" ', 'class="logo" role="img" aria-label="FSB Books" ', open(os.path.join(OUT, "fsb-books-logo.svg"), encoding="utf-8").read(), count=1)

DETAILS = json.load(open(os.path.join(HERE, "details.json"), encoding="utf-8"))
GALLERY = os.path.join(OUT, "gallery")
BOOKS = {}
SERIES = {"ed": "FSB Edition", "wa": "Wege zur Architektur", "ex": "FSB Edition"}

def links_for(bid, b, det):
    from urllib.parse import quote_plus
    out = []
    isbn = (b.get("isbn") or "").replace("-", "")
    if det.get("dnb"):
        out.append(["DNB catalogue", f"https://d-nb.info/{det['dnb']}"])
    elif isbn:
        out.append(["DNB catalogue", f"https://portal.dnb.de/opac.htm?method=simpleSearch&query={isbn}"])
    if isbn:
        out.append(["Buy on ZVAB", f"https://www.zvab.com/servlet/SearchResults?isbn={isbn}"])
    else:
        out.append(["Buy on ZVAB", "https://www.zvab.com/servlet/SearchResults?tn=" + quote_plus(b["title"].split(" · ")[0]) + "&an=" + quote_plus(b["authors"].split(",")[0].split("—")[0].strip())])
    if det.get("booksdesign"):
        out.append(["books.design", det["booksdesign"]])
    return out

def card(prefix, b, label):
    src = cover_src(prefix, b)
    bid = f"{prefix}{b['band']:02d}"
    b = dict(b); b["authors"], b["description_ru"] = EN[bid]
    det = DETAILS.get(bid, {})
    gal = []
    n = 1
    while os.path.exists(os.path.join(GALLERY, f"{bid}-{n}.jpg")):
        gal.append(f"gallery/{bid}-{n}.jpg?v=" + ver(os.path.join(GALLERY, f"{bid}-{n}.jpg"))); n += 1
    facts = dict(det.get("facts", {}))
    if "Credits" in facts:
        facts["Credits"] = ", ".join(", ".join(n.replace(" ", "\u00a0") for n in seg.split(", ")) for seg in facts["Credits"].split(" · "))
    if b.get("isbn"):
        facts["ISBN"] = b["isbn"]
    elif prefix == "wa":
        facts["ISBN"] = "none (private printing)"
    lbl = f"{label} · {b['year']}" if prefix == "ex" else f"{label} {b['band']} · {b['year']}"
    BOOKS[bid] = {"id": bid, "series": SERIES[prefix], "label": lbl,
                  "title": b["title"], "authors": ", ".join(n.replace(" ", "\u00a0") for n in b["authors"].split(", ")), "desc": b["description_ru"],
                  "cover": src, "gallery": gal, "facts": facts, "contents": det.get("contents", []),
                  "notes": det.get("notes", []), "links": links_for(bid, b, det)}
    e = html.escape
    img = (f'<img src="{e(src)}" alt="Cover: {e(b["title"])}" loading="lazy">'
           if src else '<div class="nocover">cover not found</div>')
    tip = e(f'{lbl} — {b["title"]}')
    return f'''
    <a class="book" href="#{bid}" data-id="{bid}" title="{tip}" aria-label="{tip}">
      <div class="cover">{img}</div>
    </a>'''

ed = sorted(load("ed1_8.json") + load("ed9_16.json"), key=lambda b: b["band"])
wege = sorted(load("wege.json"), key=lambda b: b["band"])
extra = load("extra.json")

def section(sid, title, sub, books, prefix, label, more=()):
    cards = "".join(card(prefix, b, label) for b in books) + "".join(card(p, b, l) for p, b, l in more)
    return f'''
  <section id="{sid}">
    <header class="sec">
      <h2>{title}</h2>
      <p>{sub}</p>
    </header>
    <div class="grid">{cards}
    </div>
  </section>'''

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;600;700&family=Archivo+Narrow:wght@400;600;700&display=swap">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FSB Books · Franz Schneider Brakel</title>
<style>
  :root {{ --hover:#a87135; --ink:#1d1d1b; --mute:#77736d; --line:#d9d6d0; --bg:#f4f2ee; --card:#fff; }}
  * {{ box-sizing:border-box; }}
  html, body {{ overflow-x:clip; }}
  body {{ margin:0; background:var(--bg); color:var(--ink);
         font:16px/1.5 "Libre Franklin", "Helvetica Neue", Helvetica, Arial, sans-serif; }}
  .wrap {{ max-width:1760px; margin:0 auto; padding:16px 28px 0; }}
  .top h1 {{ font-size:44px; line-height:1.05; margin:0 0 14px; font-weight:600; letter-spacing:-.01em; }}
  .top {{ padding-bottom:26px; border-bottom:1px solid var(--line); }}
  .top + section {{ margin-top:36px; }}
  .top p {{ max-width:1150px; color:var(--mute); margin:0 0 10px; }}
  .logo {{ display:block; width:auto; max-width:100%; height:24px; color:var(--ink); margin-bottom:30px; }}
  .bar {{ position:sticky; top:0; z-index:10; background:var(--bg); transition:box-shadow .2s; }}
  .bar.stuck {{ box-shadow:0 2px 12px rgba(0,0,0,.08); }}
  .head {{ max-width:1760px; margin:0 auto; padding:24px 28px; display:flex; align-items:center; justify-content:space-between; gap:32px; flex-wrap:wrap; }}
  .head .logo {{ margin:0; }}
  nav {{ display:flex; gap:36px; flex-wrap:wrap; font-size:16px; font-weight:600; }}
  nav a {{ color:var(--ink); text-decoration:none; padding:6px 0; border-bottom:2px solid transparent; transition:border-color .15s; }}
  nav a {{ transition:color .15s, border-color .15s; }}
  nav a:hover {{ color:var(--hover); border-bottom-color:var(--hover); }}
  nav a sup {{ font-size:11px; font-weight:400; color:var(--mute); margin-left:3px; }}
  section {{ scroll-margin-top:110px; }}
  section {{ margin-top:72px; }}
  .sec {{ padding-top:24px; margin-bottom:28px;
 }}
  .sec h2, .dlg-text h2, nav {{ font-family:"Archivo Narrow", "Libre Franklin", sans-serif; }}
  .sec h2 {{ margin:0; font-size:40px; line-height:1.1; font-weight:700; letter-spacing:-.01em; }}
  .sec p {{ margin:8px 0 0; color:var(--mute); font-size:16px; max-width:1150px; }}
  .grid {{ display:grid; grid-template-columns:repeat(6, minmax(0,1fr)); gap:44px 32px; align-items:end; }}
  @media (max-width:1400px) {{ .grid {{ grid-template-columns:repeat(4, minmax(0,1fr)); }} }}
  @media (max-width:1000px) {{ .grid {{ grid-template-columns:repeat(3, minmax(0,1fr)); }} }}
  @media (max-width:760px) {{ .grid {{ grid-template-columns:repeat(2, minmax(0,1fr)); }} }}
  @media (max-width:480px) {{ .grid {{ grid-template-columns:1fr; }} }}
  .book {{ background:var(--card); display:flex; flex-direction:column; }}
  .cover {{ display:flex; align-items:flex-end; justify-content:center; height:100%;
           padding:0; }}
  .cover img {{ box-shadow:0 4px 14px rgba(0,0,0,.16); }}
  .nocover {{ color:var(--mute); font-size:13px; }}
  .meta {{ padding:16px 18px 18px; display:flex; flex-direction:column; flex:1; }}
  .band {{ font-size:12px; text-transform:uppercase; letter-spacing:.08em; color:var(--mute); }}
  .meta h3 {{ margin:6px 0 4px; font-size:18px; line-height:1.25; font-weight:600; }}
  .authors {{ font-size:13px; color:var(--mute); margin-bottom:10px; }}
  .meta p {{ margin:0 0 12px; font-size:14px; line-height:1.5; }}
  .isbn {{ margin-top:auto; font-size:12px; color:var(--mute); font-variant-numeric:tabular-nums; }}
  footer {{ margin-top:80px; height:80px; border-top:1px solid var(--line); color:var(--mute); font-size:13px;
           display:flex; align-items:center; justify-content:space-between; gap:24px; }}
  footer .src {{ text-align:right; }}
  footer a {{ color:inherit; transition:color .15s; }}
  footer a:hover {{ color:var(--hover); }}
  @media (max-width:700px) {{ .top h1 {{ font-size:32px; }} }}
{MODAL_CSS}
</style>
</head>
<body>
<header class="bar">
    <div class="head">
      {LOGO}
      <nav aria-label="Series">
        <a href="#edition">FSB Edition<sup>{len(ed) + len(extra)}</sup></a>
        <a href="#wege">Wege zur Architektur<sup>{len(wege)}</sup></a>
      </nav>
    </div>
</header>
<div class="wrap">
  <div class="top">
    <p>Between 1987 and 2018 FSB, the door-handle maker from Brakel in Westphalia, published two series of books. It began in 1986, when Otl Aicher, asked to design a new catalogue, told managing director Jürgen W. Braun to first work out what the company stood for. The answer became “Greifen und Griffe” and the sixteen volumes of the FSB Edition. From 2004 the series Wege zur Architektur carried on with one architecture lecture a year.</p>
  </div>
  {section("edition", "FSB Edition", "1987–2000. Sixteen volumes on the hand, gripping and the door handle, and on design more widely. Published by Verlag der Buchhandlung Walther König, Cologne, and designed by Sepp Landsbek in Otl Aicher’s system. An anthology of the series followed in 2006.", ed, "ed", "Vol.", [("ex", b, "Anthology") for b in extra])}
  {section("wege", "Wege zur Architektur", "2004–2018. Each year an architect gave the “Speech on Architecture” at the Wege durch das Land festival in East Westphalia-Lippe, and FSB printed it as a book. Private printings without ISBN.", wege, "wa", "Vol.") if wege else ""}
  <footer>
    <div class="copy">© {COPYRIGHT}</div>
    <div class="src">Sources: <a href="https://de.wikipedia.org/wiki/FSB_(Hersteller)">de.wikipedia — FSB (Hersteller)</a>,
    <a href="https://www.fsb.de">fsb.de</a>, <a href="https://books.design/us/serie/fsb-franz-schneider-brakel/">books.design</a>,
    ZVAB/AbeBooks listings. Covers are photos and scans of copies.</div>
  </footer>
</div>
<script type="application/json" id="books-data">{json.dumps(BOOKS, ensure_ascii=False).replace("</", "<\\/")}</script>
{MODAL_JS}
</body>
</html>
'''
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)
print("ok", len(ed), len(wege), len(extra))
