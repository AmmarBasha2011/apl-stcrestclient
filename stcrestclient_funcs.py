"""مولّد تلقائياً — مكتبة stcrestclient لـ APL.

مكتبة stcrestclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stcrestclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STCRESTCLIENT_FUNCS = {
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل": "stcrestclient.tccsh.TestCenterCommandShell",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_بريلوب": "stcrestclient.tccsh.TestCenterCommandShell.preloop",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_بوستكمد": "stcrestclient.tccsh.TestCenterCommandShell.postcmd",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_احذف": "stcrestclient.tccsh.TestCenterCommandShell.do_delete",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_احذف_كل": "stcrestclient.tccsh.TestCenterCommandShell.do_delete_all",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_اربط": "stcrestclient.tccsh.TestCenterCommandShell.do_join",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_انتظار_ونتيل_كومبليت": "stcrestclient.tccsh.TestCenterCommandShell.do_wait_until_complete",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_تشاسيس": "stcrestclient.tccsh.TestCenterCommandShell.do_chassis",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_تشاسيس_معلومات": "stcrestclient.tccsh.TestCenterCommandShell.do_chassis_info",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_جديد": "stcrestclient.tccsh.TestCenterCommandShell.do_new",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_دونلود": "stcrestclient.tccsh.TestCenterCommandShell.do_download",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_دونلود_كل": "stcrestclient.tccsh.TestCenterCommandShell.do_download_all",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ديبوج_عند": "stcrestclient.tccsh.TestCenterCommandShell.do_debug_on",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ديبوج_وف": "stcrestclient.tccsh.TestCenterCommandShell.do_debug_off",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ريكوردينج_عند": "stcrestclient.tccsh.TestCenterCommandShell.do_recording_on",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ريكوردينج_وف": "stcrestclient.tccsh.TestCenterCommandShell.do_recording_off",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_إعداد": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_config",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_إنشاء": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_create",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_ابلي": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_apply",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_احذف": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_delete",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_بيرفورم": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_perform",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_جلب": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_get",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_ديسكونيكت": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_disconnect",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_ديسكونيكتال": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_disconnectall",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_سجل": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_log",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_كونيكت": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_connect",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_كونيكتال": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_connectall",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ستك_هيلب": "stcrestclient.tccsh.TestCenterCommandShell.do_stc_help",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_سيرفير": "stcrestclient.tccsh.TestCenterCommandShell.do_server",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_سيستيم_معلومات": "stcrestclient.tccsh.TestCenterCommandShell.do_system_info",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_ضبط_مهلة": "stcrestclient.tccsh.TestCenterCommandShell.do_set_timeout",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_فيليس": "stcrestclient.tccsh.TestCenterCommandShell.do_files",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_كونيكتيونس": "stcrestclient.tccsh.TestCenterCommandShell.do_connections",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_كيل": "stcrestclient.tccsh.TestCenterCommandShell.do_kill",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_لس": "stcrestclient.tccsh.TestCenterCommandShell.do_ls",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_معلومات": "stcrestclient.tccsh.TestCenterCommandShell.do_info",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_نهاية": "stcrestclient.tccsh.TestCenterCommandShell.do_end",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_هل_كونيكتيد": "stcrestclient.tccsh.TestCenterCommandShell.do_is_connected",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_وبلود": "stcrestclient.tccsh.TestCenterCommandShell.do_upload",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_دو_يكسيت": "stcrestclient.tccsh.TestCenterCommandShell.do_exit",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_كومبليت_احذف": "stcrestclient.tccsh.TestCenterCommandShell.complete_delete",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_كومبليت_اربط": "stcrestclient.tccsh.TestCenterCommandShell.complete_join",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_كومبليت_دونلود": "stcrestclient.tccsh.TestCenterCommandShell.complete_download",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_كومبليت_كيل": "stcrestclient.tccsh.TestCenterCommandShell.complete_kill",
    "ستكريستكلينت_تكش_تيست_سينتير_كوماند_شيل_كومبليت_معلومات": "stcrestclient.tccsh.TestCenterCommandShell.complete_info",
    "ستكريستكلينت_تكش_شو_هيلب": "stcrestclient.tccsh.show_help",
    "ستكريستكلينت_تكش_مين": "stcrestclient.tccsh.main",
    "ستكريستكلينت_ريسثتب_توكين_منتهي_خطأ": "stcrestclient.resthttp.TokenExpiredError",
    "ستكريستكلينت_ريسثتب_ريست_هتب": "stcrestclient.resthttp.RestHttp",
    "ستكريستكلينت_ريسثتب_ريست_هتب_أساس_ورل": "stcrestclient.resthttp.RestHttp.base_url",
    "ستكريستكلينت_ريسثتب_ريست_هتب_أضف_هيدير": "stcrestclient.resthttp.RestHttp.add_header",
    "ستكريستكلينت_ريسثتب_ريست_هتب_احذف_ريكويست": "stcrestclient.resthttp.RestHttp.delete_request",
    "ستكريستكلينت_ريسثتب_ريست_هتب_بوت_ريكويست": "stcrestclient.resthttp.RestHttp.put_request",
    "ستكريستكلينت_ريسثتب_ريست_هتب_بوست_ريكويست": "stcrestclient.resthttp.RestHttp.post_request",
    "ستكريستكلينت_ريسثتب_ريست_هتب_بولك_بوت_ريكويست": "stcrestclient.resthttp.RestHttp.bulk_put_request",
    "ستكريستكلينت_ريسثتب_ريست_هتب_بولك_بوست_ريكويست": "stcrestclient.resthttp.RestHttp.bulk_post_request",
    "ستكريستكلينت_ريسثتب_ريست_هتب_بولك_جلب_ريكويست": "stcrestclient.resthttp.RestHttp.bulk_get_request",
    "ستكريستكلينت_ريسثتب_ريست_هتب_جلب_ريكويست": "stcrestclient.resthttp.RestHttp.get_request",
    "ستكريستكلينت_ريسثتب_ريست_هتب_خطأ": "stcrestclient.resthttp.RestHttpError",
    "ستكريستكلينت_ريسثتب_ريست_هتب_خطأ_ستاتوس": "stcrestclient.resthttp.RestHttpError.status",
    "ستكريستكلينت_ريسثتب_ريست_هتب_دونلود_ملف": "stcrestclient.resthttp.RestHttp.download_file",
    "ستكريستكلينت_ريسثتب_ريست_هتب_ديبوج_برينت": "stcrestclient.resthttp.RestHttp.debug_print",
    "ستكريستكلينت_ريسثتب_ريست_هتب_ديسابل_ديبوج_برينت": "stcrestclient.resthttp.RestHttp.disable_debug_print",
    "ستكريستكلينت_ريسثتب_ريست_هتب_ديل_هيدير": "stcrestclient.resthttp.RestHttp.del_header",
    "ستكريستكلينت_ريسثتب_ريست_هتب_رأس_ريكويست": "stcrestclient.resthttp.RestHttp.head_request",
    "ستكريستكلينت_ريسثتب_ريست_هتب_ضبط_مهلة": "stcrestclient.resthttp.RestHttp.set_timeout",
    "ستكريستكلينت_ريسثتب_ريست_هتب_ماك_ورل": "stcrestclient.resthttp.RestHttp.make_url",
    "ستكريستكلينت_ريسثتب_ريست_هتب_مهلة": "stcrestclient.resthttp.RestHttp.timeout",
    "ستكريستكلينت_ريسثتب_ريست_هتب_وبلود_فيليس": "stcrestclient.resthttp.RestHttp.upload_files",
    "ستكريستكلينت_ريسثتب_ريست_هتب_وبلود_ملف": "stcrestclient.resthttp.RestHttp.upload_file",
    "ستكريستكلينت_ريسثتب_ريست_هتب_وبلود_ملف_مب": "stcrestclient.resthttp.RestHttp.upload_file_mp",
    "ستكريستكلينت_ريسثتب_ريست_هتب_ورل": "stcrestclient.resthttp.RestHttp.url",
    "ستكريستكلينت_ريسثتب_ريست_هتب_ينابل_ديبوج_برينت": "stcrestclient.resthttp.RestHttp.enable_debug_print",
    "ستكريستكلينت_ريسثتب_كونيكتيون_خطأ": "stcrestclient.resthttp.ConnectionError",
    "ستكريستكلينت_ستشتب_ستك_هتب": "stcrestclient.stchttp.StcHttp",
    "ستكريستكلينت_ستشتب_ستك_هتب_إعداد": "stcrestclient.stchttp.StcHttp.config",
    "ستكريستكلينت_ستشتب_ستك_هتب_إنشاء": "stcrestclient.stchttp.StcHttp.create",
    "ستكريستكلينت_ستشتب_ستك_هتب_ابلي": "stcrestclient.stchttp.StcHttp.apply",
    "ستكريستكلينت_ستشتب_ستك_هتب_احذف": "stcrestclient.stchttp.StcHttp.delete",
    "ستكريستكلينت_ستشتب_ستك_هتب_اربط_سيسيون": "stcrestclient.stchttp.StcHttp.join_session",
    "ستكريستكلينت_ستشتب_ستك_هتب_انتظار_ونتيل_كومبليت": "stcrestclient.stchttp.StcHttp.wait_until_complete",
    "ستكريستكلينت_ستشتب_ستك_هتب_بل_فيرسيون": "stcrestclient.stchttp.StcHttp.bll_version",
    "ستكريستكلينت_ستشتب_ستك_هتب_بولكبيرفورم": "stcrestclient.stchttp.StcHttp.bulkperform",
    "ستكريستكلينت_ستشتب_ستك_هتب_بولكجيت": "stcrestclient.stchttp.StcHttp.bulkget",
    "ستكريستكلينت_ستشتب_ستك_هتب_بولكديليت": "stcrestclient.stchttp.StcHttp.bulkdelete",
    "ستكريستكلينت_ستشتب_ستك_هتب_بولكريت": "stcrestclient.stchttp.StcHttp.bulkcreate",
    "ستكريستكلينت_ستشتب_ستك_هتب_بولكريتيكس": "stcrestclient.stchttp.StcHttp.bulkcreateex",
    "ستكريستكلينت_ستشتب_ستك_هتب_بولكونفيج": "stcrestclient.stchttp.StcHttp.bulkconfig",
    "ستكريستكلينت_ستشتب_ستك_هتب_بيرفورم": "stcrestclient.stchttp.StcHttp.perform",
    "ستكريستكلينت_ستشتب_ستك_هتب_تشاسيس": "stcrestclient.stchttp.StcHttp.chassis",
    "ستكريستكلينت_ستشتب_ستك_هتب_تشاسيس_معلومات": "stcrestclient.stchttp.StcHttp.chassis_info",
    "ستكريستكلينت_ستشتب_ستك_هتب_جديد_سيسيون": "stcrestclient.stchttp.StcHttp.new_session",
    "ستكريستكلينت_ستشتب_ستك_هتب_جلب": "stcrestclient.stchttp.StcHttp.get",
    "ستكريستكلينت_ستشتب_ستك_هتب_دونلود": "stcrestclient.stchttp.StcHttp.download",
    "ستكريستكلينت_ستشتب_ستك_هتب_دونلود_كل": "stcrestclient.stchttp.StcHttp.download_all",
    "ستكريستكلينت_ستشتب_ستك_هتب_ديبوج_برينت": "stcrestclient.stchttp.StcHttp.debug_print",
    "ستكريستكلينت_ستشتب_ستك_هتب_ديسابل_ديبوج_برينت": "stcrestclient.stchttp.StcHttp.disable_debug_print",
    "ستكريستكلينت_ستشتب_ستك_هتب_ديسكونيكت": "stcrestclient.stchttp.StcHttp.disconnect",
    "ستكريستكلينت_ستشتب_ستك_هتب_ديسكونيكتال": "stcrestclient.stchttp.StcHttp.disconnectall",
    "ستكريستكلينت_ستشتب_ستك_هتب_ستارتيد": "stcrestclient.stchttp.StcHttp.started",
    "ستكريستكلينت_ستشتب_ستك_هتب_سجل": "stcrestclient.stchttp.StcHttp.log",
    "ستكريستكلينت_ستشتب_ستك_هتب_سيرفير_معلومات": "stcrestclient.stchttp.StcHttp.server_info",
    "ستكريستكلينت_ستشتب_ستك_هتب_سيستيم_معلومات": "stcrestclient.stchttp.StcHttp.system_info",
    "ستكريستكلينت_ستشتب_ستك_هتب_سيسيون_معلومات": "stcrestclient.stchttp.StcHttp.session_info",
    "ستكريستكلينت_ستشتب_ستك_هتب_سيسيون_ورلس": "stcrestclient.stchttp.StcHttp.session_urls",
    "ستكريستكلينت_ستشتب_ستك_هتب_سيسيون_يد": "stcrestclient.stchttp.StcHttp.session_id",
    "ستكريستكلينت_ستشتب_ستك_هتب_سيسيونس": "stcrestclient.stchttp.StcHttp.sessions",
    "ستكريستكلينت_ستشتب_ستك_هتب_ضبط_مهلة": "stcrestclient.stchttp.StcHttp.set_timeout",
    "ستكريستكلينت_ستشتب_ستك_هتب_فيليس": "stcrestclient.stchttp.StcHttp.files",
    "ستكريستكلينت_ستشتب_ستك_هتب_كريتيكس": "stcrestclient.stchttp.StcHttp.createx",
    "ستكريستكلينت_ستشتب_ستك_هتب_كونيكت": "stcrestclient.stchttp.StcHttp.connect",
    "ستكريستكلينت_ستشتب_ستك_هتب_كونيكتال": "stcrestclient.stchttp.StcHttp.connectall",
    "ستكريستكلينت_ستشتب_ستك_هتب_كونيكتيونس": "stcrestclient.stchttp.StcHttp.connections",
    "ستكريستكلينت_ستشتب_ستك_هتب_ملف_ورلس": "stcrestclient.stchttp.StcHttp.file_urls",
    "ستكريستكلينت_ستشتب_ستك_هتب_مهلة": "stcrestclient.stchttp.StcHttp.timeout",
    "ستكريستكلينت_ستشتب_ستك_هتب_نهاية_سيسيون": "stcrestclient.stchttp.StcHttp.end_session",
    "ستكريستكلينت_ستشتب_ستك_هتب_هل_كونيكتيد": "stcrestclient.stchttp.StcHttp.is_connected",
    "ستكريستكلينت_ستشتب_ستك_هتب_هيلب": "stcrestclient.stchttp.StcHttp.help",
    "ستكريستكلينت_ستشتب_ستك_هتب_وبلود": "stcrestclient.stchttp.StcHttp.upload",
    "ستكريستكلينت_ستشتب_ستك_هتب_يملك_بولك_وبس": "stcrestclient.stchttp.StcHttp.has_bulk_ops",
    "ستكريستكلينت_ستشتب_ستك_هتب_ينابل_ديبوج_برينت": "stcrestclient.stchttp.StcHttp.enable_debug_print",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست": "stcrestclient.stcpythonrest.StcPythonRest",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_إعداد": "stcrestclient.stcpythonrest.StcPythonRest.config",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_إنشاء": "stcrestclient.stcpythonrest.StcPythonRest.create",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_ابلي": "stcrestclient.stcpythonrest.StcPythonRest.apply",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_احذف": "stcrestclient.stcpythonrest.StcPythonRest.delete",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_انتظار_ونتيل_كومبليت": "stcrestclient.stcpythonrest.StcPythonRest.waitUntilComplete",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_بيرفورم": "stcrestclient.stcpythonrest.StcPythonRest.perform",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_جديد_سيسيون": "stcrestclient.stcpythonrest.StcPythonRest.new_session",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_جلب": "stcrestclient.stcpythonrest.StcPythonRest.get",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_ديسكونيكت": "stcrestclient.stcpythonrest.StcPythonRest.disconnect",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_ريسيرف": "stcrestclient.stcpythonrest.StcPythonRest.reserve",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_ريليس": "stcrestclient.stcpythonrest.StcPythonRest.release",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_سجل": "stcrestclient.stcpythonrest.StcPythonRest.log",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_سوبسكريب": "stcrestclient.stcpythonrest.StcPythonRest.subscribe",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_كونيكت": "stcrestclient.stcpythonrest.StcPythonRest.connect",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_نوم": "stcrestclient.stcpythonrest.StcPythonRest.sleep",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_هيلب": "stcrestclient.stcpythonrest.StcPythonRest.help",
    "ستكريستكلينت_ستكبيثونريست_ستك_بيثون_ريست_ونسوبسكريب": "stcrestclient.stcpythonrest.StcPythonRest.unsubscribe",
    "ستكريستكلينت_سيستيمينفو_ستك_سيستيم_معلومات": "stcrestclient.systeminfo.stc_system_info",
    "ستكريستكلينت_سيستيمينفو_مين": "stcrestclient.systeminfo.main",
    "ستكريستكلينت_يوناوث_يون_اوث": "stcrestclient.aionauth.AionAuth",
    "ستكريستكلينت_يوناوث_يون_اوث_جلب_افتراضي_ورج": "stcrestclient.aionauth.AionAuth.get_default_org",
    "ستكريستكلينت_يوناوث_يون_اوث_جلب_ستكابي_يندبوينت": "stcrestclient.aionauth.AionAuth.get_stcapi_endpoint",
    "ستكريستكلينت_يوناوث_يون_اوث_ريفريش": "stcrestclient.aionauth.AionAuth.refresh",
    "ستكريستكلينت_يوناوث_يون_اوث_لوجين": "stcrestclient.aionauth.AionAuth.login",
    "ستكريستكلينت_يوناوث_يون_اوث_نيدس_ريفريش": "stcrestclient.aionauth.AionAuth.needs_refresh",
    "ستكريستكلينت_يوناوث_يون_خطأ": "stcrestclient.aionauth.AionError",
    "ستكريستكلينت_يونستشتب_يون_ستك_هتب": "stcrestclient.aionstchttp.AionStcHttp",
}

STCRESTCLIENT_CONSTS = {
    "ستكريستكلينت_ستشتب_HTTPS_افتراضي_PORT": "stcrestclient.stchttp.HTTPS_DEFAULT_PORT",
    "ستكريستكلينت_ستشتب_HTTP_افتراضي_PORT": "stcrestclient.stchttp.HTTP_DEFAULT_PORT",
}

IMPORT_MODULES = ['stcrestclient', 'stcrestclient.aionauth', 'stcrestclient.aionstchttp', 'stcrestclient.resthttp', 'stcrestclient.stchttp', 'stcrestclient.stcpythonrest', 'stcrestclient.systeminfo', 'stcrestclient.tccsh']
IMPORT_CHECK = r"(?<![\w.])(?:stcrestclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STCRESTCLIENT_HELP = [
    "# stcrestclient - مكتبة stcrestclient للغة APL",
]

_STCRESTCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stcrestclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STCRESTCLIENT_CONSTS:
        return STCRESTCLIENT_CONSTS[word]
    if word in STCRESTCLIENT_FUNCS:
        return STCRESTCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STCRESTCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STCRESTCLIENT_TOKEN.sub(_stcrestclient_replace, text)
