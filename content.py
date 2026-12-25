"""All the wording of the site. Every string is "Hebrew || English"."""

# Shown on the site and used by every "write to us" button.
EMAILS = {"inon": "inon.kanner@id-projects.com", "danny": "danny.gelman@id-projects.com"}

NAV = [("services/", "שירותים||Services"), ("projects/", "פרויקטים לדוגמה||Example projects"), ("clients/", "לקוחות||Clients"),
       ("about/", "אודות||About"), ("careers/", "דרושים||Careers")]

UI = dict(
  skip="דילוג לתוכן||Skip to content", menu="תפריט||Menu", contact="יצירת קשר||Contact", cta="כתבו לנו||Write to us",
  contents="תוכן הדף||On this page", all_projects="לכל הפרויקטים לדוגמה||See all example projects", see="לדוגמה שאפשר להפעיל||Try the example",
  sample="הנתונים כאן הם לדוגמה, ושום דבר לא נשמר.||The data here is made up, and nothing is saved.",
  example="פרויקט לדוגמה||Example project", next="הדוגמה הבאה||Next example",
  ch="ספרו לנו מה אתם צריכים||Tell us what you need",
  cp="כמה שורות מספיקות: מה המערכת או התהליך, מה לא עובד היום ומתי צריך את זה.||A few lines are enough: what the system or process is, what isn't working today and when you need it.",
  soon="הכתובת תופיע כאן||Address to be added", copy="העתקת הכתובת||Copy address", copied="הועתק||Copied",
)

HOME = dict(
  title="I&D Projects | אפליקציות בהתאמה אישית, כתיבה טכנית, הדרכה, ייעוץ וניהול פרויקטים||I&D Projects | Custom applications, technical writing, training, consulting and project management",
  desc="I&D Projects מגדירה, בונה, מתעדת ומטמיעה מערכות לחברות: אפליקציות בהתאמה אישית, כתיבה טכנית, הדרכה, ייעוץ וניהול פרויקטים.||I&D Projects defines, builds, documents and rolls out systems for companies: custom applications, technical writing, training, consulting and project management.",
  h1="מבינים, בונים, מסבירים||We understand it, build it and explain it",
  sub="אפליקציות בהתאמה אישית, כתיבה טכנית, הדרכה, ייעוץ וניהול פרויקטים, מצוות אחד.||Custom applications, technical writing, training, consulting and project management, from one team.",
  see="לפרויקטים לדוגמה||See example projects",
  sh="מה אנחנו עושים||What we do",
  dh="הנה מערכת לדוגמה. אפשר להפעיל אותה||Here is a sample system. Go ahead and use it",
  dp="פתחו קריאה חדשה, סננו לפי מצב ולחצו על המצב של קריאה כדי לקדם אותה.||Open a new request, filter by status, and press a request's status to move it forward.",
  ph="עוד דוגמאות להפעלה||More examples to try",
  hh="איך עובדים||How we work",
  kh="למי אנחנו מתאימים||Who we work well with",
  klink="עוד על סוגי הארגונים||More about these organisations",
)

STEPS = [("מגדירים||Define", "מבינים מה צריך וכותבים דרישות ברורות.||We learn what you need and write clear requirements."),
         ("בונים||Build", "מפתחים בשלבים ומראים לכם תוך כדי.||We develop in stages and show you as we go."),
         ("מתעדים||Document", "כותבים מדריכים שאנשים באמת קוראים.||We write guides that people actually read."),
         ("מדריכים||Train", "מלמדים את הצוות עד שהוא מסתדר לבד.||We teach your team until they manage on their own.")]

