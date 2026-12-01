"""مولّد تلقائياً — مكتبة markupsafe لـ APL.

نصوص HTML الآمنة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية markupsafe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MARKUPSAFE_FUNCS = {
    "ماركاب_سيف_سوفت_نص": "markupsafe.soft_str",
    "ماركاب_سيف_ماركوب": "markupsafe.Markup",
    "ماركاب_سيف_ماركوب_اربط": "markupsafe.Markup.join",
    "ماركاب_سيف_ماركوب_ترانسلات": "markupsafe.Markup.translate",
    "ماركاب_سيف_ماركوب_تيتل": "markupsafe.Markup.title",
    "ماركاب_سيف_ماركوب_ربارتيتيون": "markupsafe.Markup.rpartition",
    "ماركاب_سيف_ماركوب_رجوست": "markupsafe.Markup.rjust",
    "ماركاب_سيف_ماركوب_رسبليت": "markupsafe.Markup.rsplit",
    "ماركاب_سيف_ماركوب_رستريب": "markupsafe.Markup.rstrip",
    "ماركاب_سيف_ماركوب_ريبلاك": "markupsafe.Markup.replace",
    "ماركاب_سيف_ماركوب_ريموفيبريفيكس": "markupsafe.Markup.removeprefix",
    "ماركاب_سيف_ماركوب_ريموفيسوفيكس": "markupsafe.Markup.removesuffix",
    "ماركاب_سيف_ماركوب_زفيل": "markupsafe.Markup.zfill",
    "ماركاب_سيف_ماركوب_سبليتلينيس": "markupsafe.Markup.splitlines",
    "ماركاب_سيف_ماركوب_ستريب": "markupsafe.Markup.strip",
    "ماركاب_سيف_ماركوب_ستريبتاجس": "markupsafe.Markup.striptags",
    "ماركاب_سيف_ماركوب_سوابكاس": "markupsafe.Markup.swapcase",
    "ماركاب_سيف_ماركوب_سينتير": "markupsafe.Markup.center",
    "ماركاب_سيف_ماركوب_فورمات": "markupsafe.Markup.format",
    "ماركاب_سيف_ماركوب_فورمات_طبّق": "markupsafe.Markup.format_map",
    "ماركاب_سيف_ماركوب_قسّم": "markupsafe.Markup.partition",
    "ماركاب_سيف_ماركوب_قسّم_2": "markupsafe.Markup.split",
    "ماركاب_سيف_ماركوب_كابيتاليز": "markupsafe.Markup.capitalize",
    "ماركاب_سيف_ماركوب_كاسيفولد": "markupsafe.Markup.casefold",
    "ماركاب_سيف_ماركوب_لجوست": "markupsafe.Markup.ljust",
    "ماركاب_سيف_ماركوب_لستريب": "markupsafe.Markup.lstrip",
    "ماركاب_سيف_ماركوب_لوير": "markupsafe.Markup.lower",
    "ماركاب_سيف_ماركوب_وبير": "markupsafe.Markup.upper",
    "ماركاب_سيف_ماركوب_ونيسكاب": "markupsafe.Markup.unescape",
    "ماركاب_سيف_ماركوب_يسكاب": "markupsafe.Markup.escape",
    "ماركاب_سيف_ماركوب_يكسباندتابس": "markupsafe.Markup.expandtabs",
    "ماركاب_سيف_يسكاب": "markupsafe.escape",
    "ماركاب_سيف_يسكاب_سيلينت": "markupsafe.escape_silent",
    "ماركاب_سيف_يسكاب_فورماتير": "markupsafe.EscapeFormatter",
    "ماركاب_سيف_يسكاب_فورماتير_فورمات_فيلد": "markupsafe.EscapeFormatter.format_field",
}

MARKUPSAFE_CONSTS = {
}

IMPORT_MODULES = ['markupsafe']
IMPORT_CHECK = r"(?<![\w.])(?:markupsafe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MARKUPSAFE_HELP = [
    "# markupsafe - نصوص HTML الآمنة",
]

_MARKUPSAFE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _markupsafe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MARKUPSAFE_CONSTS:
        return MARKUPSAFE_CONSTS[word]
    if word in MARKUPSAFE_FUNCS:
        return MARKUPSAFE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MARKUPSAFE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MARKUPSAFE_TOKEN.sub(_markupsafe_replace, text)
