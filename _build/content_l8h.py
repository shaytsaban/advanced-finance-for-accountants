# Shared by lessons 8 and 9: the refresher terms, the exercise slide (EX8), the scenes of the animated practice, and the appendix on why we multiply.
# Shay, 2026-12-22 (the shape of an exercise): ״סטודנט יוכל לקבל שאלה ברורה לרבות אמריקאית ולפתור אותה באקסל נלווה בשלבים ברורים מאד״. One request, five
# answers, the stages in words beside the sheet, one explanation box (l8lab.js). Every number of the question has its own cell.
# Shay, 2026-12-22, after the lesson: his notes from class are a card under the stages (learn=); students did not follow why the first exercises multiply
# before they divide, so those carry a button that explains it on the spot (whym=) and leads to an illustrated appendix (WHYAPP). No formula that was not
# taught: the change in value is either the estimate by the adjusted duration, or a new value from the cash flows.
G.update({
 'rfpv': dict(h='שכחתם? שווי היום של תשלום עתידי', en='Refresher: present value',
               p='מחלקים את התשלום ב-1 ועוד התשואה, פעם אחת לכל שנה שנותרה עד התשלום.',
               f='ערך נוכחי של תשלום יחיד: התשלום חלקי 1 ועוד התשואה, בחזקת מספר השנים. כשהתשואה יורדת, מחלקים במספר קטן יותר, והשווי היום עולה.',
               ex='1,340.10 ש״ח בעוד 6 שנים, בתשואה של 5%: 1,340.10 חלקי 1.05 בחזקת 6, כלומר 1,000 ש״ח. בתשואה של 4%: 1,059.10. בגיליון: =B3/(1+B5)^6.',
               tr='מעלים בחזקת מספר השנים. לא כופלים את התשואה במספר השנים.'),
 'rfone': dict(h='שכחתם? המח״מ של תשלום אחד', en='Refresher: one payment',
                p='מח״מ הוא המועד הממוצע שבו מקבלים את הכסף. כשיש תשלום אחד בלבד, הממוצע הוא מועד התשלום.',
                f='מח״מ: ממוצע מועדי התשלומים, כשכל מועד נשקל לפי הערך הנוכחי של התשלום בו. בתשלום יחיד, באג״ח אפס קופון או בהתחייבות אחת, המח״מ שווה לזמן עד התשלום.',
                ex='אג״ח X, אפס קופון לשנתיים: מח״מ 2. אג״ח Y, אפס קופון ל-8 שנים: מח״מ 8. ההתחייבות של ״מעוז״, תשלום אחד בעוד 6 שנים: מח״מ 6. בלי טבלה.',
                tr='רק בתשלום אחד. באג״ח עם קופונים המח״מ קצר מהזמן לפדיון, ומחשבים אותו בארבעה שלבים.'),
 'rfsens': dict(h='שכחתם? מח״מ ארוך זז יותר', en='Refresher: sensitivity',
                 p='כשהתשואה משתנה, השווי זז בכיוון ההפוך. ככל שהמח״מ ארוך יותר, השווי זז יותר.',
                 f='שיעור השינוי בשווי שווה בקירוב למינוס המח״מ המתואם כפול השינוי בתשואה. המח״מ המתואם: המח״מ חלקי 1 ועוד התשואה.',
                 ex='התשואה יורדת מ-5% ל-4%. לפי המח״מ המתואם: X, מח״מ 2, עולה בכ-1.90%. ההתחייבות, מח״מ 6, עולה בכ-5.71%. Y, מח״מ 8, עולה בכ-7.62%. כל אחד זז לפי המח״מ שלו.',
                 tr='הכיוון הפוך: תשואה יורדת, שווי עולה. ותשואה עולה, שווי יורד.'),
 'rftbc': dict(h='שכחתם? המח״מ של מק״מ ושל אג״ח צמיתה', en='Refresher: edge cases',
                p='מק״מ: תשלום אחד, ולכן המח״מ הוא הימים לפדיון חלקי 365. אג״ח צמיתה: 1 ועוד התשואה, חלקי התשואה.',
                f='במק״מ יש תשלום יחיד בפדיון, ולכן המח״מ הוא הזמן לפדיון בשנים. באג״ח צמיתה התשלומים נמשכים לתמיד, אבל המח״מ סופי: (1 + r) / r. הוא לא תלוי בקופון.',
                ex='מק״מ שנותרו לו 146 ימים: 146 חלקי 365, כלומר 0.40 שנה. אג״ח צמיתה בתשואה של 5%: 1.05 חלקי 0.05, כלומר 21 שנים.',
                tr='המח״מ של אג״ח צמיתה סופי, למרות שאין לה פדיון.'),
 'rf4': dict(h='שכחתם? המח״מ בארבעה שלבים', en='Refresher: four stages',
              p='כשיש כמה תשלומים: ערך נוכחי לכל תשלום, מכפילים כל אחד במועד שלו, סוכמים, ומחלקים בשווי.',
              f='מח״מ: סכום המכפלות של כל מועד בערך הנוכחי של התשלום בו, חלקי סכום הערכים הנוכחיים.',
              ex='500 ש״ח בעוד שנתיים ו-500 בעוד 6 שנים, בתשואה של 6%: ערכים נוכחיים 445.00 ו-352.48, ביחד 797.48. מכפלות 890.00 ו-2,114.88, ביחד 3,004.88. המח״מ: 3,004.88 חלקי 797.48, כלומר 3.77 שנים.',
              tr='לא ממוצע פשוט של המועדים. התשלום הקרוב שווה יותר היום, ולכן הוא מושך את המח״מ אליו.'),
})
assert [round(d / 1.05, 2) for d in (2, 6, 8)] == [1.90, 5.71, 7.62]
G['lever'].update(h='משקלי החיסון', en='Immunization weights', p='שני המשקלים שמביאים את המח״מ של התיק בדיוק למח״מ של ההתחייבות.',
                  f='משקל האג״ח הקצרה: מח״מ הארוכה פחות מח״מ ההתחייבות, חלקי מח״מ הארוכה פחות מח״מ הקצרה. הארוכה מקבלת את השאר.',
                  ex='התחייבות במח״מ 5, אג״ח קצרה במח״מ 3 וארוכה במח״מ 8: 8 פחות 5, חלקי 8 פחות 3, כלומר 60% בקצרה ו-40% בארוכה.', tr='האג״ח שקרובה יותר להתחייבות מקבלת את המשקל הגדול.')
