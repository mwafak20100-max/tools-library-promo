import os, subprocess, html

OUT = "/tmp/pins"
os.makedirs(OUT, exist_ok=True)

PINS = [
    # id, lang, theme, badge, headline, sub, url, glyph, headline_size
    ("01-qr", "ar", "blue", "أدوات ويب", "مولّد رموز QR مجاني", "رابط أو نص أو شبكة واي فاي — يتنزّل PNG على جهازك", "/qr-code-generator/", "qr", 104),
    ("02-json", "ar", "blue", "أدوات ويب", "منسّق JSON يقولك الخطأ في سطر كام", "تنسيق وتصغير، ورقم السطر والعمود أول ما يحصل خطأ", "/json-formatter/", "code", 88),
    ("03-heic", "en", "blue", "WEB TOOLS", "HEIC to JPG, right in your browser", "Free. No upload, no sign-up, and it works on Windows.", "/heic-to-jpg/", "image", 92),
    ("04-islamicbooks", "ar", "cream", "كتب مجانية", "كتب إسلامية PDF مجانًا", "تفسير وحديث وفقه وسيرة — تحميل مباشر بدون تسجيل", "/islamic-books/", "book", 100),
    ("05-research", "ar", "cream", "كتب مجانية", "أبحاث ومشاريع تخرج", "إزاي تختار الموضوع، ومواضيع جاهزة، ومصادر علمية مجانية", "/research/", "doc", 96),
    ("06-learn", "en", "cream", "FREE BOOKS", "Free textbooks and study sources", "Medicine, engineering, pharmacy, accounting, computing.", "/learn/", "book", 88),
    ("07-quran", "ar", "night", "تلاوات وقرآن", "القرآن الكريم بالصوت", "٦٠٤ صفحات، وتلاوة آية بآية من ٣٠ قارئًا، والصفحة تتقلب لوحدها", "/quran/", "quran", 100),
    ("08-prayer", "ar", "night", "تلاوات وقرآن", "مواقيت الصلاة والتاريخ الهجري", "محسوبة على جهازك، وتشتغل بدون إنترنت", "/prayer-times/", "clock", 84),
    ("09-athkar", "ar", "night", "تلاوات وقرآن", "أذكار الصباح والمساء", "عدّاد لكل ذكر، وسبحة إلكترونية، وأسماء الله الحسنى", "/islamic/", "beads", 96),
    ("10-clickmate", "ar", "slate", "برامج ويندوز", "أوتو كليكر ClickMate", "ضغطات تلقائية بفاصل تحدده — عربي وإنجليزي", "/clickmate/", "cursor", 96),
    ("11-shredmate", "ar", "slate", "برامج ويندوز", "امسح الملف نهائيًا", "ShredMate — ملف مش بيرجع بعد الحذف، بملف واحد بس", "/shredmate/", "shred", 96),
    ("12-windows", "en", "slate", "WINDOWS", "Free Windows tools, one file each", "No installer, no account, nothing uploaded.", "/en/", "window", 92),
    ("13-merge", "ar", "paper", "أدوات PDF والصور", "دمج ملفات PDF في ملف واحد", "بالترتيب اللي تحبه — والملفات مش بتترفع على أي سيرفر", "/merge-pdf/", "merge", 92),
    ("14-compress", "ar", "paper", "أدوات PDF والصور", "ضغط PDF وشوف الفرق قبل وبعد", "الحجم قبل وبعد وكام اتوفّر، وبعدين نزّل الملف", "/compress-pdf/", "pdf", 88),
    ("15-photospdf", "en", "paper", "PDF & IMAGE", "Photos into one PDF", "JPG, PNG and WebP, in your order, at your page size.", "/images-to-pdf/", "photos", 96),
]

THEMES = {
    "blue":  dict(bg="linear-gradient(155deg,#1d3fa8 0%,#2563eb 52%,#38bdf8 100%)", ink="#ffffff", subink="#dbeafe",
                  pill="rgba(255,255,255,.18)", pillink="#ffffff", bar="rgba(255,255,255,.14)", accent="#bfdbfe", glow="rgba(255,255,255,.14)"),
    "cream": dict(bg="linear-gradient(160deg,#fdf9ef 0%,#f6f1e3 100%)", ink="#1f2328", subink="#5b5347",
                  pill="#147a3d", pillink="#ffffff", bar="rgba(20,122,61,.10)", accent="#147a3d", glow="rgba(20,122,61,.10)"),
    "night": dict(bg="linear-gradient(160deg,#0b2b22 0%,#0f3d2e 55%,#134e3a 100%)", ink="#fdf6e3", subink="#c9d8cf",
                  pill="rgba(212,163,65,.20)", pillink="#f0c96a", bar="rgba(212,163,65,.14)", accent="#d4a341", glow="rgba(212,163,65,.12)"),
    "slate": dict(bg="linear-gradient(160deg,#0f172a 0%,#1e293b 60%,#1d4ed8 140%)", ink="#ffffff", subink="#cbd5e1",
                  pill="rgba(96,165,250,.20)", pillink="#bfdbfe", bar="rgba(255,255,255,.12)", accent="#93c5fd", glow="rgba(96,165,250,.16)"),
    "paper": dict(bg="linear-gradient(160deg,#ffffff 0%,#eef2ff 100%)", ink="#1f2328", subink="#4b5563",
                  pill="#2563eb", pillink="#ffffff", bar="rgba(37,99,235,.10)", accent="#2563eb", glow="rgba(37,99,235,.10)"),
}

