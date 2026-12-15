# -*- coding: utf-8 -*-
"""Builds the Bareeq Dental multi-page site. Arabic primary, English summary page."""
import os, html, shutil, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nourhanfouad.github.io/bareeq-dental"
SITE = "عيادة بريق للأسنان"
PHONE = "+201000000000"
PHONE_TXT = "0100 000 0000"
ADDR = "٢٧ شارع مصطفى النحاس، مدينة نصر، القاهرة"

NAV = [
    ("الرئيسية", ""),
    ("الخدمات", "services/"),
    ("الأطباء", "team/"),
    ("الأسعار", "prices/"),
    ("الصور", "gallery/"),
    ("عن العيادة", "about/"),
    ("الزيارة", "contact/"),
    ("المجلة", "journal/"),
]

def rel(path, depth):
    """relative prefix from a page at depth to site root"""
    return "../" * depth

def head(title, desc, path, depth, og_img="assets/img/clinic-dentist-1200.jpg", lang="ar"):
    r = rel(path, depth)
    canon = BASE + "/" + path
    return f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}/{og_img}">
<meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" hreflang="ar" href="{BASE}/{path}">
<link rel="alternate" hreflang="en" href="{BASE}/en/">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%230f5c48'/%3E%3Cpath d='M16 8c-3 0-4 1-6 1s-3 2-3 5 1 5 2 6 2 3 3 3 2-2 2-4 1-2 2-2 2 0 2 2 1 4 2 4 2-2 3-3 2-3 2-6-1-5-3-5-3-1-6-1z' fill='%23d7ece2'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Almarai:wght@400;700;800&family=IBM+Plex+Sans+Arabic:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/style.css">
</head>
<body class="has-mbar">
"""

def topbar(path, depth):
    r = rel(path, depth)
    return f"""<div class="topbar">
  <div class="wrap">
    <div class="tb-right">
      <a href="tel:{PHONE}" dir="ltr">☎ <span dir="ltr">{PHONE_TXT}</span></a>
      <span class="hours-top">السبت–الخميس ١٠ص–٩م</span>
    </div>
    <div class="lang"><span class="on">عربي</span><a href="{r}en/" hreflang="en">English</a></div>
  </div>
</div>
"""

def header(path, depth):
    r = rel(path, depth)
    items = []
    for label, target in NAV:
        cur = (target == "" and path == "") or (target != "" and path.startswith(target))
        attr = ' class="cur" aria-current="page"' if cur else ''
        items.append(f'<a href="{r}{target}"{attr}>{label}</a>')
    mobile = "".join(items)
    return f"""<header class="site" id="top">
  <div class="wrap nav">
    <a class="brand" href="{r}">
      <span class="mark">ب</span>
      <span>بريق<small>عيادة أسنان · مدينة نصر</small></span>
    </a>
    <nav class="nav-links">{"".join(items)}</nav>
    <div class="nav-cta">
      <a class="btn btn-primary btn-sm" href="{r}book/">احجزي موعد</a>
      <button class="burger" aria-label="القائمة" aria-expanded="false" id="burger"><span></span></button>
    </div>
  </div>
  <div class="mobile-menu" id="mmenu">{mobile}<a href="{r}en/" hreflang="en">English version</a><a class="btn btn-primary" href="{r}book/">احجزي موعد</a></div>
</header>
"""

def crumbs(path, depth, trail):
    r = rel(path, depth)
    parts = [f'<a href="{r}">الرئيسية</a>']
    for label, target in trail:
        if target:
            parts.append(f'<a href="{r}{target}">{label}</a>')
        else:
            parts.append(f'<span aria-current="page">{label}</span>')
    return f'<nav class="crumbs" aria-label="مسار التصفح"><div class="wrap">{" <i>/</i> ".join(parts)}</div></nav>\n'

def footer(path, depth):
    r = rel(path, depth)
    links = "".join(f'<a href="{r}{t}">{l}</a>' for l, t in NAV[1:]) + f'<a href="{r}faq/">أسئلة</a>' + f'<a href="{r}book/">الحجز</a>' 
    return f"""<footer class="site-foot">
  <div class="wrap">
    <div class="fcols">
      <div>
        <div class="fbrand"><span class="mark">ب</span> بريق</div>
        <p>عيادة أسنان في مدينة نصر، القاهرة. أسعار معلنة قبل العلاج، وميعاد بيمشي في وقته.</p>
        <p class="fmeta">السبت–الخميس ١٠ص–٩م · الجمعة مقفول</p>
      </div>
      <div>
        <h4>الصفحات</h4>
        {links}
      </div>
      <div>
        <h4>التواصل</h4>
        <p><a href="tel:{PHONE}" dir="ltr">{PHONE_TXT}</a></p>
        <p>{ADDR}</p>
        <p><a href="https://wa.me/201000000000" rel="noopener">واتساب العيادة</a></p>
      </div>
    </div>
    <div class="fend">
      <span>© ٢٠٢٦ عيادة بريق للأسنان</span>
      <span>صفحة تجريبية — البيانات والأسعار للعرض فقط</span>
    </div>
  </div>
</footer>

<div class="mbar" id="mbar">
  <a class="btn call" href="tel:{PHONE}">اتصلي</a>
  <a class="btn btn-primary" href="{r}book/">احجزي موعد</a>
</div>

<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="عرض الصورة">
  <button class="x" id="lbx" aria-label="إغلاق">✕</button>
  <img id="lbimg" alt="">
  <div class="cap" id="lbcap"></div>
  <button class="pv" id="lbp" aria-label="الصورة السابقة">›</button>
  <button class="nx" id="lbn" aria-label="الصورة التالية">‹</button>
