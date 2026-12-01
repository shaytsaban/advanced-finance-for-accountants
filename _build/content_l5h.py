# Lesson 5 and lesson 6 helpers (Shay, 2026-12-01: lesson 5 stopped at slide 26; the rest of duration opens lesson 6, which needs the same sheets).
import datetime as _dtm
_days = lambda a, b, plus: (_dtm.date(*b) - _dtm.date(*a)).days + plus
_npv = lambda r, cf: sum(c / (1 + r) ** t for t, c in enumerate(cf, 1))
_dur = lambda r, cf: sum(t * c / (1 + r) ** t for t, c in enumerate(cf, 1)) / _npv(r, cf)

def _tb_sheet(price_mode, d1, d2, plus):
    """A T-bill sheet: days to maturity, years, and the annual yield (RATE) or the price (PV)."""
    lab = 'תשואה שנתית לפדיון' if price_mode else 'מחיר (אגורות)'
    d = {'A1': 'ערך נקוב (אגורות)', 'A2': lab, 'A4': 'ימים לפדיון', 'A5': 'שנים לפדיון', 'A6': 'מחיר היום (אגורות)' if price_mode else 'תשואה שנתית לפדיון'}
    dd = f'=DATE({d2[0]},{d2[1]},{d2[2]})-DATE({d1[0]},{d1[1]},{d1[2]})' + ('+1' if plus else '')
    s = {'B4': dd, 'B5': '=B4/365', 'B6': '=-PV(B2,B5,0,B1)' if price_mode else '=RATE(B5,0,-B2,B1)'}
    when = 'בבוקר, ולכן ועוד 1' if plus else 'בשער הנעילה, ולכן בלי תוספת'
    steps = [dict(cells={'B4': dd}, note=f'שלב 1, ימים לפדיון: הפרש התאריכים, {when}: {dd}.'),
             dict(cells={'B5': '=B4/365'}, note='שלב 2, שנים: הימים חלקי 365, =B4/365. כך התוצאה תהיה שנתית.'),
             dict(cells={'B6': s['B6']}, note=('שלב 3, המחיר: ' + s['B6'] + '. PV מחזיר מספר שלילי, כי זה מה שמשלמים, ולכן הסימן מינוס לפני הפונקציה. קופון 0, ו-100 בפדיון.') if price_mode else
                  ('שלב 3, התשואה: ' + s['B6'] + '. המחיר נכנס בסימן שלילי, הקופון 0, ובפדיון 100. אותה תוצאה גם ב-=(B1/B2)^(1/B5)-1.'))]
    traps = {'B4': [(dd[:-2] if plus else dd + '+1', 'בדקו מתי נקנה המק״מ: בבוקר מוסיפים 1, בשער הנעילה לא.')], 'B5': [('=B4/360', 'בשנה 365 ימים.')]}
    if price_mode: traps['B6'] = [('=PV(B2,B5,0,B1)', 'הסימן הפוך: PV מחזיר מספר שלילי, כי זה מה שמשלמים. המחיר חיובי: =-PV(B2,B5,0,B1).')]
    else: traps['B6'] = [('=RATE(B5,0,B2,B1)', 'המחיר נכנס בסימן שלילי: =RATE(B5,0,-B2,B1).'), ('=RATE(B4,0,-B2,B1)', 'זו תשואה ליום. מספר התקופות הוא בשנים, B5.')]
    hints = ['ימים לפדיון: =DATE(שנה,חודש,יום) של הפדיון, פחות DATE של יום הקנייה. ' + ('בבוקר: ועוד 1.' if plus else 'בשער הנעילה: בלי תוספת.'), 'שנים: =B4/365.',
             'מחיר: =-PV(B2,B5,0,B1).' if price_mode else 'תשואה: =RATE(B5,0,-B2,B1).']
    fmt = {'B6': 'num2' if price_mode else 'pct2', 'B5': 'num4'}
    if price_mode: fmt['B2'] = 'pct2'
    return d, s, steps, hints, traps, fmt

def _cs_sheet():
    d = {'A1': 'ערך נקוב', 'A2': 'ריבית נקובה שנתית', 'A3': 'תשואה לפדיון', 'A5': 'קופון שנתי', 'A6': 'שווי: קופון חלקי תשואה', 'A7': 'בדיקה ב-PV, 999 שנים'}
    s = {'B5': '=B1*B2', 'B6': '=B5/B3', 'B7': '=-PV(B3,999,B5,0)'}
    steps = [dict(cells={'B5': '=B1*B2'}, note='שלב 1, הקופון: ריבית נקובה כפול ערך נקוב, =B1*B2.'),
             dict(cells={'B6': '=B5/B3'}, note='שלב 2, השווי: הקופון חלקי התשואה, =B5/B3.'),
             dict(cells={'B7': '=-PV(B3,999,B5,0)'}, note='שלב 3, בדיקה: PV עם 999 שנים ו-0 בפדיון, כי הקרן לא חוזרת. התוצאה כמעט זהה, כי תשלומים רחוקים כמעט לא שווים דבר היום.')]
    traps = {'B6': [('=B5*B3', 'כפלתם. השווי הוא הקופון חלקי התשואה: =B5/B3.'), ('=B2/B3', 'זה היחס בין שני האחוזים. חסר הערך הנקוב: קודם הקופון בש״ח, B5.')]}
    return d, s, steps, ['קופון: =B1*B2.', 'שווי: =B5/B3.', 'בדיקה: =-PV(B3,999,B5,0).'], traps, {'B2': 'pct0', 'B3': 'pct0', 'B6': 'num2', 'B7': 'num2'}

