"""Print or check translated Markdown tables from the aggregate data. No network access."""
import argparse
from fractions import Fraction as F

import retry_cost as c

FILES = {'en': 'README.md', 'fa': 'README.fa.md', 'ar': 'README.ar.md'}
DIGITS = {'en': '0123456789.', 'fa': '۰۱۲۳۴۵۶۷۸۹٫', 'ar': '٠١٢٣٤٥٦٧٨٩٫'}
HEADERS = {
    'en': 'Configuration | Mean extra passes | Pairs saving money (of 12) | Mean saving ($)',
    'fa': 'پیکربندی | میانگین پذیرش‌های اضافه | حالت‌های کم‌هزینه‌تر از ۱۲ حالت | میانگین صرفه‌جویی به دلار',
    'ar': 'الإعداد | متوسط النجاحات الإضافية | حالات التوفير من أصل ١٢ | متوسط الوفر بالدولار',
}


def display(x, lang):
    cents = int(abs(x)*100 + F(1, 2))
    text = ('-' if x < 0 else '') + f'{cents//100}.{cents%100:02}'
    return text.translate(str.maketrans(DIGITS['en'], DIGITS[lang]))


def report(lang):
    pairs = list(c.pair_rows(c.load()))
    lines = ['| ' + HEADERS[lang] + ' |', '| --- | ---: | ---: | ---: |']
    for agent in c.AGENTS:
        batch = [p for p in pairs if p['configuration'] == agent]
        c.need(len(batch) == 12, 'Missing pair')
        extra = F(sum(p['recovered'] for p in batch), 12)
        saved = F(sum(p['savings_cents_0s'] for p in batch), 1200)
        wins = str(sum(p['savings_cents_0s'] > 0 for p in batch))
        wins = wins.translate(str.maketrans(DIGITS['en'], DIGITS[lang]))
        lines.append(f'| {agent} | {display(extra, lang)} | {wins} | {display(saved, lang)} |')
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=[*FILES, 'check'])
    action = parser.parse_args().action
    if action == 'check':
        for locale, name in FILES.items():
            text = (c.HERE/name).read_text(encoding='utf-8')
            c.need(text.count(report(locale)) == 1, 'Check the table in ' + name)
        print('Matched three guide tables against all 48 ordered pairs.')
    else:
        print(report(action))
