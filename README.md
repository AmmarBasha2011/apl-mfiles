# مكتبة mfiles للغة APL

مكتبة mfiles للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mfiles`.

## التثبيت

```
عمار مكتبة تحميل mfiles
```

أو من داخل مشروعك:

```apl
استورد mfiles
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mfiles`، فلازم تكون متسطبة:

```
pip install mfiles
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 32، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مفيليس_كلينت_M_فيليس_كلينت` | `mfiles.client.MFilesClient` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_إنشاء_وبجيكت` | `mfiles.client.MFilesClient.create_object` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_احذف_وبجيكت` | `mfiles.client.MFilesClient.delete_object` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_بروبيرتيس` | `mfiles.client.MFilesClient.properties` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_بوت` | `mfiles.client.MFilesClient.put` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_بوست` | `mfiles.client.MFilesClient.post` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_ترانسلات_اسم` | `mfiles.client.MFilesClient.translate_name` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_تشيك_اوت` | `mfiles.client.MFilesClient.check_out` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_تشيك_ين` | `mfiles.client.MFilesClient.check_in` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_جلب` | `mfiles.client.MFilesClient.get` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_جلب_أنواع` | `mfiles.client.MFilesClient.get_types` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_جلب_بروبيرتي` | `mfiles.client.MFilesClient.get_property` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_جلب_قيمة_يد` | `mfiles.client.MFilesClient.get_value_id` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_جلب_معلومات` | `mfiles.client.MFilesClient.get_info` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_جلب_معلومات_يد` | `mfiles.client.MFilesClient.get_info_id` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_دونلود_ملف` | `mfiles.client.MFilesClient.download_file` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_دونلود_ملف_اسم` | `mfiles.client.MFilesClient.download_file_name` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_ديستروي_وبجيكت` | `mfiles.client.MFilesClient.destroy_object` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_سيرتش` | `mfiles.client.MFilesClient.search` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_ضبط_باسورد` | `mfiles.client.MFilesClient.set_password` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_ضبط_سيرفير` | `mfiles.client.MFilesClient.set_server` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_ضبط_فاولت` | `mfiles.client.MFilesClient.set_vault` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_ضبط_وسير` | `mfiles.client.MFilesClient.set_user` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_قيمة_قائمة_عناصر` | `mfiles.client.MFilesClient.value_list_items` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_قيمة_ليستس` | `mfiles.client.MFilesClient.value_lists` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_كلاس_ديتيلس` | `mfiles.client.MFilesClient.class_details` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_كلاسيس` | `mfiles.client.MFilesClient.classes` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_كويك_سيرتش` | `mfiles.client.MFilesClient.quick_search` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_لوجين` | `mfiles.client.MFilesClient.login` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_وبجيكتس` | `mfiles.client.MFilesClient.objects` | دالة |
| `مفيليس_كلينت_M_فيليس_كلينت_وبلود_ملف` | `mfiles.client.MFilesClient.upload_file` | دالة |
| `مفيليس_يرورس_M_فيليس_استثناء` | `mfiles.errors.MFilesException` | دالة |
| `مفيليس_كلينت_افتراضي_URL` | `mfiles.client.DEFAULT_URL` | ثابت |
