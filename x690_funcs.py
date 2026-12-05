"""مولّد تلقائياً — مكتبة x690 لـ APL.

مكتبة x690 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية x690، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

X690_FUNCS = {
    "كس_690_أنواع_EOC": "x690.types.EOC",
    "كس_690_أنواع_IA_5_نص": "x690.types.IA5String",
    "كس_690_أنواع_T_61_نص": "x690.types.T61String",
    "كس_690_أنواع_T_61_نص_ديكود_راو": "x690.types.T61String.decode_raw",
    "كس_690_أنواع_T_61_نص_ينكود_راو": "x690.types.T61String.encode_raw",
    "كس_690_أنواع_X_690_نوع": "x690.types.X690Type",
    "كس_690_أنواع_X_690_نوع_بريتي": "x690.types.X690Type.pretty",
    "كس_690_أنواع_X_690_نوع_بيثونيز": "x690.types.X690Type.pythonize",
    "كس_690_أنواع_X_690_نوع_تشيلد_لوكوب": "x690.types.X690Type.child_lookup",
    "كس_690_أنواع_X_690_نوع_جلب": "x690.types.X690Type.get",
    "كس_690_أنواع_X_690_نوع_ديتاتش": "x690.types.X690Type.detach",
    "كس_690_أنواع_X_690_نوع_ديكود": "x690.types.X690Type.decode",
    "كس_690_أنواع_X_690_نوع_ديكود_راو": "x690.types.X690Type.decode_raw",
    "كس_690_أنواع_X_690_نوع_فاليدات": "x690.types.X690Type.validate",
    "كس_690_أنواع_X_690_نوع_فروم_بايتات": "x690.types.X690Type.from_bytes",
    "كس_690_أنواع_X_690_نوع_كل": "x690.types.X690Type.all",
    "كس_690_أنواع_X_690_نوع_ينكود_راو": "x690.types.X690Type.encode_raw",
    "كس_690_أنواع_برينتابل_نص": "x690.types.PrintableString",
    "كس_690_أنواع_بمب_نص": "x690.types.BmpString",
    "كس_690_أنواع_بولين": "x690.types.Boolean",
    "كس_690_أنواع_بولين_ديكود_راو": "x690.types.Boolean.decode_raw",
    "كس_690_أنواع_بولين_فاليدات": "x690.types.Boolean.validate",
    "كس_690_أنواع_بولين_ينكود_راو": "x690.types.Boolean.encode_raw",
    "كس_690_أنواع_بيت_نص": "x690.types.BitString",
    "كس_690_أنواع_بيت_نص_ديكود_راو": "x690.types.BitString.decode_raw",
    "كس_690_أنواع_بيت_نص_ينكود_راو": "x690.types.BitString.encode_raw",
    "كس_690_أنواع_بيتس": "x690.types.Bits",
    "كس_690_أنواع_بيتس_فروم_بين": "x690.types.Bits.from_bin",
    "كس_690_أنواع_بيتس_هل_ضبط": "x690.types.Bits.is_set",
    "كس_690_أنواع_تسلسل": "x690.types.Sequence",
    "كس_690_أنواع_تشاراكتير_نص": "x690.types.CharacterString",
    "كس_690_أنواع_جرافيك_نص": "x690.types.GraphicString",
    "كس_690_أنواع_جينيرال_نص": "x690.types.GeneralString",
    "كس_690_أنواع_جينيراليزيد_وقت": "x690.types.GeneralizedTime",
    "كس_690_أنواع_جينيراليزيد_وقت_ديكود_راو": "x690.types.GeneralizedTime.decode_raw",
    "كس_690_أنواع_جينيراليزيد_وقت_ينكود_راو": "x690.types.GeneralizedTime.encode_raw",
    "كس_690_أنواع_ديكود": "x690.types.decode",
    "كس_690_أنواع_ريل": "x690.types.Real",
    "كس_690_أنواع_ريل_ديكود_راو": "x690.types.Real.decode_raw",
    "كس_690_أنواع_ريل_ينكود_راو": "x690.types.Real.encode_raw",
    "كس_690_أنواع_ريلاتيف_ويد": "x690.types.RelativeOid",
    "كس_690_أنواع_ريلاتيف_ويد_ديكود_راو": "x690.types.RelativeOid.decode_raw",
    "كس_690_أنواع_ريلاتيف_ويد_ينكود_راو": "x690.types.RelativeOid.encode_raw",
    "كس_690_أنواع_ضبط": "x690.types.Set",
    "كس_690_أنواع_فيديوتيكس_نص": "x690.types.VideotexString",
    "كس_690_أنواع_فيسيبل_نص": "x690.types.VisibleString",
    "كس_690_أنواع_نول": "x690.types.Null",
    "كس_690_أنواع_نول_ديكود_راو": "x690.types.Null.decode_raw",
    "كس_690_أنواع_نول_فاليدات": "x690.types.Null.validate",
    "كس_690_أنواع_نول_ينكود_راو": "x690.types.Null.encode_raw",
    "كس_690_أنواع_نوميريك_نص": "x690.types.NumericString",
    "كس_690_أنواع_وبجيكت_ديسكريبتور": "x690.types.ObjectDescriptor",
    "كس_690_أنواع_وبجيكت_يدينتيفير": "x690.types.ObjectIdentifier",
    "كس_690_أنواع_وبجيكت_يدينتيفير_اطوِ_يدينتيفيرس": "x690.types.ObjectIdentifier.collapse_identifiers",
    "كس_690_أنواع_وبجيكت_يدينتيفير_بارينتوف": "x690.types.ObjectIdentifier.parentof",
    "كس_690_أنواع_وبجيكت_يدينتيفير_تشيلدوف": "x690.types.ObjectIdentifier.childof",
    "كس_690_أنواع_وبجيكت_يدينتيفير_ديكود_راو": "x690.types.ObjectIdentifier.decode_raw",
    "كس_690_أنواع_وبجيكت_يدينتيفير_ديكود_لارج_قيمة": "x690.types.ObjectIdentifier.decode_large_value",
    "كس_690_أنواع_وبجيكت_يدينتيفير_ينكود_راو": "x690.types.ObjectIdentifier.encode_raw",
    "كس_690_أنواع_وبجيكت_يدينتيفير_ينكود_لارج_قيمة": "x690.types.ObjectIdentifier.encode_large_value",
    "كس_690_أنواع_وتف_8_نص": "x690.types.Utf8String",
    "كس_690_أنواع_وتك_وقت": "x690.types.UtcTime",
    "كس_690_أنواع_وتك_وقت_ديكود_راو": "x690.types.UtcTime.decode_raw",
    "كس_690_أنواع_وتك_وقت_ينكود_راو": "x690.types.UtcTime.encode_raw",
    "كس_690_أنواع_وكتيت_نص": "x690.types.OctetString",
    "كس_690_أنواع_وكتيت_نص_بريتي": "x690.types.OctetString.pretty",
    "كس_690_أنواع_ونكنون_نوع": "x690.types.UnknownType",
    "كس_690_أنواع_ونكنون_نوع_بريتي": "x690.types.UnknownType.pretty",
    "كس_690_أنواع_ونيفيرسال_نص": "x690.types.UniversalString",
    "كس_690_أنواع_ونينيتياليسيد": "x690.types.Uninitialised",
    "كس_690_أنواع_يكسبليسيت": "x690.types.Explicit",
    "كس_690_أنواع_يكسبليسيت_بريتي": "x690.types.Explicit.pretty",
    "كس_690_أنواع_يكسبليسيت_بيثونيز": "x690.types.Explicit.pythonize",
    "كس_690_أنواع_يكسبليسيت_ديكود_راو": "x690.types.Explicit.decode_raw",
    "كس_690_أنواع_يكسبليسيت_ينكود_راو": "x690.types.Explicit.encode_raw",
    "كس_690_أنواع_يكستيرنال": "x690.types.External",
    "كس_690_أنواع_يمبيديد_بدف": "x690.types.EmbeddedPdv",
    "كس_690_أنواع_ينتيجير": "x690.types.Integer",
    "كس_690_أنواع_ينوميراتيد": "x690.types.Enumerated",
    "كس_690_وتيل_جلب_قيمة_شريحة": "x690.util.get_value_slice",
    "كس_690_وتيل_ديكود_طول": "x690.util.decode_length",
    "كس_690_وتيل_طول": "x690.util.Length",
    "كس_690_وتيل_طول_معلومات": "x690.util.LengthInfo",
    "كس_690_وتيل_فيسيبل_وكتيتس": "x690.util.visible_octets",
    "كس_690_وتيل_قيمة_ميتا_بيانات": "x690.util.ValueMetaData",
    "كس_690_وتيل_نوع_كلاس": "x690.util.TypeClass",
    "كس_690_وتيل_نوع_معلومات": "x690.util.TypeInfo",
    "كس_690_وتيل_نوع_معلومات_فروم_بايتات": "x690.util.TypeInfo.from_bytes",
    "كس_690_وتيل_نوع_ناتور": "x690.util.TypeNature",
    "كس_690_وتيل_وراب": "x690.util.wrap",
    "كس_690_وتيل_ينكود_طول": "x690.util.encode_length",
    "كس_690_يكسك_X_690_خطأ": "x690.exc.X690Error",
    "كس_690_يكسك_ونيكسبيكتيد_نوع": "x690.exc.UnexpectedType",
    "كس_690_يكسك_ينكومبليت_ديكودينج": "x690.exc.IncompleteDecoding",
}

X690_CONSTS = {
    "كس_690_أنواع_EOC_TAG": "x690.types.EOC.TAG",
    "كس_690_أنواع_IA_5_نص_TAG": "x690.types.IA5String.TAG",
    "كس_690_أنواع_T_61_نص_TAG": "x690.types.T61String.TAG",
    "كس_690_أنواع_X_690_نوع_TAG": "x690.types.X690Type.TAG",
    "كس_690_أنواع_X_690_نوع_تيبيكلاس": "x690.types.X690Type.TYPECLASS",
    "كس_690_أنواع_برينتابل_نص_TAG": "x690.types.PrintableString.TAG",
    "كس_690_أنواع_بمب_نص_TAG": "x690.types.BmpString.TAG",
    "كس_690_أنواع_بولين_TAG": "x690.types.Boolean.TAG",
    "كس_690_أنواع_بيت_نص_TAG": "x690.types.BitString.TAG",
    "كس_690_أنواع_تسلسل_TAG": "x690.types.Sequence.TAG",
    "كس_690_أنواع_تشاراكتير_نص_TAG": "x690.types.CharacterString.TAG",
    "كس_690_أنواع_جرافيك_نص_TAG": "x690.types.GraphicString.TAG",
    "كس_690_أنواع_جينيرال_نص_TAG": "x690.types.GeneralString.TAG",
    "كس_690_أنواع_جينيراليزيد_وقت_TAG": "x690.types.GeneralizedTime.TAG",
    "كس_690_أنواع_ريل_TAG": "x690.types.Real.TAG",
    "كس_690_أنواع_ريلاتيف_ويد_TAG": "x690.types.RelativeOid.TAG",
    "كس_690_أنواع_ضبط_TAG": "x690.types.Set.TAG",
    "كس_690_أنواع_فيديوتيكس_نص_TAG": "x690.types.VideotexString.TAG",
    "كس_690_أنواع_فيسيبل_نص_TAG": "x690.types.VisibleString.TAG",
    "كس_690_أنواع_نول_TAG": "x690.types.Null.TAG",
    "كس_690_أنواع_نوميريك_نص_TAG": "x690.types.NumericString.TAG",
    "كس_690_أنواع_وبجيكت_ديسكريبتور_TAG": "x690.types.ObjectDescriptor.TAG",
    "كس_690_أنواع_وبجيكت_يدينتيفير_TAG": "x690.types.ObjectIdentifier.TAG",
    "كس_690_أنواع_وتف_8_نص_TAG": "x690.types.Utf8String.TAG",
    "كس_690_أنواع_وتك_وقت_TAG": "x690.types.UtcTime.TAG",
    "كس_690_أنواع_وكتيت_نص_TAG": "x690.types.OctetString.TAG",
    "كس_690_أنواع_ونكنون_نوع_TAG": "x690.types.UnknownType.TAG",
    "كس_690_أنواع_ونيفيرسال_نص_TAG": "x690.types.UniversalString.TAG",
    "كس_690_أنواع_يكسبليسيت_تيبيكلاس": "x690.types.Explicit.TYPECLASS",
    "كس_690_أنواع_يكستيرنال_TAG": "x690.types.External.TAG",
    "كس_690_أنواع_يمبيديد_بدف_TAG": "x690.types.EmbeddedPdv.TAG",
    "كس_690_أنواع_ينتيجير_TAG": "x690.types.Integer.TAG",
    "كس_690_أنواع_يندينت_نص": "x690.types.INDENT_STRING",
    "كس_690_أنواع_ينوميراتيد_TAG": "x690.types.Enumerated.TAG",
    "كس_690_وتيل_طول_ينديفينيت": "x690.util.Length.INDEFINITE",
    "كس_690_وتيل_نوع_كلاس_ابليكاتيون": "x690.util.TypeClass.APPLICATION",
    "كس_690_وتيل_نوع_كلاس_بريفات": "x690.util.TypeClass.PRIVATE",
    "كس_690_وتيل_نوع_كلاس_كونتيكست": "x690.util.TypeClass.CONTEXT",
    "كس_690_وتيل_نوع_كلاس_ونيفيرسال": "x690.util.TypeClass.UNIVERSAL",
    "كس_690_وتيل_نوع_ناتور_بريميتيف": "x690.util.TypeNature.PRIMITIVE",
    "كس_690_وتيل_نوع_ناتور_كونستروكتيد": "x690.util.TypeNature.CONSTRUCTED",
    "كس_690_وتيل_يندينت_نص": "x690.util.INDENT_STRING",
}

IMPORT_MODULES = ['x690', 'x690.exc', 'x690.types', 'x690.util']
IMPORT_CHECK = r"(?<![\w.])(?:x690)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

X690_HELP = [
    "# x690 - مكتبة x690 للغة APL",
]

_X690_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _x690_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in X690_CONSTS:
        return X690_CONSTS[word]
    if word in X690_FUNCS:
        return X690_FUNCS[word] + (open_paren or "")
    return match.group(0)


def X690_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _X690_TOKEN.sub(_x690_replace, text)
