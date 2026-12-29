Last updated: 2026-12-04

# مكتبة python_bidi للغة APL

مكتبة bidi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bidi`.

## التثبيت

```
عمار مكتبة تحميل python_bidi
```

أو من داخل مشروعك:

```apl
استورد bidi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bidi`، فلازم تكون متسطبة:

```
pip install python-bidi
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 18، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدي_الجوريثم_ابلي_ميرورينج` | `bidi.algorithm.apply_mirroring` | دالة |
| `بيدي_الجوريثم_اعكس_كونتيجواوس_تسلسل` | `bidi.algorithm.reverse_contiguous_sequence` | دالة |
| `بيدي_الجوريثم_جلب_أساس_ليفيل` | `bidi.algorithm.get_base_level` | دالة |
| `بيدي_الجوريثم_جلب_ديسبلي` | `bidi.algorithm.get_display` | دالة |
| `بيدي_الجوريثم_جلب_يمبتي_ستوراج` | `bidi.algorithm.get_empty_storage` | دالة |
| `بيدي_الجوريثم_جلب_يمبيدينج_ليفيلس` | `bidi.algorithm.get_embedding_levels` | دالة |
| `بيدي_الجوريثم_ديبوج_ستوراج` | `bidi.algorithm.debug_storage` | دالة |
| `بيدي_الجوريثم_ريسولف_ضعيف_أنواع` | `bidi.algorithm.resolve_weak_types` | دالة |
| `بيدي_الجوريثم_ريسولف_نيوترال_أنواع` | `bidi.algorithm.resolve_neutral_types` | دالة |
| `بيدي_الجوريثم_ريسولف_يمبليسيت_ليفيلس` | `bidi.algorithm.resolve_implicit_levels` | دالة |
| `بيدي_الجوريثم_ريوردير_ريسولفيد_ليفيلس` | `bidi.algorithm.reorder_resolved_levels` | دالة |
| `بيدي_الجوريثم_كالك_ليفيل_رونس` | `bidi.algorithm.calc_level_runs` | دالة |
| `بيدي_الجوريثم_يكسبليسيت_يمبيد_اند_وفيريديس` | `bidi.algorithm.explicit_embed_and_overrides` | دالة |
| `بيدي_بيدي_جلب_أساس_ليفيل_ينير` | `bidi.bidi.get_base_level_inner` | دالة |
| `بيدي_بيدي_جلب_ديسبلي_ينير` | `bidi.bidi.get_display_inner` | دالة |
| `بيدي_غلاف_جلب_أساس_ليفيل` | `bidi.wrapper.get_base_level` | دالة |
| `بيدي_غلاف_جلب_ديسبلي` | `bidi.wrapper.get_display` | دالة |
| `بيدي_مين` | `bidi.main` | دالة |
| `بيدي_الجوريثم_يكسبليسيت_LEVEL_LIMIT` | `bidi.algorithm.EXPLICIT_LEVEL_LIMIT` | ثابت |
| `بيدي_فيرسيون` | `bidi.VERSION` | ثابت |
