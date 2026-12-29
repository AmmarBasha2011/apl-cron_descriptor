Last updated: 2026-12-04

# مكتبة cron_descriptor للغة APL

مكتبة cron_descriptor للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cron_descriptor`.

## التثبيت

```
عمار مكتبة تحميل cron_descriptor
```

أو من داخل مشروعك:

```apl
استورد cron_descriptor
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cron_descriptor`، فلازم تكون متسطبة:

```
pip install cron_descriptor
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 30، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كرون_ديسكريبتور_استثناء_فورمات_استثناء` | `cron_descriptor.Exception.FormatException` | دالة |
| `كرون_ديسكريبتور_استثناء_فورمات_خطأ` | `cron_descriptor.Exception.FormatError` | دالة |
| `كرون_ديسكريبتور_استثناء_ميسينج_فيلد_استثناء` | `cron_descriptor.Exception.MissingFieldException` | دالة |
| `كرون_ديسكريبتور_استثناء_ميسينج_فيلد_خطأ` | `cron_descriptor.Exception.MissingFieldError` | دالة |
| `كرون_ديسكريبتور_استثناء_ورونج_ارجومينت_استثناء` | `cron_descriptor.Exception.WrongArgumentException` | دالة |
| `كرون_ديسكريبتور_استثناء_ورونج_ارجومينت_خطأ` | `cron_descriptor.Exception.WrongArgumentError` | دالة |
| `كرون_ديسكريبتور_جلب_نص_جلب_نص` | `cron_descriptor.GetText.GetText` | دالة |
| `كرون_ديسكريبتور_جلب_نص_جلب_نص_بارس_لغة` | `cron_descriptor.GetText.GetText.parse_locale` | دالة |
| `كرون_ديسكريبتور_جلب_نص_جلب_نص_حمّل_لغة` | `cron_descriptor.GetText.GetText.load_locale` | دالة |
| `كرون_ديسكريبتور_جلب_نص_جلب_نص_شهر_اسم` | `cron_descriptor.GetText.GetText.month_name` | دالة |
| `كرون_ديسكريبتور_جلب_نص_جلب_نص_ويكدي_اسم` | `cron_descriptor.GetText.GetText.weekday_name` | دالة |
| `كرون_ديسكريبتور_جلب_نص_جلب_نص_يوم_اسم` | `cron_descriptor.GetText.GetText.day_name` | دالة |
| `كرون_ديسكريبتور_جلب_نص_فال_باك_نول` | `cron_descriptor.GetText.FallBackNull` | دالة |
| `كرون_ديسكريبتور_جلب_نص_فال_باك_نول_جيتيكست` | `cron_descriptor.GetText.FallBackNull.gettext` | دالة |
| `كرون_ديسكريبتور_نص_بويلدير_نص_بويلدير` | `cron_descriptor.StringBuilder.StringBuilder` | دالة |
| `كرون_ديسكريبتور_نص_بويلدير_نص_بويلدير_ألحق` | `cron_descriptor.StringBuilder.StringBuilder.append` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_بارسير_يكسبريسيون_بارسير` | `cron_descriptor.ExpressionParser.ExpressionParser` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_بارسير_يكسبريسيون_بارسير_بارس` | `cron_descriptor.ExpressionParser.ExpressionParser.parse` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_بارسير_يكسبريسيون_بارسير_نورماليز_يكسبريسيون` | `cron_descriptor.ExpressionParser.ExpressionParser.normalize_expression` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_ديسكريبتور_جلب_ديسكريبتيون` | `cron_descriptor.ExpressionDescriptor.get_description` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور` | `cron_descriptor.ExpressionValidator.ExpressionValidator` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_تشيك_مدى` | `cron_descriptor.ExpressionValidator.ExpressionValidator.check_range` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_ثانية_دقيقة` | `cron_descriptor.ExpressionValidator.ExpressionValidator.second_minute` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_ديوفمونث` | `cron_descriptor.ExpressionValidator.ExpressionValidator.dayofmonth` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_ديوفويك` | `cron_descriptor.ExpressionValidator.ExpressionValidator.dayofweek` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_ساعة` | `cron_descriptor.ExpressionValidator.ExpressionValidator.hour` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_سنة` | `cron_descriptor.ExpressionValidator.ExpressionValidator.year` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_شهر` | `cron_descriptor.ExpressionValidator.ExpressionValidator.month` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_فاليدات` | `cron_descriptor.ExpressionValidator.ExpressionValidator.validate` | دالة |
| `كرون_ديسكريبتور_يكسبريسيون_فاليداتور_يكسبريسيون_فاليداتور_كومبار_مدى` | `cron_descriptor.ExpressionValidator.ExpressionValidator.compare_range` | دالة |