# id, name, one line, what you get, example project
SERVICES = [
 ("apps", "אפליקציות בהתאמה אישית||Custom applications",
  "כשאין מוצר מדף שמתאים לדרך שבה אתם עובדים, אנחנו מגדירים איתכם את הדרישות ובונים אפליקציה סביב התהליך שלכם.||When no off-the-shelf product fits the way you work, we define the requirements with you and build an application around your process.",
  ["מסמך דרישות שאפשר לאשר לפני שמפתחים||A requirements document you can approve before development", "גרסאות ביניים לבדיקה לאורך הדרך||Working versions to try along the way", "מדריך למשתמש והדרכה לצוות||A user guide and training for the team"], "service-calls"),
 ("writing", "כתיבה טכנית||Technical writing",
  "מדריכים, הוראות עבודה, נהלים ומסמכי אפיון, בשפה ברורה ובמבנה שקל למצוא בו תשובה.||Guides, work instructions, procedures and specifications, in plain language and organised so answers are easy to find.",
  ["מדריכים למשתמש ולמנהל המערכת||User and administrator guides", "הוראות עבודה ונהלים||Work instructions and procedures", "תבניות שהצוות שלכם ימשיך איתן||Templates your team can carry on with"], "work-instruction"),
 ("training", "הדרכה||Training",
  "הדרכות לעובדים וחומרי לימוד, מותאמים למערכת שלכם ולאנשים שמשתמשים בה.||Staff training and learning materials, made for your system and the people who use it.",
  ["הדרכה בקבוצה, אצלכם או מרחוק||Group training, on site or remote", "לומדות ותרגולים קצרים||Short lessons and exercises", "דפי עזר לשימוש ביום יום||Quick reference sheets for daily use"], "training-module"),
 ("consulting", "ייעוץ||Consulting",
  "עזרה בבחירת כלים, בסידור תהליכי עבודה ובהחלטה מה לבנות ומה לקנות.||Help choosing tools, sorting out work processes and deciding what to build and what to buy.",
  ["מיפוי של התהליך כפי שהוא היום||A map of the process as it works today", "השוואה בין חלופות||A comparison of the alternatives", "המלצה כתובה עם הסיבות||A written recommendation with the reasons"], "buy-or-build"),
 ("management", "ניהול פרויקטים||Project management",
  "תוכנית, לוח זמנים ואחריות ברורה, עם תמונת מצב אחת שכולם רואים.||A plan, a schedule and clear ownership, with one status picture that everyone can see.",
  ["תוכנית עבודה עם שלבים ואחראים||A work plan with stages and owners", "עדכון מצב קבוע וקצר||A short, regular status update", "רשימת סיכונים והחלטות פתוחות||A list of risks and open decisions"], "project-plan"),
]
SERVICES_PAGE = dict(h1="חמישה שירותים, צוות אחד||Five services, one team",
  sub="אפשר להתחיל משירות אחד, ואפשר ללכת איתנו מהדרישות ועד ההדרכה.||Start with one service, or have us with you from requirements to training.",
  desc="אפליקציות בהתאמה אישית, כתיבה טכנית, הדרכה, ייעוץ וניהול פרויקטים: מה כולל כל שירות ומה מקבלים בסוף.||Custom applications, technical writing, training, consulting and project management: what each service includes and what you receive.",
  get="מה מקבלים||What you receive")

PROJECTS_PAGE = dict(h1="פרויקטים לדוגמה||Example projects",
  sub="בנינו חמש דוגמאות, אחת לכל שירות, וכולן פועלות כאן באתר. אלה לא פרויקטים של לקוחות, אלא הדרך שלנו להראות איך אנחנו עובדים.||We built five examples, one for each service, and they all work right here on the site. They are not client projects. They are our way of showing how we work.",
  desc="חמש דוגמאות שאפשר להפעיל באתר: מערכת קריאות שירות, הוראת עבודה, לומדה, כלי החלטה ותוכנית פרויקט.||Five examples you can use on the site: a service desk, a work instruction, a short lesson, a decision tool and a project plan.")

NOTE = "זו דוגמה שבנינו כדי להראות איך אנחנו עובדים, לא פרויקט של לקוח.||We built this example to show how we work. It is not a client project."