</div>
<script src="{r}assets/js/main.js" defer></script>
</body>
</html>
"""

def page(path, title, desc, depth, body, trail=None, og_img="assets/img/clinic-dentist-1200.jpg", lang="ar"):
    out = head(title, desc, path, depth, og_img, lang) + topbar(path, depth) + header(path, depth)
    if trail:
        out += crumbs(path, depth, trail)
    out += body + footer(path, depth)
    dest = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(out)
    PAGES.append(path)
    return dest

PAGES = []

def img(name, alt, sizes, depth, w=1200, h=900, cls="", lazy=True):
    r = rel("", depth)
    return (f'<img src="{r}assets/img/{name}-{w}.jpg" srcset="{r}assets/img/{name}-700.jpg 700w, {r}assets/img/{name}-1200.jpg 1200w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"'
            + (' loading="lazy" decoding="async"' if lazy else '') + (f' class="{cls}"' if cls else '') + '>')

# ---------------- content ----------------

SERVICES = [
    dict(slug="kashf", name="كشف وتشخيص", short="فحص كامل، أشعة عند الحاجة، وخطة مكتوبة بالجلسات والأسعار قبل أي علاج.",
         price="٢٠٠ ج.م", dur="٣٠–٤٥ دقيقة", img="clinic-treatment",
         alt="طبيب أسنان بيفحص مريض في غرفة العلاج",
         lead="الكشف عندنا مش سؤال وجواب سريع. بنشوف كل سن، بنعمل أشعة لو الحالة محتاجة، وبنخرج بخطة مكتوبة تقدر تاخدها معاك وتقراها في البيت.",
         why=["لو عندك وجع متكرر أو حساسية للسخن والبارد",
              "لو بقالك أكتر من سنة من غير فحص",
              "قبل أي علاج تجميلي، عشان نعرف الأساس الأول",
              "لو طفلك عنده سن جديد أو ألم في الضرس"],
         steps=["مراجعة التاريخ المرضي والأدوية اللي بتاخديها.",
                "فحص الأسنان واللثة بجهاز الكشف، وصور أشعة بانورامية لو محتاجة.",
                "شرح النتيجة على الشاشة قدامك، بالصور مش بالكلام.",
                "خطة مكتوبة: كل جلسة، مدتها، وسعرها، والبدائل لو فيه أكتر من حل."],
         after="مفيش تعليمات خاصة بعد الكشف. لو اتعملت أشعة، النتيجة بتتبعتلك على واتساب في نفس اليوم عشان تبقى معاك.",
         faq=[("هل الكشف بيتخصم من العلاج؟", "أيوه، سعر الكشف بيتخصم من أول جلسة علاج في نفس الخطة."),
              ("لازم أشعة في كل زيارة؟", "لأ. الأشعة بتتعمل لما تكون محتاجة فعلاً لتشخيص الحالة، وبنقولك ليه قبلها.")]),
    dict(slug="tanzif", name="تنظيف وتلميع", short="إزالة الجير والتصبغات وتلميع السطح، للفك بالكامل في جلسة واحدة.",
         price="٩٠٠ ج.م", dur="٤٥–٦٠ دقيقة", img="clinic-tools",
         alt="أدوات تنظيف أسنان معقمة على ترابيزة الغرفة",
         lead="الجير مش بس مسألة شكل. لما يتراكم تحت اللثة بيسبب التهاب ونزيف، وده اللي بيخلي التنظيف المنتظم أرخص من علاج اللثة بعدين.",
         why=["نزيف بسيط وقت غسل الأسنان",
              "تصبغات من الشاي والقهوة والسجاير",
              "ريحة نفس مش بتتحسن بالفرشاة",
              "قبل التبييض أو التركيبات"],
         steps=["فحص اللثة وقياس الجيوب اللثوية.",
                "إزالة الجير فوق وتحت خط اللثة بالموجات فوق الصوتية.",
                "تنعيم السطح بمادة التلميع عشان الجير ما يرجعش بسرعة.",
                "تعليمات غسل مكتوبة، ولو محتاجة معجون طبي بنكتبه بالاسم."],
         after="سخونة أو حساسية خفيفة لمدة يوم أو يومين طبيعية وبتعدي لوحدها. الأكل العادي ينفع بعد ساعة، والقهوة والشاي بعد يوم.",
         faq=[("كل قد إيه أعيد التنظيف؟", "كل ٦ شهور للحالات العادية، وكل ٣–٤ شهور لو اللثة بتلتهب بسرعة أو بتشربي سجاير."),
              ("بيوجع؟", "معظم الحالات مش بتحتاج تخدير. لو اللثة ملتهبة بنستخدم جل مخدر، وبنقسم الجلسة لو حسيتي بأي إزعاج.")]),
    dict(slug="hashw", name="حشو تجميلي", short="حشو كومبوزيت بلون السن، بيوقف التسوس ويحافظ على شكل الضرس.",
         price="من ٧٠٠ ج.م", dur="٣٠–٥٠ دقيقة", img="clinic-detail",
         alt="طبيب بيقيس حشوة على نموذج أسنان",
         lead="الحشو القديم الفضي بيكسر السن على المدى الطويل. الكومبوزيت بيلزق في السن وبيرجع له شكله ولونه، وبيتعمل في جلسة واحدة.",
         why=["نقطة سوداء أو تجويف واضح في الضرس",
              "ألم عند الأكل الحلو أو البارد",
              "حشو قديم مكسور أو حافته مرتفعة",
              "سن مكسور من غير ألم"],
         steps=["تخدير موضعي وتنظيف التسوس بالكامل.",
                "اختيار درجة اللون اللي تطابق سنك.",
                "وضع الكومبوزيت طبقات وتبييض كل طبقة بالضوء.",
                "تشكيل السطح وضبط الإطباق، وتلميع نهائي."],
         after="الأكل بعد ما يروح التخدير (ساعتين تقريباً). ممكن حساسية خفيفة أسبوع، وبتقل يوم بعد يوم.",
         faq=[("الحشو بيقع؟", "لو اتعمل صح وطبقاته اتظبطت، بيعيش سنين. المشكلة بتيجي من تسوس جديد على الحافة، وده بيتمنع بالتنظيف والفحص."),
              ("بيتكلف كام لو أكتر من سن؟", "بنحسبه بالسن وبعدد الأسطح، والسعر بيتكتب في الخطة قبل الجلسة.")]),
    dict(slug="asab", name="علاج عصب", short="لما التسوس يوصل للعصب: تنظيف القنوات وحشوها، والسن بيفضل في مكانه.",
         price="من ١,٥٠٠ ج.م", dur="٦٠–٩٠ دقيقة", img="clinic-suite",
         alt="غرفة علاج أسنان مجهزة لعلاج العصب",
         lead="وجع العصب مش لازم يخلص بخلع. تنظيف القنوات وحشوها بيحافظ على السن الطبيعي، وده أحسن من أي تركيبة بتحل مكانه.",
         why=["وجع نايم أو مستمر، خصوصاً بالليل",
              "ألم بيفضل بعد ما الأكل البارد يروح",
              "تورم في اللثة حوالين سن معين",
              "كسر في سن معمول له حشو كبير"],
         steps=["أشعة لتحديد شكل القنوات وعددها.",
                "تخدير وعزل السن عشان يبقى جاف ومعقم.",
                "تنظيف القنوات وتوسيعها بالمبارد، وغسل بمحلول مطهر.",
                "حشو القنوات ووضع حشو مؤقت، وبعدها التركيبة أو الحشو النهائي."],
         after="ألم خفيف أول ٤٨ ساعة طبيعي، وبياخد مسكن عادي. مضغ السن ده بيتأجل لحد ما التركيبة النهائية تتعمل.",
         faq=[("الجلسة بتخلص في مرة؟", "معظم الحالات في جلسة واحدة، وبعض الحالات (عصب ملتهب أو قناة ضيقة) بتحتاج جلستين."),
              ("السن بيفضل حي؟", "السن بيفضل في مكانه وبيشتغل عادي، بس بيبقى أخف من غيره، عشان كده بننصح بتركيبة تحميه لو الحشو كبير.")]),
    dict(slug="tabyid", name="تبييض بالليزر", short="جلسة تبييض في العيادة مع درجات للبيت، بفرق واضح في اللون من أول أسبوع.",
         price="٤,٠٠٠ ج.م", dur="٦٠–٧٥ دقيقة", img="clinic-reception",
         alt="استقبال العيادة قبل جلسة التبييض",
         lead="التبييض مش بيغيّر لون السن الأصلي، بيشيل التصبغات اللي عليه. عشان كده بنعمل تنظيف قبلها، وبنقولك النتيجة المتوقعة بصراحة قبل ما تبدأي.",
         why=["تصبغات من الشاي والقهوة",
              "لون أصفر عام مش بيروح بالتنظيف",
              "قبل مناسبة أو فرح",
              "بعد التقويم، لما التصبغات بتظهر أكتر"],
         steps=["تنظيف وتلميع قبل الجلسة.",
                "قياس درجة اللون الحالية وتصويرها للمقارنة.",
                "وضع الجل المبيّض وتفعيله بالليزر على دورات.",
                "درجات تبييض للبيت للاستخدام أسبوع، وتثبيت النتيجة."],
         after="تجنّب الأكل الملوّن (شاي، قهوة، كركم، صوص طماطم) ٤٨ ساعة. حساسية مؤقتة أسبوع بتقل بالمعجون المخصص.",
         faq=[("النتيجة بتعيش قد إيه؟", "من سنة لسنتين حسب الأكل والشرب. درجات البيت بتستخدميها كل ٦ شهور للصيانة."),
              ("التبييض بيضر المينا؟", "بالبروتوكول الصح والجل بتركيز مناسب، مفيش ضرر دائم. بنمنعه للحوامل وللأسنان اللي فيها تسوس غير معالج.")]),
    dict(slug="zirkon", name="تركيبات زيركون", short="تلبيسة أو جسر زيركون بيفتح شكل السن، بيتفصّل على مقاس حالتك.",
         price="من ٤,٥٠٠ ج.م", dur="زيارتين", img="clinic-xray",
         alt="جهاز أشعة بانورامية في العيادة",
         lead="الزيركون مادة قوية وخفيفة وبلون قريب من السن الطبيعي. بنستخدمها لما السن يكون اتكسر أو اتعمل له عصب ومحتاج حماية.",
         why=["سن مكسور أو متآكل",
              "سن بعد علاج عصب بحشو كبير",
              "فراغ في الأسنان الأمامية محتاج جسر",
              "تغيير تركيبة قديمة معدنية"],
         steps=["تجهيز السن وأخذ مقاس دقيق بالسكانر.",
                "تركيبة مؤقتة في نفس الزيارة.",
                "تفصيل التركيبة النهائية في المعمل (٥–٧ أيام).",
                "تجربة وتعديل الإطباق واللون، ولصق نهائي."],
         after="أسبوع تأقلم على العض. لو حسيتي بارتفاع بسيط، بنعدله في زيارة قصيرة ببلاش.",
         faq=[("بتفرق عن التركيبة المعدنية إيه؟", "مفيش خط رمادي عند اللثة، واللون بيبقى أقرب للسن، والوزن أخف."),
              ("الضمان؟", "سنتين على التركيبة نفسها، بشرط الفحص كل ٦ شهور والتنظيف المنتظم.")]),
    dict(slug="ziraa", name="زراعة أسنان", short="زرعة تيتانيوم بتحل مكان جذر السن، والتركيبة فوقها بتشتغل زي السن.",
         price="من ١٢,٠٠٠ ج.م", dur="٣–٦ شهور للخطة كاملة", img="clinic-room",
         alt="غرفة العلاج المجهزة للزراعة",
         lead="الزراعة مش عملية كبيرة زي ما بيتقال. هي جلسة قصيرة تحت تخدير موضعي، وبعدها فترة التئام العضم، وبعدها التركيبة. اللي بيطول هو الانتظار، مش الجلسة.",
         why=["سن مفقود ومحتاجة تعويض ثابت",
              "طقم متحرك مش مرتاحة معاه",
              "ضرس اتخلع ومحتاجة تحافظ على العضم",
              "جسر بيأثر على الأسنان المجاورة"],
         steps=["أشعة مقطعية وتقييم العضم وكثافته.",
                "خطة مكتوبة بالمراحل والتكلفة والتقسيط.",
                "جلسة الزرع تحت تخدير موضعي (٤٥–٦٠ دقيقة).",
                "التركيبة النهائية بعد التئام العضم، مع متابعة في النص."],
         after="كمادات باردة أول ٢٤ ساعة، أكل لين أسبوع، وغسول مطهر. مضغ على الناحية التانية لحد المتابعة.",
         faq=[("التقسيط؟", "على ٣ دفعات: الزرع، التركيبة، والمتابعة. التفاصيل بتتكتب في الخطة."),
              ("بتفشل؟", "نسبة النجاح عالية لو العضم واللثة حالتهم كويسة والمريض بياخد باله من النظافة. بنقولك لو حالتك فيها عوامل خطر قبل ما تبدأي.")]),
    dict(slug="taqwim", name="تقويم أسنان", short="تقويم معدني أو شفاف، بخطة رقمية وتوقيت متوقع للعلاج.",
         price="من ١٨,٠٠٠ ج.م", dur="١٢–٢٤ شهر", img="clinic-waiting",
         alt="صالة انتظار العيادة",
         lead="التقويم مش بس ترتيب أسنان. بنظبط الإطباق عشان المضغ يبقى صح والمفصل ما يتعبش. قبل ما نبدأ، بنوريك صور وقياسات وتوقيت متوقع.",
         why=["أسنان متراكبة أو مسافات بينها",
              "عضّة مقلوبة أو إطباق مش مظبوط",
              "صداع أو طقطقة في مفصل الفك",
              "تراكم الجير بسبب التراكب"],
         steps=["أشعة وقياسات وصور للوجه والفم.",
                "اختيار النوع: معدني أو شفاف، بحسب الحالة والميزانية.",
                "تركيب التقويم وتعليمات النظافة.",
                "متابعة كل ٤–٦ أسابيع، وتعديل الخطة لو الحالة اتغيرت."],
         after="ألم خفيف ٣–٤ أيام بعد كل تعديل طبيعي. الأكل بيتقطع قطع صغيرة، والتنظيف بياخد وقت أطول بالفرشاة المخصصة والخيط.",
         faq=[("الشفاف بيشتغل زي المعدني؟", "في حالات كتير أيوه، وفي حالات معقدة المعدني أدق. القرار بيبقى بعد الأشعة مش قبلها."),
              ("السعر شامل المتابعة؟", "أيوه، شامل المتابعة والصور والتعديلات. أي إضافة (زي التقويم بعد الجراحة) بتتكتب قبلها.")]),
]

DOCTORS = [
    dict(slug="sara-abdelrahman", name="د. سارة عبد الرحمن", role="تقويم أسنان · ٩ سنوات خبرة", img="doc-sara",
         alt="د. سارة عبد الرحمن، أخصائية تقويم أسنان",
         years="٩", cases="٦٤٠",
         lead="أخصائية تقويم أسنان، بتشتغل على حالات التقويم المعدني والشفاف للكبار والأطفال، وبتفضّل تبدأ بخطة رقمية بدل التقدير بالعين.",
         body=["ماجستير تقويم الأسنان من جامعة عين شمس، وبتشتغل في العيادة من ٢٠١٨. الحالات اللي بتحبها أكتر هي الحالات اللي فاتت على أطباء كتير بدون خطة واضحة.",
               "بتقيس كل حالة بالسكانر وتوري المريض المحاكاة قبل ما يبدأ، عشان يعرف شكل النتيجة والوقت المتوقع قبل ما يدفع أي حاجة.",
               "مع الأطفال بتشتغل بأسلوب تدريجي: أول زيارة تعريف بس، من غير أي إجراء، عشان الطفل يرجع تاني وهو مطمن."],
         focus=["تقويم شفاف للكبار", "تقويم معدني", "حالات تراكب شديدة", "تقويم قبل الزراعة"]),
    dict(slug="mohamed-elshazly", name="د. محمد الشاذلي", role="زراعة وجراحة فم · ١٢ سنة خبرة", img="doc-mohamed",
         alt="د. محمد الشاذلي، أخصائي زراعة وجراحة فم",
         years="١٢", cases="١,١٨٠",
         lead="عضو الجمعية المصرية لجراحة الفم. بيعمل الزراعات والجراحات الصغيرة، وبيشرح كل خطوة قبلها بالصور، لأن نص راحة المريض بتيجي من إنه فاهم.",
         body=["اتدرّب على الزراعة الفورية والزراعة التقليدية، وبيشتغل بأكثر من نظام زرع معتمد. بيقول إن أهم قرار في الزراعة هو تقييم العضم قبلها، مش الزرعة نفسها.",
               "بيعمل جراحات ضروس العقل والجراحات الصغيرة تحت تخدير موضعي، وبيفضّل يخلص الحالة في أقل عدد جلسات ممكن.",
               "متابعة ما بعد الزرع عنده على واتساب: صور في الأسبوع الأول، وزيارة في نهاية الشهر الأول."],
         focus=["زراعة سن واحد", "زراعة أكتر من سن", "خلع ضرس العقل", "جراحات اللثة البسيطة"]),
    dict(slug="neha-fathy", name="د. نهى فتحي", role="أسنان أطفال · ٧ سنوات خبرة", img="doc-neha",
         alt="د. نهى فتحي، طبيبة أسنان أطفال",
         years="٧", cases="٩٣٠",
         lead="بتشتغل مع الأطفال من سن ٣ سنين، وبتستخدم أسلوب «قول، اوريني، اعمل» عشان الطفل يطمن قبل أي إجراء. الزيارة الأولى عندها تعريف بس، من غير علاج.",
         body=["خبرتها في التعامل مع الأطفال الخايفين من الدكتور، والحالات اللي بتوصلها بعد تجربة سيئة في مكان تاني. بتقعد مع الطفل قبل ما تلمس أي حاجة.",
               "بتعمل الحشوات والأسطح الواقية وعلاج العصب اللبني، وبتشتغل مع الأهل على خطة وقاية بدل تكرار التسوس.",
               "بتنصح الأم بزيارة أولى في سن سنة، لأن المشكلة اللي بتتشاف بدري بتتحل في جلسة واحدة."],
         focus=["زيارة تعريفية للأطفال", "حشو الأسنان اللبنية", "سطح واقي", "وقاية وتغذية"]),
]

REVIEWS = [
    ("م", "منة ح.", "مدينة نصر", "كنت خايفة من العصب جدًا. د. محمد قعد يشرحلي كل خطوة، والجلسة خلصت من غير أي وجع تقريبًا. أول مرة أخرج من عيادة أسنان مرتاحة."),
    ("أ", "أحمد ص.", "مصر الجديدة", "أخدت بنتي عند د. نهى وهي كانت بتعيط في العربية. خلصت الحشو وهي بتضحك. بجد مش عارفة إزاي عملتها."),
    ("ر", "رنا ع.", "العباسية", "الأسعار مكتوبة وواضحة، وده اللي خلاني أكمّل التقويم عندهم. الميعاد بيمشي بالدقيقة، وده نادر."),
]

PRICES = [
    ("كشف وتشخيص", "بيتخصم من أول جلسة علاج", "٢٠٠ ج.م"),
    ("كشف أطفال", "", "٣٠٠ ج.م"),
    ("تنظيف وتلميع", "الفك بالكامل", "٩٠٠ ج.م"),
    ("حشو كومبوزيت", "حسب عدد الأسطح", "من ٧٠٠ ج.م"),
    ("علاج عصب", "بيختلف حسب عدد الجذور", "من ١,٥٠٠ ج.م"),
    ("تبييض بالليزر", "مع درجات تبييض للبيت", "٤,٠٠٠ ج.م"),
    ("تركيبة زيركون", "للسن الواحد", "من ٤,٥٠٠ ج.م"),
    ("زراعة سن", "زرعة + تركيبة، تقسيط على ٣ دفعات", "من ١٢,٠٠٠ ج.م"),
    ("تقويم معدني", "شامل المتابعة والصور", "من ١٨,٠٠٠ ج.م"),
    ("تقويم شفاف", "خطة وعلبة تقويمات", "من ٣٢,٠٠٠ ج.م"),
]

GALLERY = [
    ("clinic-treatment", "جلسة كشف — الأشعة والخطة المكتوبة بتتعمل في نفس الزيارة", "طبيب أسنان بيعالج مريض تحت إضاءة الغرفة", "g-wide"),
    ("clinic-room", "غرفة العلاج — كرسي وأجهزة لكل غرفة، ومساحة فاضية حوالين المريض", "غرفة علاج بأجهزة حديثة وكرسي أسنان", ""),
    ("clinic-tools", "الأدوات بتتحفظ في أكياس مقفولة وبتتفتح قدام المريض", "أدوات أسنان معقمة وقفازات", ""),
    ("clinic-reception", "الاستقبال — الحجز بالميعاد، ومتوسط الانتظار ٧ دقايق", "استقبال العيادة", ""),
    ("clinic-suite", "غرفة تانية مجهزة لعلاج العصب والتركيبات", "غرفة علاج أسنان ثانية", ""),
    ("clinic-xray", "جهاز الأشعة البانورامية — بنقرا النتيجة قدامك على الشاشة", "جهاز أشعة بانورامية للأسنان", ""),
    ("clinic-waiting", "صالة الانتظار — هادية، وفيها نت ومياه", "صالة انتظار العيادة بكراسي مريحة", ""),
    ("clinic-detail", "كل تركيبة بتتقاس على نموذج قبل ما تتعمل", "طبيب بيقيس حشوة على نموذج أسنان", ""),
    ("clinic-sterile", "غرفة التعقيم — كل مجموعة أدوات ليها دورة مسجلة", "أدوات معقمة على صينية في غرفة التعقيم", ""),
    ("clinic-instruments", "الأدوات بتتجهز على صينية قبل كل جلسة", "صينية أدوات أسنان مجهزة للجلسة", ""),
    ("clinic-kids", "غرفة الأطفال — الزيارة الأولى تعريف بس، من غير علاج", "طفلة بتضحك على كرسي الأسنان", ""),
    ("clinic-kids2", "د. نهى بتشرح للطفل قبل أي إجراء", "طبيبة أسنان بتكشف على طفلة", ""),
]

# ---------------- components ----------------
def hero(eyebrow, h1, lead, acts, proof, risks=None, figure=None, meta=None):
    a = "".join(acts)
    r = ""
    if risks:
        r = '<ul class="risk">' + "".join(f"<li>{x}</li>" for x in risks) + "</ul>"
    m = ""
    if meta:
        m = '<div class="meta">' + "".join(f"<span>{x}</span>" for x in meta) + "</div>"
    fig = f"<figure>{figure}</figure>" if figure else ""
    return f"""<section class="p-hero"><div class="wrap"><div class="grid">
