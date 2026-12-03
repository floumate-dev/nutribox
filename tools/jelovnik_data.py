"""Write a menu period into the page sources (landing + jelovnik, SR/EN/RU).

    python3 tools/jelovnik_data.py jelovnik/jelovnik-2026-11-30.json

Reads <name>.json (made by tools/jelovnik_<period>.py from Vuksan's PDF) and
<name>.prevod.tsv (sr, en, ru dish names) and replaces the jelovnik() data method in
design/Jelovnik[.en|.ru].dc.html and design/Main[.en|.ru].dc.html. The render logic
in those files reads only this data, so a new 3-week menu needs no other change.
Then: python3 tools/build_webflow.py build (see webflow/jelovnik/README.md).

Data shapes:
  Jelovnik: days [[short, "d.m.", long]], weeks [[tab label, title tail]],
            m[meni][dan][obrok] = [jelo, posno 0/1] or [jelo, posno 0/1, alternativa] (izbor B; užina nema)
  Main:     {sve, 0..4}: 18 example dishes [jelo, meni, obrok, posno 0/1, alternativa ili ""] from week 1
Menus (index): 0 Balance, 1 Fish, 2 Vegetarijanski, 3 Vegan, 4 Posno.
"""
import csv
import datetime
import json
import re
import sys
from pathlib import Path

repo = Path(__file__).resolve().parent.parent
MENUS = ['Balance', 'Fish', 'Vegetarijanski', 'Vegan', 'Posno']
LANGS = ['sr', 'en', 'ru']

