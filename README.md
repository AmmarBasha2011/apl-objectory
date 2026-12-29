Last updated: 2026-12-08

# مكتبة objectory للغة APL

مكتبة objectory للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `objectory`.

## التثبيت

```
عمار مكتبة تحميل objectory
```

أو من داخل مشروعك:

```apl
استورد objectory
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `objectory`، فلازم تكون متسطبة:

```
pip install objectory
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 33، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبجيكتوري_ريجيستري_ريجيستري` | `objectory.registry.Registry` | دالة |
| `وبجيكتوري_ريجيستري_ريجيستري_امسح` | `objectory.registry.Registry.clear` | دالة |
| `وبجيكتوري_ريجيستري_ريجيستري_امسح_فيلتيرس` | `objectory.registry.Registry.clear_filters` | دالة |
| `وبجيكتوري_ريجيستري_ريجيستري_ريجيستير` | `objectory.registry.Registry.register` | دالة |
| `وبجيكتوري_ريجيستري_ريجيستري_ريجيستير_تشيلد_كلاسيس` | `objectory.registry.Registry.register_child_classes` | دالة |
| `وبجيكتوري_ريجيستري_ريجيستري_ريجيستير_وبجيكت` | `objectory.registry.Registry.register_object` | دالة |
| `وبجيكتوري_ريجيستري_ريجيستري_ريجيستيريد_ناميس` | `objectory.registry.Registry.registered_names` | دالة |
| `وبجيكتوري_ريجيستري_ريجيستري_ضبط_كلاس_صفّي` | `objectory.registry.Registry.set_class_filter` | دالة |
| `وبجيكتوري_ريجيستري_ريجيستري_فاكتوري` | `objectory.registry.Registry.factory` | دالة |
| `وبجيكتوري_ريجيستري_ريجيستري_ونريجيستير` | `objectory.registry.Registry.unregister` | دالة |
| `وبجيكتوري_مجرد_فاكتوري_ريجيستير` | `objectory.abstract_factory.register` | دالة |
| `وبجيكتوري_مجرد_فاكتوري_ريجيستير_تشيلد_كلاسيس` | `objectory.abstract_factory.register_child_classes` | دالة |
| `وبجيكتوري_مجرد_فاكتوري_مجرد_فاكتوري` | `objectory.abstract_factory.AbstractFactory` | دالة |
| `وبجيكتوري_مجرد_فاكتوري_مجرد_فاكتوري_ريجيستير_وبجيكت` | `objectory.abstract_factory.AbstractFactory.register_object` | دالة |
| `وبجيكتوري_مجرد_فاكتوري_مجرد_فاكتوري_فاكتوري` | `objectory.abstract_factory.AbstractFactory.factory` | دالة |
| `وبجيكتوري_مجرد_فاكتوري_مجرد_فاكتوري_ونريجيستير` | `objectory.abstract_factory.AbstractFactory.unregister` | دالة |
| `وبجيكتوري_مجرد_فاكتوري_هل_مجرد_فاكتوري` | `objectory.abstract_factory.is_abstract_factory` | دالة |
| `وبجيكتوري_وتيلس_إعداد_هل_وبجيكت_إعداد` | `objectory.utils.config.is_object_config` | دالة |
| `وبجيكتوري_وتيلس_اسم_ريسولوتيون_جد_مطابقات` | `objectory.utils.name_resolution.find_matches` | دالة |
| `وبجيكتوري_وتيلس_اسم_ريسولوتيون_ريسولف_اسم` | `objectory.utils.name_resolution.resolve_name` | دالة |
| `وبجيكتوري_وتيلس_وبجيكت_هيلبيرس_كل_تشيلد_كلاسيس` | `objectory.utils.object_helpers.all_child_classes` | دالة |
| `وبجيكتوري_وتيلس_ينتروسبيكتيون_جلب_فولي_كواليفيد_اسم` | `objectory.utils.introspection.get_fully_qualified_name` | دالة |
| `وبجيكتوري_وتيلس_ينتروسبيكتيون_هل_لامبدا_فونكتيون` | `objectory.utils.introspection.is_lambda_function` | دالة |
| `وبجيكتوري_وتيلس_ينستانتياتيون_يمبورت_وبجيكت` | `objectory.utils.instantiation.import_object` | دالة |
| `وبجيكتوري_وتيلس_ينستانتياتيون_ينستانتيات_وبجيكت` | `objectory.utils.instantiation.instantiate_object` | دالة |
| `وبجيكتوري_ونيفيرسال_فاكتوري` | `objectory.universal.factory` | دالة |
| `وبجيكتوري_يرورس_فاكتوري_خطأ` | `objectory.errors.FactoryError` | دالة |
| `وبجيكتوري_يرورس_مجرد_فاكتوري_نوع_خطأ` | `objectory.errors.AbstractFactoryTypeError` | دالة |
| `وبجيكتوري_يرورس_مجرد_كلاس_فاكتوري_خطأ` | `objectory.errors.AbstractClassFactoryError` | دالة |
| `وبجيكتوري_يرورس_ونريجيستيريد_وبجيكت_فاكتوري_خطأ` | `objectory.errors.UnregisteredObjectFactoryError` | دالة |
| `وبجيكتوري_يرورس_ينفاليد_اتريبوت_ريجيستري_خطأ` | `objectory.errors.InvalidAttributeRegistryError` | دالة |
| `وبجيكتوري_يرورس_ينفاليد_اسم_فاكتوري_خطأ` | `objectory.errors.InvalidNameFactoryError` | دالة |
| `وبجيكتوري_يرورس_ينكوريكت_وبجيكت_فاكتوري_خطأ` | `objectory.errors.IncorrectObjectFactoryError` | دالة |
| `وبجيكتوري_كونستانتس_وبجيكت_INIT` | `objectory.constants.OBJECT_INIT` | ثابت |
| `وبجيكتوري_كونستانتس_وبجيكت_تارجيت` | `objectory.constants.OBJECT_TARGET` | ثابت |
| `وبجيكتوري_مجرد_فاكتوري_TYPE_تشيكينج` | `objectory.abstract_factory.TYPE_CHECKING` | ثابت |
| `وبجيكتوري_وبجيكت_INIT` | `objectory.OBJECT_INIT` | ثابت |
| `وبجيكتوري_وبجيكت_تارجيت` | `objectory.OBJECT_TARGET` | ثابت |
| `وبجيكتوري_وتيلس_إعداد_وبجيكت_تارجيت` | `objectory.utils.config.OBJECT_TARGET` | ثابت |
| `وبجيكتوري_وتيلس_ينستانتياتيون_TYPE_تشيكينج` | `objectory.utils.instantiation.TYPE_CHECKING` | ثابت |