<div>
<p class="eyebrow">{eyebrow}</p>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="acts">{a}</div>
<p class="proof">{proof}</p>
{r}{m}
</div>
{fig}
</div></div></section>"""

def seccTA(text, href, label="احجزي موعد"):
    return f'<div class="seccTA"><p>{text}</p><a class="btn btn-primary btn-sm" href="{href}">{label}</a></div>'

def endcta(title="الخطوة الجاية بسيطة", text="اختاري ميعاد من صفحة الحجز، أو ابعتي على واتساب لو عندك سؤال قبل ما تحجزي. الكشف بيتخصم من أول جلسة علاج.", depth=0, book="book/"):
    r = "" if book.startswith("http") else rel("", depth)
    return f"""<section class="endcta"><div class="wrap inner">
<div>
<h2>{title}</h2>
<p>{text}</p>
<ul class="risk"><li>رد على واتساب في نفس اليوم</li><li>خطة وسعر مكتوب قبل العلاج</li><li>الكشف بيتخصم من أول جلسة</li></ul>
</div>
<div class="acts">
<a class="btn btn-primary" href="{r}{book}">احجزي موعد</a>
<a class="btn btn-ghost" href="https://wa.me/201000000000" rel="noopener">اسألي على واتساب</a>
</div>
</div></section>"""

def stats_band():
    items = [("12", "١٢", "سنة خبرة في مدينة نصر"), ("4800", "٤,٨٠٠", "حالة اتعالجت في العيادة"),
             ("4.9", "٤.٩", "تقييم جوجل من ٣١٢ مراجعة"), ("7", "٧", "دقايق متوسط الانتظار")]
    cells = "".join(
        f'<div class="stat"><b class="num" data-count="{v}" data-final="{a}">{a}</b><span>{lab}</span></div>'
        for v, a, lab in items)
    return '<section class="stats"><div class="wrap"><div class="grid">' + cells + '</div></div></section>'

# ---------------- pages ----------------
def svc_cards(limit=None, depth=0):
    out = []
    for s in (SERVICES[:limit] if limit else SERVICES):
        out.append(f"""<a class="svc" href="{rel('',depth)}services/{s['slug']}/">
  <h3>{s['name']}</h3>
  <p>{s['short']}</p>
  <div class="pr"><span>{s['dur']}</span><b>{s['price']}</b></div>
  <span class="more">تفاصيل الخدمة ←</span>
</a>""")
    return '<div class="svcgrid">' + "".join(out) + "</div>"

def doc_cards(depth=0):
    out = []
    for d in DOCTORS:
        out.append(f"""<a class="doc" href="{rel('',depth)}team/{d['slug']}/">
  <div class="port">{img(d['img'], d['alt'], '(max-width:719px) 92vw, 30vw', depth, w=700, h=875)}</div>
  <div class="dbody"><h3>{d['name']}</h3><div class="role">{d['role']}</div></div>
</a>""")
    return '<div class="team">' + "".join(out) + "</div>"

def price_rows(items):
    return "".join(f'<div class="row"><span>{n}{f"<small>{s}</small>" if s else ""}</span><b>{p}</b></div>' for n, s, p in items)

def build_home():
    depth = 0
    body = hero(
        "عيادة أسنان · مدينة نصر، القاهرة",
        "أسنان سليمة، وسعر مكتوب قبل ما نبدأ.",
        "عيادة بريق للأسنان في مدينة نصر: كشف وتشخيص، تنظيف، حشو، علاج عصب، تقويم، زراعة وتركيبات. كل جلسة بسعرها في خطة مكتوبة تاخديها معاك.",
        [f'<a class="btn btn-primary" href="book/">احجزي موعد</a>',
         f'<a class="btn btn-ghost" href="prices/">شوفي الأسعار</a>'],
        "٤.٩ من ٥ على جوجل · ٣١٢ مراجعة · ٤,٨٠٠ حالة من ٢٠١٤",
        ["خطة وسعر مكتوب قبل أي علاج", "الكشف بيتخصم من أول جلسة", "رد على واتساب في نفس اليوم"],
        img("clinic-dentist", "طبيبة أسنان بتشتغل على مريض في غرفة العلاج بالعيادة", "(max-width:859px) 92vw, 42vw", depth, lazy=False))
    body += stats_band()
    body += f"""<section class="band" id="services"><div class="wrap">