AUTO[:] = [(a, k) for a, k in AUTO if k != 'lever'] + [('משקלי החיסון', 'lever')]
f2 = lambda x: f'{x:,.2f}'
p2 = lambda x: f'{x * 100:.2f}%'


G['rfmul'] = dict(h='למה כופלים ב-1 ועוד התשואה?', en='Why multiply first', p='כי התשלום העתידי לא כתוב בשאלה. הכפל מגלה אותו. הוא לא משנה אותו.',
                  f='השווי היום הוא התשלום העתידי חלקי 1 ועוד התשואה, בחזקת השנים. כשהשווי והתשואה ידועים והתשלום לא, מבטלים את החילוק בכפל, באותה תשואה. התשלום קבוע, ולכן רק השווי מחושב מחדש כשהתשואה משתנה.',
                  ex='שווי היום 100 ש״ח, תשואה של 10%, תשלום בעוד שנה: 100 כפול 1.10, כלומר 110 ש״ח. התשואה ירדה ל-5%? התשלום עדיין 110, והשווי היום 110 חלקי 1.05, כלומר 104.76 ש״ח.',
                  tr='כשהתשלום כתוב בשאלה, למשל באג״ח עם קופון, לא כופלים. רק מחלקים.')
V = lambda y, n, x=1000, y0=.05: x * (1 + y0) ** n / (1 + y) ** n     # the value of x at a new yield: the future sum is fixed at y0
pc = lambda y: f'{y * 100:.6g}%'


def _go(sid, text, cls='go8'):
    """A button that jumps to a slide; the slide it leads to carries a button back (l8lab.js)."""
    return f'<button type="button" class="{cls}" data-go="{sid}">{TX(text)}</button>'


# ---------------------------------------------------------------- the envelope: a sum that is already written, and nobody sees it yet
def _env(x, y, w, h, text=None, op=False, fs=20):
    """An envelope. Closed: a question mark. Open: the note stands out of it with the sum."""
    fl = '#ffe9c7'; ln = '#b9770e'
    note = (f'<rect x="{x + w * .1:.1f}" y="{y - h * .52:.1f}" width="{w * .8:.1f}" height="{h * .9:.1f}" rx="5" fill="#fff" stroke="#1f8a4c" stroke-width="2"/>'
            + T(x + w / 2, y - h * .52 + fs * 1.35, text, fs, '#0b5d34', 800)) if op else ''
    flap = '' if op else f'<path d="M{x:.1f} {y:.1f} L{x + w / 2:.1f} {y + h * .56:.1f} L{x + w:.1f} {y:.1f}" fill="#ffdca3" stroke="{ln}" stroke-width="2" stroke-linejoin="round"/>'
    return (note + f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="{fl}" stroke="{ln}" stroke-width="2"/>' + flap
            + (f'<path d="M{x:.1f} {y + h:.1f} L{x + w / 2:.1f} {y + h * .45:.1f} L{x + w:.1f} {y + h:.1f}" fill="#ffe2b5" stroke="{ln}" stroke-width="2" stroke-linejoin="round"/>' if op else
               T(x + w / 2, y + h * .9, '?', fs * 1.05, '#7a4a00', 800)))


def _tag(x, y, w, h, top, val, col='#1b2d55', fill='#fff', fs=20):
    """A price tag: a small title and a number."""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="9" fill="{fill}" stroke="{col}" stroke-width="2.2"/>'
            + T(x + w / 2, y + 19, top, 15, '#4a5670', 600) + T(x + w / 2, y + 22 + fs, val, fs, col, 800))


