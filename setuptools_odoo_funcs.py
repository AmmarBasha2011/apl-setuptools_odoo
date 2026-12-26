"""مولّد تلقائياً — مكتبة setuptools_odoo لـ APL.

مكتبة setuptools_odoo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية setuptools_odoo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SETUPTOOLS_ODOO_FUNCS = {
    "مكتبة_جلب_ريكويريمينتس_مين": "setuptools_odoo.get_requirements.main",
    "مكتبة_جيت_بوستفيرسيون_اقرأ_مانيفيست_فروم_شا": "setuptools_odoo.git_postversion.read_manifest_from_sha",
    "مكتبة_جيت_بوستفيرسيون_جلب_جيت_بوستفيرسيون": "setuptools_odoo.git_postversion.get_git_postversion",
    "مكتبة_جيت_بوستفيرسيون_جلب_جيت_روت": "setuptools_odoo.git_postversion.get_git_root",
    "مكتبة_جيت_بوستفيرسيون_جلب_جيت_ونكوميتيد": "setuptools_odoo.git_postversion.get_git_uncommitted",
    "مكتبة_جيت_بوستفيرسيون_جيت_سجل_مكرر": "setuptools_odoo.git_postversion.git_log_iterator",
    "مكتبة_جيت_بوستفيرسيون_هل_جيت_كونتروليد": "setuptools_odoo.git_postversion.is_git_controlled",
    "مكتبة_سيتوب_كيوردس_ودو_ادون": "setuptools_odoo.setup_keywords.odoo_addon",
    "مكتبة_سيتوب_كيوردس_ودو_ادونس": "setuptools_odoo.setup_keywords.odoo_addons",
    "مكتبة_كور_بريبار_ودو_ادون": "setuptools_odoo.core.prepare_odoo_addon",
    "مكتبة_كور_بريبار_ودو_ادونس": "setuptools_odoo.core.prepare_odoo_addons",
    "مكتبة_كور_جلب_ادون_سيتوبتولس_كيوردس": "setuptools_odoo.core.get_addon_setuptools_keywords",
    "مكتبة_كور_جلب_ادون_ميتاداتا": "setuptools_odoo.core.get_addon_metadata",
    "مكتبة_كور_جلب_ينستال_ريكويريس_ودو_ادون": "setuptools_odoo.core.get_install_requires_odoo_addon",
    "مكتبة_كور_جلب_ينستال_ريكويريس_ودو_ادونس": "setuptools_odoo.core.get_install_requires_odoo_addons",
    "مكتبة_كور_ماك_بكج_اسم": "setuptools_odoo.core.make_pkg_name",
    "مكتبة_كور_ماك_بكج_ريكويريمينت": "setuptools_odoo.core.make_pkg_requirement",
    "مكتبة_كور_ماك_بكج_ريكويريمينت_فروم_ادون_اسم": "setuptools_odoo.core.make_pkg_requirement_from_addon_name",
    "مكتبة_كوماندس_كومبات_يديتابل_وهيل": "setuptools_odoo.commands.compat_editable_wheel",
    "مكتبة_كوماندس_كومبات_يديتابل_وهيل_ينيتياليز_خيارات": "setuptools_odoo.commands.compat_editable_wheel.initialize_options",
    "مكتبة_ماك_افتراضي_سيتوب_تشيك_سيتوب_دير_هل_جيت_كلين": "setuptools_odoo.make_default_setup.check_setup_dir_is_git_clean",
    "مكتبة_ماك_افتراضي_سيتوب_جلب_التالي_فيرسيون": "setuptools_odoo.make_default_setup.get_next_version",
    "مكتبة_ماك_افتراضي_سيتوب_كلين_سيتوب_ادونس_دير": "setuptools_odoo.make_default_setup.clean_setup_addons_dir",
    "مكتبة_ماك_افتراضي_سيتوب_ماك_افتراضي_سيتوب_ادون": "setuptools_odoo.make_default_setup.make_default_setup_addon",
    "مكتبة_ماك_افتراضي_سيتوب_ماك_افتراضي_سيتوب_ادونس_دير": "setuptools_odoo.make_default_setup.make_default_setup_addons_dir",
    "مكتبة_ماك_افتراضي_سيتوب_ماك_افتراضي_سيتوب_كوميت_فيليس": "setuptools_odoo.make_default_setup.make_default_setup_commit_files",
    "مكتبة_ماك_افتراضي_سيتوب_ماك_افتراضي_ميتا_باكاج": "setuptools_odoo.make_default_setup.make_default_meta_package",
    "مكتبة_ماك_افتراضي_سيتوب_ماك_نس_بكج_ديرس": "setuptools_odoo.make_default_setup.make_ns_pkg_dirs",
    "مكتبة_ماك_افتراضي_سيتوب_مين": "setuptools_odoo.make_default_setup.main",
    "مكتبة_مانيفيست_اقرأ_مانيفيست": "setuptools_odoo.manifest.read_manifest",
    "مكتبة_مانيفيست_بارس_مانيفيست": "setuptools_odoo.manifest.parse_manifest",
    "مكتبة_مانيفيست_جلب_مانيفيست_مسار": "setuptools_odoo.manifest.get_manifest_path",
    "مكتبة_مانيفيست_نو_مانيفيست_فاوند": "setuptools_odoo.manifest.NoManifestFound",
    "مكتبة_مانيفيست_هل_ينستالابل_ادون": "setuptools_odoo.manifest.is_installable_addon",
}

SETUPTOOLS_ODOO_CONSTS = {
    "مكتبة_جلب_ريكويريمينتس_ستراتيجي_NONE": "setuptools_odoo.get_requirements.STRATEGY_NONE",
    "مكتبة_جيت_بوستفيرسيون_ستراتيجي_99_DEVN": "setuptools_odoo.git_postversion.STRATEGY_99_DEVN",
    "مكتبة_جيت_بوستفيرسيون_ستراتيجي_DOT_N": "setuptools_odoo.git_postversion.STRATEGY_DOT_N",
    "مكتبة_جيت_بوستفيرسيون_ستراتيجي_NONE": "setuptools_odoo.git_postversion.STRATEGY_NONE",
    "مكتبة_جيت_بوستفيرسيون_ستراتيجي_P1_DEVN": "setuptools_odoo.git_postversion.STRATEGY_P1_DEVN",
    "مكتبة_كور_ستراتيجي_99_DEVN": "setuptools_odoo.core.STRATEGY_99_DEVN",
    "مكتبة_كور_ستراتيجي_DOT_N": "setuptools_odoo.core.STRATEGY_DOT_N",
    "مكتبة_كور_ستراتيجي_P1_DEVN": "setuptools_odoo.core.STRATEGY_P1_DEVN",
    "مكتبة_ماك_افتراضي_سيتوب_NS_INIT_PY": "setuptools_odoo.make_default_setup.NS_INIT_PY",
    "مكتبة_ماك_افتراضي_سيتوب_SETUP_CFG_ونيفيرسال": "setuptools_odoo.make_default_setup.SETUP_CFG_UNIVERSAL",
    "مكتبة_ماك_افتراضي_سيتوب_SETUP_PY": "setuptools_odoo.make_default_setup.SETUP_PY",
    "مكتبة_ماك_افتراضي_سيتوب_SETUP_PY_ميتاباكاج": "setuptools_odoo.make_default_setup.SETUP_PY_METAPACKAGE",
    "مكتبة_ماك_افتراضي_سيتوب_ريدم": "setuptools_odoo.make_default_setup.README",
    "مكتبة_ماك_افتراضي_سيتوب_ميتاباكاج_SETUP_DIR": "setuptools_odoo.make_default_setup.METAPACKAGE_SETUP_DIR",
    "مكتبة_ماك_افتراضي_سيتوب_يجنور": "setuptools_odoo.make_default_setup.IGNORE",
    "مكتبة_ماك_افتراضي_سيتوب_يجنور_فيلينام": "setuptools_odoo.make_default_setup.IGNORE_FILENAME",
}

IMPORT_MODULES = ['setuptools_odoo', 'setuptools_odoo.commands', 'setuptools_odoo.core', 'setuptools_odoo.get_requirements', 'setuptools_odoo.git_postversion', 'setuptools_odoo.make_default_setup', 'setuptools_odoo.manifest', 'setuptools_odoo.setup_keywords']
IMPORT_CHECK = r"(?<![\w.])(?:setuptools_odoo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SETUPTOOLS_ODOO_HELP = [
    "# setuptools_odoo - مكتبة setuptools_odoo للغة APL",
]

_SETUPTOOLS_ODOO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _setuptools_odoo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SETUPTOOLS_ODOO_CONSTS:
        return SETUPTOOLS_ODOO_CONSTS[word]
    if word in SETUPTOOLS_ODOO_FUNCS:
        return SETUPTOOLS_ODOO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SETUPTOOLS_ODOO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SETUPTOOLS_ODOO_TOKEN.sub(_setuptools_odoo_replace, text)