<div class="sec-head reveal"><div class="eyebrow">الخدمات</div><h2>٨ خدمات، وكل واحدة بسعرها</h2>
<p>كل خدمة ليها صفحة فيها الخطوات، مدة الجلسة، والسعر. مفيش «على حسب الحالة» غير لما الحالة فعلًا مختلفة.</p></div>
{svc_cards(depth=depth)}
{seccTA("مش متأكدة إيه اللي محتاجاه؟ ابدئي بكشف، وهنقولك بالظبط.", "book/", "احجزي كشف")}
</div></section>"""

    # gallery teaser
    g = GALLERY[:3]
    figs = "".join(f'<figure class="{"g-wide" if i==0 else ""}">{img(n, a, "(max-width:719px) 92vw, 40vw", depth)}<figcaption>{c}</figcaption></figure>' for i, (n, c, a, cl) in enumerate(g))
    body += f"""<section class="band tint"><div class="wrap">
<div class="sec-head reveal"><div class="eyebrow">من جوه العيادة</div><h2>شوفي المكان قبل ما تيجي</h2>
<p>صور مرجعية بتوضح شكل غرف العلاج والمعدات في التصميم.</p></div>
<div class="gal reveal">{figs}</div>
{seccTA("الصور كلها في صفحة واحدة، بحجم كبير.", "gallery/", "شوفي كل الصور")}
</div></section>"""

    body += f"""<section class="band" id="why"><div class="wrap">
<div class="sec-head reveal"><div class="eyebrow">ليه بريق</div><h2>تلات حاجات بتفرق فعلاً</h2></div>
<div class="why">
<div class="why-card reveal"><div class="big">01</div><h3>السعر قبل العلاج</h3><p>بتاخدي خطة مكتوبة بكل جلسة وسعرها قبل ما نلمس سنّك. أي إضافة بتتكتب وتتأكد معاك الأول.</p></div>
<div class="why-card reveal"><div class="big">02</div><h3>ميعاد في ميعاده</h3><p>الحجز بنظام الميعاد المحدد، مش دور. متوسط الانتظار عندنا ٧ دقايق في آخر ٣ شهور.</p></div>
<div class="why-card reveal"><div class="big">03</div><h3>تعقيم مش سريع</h3><p>كل مجموعة أدوات ليها دورة تعقيم مسجلة، والأكياس بتتفتح قدام المريض. تقدر تطلب تشوف غرفة التعقيم.</p></div>
</div>
{seccTA("أي سؤال عن التعقيم أو الخطة؟ اسألي قبل الحجز.", "contact/", "اتكلمي معانا")}
</div></section>"""

    body += f"""<section class="band tint" id="prices"><div class="wrap">
<div class="sec-head reveal"><div class="eyebrow">الأسعار</div><h2>أسعار معلنة، مش «على حسب الحالة»</h2>
<p>دي أسعار الخدمات الأكثر طلبًا. الحالة اللي محتاجة أكتر من كده بتاخد عرض مكتوب بعد الكشف.</p></div>
<div class="ptable reveal">{price_rows(PRICES[:6])}</div>
{seccTA("جدول الأسعار الكامل، وشامل إيه وبيتكرر كل قد إيه.", "prices/", "شوفي كل الأسعار")}
</div></section>"""

    body += f"""<section class="band" id="team"><div class="wrap">
<div class="sec-head reveal"><div class="eyebrow">الأطباء</div><h2>اللي هتشوفهم في العيادة</h2>
<p>كل حالة بيقودها طبيب واحد من الكشف لحد المتابعة، عشان محدش يبدأ من الصفر كل زيارة.</p></div>
{doc_cards(depth)}
{seccTA("كل طبيب ليه صفحة فيها خبرته وحالاته.", "team/", "تعرّفي على الفريق")}
</div></section>"""

    quotes = "".join(f'<article class="quote reveal"><div class="stars">★★★★★</div><p>"{t}"</p><div class="who"><i>{i}</i>{n} · {a}</div></article>' for i, n, a, t in REVIEWS)
    body += f"""<section class="band dark"><div class="wrap">
<div class="sec-head reveal"><div class="eyebrow">كلام المرضى</div><h2>أمثلة لتقييمات المرضى</h2></div>
<div class="quotes">{quotes}</div>
</div></section>"""

    body += f"""<section class="band tint" id="visit"><div class="wrap"><div class="split">
<div class="reveal">
<div class="eyebrow">الزيارة</div>
<h2>العيادة في مدينة نصر، والدور الأرضي</h2>
<p class="muted" style="margin-top:10px">{ADDR}. في مواقف في الشارع الجانبي، والدور الأرضي عشان مفيش سلالم.</p>
<div class="hours" style="margin-top:18px">
<div class="hrow"><span>السبت – الخميس</span><b>١٠ص – ٩م</b></div>
<div class="hrow"><span>الجمعة</span><b>مقفول</b></div>
<div class="hrow"><span>الحجز</span><b>بالميعاد · واتساب أو تليفون</b></div>
</div>
<p style="margin-top:16px"><a class="btn btn-ghost btn-sm" href="https://maps.google.com/?q=Mostafa+El+Nahas+St+Nasr+City+Cairo" target="_blank" rel="noopener">افتحي الموقع على الخريطة</a></p>
</div>
<div class="fig reveal">{img("clinic-waiting", "صالة انتظار العيادة", "(max-width:859px) 92vw, 46vw", depth)}</div>
</div>
{seccTA("العيادة بتستقبل حالات جديدة كل يوم من ١٠ص.", "book/", "احجزي ميعاد")}
</div></section>"""

    body += endcta(depth=depth)
    return page("", "عيادة بريق للأسنان — مدينة نصر، القاهرة | أسعار مكتوبة وحجز في دقيقة",
                "عيادة أسنان في مدينة نصر: كشف وتشخيص، تنظيف، حشو، عصب، تقويم، زراعة وتركيبات. أسعار معلنة قبل العلاج وحجز أونلاين.", depth, body)


def build_services_index():
    depth = 1
    body = hero("الخدمات", "كل خدمة، وكل سعر، في صفحة لوحدها.",
                "اختاري الخدمة اللي تهمك، وهتلاقي فيها الخطوات، مدة الجلسة، السعر، وإمتى تحتاجيها. لو مش متأكدة، ابدئي بكشف.",
                ['<a class="btn btn-primary" href="../book/">احجزي موعد</a>',
                 '<a class="btn btn-ghost" href="../prices/">جدول الأسعار</a>'],
                "٨ خدمات · أسعار معلنة · خطة مكتوبة قبل العلاج",
                ["الكشف بيتخصم من أول جلسة", "أسعار ثابتة ٣ شهور", "رد على واتساب في نفس اليوم"])
    body += f'<section class="band"><div class="wrap">{svc_cards(depth=depth)}{seccTA("مش عارفة تبدأي منين؟ كشف ٢٠٠ ج.م بيحدد كل حاجة.", "../book/", "احجزي كشف")}</div></section>'
    body += endcta(depth=depth)
    return page("services/", "الخدمات والأسعار | عيادة بريق للأسنان",
                "خدمات عيادة بريق: كشف، تنظيف، حشو تجميلي، علاج عصب، تبييض، زيركون، زراعة وتقويم. سعر ومدة كل خدمة مكتوبين.", depth, body,
                trail=[("الخدمات", "")])


def build_service_page(s):
    depth = 2
    why = "".join(f"<li>{x}</li>" for x in s["why"])
    steps = "".join(f"<li>{x}</li>" for x in s["steps"])
    faqs = "".join('<details open><summary>%s</summary><p>%s</p></details>' % (q, a) if i == 0
                   else '<details><summary>%s</summary><p>%s</p></details>' % (q, a)
                   for i, (q, a) in enumerate(s["faq"]))
    body = hero(s["name"], f'{s["name"]} — {s["short"]}',
                s["lead"],
                ['<a class="btn btn-primary" href="../../book/">احجزي موعد</a>',
                 '<a class="btn btn-ghost" href="https://wa.me/201000000000" rel="noopener">اسألي على واتساب</a>'],
                f'السعر: <b>{s["price"]}</b> · المدة: <b>{s["dur"]}</b> · ٤.٩ من ٥ على جوجل',
                ["الكشف بيتخصم من أول جلسة", "خطة مكتوبة قبل ما نبدأ", "تقسيط على دفعات للحالات الكبيرة"],
                img(s["img"], s["alt"], "(max-width:859px) 92vw, 40vw", depth))
    body += f"""<section class="band"><div class="wrap"><div class="split">
<div class="prose reveal">
<h2>إمتى تحتاجي الخدمة دي؟</h2>
<ul>{why}</ul>
<h3>الجلسة بتمشي إزاي</h3>
<ol class="steps">{steps}</ol>
<h3>بعد الجلسة</h3>
<p>{s["after"]}</p>
</div>
<div class="reveal">
<div class="ptable">
<div class="row"><span>السعر<small>بيتأكد في الخطة المكتوبة قبل الجلسة</small></span><b>{s["price"]}</b></div>
<div class="row"><span>المدة</span><b>{s["dur"]}</b></div>
<div class="row"><span>الكشف</span><b>٢٠٠ ج.م</b></div>
<div class="row"><span>الدفع</span><b>بعد الجلسة</b></div>
</div>
<div class="faqs" style="margin-top:18px">{faqs}</div>
<p style="margin-top:16px"><a class="btn btn-primary" href="../../book/">احجزي {s["name"]}</a></p>
</div>
</div>
{seccTA("السعر ده للحالات العادية. لو حالتك مختلفة، بنقولك قبل الجلسة مش بعدها.", "../../book/", "احجزي موعد")}
</div></section>"""
    body += endcta(depth=depth)
    return page(f"services/{s['slug']}/", f"{s['name']} في مدينة نصر — {s['price']} | عيادة بريق",
                f"{s['short']} في عيادة بريق للأسنان، مدينة نصر. السعر {s['price']}، المدة {s['dur']}، وخطة مكتوبة قبل العلاج.", depth, body,
                trail=[("الخدمات", "services/"), (s["name"], "")], og_img=f"assets/img/{s['img']}-1200.jpg")

def build_team_index():
    depth = 1
    body = hero("الأطباء", "٣ أطباء، كل واحد مسؤول عن حالاته من أول زيارة.",
                "الفريق بيغطي التقويم، الزراعة والجراحة، وأسنان الأطفال. كل طبيب ليه صفحة فيها خبرته، عدد الحالات اللي عملها، والحالات اللي بيتخصص فيها.",
                ['<a class="btn btn-primary" href="../book/">احجزي مع طبيب معيّن</a>',
                 '<a class="btn btn-ghost" href="../about/">عن العيادة</a>'],
                "١٢ سنة خبرة في أقدم طبيب · ٢,٧٥٠ حالة في الفريق",
                ["كل حالة بيقودها طبيب واحد", "متابعة على واتساب بعد الجلسة"])
    body += f'<section class="band"><div class="wrap">{doc_cards(depth)}</div></section>'
    body += endcta(depth=depth)
    return page("team/", "الأطباء | عيادة بريق للأسنان، مدينة نصر",
                "فريق عيادة بريق: د. سارة عبد الرحمن للتقويم، د. محمد الشاذلي للزراعة والجراحة، د. نهى فتحي لأسنان الأطفال.", depth, body,
                trail=[("الأطباء", "")])


def build_doctor_page(d):
    depth = 2
    focus = "".join(f"<li>{x}</li>" for x in d["focus"])
    paras = "".join(f"<p>{p}</p>" for p in d["body"])
    body = hero(d["role"].split("·")[0].strip(), d["name"],
                d["lead"],
                ['<a class="btn btn-primary" href="../../book/">احجزي مع {0}</a>'.format(d["name"].split("د. ")[1]),
                 '<a class="btn btn-ghost" href="https://wa.me/201000000000" rel="noopener">اسألي على واتساب</a>'],
                f'<b>{d["years"]}</b> سنة خبرة · <b>{d["cases"]}</b> حالة · ٤.٩ من ٥ على جوجل',
                ["متابعة على واتساب بعد الجلسة", "خطة مكتوبة قبل العلاج"],
                img(d["img"], d["alt"], "(max-width:859px) 92vw, 38vw", depth, w=700, h=875))
    body += f"""<section class="band"><div class="wrap"><div class="split">
