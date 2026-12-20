"""مولّد تلقائياً — مكتبة plantumlcli لـ APL.

مكتبة plantumlcli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plantumlcli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLANTUMLCLI_FUNCS = {
    "بلانت_يومل_سي_إل_آي_دونلود_أساس_جلب_بلانتومل_جار_ملف": "plantumlcli.download.base.get_plantuml_jar_file",
    "بلانت_يومل_سي_إل_آي_دونلود_أساس_جلب_بلانتومل_جار_ورل": "plantumlcli.download.base.get_plantuml_jar_url",
    "بلانت_يومل_سي_إل_آي_دونلود_أساس_دونلود_بلانتومل_جار_ملف": "plantumlcli.download.base.download_plantuml_jar_file",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل": "plantumlcli.models.base.Plantuml",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_اوتولود": "plantumlcli.models.base.Plantuml.autoload",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_تشيك": "plantumlcli.models.base.Plantuml.check",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_تيست": "plantumlcli.models.base.Plantuml.test",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_ريساورك_نوع": "plantumlcli.models.base.PlantumlResourceType",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_ريساورك_نوع_حمّل": "plantumlcli.models.base.PlantumlResourceType.load",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_فرّغ": "plantumlcli.models.base.Plantuml.dump",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_فرّغ_بيناري": "plantumlcli.models.base.Plantuml.dump_binary",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_فرّغ_تكست": "plantumlcli.models.base.Plantuml.dump_txt",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_نوع": "plantumlcli.models.base.PlantumlType",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_تري_بلانتومل": "plantumlcli.models.base.try_plantuml",
    "بلانت_يومل_سي_إل_آي_موديلس_ريموت_جد_بلانتومل_هوست": "plantumlcli.models.remote.find_plantuml_host",
    "بلانت_يومل_سي_إل_آي_موديلس_ريموت_جد_بلانتومل_هوست_فروم_ينف": "plantumlcli.models.remote.find_plantuml_host_from_env",
    "بلانت_يومل_سي_إل_آي_موديلس_ريموت_ريموت_بلانتومل": "plantumlcli.models.remote.RemotePlantuml",
    "بلانت_يومل_سي_إل_آي_موديلس_ريموت_ريموت_بلانتومل_اوتولود": "plantumlcli.models.remote.RemotePlantuml.autoload",
    "بلانت_يومل_سي_إل_آي_موديلس_ريموت_ريموت_بلانتومل_جلب_هوميباج_ورل": "plantumlcli.models.remote.RemotePlantuml.get_homepage_url",
    "بلانت_يومل_سي_إل_آي_موديلس_ريموت_ريموت_بلانتومل_جلب_ورل": "plantumlcli.models.remote.RemotePlantuml.get_url",
    "بلانت_يومل_سي_إل_آي_موديلس_لوكال_جد_بلانتومل": "plantumlcli.models.local.find_plantuml",
    "بلانت_يومل_سي_إل_آي_موديلس_لوكال_جد_بلانتومل_فروم_ينف": "plantumlcli.models.local.find_plantuml_from_env",
    "بلانت_يومل_سي_إل_آي_موديلس_لوكال_جد_جافا": "plantumlcli.models.local.find_java",
    "بلانت_يومل_سي_إل_آي_موديلس_لوكال_جد_جافا_فروم_ينف": "plantumlcli.models.local.find_java_from_env",
    "بلانت_يومل_سي_إل_آي_موديلس_لوكال_لوكال_بلانتومل": "plantumlcli.models.local.LocalPlantuml",
    "بلانت_يومل_سي_إل_آي_موديلس_لوكال_لوكال_بلانتومل_اوتولود": "plantumlcli.models.local.LocalPlantuml.autoload",
    "بلانت_يومل_سي_إل_آي_موديلس_لوكال_لوكال_بلانتومل_يكسيكوت_خطأ": "plantumlcli.models.local.LocalPlantumlExecuteError",
    "بلانت_يومل_سي_إل_آي_وتيلس_دونلود_دونلود_ملف": "plantumlcli.utils.download.download_file",
    "بلانت_يومل_سي_إل_آي_وتيلس_سيسيون_جلب_ريكويستس_سيسيون": "plantumlcli.utils.session.get_requests_session",
    "بلانت_يومل_سي_إل_آي_وتيلس_سيسيون_جلب_عشوائي_وا": "plantumlcli.utils.session.get_random_ua",
    "بلانت_يومل_سي_إل_آي_وتيلس_سيسيون_مهلة_HTTP_ادابتير": "plantumlcli.utils.session.TimeoutHTTPAdapter",
    "بلانت_يومل_سي_إل_آي_وتيلس_سيسيون_مهلة_HTTP_ادابتير_سيند": "plantumlcli.utils.session.TimeoutHTTPAdapter.send",
    "بلانت_يومل_سي_إل_آي_وتيلس_فونكتيون_كل_فونك": "plantumlcli.utils.function.all_func",
    "بلانت_يومل_سي_إل_آي_وتيلس_كونكورينت_لينير_بروسيس": "plantumlcli.utils.concurrent.linear_process",
    "بلانت_يومل_سي_إل_آي_وتيلس_مزخرف_تشيك_فونك": "plantumlcli.utils.decorator.check_func",
    "بلانت_يومل_سي_إل_آي_وتيلس_مزخرف_تيمينج_فونك": "plantumlcli.utils.decorator.timing_func",
    "بلانت_يومل_سي_إل_آي_وتيلس_ملف_حمّل_بيناري_ملف": "plantumlcli.utils.file.load_binary_file",
    "بلانت_يومل_سي_إل_آي_وتيلس_ملف_حمّل_نص_ملف": "plantumlcli.utils.file.load_text_file",
    "بلانت_يومل_سي_إل_آي_وتيلس_ملف_ساف_بيناري_ملف": "plantumlcli.utils.file.save_binary_file",
    "بلانت_يومل_سي_إل_آي_وتيلس_ملف_ساف_نص_ملف": "plantumlcli.utils.file.save_text_file",
    "بلانت_يومل_سي_إل_آي_وتيلس_ينكودينج_اوتو_ديكود": "plantumlcli.utils.encoding.auto_decode",
    "بلانت_يومل_سي_إل_آي_ينتري_جينيرال_بروسيس_بلانتومل": "plantumlcli.entry.general.process_plantuml",
    "بلانت_يومل_سي_إل_آي_ينتري_جينيرال_برينت_تشيك_معلومات": "plantumlcli.entry.general.print_check_info",
    "بلانت_يومل_سي_إل_آي_ينتري_جينيرال_برينت_داوبل_تشيك_معلومات": "plantumlcli.entry.general.print_double_check_info",
    "بلانت_يومل_سي_إل_آي_ينتري_جينيرال_برينت_نص_جراف": "plantumlcli.entry.general.print_text_graph",
    "بلانت_يومل_سي_إل_آي_ينتري_جينيرال_بلانتومل_تشيك_نوع": "plantumlcli.entry.general.PlantumlCheckType",
    "بلانت_يومل_سي_إل_آي_ينتري_ريموت_برينت_ريموت_تشيك_معلومات": "plantumlcli.entry.remote.print_remote_check_info",
    "بلانت_يومل_سي_إل_آي_ينتري_ريموت_برينت_هوميباج_ورل": "plantumlcli.entry.remote.print_homepage_url",
    "بلانت_يومل_سي_إل_آي_ينتري_ريموت_برينت_ورل": "plantumlcli.entry.remote.print_url",
    "بلانت_يومل_سي_إل_آي_ينتري_لوكال_برينت_لوكال_تشيك_معلومات": "plantumlcli.entry.local.print_local_check_info",
}

PLANTUMLCLI_CONSTS = {
    "بلانت_يومل_سي_إل_آي_دونلود_أساس_بلانتومل_CACHE_DIR": "plantumlcli.download.base.PLANTUML_CACHE_DIR",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_ريساورك_نوع_EPS": "plantumlcli.models.base.PlantumlResourceType.EPS",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_ريساورك_نوع_PDF": "plantumlcli.models.base.PlantumlResourceType.PDF",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_ريساورك_نوع_PNG": "plantumlcli.models.base.PlantumlResourceType.PNG",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_ريساورك_نوع_SVG": "plantumlcli.models.base.PlantumlResourceType.SVG",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_ريساورك_نوع_TXT": "plantumlcli.models.base.PlantumlResourceType.TXT",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_نوع_LOCAL": "plantumlcli.models.base.PlantumlType.LOCAL",
    "بلانت_يومل_سي_إل_آي_موديلس_أساس_بلانتومل_نوع_ريموت": "plantumlcli.models.base.PlantumlType.REMOTE",
    "بلانت_يومل_سي_إل_آي_موديلس_ريموت_بلانتومل_HOST_ENV": "plantumlcli.models.remote.PLANTUML_HOST_ENV",
    "بلانت_يومل_سي_إل_آي_موديلس_ريموت_وفيسيال_بلانتومل_HOST": "plantumlcli.models.remote.OFFICIAL_PLANTUML_HOST",
    "بلانت_يومل_سي_إل_آي_موديلس_لوكال_بلانتومل_JAR_ENV": "plantumlcli.models.local.PLANTUML_JAR_ENV",
    "بلانت_يومل_سي_إل_آي_وتيلس_سيسيون_افتراضي_مهلة": "plantumlcli.utils.session.DEFAULT_TIMEOUT",
    "بلانت_يومل_سي_إل_آي_وتيلس_كونكورينت_ALL_كومبليتيد": "plantumlcli.utils.concurrent.ALL_COMPLETED",
    "بلانت_يومل_سي_إل_آي_ينتري_جينيرال_بلانتومل_تشيك_نوع_BOTH": "plantumlcli.entry.general.PlantumlCheckType.BOTH",
    "بلانت_يومل_سي_إل_آي_ينتري_جينيرال_بلانتومل_تشيك_نوع_LOCAL": "plantumlcli.entry.general.PlantumlCheckType.LOCAL",
    "بلانت_يومل_سي_إل_آي_ينتري_جينيرال_بلانتومل_تشيك_نوع_ريموت": "plantumlcli.entry.general.PlantumlCheckType.REMOTE",
}

IMPORT_MODULES = ['plantumlcli', 'plantumlcli.download.base', 'plantumlcli.entry.cli', 'plantumlcli.entry.general', 'plantumlcli.entry.local', 'plantumlcli.entry.remote', 'plantumlcli.models.base', 'plantumlcli.models.local', 'plantumlcli.models.remote', 'plantumlcli.utils.concurrent', 'plantumlcli.utils.decorator', 'plantumlcli.utils.download', 'plantumlcli.utils.encoding', 'plantumlcli.utils.execute', 'plantumlcli.utils.file', 'plantumlcli.utils.function', 'plantumlcli.utils.session']
IMPORT_CHECK = r"(?<![\w.])(?:plantumlcli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLANTUMLCLI_HELP = [
    "# plantumlcli - مكتبة plantumlcli للغة APL",
]

_PLANTUMLCLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plantumlcli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLANTUMLCLI_CONSTS:
        return PLANTUMLCLI_CONSTS[word]
    if word in PLANTUMLCLI_FUNCS:
        return PLANTUMLCLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLANTUMLCLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLANTUMLCLI_TOKEN.sub(_plantumlcli_replace, text)