# slug, demo, title, line, situation, what we would do, what you receive
PROJECTS = [
 dict(slug="service-calls", demo="calls", name="מערכת קריאות שירות||Service desk",
  line="קריאות, מצבים וסינון במקום אחד, במקום טלפונים וגיליון.||Requests, statuses and filters in one place, instead of phone calls and a spreadsheet.",
  how="פתחו קריאה, סננו לפי מצב ולחצו על המצב כדי לקדם אותה.||Open a request, filter by status, and press a status to move it forward.",
  need="חברה עם כמה טכנאים מקבלת קריאות בטלפון ורושמת אותן בגיליון. קשה לדעת מה דחוף, מי מטפל ומה כבר נסגר.||A company with several technicians takes requests by phone and records them in a spreadsheet. It is hard to tell what is urgent, who is on it and what is already closed.",
  do=["עוברים עם הטכנאים והמשרד על יום עבודה אמיתי ורושמים את השלבים של קריאה.||We go through a real working day with the technicians and the office, and write down the stages of a request.",
      "מגדירים אילו פרטים חובה ואילו מצבים באמת צריך, ולא יותר.||We decide which details are required and which statuses are really needed, and no more.",
      "בונים גרסה ראשונה, נותנים לצוות לעבוד איתה ומתקנים.||We build a first version, let the team work with it, and fix it."],
  get=["אפליקציה שעובדת במחשב ובטלפון||An application for computer and phone", "מסמך דרישות||A requirements document", "מדריך קצר לטכנאי ולמשרד||A short guide for technicians and the office"]),
 dict(slug="work-instruction", demo="steps", name="הוראת עבודה דיגיטלית||Digital work instruction",
  line="נוהל שמובילים בו שלב אחר שלב, עם האזהרה במקום הנכון.||A procedure that leads you step by step, with the warning where it matters.",
  how="סמנו כל שלב אחרי שביצעתם אותו. השלב הבא נפתח רק אז.||Tick each step once it is done. Only then does the next one open.",
  need="הנוהל קיים, אבל הוא מסמך ארוך שיושב בתיקייה. ליד הציוד אנשים עובדים מהזיכרון, וכל אחד קצת אחרת.||The procedure exists, but it is a long document in a folder. Next to the equipment people work from memory, each a little differently.",
  do=["צופים בעבודה ליד הציוד ומדברים עם מי שמבצע אותה.||We watch the work at the equipment and talk to the people who do it.",
      "כותבים מחדש: פעולה אחת בכל שלב, ואזהרה לפני הפעולה ולא אחריה.||We rewrite it: one action per step, and each warning before the action, not after it.",
      "נותנים למי שלא מכיר את העבודה לנסות לפי ההוראה, ומתקנים איפה שנתקעים.||We have someone new to the job follow it, and fix the places where they get stuck."],
  get=["הוראת עבודה לטלפון ולהדפסה||A work instruction for phone and print", "תבנית לנהלים הבאים||A template for the next procedures", "רשימת מונחים אחידה||A consistent list of terms"]),
 dict(slug="training-module", demo="quiz", name="לומדה קצרה||Short lesson",
  line="תרגול של כמה דקות, עם הסבר מיד אחרי כל תשובה.||A few minutes of practice, with an explanation right after every answer.",
  how="ענו על שלוש שאלות. ההסבר מופיע מיד אחרי כל תשובה.||Answer three questions. The explanation appears right after each answer.",
  need="מערכת חדשה נכנסת לשימוש, ההדרכה הייתה פעם אחת, ואחרי שבועיים כולם שואלים את אותן שאלות.||A new system goes into use, training happened once, and two weeks later everyone is asking the same questions.",
  do=["אוספים את השאלות שחוזרות ואת הטעויות הנפוצות.||We collect the questions that keep coming back and the common mistakes.",
      "בונים תרגולים קצרים סביב מצבים מהעבודה, לא סביב תפריטים.||We build short exercises around situations from work, not around menus.",
      "מריצים עם קבוצה קטנה, רואים איפה טועים ומשפרים.||We try it with a small group, see where they go wrong, and improve it."],
  get=["לומדה שפועלת בדפדפן||A lesson that runs in the browser", "מצגת ומערך למדריך||Slides and notes for the trainer", "דף עזר לעובד||A reference sheet for staff"]),
 dict(slug="buy-or-build", demo="choice", name="לקנות או לבנות||Buy or build",
  line="ארבע שאלות שעוזרות להבין אם מוצר מדף יספיק.||Four questions that help you see whether an off-the-shelf product will do.",
  how="הזיזו את ארבעת המחוונים וראו לאן נוטה ההחלטה.||Move the four sliders and see which way the decision leans.",
  need="צריך מערכת חדשה, ויש דעות לכל כיוון. הצעות המחיר מגיעות לפני שהוסכם מה בעצם צריך.||A new system is needed and everyone has an opinion. Quotes arrive before anyone has agreed on what is needed.",
  do=["ממפים את התהליך ומסמנים מה באמת ייחודי בו.||We map the process and mark what is truly unique about it.",
      "בודקים מוצרים קיימים מול הדרישות, ולא מול המצגת של הספק.||We check existing products against the requirements, not against the vendor's slides.",
      "כותבים המלצה עם הסיבות, כולל מה מפסידים בכל דרך.||We write a recommendation with the reasons, including what you give up either way."],
  get=["מפה של התהליך||A map of the process", "טבלת השוואה בין החלופות||A comparison table of the options", "המלצה כתובה||A written recommendation"]),
 dict(slug="project-plan", demo="plan", name="תוכנית פרויקט חיה||Live project plan",
  line="שינוי בשלב אחד, ורואים מיד מה קורה לתאריך הסיום.||Change one stage and see at once what happens to the end date.",
  how="האריכו או קצרו שלב וראו איך כל התוכנית זזה.||Make a stage longer or shorter and watch the whole plan move.",
  need="הפרויקט מתקדם, אבל כל אחד מחזיק תוכנית אחרת. כששלב אחד מתעכב, מגלים את זה רק בסוף.||The project is moving, but everyone holds a different plan. When one stage slips, people find out only at the end.",
  do=["קובעים שלבים, אחראים ומה נחשב גמור בכל שלב.||We set the stages, the owners and what counts as done for each one.",
      "מחזיקים תוכנית אחת שכולם רואים.||We keep one plan that everyone can see.",
      "מעדכנים בקביעות ומעלים החלטות פתוחות בזמן.||We update it regularly and raise open decisions in time."],
  get=["תוכנית עבודה אחת לכולם||One work plan for everyone", "עדכון מצב קצר||A short status update", "יומן החלטות||A decision log"]),
]