<div class="prose reveal">{paras}
<h3>بيتخصص في</h3><ul>{focus}</ul>
</div>
<div class="reveal">
<div class="ptable">
<div class="row"><span>سنين الخبرة</span><b>{d["years"]}</b></div>
<div class="row"><span>حالات في العيادة</span><b>{d["cases"]}</b></div>
<div class="row"><span>الكشف معاه</span><b>٢٠٠ ج.م</b></div>
<div class="row"><span>أيام العمل</span><b>٤ أيام في الأسبوع</b></div>
</div>
<p style="margin-top:16px"><a class="btn btn-primary" href="../../book/">احجزي موعد</a></p>
<p class="muted" style="font-size:.82rem;margin-top:10px">لو محتاجة طبيب معيّن، اكتبي اسمه في الملاحظات وهنظبط الميعاد عليه.</p>
</div>
</div>
{seccTA("الحجز بيتم على أول ميعاد متاح مع الطبيب اللي تختاريه.", "../../book/", "احجزي موعد")}
</div></section>"""
    body += endcta(depth=depth)
    return page(f"team/{d['slug']}/", f"{d['name']} — {d['role']} | عيادة بريق",
                f"{d['name']}، {d['role']} في عيادة بريق للأسنان بمدينة نصر. {d['years']} سنة خبرة و{d['cases']} حالة.", depth, body,
                trail=[("الأطباء", "team/"), (d["name"], "")], og_img=f"assets/img/{d['img']}-700.jpg")


def build_prices():
    depth = 1
    body = hero("الأسعار", "كل سعر مكتوب، ومفيش رقم بيتغير بعد الجلسة.",
                "دي أسعار العيادة للخدمات الأكثر طلبًا، بالجنيه المصري، وسارية ٣ شهور من تاريخ آخر تحديث. الحالة اللي محتاجة أكتر من كده بتاخد عرض مكتوب بعد الكشف.",
                ['<a class="btn btn-primary" href="../book/">احجزي موعد</a>',
                 '<a class="btn btn-ghost" href="../services/">تفاصيل كل خدمة</a>'],
                "آخر تحديث للأسعار: ديسمبر ٢٠٢٦ · الكشف بيتخصم من أول جلسة",
                ["مفيش رسوم كشف مخفية", "الدفع بعد الجلسة", "تقسيط على ٣ دفعات للزراعة والتقويم"])
    body += f'<section class="band"><div class="wrap"><div class="ptable reveal">{price_rows(PRICES)}</div>'
    body += f"""<div class="prose" style="margin-top:26px">
<h3>الأسعار دي بتشمل إيه؟</h3>
<p>سعر الجلسة بيشمل الكشف، التخدير الموضعي، والمواد المستخدمة. الأشعة البانورامية ١٥٠ ج.م لو الحالة محتاجاها، وبتتحدد في الخطة.</p>
<h3>إيه اللي بيتغير السعر؟</h3>
<p>عدد الأسطح في الحشو، عدد الجذور في علاج العصب، ونوع الزرعة أو التركيبة. كل ده بيتحدد بعد الكشف، وبيتكتب في الخطة قبل ما تبدأي — مفيش إضافة بتظهر على الكاشير.</p>
<h3>الدفع والتقسيط</h3>
<p>الدفع بعد الجلسة، كاش أو محفظة إلكترونية. الزراعة والتقويم بينفع يتقسّطوا على ٣ دفعات بدون فوايد: دفعة أولى، دفعة في النص، ودفعة عند التسليم.</p>
</div>
{seccTA("لو عندك تأمين أو شركة، ابعتيلي اسم الجهة قبل الحجز ونتأكد من التغطية.", "../contact/", "اسألي عن التأمين")}
</div></section>"""
    body += endcta(depth=depth)
    return page("prices/", "الأسعار | عيادة بريق للأسنان — أسعار معلنة بالجنيه",
                "جدول أسعار عيادة بريق: كشف ٢٠٠، تنظيف ٩٠٠، حشو من ٧٠٠، عصب من ١٥٠٠، تبييض ٤٠٠٠، زراعة من ١٢٠٠٠، تقويم من ١٨٠٠٠.", depth, body,
                trail=[("الأسعار", "")])


def build_gallery():
    depth = 1
    figs = []
    for i, (n, c, a, cl) in enumerate(GALLERY):
        figs.append(f'<figure class="{cl}" data-full="{rel("",depth)}assets/img/{n}-1200.jpg" data-cap="{c}" tabindex="0" role="button" aria-label="تكبير الصورة: {c}">{img(n, a, "(max-width:719px) 92vw, 40vw", depth)}<figcaption>{c}</figcaption></figure>')
    body = hero("الصور", "معرض صور العيادة التجريبية.",
                "صور من غرف العلاج، الاستقبال، وصالة الانتظار. اضغطي على أي صورة تكبر، وامسكي السهمين للتنقل.",
                ['<a class="btn btn-primary" href="../book/">احجزي موعد</a>',
                 '<a class="btn btn-ghost" href="../contact/">العنوان والمواعيد</a>'],
                "١٢ صورة مرجعية · الأدوات بتتفتح قدام المريض",
                ["زيارة بدون التزام", "الدور الأرضي، مفيش سلالم"])
    body += f'<section class="band"><div class="wrap"><div class="gal reveal">{"".join(figs)}</div>{seccTA("أحسن حاجة إنك تشوفي المكان بنفسك قبل الحجز.", "../book/", "احجزي زيارة")}</div></section>'
    body += endcta(depth=depth)
    return page("gallery/", "صور العيادة | عيادة بريق للأسنان، مدينة نصر",
                "صور من داخل عيادة بريق للأسنان: غرف العلاج، الأدوات المعقمة، الاستقبال وصالة الانتظار.", depth, body,
                trail=[("الصور", "")], og_img="assets/img/clinic-room-1200.jpg")


def build_about():
    depth = 1
    body = hero("عن العيادة", "عيادة صغيرة، بعدد حالات محدود في اليوم.",
                "بريق فتحت في مدينة نصر سنة ٢٠١٤ بطبيبين وغرفتين. لسه بنحجز عدد محدود من الحالات في اليوم، عشان الميعاد يبقى في ميعاده والطبيب يقعد معاك الوقت اللي الحالة محتاجاه.",
                ['<a class="btn btn-primary" href="../book/">احجزي موعد</a>',
                 '<a class="btn btn-ghost" href="../team/">الفريق</a>'],
                "من ٢٠١٤ · ٤,٨٠٠ حالة · ٣ أطباء · ٣ غرف علاج",
                ["خطة مكتوبة قبل العلاج", "تعقيم بدورة مسجلة لكل مجموعة أدوات"])
    body += f"""<section class="band"><div class="wrap"><div class="split">
<div class="prose reveal">
<h2>إحنا مين</h2>
<p>عيادة بريق للأسنان في ٢٧ شارع مصطفى النحاس، مدينة نصر. بدأت سنة ٢٠١٤ كعيادة تخصصية، وفضلت في نفس المكان من يومها — نفس العنوان، ونفس الفكرة: علاج واضح بسعر معروف.</p>
<p>في العيادة ٣ غرف علاج، جهاز أشعة بانورامية، وغرفة تعقيم مستقلة. الأدوات بتتعقم في دورة مسجلة، وكل مجموعة بتتحفظ في كيس مقفول وبيتفتح قدام المريض.</p>
<h3>إيه اللي بنعمله بشكل مختلف</h3>
<ul>
<li>بنكتب خطة قبل العلاج: كل جلسة، سعرها، ومدتها. تقدر تاخدها وتفكر وتيجي تاني.</li>
<li>بنحجز ٨ حالات كشف كحد أقصى في اليوم، عشان مفيش تأخير.</li>
<li>بنبعت نتيجة الأشعة على واتساب في نفس اليوم.</li>
<li>بنقول لو الحالة مش من تخصصنا، ونحوّلها بدل ما نشتغل فيها.</li>
</ul>
<h3>الحالات اللي مش بنستقبلها</h3>
<p>الجراحات الكبيرة اللي محتاجة مستشفى، وحالات التقويم المرتبطة بجراحة الفك. بنحوّلهم لجهة متخصصة وبنشرح السبب.</p>
</div>
<div class="fig reveal">{img("clinic-reception", "استقبال العيادة", "(max-width:859px) 92vw, 46vw", depth)}</div>
</div>
{seccTA("تحبي تشوفي المكان الأول؟ الزيارة مش بتلتزمك بحاجة.", "../gallery/", "شوفي الصور")}
</div></section>"""
    body += endcta(depth=depth)
    return page("about/", "عن العيادة | عيادة بريق للأسنان من ٢٠١٤",
                "عيادة بريق للأسنان في مدينة نصر من ٢٠١٤: ٣ غرف علاج، جهاز أشعة، وغرفة تعقيم مستقلة. خطة وسعر مكتوب قبل أي علاج.", depth, body,
                trail=[("عن العيادة", "")], og_img="assets/img/clinic-reception-1200.jpg")


def build_contact():
    depth = 1
    body = hero("الزيارة والتواصل", "٢٧ شارع مصطفى النحاس، مدينة نصر — الدور الأرضي.",
                "العيادة مفتوحة السبت للخميس من ١٠ص لـ٩م. الحجز بالميعاد، وبنرد على واتساب في نفس اليوم. في مواقف في الشارع الجانبي، والدخول من غير سلالم.",
                ['<a class="btn btn-primary" href="../book/">احجزي موعد</a>',
                 f'<a class="btn btn-ghost" href="tel:{PHONE}">اتصلي {PHONE_TXT}</a>'],
                "متوسط الرد على واتساب: ساعة ونص في مواعيد العمل",
                ["الدور الأرضي، مفيش سلالم", "مواقف في الشارع الجانبي", "ميعاد محدد، مفيش دور"])
    body += f"""<section class="band"><div class="wrap"><div class="split">
