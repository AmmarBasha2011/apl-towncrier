"""مولّد تلقائياً — مكتبة towncrier لـ APL.

مكتبة towncrier للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية towncrier، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOWNCRIER_FUNCS = {
    "تونكرير_بويلد_شاولد_احذف_فراجمينت_فيليس": "towncrier.build.should_remove_fragment_files",
    "تونكرير_كليك_افتراضي_جمّع_افتراضي_جمّع": "towncrier.click_default_group.DefaultGroup",
    "تونكرير_كليك_افتراضي_جمّع_افتراضي_جمّع_بارس_ارجس": "towncrier.click_default_group.DefaultGroup.parse_args",
    "تونكرير_كليك_افتراضي_جمّع_افتراضي_جمّع_جلب_كوماند": "towncrier.click_default_group.DefaultGroup.get_command",
    "تونكرير_كليك_افتراضي_جمّع_افتراضي_جمّع_ريسولف_كوماند": "towncrier.click_default_group.DefaultGroup.resolve_command",
    "تونكرير_كليك_افتراضي_جمّع_افتراضي_جمّع_ضبط_افتراضي_كوماند": "towncrier.click_default_group.DefaultGroup.set_default_command",
    "تونكرير_كليك_افتراضي_جمّع_افتراضي_جمّع_فورمات_كوماندس": "towncrier.click_default_group.DefaultGroup.format_commands",
    "تونكرير_كليك_افتراضي_جمّع_افتراضي_جمّع_كوماند": "towncrier.click_default_group.DefaultGroup.command",
    "تونكرير_كليك_افتراضي_جمّع_افتراضي_كوماند_فورماتير": "towncrier.click_default_group.DefaultCommandFormatter",
    "تونكرير_كليك_افتراضي_جمّع_افتراضي_كوماند_فورماتير_اكتب_دل": "towncrier.click_default_group.DefaultCommandFormatter.write_dl",
}

TOWNCRIER_CONSTS = {
    "تونكرير_إنشاء_افتراضي_كونتينت": "towncrier.create.DEFAULT_CONTENT",
    "تونكرير_بويلد_BUILD_TIME_ENV_VAR_NAME": "towncrier.build.BUILD_TIME_ENV_VAR_NAME",
    "تونكرير_بويلد_ISO_8601_DATE_فورمات": "towncrier.build.ISO_8601_DATE_FORMAT",
}

IMPORT_MODULES = ['towncrier', 'towncrier.build', 'towncrier.click_default_group', 'towncrier.create']
IMPORT_CHECK = r"(?<![\w.])(?:towncrier)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOWNCRIER_HELP = [
    "# towncrier - مكتبة towncrier للغة APL",
]

_TOWNCRIER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _towncrier_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOWNCRIER_CONSTS:
        return TOWNCRIER_CONSTS[word]
    if word in TOWNCRIER_FUNCS:
        return TOWNCRIER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOWNCRIER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOWNCRIER_TOKEN.sub(_towncrier_replace, text)