CLIENTS_PAGE = dict(h1="למי אנחנו מתאימים||Who we work well with",
  sub="ארגונים שהעבודה שלהם מורכבת, ושרוצים שהמערכת, המדריך וההדרכה יתאימו זה לזה.||Organisations with complex work, who want the system, the guide and the training to fit together.",
  desc="סוגי הארגונים שאנחנו מתאימים להם, מה בדרך כלל חסר להם ומה אנחנו עושים.||The kinds of organisations we suit, what they usually lack and what we do about it.",
  lack="מה בדרך כלל חסר||What is usually missing", do="מה אנחנו עושים||What we do",
  nh="ומתי לא צריך אותנו||When you don't need us",
  np="אם מוצר מדף עושה את העבודה והצוות כבר יודע להשתמש בו, עדיף להישאר איתו. אם זה המצב, נגיד לכם.||If an off-the-shelf product does the job and your team already knows how to use it, stay with it. If that is the case, we will tell you.")
CLIENTS = [
 ("מפעלים וצוותי תחזוקה||Factories and maintenance teams", "נהלים שמעודכנים רק אצל מי שוותיק, ומעקב תקלות על נייר.||Procedures that only the veterans know are current, and faults tracked on paper.", "הוראות עבודה ליד הציוד, מערכת תקלות והדרכת מפעילים.||Work instructions at the equipment, a fault system and operator training."),
 ("חברות טכנולוגיה||Technology companies", "תיעוד שלא מדביק את הקצב של המוצר.||Documentation that can't keep up with the product.", "מדריכים, מסמכי אפיון וחומרי הדרכה ללקוחות.||Guides, specifications and training materials for customers."),
 ("חברות שירות||Service companies", "קריאות שמתפזרות בין טלפון, הודעות וגיליון.||Requests scattered between phone, messages and a spreadsheet.", "מערכת אחת לקריאות, ללקוחות ולטכנאים.||One system for requests, customers and technicians."),
 ("ארגונים עם הרבה נהלים||Organisations with many procedures", "מסמכים ארוכים שקשה למצוא בהם תשובה.||Long documents where answers are hard to find.", "מבנה אחיד, שפה פשוטה ומקום אחד לחפש בו.||A consistent structure, plain language and one place to search."),
 ("עסקים שגדלו מעבר לגיליון||Businesses that outgrew the spreadsheet", "תהליך חשוב שתלוי בקובץ אחד ובאדם אחד.||An important process that depends on one file and one person.", "הגדרת דרישות, והחלטה אם לקנות או לבנות.||Requirements, and a decision whether to buy or build."),
]