<div class="reveal">
<div class="eyebrow">المواعيد</div>
<h2>إمتى تلاقينا</h2>
<div class="hours" style="margin-top:14px">
<div class="hrow"><span>السبت – الخميس</span><b>١٠ص – ٩م</b></div>
<div class="hrow"><span>الجمعة</span><b>مقفول</b></div>
<div class="hrow"><span>الحجز</span><b>بالميعاد</b></div>
<div class="hrow"><span>واتساب</span><b>من ١٠ص لـ٨م</b></div>
</div>
<h3 style="margin-top:24px">إزاي توصلي</h3>
<p class="muted" style="margin-top:8px">من محطة المترو، أقل من ١٠ دقايق بالعربية. من شارع عباس العقاد، ادخلي مصطفى النحاس وامشي حوالي ٦٠٠ متر، العيادة على اليمين بعد البنك.</p>
<p style="margin-top:14px"><a class="btn btn-ghost btn-sm" href="https://maps.google.com/?q=Mostafa+El+Nahas+St+Nasr+City+Cairo" target="_blank" rel="noopener">افتحي على الخريطة</a></p>
</div>
<div class="fig reveal">{img("clinic-waiting", "صالة انتظار العيادة", "(max-width:859px) 92vw, 46vw", depth)}</div>
</div>
{seccTA("لو محتاجة وصول أسهل أو ميعاد بعد الشغل، قولي وهنظبطه.", "../book/", "احجزي موعد")}
</div></section>"""
    body += endcta(depth=depth)
    return page("contact/", "الزيارة والتواصل | عيادة بريق للأسنان، مدينة نصر",
                "عنوان عيادة بريق: ٢٧ شارع مصطفى النحاس، مدينة نصر، الدور الأرضي. السبت–الخميس ١٠ص–٩م. تليفون وواتساب.", depth, body,
                trail=[("الزيارة", "")])


def build_book():
    depth = 1
    services_opts = "".join(f'<option>{s["name"]} — {s["price"]}</option>' for s in SERVICES)
    body = hero("الحجز", "اختاري اليوم والساعة، والطلب بيتبعت على واتساب جاهز.",
                "الحجز مش محتاج مكالمة. اختاري الخدمة واليوم والساعة، اكتبي اسمك ورقمك، والرسالة بتتفتح على واتساب فيها كل حاجة — بنأكدلك الميعاد في نفس اليوم.",
                ['<a class="btn btn-primary" href="#form">احجزي دلوقتي</a>',
                 f'<a class="btn btn-ghost" href="tel:{PHONE}">أو اتصلي {PHONE_TXT}</a>'],
                "تأكيد في نفس اليوم · ٨ حالات كشف كحد أقصى في اليوم",
                ["الكشف ٢٠٠ ج.م وبيتخصم من أول جلسة", "الدفع بعد الجلسة", "إلغاء أو تأجيل من غير رسوم قبل ٢٤ ساعة"])
    body += f"""<section class="band" id="form"><div class="wrap"><div class="split">
<form class="bookform reveal" id="bookform" novalidate>
<div class="eyebrow">الخدمة</div>
<label class="fld"><span>نوع الزيارة</span>
<select name="service">{services_opts}</select></label>
<div class="eyebrow" style="margin-top:18px">اليوم</div>
<div class="dayrow" id="dayrow" role="group" aria-label="اختيار اليوم"></div>
<div class="eyebrow" style="margin-top:18px">الساعة</div>
<div class="slots" id="slots" role="group" aria-label="اختيار الساعة"></div>
<div class="fld"><span>الاسم</span><input name="name" required autocomplete="name" placeholder="اسمك"></div>
<div class="fld"><span>الموبايل</span><input name="phone" required inputmode="tel" autocomplete="tel" placeholder="01xxxxxxxxx"></div>
<label class="fld"><span>ملاحظات (اختياري)</span><textarea name="notes" rows="3" placeholder="أي حاجة تحبي تقوليها قبل الزيارة"></textarea></label>
<button class="btn btn-primary" type="submit">ابعتلي الطلب على واتساب</button>
<p class="fine">الطلب بيوصلك على واتساب وفيه اليوم والساعة والخدمة. الحجز بيتأكد لما نرد عليك.</p>
</form>
<div class="reveal">
<div class="ptable">
<div class="row"><span>الكشف</span><b>٢٠٠ ج.م</b></div>
<div class="row"><span>بيتخصم من أول جلسة علاج</span><b>أيوه</b></div>
<div class="row"><span>الدفع</span><b>بعد الجلسة</b></div>
<div class="row"><span>الإلغاء</span><b>قبل ٢٤ ساعة، بدون رسوم</b></div>
</div>
<p class="muted" style="font-size:.84rem;margin-top:14px">لو حالتك مستعجلة (وجع شديد أو تورم)، اتصلي بدل الحجز الأونلاين وبنحطك في أول ميعاد طارئ.</p>
</div>
</div>
{seccTA("مش لاقية ميعاد مناسب؟ ابعتي على واتساب وهنشوف أقرب بديل.", "https://wa.me/201000000000", "اسألي على واتساب")}
</div></section>"""
    body += endcta(depth=depth)
    return page("book/", "حجز موعد | عيادة بريق للأسنان، مدينة نصر",
                "احجزي ميعاد في عيادة بريق للأسنان: اختاري اليوم والساعة، والطلب بيتبعت على واتساب. تأكيد في نفس اليوم.", depth, body,
                trail=[("الحجز", "")])


def build_404():
    depth = 0
    body = """<section class="p404"><div class="wrap">
<div class="code">٤٠٤</div>
<h1>الصفحة دي مش موجودة</h1>
<p>يمكن اللينك قديم أو فيه غلطة في الحروف. دي الصفحات اللي بتدور عليها غالبًا:</p>
<div class="acts">
<a class="btn btn-primary" href="/bareeq-dental/book/">احجزي موعد</a>
<a class="btn btn-ghost" href="/bareeq-dental/services/">الخدمات</a>
<a class="btn btn-ghost" href="/bareeq-dental/prices/">الأسعار</a>
<a class="btn btn-ghost" href="/bareeq-dental/">الرئيسية</a>
</div>
</div></section>"""
    out = head("الصفحة مش موجودة | عيادة بريق للأسنان", "الصفحة المطلوبة مش موجودة. ارجعي للرئيسية أو احجزي موعد.", "404.html", 0)
    out += topbar("", 0) + header("", 0) + body + footer("", 0)
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
        f.write(out)


def build_sitemap():
    urls = []
    for p in PAGES:
        urls.append(f"<url><loc>{BASE}/{p}</loc><changefreq>monthly</changefreq><priority>{'1.0' if p=='' else '0.7'}</priority></url>")
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(urls) + "</urlset>"
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")


def main():
    for p in ("services", "team", "prices", "gallery", "about", "contact", "book"):
        pass
    build_home()
    build_services_index()
    for s in SERVICES:
        build_service_page(s)
    build_team_index()
    for d in DOCTORS:
        build_doctor_page(d)
    build_prices(); build_gallery(); build_about(); build_contact(); build_book()
    make_journal_safe()
    build_journal_index()
    for a in JOURNAL: build_article(a)
    build_faq()
    build_en()
    build_404()
    build_sitemap()
    print("built %d pages" % (len(PAGES) + 1))


EN_SERVICES = [
    ("Check-up and diagnosis", "Full exam, X-rays when needed, and a written plan with prices.", "EGP 200"),
    ("Scale and polish", "Tartar and staining removed, whole jaw, one visit.", "EGP 900"),
    ("Composite filling", "Tooth-coloured filling that stops decay and keeps the shape.", "from EGP 700"),
    ("Root canal", "Cleaning and sealing the canals so the tooth stays.", "from EGP 1,500"),
    ("Laser whitening", "In-clinic whitening plus trays for home.", "EGP 4,000"),
    ("Zirconia crowns", "A crown or bridge milled for your case.", "from EGP 4,500"),
    ("Dental implants", "Titanium implant with the crown on top, three payments.", "from EGP 12,000"),
    ("Orthodontics", "Metal or clear aligners, planned digitally.", "from EGP 18,000"),
]

def build_en():
    depth = 1
    svc = "".join(f'<a class="svc" href="../services/{s["slug"]}/"><h3>{n}</h3><p>{d}</p><div class="pr"><span>Arabic page</span><b>{p}</b></div></a>'
                  for (n, d, p), s in zip(EN_SERVICES, SERVICES))
    rows = "".join(f'<div class="row"><span>{n}</span><b>{p}</b></div>' for n, d, p in EN_SERVICES)
    body = f"""<section class="p-hero"><div class="wrap"><div class="grid"><div>
