# مكتبة x690 للغة APL

مكتبة x690 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `x690`.

## التثبيت

```
عمار مكتبة تحميل x690
```

أو من داخل مشروعك:

```apl
استورد x690
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `x690`، فلازم تكون متسطبة:

```
pip install x690
```

## الكلمات اللي بتضيفها

**136 عنصراً عربياً** (الدوال: 94، الثوابت: 42).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كس_690_أنواع_EOC` | `x690.types.EOC` | دالة |
| `كس_690_أنواع_IA_5_نص` | `x690.types.IA5String` | دالة |
| `كس_690_أنواع_T_61_نص` | `x690.types.T61String` | دالة |
| `كس_690_أنواع_T_61_نص_ديكود_راو` | `x690.types.T61String.decode_raw` | دالة |
| `كس_690_أنواع_T_61_نص_ينكود_راو` | `x690.types.T61String.encode_raw` | دالة |
| `كس_690_أنواع_X_690_نوع` | `x690.types.X690Type` | دالة |
| `كس_690_أنواع_X_690_نوع_بريتي` | `x690.types.X690Type.pretty` | دالة |
| `كس_690_أنواع_X_690_نوع_بيثونيز` | `x690.types.X690Type.pythonize` | دالة |
| `كس_690_أنواع_X_690_نوع_تشيلد_لوكوب` | `x690.types.X690Type.child_lookup` | دالة |
| `كس_690_أنواع_X_690_نوع_جلب` | `x690.types.X690Type.get` | دالة |
| `كس_690_أنواع_X_690_نوع_ديتاتش` | `x690.types.X690Type.detach` | دالة |
| `كس_690_أنواع_X_690_نوع_ديكود` | `x690.types.X690Type.decode` | دالة |
| `كس_690_أنواع_X_690_نوع_ديكود_راو` | `x690.types.X690Type.decode_raw` | دالة |
| `كس_690_أنواع_X_690_نوع_فاليدات` | `x690.types.X690Type.validate` | دالة |
| `كس_690_أنواع_X_690_نوع_فروم_بايتات` | `x690.types.X690Type.from_bytes` | دالة |
| `كس_690_أنواع_X_690_نوع_كل` | `x690.types.X690Type.all` | دالة |
| `كس_690_أنواع_X_690_نوع_ينكود_راو` | `x690.types.X690Type.encode_raw` | دالة |
| `كس_690_أنواع_برينتابل_نص` | `x690.types.PrintableString` | دالة |
| `كس_690_أنواع_بمب_نص` | `x690.types.BmpString` | دالة |
| `كس_690_أنواع_بولين` | `x690.types.Boolean` | دالة |
| `كس_690_أنواع_بولين_ديكود_راو` | `x690.types.Boolean.decode_raw` | دالة |
| `كس_690_أنواع_بولين_فاليدات` | `x690.types.Boolean.validate` | دالة |
| `كس_690_أنواع_بولين_ينكود_راو` | `x690.types.Boolean.encode_raw` | دالة |
| `كس_690_أنواع_بيت_نص` | `x690.types.BitString` | دالة |
| `كس_690_أنواع_بيت_نص_ديكود_راو` | `x690.types.BitString.decode_raw` | دالة |
| `كس_690_أنواع_بيت_نص_ينكود_راو` | `x690.types.BitString.encode_raw` | دالة |
| `كس_690_أنواع_بيتس` | `x690.types.Bits` | دالة |
| `كس_690_أنواع_بيتس_فروم_بين` | `x690.types.Bits.from_bin` | دالة |
| `كس_690_أنواع_بيتس_هل_ضبط` | `x690.types.Bits.is_set` | دالة |
| `كس_690_أنواع_تسلسل` | `x690.types.Sequence` | دالة |
| `كس_690_أنواع_تشاراكتير_نص` | `x690.types.CharacterString` | دالة |
| `كس_690_أنواع_جرافيك_نص` | `x690.types.GraphicString` | دالة |
| `كس_690_أنواع_جينيرال_نص` | `x690.types.GeneralString` | دالة |
| `كس_690_أنواع_جينيراليزيد_وقت` | `x690.types.GeneralizedTime` | دالة |
| `كس_690_أنواع_جينيراليزيد_وقت_ديكود_راو` | `x690.types.GeneralizedTime.decode_raw` | دالة |
| `كس_690_أنواع_جينيراليزيد_وقت_ينكود_راو` | `x690.types.GeneralizedTime.encode_raw` | دالة |
| `كس_690_أنواع_ديكود` | `x690.types.decode` | دالة |
| `كس_690_أنواع_ريل` | `x690.types.Real` | دالة |
| `كس_690_أنواع_ريل_ديكود_راو` | `x690.types.Real.decode_raw` | دالة |
| `كس_690_أنواع_ريل_ينكود_راو` | `x690.types.Real.encode_raw` | دالة |
| `كس_690_أنواع_ريلاتيف_ويد` | `x690.types.RelativeOid` | دالة |
| `كس_690_أنواع_ريلاتيف_ويد_ديكود_راو` | `x690.types.RelativeOid.decode_raw` | دالة |
| `كس_690_أنواع_ريلاتيف_ويد_ينكود_راو` | `x690.types.RelativeOid.encode_raw` | دالة |
| `كس_690_أنواع_ضبط` | `x690.types.Set` | دالة |
| `كس_690_أنواع_فيديوتيكس_نص` | `x690.types.VideotexString` | دالة |
| `كس_690_أنواع_فيسيبل_نص` | `x690.types.VisibleString` | دالة |
| `كس_690_أنواع_نول` | `x690.types.Null` | دالة |
| `كس_690_أنواع_نول_ديكود_راو` | `x690.types.Null.decode_raw` | دالة |
| `كس_690_أنواع_نول_فاليدات` | `x690.types.Null.validate` | دالة |
| `كس_690_أنواع_نول_ينكود_راو` | `x690.types.Null.encode_raw` | دالة |
| `كس_690_أنواع_نوميريك_نص` | `x690.types.NumericString` | دالة |
| `كس_690_أنواع_وبجيكت_ديسكريبتور` | `x690.types.ObjectDescriptor` | دالة |
| `كس_690_أنواع_وبجيكت_يدينتيفير` | `x690.types.ObjectIdentifier` | دالة |
| `كس_690_أنواع_وبجيكت_يدينتيفير_اطوِ_يدينتيفيرس` | `x690.types.ObjectIdentifier.collapse_identifiers` | دالة |
| `كس_690_أنواع_وبجيكت_يدينتيفير_بارينتوف` | `x690.types.ObjectIdentifier.parentof` | دالة |
| `كس_690_أنواع_وبجيكت_يدينتيفير_تشيلدوف` | `x690.types.ObjectIdentifier.childof` | دالة |
| `كس_690_أنواع_وبجيكت_يدينتيفير_ديكود_راو` | `x690.types.ObjectIdentifier.decode_raw` | دالة |
| `كس_690_أنواع_وبجيكت_يدينتيفير_ديكود_لارج_قيمة` | `x690.types.ObjectIdentifier.decode_large_value` | دالة |
| `كس_690_أنواع_وبجيكت_يدينتيفير_ينكود_راو` | `x690.types.ObjectIdentifier.encode_raw` | دالة |
| `كس_690_أنواع_وبجيكت_يدينتيفير_ينكود_لارج_قيمة` | `x690.types.ObjectIdentifier.encode_large_value` | دالة |
| `كس_690_أنواع_وتف_8_نص` | `x690.types.Utf8String` | دالة |
| `كس_690_أنواع_وتك_وقت` | `x690.types.UtcTime` | دالة |
| `كس_690_أنواع_وتك_وقت_ديكود_راو` | `x690.types.UtcTime.decode_raw` | دالة |
| `كس_690_أنواع_وتك_وقت_ينكود_راو` | `x690.types.UtcTime.encode_raw` | دالة |
| `كس_690_أنواع_وكتيت_نص` | `x690.types.OctetString` | دالة |
| `كس_690_أنواع_وكتيت_نص_بريتي` | `x690.types.OctetString.pretty` | دالة |
| `كس_690_أنواع_ونكنون_نوع` | `x690.types.UnknownType` | دالة |
| `كس_690_أنواع_ونكنون_نوع_بريتي` | `x690.types.UnknownType.pretty` | دالة |
| `كس_690_أنواع_ونيفيرسال_نص` | `x690.types.UniversalString` | دالة |
| `كس_690_أنواع_ونينيتياليسيد` | `x690.types.Uninitialised` | دالة |
| `كس_690_أنواع_يكسبليسيت` | `x690.types.Explicit` | دالة |
| `كس_690_أنواع_يكسبليسيت_بريتي` | `x690.types.Explicit.pretty` | دالة |
| `كس_690_أنواع_يكسبليسيت_بيثونيز` | `x690.types.Explicit.pythonize` | دالة |
| `كس_690_أنواع_يكسبليسيت_ديكود_راو` | `x690.types.Explicit.decode_raw` | دالة |
| `كس_690_أنواع_يكسبليسيت_ينكود_راو` | `x690.types.Explicit.encode_raw` | دالة |
| `كس_690_أنواع_يكستيرنال` | `x690.types.External` | دالة |
| `كس_690_أنواع_يمبيديد_بدف` | `x690.types.EmbeddedPdv` | دالة |
| `كس_690_أنواع_ينتيجير` | `x690.types.Integer` | دالة |
| `كس_690_أنواع_ينوميراتيد` | `x690.types.Enumerated` | دالة |
| `كس_690_وتيل_جلب_قيمة_شريحة` | `x690.util.get_value_slice` | دالة |
| `كس_690_وتيل_ديكود_طول` | `x690.util.decode_length` | دالة |
| `كس_690_وتيل_طول` | `x690.util.Length` | دالة |
| `كس_690_وتيل_طول_معلومات` | `x690.util.LengthInfo` | دالة |
| `كس_690_وتيل_فيسيبل_وكتيتس` | `x690.util.visible_octets` | دالة |
| `كس_690_وتيل_قيمة_ميتا_بيانات` | `x690.util.ValueMetaData` | دالة |
| `كس_690_وتيل_نوع_كلاس` | `x690.util.TypeClass` | دالة |
| `كس_690_وتيل_نوع_معلومات` | `x690.util.TypeInfo` | دالة |
| `كس_690_وتيل_نوع_معلومات_فروم_بايتات` | `x690.util.TypeInfo.from_bytes` | دالة |
| `كس_690_وتيل_نوع_ناتور` | `x690.util.TypeNature` | دالة |
| `كس_690_وتيل_وراب` | `x690.util.wrap` | دالة |
| `كس_690_وتيل_ينكود_طول` | `x690.util.encode_length` | دالة |
| `كس_690_يكسك_X_690_خطأ` | `x690.exc.X690Error` | دالة |
| `كس_690_يكسك_ونيكسبيكتيد_نوع` | `x690.exc.UnexpectedType` | دالة |
| `كس_690_يكسك_ينكومبليت_ديكودينج` | `x690.exc.IncompleteDecoding` | دالة |
| `كس_690_أنواع_EOC_TAG` | `x690.types.EOC.TAG` | ثابت |
| `كس_690_أنواع_IA_5_نص_TAG` | `x690.types.IA5String.TAG` | ثابت |
| `كس_690_أنواع_T_61_نص_TAG` | `x690.types.T61String.TAG` | ثابت |
| `كس_690_أنواع_X_690_نوع_TAG` | `x690.types.X690Type.TAG` | ثابت |
| `كس_690_أنواع_X_690_نوع_تيبيكلاس` | `x690.types.X690Type.TYPECLASS` | ثابت |
| `كس_690_أنواع_برينتابل_نص_TAG` | `x690.types.PrintableString.TAG` | ثابت |
| `كس_690_أنواع_بمب_نص_TAG` | `x690.types.BmpString.TAG` | ثابت |
| `كس_690_أنواع_بولين_TAG` | `x690.types.Boolean.TAG` | ثابت |
| `كس_690_أنواع_بيت_نص_TAG` | `x690.types.BitString.TAG` | ثابت |
| `كس_690_أنواع_تسلسل_TAG` | `x690.types.Sequence.TAG` | ثابت |
| `كس_690_أنواع_تشاراكتير_نص_TAG` | `x690.types.CharacterString.TAG` | ثابت |
| `كس_690_أنواع_جرافيك_نص_TAG` | `x690.types.GraphicString.TAG` | ثابت |
| `كس_690_أنواع_جينيرال_نص_TAG` | `x690.types.GeneralString.TAG` | ثابت |
| `كس_690_أنواع_جينيراليزيد_وقت_TAG` | `x690.types.GeneralizedTime.TAG` | ثابت |
| `كس_690_أنواع_ريل_TAG` | `x690.types.Real.TAG` | ثابت |
| `كس_690_أنواع_ريلاتيف_ويد_TAG` | `x690.types.RelativeOid.TAG` | ثابت |
| `كس_690_أنواع_ضبط_TAG` | `x690.types.Set.TAG` | ثابت |
| `كس_690_أنواع_فيديوتيكس_نص_TAG` | `x690.types.VideotexString.TAG` | ثابت |
| `كس_690_أنواع_فيسيبل_نص_TAG` | `x690.types.VisibleString.TAG` | ثابت |
| `كس_690_أنواع_نول_TAG` | `x690.types.Null.TAG` | ثابت |
| `كس_690_أنواع_نوميريك_نص_TAG` | `x690.types.NumericString.TAG` | ثابت |
| `كس_690_أنواع_وبجيكت_ديسكريبتور_TAG` | `x690.types.ObjectDescriptor.TAG` | ثابت |
| `كس_690_أنواع_وبجيكت_يدينتيفير_TAG` | `x690.types.ObjectIdentifier.TAG` | ثابت |
| `كس_690_أنواع_وتف_8_نص_TAG` | `x690.types.Utf8String.TAG` | ثابت |
| `كس_690_أنواع_وتك_وقت_TAG` | `x690.types.UtcTime.TAG` | ثابت |
| `كس_690_أنواع_وكتيت_نص_TAG` | `x690.types.OctetString.TAG` | ثابت |
| `كس_690_أنواع_ونكنون_نوع_TAG` | `x690.types.UnknownType.TAG` | ثابت |
| `كس_690_أنواع_ونيفيرسال_نص_TAG` | `x690.types.UniversalString.TAG` | ثابت |
| `كس_690_أنواع_يكسبليسيت_تيبيكلاس` | `x690.types.Explicit.TYPECLASS` | ثابت |
| `كس_690_أنواع_يكستيرنال_TAG` | `x690.types.External.TAG` | ثابت |
| `كس_690_أنواع_يمبيديد_بدف_TAG` | `x690.types.EmbeddedPdv.TAG` | ثابت |
| `كس_690_أنواع_ينتيجير_TAG` | `x690.types.Integer.TAG` | ثابت |
| `كس_690_أنواع_يندينت_نص` | `x690.types.INDENT_STRING` | ثابت |
| `كس_690_أنواع_ينوميراتيد_TAG` | `x690.types.Enumerated.TAG` | ثابت |
| `كس_690_وتيل_طول_ينديفينيت` | `x690.util.Length.INDEFINITE` | ثابت |
| `كس_690_وتيل_نوع_كلاس_ابليكاتيون` | `x690.util.TypeClass.APPLICATION` | ثابت |
| `كس_690_وتيل_نوع_كلاس_بريفات` | `x690.util.TypeClass.PRIVATE` | ثابت |
| `كس_690_وتيل_نوع_كلاس_كونتيكست` | `x690.util.TypeClass.CONTEXT` | ثابت |
| `كس_690_وتيل_نوع_كلاس_ونيفيرسال` | `x690.util.TypeClass.UNIVERSAL` | ثابت |
| `كس_690_وتيل_نوع_ناتور_بريميتيف` | `x690.util.TypeNature.PRIMITIVE` | ثابت |
| `كس_690_وتيل_نوع_ناتور_كونستروكتيد` | `x690.util.TypeNature.CONSTRUCTED` | ثابت |
| `كس_690_وتيل_يندينت_نص` | `x690.util.INDENT_STRING` | ثابت |