def _svg(inner, w, h, label, cls='sc8'):
    return f'<svg class="{cls}" dir="ltr" viewBox="0 0 {w} {h}" role="img" aria-label="{_html.escape(label)}">{inner}</svg>'


def WHYM(today, y0, n, fv, y1, new, who='החברה'):
    """The answer to ״למה כופלים?״, in three pictures with the numbers of the exercise it opens from."""
    P = [('1. מעטפה סגורה', _svg(_env(62, 26, 116, 66), 240, 106, 'מעטפה סגורה'),
          f'{who} כבר התחייבה לסכום מסוים בעוד {n} שנים. הסכום כתוב במעטפה, אבל בשאלה לא גילו לנו אותו.'),
         ('2. כופלים כדי לפתוח אותה', _svg(_env(62, 44, 116, 58, fv, True, 19), 240, 106, 'מעטפה פתוחה'),
          f'{today} כפול {1 + y0:g}, {n} פעמים: {fv}. הכפל לא משנה את הסכום. הוא רק מגלה מה כתוב.'),
         ('3. מחלקים כדי לתמחר מחדש', _svg(_tag(58, 20, 124, 66, f'שווי ב-{pc(y1)}', new, '#c4421f'), 240, 106, 'תג מחיר חדש'),
          f'הריבית השתנתה ל-{pc(y1)}. במעטפה עדיין כתוב {fv}. רק השווי היום משתנה: {fv} חלקי {1 + y1:g}, {n} פעמים.')]
    return ('<div class="wm8" role="dialog" aria-label="למה כופלים?"><div class="wmh">למה כופלים לפני שמחלקים?<button type="button" class="wmx" aria-label="סגירה">סגירה</button></div><div class="wmg">'
            + ''.join(f'<div class="wmc"><b>{h}</b>{s}<p>{TX(t)}</p></div>' for h, s, t in P)
            + '</div><div class="wmf">' + _go('nx-1', 'להמחשה המלאה בסוף המצגת') + '</div></div>')


def EX8(sid, n, title, story, ask, opts, a, why, data, steps, widths, head, fmt=None, traps=None, table=None, solo=False, done='', wide=False, learn=None, whym=None, scene=None):
    """One exercise in the shape of an exam question. steps: (name, what to do in words, cells, what came out[, sel, sel2]).
    learn: what the exercise teaches, his notes from class. whym: the numbers of ״למה כופלים?״. scene: a drawing that follows the steps (animated practice)."""
    assert len(opts) == len(set(opts)) == len(why) == 5, sid     # why: what each answer means, the right one included
    h = f'תרגיל {n}: {title}'
    st, sol, plan = [], {}, [('נתונים', 'כל מספר מהשאלה בתא הצהוב שלו.')]
    for i, x in enumerate(steps, 1):
        nm, do, cells, note = x[:4]; ks = list(cells)
        assert re.fullmatch(r'[^:,]{2,40}', nm), nm
        st.append(dict(cells=cells, note=f'{nm}: {do} {note}' if MODE == 'pdf' else f'שלב {i}, {nm}: {note}', sel=x[4] if len(x) > 4 else ks[0], sel2=x[5] if len(x) > 5 else ks[-1]))
        sol.update(cells); plan.append((nm, do))
    cw = {c: (s['note'].split(': ', 1)[1].strip(),) for s in st for c in s['cells']}
    r = _xsheet(sid, story + ' ' + ask, data, sol, widths, head, side=True, title=h, qtext=re.sub('<[^>]+>', '', story + ' ' + ask), fmt=fmt or {}, traps=traps, steps=st, xtitle=h, done=done, why=cw, plain=True)
    XSPECS[-1].update(story=story, ask=ask, opts=opts, a=a, plan=plan, table=table, expl=why)
    XSPECS[-1]['stepcells'] = [XSPECS[-1]['vin']] + [list(x[2]) for x in steps]; assert len(XSPECS[-1]['stepcells']) == len(plan) and sum(map(len, XSPECS[-1]['stepcells'])) == len(XSPECS[-1]['sol']), sid
    tb = TABLE(table[0], table[1], cls='qt8') if table else ''
    o = ''.join(f'<button class="o{" correct" if MODE == "pdf" and i == a else ""}" data-i="{i}">{"אבגדה"[i]}. {TX(t)}</button>' for i, t in enumerate(opts))
    q = (f'<div class="mc" data-a="{a}" id="{sid}-m"><div class="q"><div class="qst">{TX(story)}</div>{tb}<div class="qas">{TX(ask)}</div></div>{o}'
         + (f'<div class="w"><b>הסבר:</b> {TX(why[a])}<br>' + ' '.join(f'<b>{"אבגדה"[i]}:</b> {TX(x)}' for i, x in enumerate(why) if i != a) + '</div></div>' if MODE == 'pdf' else
            '<div class="w">' + ''.join(f'<div data-i="{i}"><b></b> {TX(x)}</div>' for i, x in enumerate(why)) + '</div></div>'))
    if MODE == 'pdf':
        ln = f'<div class="band note"><b>מה לומדים מהתרגיל:</b> {TX(learn)}</div>' if learn else ''
        S(sid, h, h, q + r.split('</p>', 1)[1] + ln, kind='q'); return
    cfgd, inner = r
    for s, (nm, do) in zip(cfgd['steps'], plan): s['do'] = TX(do)
    li = ''.join(f'<li><b>{TX(nm)}<i>:</i></b> <span class="sd">{TX(do)}</span></li>' for nm, do in plan)
    ph = 'שלבי הפתרון' + ('<button type="button" class="wmb" aria-expanded="false">למה כופלים?</button>' if whym else '')
    ln = f'<div class="ln8"><button type="button" class="lnb" aria-expanded="false">מה לומדים מהתרגיל</button><p>{TX(learn)}</p></div>' if learn else ''
    S(sid, h, h, f'<div class="act xlq qx{" one" if wide else ""}{" an8" if scene else ""}" id="{sid}-x" data-cfg="{_cfg(cfgd)}"><div class="qr">{q}{f"<div class=scw>{scene}</div>" if scene else ""}'
      f'<div class="plan8{" solo" if solo else ""}"><div class="ph">{ph}</div><ol>{li}</ol></div>{ln}{WHYBOX}</div>'
      f'<div class="xw">{inner}<div class="xfb"></div></div></div>' + (WHYM(*whym) if whym else ''), kick=f'חלק {CUR[0]} · תרגיל {n}', cls='qslide')