<p class="eyebrow">Dental clinic · Nasr City, Cairo</p>
<h1>A written price before we touch a tooth.</h1>
<p class="lead">Bareeq Dental is a three-chair clinic in Nasr City, Cairo, treating Egyptian families and visitors staying in the city. Check-ups, hygiene, fillings, root canals, whitening, crowns, implants and orthodontics, each with a fixed price and a written plan.</p>
<div class="acts"><a class="btn btn-primary" href="https://wa.me/201000000000" rel="noopener">Book on WhatsApp</a><a class="btn btn-ghost" href="../prices/">Prices in Arabic</a></div>
<p class="proof">4.9 of 5 on Google · 312 reviews · 4,800 patients since 2014</p>
<ul class="risk"><li>Plan and price in writing before treatment</li><li>Consultation fee credited to the first treatment</li><li>Reply on WhatsApp the same day</li></ul>
</div><figure>{img("clinic-dentist", "Stock photo of a dentist treating a patient", "(max-width:859px) 92vw, 42vw", depth, lazy=False)}</figure></div></div></section>"""
    body += stats_band()
    body += f'<section class="band"><div class="wrap"><div class="sec-head"><div class="eyebrow">Services</div><h2>Eight services, each with its price</h2><p>Every service has its own page in Arabic with the steps, the visit length and the price.</p></div><div class="svcgrid">{svc}</div></div></section>'
    body += f'<section class="band tint"><div class="wrap"><div class="sec-head"><div class="eyebrow">Prices</div><h2>Published, in Egyptian pounds</h2><p>Valid for three months. Anything outside these needs a written quote after the examination.</p></div><div class="ptable">{rows}</div><div class="seccTA"><p>Prices are per visit and include local anaesthetic and materials.</p><a class="btn btn-primary btn-sm" href="https://wa.me/201000000000" rel="noopener">Ask on WhatsApp</a></div></div></section>'
    body += f'<section class="band"><div class="wrap"><div class="split"><div class="prose"><h2>Visiting from abroad</h2><p>The clinic is on the ground floor of 27 Mostafa El Nahas Street, Nasr City, ten minutes by car from the metro. We treat visitors on short stays: one visit for the examination and plan, and treatment scheduled around your dates.</p><ul><li>Written plan in English or Arabic</li><li>Implants and crowns planned around a two-week stay</li><li>X-ray results sent to you the same day</li></ul></div><div class="fig">{img("clinic-reception", "The reception at Bareeq Dental", "(max-width:859px) 92vw, 46vw", depth)}</div></div></div></section>'
    body += endcta("One next step", "Send a message on WhatsApp with your dates and what you need. We reply the same day with a slot and a price.", depth=depth, book="https://wa.me/201000000000")
    out = page("en/", "Bareeq Dental — dental clinic in Nasr City, Cairo | prices in writing",
               "Dental clinic in Nasr City, Cairo: check-ups, hygiene, fillings, root canals, whitening, crowns, implants and orthodontics, with published prices.", depth, body,
               trail=[("English", "")], lang="en")
    return out


# ---------------- journal + faq ----------------
JOURNAL = [
 dict(slug="7-signs", title="٧ علامات إنك محتاجة كشف أسنان، مش مسكن",
      desc="وجع الأسنان مش أول علامة. دي ٧ علامات بتقولك إن المشكلة بدأت، والمسكن مش حل.",
      date="٢ ديسمبر ٢٠٢٦", read="٤ دقايق", img="clinic-treatment",
      alt="طبيب أسنان بيفحص مريض",
      lead="معظم الحالات اللي بتوصلنا متأخرة بتيجي بعد أسبوعين من المسكنات. المسكن بيخفي الألم، مش بيوقف التسوس. دي العلامات اللي بتقولك إن الوقت جاي تكشفي.",
      body=[("١. حساسية للسخن والبارد بتطول", "لو الحساسية بتعدي في ثانية، غالبًا اللثة اتراجعت. لو بتفضل ١٠ ثواني بعد ما تشربي، التسوس قرب من العصب."),
            ("٢. نزيف وقت غسل الأسنان", "النزيف مش من «الفرشاة الخشنة». ده التهاب لثة، وبيتعالج في جلسة تنظيف واحدة."),
            ("٣. وجع بيفضل بعد الأكل", "وجع نايم أو مستمر، خصوصاً بالليل، معناه إن العصب نفسه اتأثر."),
            ("٤. نقطة سوداء أو تجويف بتحسي بيه باللسان", "التجويف مش بيرجع لوحده. الحشو الصغير أرخص وأسرع من علاج العصب."),
            ("٥. ريحة نفس مش بتتحسن", "لو مش بتتحسن بالفرشاة والخيط، السبب غالبًا جير تحت اللثة أو تسوس مخفي."),
            ("٦. سن اتكسر أو حشوة قديمة وقعت", "السن المكسور من غير ألم أخطر، لأن الكسر بيوصل للعصب بهدوء."),
            ("٧. ألم في الفك أو طقطقة وقت الأكل", "ده مش أسنان، ده إطباق ومفصل. بيتشخص بالكشف والأشعة، والعلاج بيبدأ من ضبط العض.")],
      close="لو عندك علامة واحدة من دول، اعملي كشف. الكشف ٢٠٠ ج.م وبيتخصم من أول جلسة علاج، وبتخرجي بخطة مكتوبة بالسعر."),
 dict(slug="clear-vs-metal", title="التقويم الشفاف ولا المعدني؟ الفرق اللي بيفرق في السعر",
      desc="الشفاف مش أحسن في كل الحالات. الفرق الحقيقي بين النوعين، وإمتى المعدني بيبقى أدق.",
      date="٢٤ نوفمبر ٢٠٢٦", read="٥ دقايق", img="clinic-waiting",
      alt="صالة انتظار العيادة",
      lead="أغلب الناس بتسأل عن الشفاف عشان الشكل. السؤال الأحسن: حالتك محتاجة تحريك إيه؟ في حالات كتير الشفاف بيشتغل، وفي حالات المعدني بيبقى أدق وبوقت أقل.",
      body=[("الشفاف: إمتى بيبقى الاختيار الصح", "في التراكب البسيط والمتوسط، والمسافات الصغيرة، والحالات اللي محتاجة تحريك أمامي بسيط. الميزة إنه بيتشال وقت الأكل والمناسبات، ومحدش بيشوفه."),
            ("المعدني: إمتى بيبقى أدق", "في الدورانات الشديدة، وضبط الإطباق، والحالات اللي محتاجة تحريك جذور لمسافة كبيرة. المعدني بيدّي الطبيب تحكم أكبر في كل سن لوحده."),
            ("الوقت", "المتوسط: ١٢–١٨ شهر للشفاف في الحالات البسيطة، و١٨–٢٤ شهر للمعدني في الحالات الأصعب. الوقت مش ميزة مطلقة لأي نوع، هو نتيجة للحالة."),
            ("السعر", "في العيادة: المعدني من ١٨,٠٠٠ ج.م، والشفاف من ٣٢,٠٠٠ ج.م. الفرق في الشفاف مش في النتيجة، هو في المواد والمخاطبة مع المعمل."),
            ("اللي مش بيتقال كتير", "الشفاف محتاج التزام: ٢٢ ساعة في اليوم. لو هتشيليه كتير، النتيجة بتتأخر أكتر من المعدني.")],
      close="القرار مش بيتاخد قبل الأشعة والقياسات. الكشف بيحدد النوع المناسب، والسعر بيتكتب في الخطة قبل ما تبدأي."),
 dict(slug="implant-timeline", title="زراعة الأسنان: الخط الزمني الحقيقي من الزرع للتركيبة",
      desc="الزراعة مش جلسة واحدة. دي المراحل الحقيقية بالمدة، واللي بيحدد الوقت.",
      date="١٠ نوفمبر ٢٠٢٦", read="٦ دقايق", img="clinic-room",
      alt="غرفة العلاج المجهزة للزراعة",
      lead="أكتر سؤال بيوصلنا: «الزرعة بتاخد قد إيه؟» الإجابة بتختلف من ٣ لـ٦ شهور، والسبب مش الزرعة نفسها، السبب العضم والالتئام.",
      body=[("المرحلة ١: التقييم (زيارة واحدة)", "أشعة مقطعية، تقييم كثافة العضم، وخطة مكتوبة بالمراحل والتكلفة. لو العضم مش كافي، بنقولك قبل ما تدفعي أي حاجة."),
            ("المرحلة ٢: الزرع (٤٥–٦٠ دقيقة)", "جلسة تحت تخدير موضعي. الزرعة بتتحط في العضم، وبعدها ٢٤ ساعة كمادات وأكل لين. مفيش ألم بعد اليوم التاني في معظم الحالات."),
            ("المرحلة ٣: الالتئام (٣–٤ شهور)", "العضم بيلتحم حوالين الزرعة. في الفترة دي بتلبسي تركيبة مؤقتة لو محتاجة، وبتيجي متابعة في الشهر الأول."),
            ("المرحلة ٤: التركيبة (زيارتين)", "أخذ مقاس، تجربة، وبعدها التركيبة النهائية. الأكل الطبيعي بيرجع بعدها، مع تنظيف منتظم كل ٦ شهور."),
            ("إمتى بيطول الوقت؟", "لو محتاجة ترقيع عضم، بتضاف ٣–٤ شهور قبل الزرع. ولو الزراعة فورية بعد الخلع، ممكن الوقت يقصر.")],
      close="السعر في العيادة من ١٢,٠٠٠ ج.م للزرعة والتركيبة، مقسّم على ٣ دفعات. الخطة المكتوبة بتوضّح كل مرحلة بتكلفتها قبل ما تبدأي."),
]

FAQS = [
 ("الكشف بيتخصم من العلاج؟", "أيوه، سعر الكشف بيتخصم من أول جلسة علاج في نفس الخطة."),
 ("بتقبلوا تأمين؟", "بنستقبل بعض شركات التأمين. ابعتي اسم الجهة قبل الحجز ونتأكد من التغطية ونقولك الإجراء."),
 ("الحجز بيتم إزاي؟", "من صفحة الحجز: تختاري الخدمة واليوم والساعة، والرسالة بتتفتح على واتساب فيها كل حاجة. بنأكد في نفس اليوم."),
 ("لو عندي وجع شديد دلوقتي؟", "اتصلي بدل الحجز الأونلاين. بنحط حالات الوجع الشديد والتورم في أول ميعاد طارئ."),
 ("الأطفال من سن كام؟", "من ٣ سنين. أول زيارة تعريف بس من غير علاج، عشان الطفل يطمن."),
 ("بتعملوا تقسيط؟", "الزراعة والتقويم بينفع يتقسّطوا على ٣ دفعات بدون فوايد، مكتوبة في الخطة."),
 ("العيادة فيها مواقف؟", "في مواقف في الشارع الجانبي، والدور الأرضي عشان مفيش سلالم."),
 ("بتشتغلوا الجمعة؟", "لأ، الجمعة مقفول. السبت للخميس من ١٠ص لـ٩م."),
 ("الأشعة بتتعمل في العيادة؟", "أيوه، جهاز أشعة بانورامية، والنتيجة بتتبعتلك على واتساب في نفس اليوم."),
 ("لو مش عايزة أكمل العلاج؟", "الخطة مكتوبة ومفيش التزام. تقدر تاخديها وتفكري وتيجي تاني، أو متيجيش."),
]

def build_journal_index():
    depth = 1
    cards = "".join(f"""<a class="svc" href="{a['slug']}/"><h3>{a['title']}</h3>
<p>{a['desc']}</p><div class="pr"><span>{a['date']}</span><b>{a['read']}</b></div>
<span class="more">اقرأي المقال ←</span></a>""" for a in JOURNAL)
    body = hero("المجلة", "مقالات بتشرح، مش بتبيع.",
        "بنكتب عن الحاجات اللي بتتسأل في العيادة كل يوم: إمتى تكشفي، إيه الفرق بين نوعين علاج، والخط الزمني الحقيقي للزراعة. مفيش وعود، ومفيش «أفضل عيادة».",
        ['<a class="btn btn-primary" href="../book/">احجزي موعد</a>', '<a class="btn btn-ghost" href="../faq/">الأسئلة الشائعة</a>'],
        "٣ مقالات · بتتحدث كل شهر · مكتوبة بواسطة أطباء العيادة",
        ["مفيش وعود بنتائج", "كل مقال فيه خطوة عملية واحدة"])
    body += f'<section class="band"><div class="wrap"><div class="svcgrid">{cards}</div>{seccTA("عندك سؤال مش موجود في المقالات؟ ابعتي على واتساب.", "../contact/", "اسألي")}</div></section>'
    body += endcta(depth=depth)
    return page("journal/", "المجلة | عيادة بريق للأسنان",
                "مقالات عن صحة الأسنان من عيادة بريق: علامات تحتاج كشف، الفرق بين أنواع التقويم، والخط الزمني لزراعة الأسنان.", depth, body,
                trail=[("المجلة", "")])

def build_article(a):
    depth = 2
    secs = "".join(f"<h3>{h}</h3><p>{p}</p>" for h, p in a["body"])
    others = "".join(f'<a class="svc" href="../{o["slug"]}/"><h3>{o["title"]}</h3><div class="pr"><span>{o["date"]}</span><b>{o["read"]}</b></div></a>' for o in JOURNAL if o["slug"] != a["slug"])
    body = hero(f"المجلة · {a['date']}", a["title"], a["lead"],
        ['<a class="btn btn-primary" href="../../book/">احجزي موعد</a>', '<a class="btn btn-ghost" href="../">كل المقالات</a>'],
        f'{a["read"]} قراءة · مكتوب بواسطة أطباء العيادة',
        ["مفيش وعود بنتائج", "الأسعار مكتوبة في صفحة الأسعار"],
        img(a["img"], a["alt"], "(max-width:859px) 92vw, 40vw", depth))
    body += f"""<section class="band"><div class="wrap"><div class="split">
