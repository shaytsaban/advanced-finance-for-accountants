# The exercise booklet, re-laid by lessons as taught (booklet_plan.py): chapter N is exactly the homework of lesson N.
# From the original files in src/ it writes the full exercise file, the full solutions booklet and the solutions workbook
# (../materials/afm-*.pdf, .xlsx), and for each built lesson its own chapter (../lectures/lecture-N/exercises-N.pdf, solutions-N.*).
# Chapters 1 to 4 are cut exercise by exercise and renumbered; later chapters keep their pages and move one lesson forward.
# Run: python3 build_booklet.py            (all)      python3 build_booklet.py pdf [ex | sol] | xlsx
import copy, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import fitz
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font
from booklet_plan import RELAID, SHIFT, NEW, CH, EXTRA, OC
from booklet_new import NEWX, render, solution_page, word_span
from booklet_re9 import RES        # the original exercises whose solutions were rewritten as sheets
H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(H, '..'))
SRC = os.path.join(H, 'src')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
FONTS = os.path.join(ROOT, '..', 'iit-build', 'fonts')
FB, FR = os.path.join(FONTS, 'davidbd.ttf'), os.path.join(FONTS, 'david.ttf')
FONT = {True: fitz.Font(fontfile=FB), False: fitz.Font(fontfile=FR)}
LESSON_FILES = [1, 2, 3, 4, 5, 6, 7, 8, 9]     # lessons that have a card on the site
TAUGHT = 8                                # the last lesson taught: the chapters up to it follow what was taught; the next one follows the draft
TOP, BOT = 72, 772              # the body of a page, between the running header and the page number
OLD = sorted({OC(k) for k in NEW})   # chapters of the original that are cut into pieces, by label: '1' to '4', and '5א'; 'N' = the new exercises
HEB = re.compile(r'[֐-׿]')


def vis(t):
    """Hebrew text in visual order for insert_text (left to right): words reversed in place, numbers kept."""
    out = []
    for w in t.split(' ')[::-1]:
        out.append(w[::-1] if HEB.search(w) else w)
    return ' '.join(out)


def put(page, x_right, y, t, size, bold=True, color=(0, 0, 0)):
    """Draw t so that it ends at x_right on baseline y."""
    f = FONT[bold]; name = 'dvb' if bold else 'dvr'
    w = f.text_length(t, fontsize=size)
    page.insert_text((x_right - w, y), t, fontsize=size, fontname=name, fontfile=FB if bold else FR, color=color)
    return w


def chapters(doc):
    """Old chapter label -> first page, from the big ״שיעור N״ banners; plus the page after the last chapter."""
    st = []
    for i in range(doc.page_count):
        for b in doc[i].get_text('dict')['blocks'][:4]:
            for l in b.get('lines', []):
                for s in l['spans']:
                    if abs(s['size'] - 20) < .3 and 'שיעור' in s['text']:
                        st.append((re.sub(r'\s*שיעור\s*', '', s['text']).strip()[::-1] if 'א' in s['text'] else re.sub(r'\s*שיעור\s*', '', s['text']).strip(), i))
    end = next((i for i in range(st[-1][1], doc.page_count) if doc[i].get_text().lstrip().startswith('נספח')), doc.page_count)
    return st, end


def anchors(doc, ch, p0, p1):
    """Where each exercise, exam and exam section of old chapter ch starts: [(key, page, y)], in reading order."""
    out = []
    for i in range(p0, p1 + 1):
        for b in sorted((b for b in doc[i].get_text('dict')['blocks'] if 'lines' in b), key=lambda b: b['bbox'][1]):
            t = ' '.join(s['text'] for l in b['lines'] for s in l['spans'])
            y = b['bbox'][1] - 7
            # ״תרגיל 4.12״ in a numbered chapter; in chapter 5א the header reads ״תרגיל 5.א6״
            m = re.match(r'\s*תרגיל\s*(\d)\.(א?)(\d+)', t)
            if m and len(t) < 110 and m.group(1) + m.group(2) == ch:
                out.append((f'{ch}.{m.group(3)}', i, y)); continue
            m = re.search(r'(\d)\s*תרגיל בסגנון בחינה', t)
            if m and 'לתוכן העניינים' in t:
                out.append((f'{ch}E{m.group(1)}', i, y)); continue
            m = re.match(r'\s*סעיף ([אבגד])\s', t)
            if m and 'לתוכן העניינים' in t: out.append((f'S{m.group(1)}', i, y))
            elif re.match(r'\s*תרגילים (מאתגרים|בסגנון בחינה)\s*$', t): out.append(('intro', i, y))
    return out


def content_bottom(page, y0, y1):
    ys = [b[3] for b in page.get_text('blocks') if b[1] >= y0 - 1 and b[3] <= y1 + 1 and b[1] > TOP - 2 and b[3] < BOT]
    ys += [d['rect'].y1 for d in page.get_drawings() if d['rect'].y0 >= y0 - 1 and d['rect'].y1 <= y1 + 1 and d['rect'].y1 < BOT]
    return min(y1, max(ys) + 6) if ys else None


def pieces(doc, A, key, end_page):
    i = next(j for j, a in enumerate(A) if a[0] == key)
    j = i + 1
    while j < len(A) and A[j][0].startswith('S'): j += 1
    (_, p0, y0) = A[i]
    (p1, y1) = (A[j][1], A[j][2]) if j < len(A) else (end_page, TOP)
    out = []
    for p in range(p0, p1 + 1):
        a = y0 if p == p0 else TOP
        b = y1 if p == p1 else BOT
        if b - a < 4: continue
        cb = content_bottom(doc[p], a, b)
        if cb and cb - a > 4: out.append((p, a, cb))
    return out