ABOUT = dict(h1="אתם עובדים ישירות עם מי שהקים את החברה||You work directly with the people who founded the company",
  sub="I&D הם ינון ודני. שנינו איתכם מהשיחה הראשונה ועד שהצוות מסתדר לבד.||I&D stands for Inon and Danny. We are both with you from the first conversation until your team manages alone.",
  title="אודות||About us",
  desc="I&D Projects הוקמה על ידי ינון כנר ודני גלמן. כך אנחנו עובדים.||I&D Projects was founded by Inon Kanner and Danny Gelman. This is how we work.",
  wh="למה לחבר בין הדברים||Why we keep it all together",
  wp=["בהרבה פרויקטים אחד מגדיר, אחר מפתח, ומישהו שלישי כותב את המדריך כשהכול כבר גמור. בכל מעבר כזה הולך לאיבוד משהו.||In many projects one party defines, another develops, and a third writes the guide when everything is already finished. Something gets lost at every handover.",
      "אצלנו אותם אנשים מבינים את הצורך, בונים, כותבים ומלמדים. לכן המדריך מתאר את מה שנבנה באמת, וההדרכה עונה על מה שבאמת שואלים.||With us the same people understand the need, build, write and teach. So the guide describes what was really built, and the training answers what people really ask."],
  ph="המייסדים||The founders", hh="איך עובדים||How we work")
PEOPLE = [("inon", "ינון כנר||Inon Kanner", 'מנכ"ל ומייסד שותף||CEO and co-founder', "ניהול החברה ועבודה עם לקוחות||Running the company and client work"),
          ("danny", "דני גלמן||Danny Gelman", 'משנה למנכ"ל ומייסד שותף||Deputy CEO and co-founder', "הדרכה, ניהול צוות ועבודה עם לקוחות||Training, team management and client work")]

CAREERS = dict(h1="אוהבים להסביר דברים מורכבים?||Do you like explaining complex things?", title="דרושים||Careers",
  sub="אין כרגע משרה מסוימת שמפורסמת כאן, אבל אנחנו שמחים להכיר אנשים טובים מוקדם.||There is no specific opening listed here right now, but we are happy to meet good people early.",
  desc="פנייה פתוחה ל-I&D Projects: כתיבה טכנית, פיתוח, הדרכה וניהול פרויקטים.||Open applications to I&D Projects: technical writing, development, training and project management.",
  fh="התחומים שמעניינים אותנו||The fields we are interested in", sh="מה לשלוח||What to send", cta="שליחת פנייה||Send an application",
  subject="פנייה בנושא עבודה||Job application",
  send=["כמה שורות על עצמכם ועל התחום שלכם||A few lines about yourself and your field", "קורות חיים||Your CV", "דוגמה אחת לעבודה שאתם גאים בה, אם אפשר לשתף אותה||One piece of work you are proud of, if you can share it"])
FIELDS = [("כתיבה טכנית||Technical writing", "לקחת נושא מסובך ולהשאיר ממנו רק את מה שהקורא צריך.||Taking a complicated subject and leaving only what the reader needs."),
          ("פיתוח||Development", "לבנות כלים פשוטים לתהליכים לא פשוטים, ולדבר עם מי שישתמש בהם.||Building simple tools for processes that aren't simple, and talking to the people who will use them."),
          ("הדרכה||Training", "לעמוד מול קבוצה, לשים לב מי הלך לאיבוד ולחזור אליו.||Standing in front of a group, noticing who got lost and going back for them."),
          ("ניהול פרויקטים||Project management", "להחזיק תוכנית אחת, ולומר בזמן כשמשהו מתעכב.||Holding one plan, and saying so in time when something slips.")]

