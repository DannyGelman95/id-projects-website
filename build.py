"""Builds the I&D Projects website: python3 build.py
All wording lives in TEXT below, once per language. Output goes to public/."""
from pathlib import Path
from html import escape as e

EMAIL = "info@id-projects.com"
SITE = "https://id-projects.com"
OUT = Path(__file__).parent / "public"

TEXT = {
 "he": dict(
  dir="rtl", path="", other="en/index.html", other_name="English", other_lang="en",
  title="I&D Projects | אפליקציות בהתאמה אישית, כתיבה טכנית, הדרכה, ייעוץ וניהול פרויקטים",
  desc="I&D Projects מגדירה, בונה, מתעדת ומטמיעה מערכות לחברות: אפליקציות בהתאמה אישית, כתיבה טכנית, הדרכה, ייעוץ וניהול פרויקטים.",
  skip="דילוג לתוכן", nav=[("services","שירותים"),("how","איך עובדים"),("about","מי אנחנו")], cta="כתבו לנו", contact="יצירת קשר",
  h1="מבינים, בונים, מסבירים",
  sub="אפליקציות בהתאמה אישית, כתיבה טכנית, הדרכה, ייעוץ וניהול פרויקטים, מצוות אחד.",
  apps=("אפליקציות בהתאמה אישית","כשאין מוצר מדף שמתאים לדרך שבה אתם עובדים, אנחנו מגדירים איתכם את הדרישות ובונים אפליקציה סביב התהליך שלכם."),
  services=[("כתיבה טכנית","מדריכים, הוראות עבודה, נהלים ומסמכי אפיון, בשפה ברורה ובמבנה שקל למצוא בו תשובה."),
            ("הדרכה","הדרכות לעובדים וחומרי לימוד, מותאמים למערכת שלכם ולאנשים שמשתמשים בה."),
            ("ייעוץ","עזרה בבחירת כלים, בסידור תהליכי עבודה ובהחלטה מה לבנות ומה לקנות."),
            ("ניהול פרויקטים","תוכנית, לוח זמנים ואחריות ברורה, עם תמונת מצב אחת שכולם רואים.")],
  sh="השירותים", hh="איך עובדים", contents="תוכן הדף",
  steps=[("מגדירים","מבינים מה צריך וכותבים דרישות ברורות."),("בונים","מפתחים בשלבים ומראים לכם תוך כדי."),
         ("מתעדים","כותבים מדריכים שאנשים באמת קוראים."),("מדריכים","מלמדים את הצוות עד שהוא מסתדר לבד.")],
  ah="מי אנחנו",
  ap="אתם עובדים ישירות עם שני האנשים שהקימו את החברה, מהשיחה הראשונה ועד הסוף.",
  people=[("ינון קנר",'מנכ"ל ומייסד שותף'),("דני גלמן",'משנה למנכ"ל ומייסד שותף')],
  ch="ספרו לנו מה אתם צריכים",
  cp="כמה שורות מספיקות: מה המערכת או התהליך, מה לא עובד היום ומתי צריך את זה.",
  # Sample screens and documents shown as pictures
  app=dict(name="קריאות שירות", menu=["קריאות","לקוחות","ציוד","דוחות"], title="קריאות פתוחות", new="קריאה חדשה",
    rows=[("החלפת מסנן במשאבה","אתר צפון","בטיפול",0),("בדיקה תקופתית","מחסן ראשי","מתוכנן",0),("תקלה בלוח חשמל","קו 2","דחוף",1),("כיול חיישן","מעבדה","בטיפול",0)]),
  doc=dict(title="החלפת מסנן במשאבה", sub="הוראת עבודה, 3 שלבים", note="שימו לב: אין לפתוח את המכסה תחת לחץ.",
    steps=["סגרו את ברז הכניסה וודאו שהלחץ ירד לאפס.","פתחו את המכסה והוציאו את המסנן הישן.","הכניסו מסנן חדש, כשהחץ בכיוון הזרימה."]),
  slide=("איך פותחים קריאת שירות","תרגול: פתחו קריאה על תקלה בקו 2 ושייכו אותה לטכנאי."),
  compare=dict(title="לקנות או לבנות?", cols=("מוצר מדף","פיתוח"),
    rows=[("התאמה לתהליך","חלקית","מלאה",2),("זמן עד שימוש","קצר","בינוני",1),("שינויים בהמשך","מוגבל","חופשי",2)]),
  plan=("תוכנית הפרויקט",["דרישות","פיתוח","תיעוד","הדרכה"])),
 "en": dict(
  dir="ltr", path="en/", other="../index.html", other_name="עברית", other_lang="he",
  title="I&D Projects | Custom applications, technical writing, training, consulting and project management",
  desc="I&D Projects defines, builds, documents and rolls out systems for companies: custom applications, technical writing, training, consulting and project management.",
  skip="Skip to content", nav=[("services","Services"),("how","How we work"),("about","About")], cta="Write to us", contact="Contact",
  h1="We understand it, build it and explain it",
  sub="Custom applications, technical writing, training, consulting and project management, from one team.",
  apps=("Custom applications","When no off-the-shelf product fits the way you work, we define the requirements with you and build an application around your process."),
  services=[("Technical writing","Guides, work instructions, procedures and specifications, in plain language and organised so answers are easy to find."),
            ("Training","Staff training and learning materials, made for your system and the people who use it."),
            ("Consulting","Help choosing tools, sorting out work processes and deciding what to build and what to buy."),
            ("Project management","A plan, a schedule and clear ownership, with one status picture that everyone can see.")],
  sh="Services", hh="How we work", contents="On this page",
  steps=[("Define","We learn what you need and write clear requirements."),("Build","We develop in stages and show you as we go."),
         ("Document","We write guides that people actually read."),("Train","We teach your team until they manage on their own.")],
  ah="About us",
  ap="You work directly with the two people who founded the company, from the first conversation to the end.",
  people=[("Inon Kanner","CEO and co-founder"),("Danny Gelman","Deputy CEO and co-founder")],
  ch="Tell us what you need",
  cp="A few lines are enough: what the system or process is, what isn't working today and when you need it.",
  app=dict(name="Service desk", menu=["Requests","Customers","Equipment","Reports"], title="Open requests", new="New request",
    rows=[("Replace pump filter","North site","In progress",0),("Periodic inspection","Main warehouse","Planned",0),("Electrical panel fault","Line 2","Urgent",1),("Calibrate sensor","Laboratory","In progress",0)]),
  doc=dict(title="Replacing the pump filter", sub="Work instruction, 3 steps", note="Caution: never open the cover under pressure.",
    steps=["Close the inlet valve and check that the pressure drops to zero.","Open the cover and take out the old filter.","Insert a new filter with the arrow in the flow direction."]),
  slide=("How to open a service request","Exercise: open a request for a fault on line 2 and assign it to a technician."),
  compare=dict(title="Buy or build?", cols=("Off the shelf","Custom"),
    rows=[("Fits your process","Partly","Fully",2),("Time until in use","Short","Medium",1),("Later changes","Limited","Open",2)]),
  plan=("Project plan",["Define","Build","Document","Train"])),
}

