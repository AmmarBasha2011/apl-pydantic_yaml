"""مولّد تلقائياً — مكتبة pydantic_yaml لـ APL.

مكتبة pydantic_yaml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_yaml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_YAML_FUNCS = {
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_A": "pydantic_yaml.examples.v2.base_models.A",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_B": "pydantic_yaml.examples.v2.base_models.B",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_ريكورسيف": "pydantic_yaml.examples.v2.base_models.Recursive",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_سيكريت_تست_موديل": "pydantic_yaml.examples.v2.base_models.SecretTstModel",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_سيكريت_تست_موديل_دومبابل": "pydantic_yaml.examples.v2.base_models.SecretTstModelDumpable",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_كوستوم_روت_قائمة_نص": "pydantic_yaml.examples.v2.base_models.CustomRootListStr",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_كوستوم_روت_قائمة_نص_موديل_موديفي_جسون_ستشيما": "pydantic_yaml.examples.v2.base_models.CustomRootListStr.model_modify_json_schema",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_كوستوم_روت_قائمة_وبج": "pydantic_yaml.examples.v2.base_models.CustomRootListObj",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_كوستوم_روت_قائمة_وبج_موديل_موديفي_جسون_ستشيما": "pydantic_yaml.examples.v2.base_models.CustomRootListObj.model_modify_json_schema",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_كومينتيد_موديل": "pydantic_yaml.examples.v2.base_models.CommentedModel",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_وسيس_ريفس": "pydantic_yaml.examples.v2.base_models.UsesRefs",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_يمبتي": "pydantic_yaml.examples.v2.base_models.Empty",
    "بيدانتيك_يامل_يكسامبليس_ف_2_أساس_موديلس_يملك_ينومس": "pydantic_yaml.examples.v2.base_models.HasEnums",
    "بيدانتيك_يامل_يكسامبليس_كومون_مي_صحيح_ينوم": "pydantic_yaml.examples.common.MyIntEnum",
    "بيدانتيك_يامل_يكسامبليس_كومون_مي_نص_ينوم": "pydantic_yaml.examples.common.MyStrEnum",
}

PYDANTIC_YAML_CONSTS = {
    "بيدانتيك_يامل_بيدانتيك_فيرسيون": "pydantic_yaml.PYDANTIC_VERSION",
    "بيدانتيك_يامل_دومبير_بيدانتيك_فيرسيون": "pydantic_yaml.dumper.PYDANTIC_VERSION",
    "بيدانتيك_يامل_لودير_بيدانتيك_فيرسيون": "pydantic_yaml.loader.PYDANTIC_VERSION",
}

IMPORT_MODULES = ['pydantic_yaml', 'pydantic_yaml.dumper', 'pydantic_yaml.examples.common', 'pydantic_yaml.examples.v2.base_models', 'pydantic_yaml.loader']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_yaml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_YAML_HELP = [
    "# pydantic_yaml - مكتبة pydantic_yaml للغة APL",
]

_PYDANTIC_YAML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_yaml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_YAML_CONSTS:
        return PYDANTIC_YAML_CONSTS[word]
    if word in PYDANTIC_YAML_FUNCS:
        return PYDANTIC_YAML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_YAML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_YAML_TOKEN.sub(_pydantic_yaml_replace, text)