<div class="prose reveal">{secs}<p style="margin-top:18px;color:var(--ink);font-weight:600">{a["close"]}</p></div>
<div class="reveal">
<div class="ptable">
<div class="row"><span>الكشف</span><b>٢٠٠ ج.م</b></div>
<div class="row"><span>بيتخصم من أول جلسة</span><b>أيوه</b></div>
<div class="row"><span>الدفع</span><b>بعد الجلسة</b></div>
</div>
<p style="margin-top:16px"><a class="btn btn-primary" href="../../book/">احجزي كشف</a></p>
<h3 style="margin-top:26px">مقالات تانية</h3>
<div style="display:grid;gap:10px;margin-top:10px">{others}</div>
</div></div>
{seccTA("المقال مش بديل عن كشف. لو عندك ألم، اعملي كشف.", "../../book/", "احجزي موعد")}
</div></section>"""
    body += endcta(depth=depth)
    return page(f"journal/{a['slug']}/", f"{a['title']} | مجلة عيادة بريق",
                a["desc"], depth, body, trail=[("المجلة", "journal/"), (a["title"][:34], "")],
                og_img=f"assets/img/{a['img']}-1200.jpg")

def build_faq():
    depth = 1
    items = "".join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(FAQS))
    body = hero("الأسئلة الشائعة", "الأسئلة اللي بتتكرر على واتساب كل يوم.",
        "الكشف، التأمين، التقسيط، الأطفال، والمواعيد. لو سؤالك مش هنا، ابعته على واتساب وبنرد في نفس اليوم.",
        ['<a class="btn btn-primary" href="../book/">احجزي موعد</a>', '<a class="btn btn-ghost" href="https://wa.me/201000000000" rel="noopener">اسألي على واتساب</a>'],
        "١٠ أسئلة · رد على واتساب في نفس اليوم",
        ["الكشف بيتخصم من أول جلسة", "الدفع بعد الجلسة"])
    body += f'<section class="band"><div class="wrap"><div class="faqs reveal">{items}</div>{seccTA("لسه عندك سؤال؟ ابعته على واتساب، بنرد في نفس اليوم.", "../contact/", "اتكلمي معانا")}</div></section>'
    body += endcta(depth=depth)
    return page("faq/", "الأسئلة الشائعة | عيادة بريق للأسنان",
                "أسئلة المرضى المتكررة عن الكشف والتأمين والتقسيط والحجز في عيادة بريق للأسنان، مدينة نصر.", depth, body, trail=[("أسئلة", "")])


def make_journal_safe():
    summaries = [
      ("إمتى تحجزي كشف أسنان؟", "إزاي تحضّري للزيارة لو عندك أعراض بتتكرر.", "ألم أو حساسية أو نزيف اللثة أعراض ليها أسباب مختلفة. الكشف هو اللي يساعد يحدد السبب، مش مدة الوجع لوحدها.", [("قبل الزيارة", "سجلي إمتى الأعراض بدأت وإيه اللي بيخليها تظهر. خدي معاك قائمة الأدوية وأي أشعة قديمة لو موجودة."), ("أسئلة في الكشف", "اسألي هل محتاجة أشعة، وإيه الخيارات المناسبة، وإزاي تعرفي تكلفة كل خطوة قبل العلاج."), ("لو فيه تورم شديد أو صعوبة في التنفس أو البلع", "اطلبي رعاية طبية عاجلة، وما تستنيش فورم الحجز.")]),
      ("التقويم الشفاف ولا المعدني؟", "أسئلة للمقارنة بين نوعين من التقويم.", "الشفاف والمعدني بيختلفوا في الاستخدام والمتابعة والتكلفة. الاختيار بيبدأ بتقييم طبيب التقويم للحالة.", [("قبل الاختيار", "اسألي الطبيب عن الخيارات المناسبة للحالة، وعن الإرشادات اللي هتحتاجي تلتزمي بيها في كل نوع."), ("الوقت والمتابعة", "اطلبي تقدير للمدة مع توضيح إمتى ممكن يتغير، واسألي عن مواعيد الزيارات والمتابعة."), ("السعر", "اطلبي تفاصيل اللي داخل في العرض: الفحوصات والتعديلات والمثبتات بعد التقويم.")]),
      ("أسئلة قبل زراعة الأسنان", "نظرة عامة على التخطيط والمراحل والمتابعة.", "زراعة الأسنان بتحتاج تقييم وخطة يحددها الطبيب. عدد الزيارات ومدة كل مرحلة ممكن يختلفوا حسب الحالة.", [("التقييم", "اسألي عن الفحوصات المطلوبة، والبدائل، وإيه العوامل اللي ممكن تغير الخطة."), ("خطة المراحل", "اطلبي ملخص مكتوب بالمراحل والتكلفة المتوقعة واللي مش داخل فيها."), ("بعد الزيارة", "خدي تعليمات مكتوبة من الطبيب واسألي إزاي تتواصلي مع الفريق لو ظهرت مشكلة بعد الإجراء.")])]
    for a,(title,desc,lead_,entries) in zip(JOURNAL,summaries):
        a.update(title=title,desc=desc,lead=lead_,body=entries,close="المقال للعرض العام ومش بديل عن تقييم طبيب أسنان.")
    for service in SERVICES:
        service['short']=service['short'].replace('بفرق واضح في اللون من أول أسبوع','حسب تقييم طبيب الأسنان')
        service['after']="اتبعي تعليمات طبيب الأسنان المناسبة ليكي. اسألي قبل ما تمشي عن المتابعة، وإمتى تتواصلي مع الفريق. الصفحة للعرض العام، مش تعليمات علاج."
    for service in SERVICES:
        if service['slug']=='hashw': service['lead']="الحشو التجميلي بيستخدم مادة بلون قريب من السن. طبيب الأسنان بيفحص الضرس قبل ما يحدد هل الحشو مناسب، ولا فيه اختيار تاني أحسن للحالة."
        if service['slug']=='tabyid': service['faq']=[("النتيجة بتختلف إزاي؟","حسب حالة الأسنان ونوع التصبغ. اسألي طبيب الأسنان عن النتيجة المتوقعة والمخاطر قبل ما تبدأي."),("مين يقدر يعمل تبييض؟","طبيب الأسنان هو اللي يحدد إذا كان مناسب بعد الفحص، ويشرح البدائل.")]

def label_demo():
    from pathlib import Path
    from html import escape
    import re
    from urllib.parse import urlsplit
    stem=Path(ROOT).name
    route='book'
    for page in Path(ROOT).rglob('*.html'):
        if '.git' in page.parts: continue
        s=page.read_text(); en='<html lang="en"' in s
        relative=page.relative_to(ROOT)
        r='../'*len(relative.parts[:-1]) or './'
        if relative.name=='404.html':
            s=s.replace('<head>', f'<head><base href="/{stem}/">', 1)
        notice='Portfolio demo · Sample prices and figures · No live bookings or messages' if en else 'بورتفوليو تجريبي · الأسعار والأرقام أمثلة · مفيش حجز أو إرسال حقيقي'
        s=re.sub(r'(<body[^>]*>)',lambda m:m[1]+f'<div class="demo-note" lang="{"en" if en else "ar"}">{notice}</div>',s,count=1)
        s=re.sub(r'<script type="application/ld\+json">.*?</script>','',s,flags=re.S)
        s=re.sub(r'href="(?:tel:[^"]+|(?:\.\./)*https://wa\.me/[^"]+)"',f'href="{r}{route}/"',s)
        s=s.replace('0100 000 0000','معاينة الطلب').replace('+20 100 000 0000','Preview only')
        s=s.replace('أمثلة لتقييمات المرضى','أمثلة لتقييمات الزباين').replace('تقييم جوجل من','مثال لتقييم من').replace('على جوجل','(تقييم تجريبي)').replace('on Google','(sample rating)').replace('من عملاء حقيقيين، مش وعد.','من بيانات افتراضية لتوضيح الفكرة.').replace('من عميل</div>','مثال افتراضي</div>').replace('مكتوبة بواسطة أطباء العيادة','محتوى تجريبي').replace('مكتوب بواسطة أطباء العيادة','محتوى تجريبي')
        previews={'bareeq-dental':'ده عرض تجريبي لطلب الحجز. المواعيد للعرض بس.','zeitoun-kitchen':'ده عرض لطريقة حجز الترابيزة. مفيش أي حجز حقيقي.','mi3ad':'ده عرض لطريقة تجربة المنتج. مفيش اشتراك فعلي ولا تواصل.'}
        def preview_form(m):
            form=m[0]; form=re.sub(r'<form\b([^>]*)>',r'<form\1>',form, count=1)
            form=re.sub(r'(<input\b[^>]*name="name"[^>]*)(>)',r'\1 value="اسم تجريبي" maxlength="80"\2',form)
            form=re.sub(r'(<input\b[^>]*name="clinic"[^>]*)(>)',r'\1 value="عيادة تجريبية" maxlength="80"\2',form)
            form=re.sub(r'<input\s+[^>]*name="phone"[^>]*>', '<input name="phone" value="رقم غير حقيقي" disabled>',form)
            form=re.sub(r'(<button[^>]*type="submit"[^>]*>).*?(</button>)',r'\1عاينوا الرسالة\2',form,flags=re.S)
            form=re.sub(r'<p class="fine"[^>]*>.*?</p>','',form,flags=re.S)
            form=form.replace('type="submit"','type="submit" disabled data-preview-submit')
            return form.replace('</form>',f'<p class="fine">{previews[stem]} استخدموا بيانات تجريبية فقط.</p><pre class="demo-preview" tabindex="-1" hidden></pre></form>')
        s=re.sub(r'<form\b[^>]*>.*?</form>',preview_form,s,flags=re.S)
        s=re.sub(r'(<meta (?:name="description"|property="og:description") content=")',lambda m:m[1]+('Portfolio demo. ' if en else 'نموذج بورتفوليو. '),s)
        page.write_text(s)

if __name__ == "__main__":
    main()
    label_demo()