LOGO = '<span class="logo">I<i>&amp;</i>D Projects</span>'
HIDE = 'aria-hidden="true"'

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
    return app, doc, slide, comp, plan

def page(lang, t):
    up = "../" if t["path"] else ""
    app, doc, slide, comp, plan = pictures(t)
    services = "\n".join(f'    <li><div class="tx"><h3>{e(a)}</h3><p>{e(b)}</p></div>{pic}</li>' for (a, b), pic in zip([t["apps"]] + t["services"], [app, doc, slide, comp, plan]))
    contents = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in t["nav"] + [("contact", t["contact"])])
    steps = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in t["steps"])
    people = "".join(f'<li><span class="nm">{e(a)}</span><span>{e(b)}</span></li>' for a, b in t["people"])
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<title>{e(t["title"])}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(t["desc"])}">
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{SITE}/{t["path"]}">
<link rel="alternate" hreflang="he" href="{SITE}/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="I&amp;D Projects">
<meta property="og:title" content="{e(t["h1"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{SITE}/{t["path"]}">
<meta property="og:image" content="{SITE}/share-{lang}.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<header><div class="w">{LOGO}
  <nav>{"".join(f'<a href="#{i}">{e(n)}</a>' for i, n in t["nav"])}</nav>
  <a class="lang" href="{t["other"]}" lang="{t["other_lang"]}" hreflang="{t["other_lang"]}">{t["other_name"]}</a>
  <a class="btn" href="#contact">{t["cta"]}</a>
</div></header>
<main id="main">
<section class="hero"><div class="w">
  <div><h1>{e(t["h1"])}</h1><p class="s">{e(t["sub"])}</p><a class="btn" href="#contact">{t["cta"]}</a></div>
  <div class="pile">{app}{plan}{doc}</div>
</div></section>
<div class="body"><div class="w lay">
<nav class="toc" aria-label="{t["contents"]}">{contents}</nav>
<div>
<section id="services"><h2>{e(t["sh"])}</h2>
  <ul class="man">
{services}
  </ul>
</section>
<section id="how"><h2>{e(t["hh"])}</h2><ol class="st">{steps}</ol></section>
<section id="about" class="ab"><h2>{e(t["ah"])}</h2><p>{e(t["ap"])}</p><ul>{people}</ul></section>
<section id="contact" class="no"><h2>{e(t["ch"])}</h2><p>{e(t["cp"])}</p><a class="btn ltr" href="mailto:{EMAIL}">{EMAIL}</a></section>
</div></div></div>
</main>
<footer><div class="w">{LOGO}<span>© 2026 I&amp;D Projects</span></div></footer>
<script src="{up}contents.js"></script>
</body>
</html>
'''

for lang, t in TEXT.items():
    (OUT / t["path"]).mkdir(parents=True, exist_ok=True)
    (OUT / t["path"] / "index.html").write_text(page(lang, t), encoding="utf-8")

(OUT / "404.html").write_text('''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><title>הדף לא נמצא | I&amp;D Projects</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="/style.css"></head>
<body><main class="missing w"><h1>הדף לא נמצא</h1><p lang="en" dir="ltr">This page does not exist.</p>
<a class="btn" href="/">לדף הבית</a></main></body></html>
''', encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}/</loc></url><url><loc>{SITE}/en/</loc></url></urlset>\n')
