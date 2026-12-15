# Shared by lessons 6 and 7 (Shay, 2026-12-08: lesson 6 stopped at slide 29; portfolio duration and immunization moved to lesson 7).
# The glossary of duration terms, the slide wrapper with its reminder link, and the drawing helpers.
# Lesson 6: duration in different situations, and duration as an approximation of the percentage change in the price.
# Shay, 2026-12-01: lesson 5 stopped at slide 26, after the duration of a 10-year bond; what was left of duration opens this lesson.
# Shay, 2026-12-02: the next lesson continues duration in different situations, including how duration approximates the percentage change in the
# price for a change in the yield. Indexed bonds move to lesson 7. Source: the old duration chapter (5א) of the exercise file, since 2026-12-08 cut into chapter 6.
# Shay, 2026-12-03: a more gradual recap of duration, a much more gradual path to immunization, and measured, well explained work processes.
# The lesson opens with a full summary of the central processes of lesson 5: an explanatory flowchart, and two recap Excel exercises.
# So the approximation comes before immunization: equal durations move by the same percentage, and that is why immunization works.
_A10 = [5] * 9 + [105]
assert round(_dur(.05, _A10) / 1.05, 4) == 7.7217 and round(_npv(.06, _A10) / 100 - 1, 4) == -0.0736
assert round(_npv(.05, [4, 4, 4, 104]), 2) == 96.45 and round(sum(t * .5 * c / 1.05 ** t for t, c in enumerate([4, 4, 4, 104], 1)) / _npv(.05, [4, 4, 4, 104]), 2) == 1.89
assert round(_dur(.06, [118, 112, 106]), 2) == 1.93
# recap A: a T-bill bought on 14.7.2026 in the morning at 98.1, and a consol with a 6% coupon at 5%, then at 6%
assert _days((2026, 7, 14), (2026, 12, 31), 1) == 171 and round((100 / 98.1) ** (365 / 171) - 1, 4) == 0.0418
# recap B: a 4-year 7% bond at 7%, repriced at 8%; the same bond opens part 3, where the duration gives the change in one number
_RB = [7, 7, 7, 107]
assert round(_dur(.07, _RB), 2) == 3.62 and round(_npv(.08, _RB), 2) == 96.69 and round(_npv(.08, _RB) / 100 - 1, 4) == -0.0331 and round(_dur(.07, _RB) / 1.07, 2) == 3.39
# immunization (part 4): a single payment in 6 years worth 1,000 at 5%, a 2-year and an 8-year zero coupon bond, a third and two thirds
_IMM = lambda r, wx: 1000 * wx * 1.05 ** 2 / (1 + r) ** 2 + 1000 * (1 - wx) * 1.05 ** 8 / (1 + r) ** 8 - 1000 * 1.05 ** 6 / (1 + r) ** 6
assert [round(_IMM(r, 1 / 3), 2) for r in (.04, .05, .06)] == [0.39, 0.0, 0.34] and [round(_IMM(r, 0), 2) for r in (.04, .06)] == [20.47, -17.74]


