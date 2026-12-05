"""مولّد تلقائياً — مكتبة blingfire لـ APL.

مكتبة blingfire للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية blingfire، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLINGFIRE_FUNCS = {
    "بلينجفير_تشانج_سيتينجس_دومي_بريفيكس": "blingfire.change_settings_dummy_prefix",
    "بلينجفير_جلب_بلينجفيريتوك_فيرسيون": "blingfire.get_blingfiretok_version",
    "بلينجفير_حمّل_موديل": "blingfire.load_model",
    "بلينجفير_فري_موديل": "blingfire.free_model",
    "بلينجفير_كلمة_هيفيناتيون_ويث_موديل": "blingfire.word_hyphenation_with_model",
    "بلينجفير_نص_إلى_توكين_ويث_وفسيتس": "blingfire.text_to_token_with_offsets",
    "بلينجفير_نص_إلى_سينتينسيس": "blingfire.text_to_sentences",
    "بلينجفير_نص_إلى_سينتينسيس_اند_وفسيتس": "blingfire.text_to_sentences_and_offsets",
    "بلينجفير_نص_إلى_سينتينسيس_ويث_موديل": "blingfire.text_to_sentences_with_model",
    "بلينجفير_نص_إلى_كلمات": "blingfire.text_to_words",
    "بلينجفير_نص_إلى_كلمات_ويث_موديل": "blingfire.text_to_words_with_model",
    "بلينجفير_نص_إلى_كلمات_ويث_وفسيتس": "blingfire.text_to_words_with_offsets",
    "بلينجفير_نص_إلى_هاشيس": "blingfire.text_to_hashes",
    "بلينجفير_نص_إلى_يدس": "blingfire.text_to_ids",
    "بلينجفير_نورماليز_سباسيس": "blingfire.normalize_spaces",
    "بلينجفير_وتف_8_نص_إلى_يدس_ويث_وفسيتس": "blingfire.utf8text_to_ids_with_offsets",
    "بلينجفير_يدس_إلى_نص": "blingfire.ids_to_text",
}

BLINGFIRE_CONSTS = {
    "بلينجفير_RTLD_LOCAL": "blingfire.RTLD_LOCAL",
    "بلينجفير_RTLD_جلوبال": "blingfire.RTLD_GLOBAL",
    "بلينجفير_افتراضي_MODE": "blingfire.DEFAULT_MODE",
}

IMPORT_MODULES = ['blingfire']
IMPORT_CHECK = r"(?<![\w.])(?:blingfire)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLINGFIRE_HELP = [
    "# blingfire - مكتبة blingfire للغة APL",
]

_BLINGFIRE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _blingfire_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLINGFIRE_CONSTS:
        return BLINGFIRE_CONSTS[word]
    if word in BLINGFIRE_FUNCS:
        return BLINGFIRE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLINGFIRE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLINGFIRE_TOKEN.sub(_blingfire_replace, text)
