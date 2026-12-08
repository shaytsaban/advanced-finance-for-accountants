# New exercises that the original booklet (src/) does not have, in its layout (Shay, 2026-12-08: lesson 6 taught the approximation of the
# percentage change in the price by the adjusted duration, and the booklet had no exercise on it). Keys 'N6.1' ... sit in booklet_plan.RELAID
# like any other key; build_booklet.py renders each one (exercise, and exercise + solution), draws its number like a renumbered header,
# and adds its solution block to the workbook. Numbers are checked here; the workbook values are checked after LibreOffice recalculates them.
import os, shutil, subprocess, tempfile
import fitz

def _npv(r, cf): return sum(x / (1 + r) ** t for t, x in enumerate(cf, 1))


_P6, _W6 = _npv(.06, [8, 8, 108]), sum(t * x / 1.06 ** t for t, x in enumerate([8, 8, 108], 1))
_D6 = _W6 / _P6
assert round(_P6, 2) == 105.35 and round(_W6, 2) == 293.82 and round(_D6, 4) == 2.7891 and round(_D6 / 1.06, 4) == 2.6313
assert round(_npv(.07, [8, 8, 108]), 2) == 102.62 and round(_npv(.07, [8, 8, 108]) / _P6 - 1, 4) == -0.0258
assert round((_npv(.07, [8, 8, 108]) - _P6) / 100, 4) == -0.0272 and round(_W6 / 100 / 1.06, 2) == 2.77
assert round(6.30 / 1.05, 2) == 6.00 and round(2.12 / 1.06, 2) == 2.00 and round(8.48 / 1.06, 2) == 8.00