# Shay, 2026-12-08: the lesson is a very soft landing. A student who does not remember what duration is, or what it serves, must be able to click
# anywhere and get a meaning. So: every term of the lesson is in the glossary; the first mention of each term on every slide is a link (AUTO);
# the flowchart boxes and the work stages are links; and the top line of every slide carries a reminder link.
G.update({
 'dur': dict(h='מח״מ, משך חיים ממוצע (D)', en='Duration', p='בממוצע, בעוד כמה שנים המחזיק מקבל את כספו. למה הוא משמש: הוא אומר מראש כמה מחיר האג״ח יזוז כשהריבית בשוק תשתנה.',
             f='ממוצע של מועדי התשלומים, כשכל מועד נשקל לפי הערך הנוכחי של התשלום בו, חלקי מחיר האג״ח. המח״מ הוא מדד לרגישות המחיר לשינוי בתשואה לפדיון.',
             ex='אג״ח ל-3 שנים, קופון 6% ותשואה 6%: מח״מ של 2.83 שנים. אג״ח ל-10 שנים, קופון 5%: 8.11, ולכן המחיר שלה זז הרבה יותר.',
             tr='מח״מ ארוך, מחיר רגיש יותר לריבית. באג״ח עם קופונים, המח״מ קצר מהזמן עד הפדיון.'),
 'balance': dict(h='נקודת האיזון', en='Balance point', p='הדרך לראות מח״מ: מניחים כל תשלום כמשקולת על ציר הזמן. המח״מ הוא הנקודה שבה הציר מתאזן.',
                 f='מרכז הכובד של הערכים הנוכחיים של התזרימים על ציר הזמן.', ex='אג״ח ל-3 שנים עם קופון: הציר מתאזן ב-2.83, קצת לפני שנה 3.', tr='קופון גדול יותר מושך את נקודת האיזון אל ההווה.'),
 'sens': dict(h='רגישות לריבית', en='Interest rate sensitivity', p='בכמה אחוזים המחיר משתנה כשהתשואה לפדיון משתנה.', f='שיעור השינוי במחיר האג״ח לכל שינוי בתשואה לפדיון. הוא גדל עם המח״מ.',
              ex='התשואה עלתה מ-5% ל-8%: אג״ח ל-10 שנים ירדה ב-20.13%, ואג״ח ל-20 שנה ב-29.45%.', tr='תשואה עולה, מחיר יורד. תשואה יורדת, מחיר עולה.'),
 'st1': dict(h='שלב 1: התזרימים לצד עיתוי קבלתם', en='Stage 1: cash flows and their timing', p='כותבים עמודת שנה, ולצידה מה שמתקבל בכל שנה.', f='לוח התזרימים של האג״ח: קופון בכל תקופה, ובתקופה האחרונה גם הערך הנקוב.',
             ex='אג״ח ל-3 שנים, קופון 6%: 6, 6 ו-106. בגיליון: =B¤1*B¤2, ובשורה האחרונה =B1*B2+B1.', tr='בשורה האחרונה מתקבל גם הערך הנקוב, לא רק הקופון.'),
 'st2': dict(h='שלב 2: ערך נוכחי לכל תזרים בנפרד', en='Stage 2: a present value for each cash flow', p='כמה שווה היום כל תשלום: התשלום חלקי 1 ועוד התשואה, בחזקת השנה שלו.', f='היוון של כל תזרים בתשואה לפדיון, לפי מועד קבלתו. סכום העמודה הוא מחיר האג״ח.',
             ex='6 בעוד שנה, בתשואה של 6%: 5.66. בגיליון: =B6/(1+B¤3)^A6, וגוררים למטה.', tr='כל תזרים מהוון בחזקת השנה שלו, לא בחזקת 1.'),
 'st3': dict(h='שלב 3: עמודה משוקללת', en='Stage 3: the weighted column', p='בכל שורה: השנה כפול הערך הנוכחי של אותה שנה.', f='מכפלת מועד התשלום בערך הנוכחי שלו. כך תשלום רחוק ותשלום גדול מקבלים משקל גדול בממוצע.',
             ex='שנה 3, ערך נוכחי 89.00: 3 כפול 89.00 הם 267.00. בגיליון: =A8*C8.', tr='מכפילים בערך הנוכחי, לא בתזרים עצמו.'),
 'st4': dict(h='שלב 4: המח״מ', en='Stage 4: the duration', p='סכום העמודה המשוקללת, חלקי המחיר.', f='היחס בין סכום המועדים המשוקללים לבין סכום הערכים הנוכחיים, שהוא מחיר האג״ח. התוצאה בשנים.',
             ex='283.34 חלקי 100: 2.83 שנים. בגיליון: =SUM(D6:D8)/C10.', tr='מחלקים במחיר, גם כשהוא אינו 100. לא בערך הנקוב.'),
 'wcol': dict(h='עמודה משוקללת', en='Weighted column', p='העמודה שבה כל שנה מוכפלת בערך הנוכחי של התשלום באותה שנה.', f='מכפלת מועד התשלום בערך הנוכחי שלו, לכל שורה בלוח. סכומה הוא המונה של המח״מ.',
              ex='שנה 2, ערך נוכחי 5.34: 10.68.', tr='סכום העמודה לבדו אינו המח״מ. מחלקים אותו במחיר.'),
 'reprice': dict(h='תמחור מחדש', en='Repricing', p='מחשבים שוב את מחיר האג״ח, עם אותם תזרימים, בתשואה החדשה.', f='היוון אותו לוח תזרימים בתשואה לפדיון החדשה. שיעור השינוי: המחיר החדש חלקי המחיר הישן, פחות 1.',
                 ex='אג״ח ל-4 שנים, קופון 7%: ב-7% שווה 100, וב-8% שווה 96.69. ירידה של 3.31%. בגיליון: =NPV(B14,B6:B9).', tr='התזרימים לא משתנים. משתנה רק התשואה שבה מהוונים.'),
 'mdur': dict(h='מח״מ מתואם', en='Modified duration', p='המח״מ, חלקי 1 ועוד התשואה. הוא אומר בכמה אחוזים בערך ישתנה המחיר לכל נקודת אחוז בתשואה.', f='המח״מ חלקי (1 + r). שיעור השינוי במחיר הוא בקירוב מינוס המח״מ המתואם כפול השינוי בתשואה.',
              ex='מח״מ 8.11, תשואה 5%: 8.11 חלקי 1.05 הם 7.72. עלייה של 1% בתשואה: ירידה של כ-7.72% במחיר.', tr='לא שוכחים לחלק ב-1 ועוד התשואה, ולא שוכחים את המינוס.'),
 'apx': dict(h='הקירוב של המח״מ', en='Duration approximation', p='דרך מהירה לדעת בכמה אחוזים ישתנה המחיר, בלי לבנות את הטבלה מחדש.', f='שיעור השינוי במחיר שווה בקירוב למינוס המח״מ המתואם כפול השינוי בתשואה לפדיון.',
             ex='מח״מ מתואם 3.39, והתשואה עולה ב-1%: ירידה של כ-3.39%. בפועל: 3.31%.', tr='הקירוב טוב לשינוי קטן בתשואה. הוא מגזים בירידה וממעיט בעלייה.'),
 'zero': dict(h='אג״ח אפס קופון', en='Zero coupon bond', p='אג״ח בלי קופונים: תשלום אחד בלבד, בפדיון.', f='אג״ח שכל התזרים שלה הוא הערך הנקוב במועד הפדיון. לכן המח״מ שלה שווה לזמן עד הפדיון.',
              ex='אג״ח אפס קופון ל-8 שנים: מח״מ של 8 שנים, בלי חישוב.', tr='מק״מ הוא אג״ח אפס קופון קצרה.'),
 'semi': dict(h='קופון חצי שנתי', en='Semiannual coupon', p='הקופון משולם פעמיים בשנה, חצי בכל פעם.', f='התקופה בלוח היא חצי שנה: מהוונים בתשואה לחצי שנה, בחזקת מספר חצאי השנה. את המועד למח״מ כותבים בשנים.',
              ex='ריבית נקובה 8% לשנה על 100: קופון של 4 כל חצי שנה. התשלום הרביעי: מהוון בחזקת 4, ומוכפל ב-2 שנים.', tr='אם מכפילים במספר חצאי השנה, המח״מ יוצא בחצאי שנים.'),
 'pdur': dict(h='מח״מ של תיק', en='Portfolio duration', p='ממוצע של המח״מים של האג״ח בתיק, כשכל אג״ח נשקלת לפי השווי שלה.', f='סכום המכפלות של משקל כל נכס במח״מ שלו. המשקל: שווי הנכס חלקי שווי התיק.',
              ex='400 ש״ח במח״מ 2, ו-600 ש״ח במח״מ 8: 0.4 כפול 2, ועוד 0.6 כפול 8, הם 5.6 שנים.', tr='לא ממוצע פשוט. שוקלים לפי שווי.'),
 'weight': dict(h='משקל בתיק', en='Portfolio weight', p='איזה חלק מהתיק מושקע בנכס.', f='שווי הנכס חלקי שווי התיק כולו. סכום המשקלים הוא 1.', ex='400 ש״ח מתוך תיק של 1,000 ש״ח: משקל של 40%.', tr='המשקל לפי שווי היום, לא לפי ערך נקוב.'),
 'liab': dict(h='התחייבות', en='Liability', p='סכום שצריך לשלם בעתיד.', f='תשלום עתידי ידוע. שוויו היום הוא הערך הנוכחי שלו, והמח״מ של תשלום יחיד הוא מועד התשלום.',
              ex='חברת ביטוח צריכה לשלם 1,340.10 ש״ח בעוד 6 שנים. בתשואה של 5%, השווי היום 1,000, והמח״מ 6.', tr='כשהריבית יורדת, שווי ההתחייבות עולה.'),
 'imm': dict(h='חיסון פיננסי', en='Immunization', p='בונים תיק נכסים שממשיך לכסות התחייבות, גם כשהריבית משתנה.', f='התאמת תיק הנכסים להתחייבות בשתי דרישות: שווי שווה היום, ומח״מ שווה. כך שינוי בתשואה משנה את שני הצדדים באותו שיעור בקירוב.',
             ex='התחייבות במח״מ 6: שליש מהכסף באג״ח במח״מ 2, ושני שלישים באג״ח במח״מ 8. מח״מ התיק: 6.', tr='שתי הדרישות יחד: שווי שווה וגם מח״מ שווה.'),
 'surplus': dict(h='עודף (גירעון)', en='Surplus (deficit)', p='שווי הנכסים פחות שווי ההתחייבות. תוצאה חיובית היא עודף. תוצאה שלילית היא גירעון, והיא נכתבת בסוגריים.',
                 f='ההפרש בין שווי תיק הנכסים לבין הערך הנוכחי של ההתחייבות, באותה תשואה.', ex='אג״ח ששווה 926.97 ש״ח מול התחייבות ששווה 944.71 ש״ח: גירעון של 17.74 ש״ח.', tr='בודקים אותו בכמה תשואות, לא רק בתשואה של היום.'),
 'lever': dict(h='המנוף: המשקלים בחיסון', en='Lever rule', p='כל אג״ח מקבלת את המרחק של האג״ח השנייה מההתחייבות, חלקי המרחק בין שתי האג״ח.', f='משקל האג״ח הקצרה: מח״מ הארוכה פחות מח״מ ההתחייבות, חלקי מח״מ הארוכה פחות מח״מ הקצרה. הארוכה מקבלת את השאר.',
              ex='מח״מ 2 ו-8, התחייבות 6: הקצרה מקבלת 2 מתוך 6, כלומר שליש. בגיליון: =(B4-B2)/(B4-B3).', tr='האג״ח הקרובה להתחייבות מקבלת את המשקל הגדול.'),
})
AUTO.extend([('מח״מ מתואם', 'mdur'), ('מח״מ של תיק', 'pdur'), ('מח״מ', 'dur'), ('אפס קופון', 'zero'), ('קופון חצי שנתי', 'semi'), ('תשואה לפדיון', 'ytm'), ('ערך נוכחי', 'pv'), ('הערך הנוכחי', 'pv'),
             ('מק״מ', 'tbill'), ('אג״ח צמיתה', 'consol'), ('אג״ח לשיעורין', 'amort'), ('חיסון', 'imm'), ('תמחור מחדש', 'reprice'), ('מתמחרים מחדש', 'reprice'), ('עמודה משוקללת', 'wcol'),
             ('העמודה המשוקללת', 'wcol'), ('התחייבות', 'liab'), ('קירוב', 'apx'), ('נקודת האיזון', 'balance'), ('משקל', 'weight'), ('מנוף', 'lever'), ('גירעון', 'surplus'), ('קופון', 'coupon')])