def questions(doc, A, key):
    """The question of an exercise in RES, without its old solution: a span for each part, the first one with the header and the story."""
    i = next(j for j, a in enumerate(A) if a[0] == key); j = i + 1
    while j < len(A) and A[j][0].startswith('S'): j += 1
    out = []
    for _, p, y in [A[i]] + A[i + 2:j]:
        sol = min((l['bbox'][1] for b in doc[p].get_text('dict')['blocks'] for l in b.get('lines', []) if l['bbox'][1] > y
                  and abs(l['spans'][0]['size'] - 12.5) < .3 and ''.join(s['text'] for s in l['spans']).strip() == 'פתרון'), default=BOT + 5)   # none: the old solution was on the next page
        y = max(y, 75.2); out.append((p, y, content_bottom(doc[p], y, sol - 5) - 5))   # below the rule of the running header, and up to the end of the bar
    assert len(out) == len(RES[key]['parts']), key
    return out


_pm = {}
def bg(doc, pno, x, y):
    k = (id(doc), pno)
    if k not in _pm: _pm[k] = doc[pno].get_pixmap(dpi=72)
    pm = _pm[k]
    r, g, b = pm.pixel(max(0, min(pm.width - 1, int(x))), max(0, min(pm.height - 1, int(y))))[:3]
    return (r / 255, g / 255, b / 255)


def header_spans(page, y0=0, y1=9999):
    """The spans that carry an exercise number, an exam number or a chapter number, with their number glyphs (leftmost run)."""
    out = []
    for b in page.get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                if not (y0 - 1 <= s['bbox'][1] and s['bbox'][3] <= y1 + 1): continue
                t = ''.join(c['c'] for c in s['chars'])
                kind = ('ex' if abs(s['size'] - 12.5) < .3 and re.search(r'תרגיל', t) and re.search(r'\d', t) else
                        'exam' if abs(s['size'] - 16) < .3 and 'בסגנון בחינה' in t and re.search(r'\d', t) else
                        'chap' if abs(s['size'] - 20) < .3 and 'שיעור' in t else None)
                if not kind: continue
                cs = sorted((c for c in s['chars']), key=lambda c: c['bbox'][0])
                grp = []
                for c in cs:
                    if c['c'] == ' ':
                        if grp: break
                        continue
                    grp.append(c)
                out.append(dict(kind=kind, tok=''.join(c['c'] for c in grp), x0=grp[0]['bbox'][0], x1=grp[-1]['bbox'][2], y0=s['bbox'][1], y1=s['bbox'][3], base=grp[0]['origin'][1], size=s['size']))
    return out


def renumber(page, sp, new, dy=0, src=None, spno=None):
    """Cover the number of a header and draw the new one, ending where the old one ended."""
    col = bg(src, spno, sp['x0'] - 2.5, (sp['y0'] + sp['y1']) / 2) if src is not None else (1, 1, 1)
    w = FONT[True].text_length(new, fontsize=sp['size'])
    page.draw_rect(fitz.Rect(min(sp['x0'], sp['x1'] - w) - 1, sp['y0'] + dy, sp['x1'] + .6, sp['y1'] + dy), color=None, fill=col)
    put(page, sp['x1'], sp['base'] + dy, new, sp['size'])


def prepare(src, first, nxt):
    """Renumber the source in place, before anything is cut from it: in the chapters that are re-laid, every exercise and exam
    header gets its new number; in the chapters that only move, the chapter number changes. The old glyphs are removed, not covered."""
    shift = dict(SHIFT)
    for lab, p0 in first.items():
        for pno in range(p0, nxt[lab]):
            page = src[pno]; todo = []
            for sp in header_spans(page):
                if lab in shift:
                    new = shift[lab]
                    t = (('א' + new[:-1]) if new.endswith('א') else new) if sp['kind'] == 'chap' else re.sub(r'^\d+', new.rstrip('א'), sp['tok']) if sp['kind'] == 'ex' else None
                else:
                    key = sp['tok'] if sp['kind'] == 'ex' else f'{lab}E{sp["tok"]}' if sp['kind'] == 'exam' else None
                    t = NEW.get(key) if key else None
                if t is None: continue
                todo.append((sp, t, bg(src, pno, sp['x0'] - 2.5, (sp['y0'] + sp['y1']) / 2)))
            for sp, t, col in todo:
                page.add_redact_annot(fitz.Rect(sp['x0'] - .3, sp['y0'] + 1, sp['x1'] - .4, sp['y1'] - 1), fill=col)
            if todo:
                page.apply_redactions(images=0, graphics=0)
                for sp, t, col in todo:
                    w = FONT[True].text_length(t, fontsize=sp['size'])
                    if w > sp['x1'] - sp['x0'] + .5: page.draw_rect(fitz.Rect(sp['x1'] - w - 1, sp['y0'] + 1, sp['x0'], sp['y1'] - 1), color=None, fill=col)
                    put(page, sp['x1'], sp['base'], t, sp['size'])
    _pm.clear()


def chrome_pdf(html, name):
    d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
    for f in ('david.ttf', 'davidbd.ttf'): shutil.copy(os.path.join(FONTS, f), d)
    open(os.path.join(d, name + '.html'), 'w', encoding='utf8').write(html)
    out = os.path.join(d, name + '.pdf')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', f'--user-data-dir={d}/p', '--no-pdf-header-footer', '--virtual-time-budget=5000', f'--print-to-pdf={out}', 'file://' + os.path.join(d, name + '.html')], capture_output=True, timeout=180)
    return fitz.open(out)


