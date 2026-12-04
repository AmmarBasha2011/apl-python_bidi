"""مولّد تلقائياً — مكتبة python_bidi لـ APL.

مكتبة bidi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bidi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_BIDI_FUNCS = {
    "بيدي_الجوريثم_ابلي_ميرورينج": "bidi.algorithm.apply_mirroring",
    "بيدي_الجوريثم_اعكس_كونتيجواوس_تسلسل": "bidi.algorithm.reverse_contiguous_sequence",
    "بيدي_الجوريثم_جلب_أساس_ليفيل": "bidi.algorithm.get_base_level",
    "بيدي_الجوريثم_جلب_ديسبلي": "bidi.algorithm.get_display",
    "بيدي_الجوريثم_جلب_يمبتي_ستوراج": "bidi.algorithm.get_empty_storage",
    "بيدي_الجوريثم_جلب_يمبيدينج_ليفيلس": "bidi.algorithm.get_embedding_levels",
    "بيدي_الجوريثم_ديبوج_ستوراج": "bidi.algorithm.debug_storage",
    "بيدي_الجوريثم_ريسولف_ضعيف_أنواع": "bidi.algorithm.resolve_weak_types",
    "بيدي_الجوريثم_ريسولف_نيوترال_أنواع": "bidi.algorithm.resolve_neutral_types",
    "بيدي_الجوريثم_ريسولف_يمبليسيت_ليفيلس": "bidi.algorithm.resolve_implicit_levels",
    "بيدي_الجوريثم_ريوردير_ريسولفيد_ليفيلس": "bidi.algorithm.reorder_resolved_levels",
    "بيدي_الجوريثم_كالك_ليفيل_رونس": "bidi.algorithm.calc_level_runs",
    "بيدي_الجوريثم_يكسبليسيت_يمبيد_اند_وفيريديس": "bidi.algorithm.explicit_embed_and_overrides",
    "بيدي_بيدي_جلب_أساس_ليفيل_ينير": "bidi.bidi.get_base_level_inner",
    "بيدي_بيدي_جلب_ديسبلي_ينير": "bidi.bidi.get_display_inner",
    "بيدي_غلاف_جلب_أساس_ليفيل": "bidi.wrapper.get_base_level",
    "بيدي_غلاف_جلب_ديسبلي": "bidi.wrapper.get_display",
    "بيدي_مين": "bidi.main",
}

PYTHON_BIDI_CONSTS = {
    "بيدي_الجوريثم_يكسبليسيت_LEVEL_LIMIT": "bidi.algorithm.EXPLICIT_LEVEL_LIMIT",
    "بيدي_فيرسيون": "bidi.VERSION",
}

IMPORT_MODULES = ['bidi', 'bidi.algorithm', 'bidi.bidi', 'bidi.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:bidi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_BIDI_HELP = [
    "# python_bidi - مكتبة bidi للغة APL",
]

_PYTHON_BIDI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_bidi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_BIDI_CONSTS:
        return PYTHON_BIDI_CONSTS[word]
    if word in PYTHON_BIDI_FUNCS:
        return PYTHON_BIDI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_BIDI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_BIDI_TOKEN.sub(_python_bidi_replace, text)
