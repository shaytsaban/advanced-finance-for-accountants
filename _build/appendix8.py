# The companion Excel of lesson 8 on (Shay, 2026-12-22: ״שסטודנט יוכל לקבל שאלה ברורה לרבות אמריקאית ולפתור אותה באקסל נלווה בשלבים ברורים מאד״).
# A tab for each exercise: the table in exactly the cells of the slide, empty; beside it the question, five answers, a cell for the answer, and the stages,
# each with a check of its own. The full solution is in a tab of its own. Executed by build_appendix.py (same names in scope).
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter as CL
FN = lambda **k: Font(name='Arial', size=k.pop('size', 12), **k)
RT = lambda **k: Alignment(horizontal=k.pop('h', 'right'), vertical=k.pop('v', 'center'), wrap_text=True, readingOrder=2, **k)
fill = lambda c: PatternFill('solid', fgColor=c)
OKT, NOT_ = 'נכון', 'לבדוק שוב'
PW = 62                                         # characters in one line of the question column
PLAIN = lambda t: re.sub('<[^>]+>', '', t).replace('¤', '$')
tabx, tabs = lambda i: f'תרגיל {i}', lambda i: f'פתרון {i}'
num = lambda f: float(f[:-1]) / 100 if f.endswith('%') else (float(f) if re.fullmatch(r'-?\d+(\.\d+)?', f) else f)


def ifmt(s, a):
    f = s['sol'][a]
    if s['fmt'].get(a): return xfmt(s['fmt'][a])
    if f.startswith('='): return '#,##0.00' if abs(s['vals'][a] - round(s['vals'][a])) > 1e-9 else '#,##0'
    if f.endswith('%'): return '0.0%' if '.' in f else '0%'
    return '#,##0' + ('.' + '0' * len(f.split('.')[1]) if '.' in f else '')


def table(ws, s, solved):
    for j, px in enumerate(s['widths']): ws.column_dimensions[CL(j + 1)].width = max(9, round(px / 6.6))
    for a, v in s['data'].items():
        c = ws[a]; c.value = v; r = int(re.sub('[A-Z]', '', a)); c.font = FN(bold=True); c.alignment = RT()
        if r in s['head']: c.fill = fill(NAVY); c.font = FN(bold=True, color='FFFFFF'); c.alignment = RT(h='center'); c.border = BOX
    for a, f in s['sol'].items():
        c = ws[a]; c.fill = fill(GRN if solved else YEL); c.border = BOX; c.font = FN(); c.alignment = Alignment(horizontal='center', vertical='center'); c.number_format = (lambda f: f'{f};({f})')(ifmt(s, a))   # a negative result in parentheses, as in the lessons
        if solved: c.value = f if f.startswith('=') else num(f)