def _pair(name, liab, yrs, ynew, x=1000, y0=.05, n=6):
    """The liability beside one bond, in the table that serves the whole lesson."""
    d = {'A1': 'תשואה היום', 'B1': y0, 'A2': 'תשואה חדשה', 'B2': ynew, 'A4': 'נתון', 'B4': liab, 'C4': name, 'A5': 'שווי היום', 'B5': x, 'C5': x,
         'A6': 'שנים עד התשלום', 'B6': n, 'C6': yrs, 'A7': 'סכום עתידי', 'A8': 'שווי בתשואה החדשה', 'A9': 'עודף (גירעון)'}
    f = {'B1': 'pct0', 'B2': 'pct0', **{c: 'num2' for c in ('B7', 'C7', 'B8', 'C8', 'C9')}}
    t = {'C8': [('=C7/(1+$B2)^B6', f'{name} משלמת בעוד {yrs} שנים, ולא בעוד {n}: בחזקת C6.')], 'C9': [('=B8-C8', 'הסימן הפוך: שווי הנכס פחות שווי ההתחייבות.')]}
    return d, f, t


_ps = lambda name, n7, n8, n9: [
    ('סכום עתידי', 'השווי היום צומח עד מועד התשלום.', {'B7': '=B5*(1+$B1)^B6', 'C7': '=C5*(1+$B1)^C6'}, n7),
    ('שווי חדש', 'מהוונים כל סכום בתשואה החדשה.', {'B8': '=B7/(1+$B2)^B6', 'C8': '=C7/(1+$B2)^C6'}, n8),
    ('עודף או גירעון', f'שווי {name} פחות שווי ההתחייבות.', {'C9': '=C8-B8'}, n9)]


def _mac(y, cf=(60, 60, 60, 1060)):
    pv = [c / (1 + y) ** (i + 1) for i, c in enumerate(cf)]; return sum(pv), sum((i + 1) * x for i, x in enumerate(pv)) / sum(pv)


# ---------------------------------------------------------------- the scenes of the animated practice: one drawing for each kind of question. data-r = the step
# after which a part appears (1: the data were typed, 2: the first formula ...), so the drawing holds no result before the sheet does
RV = lambda r, inner, x='': f'<g data-r="{r}"{x}>{inner}</g>'
HD = lambda r, inner: f'<g data-h="{r}">{inner}</g>'           # leaves when the part that replaces it appears
IN = lambda i, inner: f'<g data-in="{i}">{inner}</g>'          # drawn one after the other when the slide opens
NV, CO, TE, GR = '#1b2d55', '#c4421f', '#0f766e', '#1f8a4c'
SW, SH = 440, 132


def _rate(x, y, y0, y1, w=128):
    """The yield today, an arrow, and the new yield."""
    c = CO if y1 > y0 else TE; d = -1 if y1 > y0 else 1
    return (f'<rect x="{x - w / 2:.1f}" y="{y:.1f}" width="{w}" height="26" rx="13" fill="#fff" stroke="{c}" stroke-width="1.8"/>' + T(x - w * .28, y + 18, pc(y0), 15.5, NV, 700)
            + f'<path d="M{x - 9} {y + 13 - 5 * d} L{x + 9} {y + 13 + 5 * d}" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/><path d="M{x + 1} {y + 13 + 6 * d} L{x + 9} {y + 13 + 5 * d} L{x + 7} {y + 13 - 3 * d}" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
            + T(x + w * .29, y + 18, pc(y1), 15.5, c, 800))


