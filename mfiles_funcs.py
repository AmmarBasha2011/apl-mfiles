"""مولّد تلقائياً — مكتبة mfiles لـ APL.

مكتبة mfiles للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mfiles، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MFILES_FUNCS = {
    "مفيليس_كلينت_M_فيليس_كلينت": "mfiles.client.MFilesClient",
    "مفيليس_كلينت_M_فيليس_كلينت_إنشاء_وبجيكت": "mfiles.client.MFilesClient.create_object",
    "مفيليس_كلينت_M_فيليس_كلينت_احذف_وبجيكت": "mfiles.client.MFilesClient.delete_object",
    "مفيليس_كلينت_M_فيليس_كلينت_بروبيرتيس": "mfiles.client.MFilesClient.properties",
    "مفيليس_كلينت_M_فيليس_كلينت_بوت": "mfiles.client.MFilesClient.put",
    "مفيليس_كلينت_M_فيليس_كلينت_بوست": "mfiles.client.MFilesClient.post",
    "مفيليس_كلينت_M_فيليس_كلينت_ترانسلات_اسم": "mfiles.client.MFilesClient.translate_name",
    "مفيليس_كلينت_M_فيليس_كلينت_تشيك_اوت": "mfiles.client.MFilesClient.check_out",
    "مفيليس_كلينت_M_فيليس_كلينت_تشيك_ين": "mfiles.client.MFilesClient.check_in",
    "مفيليس_كلينت_M_فيليس_كلينت_جلب": "mfiles.client.MFilesClient.get",
    "مفيليس_كلينت_M_فيليس_كلينت_جلب_أنواع": "mfiles.client.MFilesClient.get_types",
    "مفيليس_كلينت_M_فيليس_كلينت_جلب_بروبيرتي": "mfiles.client.MFilesClient.get_property",
    "مفيليس_كلينت_M_فيليس_كلينت_جلب_قيمة_يد": "mfiles.client.MFilesClient.get_value_id",
    "مفيليس_كلينت_M_فيليس_كلينت_جلب_معلومات": "mfiles.client.MFilesClient.get_info",
    "مفيليس_كلينت_M_فيليس_كلينت_جلب_معلومات_يد": "mfiles.client.MFilesClient.get_info_id",
    "مفيليس_كلينت_M_فيليس_كلينت_دونلود_ملف": "mfiles.client.MFilesClient.download_file",
    "مفيليس_كلينت_M_فيليس_كلينت_دونلود_ملف_اسم": "mfiles.client.MFilesClient.download_file_name",
    "مفيليس_كلينت_M_فيليس_كلينت_ديستروي_وبجيكت": "mfiles.client.MFilesClient.destroy_object",
    "مفيليس_كلينت_M_فيليس_كلينت_سيرتش": "mfiles.client.MFilesClient.search",
    "مفيليس_كلينت_M_فيليس_كلينت_ضبط_باسورد": "mfiles.client.MFilesClient.set_password",
    "مفيليس_كلينت_M_فيليس_كلينت_ضبط_سيرفير": "mfiles.client.MFilesClient.set_server",
    "مفيليس_كلينت_M_فيليس_كلينت_ضبط_فاولت": "mfiles.client.MFilesClient.set_vault",
    "مفيليس_كلينت_M_فيليس_كلينت_ضبط_وسير": "mfiles.client.MFilesClient.set_user",
    "مفيليس_كلينت_M_فيليس_كلينت_قيمة_قائمة_عناصر": "mfiles.client.MFilesClient.value_list_items",
    "مفيليس_كلينت_M_فيليس_كلينت_قيمة_ليستس": "mfiles.client.MFilesClient.value_lists",
    "مفيليس_كلينت_M_فيليس_كلينت_كلاس_ديتيلس": "mfiles.client.MFilesClient.class_details",
    "مفيليس_كلينت_M_فيليس_كلينت_كلاسيس": "mfiles.client.MFilesClient.classes",
    "مفيليس_كلينت_M_فيليس_كلينت_كويك_سيرتش": "mfiles.client.MFilesClient.quick_search",
    "مفيليس_كلينت_M_فيليس_كلينت_لوجين": "mfiles.client.MFilesClient.login",
    "مفيليس_كلينت_M_فيليس_كلينت_وبجيكتس": "mfiles.client.MFilesClient.objects",
    "مفيليس_كلينت_M_فيليس_كلينت_وبلود_ملف": "mfiles.client.MFilesClient.upload_file",
    "مفيليس_يرورس_M_فيليس_استثناء": "mfiles.errors.MFilesException",
}

MFILES_CONSTS = {
    "مفيليس_كلينت_افتراضي_URL": "mfiles.client.DEFAULT_URL",
}

IMPORT_MODULES = ['mfiles', 'mfiles.client', 'mfiles.errors']
IMPORT_CHECK = r"(?<![\w.])(?:mfiles)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MFILES_HELP = [
    "# mfiles - مكتبة mfiles للغة APL",
]

_MFILES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mfiles_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MFILES_CONSTS:
        return MFILES_CONSTS[word]
    if word in MFILES_FUNCS:
        return MFILES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MFILES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MFILES_TOKEN.sub(_mfiles_replace, text)
