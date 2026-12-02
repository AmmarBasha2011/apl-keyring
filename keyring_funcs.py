"""مولّد تلقائياً — مكتبة keyring لـ APL.

مخزن كلمات المرور.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية keyring، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KEYRING_FUNCS = {
    "كي_رينغ_باكيند_جلب_كل_كيرينج": "keyring.backend.get_all_keyring",
    "كي_رينغ_باكيند_ستشيم_سيليكتابل": "keyring.backend.SchemeSelectable",
    "كي_رينغ_باكيند_كريبتير": "keyring.backend.Crypter",
    "كي_رينغ_باكيند_كريبتير_ديكريبت": "keyring.backend.Crypter.decrypt",
    "كي_رينغ_باكيند_كريبتير_ينكريبت": "keyring.backend.Crypter.encrypt",
    "كي_رينغ_باكيند_كيرينج_باكيند": "keyring.backend.KeyringBackend",
    "كي_رينغ_باكيند_كيرينج_باكيند_احذف_باسورد": "keyring.backend.KeyringBackend.delete_password",
    "كي_رينغ_باكيند_كيرينج_باكيند_جلب_باسورد": "keyring.backend.KeyringBackend.get_password",
    "كي_رينغ_باكيند_كيرينج_باكيند_جلب_فيابل_باكيندس": "keyring.backend.KeyringBackend.get_viable_backends",
    "كي_رينغ_باكيند_كيرينج_باكيند_جلب_كريدينتيال": "keyring.backend.KeyringBackend.get_credential",
    "كي_رينغ_باكيند_كيرينج_باكيند_ضبط_باسورد": "keyring.backend.KeyringBackend.set_password",
    "كي_رينغ_باكيند_كيرينج_باكيند_ضبط_بروبيرتيس_فروم_ينف": "keyring.backend.KeyringBackend.set_properties_from_env",
    "كي_رينغ_باكيند_كيرينج_باكيند_ميتا": "keyring.backend.KeyringBackendMeta",
    "كي_رينغ_باكيند_كيرينج_باكيند_ويث_بروبيرتيس": "keyring.backend.KeyringBackend.with_properties",
    "كي_رينغ_باكيند_نول_كريبتير": "keyring.backend.NullCrypter",
    "كي_رينغ_باكيند_نول_كريبتير_ديكريبت": "keyring.backend.NullCrypter.decrypt",
    "كي_رينغ_باكيند_نول_كريبتير_ينكريبت": "keyring.backend.NullCrypter.encrypt",
    "كي_رينغ_باكيندس_تشينير_تشينير_باكيند": "keyring.backends.chainer.ChainerBackend",
    "كي_رينغ_باكيندس_تشينير_تشينير_باكيند_احذف_باسورد": "keyring.backends.chainer.ChainerBackend.delete_password",
    "كي_رينغ_باكيندس_تشينير_تشينير_باكيند_جلب_باسورد": "keyring.backends.chainer.ChainerBackend.get_password",
    "كي_رينغ_باكيندس_تشينير_تشينير_باكيند_جلب_كريدينتيال": "keyring.backends.chainer.ChainerBackend.get_credential",
    "كي_رينغ_باكيندس_تشينير_تشينير_باكيند_ضبط_باسورد": "keyring.backends.chainer.ChainerBackend.set_password",
    "كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج": "keyring.backends.SecretService.Keyring",
    "كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_احذف_باسورد": "keyring.backends.SecretService.Keyring.delete_password",
    "كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_جلب_باسورد": "keyring.backends.SecretService.Keyring.get_password",
    "كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_جلب_بريفيريد_كوليكتيون": "keyring.backends.SecretService.Keyring.get_preferred_collection",
    "كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_جلب_كريدينتيال": "keyring.backends.SecretService.Keyring.get_credential",
    "كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_ضبط_باسورد": "keyring.backends.SecretService.Keyring.set_password",
    "كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_ونلوك": "keyring.backends.SecretService.Keyring.unlock",
    "كي_رينغ_باكيندس_فيل_كيرينج": "keyring.backends.fail.Keyring",
    "كي_رينغ_باكيندس_فيل_كيرينج_احذف_باسورد": "keyring.backends.fail.Keyring.delete_password",
    "كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج": "keyring.backends.kwallet.DBusKeyring",
    "كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_K_واليت_4": "keyring.backends.kwallet.DBusKeyringKWallet4",
    "كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_احذف_باسورد": "keyring.backends.kwallet.DBusKeyring.delete_password",
    "كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_جلب_باسورد": "keyring.backends.kwallet.DBusKeyring.get_password",
    "كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_جلب_كريدينتيال": "keyring.backends.kwallet.DBusKeyring.get_credential",
    "كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_ضبط_باسورد": "keyring.backends.kwallet.DBusKeyring.set_password",
    "كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_كونيكتيد": "keyring.backends.kwallet.DBusKeyring.connected",
    "كي_رينغ_باكيندس_ليبسيكريت_كيرينج": "keyring.backends.libsecret.Keyring",
    "كي_رينغ_باكيندس_ليبسيكريت_كيرينج_احذف_باسورد": "keyring.backends.libsecret.Keyring.delete_password",
    "كي_رينغ_باكيندس_ليبسيكريت_كيرينج_جلب_باسورد": "keyring.backends.libsecret.Keyring.get_password",
    "كي_رينغ_باكيندس_ليبسيكريت_كيرينج_جلب_كريدينتيال": "keyring.backends.libsecret.Keyring.get_credential",
    "كي_رينغ_باكيندس_ليبسيكريت_كيرينج_ضبط_باسورد": "keyring.backends.libsecret.Keyring.set_password",
    "كي_رينغ_باكيندس_ليبسيكريت_كيرينج_كوليكتيون": "keyring.backends.libsecret.Keyring.collection",
    "كي_رينغ_باكيندس_ماك_OS_كيرينج": "keyring.backends.macOS.Keyring",
    "كي_رينغ_باكيندس_ماك_OS_كيرينج_احذف_باسورد": "keyring.backends.macOS.Keyring.delete_password",
    "كي_رينغ_باكيندس_ماك_OS_كيرينج_جلب_باسورد": "keyring.backends.macOS.Keyring.get_password",
    "كي_رينغ_باكيندس_ماك_OS_كيرينج_ضبط_باسورد": "keyring.backends.macOS.Keyring.set_password",
    "كي_رينغ_باكيندس_ماك_OS_كيرينج_ويث_كيتشين": "keyring.backends.macOS.Keyring.with_keychain",
    "كي_رينغ_باكيندس_ماك_OS_وارن_كيتشين": "keyring.backends.macOS.warn_keychain",
    "كي_رينغ_باكيندس_نوافذ_بيرسيستينك": "keyring.backends.Windows.Persistence",
    "كي_رينغ_باكيندس_نوافذ_ديكودينج_كريدينتيال": "keyring.backends.Windows.DecodingCredential",
    "كي_رينغ_باكيندس_نوافذ_وين_فاولت_كيرينج": "keyring.backends.Windows.WinVaultKeyring",
    "كي_رينغ_باكيندس_نوافذ_وين_فاولت_كيرينج_احذف_باسورد": "keyring.backends.Windows.WinVaultKeyring.delete_password",
    "كي_رينغ_باكيندس_نوافذ_وين_فاولت_كيرينج_جلب_باسورد": "keyring.backends.Windows.WinVaultKeyring.get_password",
    "كي_رينغ_باكيندس_نوافذ_وين_فاولت_كيرينج_جلب_كريدينتيال": "keyring.backends.Windows.WinVaultKeyring.get_credential",
    "كي_رينغ_باكيندس_نوافذ_وين_فاولت_كيرينج_ضبط_باسورد": "keyring.backends.Windows.WinVaultKeyring.set_password",
    "كي_رينغ_باكيندس_نول_كيرينج": "keyring.backends.null.Keyring",
    "كي_رينغ_باكيندس_نول_كيرينج_احذف_باسورد": "keyring.backends.null.Keyring.delete_password",
    "كي_رينغ_كريدينتيالس_انونيماوس_كريدينتيال": "keyring.credentials.AnonymousCredential",
    "كي_رينغ_كريدينتيالس_سيمبل_كريدينتيال": "keyring.credentials.SimpleCredential",
    "كي_رينغ_كريدينتيالس_كريدينتيال": "keyring.credentials.Credential",
    "كي_رينغ_كريدينتيالس_ينفيرون_كريدينتيال": "keyring.credentials.EnvironCredential",
    "كي_رينغ_كلي_كوماند_سطر_تول": "keyring.cli.CommandLineTool",
    "كي_رينغ_كلي_كوماند_سطر_تول_باس_فروم_بيب": "keyring.cli.CommandLineTool.pass_from_pipe",
    "كي_رينغ_كلي_كوماند_سطر_تول_دو_جلب": "keyring.cli.CommandLineTool.do_get",
    "كي_رينغ_كلي_كوماند_سطر_تول_دو_ديل": "keyring.cli.CommandLineTool.do_del",
    "كي_رينغ_كلي_كوماند_سطر_تول_دو_ضبط": "keyring.cli.CommandLineTool.do_set",
    "كي_رينغ_كلي_كوماند_سطر_تول_دياجنوس": "keyring.cli.CommandLineTool.diagnose",
    "كي_رينغ_كلي_كوماند_سطر_تول_ستريب_آخر_نيولين": "keyring.cli.CommandLineTool.strip_last_newline",
    "كي_رينغ_كلي_كوماند_سطر_تول_شغّل": "keyring.cli.CommandLineTool.run",
    "كي_رينغ_كلي_كوماند_سطر_تول_ينبوت_باسورد": "keyring.cli.CommandLineTool.input_password",
    "كي_رينغ_كلي_كوماند_سطر_تول_ينفاليد_وب": "keyring.cli.CommandLineTool.invalid_op",
    "كي_رينغ_كلي_مين": "keyring.cli.main",
    "كي_رينغ_كور_احذف_باسورد": "keyring.core.delete_password",
    "كي_رينغ_كور_جلب_باسورد": "keyring.core.get_password",
    "كي_رينغ_كور_جلب_كريدينتيال": "keyring.core.get_credential",
    "كي_رينغ_كور_جلب_كيرينج": "keyring.core.get_keyring",
    "كي_رينغ_كور_حمّل_إعداد": "keyring.core.load_config",
    "كي_رينغ_كور_حمّل_كيرينج": "keyring.core.load_keyring",
    "كي_رينغ_كور_حمّل_ينف": "keyring.core.load_env",
    "كي_رينغ_كور_ديسابل": "keyring.core.disable",
    "كي_رينغ_كور_ريكومينديد": "keyring.core.recommended",
    "كي_رينغ_كور_ضبط_باسورد": "keyring.core.set_password",
    "كي_رينغ_كور_ضبط_كيرينج": "keyring.core.set_keyring",
    "كي_رينغ_كور_ينيت_باكيند": "keyring.core.init_backend",
    "كي_رينغ_كومبات_بروبيرتيس_كلاسبروبيرتي": "keyring.compat.properties.classproperty",
    "كي_رينغ_كومبات_بروبيرتيس_كلاسبروبيرتي_سيتير": "keyring.compat.properties.classproperty.setter",
    "كي_رينغ_كومبات_بروبيرتيس_نون_بيانات_بروبيرتي": "keyring.compat.properties.NonDataProperty",
    "كي_رينغ_كومبليتيون_أضف_كومبليتيون_نوتيك": "keyring.completion.add_completion_notice",
    "كي_رينغ_كومبليتيون_جلب_اكتيون": "keyring.completion.get_action",
    "كي_رينغ_كومبليتيون_ينستال": "keyring.completion.install",
    "كي_رينغ_كومبليتيون_ينستال_كومبليتيون": "keyring.completion.install_completion",
    "كي_رينغ_هتب_باسورد_مجر": "keyring.http.PasswordMgr",
    "كي_رينغ_هتب_باسورد_مجر_أضف_باسورد": "keyring.http.PasswordMgr.add_password",
    "كي_رينغ_هتب_باسورد_مجر_امسح_باسورد": "keyring.http.PasswordMgr.clear_password",
    "كي_رينغ_هتب_باسورد_مجر_جد_وسير_باسورد": "keyring.http.PasswordMgr.find_user_password",
    "كي_رينغ_هتب_باسورد_مجر_جلب_وسيرنام": "keyring.http.PasswordMgr.get_username",
    "كي_رينغ_وتيل_سوبريس_يكسيبتيونس": "keyring.util.suppress_exceptions",
    "كي_رينغ_يرورس_استثناء_ريسيد_كونتيكست": "keyring.errors.ExceptionRaisedContext",
    "كي_رينغ_يرورس_استثناء_معلومات": "keyring.errors.ExceptionInfo",
    "كي_رينغ_يرورس_باسورد_احذف_خطأ": "keyring.errors.PasswordDeleteError",
    "كي_رينغ_يرورس_باسورد_ضبط_خطأ": "keyring.errors.PasswordSetError",
    "كي_رينغ_يرورس_كيرينج_خطأ": "keyring.errors.KeyringError",
    "كي_رينغ_يرورس_كيرينج_لوكيد": "keyring.errors.KeyringLocked",
    "كي_رينغ_يرورس_نو_كيرينج_خطأ": "keyring.errors.NoKeyringError",
    "كي_رينغ_يرورس_ينيت_خطأ": "keyring.errors.InitError",
}

KEYRING_CONSTS = {
}

IMPORT_MODULES = ['keyring', 'keyring.backend', 'keyring.backends.SecretService', 'keyring.backends.Windows', 'keyring.backends.chainer', 'keyring.backends.fail', 'keyring.backends.kwallet', 'keyring.backends.libsecret', 'keyring.backends.macOS', 'keyring.backends.null', 'keyring.cli', 'keyring.compat.properties', 'keyring.completion', 'keyring.core', 'keyring.credentials', 'keyring.errors', 'keyring.http', 'keyring.util']
IMPORT_CHECK = r"(?<![\w.])(?:keyring)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KEYRING_HELP = [
    "# keyring - مخزن كلمات المرور",
]

_KEYRING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _keyring_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KEYRING_CONSTS:
        return KEYRING_CONSTS[word]
    if word in KEYRING_FUNCS:
        return KEYRING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KEYRING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KEYRING_TOKEN.sub(_keyring_replace, text)