def _axis(x0, x1, y, n, step=1, base=0):
    """A time axis with the number of each year in an arc above its interval, as in his sheets."""
    u = (x1 - x0) / n; p = f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{NV}" stroke-width="2.4"/>'
    for i in range(n):
        a = x0 + i * u; fs = 15 if u > 22 else 14
        p += f'<path d="M{a:.1f} {y} Q{a + u / 2:.1f} {y - min(17, u * .6):.1f} {a + u:.1f} {y}" fill="none" stroke="#8d97b0" stroke-width="1.5"/>' + (T(a + u / 2, y + 17, i + 1, fs, '#4a5670', 600) if (i + 1) % step == 0 else '')
    return p


def sc_env(n, today, y0, y1, fv, new=None, known=False, r_fv=2, r_new=3):
    """One payment: its price today on the left, the envelope at its year on the right."""
    ex, ey = 336, 40
    old = lambda v: _tag(4, 12, 104, 56, 'השווי היום', v, NV, fs=17)
    p = IN(0, HD(r_new if new else 99, HD(2, old('?')) + RV(2, old(today)) if known else old(today))) + IN(1, _axis(56, 386, 104, n)) + IN(2, HD(99 if known else r_fv, _env(ex, ey, 98, 46, fv, known, 16)))
    p += IN(3, _rate(222, 12, y0, y1))
    if not known: p += RV(r_fv, _env(ex, ey, 98, 46, fv, True, 16))
    if new: p += RV(r_new, _tag(4, 12, 104, 56, f'השווי ב-{pc(y1)}', new, CO if y1 > y0 else TE, '#fffaf0', 17))
    return _svg(p, SW, SH, 'ציר זמן: השווי היום, התשואה, והתשלום העתידי')


def sc_two(nl, na, x, y0, y1, vl, va, gap, liab='ההתחייבות', name='האג״ח'):
    """The liability and the bond: the year of each payment, the two new values, and the gap between them."""
    m = max(nl, na); X0, X1 = 100, 300; pos = lambda k: X0 + (X1 - X0) * k / m
    p = IN(3, _rate(200, 2, y0, y1))
    for i, (nm, k, c) in enumerate(((liab, nl, NV), (name, na, '#6d4df2'))):
        y = 58 + i * 34
        p += IN(i, T(92, y + 5, nm, 15, c, 700, 'end') + f'<line x1="{X0}" y1="{y}" x2="{pos(k):.1f}" y2="{y}" stroke="{c}" stroke-width="7" stroke-linecap="round"/><circle cx="{pos(k):.1f}" cy="{y}" r="13" fill="{c}"/>' + T(pos(k), y + 5, k, 15, '#fff', 800))
    for i, (v, c) in enumerate(((vl, NV), (va, '#6d4df2'))):
        p += IN(2, HD(3, T(376, 63 + i * 34, x, 16, '#4a5670', 600))) + RV(3, T(376, 63 + i * 34, v, 16.5, c, 800))
    p += T(200, 126, 'שנים עד התשלום', 14, '#4a5670', 600) + T(376, 30, 'שווי בש״ח', 14, '#4a5670', 600)
    p += RV(4, f'<rect x="316" y="107" width="120" height="25" rx="12" fill="{CO if gap.startswith("(") else GR}"/>' + T(376, 125, f'פער {gap}', 15, '#fff', 800))
    return _svg(p, SW, SH, 'ההתחייבות מול האג״ח: מועדים, שווי חדש ופער')


def _bal(x, y, t):
    """The balance point: a triangle under the axis, and the duration beside it."""
    return f'<path d="M{x:.1f} {y} l-11 19 h22 z" fill="{CO}"/>' + T(x, y + 36, t, 16, CO, 800)