def _dur_sheet(N, last_label):
    r0 = 6; last = r0 + N - 1
    d = {'A1': 'ערך נקוב', 'A2': 'ריבית נקובה', 'A3': 'תשואה לפדיון', 'A5': 'שנה', 'B5': 'תזרים', 'C5': 'ערך נוכחי', 'D5': 'שנה × ערך נוכחי',
         **{f'A{r0 + t - 1}': t for t in range(1, N + 1)}, f'A{last + 2}': 'מחיר', f'A{last + 3}': last_label}
    s = {**{f'B{r}': '=B$1*B$2' for r in range(r0, last)}, f'B{last}': '=B1*B2+B1',
         **{f'C{r}': f'=B{r}/(1+B$3)^A{r}' for r in range(r0, last + 1)}, **{f'D{r}': f'=A{r}*C{r}' for r in range(r0, last + 1)},
         f'C{last + 2}': f'=SUM(C{r0}:C{last})', f'D{last + 3}': f'=SUM(D{r0}:D{last})/C{last + 2}'}
    # Shay, 2026-12-01: the four stages as he ran them in class: cash flows beside their timing, a present value for each, the weighted column, the ratio of the sums
    steps = [dict(cells={**{f'B{r}': '=B$1*B$2' for r in range(r0, last)}, f'B{last}': '=B1*B2+B1'}, note=f'שלב 1, התזרימים לצד עיתוי קבלתם: בעמודה A השנה, ובעמודה B מה שמתקבל בה. קופון בכל שנה, ובשנה {N} גם הערך הנקוב.', sel=f'B{r0}', sel2=f'B{last}'),
             dict(cells={f'C{r}': f'=B{r}/(1+B$3)^A{r}' for r in range(r0, last + 1)}, note=f'שלב 2, ערך נוכחי לכל תזרים בנפרד: התזרים חלקי 1 ועוד התשואה, בחזקת עיתוי הקבלה שלו. =B{r0}/(1+B¤3)^A{r0}, וגוררים למטה.', sel=f'C{r0}', sel2=f'C{last}'),
             dict(cells={f'D{r}': f'=A{r}*C{r}' for r in range(r0, last + 1)}, note='שלב 3, העמודה המשוקללת: בכל שורה, השנה כפול הערך הנוכחי שחושב בה. כך תשלום רחוק מקבל משקל גדול יותר.', sel=f'D{r0}', sel2=f'D{last}'),
             dict(cells={f'C{last + 2}': s[f'C{last + 2}'], f'D{last + 3}': s[f'D{last + 3}']}, note=f'שלב 4, המח״מ: סכום העמודה המשוקללת חלקי סכום הערכים הנוכחיים. סכום הערכים הנוכחיים הוא המחיר, {s[f"C{last + 2}"]}, והמח״מ {s[f"D{last + 3}"]}.', sel=f'C{last + 2}', sel2=f'D{last + 3}')]
    traps = {f'D{last + 3}': [(f'=SUM(D{r0}:D{last})', 'חסר החילוק במחיר. המח״מ הוא ממוצע, ולכן מחלקים בסכום המשקלים.')],
             f'C{r0 + 1}': [(f'=B{r0 + 1}/(1+B$3)', 'כל תשלום מהוון לפי השנה שלו: בחזקת A' + str(r0 + 1) + '.')]}
    hints = ['קופון: =B¤1*B¤2. בשנה האחרונה גם הערך הנקוב.', f'ערך נוכחי: =B{r0}/(1+B¤3)^A{r0}. מחיר: SUM על עמודה C.', f'עמודה D: =A{r0}*C{r0}. מח״מ: סכום D חלקי המחיר.']
    return d, s, steps, hints, traps, f'=B{r0}/(1+B¤3)^A{r0}   =A{r0}*C{r0}   ' + s[f'D{last + 3}']

def _rate_mc_sheet(yrs, y_new):
    d = {'A1': 'ערך נקוב', 'A2': 'ריבית נקובה', 'A3': 'תשואה חדשה', 'A5': 'שנים לפדיון', 'B5': 'מחיר חדש', 'C5': 'שינוי במחיר', **{f'A{6 + i}': y for i, y in enumerate(yrs)}}
    s = {**{f'B{6 + i}': f'=-PV(B$3,A{6 + i},B$1*B$2,B$1)' for i in range(len(yrs))}, **{f'C{6 + i}': f'=B{6 + i}/B$1-1' for i in range(len(yrs))}}
    last = 5 + len(yrs)
    steps = [dict(cells={f'B{6 + i}': s[f'B{6 + i}'] for i in range(len(yrs))}, note='שלב 1, המחיר בתשואה החדשה: PV עם קופון קבוע וערך נקוב בסוף. היום כולן ב-100, כי הקופון שווה לתשואה.', sel='B6', sel2=f'B{last}'),
             dict(cells={f'C{6 + i}': s[f'C{6 + i}'] for i in range(len(yrs))}, note='שלב 2, השינוי באחוזים: המחיר החדש חלקי 100, פחות 1. ככל שהאג״ח ארוכה יותר, השינוי גדול יותר.', sel='C6', sel2=f'C{last}')]
    return d, s, steps, {'B2': 'pct0', 'B3': 'pct0', **{f'B{6 + i}': 'num2' for i in range(len(yrs))}, **{f'C{6 + i}': 'pct2' for i in range(len(yrs))}}