WD_SHORT = {'sr': ['Pon', 'Uto', 'Sre', 'Čet', 'Pet', 'Sub', 'Ned'],
            'en': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
            'ru': ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']}
WD_LONG = {'sr': ['Ponedeljak', 'Utorak', 'Sreda', 'Četvrtak', 'Petak', 'Subota', 'Nedelja'],
           'en': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
           'ru': ['Понедельник', 'Вторник', 'Среда', 'Четверг', 'Пятница', 'Суббота', 'Воскресенье']}
# nominativ (naslov dana), genitiv (naslov stranice), skraćeno (dugme nedelje)
MONTH = {'sr': (['januar', 'februar', 'mart', 'april', 'maj', 'jun', 'jul', 'avgust', 'septembar', 'oktobar', 'novembar', 'decembar'],
                ['januara', 'februara', 'marta', 'aprila', 'maja', 'juna', 'jula', 'avgusta', 'septembra', 'oktobra', 'novembra', 'decembra'],
                ['jan', 'feb', 'mar', 'apr', 'maj', 'jun', 'jul', 'avg', 'sep', 'okt', 'nov', 'dec']),
         'en': (['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],) * 2
               + (['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],),
         'ru': (['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'],) * 2
               + (['янв.', 'февр.', 'мар.', 'апр.', 'мая', 'июн.', 'июл.', 'авг.', 'сент.', 'окт.', 'нояб.', 'дек.'],)}


def day_row(lang, dt):
    nom = MONTH[lang][0][dt.month - 1]
    if lang == 'sr':
        long = f'{WD_LONG[lang][dt.weekday()]}, {dt.day}. {nom}'
    elif lang == 'en':
        long = f'{WD_LONG[lang][dt.weekday()]}, {nom} {dt.day}'
    else:
        long = f'{WD_LONG[lang][dt.weekday()]}, {dt.day} {nom}'
    return [WD_SHORT[lang][dt.weekday()], f'{dt.day}.{dt.month}.', long]


def week_row(lang, a, b):
    """Tab label and the title tail for the week a..b (dates)."""
    gen, short = MONTH[lang][1], MONTH[lang][2]
    same = a.month == b.month
    if lang == 'sr':
        label = f'{a.day}-{b.day}. {short[b.month - 1]}' if same else f'{a.day}. {short[a.month - 1]} - {b.day}. {short[b.month - 1]}'
        title = f'od {a.day}. do {b.day}. {gen[b.month - 1]}' if same else f'od {a.day}. {gen[a.month - 1]} do {b.day}. {gen[b.month - 1]}'
    elif lang == 'en':
        label = f'{short[a.month - 1]} {a.day}-{b.day}' if same else f'{short[a.month - 1]} {a.day} - {short[b.month - 1]} {b.day}'
        title = f'from {gen[a.month - 1]} {a.day} to {b.day}' if same else f'from {gen[a.month - 1]} {a.day} to {gen[b.month - 1]} {b.day}'
    else:
        label = f'{a.day}-{b.day} {short[b.month - 1]}' if same else f'{a.day} {short[a.month - 1]} - {b.day} {short[b.month - 1]}'
        title = f'с {a.day} по {b.day} {gen[b.month - 1]}' if same else f'с {a.day} {gen[a.month - 1]} по {b.day} {gen[b.month - 1]}'
    return [label, title]


def jd(x):
    return json.dumps(x, ensure_ascii=False, separators=(',', ':'))


def examples(m):
    """18 example dishes per landing filter, from week 1, no repeats within a filter."""
    out = {}

    def take(pairs):
        seen, rows = set(), []
        for mi, dy, ml in pairs:
            d = m[MENUS[mi]][dy][ml]
            if d['jelo'] not in seen:
                seen.add(d['jelo'])
                rows.append((d['jelo'], mi, ml, int(d['posno']), d.get('alt') or ''))
            if len(rows) == 18:
                break
        return rows

    # Sve: dan po dan, svi meniji redom
    out['sve'] = take((mi, dy, ml) for dy in range(7) for mi in range(5) for ml in range(4))
    for mi in range(5):
        out[str(mi)] = take((mi, dy, ml) for dy in range(7) for ml in range(4))
    return out


def replace_method(path, method):
    t = path.read_text()
    a = t.index('  jelovnik() {\n')
    b = t.index('\n  }\n  renderVals() {', a) + len('\n  }\n')
    path.write_text(t[:a] + method + t[b:])


def main(src):
    src = Path(src)
    d = json.loads(src.read_text())
    tr = {r['sr']: r for r in csv.DictReader(src.with_name(src.stem + '.prevod.tsv').open(), delimiter='\t')}
    assert d['meniji'] == MENUS, d['meniji']
    dates = [datetime.date.fromisoformat(x) for x in d['datumi']]
    assert len(dates) == 21 and dates[0].weekday() == 0
    a, b = d['period'].split('/')
    note = f'Nutribox jelovnik {dates[0].day}.{dates[0].month}. do {dates[-1].day}.{dates[-1].month}.{dates[-1].year} ({src.name})'
    ex = examples(d['m'])
    for lang in LANGS:
        name = (lambda s: s) if lang == 'sr' else (lambda s, l=lang: tr[s][l])
        days = [day_row(lang, x) for x in dates]
        weeks = [week_row(lang, dates[w * 7], dates[w * 7 + 6]) for w in range(3)]
        m = [[[[name(x['jelo']), int(x['posno'])] + ([name(x['alt'])] if x.get('alt') else []) for x in day]
               for day in d['m'][mn]] for mn in MENUS]
        has_alt = any(x.get('alt') for mn in MENUS for day in d['m'][mn] for x in day)
        y, mo, da = dates[0].year, dates[0].month - 1, dates[0].day
        jel = ('  jelovnik() {\n'
               f'    // {note}: m[meni][dan][obrok] = [jelo, posno' + (', alternativa (izbor B; užina nema)' if has_alt else '') + ']; meniji Balance, Fish, Vegetarijanski, Vegan, Posno. Bez kcal i makroa po jelu (PDF ih nema).\n'
               '    return {\n'
               f'      start: [{y}, {mo}, {da}],\n'
               f'      days: {jd(days)},\n'
               f'      weeks: {jd(weeks)},\n'
               '      m: [\n' + ',\n'.join('        [\n' + ',\n'.join('          ' + jd(day) for day in mm) + '\n        ]' for mm in m) + '\n      ]\n'
               '    };\n  }\n')
        replace_method(repo / 'design' / ('Jelovnik.dc.html' if lang == 'sr' else f'Jelovnik.{lang}.dc.html'), jel)
        main_m = ('  jelovnik() {\n'
                  f'    // po filteru: [jelo, meni, obrok, posno, alternativa], primeri iz prve nedelje; {note}\n'
                  '    return {\n' + ',\n'.join(
                      f'      "{k}": [\n' + ',\n'.join('        ' + jd([name(r[0]), r[1], r[2], r[3], name(r[4]) if r[4] else '']) for r in rows) + '\n      ]'
                      for k, rows in ex.items()) + '\n    };\n  }\n')
        replace_method(repo / 'design' / ('Main.dc.html' if lang == 'sr' else f'Main.{lang}.dc.html'), main_m)
    print('ok', note, {k: len(v) for k, v in ex.items()})


if __name__ == '__main__':
    main(sys.argv[1])
