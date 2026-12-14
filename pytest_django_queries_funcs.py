"""مولّد تلقائياً — مكتبة pytest_django_queries لـ APL.

مكتبة pytest_django_queries للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_django_queries، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_DJANGO_QUERIES_FUNCS = {
    "بيتيست_دجانجو_كويريس_بلوجين_أضف_ينتري": "pytest_django_queries.plugin.add_entry",
    "بيتيست_دجانجو_كويريس_بلوجين_بيتيست_ادوبتيون": "pytest_django_queries.plugin.pytest_addoption",
    "بيتيست_دجانجو_كويريس_بلوجين_بيتيست_حمّل_ينيتيال_كونفتيستس": "pytest_django_queries.plugin.pytest_load_initial_conftests",
    "بيتيست_دجانجو_كويريس_بلوجين_بيتيست_كونفيجور": "pytest_django_queries.plugin.pytest_configure",
    "بيتيست_دجانجو_كويريس_بلوجين_بيتيست_كونفيجور_نود": "pytest_django_queries.plugin.pytest_configure_node",
    "بيتيست_دجانجو_كويريس_بلوجين_بيتيست_ونكونفيجور": "pytest_django_queries.plugin.pytest_unconfigure",
    "بيتيست_دجانجو_كويريس_بلوجين_جلب_شاريد_ديريكتوري": "pytest_django_queries.plugin.get_shared_directory",
    "بيتيست_دجانجو_كويريس_بلوجين_جلب_وركير_ينبوت": "pytest_django_queries.plugin.get_worker_input",
    "بيتيست_دجانجو_كويريس_بلوجين_جلب_وركيريد": "pytest_django_queries.plugin.get_workerid",
    "بيتيست_دجانجو_كويريس_بلوجين_ساف_ريسولتس_إلى_جسون": "pytest_django_queries.plugin.save_results_to_json",
    "بيتيست_دجانجو_كويريس_بلوجين_هل_وركير": "pytest_django_queries.plugin.is_worker",
    "بيتيست_دجانجو_كويريس_تابليس_برينت_ينتريس": "pytest_django_queries.tables.print_entries",
    "بيتيست_دجانجو_كويريس_تابليس_ينتريس_إلى_هتمل": "pytest_django_queries.tables.entries_to_html",
    "بيتيست_دجانجو_كويريس_ديف_جلب_هيدير_رو": "pytest_django_queries.diff.get_header_row",
    "بيتيست_دجانجو_كويريس_ديف_ديف_تشارس": "pytest_django_queries.diff.DiffChars",
    "بيتيست_دجانجو_كويريس_ديف_ديف_تشارس_كونفيرت": "pytest_django_queries.diff.DiffChars.convert",
    "بيتيست_دجانجو_كويريس_ديف_ديف_جينيراتور": "pytest_django_queries.diff.DiffGenerator",
    "بيتيست_دجانجو_كويريس_ديف_سينجل_ينتري_كومباريسون": "pytest_django_queries.diff.SingleEntryComparison",
    "بيتيست_دجانجو_كويريس_ديف_سينجل_ينتري_كومباريسون_إلى_نص": "pytest_django_queries.diff.SingleEntryComparison.to_string",
    "بيتيست_دجانجو_كويريس_ديف_ينتري_رو": "pytest_django_queries.diff.entry_row",
    "بيتيست_دجانجو_كويريس_فيلتيرس_فورمات_ونديرسكور_اسم_إلى_هومان": "pytest_django_queries.filters.format_underscore_name_to_human",
    "بيتيست_دجانجو_كويريس_كلي_جسون_ريبورت_ملف_بارام_نوع": "pytest_django_queries.cli.JsonReportFileParamType",
    "بيتيست_دجانجو_كويريس_كلي_جسون_ريبورت_ملف_بارام_نوع_كونفيرت": "pytest_django_queries.cli.JsonReportFileParamType.convert",
    "بيتيست_دجانجو_كويريس_كلي_جينجا_2_تيمبلات_ملف": "pytest_django_queries.cli.Jinja2TemplateFile",
    "بيتيست_دجانجو_كويريس_كلي_جينجا_2_تيمبلات_ملف_كونفيرت": "pytest_django_queries.cli.Jinja2TemplateFile.convert",
    "بيتيست_دجانجو_كويريس_وتيلس_إنشاء_باكوب": "pytest_django_queries.utils.create_backup",
    "بيتيست_دجانجو_كويريس_وتيلس_اسيرت_نوع": "pytest_django_queries.utils.assert_type",
    "بيتيست_دجانجو_كويريس_وتيلس_ريس_خطأ": "pytest_django_queries.utils.raise_error",
    "بيتيست_دجانجو_كويريس_ينتري_تكرار_ينتريس": "pytest_django_queries.entry.iter_entries",
    "بيتيست_دجانجو_كويريس_ينتري_سطّح_ينتريس": "pytest_django_queries.entry.flatten_entries",
    "بيتيست_دجانجو_كويريس_ينتري_ينتري": "pytest_django_queries.entry.Entry",
}

PYTEST_DJANGO_QUERIES_CONSTS = {
    "بيتيست_دجانجو_كويريس_بلوجين_افتراضي_OLD_نتيجة_فيلينام": "pytest_django_queries.plugin.DEFAULT_OLD_RESULT_FILENAME",
    "بيتيست_دجانجو_كويريس_بلوجين_افتراضي_نتيجة_فيلينام": "pytest_django_queries.plugin.DEFAULT_RESULT_FILENAME",
    "بيتيست_دجانجو_كويريس_بلوجين_بيتيست_QUERY_COUNT_فيكستور_NAME": "pytest_django_queries.plugin.PYTEST_QUERY_COUNT_FIXTURE_NAME",
    "بيتيست_دجانجو_كويريس_بلوجين_بيتيست_QUERY_COUNT_ماركير": "pytest_django_queries.plugin.PYTEST_QUERY_COUNT_MARKER",
    "بيتيست_دجانجو_كويريس_ديف_ديف_تشارس_بوسيتيف": "pytest_django_queries.diff.DiffChars.POSITIVE",
    "بيتيست_دجانجو_كويريس_ديف_ديف_تشارس_نيجاتيف": "pytest_django_queries.diff.DiffChars.NEGATIVE",
    "بيتيست_دجانجو_كويريس_ديف_ديف_تشارس_نيوترال": "pytest_django_queries.diff.DiffChars.NEUTRAL",
    "بيتيست_دجانجو_كويريس_كلي_HERE": "pytest_django_queries.cli.HERE",
    "بيتيست_دجانجو_كويريس_كلي_افتراضي_HTML_SAVE_PATH": "pytest_django_queries.cli.DEFAULT_HTML_SAVE_PATH",
    "بيتيست_دجانجو_كويريس_كلي_افتراضي_OLD_نتيجة_فيلينام": "pytest_django_queries.cli.DEFAULT_OLD_RESULT_FILENAME",
    "بيتيست_دجانجو_كويريس_كلي_افتراضي_تيمبلات_PATH": "pytest_django_queries.cli.DEFAULT_TEMPLATE_PATH",
    "بيتيست_دجانجو_كويريس_كلي_افتراضي_نتيجة_فيلينام": "pytest_django_queries.cli.DEFAULT_RESULT_FILENAME",
}

IMPORT_MODULES = ['pytest_django_queries', 'pytest_django_queries.cli', 'pytest_django_queries.diff', 'pytest_django_queries.entry', 'pytest_django_queries.filters', 'pytest_django_queries.plugin', 'pytest_django_queries.tables', 'pytest_django_queries.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_django_queries)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_DJANGO_QUERIES_HELP = [
    "# pytest_django_queries - مكتبة pytest_django_queries للغة APL",
]

_PYTEST_DJANGO_QUERIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_django_queries_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_DJANGO_QUERIES_CONSTS:
        return PYTEST_DJANGO_QUERIES_CONSTS[word]
    if word in PYTEST_DJANGO_QUERIES_FUNCS:
        return PYTEST_DJANGO_QUERIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_DJANGO_QUERIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_DJANGO_QUERIES_TOKEN.sub(_pytest_django_queries_replace, text)
