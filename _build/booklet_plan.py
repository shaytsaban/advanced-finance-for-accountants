# The layout of the exercise booklet by lessons as they were actually taught (Shay, 2026-11-10: chapter N of the booklet must be
# exactly the homework of lesson N, renumbered N.1, N.2, ...). Keys are the numbers of the original booklet in src/: '1.3' is
# exercise 1.3, '1E1' is exam-style exercise 1 of chapter 1. When a lesson ends early, move keys between chapters here and rebuild.
RELAID = {
 1: dict(title='אג״ח שקליות: שווי, ריבית נקובה ותשואה לפדיון, פרמיה ונכיון, קופון חצי שנתי ורבעוני',
         groups=[('שווי אג״ח, פרמיה ונכיון', ['1.1', '1.2', '1.5', '1.8']), ('קופון חצי שנתי ורבעוני', ['1.4', '1.6', '1.9', '1.17', '1.18'])], exams=[]),
 2: dict(title='אג״ח לשיעורין, שווי מיד אחרי תשלום ושווי בין מועדי תשלום',
         groups=[('אג״ח לשיעורין: לוח סילוקין וקופון על היתרה', ['1.3', '1.7', '2.1', '2.3', '2.4', '1.10', '1.11', '2.6', '1.13', '2.9', '2.17']),
                 ('שווי מיד אחרי תשלום', ['1.14', '2.8']), ('שווי בין מועדי תשלום', ['1.12', '2.11', '1.15', '1.16', '2.15'])], exams=['1E1', '1E2']),
 3: dict(title='שווי רגע לפני תשלום, וחילוץ תשואה לפדיון, גם בין מועדי תשלום',
         groups=[('שווי רגע לפני תשלום', ['2.7', '2.13']), ('חילוץ תשואה לפדיון: IRR ו-RATE', ['2.2', '2.5', '2.10', '2.12']), ('חילוץ תשואה בין מועדי תשלום', ['2.14', '2.16'])], exams=['2E1', '2E2']),
 # Shay, 2026-11-24: lesson 4 covered complex yield questions, partial periods and HPR. It stopped at slide 19, before duration: 4.9 moved to lesson 5.
 4: dict(title='תרגילים מורכבים בחילוץ תשואה, תקופות חלקיות ותשואה לתקופת החזקה (HPR)',
         groups=[('חילוץ תשואה לפדיון: חזרה ותרגילים מורכבים', ['3.1', '3.2', '3.3', '3.4', '3.5', '3.6', '3.9', '3.11', '3.12', '3.19', '4.14']),
                 ('תקופות חלקיות ושורות 0', ['3.10', '3.13', '3.14', '3.15', '3.18', '4.13', '4.16', '4.18']),
                 ('תשואה לתקופת החזקה (HPR)', ['3.7', '3.8', '3.16', '3.17', '4.8', '4.11', '4.15', '4.19'])], exams=['3E1', '3E2', '4E2']),
 5: dict(title='מק״מ, אג״ח צמיתה, ומח״מ ורגישות המחיר לריבית',
         groups=[('מק״מ', ['4.1', '4.3', '4.4', '4.6']), ('אג״ח צמיתה', ['4.2', '4.5', '4.7', '4.17']), ('מח״מ: המשמעות, הרגישות לריבית והחישוב', ['4.9', '4.10'])], exams=['4E1']),
 # Shay, 2026-12-01: lesson 5 stopped at slide 26, after the duration table. Shay, 2026-12-02: lesson 6 is all duration.
 # Shay, 2026-12-08: the numbering ״6א.13״ was cumbersome. The old duration chapter (5א) is now cut exercise by exercise into chapter 6, numbered
 # 6.1 to 6.16, and grouped by the parts of lesson 6 in the order they are taught; inside each group from easy to hard. Keys: '5א.6', '5אE1'.
 6: dict(title='מח״מ: חישוב במצבים שונים, קירוב לשינוי במחיר ובחירת אג״ח לפי צפי לריבית',
         groups=[('מח״מ: הגדרה, נוסחה וקופון שנתי', ['5א.2', '5א.6']),
                 ('מח״מ במצבים שונים: תשלום יחיד, קופון חצי שנתי ורבעוני, אג״ח לשיעורין', ['5א.1', '5א.8', '5א.9', '5א.11', '5א.13']),
                 # Shay, 2026-12-08: the approximation by the adjusted duration was taught and the original booklet has no exercise on it:
                 # three new exercises, written in its layout (booklet_new.py)
                 ('מח״מ מתואם וקירוב לשינוי במחיר', ['N6.1', 'N6.2', 'N6.3']),
                 # Shay, 2026-12-15: the recording shows the properties slides skipped; their exercises (5א.3, 5א.10) moved to chapter 7.
                 # Choosing by the rate forecast was taught after the approximation, so it closes the chapter. 5.2, the duration refresher,
                 # stays at the head of the indexed-bonds chapter
                 ('בחירת אג״ח לפי צפי לריבית', ['4.12'])], exams=[]),
 # Shay, 2026-12-08: lesson 6 stopped at slide 29, at the end of the approximation. Portfolio duration and immunization, with their exercises and the
 # two duration exams (both are immunization questions), opened lesson 7. Indexed bonds and the chapters after them moved one lesson forward.
 # Shay, 2026-12-15, after lesson 7: it taught the approximation (small and large changes), the properties and the edge cases, and closed with a
 # perpetuity question; immunization moved to lesson 8. Chapter 7 follows the lesson's three rounds. The original booklet has no exercise on the
 # approximation for small against large changes, on a T-bill's duration or on a perpetuity's: three new ones (booklet_new.py), as in chapter 6.
 7: dict(title='הקירוב, תכונות המח״מ ומקרי קצה: מק״מ ואג״ח צמיתה',
         groups=[('הקירוב: שינוי קטן מול שינוי גדול', ['N7.1']),
                 ('תכונות המח״מ: קופון, תשואה ואפס קופון', ['5א.3', '5א.10']),
                 ('מקרי קצה: המח״מ של מק״מ ושל אג״ח צמיתה', ['N7.2', 'N7.3'])], exams=[]),
 # Shay, 2026-12-15: portfolio duration and immunization are lesson 8. Shay, 2026-12-22, after the lesson: it stopped at slide 13, the two requirements
 # (which portfolio immunizes). Chapter 8 is intensive practice of what was taught, and of nothing else: twelve new exercises (booklet_new8.py) beside the
 # two of the original booklet that fit. The immunization weights, the units, the hard cases and the two exam-style exercises are chapter 9.
 8: dict(title='התחייבות מול ריבית, מח״מ של תיק ושתי דרישות החיסון',
         groups=[('התחייבות ואג״ח שמולה כשהתשואה משתנה', ['N8.1', 'N8.2', 'N8.3', 'N8.4', 'N8.5']),
                 ('השינוי המשוער לפי המח״מ המתואם', ['N8.6', 'N8.7']),
                 ('מח״מ של תיק ושל אג״ח עם קופון', ['N8.8', 'N8.9', 'N8.10', '5א.4']),
                 ('חיסון פיננסי: שתי הדרישות', ['5א.7', 'N8.11', 'N8.12'])], exams=[]),
 9: dict(title='משקלי החיסון, הסכומים והיחידות',
         groups=[('משקלי החיסון: כמה להשקיע, והאם זה עובד', ['N9.1', '5א.5', 'N9.2', '5א.12']),
                 ('חיסון מורכב: תיק קיים, שני תשלומים, בדיקת הצעה וחילוץ', ['N9.3', '5א.14', '5א.15', 'N9.4'])], exams=['5אE1', '5אE2']),
}
# the chapters after them keep their content and move one lesson forward: old label -> new label
SHIFT = [('5', '10'), ('6', '11'), ('7', '12'), ('9', '14')]   # Shay, 2026-12-22: immunization takes lessons 8 and 9, so these move one more lesson
# a lesson whose homework also takes a whole moved chapter: lesson -> new labels of those chapters
EXTRA = {}

