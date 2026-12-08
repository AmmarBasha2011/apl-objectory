"""مولّد تلقائياً — مكتبة objectory لـ APL.

مكتبة objectory للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية objectory، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OBJECTORY_FUNCS = {
    "وبجيكتوري_ريجيستري_ريجيستري": "objectory.registry.Registry",
    "وبجيكتوري_ريجيستري_ريجيستري_امسح": "objectory.registry.Registry.clear",
    "وبجيكتوري_ريجيستري_ريجيستري_امسح_فيلتيرس": "objectory.registry.Registry.clear_filters",
    "وبجيكتوري_ريجيستري_ريجيستري_ريجيستير": "objectory.registry.Registry.register",
    "وبجيكتوري_ريجيستري_ريجيستري_ريجيستير_تشيلد_كلاسيس": "objectory.registry.Registry.register_child_classes",
    "وبجيكتوري_ريجيستري_ريجيستري_ريجيستير_وبجيكت": "objectory.registry.Registry.register_object",
    "وبجيكتوري_ريجيستري_ريجيستري_ريجيستيريد_ناميس": "objectory.registry.Registry.registered_names",
    "وبجيكتوري_ريجيستري_ريجيستري_ضبط_كلاس_صفّي": "objectory.registry.Registry.set_class_filter",
    "وبجيكتوري_ريجيستري_ريجيستري_فاكتوري": "objectory.registry.Registry.factory",
    "وبجيكتوري_ريجيستري_ريجيستري_ونريجيستير": "objectory.registry.Registry.unregister",
    "وبجيكتوري_مجرد_فاكتوري_ريجيستير": "objectory.abstract_factory.register",
    "وبجيكتوري_مجرد_فاكتوري_ريجيستير_تشيلد_كلاسيس": "objectory.abstract_factory.register_child_classes",
    "وبجيكتوري_مجرد_فاكتوري_مجرد_فاكتوري": "objectory.abstract_factory.AbstractFactory",
    "وبجيكتوري_مجرد_فاكتوري_مجرد_فاكتوري_ريجيستير_وبجيكت": "objectory.abstract_factory.AbstractFactory.register_object",
    "وبجيكتوري_مجرد_فاكتوري_مجرد_فاكتوري_فاكتوري": "objectory.abstract_factory.AbstractFactory.factory",
    "وبجيكتوري_مجرد_فاكتوري_مجرد_فاكتوري_ونريجيستير": "objectory.abstract_factory.AbstractFactory.unregister",
    "وبجيكتوري_مجرد_فاكتوري_هل_مجرد_فاكتوري": "objectory.abstract_factory.is_abstract_factory",
    "وبجيكتوري_وتيلس_إعداد_هل_وبجيكت_إعداد": "objectory.utils.config.is_object_config",
    "وبجيكتوري_وتيلس_اسم_ريسولوتيون_جد_مطابقات": "objectory.utils.name_resolution.find_matches",
    "وبجيكتوري_وتيلس_اسم_ريسولوتيون_ريسولف_اسم": "objectory.utils.name_resolution.resolve_name",
    "وبجيكتوري_وتيلس_وبجيكت_هيلبيرس_كل_تشيلد_كلاسيس": "objectory.utils.object_helpers.all_child_classes",
    "وبجيكتوري_وتيلس_ينتروسبيكتيون_جلب_فولي_كواليفيد_اسم": "objectory.utils.introspection.get_fully_qualified_name",
    "وبجيكتوري_وتيلس_ينتروسبيكتيون_هل_لامبدا_فونكتيون": "objectory.utils.introspection.is_lambda_function",
    "وبجيكتوري_وتيلس_ينستانتياتيون_يمبورت_وبجيكت": "objectory.utils.instantiation.import_object",
    "وبجيكتوري_وتيلس_ينستانتياتيون_ينستانتيات_وبجيكت": "objectory.utils.instantiation.instantiate_object",
    "وبجيكتوري_ونيفيرسال_فاكتوري": "objectory.universal.factory",
    "وبجيكتوري_يرورس_فاكتوري_خطأ": "objectory.errors.FactoryError",
    "وبجيكتوري_يرورس_مجرد_فاكتوري_نوع_خطأ": "objectory.errors.AbstractFactoryTypeError",
    "وبجيكتوري_يرورس_مجرد_كلاس_فاكتوري_خطأ": "objectory.errors.AbstractClassFactoryError",
    "وبجيكتوري_يرورس_ونريجيستيريد_وبجيكت_فاكتوري_خطأ": "objectory.errors.UnregisteredObjectFactoryError",
    "وبجيكتوري_يرورس_ينفاليد_اتريبوت_ريجيستري_خطأ": "objectory.errors.InvalidAttributeRegistryError",
    "وبجيكتوري_يرورس_ينفاليد_اسم_فاكتوري_خطأ": "objectory.errors.InvalidNameFactoryError",
    "وبجيكتوري_يرورس_ينكوريكت_وبجيكت_فاكتوري_خطأ": "objectory.errors.IncorrectObjectFactoryError",
}

OBJECTORY_CONSTS = {
    "وبجيكتوري_كونستانتس_وبجيكت_INIT": "objectory.constants.OBJECT_INIT",
    "وبجيكتوري_كونستانتس_وبجيكت_تارجيت": "objectory.constants.OBJECT_TARGET",
    "وبجيكتوري_مجرد_فاكتوري_TYPE_تشيكينج": "objectory.abstract_factory.TYPE_CHECKING",
    "وبجيكتوري_وبجيكت_INIT": "objectory.OBJECT_INIT",
    "وبجيكتوري_وبجيكت_تارجيت": "objectory.OBJECT_TARGET",
    "وبجيكتوري_وتيلس_إعداد_وبجيكت_تارجيت": "objectory.utils.config.OBJECT_TARGET",
    "وبجيكتوري_وتيلس_ينستانتياتيون_TYPE_تشيكينج": "objectory.utils.instantiation.TYPE_CHECKING",
}

IMPORT_MODULES = ['objectory', 'objectory.abstract_factory', 'objectory.constants', 'objectory.errors', 'objectory.registry', 'objectory.universal', 'objectory.utils.config', 'objectory.utils.instantiation', 'objectory.utils.introspection', 'objectory.utils.name_resolution', 'objectory.utils.object_helpers']
IMPORT_CHECK = r"(?<![\w.])(?:objectory)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OBJECTORY_HELP = [
    "# objectory - مكتبة objectory للغة APL",
]

_OBJECTORY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _objectory_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OBJECTORY_CONSTS:
        return OBJECTORY_CONSTS[word]
    if word in OBJECTORY_FUNCS:
        return OBJECTORY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OBJECTORY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OBJECTORY_TOKEN.sub(_objectory_replace, text)