CSS = '''@font-face{font-family:"David";src:url("david.ttf");font-weight:400}@font-face{font-family:"David";src:url("davidbd.ttf");font-weight:700}
html{direction:rtl}body{font-family:"David";color:#000;margin:0}.n{direction:ltr;unicode-bidi:isolate;display:inline-block}'''
N = lambda s: f'<span class="n">{s}</span>'


def banners(kind):
    """One small page per re-laid chapter: the chapter box, its title and what it holds, in the look of the booklet."""
    pages = ''
    for c, P in RELAID.items():
        n = sum(len(i) for _, i in P['groups']); e = len(P['exams'])
        rows = ''.join(f'<tr><td>{g}</td><td>{"תרגילים" if len(i) > 1 else "תרגיל"} {N(NEW[i[0]])}{("" if len(i) == 1 else (" ו-" if len(i) == 2 else " עד ") + N(NEW[i[-1]]))}</td></tr>' for g, i in P['groups'])
        if e: rows += f'<tr><td>תרגילים בסגנון בחינה</td><td>{"תרגיל" if e == 1 else "תרגילים"} {N(1)}{"" if e == 1 else (" ו-" if e == 2 else " עד ") + N(e)}</td></tr>'
        pages += (f'<div class="pg"><div class="bx b1">שיעור {N(c)}</div><div class="bx b2">{P["title"]}</div>'
                  f'<div class="cnt">{N(n)} תרגילים{"" if not e else "  |  " + (N(e) + " תרגילים בסגנון בחינה" if e > 1 else "תרגיל אחד בסגנון בחינה")}</div>'
                  f'<table><tr><th>הנושא</th><th>{"התרגילים" if kind == "ex" else "הפתרונות"}</th></tr>{rows}</table></div>')
    html = (f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{CSS}@page{{size:595.28pt 300pt;margin:0}}'
            '.pg{width:595.28pt;height:300pt;box-sizing:border-box;padding:6pt 68pt 0 68pt;break-after:page;overflow:hidden}'
            '.bx{border:1.4pt solid #000;padding:5pt 10pt;font-weight:700;margin-bottom:7pt}.b1{font-size:20pt}.b2{font-size:15pt;line-height:1.3}'
            '.cnt{font-size:11pt;margin:2pt 0 8pt}table{border-collapse:collapse;width:100%;font-size:11.5pt}th,td{border:.8pt solid #888;padding:3pt 8pt;text-align:right}th{background:#eee}'
            f'</style></head><body>{pages}</body></html>')
    return chrome_pdf(html, 'ban')


def front(kind, toc, total):
    """Instructions and table of contents, rebuilt for the new layout."""
    what = 'קובץ תרגילים' if kind == 'ex' else 'חוברת פתרונות מפורטים'
    rows = ''.join(f'<tr><td>שיעור {N(lab)}</td><td>{title}</td><td>{N(p)}</td></tr>' for lab, title, p in toc)
    inst = ('''<p>הקובץ בנוי לפי השיעורים כפי שנלמדו בפועל: פרק לכל שיעור, ובו בדיוק התרגילים שמתאימים לחומר של אותו שיעור. לכן תרגילי הבית של שיעור הם כל הפרק שלו, ולא צריך לחפש תרגילים בפרקים אחרים.</p>
<p>בתוך כל פרק התרגילים מסודרים לפי נושא, ובכל נושא מהקל אל הכבד. רמת הקושי מסומנת בכוכבים. בסוף הפרק תרגילים בסגנון בחינה: סיפור רקע אחד וכמה סעיפים.</p>
<p>כל התרגילים הם שאלות אמריקאיות עם חמש תשובות, ותשובה אחת נכונה בלבד. פותרים ב-Excel: בונים את החישוב בגיליון, ורק אחר כך בוחרים תשובה. כשלא נאמר אחרת, הערך הנקוב של אג״ח הוא 100 ש״ח.</p>
<p>פתרונות מלאים נמצאים בחוברת הפתרונות ובקובץ ה-Excel הנלווה, באותו מספור.</p>''' if kind == 'ex' else
            '''<p>החוברת בנויה לפי השיעורים כפי שנלמדו בפועל, באותו סדר ובאותו מספור כמו קובץ התרגילים: פרק לכל שיעור.</p>
<p>כל פתרון בנוי בשלבים, ומסתיים בתשובה ובהסבר למה כל אחת מהתשובות האחרות שגויה. כדאי לפתור כל תרגיל בעצמכם, ורק אחר כך לבדוק מול הפתרון.</p>''')
    html = (f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><style>{CSS}@page{{size:A4;margin:20mm 24mm 18mm}}body{{font-size:11.5pt;line-height:1.38}}'
            'h1{font-size:19pt;border:1.4pt solid #000;padding:5pt 10pt;margin:0 0 4mm}h2{font-size:14pt;margin:5mm 0 2mm}p{margin:0 0 2.5mm}'
            'table{border-collapse:collapse;width:100%}td{border-bottom:.6pt solid #999;padding:2.5pt 6pt;vertical-align:top}td:first-child{font-weight:700;white-space:nowrap;width:22mm}td:last-child{width:12mm;text-align:left}'
            '.upd{font-size:11pt;color:#444;margin-top:6mm}'
            f'</style></head><body><h1>{what}: הנחיות ותוכן עניינים</h1>{inst}<h2>תוכן העניינים</h2><table>{rows}</table>'
            f'<p class="upd">מהדורה מעודכנת לפי ההספק בשיעורים. שיעורים {N(1)} עד {N(TAUGHT)} מותאמים למה שנלמד בפועל; הפרקים שאחריהם יותאמו אחרי כל שיעור. סך הכל {N(total)} עמודים.</p></body></html>')
    f = chrome_pdf(html, 'front'); assert len(f) == 1, 'the front page must fit one page'
    return f