def glyph(kind, color):
    c = color
    if kind == "qr":
        cells = [(0,0),(1,0),(2,0),(4,0),(0,1),(2,1),(4,1),(1,2),(3,2),(4,2),(0,3),(1,3),(3,3),(2,4),(3,4),(4,4)]
        rects = "".join(f'<rect x="{x*34}" y="{y*34}" width="26" height="26" rx="4" fill="{c}"/>' for x,y in cells)
        return f'<svg width="170" height="170" viewBox="0 0 170 170">{rects}</svg>'
    if kind == "code":
        return f'<svg width="190" height="150" viewBox="0 0 190 150"><path d="M60 25 25 75l35 50" stroke="{c}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M130 25l35 50-35 50" stroke="{c}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M105 20 85 130" stroke="{c}" stroke-width="12" stroke-linecap="round"/></svg>'
    if kind == "image":
        return f'<svg width="180" height="150" viewBox="0 0 180 150"><rect x="6" y="10" width="168" height="130" rx="16" stroke="{c}" stroke-width="10" fill="none"/><circle cx="58" cy="55" r="15" fill="{c}"/><path d="M20 122l44-46 34 34 24-22 38 34" stroke="{c}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    if kind == "book":
        return f'<svg width="170" height="160" viewBox="0 0 170 160"><path d="M85 36c-16-10-38-14-64-13v96c26-1 48 3 64 13 16-10 38-14 64-13V23c-26-1-48 3-64 13z" fill="none" stroke="{c}" stroke-width="10" stroke-linejoin="round"/><path d="M85 36v96" stroke="{c}" stroke-width="10"/></svg>'
    if kind == "doc":
        return f'<svg width="150" height="170" viewBox="0 0 150 170"><path d="M18 10h78l36 36v114H18z" fill="none" stroke="{c}" stroke-width="10" stroke-linejoin="round"/><path d="M96 10v36h36" fill="none" stroke="{c}" stroke-width="10" stroke-linejoin="round"/><path d="M40 80h70M40 108h70M40 136h44" stroke="{c}" stroke-width="9" stroke-linecap="round"/></svg>'
    if kind == "quran":
        return f'<svg width="180" height="160" viewBox="0 0 180 160"><path d="M90 34c-18-11-42-15-70-14v98c28-1 52 3 70 14 18-11 42-15 70-14V20c-28-1-52 3-70 14z" fill="none" stroke="{c}" stroke-width="9" stroke-linejoin="round"/><path d="M90 34v98" stroke="{c}" stroke-width="9"/><path d="M46 58h26M46 80h26M108 58h26M108 80h26" stroke="{c}" stroke-width="7" stroke-linecap="round" opacity=".75"/></svg>'
    if kind == "clock":
        return f'<svg width="170" height="170" viewBox="0 0 170 170"><circle cx="85" cy="85" r="70" fill="none" stroke="{c}" stroke-width="10"/><path d="M85 45v42l30 20" stroke="{c}" stroke-width="11" fill="none" stroke-linecap="round"/></svg>'
    if kind == "beads":
        import math
        pts = [(85+62*math.cos(math.radians(a)), 85+62*math.sin(math.radians(a))) for a in range(0,360,30)]
        circles = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{c}"/>' for x,y in pts)
        return f'<svg width="180" height="180" viewBox="0 0 170 170">{circles}<circle cx="85" cy="85" r="26" fill="none" stroke="{c}" stroke-width="8"/></svg>'
    if kind == "cursor":
        return f'<svg width="150" height="170" viewBox="0 0 150 170"><path d="M40 15l70 66-32 5 20 40-20 10-20-40-22 24z" fill="{c}"/></svg>'
    if kind == "shred":
        return f'<svg width="150" height="170" viewBox="0 0 150 170"><path d="M18 12h114v34H18z" fill="none" stroke="{c}" stroke-width="9"/><path d="M30 58v96M56 58v96M82 58v96M108 58v96" stroke="{c}" stroke-width="9" stroke-linecap="round"/><path d="M30 46h90" stroke="{c}" stroke-width="9"/></svg>'
    if kind == "window":
        return f'<svg width="180" height="160" viewBox="0 0 180 160"><rect x="8" y="10" width="164" height="140" rx="12" fill="none" stroke="{c}" stroke-width="10"/><path d="M8 46h164M90 46v104" stroke="{c}" stroke-width="9"/></svg>'
    if kind == "merge":
        return f'<svg width="200" height="150" viewBox="0 0 200 150"><rect x="6" y="16" width="58" height="80" rx="8" fill="none" stroke="{c}" stroke-width="8"/><rect x="6" y="58" width="58" height="80" rx="8" fill="none" stroke="{c}" stroke-width="8" opacity=".65"/><path d="M76 76h34" stroke="{c}" stroke-width="9" stroke-linecap="round"/><path d="M104 64l14 12-14 12" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><rect x="132" y="26" width="62" height="100" rx="8" fill="none" stroke="{c}" stroke-width="8"/></svg>'
    if kind == "pdf":
        return f'<svg width="160" height="170" viewBox="0 0 160 170"><path d="M20 12h78l40 40v106H20z" fill="none" stroke="{c}" stroke-width="10" stroke-linejoin="round"/><path d="M98 12v40h40" fill="none" stroke="{c}" stroke-width="10" stroke-linejoin="round"/><text x="80" y="128" font-family="DejaVu Sans" font-size="34" font-weight="bold" fill="{c}" text-anchor="middle">PDF</text></svg>'
    if kind == "photos":
        return f'<svg width="190" height="150" viewBox="0 0 190 150"><rect x="6" y="10" width="70" height="70" rx="10" fill="none" stroke="{c}" stroke-width="9"/><rect x="6" y="70" width="70" height="70" rx="10" fill="none" stroke="{c}" stroke-width="9" opacity=".6"/><path d="M92 75h26" stroke="{c}" stroke-width="9" stroke-linecap="round"/><path d="M110 63l13 12-13 12" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><rect x="136" y="26" width="50" height="104" rx="10" fill="none" stroke="{c}" stroke-width="9"/></svg>'
    return ""

