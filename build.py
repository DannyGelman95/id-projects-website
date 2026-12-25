"""Builds the I&D Projects website: python3 build.py
The wording is in content.py. Output goes to public/ (or to the folder given as the first argument,
as a preview whose links also work without a web server)."""
import hashlib, json, re, shutil, sys
from html import escape
from pathlib import Path
from urllib.parse import quote
import content as C

SITE = "https://id-projects.com"
ROOT = Path(__file__).parent
PREVIEW = len(sys.argv) > 1
OUT = Path(sys.argv[1]) if PREVIEW else ROOT / "public"
if PREVIEW:
    shutil.copytree(ROOT / "public", OUT, dirs_exist_ok=True)
LOGO = '<span class="logo"><img src="#/logo.svg" alt="I&amp;D" width="52" height="52">Projects</span>'
HIDE = 'aria-hidden="true"'
version = lambda f: "" if PREVIEW else "?v=" + hashlib.md5((ROOT / "public" / f).read_bytes()).hexdigest()[:8]


def tr(x, i):
    """Picks one language out of every "Hebrew || English" string."""
    if isinstance(x, str):
        return x.split("||")[i] if "||" in x else x
    if isinstance(x, dict):
        return {k: tr(v, i) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [tr(v, i) for v in x]
    return x


e = escape
lis = lambda items: "".join(f"<li>{e(x)}</li>" for x in items)


def pictures(t):
    a, d, s, c, p = t["app"], t["doc"], t["slide"], t["compare"], t["plan"]
    menu = "".join(f'<span{" class=on" if i == 0 else ""}>{e(m)}</span>' for i, m in enumerate(a["menu"]))
    rows = "".join(f'<div class="rw"><span>{e(x)}</span><span>{e(y)}</span><span class="tag{" h" if hot else ""}">{e(z)}</span></div>' for x, y, z, hot in a["rows"])
    app = f'<div class="pc app" {HIDE}><div class="side"><b>{e(a["name"])}</b>{menu}</div><div class="main"><div class="hd"><b>{e(a["title"])}</b><span>{e(a["new"])}</span></div><div>{rows}</div></div></div>'
    doc = f'<div class="pc doc" {HIDE}><b>{e(d["title"])}</b><p class="sm">{e(d["sub"])}</p><ol>' + "".join(f"<li><i>{n}</i><span>{e(x)}</span></li>" for n, x in enumerate(d["steps"], 1)) + f'</ol><p class="nt">{e(d["note"])}</p></div>'
    slide = f'<div class="pc sld" {HIDE}><b>{e(s[0])}</b><p>{e(s[1])}</p><div class="pg">{"<i></i>" * 5}</div></div>'
    y = lambda on: ' class="y"' if on else ""
    comp = f'<div class="pc cmp" {HIDE}><b>{e(c["title"])}</b><div><span></span><span>{e(c["cols"][0])}</span><span>{e(c["cols"][1])}</span></div>' + "".join(f'<div><span>{e(q)}</span><span{y(w == 1)}>{e(l)}</span><span{y(w == 2)}>{e(r)}</span></div>' for q, l, r, w in c["rows"]) + "</div>"
    bars = [("28%", "0%"), ("44%", "22%"), ("34%", "48%"), ("20%", "80%")]
    plan = f'<div class="pc gan" {HIDE}><b>{e(p[0])}</b>' + "".join(f'<div{" class=h" if i == 3 else ""}><span>{e(n)}</span><u style="--n:{w};--s:{o}"></u></div>' for i, (n, (w, o)) in enumerate(zip(p[1], bars))) + "</div>"
    return [app, doc, slide, comp, plan]


class Site:
    def __init__(self, i):
        self.i, self.lang, self.dir, self.base = i, ["he", "en"][i], ["rtl", "ltr"][i], ["", "en/"][i]
        for name in "NAV UI HOME STEPS SERVICES SERVICES_PAGE PROJECTS_PAGE NOTE PROJECTS CLIENTS_PAGE CLIENTS ABOUT PEOPLE CAREERS FIELDS CONTACT PICS DEMOS".split():
            setattr(self, name, tr(getattr(C, name), i))
        self.pics = pictures(self.PICS)
        self.pic = dict(zip([p["slug"] for p in self.PROJECTS], self.pics))

    # Links in templates: @/page/ is a page in this language, #/file is a shared file
    def write(self, path, title, desc, body, here=None):
        full = self.base + path
        up = "../" * full.count("/")
        other = ["en/", ""][self.i] + path
        tail = "index.html" if PREVIEW else ""
        u = self.UI
        nav = "".join(f'<a href="@/{p}"{chr(32) + "aria-current=" + (chr(34) + "page" + chr(34) if p == path else chr(34) + "true" + chr(34)) if path.startswith(p) else ""}>{e(n)}</a>' for p, n in self.NAV)
        contact_here = ' aria-current="page"' if path == "contact/" else ""
        mails = "".join(self.mail(k, plain=True) for k, *_ in self.PEOPLE)
        h = f'''<!DOCTYPE html>
<html lang="{self.lang}" dir="{self.dir}">
<head>
<meta charset="utf-8">
<title>{e(title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{SITE}/{full}">
<link rel="alternate" hreflang="he" href="{SITE}/{path}">
<link rel="alternate" hreflang="en" href="{SITE}/en/{path}">
<link rel="alternate" hreflang="x-default" href="{SITE}/{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="I&amp;D Projects">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}/{full}">
<meta property="og:image" content="{SITE}/share-{self.lang}.png{version(f"share-{self.lang}.png")}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="#/favicon.svg{version("favicon.svg")}" type="image/svg+xml">
<link rel="apple-touch-icon" href="#/apple-touch-icon.png{version("apple-touch-icon.png")}">
<link rel="stylesheet" href="#/style.css{version("style.css")}">
<script defer src="#/site.js{version("site.js")}"></script>
</head>
<body>
<a class="skip" href="#main">{u["skip"]}</a>
<header><div class="w"><a class="home" href="@/">{LOGO}</a>
  <nav class="wide">{nav}</nav>
  <a class="lang" href="{up}{other}{tail}" lang="{["en", "he"][self.i]}" hreflang="{["en", "he"][self.i]}">{["English", "עברית"][self.i]}</a>
  <a class="btn" href="@/contact/"{contact_here}>{u["contact"]}</a>
  <details class="menu"><summary>{u["menu"]}</summary><nav>{nav}<a href="@/contact/"{contact_here}>{u["contact"]}</a></nav></details>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="w"><div>{LOGO}<p>{e(self.HOME["sub"])}</p></div><nav>{nav}<a href="@/contact/">{u["contact"]}</a></nav><div class="fm">{mails}</div><p class="c">© 2026 I&amp;D Projects</p></div></footer>
</body>
</html>
'''
        h = re.sub(r'"@/([^"#]*)', lambda m: '"' + ((up + self.base + m[1] + tail) or "./"), h).replace('"#/', '"' + up)
        f = OUT / full / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(h, encoding="utf-8")
        PAGES.append(full)

    def mailto(self, subject):
        to = ",".join(v for v in C.EMAILS.values() if v)
        return f"mailto:{to}?subject={quote(subject)}"

    def mail(self, who, plain=False):
        a = C.EMAILS[who]
        if not a:
            return "" if plain else f'<span class="soon">{self.UI["soon"]}</span>'
        link = f'<a class="ltr" href="mailto:{a}">{a}</a>'
        return link if plain else link + f'<button type="button" class="copy" data-copy="{a}" data-done="{self.UI["copied"]}">{self.UI["copy"]}</button>'

    def head(self, h1, sub, extra=""):
        return f'<section class="ph"><div class="w">{extra}<h1>{e(h1)}</h1><p class="s">{e(sub)}</p></div></section>\n'

    def end(self):
        u = self.UI
        return f'<section class="end"><div class="w"><div class="pan"><div><h2>{e(u["ch"])}</h2><p>{e(u["cp"])}</p></div><a class="btn" href="@/contact/">{u["cta"]}</a></div></div></section>'

    def steps(self):
        return '<ol class="st">' + "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in self.STEPS) + "</ol>"

    def demo(self, p):
        data = json.dumps(self.DEMOS[p["demo"]], ensure_ascii=False).replace("<", "\\u003c")
        return f'<div class="demo" data-demo="{p["demo"]}"><div class="stage">{self.pic[p["slug"]]}</div><script type="application/json">{data}</script></div><p class="fine">{e(self.UI["sample"])}</p>'

    def cards(self, projects):
        return '<ul class="cards">' + "".join(f'<li class="c-{p["demo"]}"><a href="@/projects/{p["slug"]}/"><div class="fr">{self.pic[p["slug"]]}</div><h3>{e(p["name"])}</h3><p>{e(p["line"])}</p></a></li>' for p in projects) + "</ul>"

    def toc(self, items):
        return f'<nav class="toc" aria-label="{self.UI["contents"]}">' + "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in items) + "</nav>"

    def build(self):
        u, H, P = self.UI, self.HOME, self.PROJECTS
        suffix = " | I&D Projects"
        app, doc, slide, comp, plan = self.pics
        rows = "".join(f'<li><a href="@/services/#{i}"><h3>{e(n)}</h3><p>{e(d)}</p></a></li>' for i, n, d, *_ in self.SERVICES)
        kinds = lis(c[0] for c in self.CLIENTS)
        self.write("", H["title"], H["desc"], f'''<section class="hero"><div class="w">
  <div><h1>{e(H["h1"])}</h1><p class="s">{e(H["sub"])}</p><p class="two"><a class="btn" href="@/contact/">{u["cta"]}</a><a class="more" href="@/projects/">{H["see"]}</a></p></div>
  <div class="pile">{app}{plan}{doc}</div>
</div></section>
<section class="sec"><div class="w"><h2>{H["sh"]}</h2><ul class="big">{rows}</ul></div></section>
<section class="sec dark"><div class="w"><div class="intro"><h2>{e(H["dh"])}</h2><p>{e(H["dp"])}</p></div>{self.demo(P[0])}</div></section>
<section class="sec"><div class="w"><div class="hr"><h2>{H["ph"]}</h2><a class="more" href="@/projects/">{u["all_projects"]}</a></div>{self.cards(P[1:])}</div></section>
<section class="w"><div class="how"><h2>{H["hh"]}</h2>{self.steps()}</div></section>
<section class="sec"><div class="w kinds"><h2>{H["kh"]}</h2><div><ul>{kinds}</ul><a class="more" href="@/clients/">{H["klink"]}</a></div></div></section>
{self.end()}''')

        S = self.SERVICES_PAGE
        items = "".join(f'<section id="{i}"><h2>{e(n)}</h2><div class="sv"><div><p class="ld">{e(d)}</p><h3>{S["get"]}</h3><ul class="tk">{lis(g)}</ul><a class="more" href="@/projects/{ex}/">{u["see"]}</a></div>{self.pic[ex]}</div></section>' for i, n, d, g, ex in self.SERVICES)
        self.write("services/", self.NAV[0][1] + suffix, S["desc"], self.head(S["h1"], S["sub"]) + f'<div class="body"><div class="w lay">{self.toc([s[:2] for s in self.SERVICES])}<div>{items}</div></div></div>' + self.end())

        X = self.PROJECTS_PAGE
        self.write("projects/", X["h1"] + suffix, X["desc"], self.head(X["h1"], X["sub"]) + f'<div class="w">{self.cards(P)}</div>' + self.end())
        for n, p in enumerate(P):
            nx = P[(n + 1) % len(P)]
            names = [["הצורך", "The need"][self.i], ["מה עושים", "What we do"][self.i], self.SERVICES_PAGE["get"]]
            self.write(f'projects/{p["slug"]}/', p["name"] + suffix, p["line"], f'''<section class="ph pj"><div class="w"><a class="more" href="@/projects/">{X["h1"]}</a><h1>{e(p["name"])}</h1><p class="s">{e(p["line"])}</p></div></section>
<section class="dark dm"><div class="w"><p class="lead">{e(p["how"])}</p>{self.demo(p)}</div></section>
<div class="w cs"><section><h2>{names[0]}</h2><p class="ld">{e(p["need"])}</p></section>
<section><h2>{names[1]}</h2><ol class="nl">{lis(p["do"])}</ol></section>
<section><h2>{names[2]}</h2><ul class="tk">{lis(p["get"])}</ul><p class="note">{e(self.NOTE)}</p></section></div>
<section class="w nx"><a href="@/projects/{nx["slug"]}/"><span>{u["next"]}</span><b>{e(nx["name"])}</b></a></section>
{self.end()}''')

        K = self.CLIENTS_PAGE
        krows = "".join(f'<li><h2>{e(a)}</h2><div><h3>{K["lack"]}</h3><p>{e(b)}</p></div><div><h3>{K["do"]}</h3><p>{e(c)}</p></div></li>' for a, b, c in self.CLIENTS)
        self.write("clients/", self.NAV[2][1] + suffix, K["desc"], self.head(K["h1"], K["sub"]) + f'<div class="w"><ul class="kr">{krows}</ul><section class="not"><h2>{K["nh"]}</h2><p>{e(K["np"])}</p></section></div>' + self.end())

        A = self.ABOUT
        people = "".join(f'<li><span class="nm">{e(n)}</span><b>{e(r)}</b><span>{e(d)}</span>{self.mail(k, plain=True)}</li>' for k, n, r, d in self.PEOPLE)
        self.write("about/", A["title"] + suffix, A["desc"], self.head(A["h1"], A["sub"]) + f'''<section class="ppl"><div class="w"><h2>{A["ph"]}</h2><ul>{people}</ul></div></section>
<section class="sec"><div class="w why"><h2>{A["wh"]}</h2><div>{"".join(f"<p>{e(x)}</p>" for x in A["wp"])}</div></div></section>
<section class="w"><div class="how"><h2>{A["hh"]}</h2>{self.steps()}</div></section>
{self.end()}''')

        R = self.CAREERS
        fields = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in self.FIELDS)
        self.write("careers/", R["title"] + suffix, R["desc"], self.head(R["h1"], R["sub"]) + f'''<div class="w car"><section><h2>{R["fh"]}</h2><ul class="fl">{fields}</ul></section>
<section class="send"><h2>{R["sh"]}</h2><ul class="tk">{lis(R["send"])}</ul><a class="btn" href="{e(self.mailto(R["subject"]))}">{R["cta"]}</a>{"".join(self.mail(k, plain=True) for k, *_ in self.PEOPLE)}</section></div>''')

        Q = self.CONTACT
        topics = "".join(f'<label><input type="radio" name="topic" value="{e(n)}"{" checked" if j == 0 else ""}><span>{e(n)}</span></label>' for j, n in enumerate([s[1] for s in self.SERVICES] + [Q["other"]]))
        direct = "".join(f'<li><span class="nm">{e(n)}</span><span>{e(r)}</span>{self.mail(k)}</li>' for k, n, r, _ in self.PEOPLE)
        self.write("contact/", Q["title"] + suffix, Q["desc"], self.head(u["ch"], u["cp"]) + f'''<div class="w con"><form class="ask" data-to="{",".join(v for v in C.EMAILS.values() if v)}" data-subject="{Q["subject"]}"><h2>{Q["fh"]}</h2>
<fieldset><legend>{Q["topic"]}</legend><div class="chips">{topics}</div></fieldset>
<label class="ta"><span>{Q["msg"]}</span><textarea name="msg" rows="5" placeholder="{e(Q["ph"])}"></textarea></label>
<button class="btn">{Q["go"]}</button><p class="fine">{e(Q["hint"])}</p></form>
<section><h2>{Q["dh"]}</h2><ul class="dir">{direct}</ul></section></div>''')


PAGES = []
for i in (0, 1):
    Site(i).build()

if not PREVIEW:
    (OUT / "404.html").write_text(f'''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><title>הדף לא נמצא | I&amp;D Projects</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="/style.css{version("style.css")}"></head>
<body><main class="missing"><div class="w"><h1>הדף לא נמצא</h1><p lang="en" dir="ltr">This page does not exist.</p>
<p class="two"><a class="btn" href="/">לדף הבית</a><a class="btn" href="/en/" lang="en">Home page</a></p></div></main></body></html>
''', encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}/{p}</loc></url>" for p in PAGES) + "</urlset>\n")
print(len(PAGES), "pages")
