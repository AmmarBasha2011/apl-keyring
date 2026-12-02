# مكتبة keyring للغة APL

مخزن كلمات المرور. كلمات عربية للغة APL تلف حزمة Python الحقيقية `keyring`.

## التثبيت

```
عمار مكتبة تحميل keyring
```

أو من داخل مشروعك:

```apl
استورد keyring
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `keyring`، فلازم تكون متسطبة:

```
pip install keyring
```

## الكلمات اللي بتضيفها

**107 عنصراً عربياً** (الدوال: 107، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كي_رينغ_باكيند_جلب_كل_كيرينج` | `keyring.backend.get_all_keyring` | دالة |
| `كي_رينغ_باكيند_ستشيم_سيليكتابل` | `keyring.backend.SchemeSelectable` | دالة |
| `كي_رينغ_باكيند_كريبتير` | `keyring.backend.Crypter` | دالة |
| `كي_رينغ_باكيند_كريبتير_ديكريبت` | `keyring.backend.Crypter.decrypt` | دالة |
| `كي_رينغ_باكيند_كريبتير_ينكريبت` | `keyring.backend.Crypter.encrypt` | دالة |
| `كي_رينغ_باكيند_كيرينج_باكيند` | `keyring.backend.KeyringBackend` | دالة |
| `كي_رينغ_باكيند_كيرينج_باكيند_احذف_باسورد` | `keyring.backend.KeyringBackend.delete_password` | دالة |
| `كي_رينغ_باكيند_كيرينج_باكيند_جلب_باسورد` | `keyring.backend.KeyringBackend.get_password` | دالة |
| `كي_رينغ_باكيند_كيرينج_باكيند_جلب_فيابل_باكيندس` | `keyring.backend.KeyringBackend.get_viable_backends` | دالة |
| `كي_رينغ_باكيند_كيرينج_باكيند_جلب_كريدينتيال` | `keyring.backend.KeyringBackend.get_credential` | دالة |
| `كي_رينغ_باكيند_كيرينج_باكيند_ضبط_باسورد` | `keyring.backend.KeyringBackend.set_password` | دالة |
| `كي_رينغ_باكيند_كيرينج_باكيند_ضبط_بروبيرتيس_فروم_ينف` | `keyring.backend.KeyringBackend.set_properties_from_env` | دالة |
| `كي_رينغ_باكيند_كيرينج_باكيند_ميتا` | `keyring.backend.KeyringBackendMeta` | دالة |
| `كي_رينغ_باكيند_كيرينج_باكيند_ويث_بروبيرتيس` | `keyring.backend.KeyringBackend.with_properties` | دالة |
| `كي_رينغ_باكيند_نول_كريبتير` | `keyring.backend.NullCrypter` | دالة |
| `كي_رينغ_باكيند_نول_كريبتير_ديكريبت` | `keyring.backend.NullCrypter.decrypt` | دالة |
| `كي_رينغ_باكيند_نول_كريبتير_ينكريبت` | `keyring.backend.NullCrypter.encrypt` | دالة |
| `كي_رينغ_باكيندس_تشينير_تشينير_باكيند` | `keyring.backends.chainer.ChainerBackend` | دالة |
| `كي_رينغ_باكيندس_تشينير_تشينير_باكيند_احذف_باسورد` | `keyring.backends.chainer.ChainerBackend.delete_password` | دالة |
| `كي_رينغ_باكيندس_تشينير_تشينير_باكيند_جلب_باسورد` | `keyring.backends.chainer.ChainerBackend.get_password` | دالة |
| `كي_رينغ_باكيندس_تشينير_تشينير_باكيند_جلب_كريدينتيال` | `keyring.backends.chainer.ChainerBackend.get_credential` | دالة |
| `كي_رينغ_باكيندس_تشينير_تشينير_باكيند_ضبط_باسورد` | `keyring.backends.chainer.ChainerBackend.set_password` | دالة |
| `كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج` | `keyring.backends.SecretService.Keyring` | دالة |
| `كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_احذف_باسورد` | `keyring.backends.SecretService.Keyring.delete_password` | دالة |
| `كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_جلب_باسورد` | `keyring.backends.SecretService.Keyring.get_password` | دالة |
| `كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_جلب_بريفيريد_كوليكتيون` | `keyring.backends.SecretService.Keyring.get_preferred_collection` | دالة |
| `كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_جلب_كريدينتيال` | `keyring.backends.SecretService.Keyring.get_credential` | دالة |
| `كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_ضبط_باسورد` | `keyring.backends.SecretService.Keyring.set_password` | دالة |
| `كي_رينغ_باكيندس_سيكريت_سيرفيك_كيرينج_ونلوك` | `keyring.backends.SecretService.Keyring.unlock` | دالة |
| `كي_رينغ_باكيندس_فيل_كيرينج` | `keyring.backends.fail.Keyring` | دالة |
| `كي_رينغ_باكيندس_فيل_كيرينج_احذف_باسورد` | `keyring.backends.fail.Keyring.delete_password` | دالة |
| `كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج` | `keyring.backends.kwallet.DBusKeyring` | دالة |
| `كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_K_واليت_4` | `keyring.backends.kwallet.DBusKeyringKWallet4` | دالة |
| `كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_احذف_باسورد` | `keyring.backends.kwallet.DBusKeyring.delete_password` | دالة |
| `كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_جلب_باسورد` | `keyring.backends.kwallet.DBusKeyring.get_password` | دالة |
| `كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_جلب_كريدينتيال` | `keyring.backends.kwallet.DBusKeyring.get_credential` | دالة |
| `كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_ضبط_باسورد` | `keyring.backends.kwallet.DBusKeyring.set_password` | دالة |
| `كي_رينغ_باكيندس_كواليت_D_بوس_كيرينج_كونيكتيد` | `keyring.backends.kwallet.DBusKeyring.connected` | دالة |
| `كي_رينغ_باكيندس_ليبسيكريت_كيرينج` | `keyring.backends.libsecret.Keyring` | دالة |
| `كي_رينغ_باكيندس_ليبسيكريت_كيرينج_احذف_باسورد` | `keyring.backends.libsecret.Keyring.delete_password` | دالة |
| `كي_رينغ_باكيندس_ليبسيكريت_كيرينج_جلب_باسورد` | `keyring.backends.libsecret.Keyring.get_password` | دالة |
| `كي_رينغ_باكيندس_ليبسيكريت_كيرينج_جلب_كريدينتيال` | `keyring.backends.libsecret.Keyring.get_credential` | دالة |
| `كي_رينغ_باكيندس_ليبسيكريت_كيرينج_ضبط_باسورد` | `keyring.backends.libsecret.Keyring.set_password` | دالة |
| `كي_رينغ_باكيندس_ليبسيكريت_كيرينج_كوليكتيون` | `keyring.backends.libsecret.Keyring.collection` | دالة |
| `كي_رينغ_باكيندس_ماك_OS_كيرينج` | `keyring.backends.macOS.Keyring` | دالة |
| `كي_رينغ_باكيندس_ماك_OS_كيرينج_احذف_باسورد` | `keyring.backends.macOS.Keyring.delete_password` | دالة |
| `كي_رينغ_باكيندس_ماك_OS_كيرينج_جلب_باسورد` | `keyring.backends.macOS.Keyring.get_password` | دالة |
| `كي_رينغ_باكيندس_ماك_OS_كيرينج_ضبط_باسورد` | `keyring.backends.macOS.Keyring.set_password` | دالة |
| `كي_رينغ_باكيندس_ماك_OS_كيرينج_ويث_كيتشين` | `keyring.backends.macOS.Keyring.with_keychain` | دالة |
| `كي_رينغ_باكيندس_ماك_OS_وارن_كيتشين` | `keyring.backends.macOS.warn_keychain` | دالة |
| `كي_رينغ_باكيندس_نوافذ_بيرسيستينك` | `keyring.backends.Windows.Persistence` | دالة |
| `كي_رينغ_باكيندس_نوافذ_ديكودينج_كريدينتيال` | `keyring.backends.Windows.DecodingCredential` | دالة |
| `كي_رينغ_باكيندس_نوافذ_وين_فاولت_كيرينج` | `keyring.backends.Windows.WinVaultKeyring` | دالة |
| `كي_رينغ_باكيندس_نوافذ_وين_فاولت_كيرينج_احذف_باسورد` | `keyring.backends.Windows.WinVaultKeyring.delete_password` | دالة |
| `كي_رينغ_باكيندس_نوافذ_وين_فاولت_كيرينج_جلب_باسورد` | `keyring.backends.Windows.WinVaultKeyring.get_password` | دالة |
| `كي_رينغ_باكيندس_نوافذ_وين_فاولت_كيرينج_جلب_كريدينتيال` | `keyring.backends.Windows.WinVaultKeyring.get_credential` | دالة |
| `كي_رينغ_باكيندس_نوافذ_وين_فاولت_كيرينج_ضبط_باسورد` | `keyring.backends.Windows.WinVaultKeyring.set_password` | دالة |
| `كي_رينغ_باكيندس_نول_كيرينج` | `keyring.backends.null.Keyring` | دالة |
| `كي_رينغ_باكيندس_نول_كيرينج_احذف_باسورد` | `keyring.backends.null.Keyring.delete_password` | دالة |
| `كي_رينغ_كريدينتيالس_انونيماوس_كريدينتيال` | `keyring.credentials.AnonymousCredential` | دالة |
| `كي_رينغ_كريدينتيالس_سيمبل_كريدينتيال` | `keyring.credentials.SimpleCredential` | دالة |
| `كي_رينغ_كريدينتيالس_كريدينتيال` | `keyring.credentials.Credential` | دالة |
| `كي_رينغ_كريدينتيالس_ينفيرون_كريدينتيال` | `keyring.credentials.EnvironCredential` | دالة |
| `كي_رينغ_كلي_كوماند_سطر_تول` | `keyring.cli.CommandLineTool` | دالة |
| `كي_رينغ_كلي_كوماند_سطر_تول_باس_فروم_بيب` | `keyring.cli.CommandLineTool.pass_from_pipe` | دالة |
| `كي_رينغ_كلي_كوماند_سطر_تول_دو_جلب` | `keyring.cli.CommandLineTool.do_get` | دالة |
| `كي_رينغ_كلي_كوماند_سطر_تول_دو_ديل` | `keyring.cli.CommandLineTool.do_del` | دالة |
| `كي_رينغ_كلي_كوماند_سطر_تول_دو_ضبط` | `keyring.cli.CommandLineTool.do_set` | دالة |
| `كي_رينغ_كلي_كوماند_سطر_تول_دياجنوس` | `keyring.cli.CommandLineTool.diagnose` | دالة |
| `كي_رينغ_كلي_كوماند_سطر_تول_ستريب_آخر_نيولين` | `keyring.cli.CommandLineTool.strip_last_newline` | دالة |
| `كي_رينغ_كلي_كوماند_سطر_تول_شغّل` | `keyring.cli.CommandLineTool.run` | دالة |
| `كي_رينغ_كلي_كوماند_سطر_تول_ينبوت_باسورد` | `keyring.cli.CommandLineTool.input_password` | دالة |
| `كي_رينغ_كلي_كوماند_سطر_تول_ينفاليد_وب` | `keyring.cli.CommandLineTool.invalid_op` | دالة |
| `كي_رينغ_كلي_مين` | `keyring.cli.main` | دالة |
| `كي_رينغ_كور_احذف_باسورد` | `keyring.core.delete_password` | دالة |
| `كي_رينغ_كور_جلب_باسورد` | `keyring.core.get_password` | دالة |
| `كي_رينغ_كور_جلب_كريدينتيال` | `keyring.core.get_credential` | دالة |
| `كي_رينغ_كور_جلب_كيرينج` | `keyring.core.get_keyring` | دالة |
| `كي_رينغ_كور_حمّل_إعداد` | `keyring.core.load_config` | دالة |
| `كي_رينغ_كور_حمّل_كيرينج` | `keyring.core.load_keyring` | دالة |
| `كي_رينغ_كور_حمّل_ينف` | `keyring.core.load_env` | دالة |
| `كي_رينغ_كور_ديسابل` | `keyring.core.disable` | دالة |
| `كي_رينغ_كور_ريكومينديد` | `keyring.core.recommended` | دالة |
| `كي_رينغ_كور_ضبط_باسورد` | `keyring.core.set_password` | دالة |
| `كي_رينغ_كور_ضبط_كيرينج` | `keyring.core.set_keyring` | دالة |
| `كي_رينغ_كور_ينيت_باكيند` | `keyring.core.init_backend` | دالة |
| `كي_رينغ_كومبات_بروبيرتيس_كلاسبروبيرتي` | `keyring.compat.properties.classproperty` | دالة |
| `كي_رينغ_كومبات_بروبيرتيس_كلاسبروبيرتي_سيتير` | `keyring.compat.properties.classproperty.setter` | دالة |
| `كي_رينغ_كومبات_بروبيرتيس_نون_بيانات_بروبيرتي` | `keyring.compat.properties.NonDataProperty` | دالة |
| `كي_رينغ_كومبليتيون_أضف_كومبليتيون_نوتيك` | `keyring.completion.add_completion_notice` | دالة |
| `كي_رينغ_كومبليتيون_جلب_اكتيون` | `keyring.completion.get_action` | دالة |
| `كي_رينغ_كومبليتيون_ينستال` | `keyring.completion.install` | دالة |
| `كي_رينغ_كومبليتيون_ينستال_كومبليتيون` | `keyring.completion.install_completion` | دالة |
| `كي_رينغ_هتب_باسورد_مجر` | `keyring.http.PasswordMgr` | دالة |
| `كي_رينغ_هتب_باسورد_مجر_أضف_باسورد` | `keyring.http.PasswordMgr.add_password` | دالة |
| `كي_رينغ_هتب_باسورد_مجر_امسح_باسورد` | `keyring.http.PasswordMgr.clear_password` | دالة |
| `كي_رينغ_هتب_باسورد_مجر_جد_وسير_باسورد` | `keyring.http.PasswordMgr.find_user_password` | دالة |
| `كي_رينغ_هتب_باسورد_مجر_جلب_وسيرنام` | `keyring.http.PasswordMgr.get_username` | دالة |
| `كي_رينغ_وتيل_سوبريس_يكسيبتيونس` | `keyring.util.suppress_exceptions` | دالة |
| `كي_رينغ_يرورس_استثناء_ريسيد_كونتيكست` | `keyring.errors.ExceptionRaisedContext` | دالة |
| `كي_رينغ_يرورس_استثناء_معلومات` | `keyring.errors.ExceptionInfo` | دالة |
| `كي_رينغ_يرورس_باسورد_احذف_خطأ` | `keyring.errors.PasswordDeleteError` | دالة |
| `كي_رينغ_يرورس_باسورد_ضبط_خطأ` | `keyring.errors.PasswordSetError` | دالة |
| `كي_رينغ_يرورس_كيرينج_خطأ` | `keyring.errors.KeyringError` | دالة |
| `كي_رينغ_يرورس_كيرينج_لوكيد` | `keyring.errors.KeyringLocked` | دالة |
| `كي_رينغ_يرورس_نو_كيرينج_خطأ` | `keyring.errors.NoKeyringError` | دالة |
| `كي_رينغ_يرورس_ينيت_خطأ` | `keyring.errors.InitError` | دالة |