def footers(doc, skip=1):
    n = doc.page_count
    for i in range(skip, n):
        p = doc[i]
        p.draw_rect(fitz.Rect(0, BOT + 2, p.rect.width, p.rect.height - 20), color=None, fill=(1, 1, 1))
        t = f'{n} ' + 'ךותמ' + f' {i + 1} ' + 'דומע'
        w = FONT[False].text_length(t, fontsize=9.5)
        p.insert_text(((p.rect.width - w) / 2, 788), t, fontsize=9.5, fontname='dvr', fontfile=FR, color=(.2, .2, .2))


def build_pdf(kind):
    src = fitz.open(os.path.join(SRC, 'afm-exercises.pdf' if kind == 'ex' else 'afm-solutions.pdf'))
    st, end = chapters(src)
    first = {lab: p for lab, p in st}; nxt = {st[i][0]: (st[i + 1][1] if i + 1 < len(st) else end) for i in range(len(st))}
    A = {c: anchors(src, c, first[c], nxt[c] - 1) for c in OLD if c != 'N'}
    made = []   # the rendered new exercises, kept open while their pages are placed
    Q = {k: questions(src, A[OC(k)], k) for k in RES} if kind != 'ex' else {}   # read before the numbers are redrawn
    prepare(src, first, nxt)
    if kind != 'ex':   # Shay, 2026-12-22: the balance sheet of 100 against 100 is not in the lesson as it was taught; the solution points at the exercises that are
        for pg in src:
            for r in pg.search_for('100/100'):
                x1, base = 512.5, r.y1 - 2.9; sp = next(s for b in pg.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if '100/100' in s['text']); base = sp['origin'][1]
                x0 = pg.search_for('כשהמח״מים')[0].x1 if pg.search_for('כשהמח״מים') else r.x0 - 48
                t = 'כמו בתרגילים 2 ו-3 במצגת השיעור:'; vis = ''.join(reversed(t)); w = FONT[False].text_length(vis, fontsize=sp['size']); fs = sp['size'] * min(1, (x1 - x0 - 3) / w)
                pg.add_redact_annot(fitz.Rect(x0 + .5, sp['bbox'][1] + 1, x1 + 1, sp['bbox'][3] - 1), fill=(1, 1, 1)); pg.apply_redactions(images=0, graphics=0)
                pg.insert_text((x1 - FONT[False].text_length(vis, fontsize=fs), base), vis, fontsize=fs, fontname='dvx', fontfile=FR)
    W, Hh = src[0].rect.width, src[0].rect.height
    ban = banners(kind)
    body = fitz.open(); toc = []; rng = {}
    strip_page = first['1'] + 1
    def newpage():
        pg = body.new_page(width=W, height=Hh)
        pg.show_pdf_page(fitz.Rect(0, 40, W, TOP), src, strip_page, clip=fitz.Rect(0, 40, W, TOP))
        return pg
    with ThreadPoolExecutor(3) as ex:   # the new exercises are rendered side by side
        ks = [k for P in RELAID.values() for _, it in P['groups'] for k in it if OC(k) == 'N']; pre = dict(zip(ks, ex.map(lambda k: render(k, kind), ks)))
    count = 0
    for c, P in RELAID.items():
        page = newpage(); p0 = body.page_count - 1
        toc.append((str(c), P['title'], p0))
        bh = 78 + 26 * (1 + (len(P['title']) > 62)) + 30 + 19 * (1 + len(P['groups']) + (1 if P['exams'] else 0))
        page.show_pdf_page(fitz.Rect(0, TOP + 2, W, TOP + 2 + 300), ban, c - 1)
        y = TOP + 2 + bh
        keys = [k for _, it in P['groups'] for k in it] + P['exams']
        for key in keys:
            oc = OC(key)
            if kind != 'ex' and key in RES:   # the question as it is in the booklet, and the solution as a sheet, from where the question ends
                for (p, a, b), part in zip(Q[key], RES[key]['parts']):
                    if y + b - a + 120 > BOT: page = newpage(); y = TOP + 4
                    page.show_pdf_page(fitz.Rect(0, y, W, y + b - a), src, p, clip=fitz.Rect(0, a, W, b)); y += b - a
                    nd = render(key, kind, solution_page(part['html'], y)); made.append(nd)
                    for q in range(nd.page_count):
                        a1 = y if q == 0 else TOP; b1 = content_bottom(nd[q], a1, BOT)
                        if not b1: continue
                        if q: page = newpage()
                        page.show_pdf_page(fitz.Rect(0, a1, W, b1), nd, q, clip=fitz.Rect(0, a1, W, b1)); y1 = b1
                    y = y1 + 8
                y += 6; count += 1
                continue
            if oc == 'N':   # a new exercise: rendered in the booklet's layout, its number drawn at the left of ״תרגיל״ like a renumbered header
                nd = pre[key]; made.append(nd)
                sp = word_span(nd[0]); put(nd[0], sp['bbox'][0] - 3.2, sp['origin'][1], NEW[key], 12.5)
                segs = [(nd, p, TOP - 2, content_bottom(nd[p], TOP - 2, BOT)) for p in range(nd.page_count)]
                segs = [x for x in segs if x[3]]
            else:
                segs = [(src, p, a, b) for p, a, b in pieces(src, A[oc], key, nxt[oc])]
            for n_piece, (doc, p, a, b) in enumerate(segs):
                h = b - a
                if y + h > BOT:
                    page = newpage(); y = TOP + 4
                page.show_pdf_page(fitz.Rect(0, y, W, y + h), doc, p, clip=fitz.Rect(0, a, W, b))
                y += h + 6
            y += 6; count += 1
        rng[c] = (p0, body.page_count)
    # the chapters after them: their own pages, one lesson forward
    for old, new in SHIFT:
        p0 = body.page_count
        body.insert_pdf(src, from_page=first[old], to_page=nxt[old] - 1, links=False, annots=False)
        toc.append((new, None, p0)); rng[new] = (p0, body.page_count)
    return src, body, toc, rng, first