import re
OC = lambda key: re.match(r'N|\d+א?', key).group(0)   # the chapter of the original booklet that a key comes from: '4.12' -> '4', '5א.6' and '5אE1' -> '5א'; 'N' = new (booklet_new.py)

NEW = {}        # old key -> new label ('2.5', or 'בחינה 1' inside its chapter) ; CH[old key] -> new chapter
CH = {}
for c, P in RELAID.items():
    n = 0
    for _, items in P['groups']:
        for k in items:
            n += 1; NEW[k] = f'{c}.{n}'; CH[k] = c
    for j, k in enumerate(P['exams'], 1):
        NEW[k] = str(j); CH[k] = c
assert len(NEW) == sum(len(i) for P in RELAID.values() for _, i in P['groups']) + sum(len(P['exams']) for P in RELAID.values())


def EXN(old):
    """The new number of an exercise of the original booklet, for the decks: EXN('1.6') -> '1.6' or '2.3'."""
    return NEW[old]


def span(c, group=None):
    """'2.1 עד 2.11' for a whole chapter or one of its groups."""
    P = RELAID[c]; items = [k for g, it in P['groups'] for k in it if group is None or g == group]
    a, b = NEW[items[0]], NEW[items[-1]]
    return a if a == b else (f'{a} ו-{b}' if len(items) == 2 else f'{a} עד {b}')