TPL = """<!doctype html><html dir="{dir}" lang="{lang}"><head><meta charset="utf-8">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1000px;height:1500px;overflow:hidden}}
.pin{{position:relative;width:1000px;height:1500px;padding:66px 64px 56px;display:flex;flex-direction:column;
      background:{bg};color:{ink};font-family:{font};overflow:hidden}}
.blob{{position:absolute;border-radius:50%;background:{glow}}}
.b1{{width:620px;height:620px;top:-190px;right:-190px}}
.b2{{width:420px;height:420px;bottom:120px;left:-170px}}
.top{{position:relative;display:flex;align-items:center;gap:20px}}
.top img{{width:64px;height:64px}}
.brand{{font-size:34px;font-weight:700;letter-spacing:-.5px}}
.badge{{position:relative;align-self:flex-start;margin-top:56px;background:{pill};color:{pillink};
        font-size:28px;font-weight:700;padding:14px 28px;border-radius:999px}}
.mid{{position:relative;margin-top:38px;flex:1;display:flex;flex-direction:column;justify-content:center;gap:36px}}
.art{{opacity:.95}}
h1{{font-size:{hs}px;line-height:1.2;font-weight:700;letter-spacing:-1px;text-wrap:balance}}
p{{font-size:40px;line-height:1.5;color:{sub};font-weight:400}}
.bar{{position:relative;display:flex;align-items:center;justify-content:space-between;
      background:{bar};border-radius:22px;padding:26px 32px;margin-top:8px}}
.url{{font-size:32px;font-weight:700;direction:ltr;font-family:"DejaVu Sans",sans-serif}}
.free{{font-size:26px;font-weight:700;color:{sub}}}
</style></head><body>
<div class="pin">
  <div class="blob b1"></div><div class="blob b2"></div>
  <div class="top"><img src="icon.png"><div class="brand">{brand}</div></div>
  <div class="badge">{badge}</div>
  <div class="mid">
    <div class="art">{art}</div>
    <h1>{headline}</h1>
    <p>{sub}</p>
  </div>
  <div class="bar"><div class="url">tools-library.pages.dev</div><div class="free">{free}</div></div>
</div></body></html>"""

made = []
for pid, lang, theme, badge, headline, sub, url, kind, hs in PINS:
    t = THEMES[theme]
    ar = lang == "ar"
    font = "'Noto Kufi Arabic',sans-serif" if ar else "'DejaVu Sans',sans-serif"
    brand = "مكتبة تولز" if ar else "Tools Library"
    free = "مجاني · بدون تسجيل" if ar else "Free · no sign-up"
    doc = TPL.format(dir="rtl" if ar else "ltr", lang=lang, bg=t["bg"], ink=t["ink"], subink=t["subink"],
                     pill=t["pill"], pillink=t["pillink"], bar=t["bar"], glow=t["glow"],
                     font=font, brand=brand, badge=badge, art=glyph(kind, t["accent"]),
                     headline=headline, sub=sub, hs=hs, free=free)
    hp = os.path.join(OUT, pid + ".html")
    open(hp, "w").write(doc)
    png = os.path.join(OUT, pid + ".png")
    subprocess.run(["google-chrome", "--headless=old", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--window-size=1000,1500",
                    "--default-background-color=00000000", f"--screenshot={png}", "file://" + hp],
                   check=True, capture_output=True, timeout=90)
    made.append((pid, png, os.path.getsize(png)))
for m in made:
    print(m)
