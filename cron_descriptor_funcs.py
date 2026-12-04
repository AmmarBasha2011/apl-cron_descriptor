"""مولّد تلقائياً — مكتبة cron_descriptor لـ APL.

مكتبة cron_descriptor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cron_descriptor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRON_DESCRIPTOR_FUNCS = {
    "كرون_ديسكريبتور_استثناء_فورمات_استثناء": "cron_descriptor.Exception.FormatException",
    "كرون_ديسكريبتور_استثناء_فورمات_خطأ": "cron_descriptor.Exception.FormatError",
    "كرون_ديسكريبتور_استثناء_ميسينج_فيلد_استثناء": "cron_descriptor.Exception.MissingFieldException",
    "كرون_ديسكريبتور_استثناء_ميسينج_فيلد_خطأ": "cron_descriptor.Exception.MissingFieldError",
    "كرون_ديسكريبتور_استثناء_ورونج_ارجومينت_استثناء": "cron_descriptor.Exception.WrongArgumentException",
    "كرون_ديسكريبتور_استثناء_ورونج_ارجومينت_خطأ": "cron_descriptor.Exception.WrongArgumentError",
    "كرون_ديسكريبتور_جلب_نص_جلب_نص": "cron_descriptor.GetText.GetText",
    "كرون_ديسكريبتور_جلب_نص_جلب_نص_بارس_لغة": "cron_descriptor.GetText.GetText.parse_locale",
    "كرون_ديسكريبتور_جلب_نص_جلب_نص_حمّل_لغة": "cron_descriptor.GetText.GetText.load_locale",
    "كرون_ديسكريبتور_جلب_نص_جلب_نص_شهر_اسم": "cron_descriptor.GetText.GetText.month_name",
    "كرون_ديسكريبتور_جلب_نص_جلب_نص_ويكدي_اسم": "cron_descriptor.GetText.GetText.weekday_name",
    "كرون_ديسكريبتور_جلب_نص_جلب_نص_يوم_اسم": "cron_descriptor.GetText.GetText.day_name",
    "كرون_ديسكريبتور_جلب_نص_فال_باك_نول": "cron_descriptor.GetText.FallBackNull",
    "كرون_ديسكريبتور_جلب_نص_فال_باك_نول_جيتيكست": "cron_descriptor.GetText.FallBackNull.gettext",
    "كرون_ديسكريبتور_نص_بويلدير_نص_بويلدير": "cron_descriptor.StringBuilder.StringBuilder",
    "كرون_ديسكريبتور_نص_بويلدير_نص_بويلدير_ألحق": "cron_descriptor.StringBuilder.StringBuilder.append",
    "كرون_ديسكريبتور_يكسبريسيون_بارسير_يكسبريسيون_بارسير": "cron_descriptor.ExpressionParser.ExpressionParser",
    "كرون_ديسكريبتور_يكسبريسيون_بارسير_يكسبريسيون_بارسير_بارس": "cron_descriptor.ExpressionParser.ExpressionParser.parse",
    "كرون_ديسكريبتور_يكسبريسيون_بارسير_يكسبريسيون_بارسير_نورماليز_يكسبريسيون": "cron_descriptor.ExpressionParser.ExpressionParser.normalize_expression",
    "كرون_ديسكريبتور_يكسبريسيون_ديسكريبتور_جلب_ديسكريبتيون": "cron_descriptor.ExpressionDescriptor.get_description",
    "كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور": "cron_descriptor.ExpressionValidator.ExpressionValidator",
    "كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_تشيك_مدى": "cron_descriptor.ExpressionValidator.ExpressionValidator.check_range",
    "كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_ثانية_دقيقة": "cron_descriptor.ExpressionValidator.ExpressionValidator.second_minute",
    "كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_ديوفمونث": "cron_descriptor.ExpressionValidator.ExpressionValidator.dayofmonth",
    "كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_ديوفويك": "cron_descriptor.ExpressionValidator.ExpressionValidator.dayofweek",
    "كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_ساعة": "cron_descriptor.ExpressionValidator.ExpressionValidator.hour",
    "كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_سنة": "cron_descriptor.ExpressionValidator.ExpressionValidator.year",
    "كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_شهر": "cron_descriptor.ExpressionValidator.ExpressionValidator.month",
    "كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_فاليدات": "cron_descriptor.ExpressionValidator.ExpressionValidator.validate",
    "كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_كومبار_مدى": "cron_descriptor.ExpressionValidator.ExpressionValidator.compare_range",
}

CRON_DESCRIPTOR_CONSTS = {
}

IMPORT_MODULES = ['cron_descriptor', 'cron_descriptor.CasingTypeEnum', 'cron_descriptor.DescriptionTypeEnum', 'cron_descriptor.Exception', 'cron_descriptor.ExpressionDescriptor', 'cron_descriptor.ExpressionParser', 'cron_descriptor.ExpressionValidator', 'cron_descriptor.GetText', 'cron_descriptor.Options', 'cron_descriptor.StringBuilder']
IMPORT_CHECK = r"(?<![\w.])(?:cron_descriptor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRON_DESCRIPTOR_HELP = [
    "# cron_descriptor - مكتبة cron_descriptor للغة APL",
]

_CRON_DESCRIPTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cron_descriptor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRON_DESCRIPTOR_CONSTS:
        return CRON_DESCRIPTOR_CONSTS[word]
    if word in CRON_DESCRIPTOR_FUNCS:
        return CRON_DESCRIPTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRON_DESCRIPTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRON_DESCRIPTOR_TOKEN.sub(_cron_descriptor_replace, text)
