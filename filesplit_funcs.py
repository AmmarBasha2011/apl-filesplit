"""مولّد تلقائياً — مكتبة filesplit لـ APL.

مكتبة filesplit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية filesplit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FILESPLIT_FUNCS = {
    "فيليسبليت_قسّم_قسّم": "filesplit.split.Split",
    "فيليسبليت_قسّم_قسّم_بيسيز": "filesplit.split.Split.bysize",
    "فيليسبليت_قسّم_قسّم_بيلينيكاونت": "filesplit.split.Split.bylinecount",
    "فيليسبليت_كومون_خطأ_ديريكتوري_نوت_يمبتي_خطأ": "filesplit.common.error.DirectoryNotEmptyError",
    "فيليسبليت_كومون_خطأ_زيرو_فيل_اوت_من_مدى": "filesplit.common.error.ZeroFillOutOfRange",
    "فيليسبليت_ميرج_ميرج": "filesplit.merge.Merge",
    "فيليسبليت_ميرج_ميرج_ميرج": "filesplit.merge.Merge.merge",
}

FILESPLIT_CONSTS = {
    "فيليسبليت_كومون_كونستانت_MAX_ZERO_FILL": "filesplit.common.constant.MAX_ZERO_FILL",
    "فيليسبليت_كومون_كونستانت_MIN_ZERO_FILL": "filesplit.common.constant.MIN_ZERO_FILL",
    "فيليسبليت_كومون_كونستانت_SPLIT_ديليميتير": "filesplit.common.constant.SPLIT_DELIMITER",
    "فيليسبليت_كومون_كونستانت_ZERO_FILL": "filesplit.common.constant.ZERO_FILL",
    "فيليسبليت_كومون_كونستانت_افتراضي_CHUNK_SIZE": "filesplit.common.constant.DEFAULT_CHUNK_SIZE",
    "فيليسبليت_كومون_كونستانت_مانيفيست_FILE_NAME": "filesplit.common.constant.MANIFEST_FILE_NAME",
}

IMPORT_MODULES = ['filesplit', 'filesplit.common.constant', 'filesplit.common.error', 'filesplit.merge', 'filesplit.split']
IMPORT_CHECK = r"(?<![\w.])(?:filesplit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FILESPLIT_HELP = [
    "# filesplit - مكتبة filesplit للغة APL",
]

_FILESPLIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _filesplit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FILESPLIT_CONSTS:
        return FILESPLIT_CONSTS[word]
    if word in FILESPLIT_FUNCS:
        return FILESPLIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FILESPLIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FILESPLIT_TOKEN.sub(_filesplit_replace, text)