_S0 = S


# the term the top-line link opens, and its words. Lesson 8 points each slide at what that slide uses (״שכחתם?״); lessons 6 and 7 keep this default
REMIND = ('dur', 'תזכורת: מה זה מח״מ?')


def S(sid, title, h, body, kick=None, cls='', kind='slide'):
    """Every slide of this lesson carries, in its top line, a link that says what duration is and what it serves."""
    if kick and MODE == 'deck': kick += f' · [[{REMIND[0]}|{REMIND[1]}]]'
    _S0(sid, title, h, body, kick, cls, kind)


def _tg(key, inner):
    """A diagram element that opens a glossary term when clicked."""
    return f'<g data-t="{key}" style="cursor:help">{inner}</g>'


# stage colors, as Shay drew them in class (lesson 5): green the cash flows, pink the present values, orange the weighted column, navy the ratio
_G = {1: ('#2e9e4f', '#e6f6e1', '#14532d'), 2: ('#c2338f', '#fbe3f3', '#7a1d5a'), 3: ('#d98a00', '#ffefd2', '#7a4a00'), 4: ('#1b2d55', '#eef1f8', '#16213a')}


def _stg(k, head, body, n):
    return ST(n, f'<b class="sh">{TX(head)}</b><div class="lg">{body}</div>', cls=f'card stg g{k}')


