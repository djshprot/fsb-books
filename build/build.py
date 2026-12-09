"""Build output/fsb-books/index.html from the JSON data files in this folder."""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]  # path to output/fsb-books
COVERS = os.path.join(OUT, "covers")

def load(name):
    p = os.path.join(HERE, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []

def cover_src(prefix, book):
    local = f"{prefix}{book['band']:02d}.jpg"
    if os.path.exists(os.path.join(COVERS, local)):
        return "covers/" + local
    return book.get("cover_url") or ""

sys.path.insert(0, HERE)
from modal_parts import MODAL_CSS, MODAL_JS
COPYRIGHT = "2026 Pavel Paulau"
EN = json.load(open(os.path.join(HERE, "en.json"), encoding="utf-8"))
LOGO = re.sub(r'width="[^"]*" height="[^"]*" ', 'class="logo" role="img" aria-label="FSB Books" ', open(os.path.join(OUT, "fsb-books-logo.svg"), encoding="utf-8").read(), count=1)

DETAILS = json.load(open(os.path.join(HERE, "details.json"), encoding="utf-8"))
GALLERY = os.path.join(OUT, "gallery")
BOOKS = {}
SERIES = {"ed": "FSB Edition", "wa": "Wege zur Architektur", "ex": "Other publications"}

def links_for(bid, b, det):
    from urllib.parse import quote_plus
    out = []
    isbn = (b.get("isbn") or "").replace("-", "")
    if det.get("dnb"):
        out.append(["German National Library (DNB)", f"https://d-nb.info/{det['dnb']}"])
    elif isbn:
        out.append(["German National Library (DNB)", f"https://portal.dnb.de/opac.htm?method=simpleSearch&query={isbn}"])
    if isbn:
        out.append(["Find a copy on ZVAB", f"https://www.zvab.com/servlet/SearchResults?isbn={isbn}"])
    else:
        out.append(["Find a copy on ZVAB", "https://www.zvab.com/servlet/SearchResults?tn=" + quote_plus(b["title"].split(" · ")[0]) + "&an=" + quote_plus(b["authors"].split(",")[0].split("—")[0].strip())])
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
        gal.append(f"gallery/{bid}-{n}.jpg"); n += 1
    facts = dict(det.get("facts", {}))
    if b.get("isbn"):
        facts["ISBN"] = b["isbn"]
    elif prefix == "wa":
        facts["ISBN"] = "none (private printing)"
    BOOKS[bid] = {"id": bid, "series": SERIES[prefix], "label": f"{label} {b['band']} · {b['year']}",
                  "title": b["title"], "authors": b["authors"], "desc": b["description_ru"],
                  "cover": src, "gallery": gal, "facts": facts, "contents": det.get("contents", []),
                  "notes": det.get("notes", []), "links": links_for(bid, b, det)}
    e = html.escape
    img = (f'<img src="{e(src)}" alt="Cover: {e(b["title"])}" loading="lazy">'
           if src else '<div class="nocover">cover not found</div>')
    isbn = f'<span>ISBN {e(b["isbn"])}</span>' if b.get("isbn") else ""
    more = f'<span class="more">{len(gal)} photos →</span>' if gal else '<span class="more">Details →</span>'
    return f'''
    <a class="book" href="#{bid}" data-id="{bid}">
      <div class="cover">{img}</div>
      <div class="meta">
        <div class="band">{label} {b["band"]} · {b["year"]}</div>
        <h3>{e(b["title"])}</h3>
        <div class="authors">{e(b["authors"])}</div>
        <p>{e(b["description_ru"])}</p>
        <div class="isbn">{isbn}{more}</div>
      </div>
    </a>'''

ed = sorted(load("ed1_8.json") + load("ed9_16.json"), key=lambda b: b["band"])
wege = sorted(load("wege.json"), key=lambda b: b["band"])
extra = load("extra.json")

def section(sid, title, sub, books, prefix, label):
    cards = "".join(card(prefix, b, label) for b in books)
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
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FSB Books · Franz Schneider Brakel</title>
<style>
  :root {{ --ink:#1d1d1b; --mute:#77736d; --line:#d9d6d0; --bg:#f4f2ee; --card:#fff; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink);
         font:16px/1.5 "Helvetica Neue", Helvetica, Arial, sans-serif; }}
  .wrap {{ max-width:1760px; margin:0 auto; padding:56px 28px 0; }}
  .top h1 {{ font-size:44px; line-height:1.05; margin:0 0 14px; font-weight:600; letter-spacing:-.01em; }}
  .top p {{ max-width:1150px; color:var(--mute); margin:0 0 10px; }}
  .logo {{ display:block; width:300px; max-width:100%; height:auto; color:var(--ink); margin-bottom:30px; }}
  .head {{ display:flex; align-items:center; justify-content:space-between; gap:32px; flex-wrap:wrap; margin-bottom:30px; }}
  .head .logo {{ margin:0; }}
  nav {{ display:flex; gap:36px; flex-wrap:wrap; font-size:15px; font-weight:600; }}
  nav a {{ color:var(--ink); text-decoration:none; padding:6px 0; border-bottom:2px solid transparent; transition:border-color .15s; }}
  nav a:hover {{ border-bottom-color:var(--ink); }}
  nav a sup {{ font-size:11px; font-weight:400; color:var(--mute); margin-left:3px; }}
  section {{ scroll-margin-top:24px; }}
  section {{ margin-top:72px; }}
  .sec {{ border-top:2px solid var(--ink); padding-top:14px; margin-bottom:28px;
 }}
  .sec h2 {{ margin:0; font-size:26px; font-weight:600; }}
  .sec p {{ margin:8px 0 0; color:var(--mute); font-size:15px; max-width:1150px; }}
  .grid {{ display:grid; grid-template-columns:repeat(6, minmax(0,1fr)); gap:28px 20px; }}
  @media (max-width:1400px) {{ .grid {{ grid-template-columns:repeat(4, minmax(0,1fr)); }} }}
  @media (max-width:1000px) {{ .grid {{ grid-template-columns:repeat(3, minmax(0,1fr)); }} }}
  @media (max-width:760px) {{ .grid {{ grid-template-columns:repeat(2, minmax(0,1fr)); }} }}
  @media (max-width:480px) {{ .grid {{ grid-template-columns:1fr; }} }}
  .book {{ background:var(--card); display:flex; flex-direction:column; }}
  .cover {{ aspect-ratio:7/10; background:#e8e5df; display:flex; align-items:center; justify-content:center;
           padding:16px; }}
  .cover img {{ max-width:100%; max-height:100%; object-fit:contain; box-shadow:0 6px 18px rgba(0,0,0,.18); }}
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
  footer a {{ color:inherit; }}
  @media (max-width:700px) {{ .top h1 {{ font-size:32px; }} }}
{MODAL_CSS}
</style>
</head>
<body>
<div class="wrap">
  <div class="top">
    <div class="head">
      {LOGO}
      <nav aria-label="Series">
        <a href="#edition">FSB Edition<sup>{len(ed)}</sup></a>
        <a href="#wege">Wege zur Architektur<sup>{len(wege)}</sup></a>
        {f'<a href="#extra">Other<sup>{len(extra)}</sup></a>' if extra else ''}
      </nav>
    </div>
    <p>The publishing programme of FSB, the door-handle maker from Brakel in Westphalia. In 1986, asked to design a new catalogue, Otl Aicher told managing director Jürgen W. Braun to first work out what the company stood for. The result was “Greifen und Griffe”, the first book of the FSB Edition. From 2004 the architecture series Wege zur Architektur carried the tradition on.</p>
  </div>
  {section("edition", "FSB Edition", "1987–2000. Sixteen volumes on the hand, gripping, the door handle and design. Published by Verlag der Buchhandlung Walther König, Cologne; designed in the system of Otl Aicher and Sepp Landsbek.", ed, "ed", "Vol.")}
  {section("wege", "Wege zur Architektur", "2004–2018. The annual “Speech on Architecture” at the “Wege durch das Land” festival in East Westphalia-Lippe, each published by FSB as a book. Private printings, no ISBN.", wege, "wa", "Vol.") if wege else ""}
  {section("extra", "Other publications", "Books outside the numbered series.", extra, "ex", "No.") if extra else ""}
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