def block(ws, r, col, text, font, lines=None, bg=None, col2=None):
    n = lines or max(1, -(-len(text) // PW))
    ws.merge_cells(start_row=r, start_column=col, end_row=r + n - 1, end_column=col2 or col + 1)
    c = ws.cell(r, col, text); c.font = font; c.alignment = RT(v='top' if n > 1 else 'center')
    if bg: c.fill = fill(bg)
    return r + n


def panel(ws, s, i, solved):
    """The question and the stages, two columns after the table: text, and formula or check. Returns the cell of the answer."""
    q, k = s['cols'] + 2, s['cols'] + 3
    ws.column_dimensions[CL(q - 1)].width = 3; ws.column_dimensions[CL(q)].width = 50; ws.column_dimensions[CL(k)].width = 34 if solved else 18
    r = block(ws, 1, q, s['title'], FN(size=15, bold=True, color=NAVY))
    a = None
    if not solved:
        r = block(ws, r, q, PLAIN(s['story']), FN())
        if s['table']:
            hd, rows = s['table']
            for row in rows: r = block(ws, r, q, f'אג״ח {row[0]}: ' + ', '.join(f'{h} {v}' for h, v in zip(hd[1:], row[1:])), FN())
        r = block(ws, r, q, PLAIN(s['ask']), FN(bold=True, color=NAVY))
        for j, t in enumerate(s['opts']): r = block(ws, r, q, f'{"אבגדה"[j]}. {t}', FN())
        c = ws.cell(r, q, 'התשובה שלי (בוחרים אות מהרשימה):'); c.font = FN(bold=True); c.alignment = RT()
        c = ws.cell(r, k); c.fill = fill(YEL); c.border = BOX; c.font = FN(bold=True); c.alignment = RT(h='center'); a = c.coordinate
        dv = DataValidation(type='list', formula1='"א,ב,ג,ד,ה"', allow_blank=True); ws.add_data_validation(dv); dv.add(c)
        c = ws.cell(r + 1, k, f'=IF({a}="","",IF({a}=\'{tabs(i)}\'!{s["anscell"]},"{OKT}","{NOT_}"))'); c.font = FN(bold=True); c.alignment = RT(h='center'); s['anscheck'] = c.coordinate
        r += 2
    else:
        c = ws.cell(r, q, 'התשובה הנכונה:'); c.font = FN(bold=True); c.alignment = RT()
        c = ws.cell(r, k, 'אבגדה'[s['a']]); c.font = FN(bold=True); c.fill = fill(GRN); c.border = BOX; c.alignment = RT(h='center'); assert c.coordinate == s['anscell']
        r = block(ws, r + 1, q, PLAIN(s['opts'][s['a']]), FN(bold=True)); r = block(ws, r, q, PLAIN(s['expl'][s['a']]), FN())
        for j, t in enumerate(s['expl']):
            if j != s['a']: r = block(ws, r, q, f'{"אבגדה"[j]}. {PLAIN(s["opts"][j])}: {PLAIN(t)}', FN(color='5D6A86'))
    c = ws.cell(r, q, 'שלבי הפתרון'); c.font = FN(bold=True, color='FFFFFF'); c.fill = fill(NAVY); c.alignment = RT()
    c = ws.cell(r, k, 'הנוסחה בתא הראשון' if solved else 'בדיקת השלב'); c.font = FN(bold=True, color='FFFFFF'); c.fill = fill(NAVY); c.alignment = RT(h='center')
    r += 1
    if not solved: s['checks'] = []
    for j, ((nm, do), ks) in enumerate(zip(s['plan'], s['stepcells'])):
        t = (f'{j}. ' if j else '') + f'{nm}: {PLAIN(do)}'.replace('בתא הצהוב', 'בתא הירוק' if solved else 'בתא הצהוב'); n = max(1, -(-len(t) // 44))
        rng = ks[0] if len(ks) == 1 else f'{ks[0]} עד {ks[-1]}' if len(ks) > 2 else ' ו-'.join(ks)
        for cc in (q, k):
            if n > 1: ws.merge_cells(start_row=r, start_column=cc, end_row=r + n - 1, end_column=cc)
        c = ws.cell(r, q, t); c.font = FN(); c.alignment = RT(); c.border = BOX
        c = ws.cell(r, k); c.border = BOX; c.font = FN(bold=True)
        if solved:
            c.value = f'{ks[0]}:  {s["sol"][ks[0]]}' if j else 'נתוני השאלה'; c.alignment = Alignment(horizontal='left' if j else 'center', vertical='center', wrap_text=True, readingOrder=1 if j else 2); c.font = FN(bold=bool(j), color='0B5D34' if j else '000000')
        else:
            S_ = f"'{tabs(i)}'!"
            t = ','.join(f'ABS({x}-{S_}{x})<=0.00005*MAX(1,ABS({S_}{x}))' for x in ks)
            c.value = f'=IF({"+".join(f"COUNTA({x})" for x in ks)}<{len(ks)},"",IFERROR(IF(AND({t}),"{OKT}","{NOT_}"),"{NOT_}"))'; c.alignment = RT(h='center'); s['checks'].append(c.coordinate)
        r += n
    c = ws.cell(r + 1, q, 'לפתרון המלא' if not solved else f'חזרה לתרגיל {i}'); c.hyperlink = f"#'{tabs(i) if not solved else tabx(i)}'!A1"; c.font = FN(color='1155CC', underline='single'); c.alignment = RT()
    c = ws.cell(r + 1, k, 'לתוכן'); c.hyperlink = "#'תוכן'!A1"; c.font = FN(color='1155CC', underline='single'); c.alignment = RT(h='center')
    for x in range(1, max(r + 2, s['rows'] + 1)): ws.row_dimensions[x].height = 21
    if not solved:
        zone = f'{CL(k)}1:{CL(k)}{r}'
        ws.conditional_formatting.add(zone, CellIsRule(operator='equal', formula=[f'"{OKT}"'], fill=fill(GRN), font=Font(color='0B5D34', bold=True)))
        ws.conditional_formatting.add(zone, CellIsRule(operator='equal', formula=[f'"{NOT_}"'], fill=fill('FDE2DD'), font=Font(color='B3261E', bold=True)))
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1; ws.sheet_properties.pageSetUpPr.fitToPage = True
    return a


def build(fillin=None):
    """The workbook. fillin(s, address): what a test types in the exercise tabs (None: they stay empty, as published)."""
    from openpyxl.worksheet.properties import PageSetupProperties
    wb = Workbook(); w0 = wb.active; w0.title = 'תוכן'
    for i, s in enumerate(XSPECS, 1): s['anscell'] = f'{CL(s["cols"] + 3)}2'
    X = [wb.create_sheet(tabx(i)) for i in range(1, len(XSPECS) + 1)]; Y = [wb.create_sheet(tabs(i)) for i in range(1, len(XSPECS) + 1)]
    for i, s in enumerate(XSPECS, 1):
        for ws, solved in ((X[i - 1], False), (Y[i - 1], True)):
            ws.sheet_view.rightToLeft = True; ws.sheet_view.showGridLines = not solved; ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
            ws.sheet_properties.tabColor = '2E9E4F' if solved else 'E8A413'
            table(ws, s, solved); a = panel(ws, s, i, solved)
            if not solved:
                s['ans'] = a
                if fillin:
                    for x in s['sol']: ws[x].value = fillin(s, x)
                    ws[a].value = fillin(s, None)
    w0.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True); w0.page_setup.orientation = 'landscape'; w0.page_setup.fitToHeight = 1; w0.sheet_view.rightToLeft = True; w0.sheet_view.showGridLines = False
    for c, w in zip('ABCD', (10, 46, 18, 16)): w0.column_dimensions[c].width = w
    w0['A1'] = f'{COURSE}, שיעור {LESSON}: תרגילי השיעור'; w0['A1'].font = FN(size=16, bold=True, color=NAVY)
    for r, t in ((2, 'בכל לשונית תרגיל: השאלה וחמש התשובות, טבלה ריקה, ושלבי הפתרון. התאים זהים לתאים שבמצגת.'), (3, 'מקלידים את נתוני השאלה בתאים הצהובים, כותבים נוסחה בכל שלב, ולבסוף בוחרים תשובה.'), (4, 'ליד כל שלב מופיע ״נכון״ או ״לבדוק שוב״. הפתרון המלא, עם נוסחאות, בלשונית ״פתרון״ של אותו תרגיל.')):
        w0.cell(r, 1, t).font = FN(); w0.cell(r, 1).alignment = Alignment(horizontal='right', readingOrder=2)
    for j, t in enumerate(('מספר', 'התרגיל', 'התשובה שלי', 'פתרון')):
        c = w0.cell(6, j + 1, t); c.font = FN(bold=True, color='FFFFFF'); c.fill = fill(NAVY); c.alignment = RT(h='right' if j == 1 else 'center')
    for i, s in enumerate(XSPECS, 1):
        for j, v in enumerate((i, s['title'].split(': ', 1)[1] + '\u200f', f"='{tabx(i)}'!{s['anscheck']}", 'לפתרון')):
            c = w0.cell(6 + i, j + 1, v); c.font = FN(); c.border = BOX; c.alignment = RT(h='right' if j == 1 else 'center')
            if j in (1, 3): c.hyperlink = f"#'{tabx(i) if j == 1 else tabs(i)}'!A1"; c.font = FN(color='1155CC', underline='single')
        w0.row_dimensions[6 + i].height = 20
    w0.conditional_formatting.add(f'C7:C{6 + len(XSPECS)}', CellIsRule(operator='equal', formula=[f'"{OKT}"'], fill=fill(GRN)))
    w0.conditional_formatting.add(f'C7:C{6 + len(XSPECS)}', CellIsRule(operator='equal', formula=[f'"{NOT_}"'], fill=fill('FDE2DD')))
    wb.calculation.fullCalcOnLoad = True
    return wb


def recalc(wb, name):
    d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR')); p = os.path.join(d, 'in', name); os.makedirs(os.path.dirname(p)); wb.save(p)
    subprocess.run(['soffice', '--headless', f'-env:UserInstallation=file://{d}/lo', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', d, p], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=100)
    return d, os.path.join(d, name)


from concurrent.futures import ThreadPoolExecutor
OUT = os.path.abspath(os.path.join(H, '..', 'materials', f'lesson-{LESSON}-appendix.xlsx')); base = os.path.basename(OUT)
right = lambda s, x: 'אבגדה'[s['a']] if x is None else (s['sol'][x] if s['sol'][x].startswith('=') else num(s['sol'][x]))
wrong = lambda s, x: 'אבגדה'[(s['a'] + 1) % 5] if x is None else s['vals'][x] * 1.02 + .01
books = [build(), build(right), build(wrong)]
with ThreadPoolExecutor(3) as ex: res = list(ex.map(lambda b: recalc(b, base), books))
V, V1, V2 = [load_workbook(p, data_only=True) for d, p in res]; bad, n, m, worst = [], 0, 0, 0.0
for i, s in enumerate(XSPECS, 1):
    for x in s['sol']:
        n += 1; lo, py = V[tabs(i)][x].value, s['vals'][x]
        if V[tabx(i)][x].value is not None: bad.append((s['sid'], x, 'leaked'))
        if not isinstance(lo, (int, float)): bad.append((s['sid'], x, lo, py)); continue
        rel = abs(lo - py) / max(1, abs(py)); worst = max(worst, rel)
        if rel > 1e-9: bad.append((s['sid'], x, lo, py))
    for c in s['checks'] + [s['anscheck']]:
        m += 1; got = [w[tabx(i)][c].value for w in (V, V1, V2)]
        if got[0] or got[1:] != [OKT, NOT_]: bad.append((s['sid'], c, got))
    if V[tabs(i)][s['anscell']].value != 'אבגדה'[s['a']]: bad.append((s['sid'], 'answer'))
neg = [(i, x, W[tabs(i)][x].number_format) for W in [load_workbook(res[0][1])] for i, s in enumerate(XSPECS, 1) for x in s['sol'] if s['vals'][x] < 0]
assert neg and all('(' in f.split(';')[1] for i, x, f in neg), neg   # negatives in parentheses, also after LibreOffice
print('exercises', len(XSPECS), 'cells', n, 'checks', m, 'largest relative gap', f'{worst:.1e}', 'problems', bad[:8])
assert not bad
shutil.copy(res[0][1], OUT)   # the recalculated copy, so values show in Protected View too
if os.environ.get('KEEP'): shutil.copy(res[1][1], os.environ['KEEP'])
for d, p in res: shutil.rmtree(d, True)
print(base, os.path.getsize(OUT))