def _rt(head, rows, cls=''):
    """A table whose rows (or single cells) are revealed on click. A row is (click, cells); a cell is text or (click, text)."""
    h = ''.join(f'<th>{TX(x)}</th>' for x in head)
    b = ''
    for n, cells in rows:
        tds = ''
        for c in cells:
            if isinstance(c, tuple): tds += f'<td>{ST(c[0], TX(c[1]))}</td>'
            else: tds += f'<td>{ST(n, TX(c)) if n else TX(c)}</td>'
        b += f'<tr>{tds}</tr>'
    return f'<table class="tbl2 {cls}"><tr>{h}</tr>{b}</table>'


def _flow(steps, badge, label, H=230):
    """A recipe flowchart, read from right to left: one box per step, an arrow between boxes, and the worked numbers in a badge."""
    W = 1160; n = len(steps); gap = 40; bw = (W - 80 - (n - 1) * gap) / n
    p = []
    for i, (k, ln) in enumerate(steps):
        sk, fl, col = _G[k]
        x = W - 40 - (i + 1) * bw - i * gap
        p.append(GS(i + 1, NODE(x, 30, bw, 124, '', fl, sk, col, 19, ln), 'pop'))
        if i: p.append(GS(i + 1, ARW(x + bw + gap - 4, 92, x + bw + 4, 92, '#1b2d55', 3), 'draw'))
    if badge: p.append(GS(n + 1, BADGE(W / 2, 200, badge, '#ff6a4d', fs=18), 'pop'))
    return DIAG(''.join(p), W, H, label)