CONTACT = dict(title="יצירת קשר||Contact", desc="כך יוצרים קשר עם I&D Projects.||How to contact I&D Projects.",
  fh="להתחיל מייל מכאן||Start your email here", topic="במה מדובר?||What is it about?", other="משהו אחר||Something else",
  msg="מה צריך?||What do you need?", ph="לדוגמה: יש לנו גיליון של תקלות שכבר קשה לנהל||For example: we have a spreadsheet of faults that is getting hard to manage",
  go="פתיחת המייל||Open the email", hint="הכפתור פותח הודעה מוכנה בתוכנת המייל שלכם. שום דבר לא נשלח מהאתר עצמו.||The button opens a ready message in your own email program. Nothing is sent from the site itself.",
  dh="ישירות אלינו||Directly to us", subject="פנייה מהאתר||Website enquiry")

# Small pictures of sample work
PICS = dict(
  app=dict(name="קריאות שירות||Service desk", menu=["קריאות||Requests","לקוחות||Customers","ציוד||Equipment","דוחות||Reports"], title="קריאות פתוחות||Open requests", new="קריאה חדשה||New request",
    rows=[("החלפת מסנן במשאבה||Replace pump filter","אתר צפון||North site","בטיפול||In progress",0),("בדיקה תקופתית||Periodic inspection","מחסן ראשי||Main warehouse","מתוכנן||Planned",0),("תקלה בלוח חשמל||Electrical panel fault","קו 2||Line 2","דחוף||Urgent",1),("כיול חיישן||Calibrate sensor","מעבדה||Laboratory","בטיפול||In progress",0)]),
  doc=dict(title="החלפת מסנן במשאבה||Replacing the pump filter", sub="הוראת עבודה, 3 שלבים||Work instruction, 3 steps", note="שימו לב: אין לפתוח את המכסה תחת לחץ.||Caution: never open the cover under pressure.",
    steps=["סגרו את ברז הכניסה וודאו שהלחץ ירד לאפס.||Close the inlet valve and check that the pressure drops to zero.","פתחו את המכסה והוציאו את המסנן הישן.||Open the cover and take out the old filter.","הכניסו מסנן חדש, כשהחץ בכיוון הזרימה.||Insert a new filter with the arrow in the flow direction."]),
  slide=("איך פותחים קריאת שירות||How to open a service request","תרגול: פתחו קריאה על תקלה בקו 2 ושייכו אותה לטכנאי.||Exercise: open a request for a fault on line 2 and assign it to a technician."),
  compare=dict(title="לקנות או לבנות?||Buy or build?", cols=("מוצר מדף||Off the shelf","פיתוח||Custom"),
    rows=[("התאמה לתהליך||Fits your process","חלקית||Partly","מלאה||Fully",2),("זמן עד שימוש||Time until in use","קצר||Short","בינוני||Medium",1),("שינויים בהמשך||Later changes","מוגבל||Limited","חופשי||Open",2)]),
  plan=("תוכנית הפרויקט||Project plan",["דרישות||Define","פיתוח||Build","תיעוד||Document","הדרכה||Train"]))