F = lambda s: f'<div class="f">{s}</div>'           # a formula line, left to right
TB = lambda head, rows, cap='': ('<div class="keep">' + (f'<div class="cap">{cap}</div>' if cap else '') + '<table class="t"><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>'
                                 + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table></div>')
XL = lambda rows, res: ('<div class="keep"><div class="xcap">הפונקציה באקסל: NPV</div><table class="xl"><tr><th>ארגומנט</th><th>ערך</th><th>הסבר</th></tr>'
                        + ''.join(f'<tr><td class="a">{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows) + f'<tr><td colspan="3" class="tot">{res}</td></tr></table></div>')

# Workbook rows of a solution block, under its header row. A 1-tuple is a text row; (label, value, format, note, expected) is a value row,
# and a row with an expected value is a result (yellow, checked after the recalculation); ('', B, C, D, 'hdr'|'row') is a table row.
# In a formula, {k} is the k-th row of this list (0 = the first row under the header).
NEWX = {
 'N6.1': dict(title='מח״מ מתואם: קירוב לשינוי במחיר', stars=2,
   ex='<p>קרן הנאמנות ״שדות זהב״ מחזיקה באג״ח ממשלתית שנסחרת היום בתשואה לפדיון של 5% לשנה. לפי אתר הבורסה, המח״מ של האג״ח הוא 6.30 שנים. '
      'מנהלת הקרן רוצה לדעת מה יקרה למחיר האג״ח אם התשואה לפדיון תעלה מיד ל-5.5%.</p>'
      '<p>לפי המח״מ המתואם, מהו שיעור השינוי המשוער במחיר האג״ח?</p>',
   opts=['ירידה של 3.15%', 'ירידה של 3.00%', 'עלייה של 3.00%', 'ירידה של 6.00%', 'ירידה של 0.30%'], ok=1,
   sol='<p><b>נתון:</b> מח״מ של 6.30 שנים, תשואה לפדיון של 5%, והתשואה עולה ל-5.5%.</p><p><b>נדרש:</b> שיעור השינוי המשוער במחיר, לפי המח״מ המתואם.</p>'
       '<h4>שלב 1: מח״מ מתואם</h4><p>המח״מ המתואם הוא המח״מ חלקי 1 ועוד התשואה לפדיון.</p>' + F('6.30 / (1 + 5%) = 6.00') +
       '<h4>שלב 2: השינוי בתשואה</h4>' + F('5.5% - 5% = 0.5%') +
       '<h4>שלב 3: הקירוב</h4><p>שיעור השינוי המשוער במחיר הוא מינוס המח״מ המתואם, כפול השינוי בתשואה. תשואה עולה, מחיר יורד.</p>' + F('-6.00 × 0.5% = -3.00%') +
       '<p>בגיליון התוצאה מוצגת בסוגריים, (3.00%): ירידה של 3.00% במחיר.</p>',
   why=['3.15%: כפלו במח״מ עצמו, 6.30, בלי לחלק ב-1 ועוד התשואה.', 'עלייה של 3.00%: הסימן הפוך. כשהתשואה עולה, המחיר יורד.',
        '6.00%: כפלו את המח״מ המתואם בשינוי של 1%, אבל התשואה עלתה רק ב-0.5%.', '0.30%: טעות בסדר הגודל: 0.5% הם 0.005, ולא 0.0005.'],
   ans='ב (ירידה של 3.00%)',
   rows=[('נתון: מח״מ 6.30 שנים, תשואה לפדיון 5%, והתשואה עולה ל-5.5%. נדרש: שיעור השינוי המשוער במחיר, לפי המח״מ המתואם.',), ('שלב 1: מח״מ מתואם',),
         ('מח״מ (שנים)', 6.3, 'num'), ('תשואה לפדיון', 0.05, 'pct'), ('מח״מ מתואם', '=D{2}/(1+D{3})', 'num', 'מח״מ / (1 + תשואה)'),
         ('שלב 2: השינוי בתשואה, והקירוב',), ('תשואה חדשה', 0.055, 'pct'), ('שינוי בתשואה', '=D{6}-D{3}', 'pct'),
         ('שינוי משוער במחיר', '=-D{4}*D{7}', 'pct', 'מינוס מח״מ מתואם × שינוי בתשואה', -0.03),
         ('מסיחים: 3.15% = בלי תיאום; עלייה = סימן הפוך; 6.00% = שינוי של 1%; 0.30% = טעות בסדר הגודל.',), ('התשובה: ב. ירידה של 3.00%',)]),
 'N6.2': dict(title='קירוב לשתי אגרות חוב כשהתשואה יורדת', stars=2,
   ex='<p>בתיק של חברת הביטוח ״סלע איתן״ בע״מ שתי אגרות חוב, שנסחרות היום באותה תשואה לפדיון, 6% לשנה. המח״מ של אג״ח א הוא 2.12 שנים, '
      'והמח״מ של אג״ח ב הוא 8.48 שנים. כלכלנית החברה צופה שהתשואה לפדיון של שתיהן תרד מיד ל-5%.</p>'
      '<p>לפי המח״מ המתואם, מה צפוי לקרות למחירי שתי אגרות החוב?</p>',
   opts=['מחיר אג״ח א ירד בכ-2%, ומחיר אג״ח ב ירד בכ-8%.', 'מחיר אג״ח א יעלה בכ-2.12%, ומחיר אג״ח ב יעלה בכ-8.48%.', 'מחירי שתי אגרות החוב יעלו בכ-5%.',
         'מחיר אג״ח א יעלה בכ-2%, ומחיר אג״ח ב יעלה בכ-8%.', 'מחיר אג״ח א יעלה בכ-8%, ומחיר אג״ח ב יעלה בכ-2%.'], ok=3,
   sol='<p><b>נתון:</b> שתי אגרות חוב בתשואה לפדיון של 6%, עם מח״מ של 2.12 ושל 8.48 שנים. התשואה יורדת ל-5%.</p><p><b>נדרש:</b> שיעור השינוי המשוער במחיר של כל אחת.</p>'
       '<h4>שלב 1: מח״מ מתואם לכל אג״ח</h4>' + F('2.12 / (1 + 6%) = 2.00 &emsp;&emsp; 8.48 / (1 + 6%) = 8.00') +
       '<h4>שלב 2: השינוי בתשואה</h4>' + F('5% - 6% = -1%') +
       '<h4>שלב 3: הקירוב לכל אג״ח</h4>' + F('-2.00 × (-1%) = +2.00% &emsp;&emsp; -8.00 × (-1%) = +8.00%') +
       TB(['אג״ח', 'מח״מ', 'מח״מ מתואם', 'שינוי משוער במחיר'], [['א', '2.12', '2.00', 'עלייה של 2.00%'], ['ב', '8.48', '8.00', 'עלייה של 8.00%']], 'הקירוב לשתי אגרות החוב') +
       '<p>ירידת תשואה, עליית מחיר. המח״מ הארוך מגיב חזק יותר, ולכן מי שצופה ירידה בריבית מאריך את המח״מ.</p>',
   why=['א: הסימן הפוך. כשהתשואה יורדת, המחיר עולה.', 'ב: כפלו במח״מ עצמו, בלי לחלק ב-1 ועוד התשואה.',
        'ג: ממוצע של שתי אגרות החוב. כל אג״ח זזה לפי המח״מ שלה, ולא לפי הממוצע.', 'ה: הפוך. דווקא האג״ח עם המח״מ הארוך רגישה יותר לריבית.'],
   ans='ד (עלייה של כ-2% ושל כ-8%)',
   rows=[('נתון: שתי אגרות חוב בתשואה 6%, מח״מ 2.12 ו-8.48 שנים; התשואה יורדת ל-5%. נדרש: שיעור השינוי המשוער במחיר של כל אחת.',),
         ('שלב 1: הנתונים',), ('תשואה לפדיון', 0.06, 'pct'), ('תשואה חדשה', 0.05, 'pct'), ('שינוי בתשואה', '=D{3}-D{2}', 'pct'),
         ('שלב 2 ו-3: מח״מ מתואם, וקירוב',), ('מח״מ אג״ח א', 2.12, 'num'), ('מח״מ מתואם א', '=D{6}/(1+D{2})', 'num', 'מח״מ / (1 + תשואה)'),
         ('שינוי משוער א', '=-D{7}*D{4}', 'pct', 'מינוס מח״מ מתואם × שינוי בתשואה', 0.02), ('מח״מ אג״ח ב', 8.48, 'num'), ('מח״מ מתואם ב', '=D{9}/(1+D{2})', 'num', 'מח״מ / (1 + תשואה)'),
         ('שינוי משוער ב', '=-D{10}*D{4}', 'pct', 'מינוס מח״מ מתואם × שינוי בתשואה', 0.08),
         ('מסיחים: א = סימן הפוך; ב = בלי תיאום; ג = ממוצע; ה = הפוך, המח״מ הארוך רגיש יותר.',), ('התשובה: ד. עלייה של כ-2% באג״ח א, ושל כ-8% באג״ח ב',)]),
 'N6.3': dict(title='הקירוב מול השינוי בפועל', stars=3,
   ex='<p>חברת ״אבני דרך״ בע״מ הנפיקה אג״ח ל-3 שנים בערך נקוב של 100 ש״ח. האג״ח נושאת ריבית נקובה שנתית של 8%, המשולמת בסוף כל שנה, והקרן נפרעת '
      'בתשלום אחד בסוף השנה השלישית. התשואה לפדיון היום היא 6% לשנה. אנליסט בודק מה יקרה למחיר האג״ח אם התשואה לפדיון תעלה מיד ל-7%: פעם בקירוב, '
      'לפי המח״מ המתואם, ופעם בפועל, בתמחור מחדש.</p>'
      '<p>מהו שיעור השינוי המשוער במחיר, ומהו שיעור השינוי בפועל? עגלו לשתי ספרות אחרי הנקודה.</p>',
   opts=['קירוב: ירידה של 2.79%. בפועל: ירידה של 2.58%.', 'קירוב: ירידה של 2.77%. בפועל: ירידה של 2.58%.', 'קירוב: ירידה של 2.63%. בפועל: ירידה של 2.58%.',
         'קירוב: ירידה של 2.63%. בפועל: ירידה של 2.72%.', 'קירוב: ירידה של 2.63%. בפועל: עלייה של 2.58%.'], ok=2,
   sol='<p><b>נתון:</b> ע״נ 100, קופון 8% שנתי, 3 שנים, פדיון בתשלום אחד, תשואה לפדיון 6%, שעולה ל-7%.</p>'
       '<p><b>נדרש:</b> שיעור השינוי המשוער במחיר לפי המח״מ המתואם, ושיעור השינוי בפועל.</p>'
       '<h4>שלב 1: תזרימי האג״ח</h4><p>קופון שנתי: 8% × 100 = 8. בשנה 3 מתקבלים קופון וקרן: 108.</p>'
       '<h4>שלב 2: טבלת עיתוי, תזרים ותזרים כפול תקופה</h4>'
       + TB(['עיתוי t', 'תזרים CF', 'תזרים כפול תקופה CF·t'], [['1', '8', '8'], ['2', '8', '16'], ['3', '108', '324'], ['ערך מהוון', '105.35', '293.82']], 'אג״ח ״אבני דרך״') +
       '<h4>שלב 3: ערך מהוון של שתי העמודות</h4>' + F('NPV(6%, 8, 8, 108) = 105.35') + F('NPV(6%, 8, 16, 324) = 293.82') +
       XL([('rate', '6%', 'התשואה השנתית לפדיון'), ('values', 'עמודת CF, 3 השורות של t', 'התזרימים')], 'NPV = 105.35') +
       '<h4>שלב 4: המח״מ, והמח״מ המתואם</h4>' + F('293.82 / 105.35 = 2.7891') + F('2.7891 / (1 + 6%) = 2.6313') +
       '<h4>שלב 5: הקירוב</h4>' + F('-2.6313 × 1% = -2.63%') +
       '<h4>שלב 6: השינוי בפועל</h4><p>מתמחרים מחדש את אותם תזרימים בתשואה החדשה, 7%, ומשווים למחיר היום.</p>'
       + F('NPV(7%, 8, 8, 108) = 102.62') + F('102.62 / 105.35 - 1 = -2.58%') +
       '<p>הקירוב קרוב לשינוי בפועל, ומגזים מעט בירידה: הקשר בין המחיר לתשואה אינו קו ישר.</p>',
   why=['2.79%: זה המח״מ עצמו, בלי חלוקה ב-1 ועוד התשואה.', '2.77%: המח״מ חושב בחלוקה בערך הנקוב, 100, ולא במחיר של היום, ואז תואם: <span class="n">293.82 / 100 / 1.06 = 2.77</span>.',
        '2.72% בפועל: השינוי בש״ח, 2.72, חולק ב-100 ולא במחיר של היום, 105.35.', 'עלייה בפועל: הסימן הפוך. כשהתשואה עולה, המחיר יורד.'],
   ans='ג (קירוב 2.63%, בפועל 2.58%)',
   rows=[('נתון: ע״נ 100, קופון 8% שנתי, 3 שנים, פדיון בתשלום אחד, תשואה 6%, עולה ל-7%. נדרש: שינוי משוער לפי מח״מ מתואם, ושינוי בפועל.',),
         ('שלב 1: קופון',), ('ערך נקוב', 100, 'num'), ('ריבית נקובה שנתית', 0.08, 'pct'), ('קופון שנתי', '=D{3}*D{2}', 'num', 'ריבית נקובה × ערך נקוב'), ('תשואה שנתית לפדיון', 0.06, 'pct'),
         ('שלב 2 עד 4: טבלה, ערך מהוון לשתי העמודות, ויחס',), ('', 'עיתוי t', 'תזרים CF', 'תזרים כפול תקופה CF·t', 'hdr'),
         ('', 1, '=D{4}', '=B{8}*C{8}', 'row'), ('', '=B{8}+1', '=D{4}', '=B{9}*C{9}', 'row'), ('', '=B{9}+1', '=D{4}+D{2}', '=B{10}*C{10}', 'row'),
         ('', 'ערך מהוון', '=NPV(D{5},C{8}:C{10})', '=NPV(D{5},D{8}:D{10})', 'row'),
         ('מח״מ (שנים)', '=D{11}/C{11}', 'num4', 'מח״מ = PV(CF·t) / P'), ('שלב 5: מח״מ מתואם, וקירוב',), ('מח״מ מתואם', '=D{12}/(1+D{5})', 'num4', 'מח״מ / (1 + תשואה)'),
         ('תשואה חדשה', 0.07, 'pct'), ('שינוי משוער במחיר', '=-D{14}*(D{15}-D{5})', 'pct', 'מינוס מח״מ מתואם × שינוי בתשואה', -0.0263),
         ('שלב 6: השינוי בפועל',), ('מחיר בתשואה החדשה', '=NPV(D{15},C{8}:C{10})', 'num'), ('שינוי בפועל', '=D{18}/C{11}-1', 'pct', 'מחיר חדש / מחיר היום - 1', -0.0258),
         ('מסיחים: 2.79% = בלי תיאום; 2.77% = מח״מ בחלוקה ב-100; 2.72% = שינוי בש״ח חלקי 100; עלייה = סימן הפוך.',), ('התשובה: ג. קירוב: ירידה של 2.63%. בפועל: ירידה של 2.58%',)]),
}

LETTERS = 'אבגדה'
DLF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'micro-booklet-build')   # David Libre, the font of the original booklet
import matplotlib
DJV = os.path.join(os.path.dirname(matplotlib.__file__), 'mpl-data', 'fonts', 'ttf', 'DejaVuSans.ttf')   # the stars, as in the original
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
# measured on the original pages: text from 68.4 to 512.6, the bar of an exercise at 522.5 to 526.9, the double bar of a solution beside it
CSS = '''@font-face{font-family:DJ;src:url("DejaVuSans.ttf")}@font-face{font-family:DL;src:url("DavidLibre-Regular.ttf");font-weight:400}@font-face{font-family:DL;src:url("DavidLibre-Bold.ttf");font-weight:700}
@page{size:595.28pt 841.89pt;margin:74pt 68.4pt 72pt 68.4pt}
html{direction:rtl}body{font-family:DL;font-size:12pt;line-height:18pt;margin:0;color:#000;text-align:justify}
.blk{border-right:4.4pt solid #000;padding-right:9.9pt;padding-bottom:2pt}.sb{border-right:3.4pt double #000;margin-top:8pt}
.hd{display:flex;align-items:baseline;justify-content:space-between;padding:2pt 0 3pt;margin-bottom:7pt;border-bottom:.7pt solid #000}
.hd .r{display:flex;align-items:baseline}.hd .w{font-weight:700;font-size:12.5pt}.hd .gap{display:inline-block;width:40pt}.hd .t{font-size:10.5pt}
.hd .l{display:flex;align-items:baseline;gap:6pt;font-size:10pt}.hd .st{font-family:DJ;font-size:9pt}.keep{break-inside:avoid}
.hd .toc{border:.8pt solid #000;font-size:8.5pt;padding:0 3pt;line-height:12pt}
p{margin:0 0 5pt}ol.o{list-style:none;padding:0;margin:3pt 0 0}ol.o li{position:relative;padding-right:27pt;margin:0;text-align:right}ol.o li b.k{position:absolute;right:0}
.n{direction:ltr;unicode-bidi:isolate}.f{direction:ltr;text-align:right;font-size:11.5pt;margin:4pt 16.5pt 6pt 0}
.cap{font-weight:700;font-size:10.5pt;text-align:center;margin:6pt 0 2pt}table{border-collapse:collapse;font-size:10.5pt;line-height:14pt}
table.t{margin:0 auto 8pt}th,td{border:.7pt solid #000;padding:2pt 9pt;text-align:center}th{font-weight:700}
.xcap{font-weight:700;font-size:10.5pt;margin:4pt 11.5pt 2pt 0}table.xl{margin:0 8pt 6pt 0}table.xl td,table.xl th{text-align:right}td.a{direction:ltr;text-align:left!important}td.tot{font-weight:700;text-align:center!important}
h4{font-size:12pt;margin:8pt 0 1pt}.solh{font-weight:700;font-size:12.5pt;border-bottom:.7pt solid #000;padding:2pt 0 3pt;margin-bottom:7pt}
.ans{border:1.2pt solid #000;display:inline-block;padding:3pt 9pt;font-weight:700;margin:10pt 0 6pt}
ul.why .n{white-space:nowrap}ul.why{margin:2pt 0 0;padding-right:17pt;font-size:11pt;line-height:17pt;text-align:right}'''


def html(key, kind):
    X = NEWX[key]
    stars = '★' * X['stars'] + '☆' * (5 - X['stars'])
    ex = (f'<div class="blk"><div class="hd"><div class="r"><span class="w">תרגיל</span><span class="gap"></span><span class="t">{X["title"]}</span></div>'
          f'<div class="l"><span>רמת קושי <span class="st">{stars}</span></span><span class="toc">לתוכן העניינים</span></div></div>{X["ex"]}'
          '<ol class="o">' + ''.join(f'<li><b class="k">{LETTERS[i]}.</b>{o}</li>' for i, o in enumerate(X['opts'])) + '</ol></div>')
    sol = ('' if kind == 'ex' else f'<div class="blk sb"><div class="solh">פתרון</div>{X["sol"]}<div class="ans">התשובה הנכונה: {X["ans"]}</div>'
           '<ul class="why">' + ''.join(f'<li>{w}</li>' for w in X['why']) + '</ul></div>')
    return f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{ex}{sol}</body></html>'


def render(key, kind):
    """The exercise (kind 'ex') or the exercise and its solution, as pages of the booklet's size; the number is drawn by the caller."""
    d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
    for f in ('DavidLibre-Regular.ttf', 'DavidLibre-Bold.ttf'): shutil.copy(os.path.join(DLF, f), d)
    shutil.copy(DJV, d)
    open(os.path.join(d, 'x.html'), 'w', encoding='utf8').write(html(key, kind))
    out = os.path.join(d, 'x.pdf')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', f'--user-data-dir={d}/p', '--no-pdf-header-footer', '--virtual-time-budget=5000',
                    f'--print-to-pdf={out}', 'file://' + os.path.join(d, 'x.html')], capture_output=True, timeout=180)
    doc = fitz.open(out)
    names = {f[3].split('+')[-1] for p in doc for f in p.get_fonts()}
    assert any('DavidLibre' in n or 'David-Libre' in n for n in names), ('David Libre did not load', names)
    return doc


def word_span(page):
    """The ״תרגיל״ of the header: where the number goes, at its left."""
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if abs(s['size'] - 12.5) < .3 and s['text'].strip() == 'תרגיל': return s
    raise AssertionError('no exercise header on the first page')