# the approximation sheet: a duration table, then the approximation next to the exact repricing (lesson 6, part 3; the recap of lesson 7)
def _apx_sheet(N, dr):
    """A duration table, and then the approximation next to the exact repricing."""
    d, s, steps, hints, traps, rm = _dur_sheet(N, 'מח״מ (שנים)')
    last = 5 + N; P, D = f'C{last + 2}', f'D{last + 3}'
    a = last + 5
    d.update({f'A{a}': 'מח״מ מתואם', f'A{a + 1}': 'שינוי בתשואה', f'D{a + 1}': dr, f'A{a + 2}': 'שינוי משוער במחיר', f'A{a + 3}': 'מחיר בתשואה החדשה', f'A{a + 4}': 'שינוי בפועל'})
    s.update({f'D{a}': f'={D}/(1+B3)', f'D{a + 2}': f'=-D{a}*D{a + 1}', f'D{a + 3}': f'=NPV(B3+D{a + 1},B6:B{last})', f'D{a + 4}': f'=D{a + 3}/{P}-1'})
    steps = steps + [dict(cells={f'D{a}': s[f'D{a}']}, note=f'שלב 5, מח״מ מתואם: המח״מ חלקי 1 ועוד התשואה, {s[f"D{a}"]}.'),
                     dict(cells={f'D{a + 2}': s[f'D{a + 2}']}, note=f'שלב 6, הקירוב: מינוס המח״מ המתואם כפול השינוי בתשואה, {s[f"D{a + 2}"]}.'),
                     dict(cells={f'D{a + 3}': s[f'D{a + 3}'], f'D{a + 4}': s[f'D{a + 4}']}, note='שלב 7, הבדיקה: מתמחרים מחדש את אותו לוח בתשואה החדשה, ומשווים לקירוב.', sel=f'D{a + 3}', sel2=f'D{a + 4}')]
    traps[f'D{a}'] = [(f'={D}*(1+B3)', 'כפלתם. המח״מ המתואם הוא המח״מ חלקי 1 ועוד התשואה.')]
    traps[f'D{a + 2}'] = [(f'=D{a}*D{a + 1}', 'חסר המינוס: כשהתשואה עולה, המחיר יורד.')]
    hints = hints + [f'מח״מ מתואם: ={D}/(1+B3). קירוב: =-D{a}*D{a + 1}.', f'בדיקה: =NPV(B3+D{a + 1},B6:B{last}), ושינוי: חלקי המחיר, פחות 1.']
    fmt = {'B2': 'pct0', 'B3': 'pct0', **{f'C{r}': 'num2' for r in range(6, last + 3)}, **{f'D{r}': 'num2' for r in range(6, a + 1)}, f'D{a + 1}': 'pct2', f'D{a + 2}': 'pct2', f'D{a + 3}': 'num2', f'D{a + 4}': 'pct2'}
    return d, s, steps, hints, traps, fmt, f'={D}/(1+B3)   =-D{a}*D{a + 1}'
