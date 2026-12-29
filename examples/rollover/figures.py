"""Reproduce the three self-contained SVG charts from orders.csv.

Run python3 figures.py to compare or add --write to regenerate the charts.
"""
import argparse
import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
KEYS = ["LH" * 6, "L" * 6 + "H" * 6, "H" * 6 + "L" * 6, "LLHH" * 3]
COPY = {
    "en": [
        "AI API PRICING    /    FICTIONAL EXAMPLE",
        "Same 12,000 requests. A $900 difference.",
        "With one month of credit rollover, the annual bill depends on when you use the API.",
        "500 requests", "1,500 requests", "Pay per request costs $2,400 in every row.",
        "Monthly demand", "Month 1 → 12", "Expiring first", "Fresh first",
        "Alternating", "Quiet start", "Busy start", "Two of each",
        "Which credits does the provider spend first?",
        "In the last row, spending fresh units first adds $450 to the annual bill.",
        "$150/month for 1,000 requests, then $0.30 each. Pay per request costs $0.20.",
        "Annual cost in USD. No starting credit or refund. Four of 924 possible orders.",
        "Ahmadreza Samadi",
    ],
    "fa": [
        "هزینهٔ اشتراک هوش مصنوعی    /    مثال فرضی",
        "۱۲ هزار درخواست یکسان، ۹۰۰ دلار اختلاف",
        "اگر اعتبار تا پایان ماه بعد قابل استفاده باشد، زمان مصرف روی هزینهٔ سالانه اثر می‌گذارد.",
        "۵۰۰ درخواست", "۱٬۵۰۰ درخواست", "بدون اشتراک، هزینه در هر ردیف ۲٬۴۰۰ دلار است.",
        "الگوی مصرف", "از ماه ۱ تا ۱۲", "اول اعتبار قبلی", "اول اعتبار تازه",
        "یک ماه در میان", "شروع کم‌مصرف", "شروع پرمصرف", "دو ماه از هر نوع",
        "فروشنده کدام اعتبار را زودتر خرج می‌کند؟",
        "در ردیف آخر، مصرف اعتبار تازه پیش از اعتبار قبلی، هزینهٔ سالانه را ۴۵۰ دلار بالا می‌برد.",
        "ماهانه ۱۵۰ دلار برای ۱٬۰۰۰ درخواست و ۰٫۳۰ دلار برای هر درخواست اضافه. بدون اشتراک، هر درخواست ۰٫۲۰ دلار.",
        "هزینهٔ سالانه به دلار، بدون اعتبار اولیه یا بازپرداخت. چهار نمونه از ۹۲۴ ترتیب ممکن.",
        "احمدرضا صمدی",
    ],
    "ar": [
        "تكلفة اشتراك الذكاء الاصطناعي    /    مثال افتراضي",
        "فرق ٩٠٠ دولار لتلبية ١٢ ألف طلب",
        "عندما يبقى الرصيد صالحًا حتى نهاية الشهر التالي، تتغير الفاتورة السنوية حسب توقيت الاستخدام.",
        "٥٠٠ طلب", "١٬٥٠٠ طلب", "دون اشتراك تبلغ التكلفة ٢٬٤٠٠ دولار في كل صف.",
        "نمط الاستخدام", "من الشهر ١ إلى ١٢", "الرصيد السابق أولًا", "الرصيد الجديد أولًا",
        "بالتناوب", "بداية هادئة", "بداية مزدحمة", "شهران من كل نوع",
        "أي رصيد يخصمه المورّد أولًا؟",
        "في الصف الأخير، يضيف استهلاك الرصيد الجديد أولًا ٤٥٠ دولارًا إلى الفاتورة السنوية.",
        "١٥٠ دولارًا شهريًا مقابل ١٬٠٠٠ طلب ثم ٠٫٣٠ دولار لكل طلب إضافي. دون اشتراك يكلف الطلب ٠٫٢٠ دولار.",
        "التكلفة السنوية بالدولار دون رصيد أولي أو استرداد. أربعة أمثلة من أصل ٩٢٤ ترتيبًا ممكنًا.",
        "أحمدرضا صمدي",
    ],
}


