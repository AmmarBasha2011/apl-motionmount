"""مولّد تلقائياً — مكتبة motionmount لـ APL.

مكتبة motionmount للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية motionmount، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOTIONMOUNT_FUNCS = {
    "موشن_ماونت_موتيونماونت_بريسيت": "motionmount.motionmount.Preset",
    "موشن_ماونت_موتيونماونت_ريكويست": "motionmount.motionmount.Request",
    "موشن_ماونت_موتيونماونت_ريكويست_ينكوديد": "motionmount.motionmount.Request.encoded",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت": "motionmount.motionmount.MotionMount",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_أضف_ليستينير": "motionmount.motionmount.MotionMount.add_listener",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_احذف_ليستينير": "motionmount.motionmount.MotionMount.remove_listener",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_اوثينتيكات": "motionmount.motionmount.MotionMount.authenticate",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_جلب_بريسيتس": "motionmount.motionmount.MotionMount.get_presets",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_جو_إلى_بريسيت": "motionmount.motionmount.MotionMount.go_to_preset",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_جو_إلى_بوسيتيون": "motionmount.motionmount.MotionMount.go_to_position",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_حدّث_اسم": "motionmount.motionmount.MotionMount.update_name",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_حدّث_اوثينتيكاتيون_ستاتوس": "motionmount.motionmount.MotionMount.update_authentication_status",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_حدّث_بوسيتيون": "motionmount.motionmount.MotionMount.update_position",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_حدّث_خطأ_ستاتوس": "motionmount.motionmount.MotionMount.update_error_status",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_خطأ": "motionmount.motionmount.MotionMountError",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_ديسكونيكت": "motionmount.motionmount.MotionMount.disconnect",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_ريسبونس": "motionmount.motionmount.MotionMountResponse",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_ريسبونس_خطأ": "motionmount.motionmount.MotionMountResponseError",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_سيستيم_خطأ": "motionmount.motionmount.MotionMountSystemError",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_ضبط_تورن": "motionmount.motionmount.MotionMount.set_turn",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_ضبط_يكستينسيون": "motionmount.motionmount.MotionMount.set_extension",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_قيمة_نوع": "motionmount.motionmount.MotionMountValueType",
    "موشن_ماونت_موتيونماونت_موتيون_ماونت_كونيكت": "motionmount.motionmount.MotionMount.connect",
    "موشن_ماونت_موتيونماونت_نوت_كونيكتيد_خطأ": "motionmount.motionmount.NotConnectedError",
}

MOTIONMOUNT_CONSTS = {
}

IMPORT_MODULES = ['motionmount', 'motionmount.motionmount']
IMPORT_CHECK = r"(?<![\w.])(?:motionmount)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOTIONMOUNT_HELP = [
    "# motionmount - مكتبة motionmount للغة APL",
]

_MOTIONMOUNT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _motionmount_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOTIONMOUNT_CONSTS:
        return MOTIONMOUNT_CONSTS[word]
    if word in MOTIONMOUNT_FUNCS:
        return MOTIONMOUNT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOTIONMOUNT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOTIONMOUNT_TOKEN.sub(_motionmount_replace, text)