OLD_TITLES = {'10': 'אג״ח צמודות: מדד ודולר, ריאלי מול נומינלי, חילוץ תשואה והתאמות זמן',   # by the new label (SHIFT)
              '11': 'תמחור מניות: מודל הדיבידנדים והצמיחה, תשואת דיבידנד, מכפיל רווח ו-PVGO', '12': 'תמחור מניות, יישומים: מכפיל ענפי, PVGO, תשואת דיבידנד, צמיחה משתנה ודיבידנד רבעוני', '14': 'מודיליאני ומילר: מבנה ההון ושווי החברה'}


def pdfs(only=None):
    for kind, name in [x for x in (('ex', 'exercises'), ('sol', 'solutions')) if only in (None, x[0])]:
        src, body, toc, rng, first = build_pdf(kind)
        total = body.page_count + 2
        fr = front(kind, [(lab, t or OLD_TITLES[lab], p + 3) for lab, t, p in toc], total)
        full = fitz.open(); full.insert_pdf(src, from_page=0, to_page=0, links=False); full.insert_pdf(fr); full.insert_pdf(body)
        # each built lesson: the cover and its chapter, numbered on its own
        for c in LESSON_FILES:
            d = fitz.open(); d.insert_pdf(src, from_page=0, to_page=0, links=False)
            d.insert_pdf(body, from_page=rng[c][0], to_page=rng[c][1] - 1)
            for x in EXTRA.get(c, []): d.insert_pdf(body, from_page=rng[x][0], to_page=rng[x][1] - 1)
            footers(d)
            out = os.path.join(ROOT, 'lectures', f'lecture-{c}'); os.makedirs(out, exist_ok=True)
            d.save(os.path.join(out, f'{name}-{c}.pdf'), garbage=4, deflate=True)
            # every exercise of the chapter, in order, and nothing else: the headers read back from the new file
            got = [sp['text'].strip() for i in range(1, d.page_count) for b in sorted(d[i].get_text('dict')['blocks'], key=lambda b: b['bbox'][1]) for l in b.get('lines', []) for sp in l['spans']
                   if abs(sp['size'] - 12.5) < .3 and re.fullmatch(r'\s*\d+\.\d+\s*', sp['text'])]
            want = [NEW[k] for _, it in RELAID[c]['groups'] for k in it]
            assert got == want, (kind, c, got, want)
            old = [m for i in range(1, d.page_count) for m in re.findall(r'תרגיל\s*\d+\.\d+', d[i].get_text())]
            assert not old, ('an old number is still in the text', old[:5])
            print(name, 'lesson', c, 'pages', d.page_count, 'exercises', len(want), 'exams', len(RELAID[c]['exams']))
        footers(full)
        full.save(os.path.join(ROOT, 'materials', f'afm-{name}.pdf'), garbage=4, deflate=True)
        print(name, 'full pages', full.page_count, 'was', src.page_count)


# ---------------------------------------------------------------- the solutions workbook, in the same layout
REFS = re.compile(r'("[^"]*")|(\$?)([A-Z]{1,2})(\$?)(\d+)(?![\d(A-Za-z])')