# Wording of the working examples (public/demos.js)
DEMOS = dict(
  calls=dict(title="קריאות שירות||Service requests", add="קריאה חדשה||New request", all="הכול||All", what="מה קרה?||What happened?", where="איפה?||Where?", urgent="דחוף||Urgent",
    save="הוספת הקריאה||Add request", cancel="ביטול||Cancel", none="אין קריאות במצב הזה.||No requests with this status.", advance="קידום המצב של||Move forward:",
    status=["מתוכנן||Planned","בטיפול||In progress","הושלם||Done"],
    rows=[["תקלה בלוח חשמל||Electrical panel fault","קו 2||Line 2",0,1],["החלפת מסנן במשאבה||Replace pump filter","אתר צפון||North site",1,0],["בדיקה תקופתית||Periodic inspection","מחסן ראשי||Main warehouse",0,0],["כיול חיישן||Calibrate sensor","מעבדה||Laboratory",1,0],["החלפת סוללות גיבוי||Replace backup batteries","חדר שרתים||Server room",2,0]]),
  steps=dict(title="החלפת מסנן במשאבה||Replacing the pump filter", of="שלבים בוצעו||steps done", done="כל השלבים בוצעו. אפשר להחזיר את המשאבה לעבודה.||All steps are done. The pump can go back to work.", again="התחלה מחדש||Start again",
    steps=[["סגרו את ברז הכניסה.||Close the inlet valve.",""],["ודאו שמד הלחץ מראה אפס.||Check that the pressure gauge reads zero.",""],["פתחו את המכסה והוציאו את המסנן הישן.||Open the cover and take out the old filter.","אין לפתוח את המכסה תחת לחץ.||Never open the cover under pressure."],["הכניסו מסנן חדש, כשהחץ בכיוון הזרימה.||Insert a new filter with the arrow in the flow direction.",""],["סגרו את המכסה, פתחו את הברז ובדקו שאין נזילה.||Close the cover, open the valve and check for leaks.",""]]),
  quiz=dict(title="קריאות שירות: תרגול||Service requests: practice", q="שאלה||Question", next="לשאלה הבאה||Next question", end="לסיום||Finish", yes="נכון.||Correct.", no="לא בדיוק.||Not quite.", score="תשובות נכונות||correct answers", again="ניסיון נוסף||Try again",
    items=[["לקוח מתקשר ואומר שהמכונה לא נדלקת. מה עושים קודם?||A customer calls and says the machine won't start. What comes first?",["שולחים טכנאי מיד||Send a technician right away","פותחים קריאה ורושמים מה הלקוח ראה||Open a request and record what the customer saw","מבקשים מהלקוח לשלוח מייל||Ask the customer to send an email"],1,"כשהפרטים רשומים בקריאה, הטכנאי מגיע עם החלק הנכון.||With the details in the request, the technician arrives with the right part."],
      ["מתי מסמנים קריאה כדחופה?||When do you mark a request as urgent?",["כשיש סכנה או שהעבודה נעצרה||When there is danger or work has stopped","כשהלקוח כועס||When the customer is angry","תמיד, כדי שיטפלו מהר||Always, so it is handled quickly"],0,"אם הכול דחוף, שום דבר לא דחוף.||If everything is urgent, nothing is."],
      ["התקלה תוקנה. מה חסר לפני שסוגרים?||The fault is fixed. What is missing before closing?",["כלום, אפשר לסגור||Nothing, just close it","לרשום מה הוחלף ומה הייתה הסיבה||Record what was replaced and why it failed","לפתוח קריאה חדשה||Open a new request"],1,"בפעם הבאה שהתקלה תחזור, הסיבה כבר תהיה כתובה.||Next time the fault comes back, the cause will already be written down."]]),
  choice=dict(title="לקנות או לבנות?||Buy or build?", buy="לקנות||Buy", build="לבנות||Build",
    items=[["כמה התהליך שלכם שונה מהמקובל?||How different is your process from the usual?","רגיל||Standard","מיוחד||Unique",1],["כמה שינויים צפויים בשנים הקרובות?||How many changes do you expect in the coming years?","מעט||Few","הרבה||Many",1],["לכמה מערכות אחרות צריך להתחבר?||How many other systems must it connect to?","אף אחת||None","כמה וכמה||Several",1],["כמה מהר זה חייב לעבוד?||How soon must it work?","יש זמן||There is time","מיד||Right away",-1]],
    out=["מוצר מדף כנראה יספיק. כדאי להשוות שניים או שלושה.||An off-the-shelf product will probably do. Compare two or three.","אין הכרעה ברורה. כדאי לבדוק מוצר קיים עם התאמות לפני שבונים.||There is no clear winner. Check an existing product with adjustments before building.","נראה שכדאי לבנות. מתחילים מהגדרת דרישות.||Building looks worthwhile. Start with the requirements."]),
  plan=dict(title="תוכנית הפרויקט||Project plan", end="סיום בסוף שבוע||Ends after week", week="שבועות||weeks", more="להאריך את||Lengthen", less="לקצר את||Shorten", base="לפי התוכנית המקורית||As originally planned", one="שבוע אחד||1 week", late="אחרי התוכנית המקורית||later than planned", early="לפני התוכנית המקורית||earlier than planned",
    rows=[["דרישות||Requirements",3,0],["פיתוח||Development",6,0],["תיעוד||Documentation",3,2],["הדרכה||Training",2,0]]),
)