def chart(lang, rows):
    rtl = lang != "en"
    d = COPY[lang]
    width = 1280
    ink, sea, mint = "#103B41", "#075D58", "#BAF4DE"
    color = {"L": "#577FA8", "H": "#08776B"}
    digits = {"en": "0123456789,", "ar": "٠١٢٣٤٥٦٧٨٩٬", "fa": "۰۱۲۳۴۵۶۷۸۹٬"}[lang]
    local = str.maketrans("0123456789,", digits)
    summary = " ".join(
        f"{d[10+i]} ({d[8]} / {d[9]}): "
        + " / ".join(rows[k][p + "_first_usd"].split(".")[0].translate(local)
                     for p in ["expiring", "fresh"]) for i, k in enumerate(KEYS))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="920" '
           f'viewBox="0 0 {width} 920" xml:lang="{lang}" role="img" aria-labelledby="title desc">',
           f'<title id="title">{escape(d[1])}</title>',
           f'<desc id="desc">{escape(" ".join([d[2], d[5], summary, d[15], d[16], d[17], d[18]]))}</desc>']

    def box(x, y, w, h, fill, r=0):
        pos = width - x - w if rtl else x
        out.append(f'<rect x="{pos}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')

    def label(x, y, value, size, weight=400, fill=ink, center=False, latin=False):
        x = width - x if rtl else x
        direction = "rtl" if rtl and not latin else "ltr"
        anchor = "middle" if center else "start"
        if latin:
            anchor = "start" if rtl else "end"
        out.append(f'<text x="{x}" y="{y}" font-family="Tahoma, Arial, sans-serif" '
                   f'font-size="{size}" font-weight="{weight}" direction="{direction}" '
                   f'text-anchor="{anchor}" fill="{fill}">{escape(value)}</text>')

    box(0, 0, width, 920, "#F6FAF9")
    box(0, 0, width, 210, ink)
    label(52, 48, d[0], 22, 700, mint)
    label(1228, 48, "a-samadi.com", 23, 700, mint, latin=True)
    label(50, 119, d[1], 52, 700, "#FFFFFF")
    label(52, 171, d[2], 27, 400, "#F4FFFD")
    box(52, 253, 24, 12, color["L"], 3)
    box(308, 229, 24, 36, color["H"], 3)
    label(90, 264, d[3], 24, 700)
    label(346, 264, d[4], 24, 700)
    label(618, 264, d[5], 24, 400)
    for i, x in enumerate([52, 512, 895, 1120]):
        label(x, 325, d[6+i], 23, 700, sea, i > 0)
    for i, order in enumerate(KEYS):
        row = rows[order]
        y = 344 + i * 78
        box(32, y, 1216, 74, "#FFFFFF" if i % 2 == 0 else "#E6F2F1", 8)
        label(52, y+47, d[10+i], 26, 700)
        for month, kind in enumerate(order):
            h = 45 if kind == "H" else 15
            box(300 + month * 36, y+59-h, 27, h, color[kind], 3)
        for key, x in [("expiring", 895), ("fresh", 1120)]:
            cost = int(row[key + "_first_usd"].split(".")[0])
            price = f"{cost:,}".translate(local)
            label(x, y+49, price if rtl else "$"+price, 34, 700, ink, True)
    box(32, 675, 1216, 114, mint, 12)
    label(54, 718, d[14], 29, 700)
    label(54, 762, d[15], 26)
    label(52, 834, d[16], 22)
    label(52, 874, d[17], 21)
    label(1228, 876, COPY["en"][18], 23, 700, sea, latin=True)
    return "\n".join(out + ["</svg>", ""])


def figures():
    with (ROOT / "orders.csv").open(encoding="utf-8", newline="") as stream:
        rows = {r["order"]: r for r in csv.DictReader(stream)}
    if len(rows) != 924:
        raise ValueError("Check orders.csv with reproduce.py first")
    return {f"api-rollover-{lang}.svg": chart(lang, rows) for lang in COPY}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    options = parser.parse_args()
    for name, result in figures().items():
        if options.write:
            (ROOT / name).write_bytes(result.encode("utf-8"))
        elif (ROOT / name).read_text(encoding="utf-8") != result:
            raise SystemExit(f"Mismatch in {name}")
    print("Three figures match the source data.")