def new_sheet(W0):
    """The solution blocks of the new exercises (booklet_new.py), on a sheet of their own in the source workbook, styled like the block of 5א.6.
    Returns the result cells to check after the recalculation: (key, label, coordinate, expected value)."""
    t = W0['שיעור 5א']
    a = next(r for r in range(1, t.max_row + 1) if str(t.cell(r, 1).value or '').startswith('תרגיל 5א.6 '))
    T = dict(hdr=t.cell(a, 1), text=t.cell(a + 1, 1), step=t.cell(a + 2, 1), label=t.cell(a + 3, 1), inp=t.cell(a + 3, 4), form=t.cell(a + 5, 4), note=t.cell(a + 5, 5),
             th=t.cell(a + 8, 2), tl=t.cell(a + 9, 2), td=t.cell(a + 9, 3), tlb=t.cell(a + 14, 2), tdb=t.cell(a + 14, 3), res=t.cell(a + 15, 4), mis=t.cell(a + 16, 1), ans=t.cell(a + 17, 1))
    assert T['hdr'].fill.fgColor.rgb == 'FFFCE4D6' and T['res'].fill.fgColor.rgb == 'FFFFFF00' and str(T['ans'].value).startswith('התשובה') and T['th'].value == 'עיתוי t', 'the template block moved'
    FMT = {'num': '#,##0.00;(#,##0.00)', 'pct': '0.00%;(0.00%)', 'num4': '0.0000;(0.0000)', 'int': '#,##0'}   # negatives in parentheses
    XF = lambda f: (lambda z: f'{z};({z})')(('#,##0' if f[0] == 'n' else '0') + ('.' + '0' * int(f[-1]) if f[-1] != '0' else '') + ('%' if f[0] == 'p' else ''))
    ws = W0.create_sheet('שיעור N'); ws.sheet_view.rightToLeft = True
    for k, dim in t.column_dimensions.items(): ws.column_dimensions[k].width = dim.width
    def put_cell(r, col, v, tpl, fmt=None, merge=None):
        c = ws.cell(r, col, v)
        c.font, c.fill, c.border, c.alignment = copy.copy(tpl.font), copy.copy(tpl.fill), copy.copy(tpl.border), copy.copy(tpl.alignment)
        c.number_format = fmt or tpl.number_format
        if merge: ws.merge_cells(start_row=r, start_column=col, end_row=r, end_column=merge)
        return c
    r, checks = 1, []
    for key, X in NEWX.items():
        a0 = r
        put_cell(r, 1, f'תרגיל {key}  |  {X["title"]}', T['hdr'], merge=10); ws.row_dimensions[r].height = 19.5
        sub = lambda v: re.sub(r'\{(\d+)\}', lambda m: str(a0 + 1 + int(m.group(1))), v) if isinstance(v, str) else v
        if 'grid' in X:   # an exercise written as a sheet (booklet_new8.py): the same cells as in the solution, then the stages in words
            G = X['grid']
            def long_text(r, v, kind):
                c = put_cell(r, 1, v, T[kind], merge=10); c.alignment = Alignment(horizontal='right', readingOrder=2, vertical='top', wrap_text=True); ws.row_dimensions[r].height = 16.5 * (1 + len(v) // 105)
            r += 1; long_text(r, f'נתון: {X["story"]}', 'text'); r += 1; long_text(r, f'נדרש: {X["ask"]}', 'text')
            off = r
            shift = lambda f: re.sub(r'(\$?[A-G]\$?)(\d+)', lambda m: m[1] + str(int(m[2]) + off), f)
            for i in range(1, G['rows'] + 1):
                hd = isinstance(G['data'].get(f'B{i}'), str)      # a header row of a table
                for col, c in enumerate('ABCDEFG', 1):
                    a = f'{c}{i}'
                    if a in G['sol']:
                        x = put_cell(off + i, col, shift(G['sol'][a]), T['res'], XF(G['fmt'][a])); checks.append((key, a, f'{c}{off + i}', round(G['v'][a], 4)))
                        x.alignment = Alignment(horizontal='right', readingOrder=2)
                    elif a in G['data']:
                        v = G['data'][a]; num = isinstance(v, (int, float))
                        x = put_cell(off + i, col, v, T['th'] if hd else T['inp'] if num else T['label'], XF(G['fmt'][a]) if num else 'General'); x.alignment = Alignment(horizontal='right', readingOrder=2, vertical='center', wrap_text=hd)
                ws.row_dimensions[off + i].height = 33 if hd else 16.5
            r = off + G['rows']
            for v in X['steps']: r += 1; long_text(r, v, 'text')
            r += 1; long_text(r, X['miss'], 'mis'); r += 1; long_text(r, X['fin'], 'ans')
            r += 2; continue
        for k, row in enumerate(X['rows']):
            r = a0 + 1 + k
            if len(row) == 1:
                kind = 'step' if row[0].startswith('שלב') else 'mis' if row[0].startswith('מסיחים') else 'ans' if row[0].startswith('התשובה') else 'text'
                c = put_cell(r, 1, row[0], T[kind], merge=10)
                long = len(row[0]) > 100
                if long: c.alignment = Alignment(horizontal='right', readingOrder=2, vertical='top', wrap_text=True)
                ws.row_dimensions[r].height = (15 if kind == 'mis' else 16.5) * (2 if long else 1)
            elif row[-1] in ('hdr', 'row'):
                _, b, cc, dd, how = row
                if how == 'hdr':
                    for col, v in ((2, b), (3, cc), (4, dd)): put_cell(r, col, v, T['th'])
                    ws.row_dimensions[r].height = 33
                else:
                    bold = b == 'ערך מהוון'
                    put_cell(r, 2, sub(b), T['tlb' if bold else 'tl'], 'General')
                    for col, v in ((3, cc), (4, dd)): put_cell(r, col, sub(v), T['tdb' if bold else 'td'], FMT['num'])
                    ws.row_dimensions[r].height = 15.75
            else:
                label, v, fmt = row[:3]; note = row[3] if len(row) > 3 else None; want = row[4] if len(row) > 4 else None
                put_cell(r, 1, label, T['label'], merge=3)
                put_cell(r, 4, sub(v), T['res'] if want is not None else T['form'] if isinstance(v, str) else T['inp'], FMT[fmt])
                if note: put_cell(r, 5, note, T['note'], merge=10)
                ws.row_dimensions[r].height = 16.5
                if want is not None: checks.append((key, label, f'D{r}', want))
        r += 2
    for key, R in RES.items():   # the rewritten solutions of the original exercises: question lines as they were, then each part with its cells and its stages
        old = next(i for i in range(1, t.max_row + 1) if re.match(rf'תרגיל {re.escape(key)}\s+\|' if '.' in key else rf'תרגיל בסגנון בחינה {key[-1]}\s+\|', str(t.cell(i, 1).value or '')))
        put_cell(r, 1, f'תרגיל {key}  |  ' + re.split(r'\s+\|\s+', t.cell(old, 1).value, maxsplit=1)[1], T['hdr'], merge=10); ws.row_dimensions[r].height = 19.5
        def words(r, v, kind):
            c = put_cell(r, 1, v, T[kind], merge=10); c.alignment = Alignment(horizontal='right', readingOrder=2, vertical='top', wrap_text=True); ws.row_dimensions[r].height = 16.5 * (1 + len(v) // 105)
        i = old + 1
        while re.match(r'(נתון:|נדרש:|אג״ח א: ע״נ)', str(t.cell(i, 1).value or '')): r += 1; words(r, t.cell(i, 1).value, 'text'); i += 1
        assert i > old + 1, key
        at = {}
        for P in R['parts']:
            if P.get('sec'): r += 1; words(r, f'סעיף {P["sec"]}: {P["ask"]}', 'step')
            lo, hi = P['rows']; at.update({i: r + 1 + i - lo for i in range(lo, hi + 1)})
            shift = lambda f: re.sub(r'(\$?[A-G]\$?)(\d+)', lambda m: m[1] + str(at[int(m[2])]), f)
            for i in range(lo, hi + 1):
                hd = isinstance(R['data'].get(f'B{i}'), str)
                for col, c in enumerate('ABCDEFG', 1):
                    a = f'{c}{i}'
                    if a in R['sol']:
                        x = put_cell(at[i], col, shift(R['sol'][a]), T['res'], XF(R['fmt'][a])); x.alignment = Alignment(horizontal='right', readingOrder=2); checks.append((key, a, f'{c}{at[i]}', round(R['v'][a], 4)))
                    elif a in R['data']:
                        v = R['data'][a]; num = isinstance(v, (int, float))
                        x = put_cell(at[i], col, v, T['th'] if hd else T['inp'] if num else T['label'], XF(R['fmt'][a]) if num else 'General'); x.alignment = Alignment(horizontal='right', readingOrder=2, vertical='center', wrap_text=hd)
                ws.row_dimensions[at[i]].height = 33 if hd else 16.5
            r = at[hi]
            for v in P['lines']: r += 1; words(r, v, 'text')
            r += 1; words(r, P['miss'], 'mis'); r += 1; words(r, P['fin'], 'ans')
        # the old block leaves the source sheet, so that every formula that stays there is still accounted for
        i = old + 1
        while i <= t.max_row and not re.match(r'תרגיל .+\s+\|', str(t.cell(i, 1).value or '')):
            for x in t[i]:
                if isinstance(x.value, str) and x.value.startswith('='): x.value = None
            i += 1
        r += 2
    return checks


def xlsx():
    W0 = load_workbook(os.path.join(SRC, 'afm-solutions.xlsx'))
    for ws in W0:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and '100/100' in c.value: c.value = c.value.replace('כמו במאזן 100/100 בהרצאה:', 'כמו בתרגילים 2 ו-3 במצגת השיעור:'); assert '100/100' not in c.value
    checks = new_sheet(W0)
    src0 = os.path.join(tempfile.mkdtemp(dir=os.environ.get('TMPDIR')), 'afm-solutions.xlsx'); W0.save(src0)   # the source with the new sheet: the reference for the check
    starts, order, titles = {}, {}, {}
    for c in OLD:
        ws0 = W0[f'שיעור {c}']; st = {}
        for r in range(1, ws0.max_row + 1):
            v = ws0.cell(r, 1).value
            if isinstance(v, str):
                m = re.match(r'תרגיל (N?\d+א?[.E]\d+)\s+\|', v) or re.match(r'תרגיל בסגנון בחינה (\d)\s+\|', v)
                if m: st[m.group(1) if re.search('[.E]', m.group(1)) else f'{c}E{m.group(1)}'] = r
        starts[c] = st; order[c] = sorted(st, key=st.get)
        for k in st: titles[k] = re.split(r'\s+\|\s+', ws0.cell(st[k], 1).value, maxsplit=1)[1]
    def block(key):
        c = 'N' if key in RES else OC(key); ws0 = W0[f'שיעור {c}']; a = starts[c][key]; i = order[c].index(key)
        b = starts[c][order[c][i + 1]] if i + 1 < len(order[c]) else ws0.max_row + 1
        while b - 1 > a and all(v.value is None for v in ws0[b - 1]): b -= 1
        return c, a, b
    wb = Workbook(); toc = wb.active; toc.title = 'תוכן'; toc.sheet_view.rightToLeft = True
    mapping, index = [], []
    def copy_rows(ws, ws0, sheet0, a, b, r_out, rename=None):
        dr = r_out - a
        for r in range(a, b):
            if ws0.row_dimensions[r].height: ws.row_dimensions[r + dr].height = ws0.row_dimensions[r].height
            for x in ws0[r]:
                if x.value is None and not x.has_style: continue
                n = ws.cell(r + dr, x.column); v = x.value
                if isinstance(v, str) and v.startswith('='):
                    assert '!' not in v, ('a formula reads another sheet', x.coordinate)
                    v = REFS.sub(lambda m: m.group(1) or f'{m.group(2)}{m.group(3)}{m.group(4)}{int(m.group(5)) + dr}', v)
                    mapping.append((sheet0, x.coordinate, ws.title, n.coordinate))
                elif rename and isinstance(v, str): v = rename(v)
                n.value = v
                if x.has_style:
                    n.font, n.fill, n.border, n.alignment = copy.copy(x.font), copy.copy(x.fill), copy.copy(x.border), copy.copy(x.alignment)
                    n.number_format, n.protection = x.number_format, copy.copy(x.protection)
        for mr in ws0.merged_cells.ranges:
            if a <= mr.min_row and mr.max_row < b:
                ws.merge_cells(start_row=mr.min_row + dr, start_column=mr.min_col, end_row=mr.max_row + dr, end_column=mr.max_col)
        return b + dr
    for c, P in RELAID.items():
        ws = wb.create_sheet(f'שיעור {c}'); ws.sheet_view.rightToLeft = True
        for k, dim in W0['שיעור 1'].column_dimensions.items(): ws.column_dimensions[k].width = dim.width
        if c in (8, 9):   # written as sheets: amounts stand in every column, and a narrow one shows them as ###
            for k in 'CDEFG': ws.column_dimensions[k].width = 16
        r_out = copy_rows(ws, W0['שיעור 1'], 'שיעור 1', 1, 4, 1) + 2
        ws['A1'] = f'פתרונות שיעור {c}: {P["title"]}'
        index.append((ws.title, None, f'שיעור {c}: {P["title"]}', 1))
        for key in [k for _, it in P['groups'] for k in it] + P['exams']:
            oc, a, b = block(key)
            head = (f'תרגיל {NEW[key]}' if 'E' not in key else f'תרגיל בסגנון בחינה {NEW[key]}')
            index.append((ws.title, head, titles[key], r_out))
            end = copy_rows(ws, W0[f'שיעור {oc}'], f'שיעור {oc}', a, b, r_out)
            ws.cell(r_out, 1).value = f'{head}  |  {titles[key]}'
            r_out = end + 1
    for old, new in SHIFT:
        ws0 = W0[f'שיעור {old}']; ws = wb.create_sheet(f'שיעור {new}'); ws.sheet_view.rightToLeft = True
        for k, dim in ws0.column_dimensions.items(): ws.column_dimensions[k].width = dim.width
        ren = lambda v, old=old, new=new: re.sub(r'^(תרגיל )' + re.escape(old) + r'(?=[.א])', r'\g<1>' + new.rstrip('א') if not old.endswith('א') else r'\g<1>' + new, v) if v.startswith('תרגיל ') else re.sub(r'^(פתרונות שיעור )' + re.escape(old) + r'(?=[:\s])', r'\g<1>' + new, v)
        copy_rows(ws, ws0, f'שיעור {old}', 1, ws0.max_row + 1, 1, rename=ren)
        index.append((ws.title, None, str(ws['A1'].value).replace('פתרונות ', ''), 1))
        for r in range(1, ws.max_row + 1):
            v = ws.cell(r, 1).value
            if isinstance(v, str) and re.match(r'תרגיל .+\s+\|', v):
                h, t = re.split(r'\s+\|\s+', v, maxsplit=1); index.append((ws.title, h, t, r))
    # the contents sheet, with a link to every exercise
    for i, t in enumerate(['פתרונות קובץ התרגילים באקסל: מימון מתקדם לחשבונאים', W0['תוכן']['A2'].value, W0['תוכן']['A3'].value, 'הגיליונות בנויים לפי השיעורים כפי שנלמדו בפועל, באותו מספור כמו קובץ התרגילים. לחצו על שם הגיליון או על תרגיל כדי לעבור אליו.'], 1):
        toc.cell(i, 1, t).font = Font(name='Arial', size=14 if i == 1 else 11, bold=i == 1)
    toc.column_dimensions['A'].width = 30; toc.column_dimensions['B'].width = 90
    r = 6
    for sheet, head, title, row in index:
        a = toc.cell(r, 1, head or sheet); a.hyperlink = f"#'{sheet}'!A{row}"; a.font = Font(name='Arial', size=11, bold=head is None, color='1B2D55', underline='single')
        toc.cell(r, 2, title).font = Font(name='Arial', size=11, bold=head is None)
        r += 1
    wb.calculation.fullCalcOnLoad = True
    out = os.path.join(ROOT, 'materials', 'afm-solutions.xlsx'); wb.save(out)
    d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
    def recalc(f):
        pr = subprocess.Popen(['soffice', '--headless', f'-env:UserInstallation=file://{d}/lo', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', d, f], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try: pr.wait(timeout=1200)
        except subprocess.TimeoutExpired: pr.kill(); raise SystemExit('LibreOffice did not finish')
        return os.path.join(d, os.path.basename(f))
    rn = recalc(out); os.rename(rn, os.path.join(d, 'new.xlsx'))
    V = load_workbook(os.path.join(d, 'new.xlsx'), data_only=True); V0 = load_workbook(recalc(src0), data_only=True)
    same = lambda p, q: p == q or (isinstance(p, (int, float)) and isinstance(q, (int, float)) and abs(p - q) < 1e-9 * max(1, abs(p)))
    bad = [(s0, a, s1, b, V0[s0][a].value, V[s1][b].value) for s0, a, s1, b in mapping if not same(V0[s0][a].value, V[s1][b].value)]
    errs = [(ws.title, x.coordinate) for ws in V for row in ws.iter_rows() for x in row if isinstance(x.value, str) and x.value.startswith('#')]
    n0 = sum(1 for ws in W0 for row in ws.iter_rows() for x in row if isinstance(x.value, str) and x.value.startswith('='))
    print('workbook sheets', wb.sheetnames, 'formulas', len(mapping), 'of', n0, 'mismatch', bad[:4], 'errors', errs[:4])
    assert not bad and not errs and len(mapping) == n0
    for key, label, coord, want in checks:   # the results of the new exercises, as the solutions state them
        got = V0['שיעור N'][coord].value
        assert isinstance(got, (int, float)) and round(got, 4) == want, (key, label, got, want)
    print('new exercises checked', [(k, l, round(V0['שיעור N'][c].value, 4)) for k, l, c, _ in checks])
    shutil.rmtree(os.path.dirname(src0), True)
    shutil.copy(os.path.join(d, 'new.xlsx'), out)
    for c in LESSON_FILES:
        one = load_workbook(out)
        for ws in list(one):
            if ws.title not in [f'שיעור {c}'] + [f'שיעור {x}' for x in EXTRA.get(c, [])]: del one[ws.title]
        one.save(os.path.join(ROOT, 'lectures', f'lecture-{c}', f'solutions-{c}.xlsx'))
    shutil.rmtree(d, True)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('all', 'pdf'): pdfs(sys.argv[2] if len(sys.argv) > 2 else None)      # 'pdf ex' and 'pdf sol' may run side by side
    if what in ('all', 'xlsx'): xlsx()