def sc_mix(items, D, r_w, r_D):
    """A portfolio: each bond at its duration, its circle grows to its share of the value, and the balance point is the duration of the portfolio."""
    m = max(d for _, _, d in items); X = lambda d: 36 + 318 * d / m; y = 52
    p = f'<line x1="28" y1="{y}" x2="392" y2="{y}" stroke="{NV}" stroke-width="3"/>' + T(434, 98, 'מח״מ', 14, '#4a5670', 600, 'end') + RV(r_w, T(434, 16, 'משקל', 14, '#4a5670', 600, 'end'))
    for i, (nm, w, d) in enumerate(items):
        c = ('#0f766e', '#6d4df2', '#b86e00')[i]; R = 10 + 26 * w ** .5
        p += RV(r_w, f'<circle cx="{X(d):.1f}" cy="{y}" r="{R:.1f}" fill="{c}" fill-opacity=".22" stroke="{c}" stroke-width="2"/>' + T(X(d), 16, f'{w * 100:.0f}%', 15, c, 800))
        p += IN(i, f'<circle cx="{X(d):.1f}" cy="{y}" r="13" fill="{c}"/>' + T(X(d), y + 5, nm, 15, '#fff', 800) + T(X(d), 98, f'{d:g}', 15.5, c, 700))
    x = X(D)
    p += RV(r_D, f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="104" stroke="{CO}" stroke-width="2.4" stroke-dasharray="4 4"/><path d="M{x:.1f} 103 l-10 16 h20 z" fill="{CO}"/>' + T(x - 34, 119, f2(D), 17, CO, 800))
    return _svg(p, SW, 122, 'שיווי המשקל של התיק')


def sc_cf(cf, pv, D, r_cf=2, r_pv=3, r_D=6):
    """The cash flows of a bond, their present values, and the balance point."""
    n = len(cf); X = lambda t: 40 + 360 * t / n; y = 84; k = lambda v: 10 + 58 * (v / max(cf)) ** .6
    p = f'<line x1="40" y1="{y}" x2="412" y2="{y}" stroke="{NV}" stroke-width="2.6"/>'
    for i, (c, v) in enumerate(zip(cf, pv), 1):
        p += IN(i, T(X(i), y + 18, i, 15, '#4a5670', 700)) + RV(r_cf, f'<rect x="{X(i) - 15:.1f}" y="{y - k(c):.1f}" width="30" height="{k(c):.1f}" rx="4" fill="#c9d3ea"/>' + T(X(i), y - k(c) - 5, f'{c:,.0f}', 14.5, NV, 700))
        p += RV(r_pv, f'<rect x="{X(i) - 15:.1f}" y="{y - k(v):.1f}" width="30" height="{k(v):.1f}" rx="4" fill="#6d4df2"/>')
    return _svg(p + RV(r_D, f'<path d="M{X(D):.1f} {y + 2} l-9 15 h18 z" fill="{CO}"/>' + T(X(D) - 14, y + 38, f'מח״מ {f2(D)}', 15.5, CO, 800)), SW, SH, 'תזרימי האג״ח ונקודת האיזון')


def sc_saw(dy, pct, r=3):
    """The yield and the value on the two sides of a seesaw: when one goes up, the other goes down."""
    up = dy > 0; cv, cy = (TE, CO) if up else (CO, TE)
    def side(x, y, t1, t2, c): return f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' + T(x, y - 36, t1, 15.5, NV, 700) + T(x, y - 16, t2, 16.5, c, 800)
    lev = lambda y1, y2: f'<line x1="74" y1="{y1}" x2="366" y2="{y2}" stroke="{NV}" stroke-width="7" stroke-linecap="round"/>'
    dt = ('עלייה של ' if up else 'ירידה של ') + pc(abs(dy))
    yv, yy = (100, 52) if up else (52, 100)
    p = f'<path d="M220 80 l-17 46 h34 z" fill="#8d97b0"/>' + HD(r, lev(76, 76) + IN(0, side(74, 76, 'שווי', '?', cv)) + IN(1, side(366, 76, 'תשואה', dt, cy)))
    return _svg(p + RV(r, lev(yv, yy) + side(74, yv, 'שווי', pct, cv) + side(366, yy, 'תשואה', dt, cy)), SW, SH, 'נדנדה: התשואה מול השווי')


def sc_imm(V0, D0, ports, r):
    """Five portfolios on a map of value and duration. The target is the liability: only a portfolio that sits on it is immunized."""
    ds = [D0] + [d for _, _, d in ports]; vs = [V0] + [v for _, v, _ in ports]
    a, b = min(ds) - .6, max(ds) + .6; lo, hi = min(vs), max(vs); X = lambda d: 74 + 340 * (d - a) / (b - a); Y = lambda v: 88 - 54 * ((v - lo) / (hi - lo or 1))
    p = f'<line x1="70" y1="106" x2="420" y2="106" stroke="{NV}" stroke-width="2"/><line x1="70" y1="10" x2="70" y2="106" stroke="{NV}" stroke-width="2"/>' + T(420, 126, 'מח״מ', 14.5, '#4a5670', 700, 'end') + T(34, 22, 'שווי', 14.5, '#4a5670', 700)
    p += IN(1, f'<circle cx="{X(D0):.1f}" cy="{Y(V0):.1f}" r="19" fill="#fff4c2" stroke="{CO}" stroke-width="2.6"/><circle cx="{X(D0):.1f}" cy="{Y(V0):.1f}" r="12" fill="none" stroke="{CO}" stroke-width="1.8"/>' + T(X(D0), 124, f'{D0:g}', 15, CO, 800) + T(38, Y(V0) + 5, f'{V0:,}', 15, CO, 800))
    for i, (nm, v, d) in enumerate(ports): p += RV(r, f'<circle cx="{X(d):.1f}" cy="{Y(v):.1f}" r="11" fill="{GR if (v == V0 and abs(d - D0) < 1e-9) else NV}"/>' + T(X(d), Y(v) + 5, nm, 15, '#fff', 800), f' style="--d:{i * .12:.2f}s"')
    return _svg(p, SW, SH, 'מפה של שווי ומח״מ: המטרה היא ההתחייבות')


# ---------------------------------------------------------------- the appendix: why the first exercises multiply before they divide (Shay, 2026-12-22, two students asked)
def WHYAPP(n_ex, known_ex):
    """Three slides: the story of the envelope click by click, a yield to move by hand, and when we multiply and when we only divide."""
    assert f2(110 / 1.05) == '104.76'
    g = []
    ax = f'<line x1="150" y1="250" x2="1050" y2="250" stroke="{NV}" stroke-width="4"/><circle cx="150" cy="250" r="9" fill="{NV}"/><circle cx="1050" cy="250" r="9" fill="{NV}"/>' + T(150, 286, 'היום', 22, NV, 800) + T(1050, 286, 'בעוד שנה', 22, NV, 800)
    g.append(GS(1, ax + _env(960, 130, 180, 96, None, False, 40), 'pop') + GS(1, T(1050, 108, 'סגורה', 18, '#7a4a00', 700)))
    g.append(GS(2, _tag(60, 128, 180, 92, 'המחיר היום', '100', NV, '#fff', 36), 'pop', .1) + GS(2, BADGE(600, 60, 'הריבית: 10%', NV, fs=22, padx=16), 'pop', .5))
    g.append(GS(3, ARW(250, 160, 930, 160, GR, 5, -70), 'draw') + GS(3, BADGE(600, 122, '100 × 1.10 = 110', GR, fs=22, padx=16), 'pop', .5)
             + GS(3, '<rect x="940" y="60" width="220" height="172" fill="#f6f2ea"/>' + _env(960, 130, 180, 96, '110', True, 34), 'fade', .9))
    g.append(GS(4, BADGE(600, 60, 'הריבית ירדה: 5%', CO, fs=22, padx=16), 'pop') + GS(4, f'<rect x="976" y="196" width="148" height="28" rx="14" fill="{NV}"/>' + T(1050, 216, 'הסכום לא זז', 17, '#fff', 700), 'pop', .5))
    g.append(GS(5, ARW(930, 196, 262, 196, CO, 5, 34), 'draw') + GS(5, BADGE(600, 232, '110 / 1.05 = 104.76', CO, fs=22, padx=16), 'pop', .5)
             + GS(5, _tag(60, 128, 180, 92, 'המחיר החדש', '104.76', CO, '#fffaf0', 36), 'pop', .9))
    cap = [('1. יש מעטפה סגורה', 'בתוכה כתוב כמה כסף מקבלים בעוד שנה. מישהו כבר כתב את הסכום, ואי אפשר לשנות אותו. אנחנו פשוט לא רואים אותו.'),
           ('2. מה כן יודעים', 'המעטפה נמכרת היום ב-100 ש״ח. הריבית 10%.'),
           ('3. כופלים כדי להציץ', '100 כפול 1.10 הם 110. לא שינינו שום דבר. רק גילינו מה כתוב במעטפה.'),
           ('4. הריבית משתנה', 'הריבית ירדה ל-5%. מה כתוב במעטפה? עדיין 110. הריבית לא נכנסת לתוך המעטפה.'),
           ('5. מחלקים מחדש', 'מה כן משתנה? המחיר שמשלמים היום על המעטפה: 110 חלקי 1.05, כלומר 104.76 ש״ח.')]
    S('nx-1', 'נספח: סיפור המעטפה', 'נספח: למה כופלים לפני שמחלקים? סיפור המעטפה',
      '<div class="nx1">' + DIAG(''.join(g), 1200, 300, 'המעטפה הסגורה: כופלים כדי לגלות את הסכום, ומחלקים כדי לתמחר אותו מחדש') + '</div><div class="cap5">'
      + ''.join(ST(i, f'<b>{TX(h)}</b><p>{TX(t)}</p>', cls='card') for i, (h, t) in enumerate(cap, 1)) + '</div>', kick='נספח · למה כופלים', cls='anim8')
    if MODE == 'pdf':
        S('nx-2', 'נספח: מה זז', 'מה זז כשהריבית משתנה, ומה לא',
          TABLE(['הריבית החדשה', 'הסכום במעטפה', 'המחיר היום'], [[pc(y), '110.00', f2(110 / (1 + y))] for y in (0, .05, .1, .15, .2)]) + BAND('dg', 'הסכום במעטפה לא זז אף פעם. רק המחיר היום זז, ובכיוון ההפוך לריבית.'))
    else:
        S('nx-2', 'נספח: הזיזו את הריבית', 'הזיזו את הריבית: מה זז, ומה נשאר במקום?',
          '<div class="act sl8"><div class="slt"><label for="sl8r">הריבית אחרי השינוי</label><input id="sl8r" type="range" min="0" max="20" step="1" value="10" dir="ltr"><b class="slv" dir="ltr">10%</b></div><div class="slg"><div class="slp">'
          + _svg(f'<g class="slq"><rect x="0" y="0" width="0" height="0"/></g>' + T(190, 30, 'המחיר היום', 22, NV, 800) + '<rect class="slb" x="110" y="60" width="160" height="200" rx="10" fill="#c9d3ea" stroke="#1b2d55" stroke-width="2.5"/><text class="slx" x="190" y="170" font-size="34" font-weight="800" text-anchor="middle" fill="#1b2d55">100.00</text>'
                 + f'<line x1="60" y1="262" x2="660" y2="262" stroke="{NV}" stroke-width="3"/>' + T(530, 30, 'הסכום במעטפה', 22, '#7a4a00', 800) + _env(440, 156, 180, 104, '110', True, 34) + T(190, 292, 'היום', 20, '#4a5670', 700) + T(530, 292, 'בעוד שנה', 20, '#4a5670', 700), 720, 304, 'המחיר היום זז עם הריבית, הסכום במעטפה לא', 'slsv')
          + '</div><div class="slr">' + TABLE(['תא', 'מה מחשבים', 'נוסחה', 'תוצאה'], [
              ['B1', 'המחיר היום', '', '100'], ['B2', 'הריבית היום', '', '10%'], ['B3', '<b>הסכום במעטפה</b>', XL('=B1*(1+B2)'), '<b>110.00</b>'], ['B4', 'הריבית החדשה', '', '<b class="sl4">10%</b>'], ['B5', '<b>המחיר החדש</b>', XL('=B3/(1+B4)'), '<b class="sl5">100.00</b>']], cls='slt5')
          + '<div class="slm band dg"><b>שימו לב:</b> <span class="sls"></span></div></div></div></div>'
          + BAND('note', 'התא B3 לא קורא את B4. לכן הריבית החדשה לא יכולה לשנות את הסכום במעטפה, רק את המחיר החדש.'), kick='נספח · למה כופלים', cls='anim8')
    S('nx-3', 'נספח: מתי כופלים, ומתי רק מחלקים', 'מתי כופלים, ומתי רק מחלקים?',
      TABLE(['', 'מעטפה סגורה: כופלים, ואז מחלקים', 'מעטפה פתוחה: רק מחלקים'], [
          ['<b>מה כתוב בשאלה</b>', 'השווי היום והתשואה. הסכום העתידי לא כתוב', 'כמה משלמים ומתי'],
          ['<b>צעד ראשון</b>', 'מגלים את הסכום: כופלים בתשואה של היום', 'אין צורך. הסכום כבר ידוע'],
          ['<b>צעד שני</b>', 'מחלקים בתשואה החדשה', 'מחלקים בתשואה'],
          ['<b>בגיליון</b>', XL('=B1*(1+B2)^B3') + ' ואז ' + XL('=B6/(1+B4)^B3'), XL('=B6/(1+B¤3)^A6')],
          ['<b>דוגמה</b>', f'{n_ex}: 1,000 כפול 1.05, 6 פעמים, הם 1,340.10. חלקי 1.04, 6 פעמים: 1,059.10', f'{known_ex}: 60 ש״ח בסוף שנה 1, חלקי 1.04: 57.69'],
      ], cls='mapt nx3') +
      '<div class="row eq2 top" style="margin-top:12px">'
      + DEF('למה כופלים בתשואה הישנה, ולא בחדשה?', 'השווי היום חושב בתשואה הישנה: הסכום חולק ב-1.05, 6 פעמים. כדי לחזור לסכום, כופלים באותו מספר.', 'כפל ב-1.04 וחילוק ב-1.04 מחזירים ל-1,000.')
      + DEF('איך בודקים שהבנו?', 'מחלקים את הסכום שמצאנו בתשואה הישנה. צריך לחזור בדיוק לשווי של היום.', '1,340.10 חלקי 1.05, 6 פעמים: 1,000. הסכום נכון.')
      + '</div>', kick='נספח · למה כופלים')


def PLAYER(sid, L, kick):
    """The formulas, one at a time (anim8.js): typed in a small sheet, its cells light up, and the numbers replace the addresses.
    L: (what, when, grid, answer cell, formula, in numbers, result, a sentence, exercise)."""
    for a, b, g, at, f, n, r, _, e in L: assert g[int(at[1:]) - 1]['ABCDEFG'.index(at[0])] == '', a
    if MODE == 'pdf':
        S(sid, 'סיכום: הנוסחאות', 'סיכום: הנוסחאות, אחת אחת', TABLE(['מה מחשבים', 'מתי', 'נוסחה לדוגמה', 'במספרים', 'תרגיל'], [[f'<b>{a}</b>', b, XL(f.replace('$', '¤')), f'<span class="n">{n} = {r}</span>', e] for a, b, _, _, f, n, r, _, e in L])); return
    S(sid, 'סיכום: הנוסחאות, אחת אחת', 'סיכום: הנוסחאות, אחת אחת',
      f'<div class="act fp8" data-fp="{_cfg([dict(h=a, w=b, g=g, at=at, f=f, n=n, r=r, s=s, e=e) for a, b, g, at, f, n, r, s, e in L])}"><div class="fpl">' + ''.join(f'<button type="button" data-i="{i}"><b>{i + 1}</b>{x[0]}</button>' for i, x in enumerate(L))
      + '</div><div class="fpm"><div class="fph"></div><div class="fpb"><i>fx</i><code dir="ltr"></code></div><div class="fps"></div><div class="fpn"></div><div class="fpt"></div>'
      '<div class="fpk"><button type="button" data-x="all" class="go">הריצו את כולן</button><button type="button" data-x="again">שוב</button><button type="button" data-x="next">הנוסחה הבאה</button></div></div></div>', kick=kick, cls='anim8')
