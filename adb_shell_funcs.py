"""مولّد تلقائياً — مكتبة adb_shell لـ APL.

مكتبة adb_shell للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adb_shell، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADB_SHELL_FUNCS = {
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك": "adb_shell.adb_device.AdbDevice",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_أغلق": "adb_shell.adb_device.AdbDevice.close",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_بوش": "adb_shell.adb_device.AdbDevice.push",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_بول": "adb_shell.adb_device.AdbDevice.pull",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_تكب": "adb_shell.adb_device.AdbDeviceTcp",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_حالة": "adb_shell.adb_device.AdbDevice.stat",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_روت": "adb_shell.adb_device.AdbDevice.root",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_ريبوت": "adb_shell.adb_device.AdbDevice.reboot",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_ستريمينج_شيل": "adb_shell.adb_device.AdbDevice.streaming_shell",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_شيل": "adb_shell.adb_device.AdbDevice.shell",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_قائمة": "adb_shell.adb_device.AdbDevice.list",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_كونيكت": "adb_shell.adb_device.AdbDevice.connect",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_وسب": "adb_shell.adb_device.AdbDeviceUsb",
    "ادب_شيل_ادب_ديفيك_ادب_ديفيك_يكسيك_اوت": "adb_shell.adb_device.AdbDevice.exec_out",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك": "adb_shell.adb_device_async.AdbDeviceAsync",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك_أغلق": "adb_shell.adb_device_async.AdbDeviceAsync.close",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك_بوش": "adb_shell.adb_device_async.AdbDeviceAsync.push",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك_بول": "adb_shell.adb_device_async.AdbDeviceAsync.pull",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك_حالة": "adb_shell.adb_device_async.AdbDeviceAsync.stat",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك_روت": "adb_shell.adb_device_async.AdbDeviceAsync.root",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك_ريبوت": "adb_shell.adb_device_async.AdbDeviceAsync.reboot",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك_ستريمينج_شيل": "adb_shell.adb_device_async.AdbDeviceAsync.streaming_shell",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك_شيل": "adb_shell.adb_device_async.AdbDeviceAsync.shell",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك_قائمة": "adb_shell.adb_device_async.AdbDeviceAsync.list",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك_كونيكت": "adb_shell.adb_device_async.AdbDeviceAsync.connect",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_اسينك_يكسيك_اوت": "adb_shell.adb_device_async.AdbDeviceAsync.exec_out",
    "ادب_شيل_ادب_ديفيك_اسينك_ادب_ديفيك_تكب_اسينك": "adb_shell.adb_device_async.AdbDeviceTcpAsync",
    "ادب_شيل_ادب_ميساج_ادب_ميساج": "adb_shell.adb_message.AdbMessage",
    "ادب_شيل_ادب_ميساج_ادب_ميساج_باك": "adb_shell.adb_message.AdbMessage.pack",
    "ادب_شيل_ادب_ميساج_تشيكسوم": "adb_shell.adb_message.checksum",
    "ادب_شيل_ادب_ميساج_صحيح_إلى_كمد": "adb_shell.adb_message.int_to_cmd",
    "ادب_شيل_ادب_ميساج_ونباك": "adb_shell.adb_message.unpack",
    "ادب_شيل_اوث_سيجن_بيثونرسا_بيثون_RSA_سيجنير": "adb_shell.auth.sign_pythonrsa.PythonRSASigner",
    "ادب_شيل_اوث_سيجن_بيثونرسا_بيثون_RSA_سيجنير_جلب_بوبليك_مفتاح": "adb_shell.auth.sign_pythonrsa.PythonRSASigner.GetPublicKey",
    "ادب_شيل_اوث_سيجن_بيثونرسا_بيثون_RSA_سيجنير_سيجن": "adb_shell.auth.sign_pythonrsa.PythonRSASigner.Sign",
    "ادب_شيل_اوث_سيجن_بيثونرسا_بيثون_RSA_سيجنير_فروم_RSA_مفتاح_مسار": "adb_shell.auth.sign_pythonrsa.PythonRSASigner.FromRSAKeyPath",
    "ادب_شيل_اوث_سيجن_بيكريبتودوم_بيكريبتودوم_اوث_سيجنير": "adb_shell.auth.sign_pycryptodome.PycryptodomeAuthSigner",
    "ادب_شيل_اوث_سيجن_بيكريبتودوم_بيكريبتودوم_اوث_سيجنير_جلب_بوبليك_مفتاح": "adb_shell.auth.sign_pycryptodome.PycryptodomeAuthSigner.GetPublicKey",
    "ادب_شيل_اوث_سيجن_بيكريبتودوم_بيكريبتودوم_اوث_سيجنير_سيجن": "adb_shell.auth.sign_pycryptodome.PycryptodomeAuthSigner.Sign",
    "ادب_شيل_اوث_سيجن_كريبتوجرافي_كريبتوجرافي_سيجنير": "adb_shell.auth.sign_cryptography.CryptographySigner",
    "ادب_شيل_اوث_سيجن_كريبتوجرافي_كريبتوجرافي_سيجنير_جلب_بوبليك_مفتاح": "adb_shell.auth.sign_cryptography.CryptographySigner.GetPublicKey",
    "ادب_شيل_اوث_سيجن_كريبتوجرافي_كريبتوجرافي_سيجنير_سيجن": "adb_shell.auth.sign_cryptography.CryptographySigner.Sign",
    "ادب_شيل_اوث_كيجين_اكتب_بوبليك_كيفيل": "adb_shell.auth.keygen.write_public_keyfile",
    "ادب_شيل_اوث_كيجين_جلب_وسير_معلومات": "adb_shell.auth.keygen.get_user_info",
    "ادب_شيل_اوث_كيجين_ديكود_بوبكي": "adb_shell.auth.keygen.decode_pubkey",
    "ادب_شيل_اوث_كيجين_ديكود_بوبكي_ملف": "adb_shell.auth.keygen.decode_pubkey_file",
    "ادب_شيل_اوث_كيجين_كيجين": "adb_shell.auth.keygen.keygen",
    "ادب_شيل_اوث_كيجين_ينكود_بوبكي": "adb_shell.auth.keygen.encode_pubkey",
    "ادب_شيل_ترانسبورت_أساس_ترانسبورت_أساس_ترانسبورت": "adb_shell.transport.base_transport.BaseTransport",
    "ادب_شيل_ترانسبورت_أساس_ترانسبورت_أساس_ترانسبورت_أغلق": "adb_shell.transport.base_transport.BaseTransport.close",
    "ادب_شيل_ترانسبورت_أساس_ترانسبورت_أساس_ترانسبورت_بولك_اقرأ": "adb_shell.transport.base_transport.BaseTransport.bulk_read",
    "ادب_شيل_ترانسبورت_أساس_ترانسبورت_أساس_ترانسبورت_بولك_اكتب": "adb_shell.transport.base_transport.BaseTransport.bulk_write",
    "ادب_شيل_ترانسبورت_أساس_ترانسبورت_أساس_ترانسبورت_كونيكت": "adb_shell.transport.base_transport.BaseTransport.connect",
    "ادب_شيل_ترانسبورت_أساس_ترانسبورت_اسينك_أساس_ترانسبورت_اسينك": "adb_shell.transport.base_transport_async.BaseTransportAsync",
    "ادب_شيل_ترانسبورت_أساس_ترانسبورت_اسينك_أساس_ترانسبورت_اسينك_أغلق": "adb_shell.transport.base_transport_async.BaseTransportAsync.close",
    "ادب_شيل_ترانسبورت_أساس_ترانسبورت_اسينك_أساس_ترانسبورت_اسينك_بولك_اقرأ": "adb_shell.transport.base_transport_async.BaseTransportAsync.bulk_read",
    "ادب_شيل_ترانسبورت_أساس_ترانسبورت_اسينك_أساس_ترانسبورت_اسينك_بولك_اكتب": "adb_shell.transport.base_transport_async.BaseTransportAsync.bulk_write",
    "ادب_شيل_ترانسبورت_أساس_ترانسبورت_اسينك_أساس_ترانسبورت_اسينك_كونيكت": "adb_shell.transport.base_transport_async.BaseTransportAsync.connect",
    "ادب_شيل_ترانسبورت_تكب_ترانسبورت_اسينك_تكب_ترانسبورت_اسينك": "adb_shell.transport.tcp_transport_async.TcpTransportAsync",
    "ادب_شيل_ترانسبورت_تكب_ترانسبورت_اسينك_تكب_ترانسبورت_اسينك_أغلق": "adb_shell.transport.tcp_transport_async.TcpTransportAsync.close",
    "ادب_شيل_ترانسبورت_تكب_ترانسبورت_اسينك_تكب_ترانسبورت_اسينك_بولك_اقرأ": "adb_shell.transport.tcp_transport_async.TcpTransportAsync.bulk_read",
    "ادب_شيل_ترانسبورت_تكب_ترانسبورت_اسينك_تكب_ترانسبورت_اسينك_بولك_اكتب": "adb_shell.transport.tcp_transport_async.TcpTransportAsync.bulk_write",
    "ادب_شيل_ترانسبورت_تكب_ترانسبورت_اسينك_تكب_ترانسبورت_اسينك_كونيكت": "adb_shell.transport.tcp_transport_async.TcpTransportAsync.connect",
    "ادب_شيل_ترانسبورت_تكب_ترانسبورت_تكب_ترانسبورت": "adb_shell.transport.tcp_transport.TcpTransport",
    "ادب_شيل_ترانسبورت_تكب_ترانسبورت_تكب_ترانسبورت_أغلق": "adb_shell.transport.tcp_transport.TcpTransport.close",
    "ادب_شيل_ترانسبورت_تكب_ترانسبورت_تكب_ترانسبورت_بولك_اقرأ": "adb_shell.transport.tcp_transport.TcpTransport.bulk_read",
    "ادب_شيل_ترانسبورت_تكب_ترانسبورت_تكب_ترانسبورت_بولك_اكتب": "adb_shell.transport.tcp_transport.TcpTransport.bulk_write",
    "ادب_شيل_ترانسبورت_تكب_ترانسبورت_تكب_ترانسبورت_كونيكت": "adb_shell.transport.tcp_transport.TcpTransport.connect",
    "ادب_شيل_هيدين_هيلبيرس_جلب_بانير": "adb_shell.hidden_helpers.get_banner",
    "ادب_شيل_هيدين_هيلبيرس_جلب_فيليس_إلى_بوش": "adb_shell.hidden_helpers.get_files_to_push",
    "ادب_شيل_هيدين_هيلبيرس_ديفيك_ملف": "adb_shell.hidden_helpers.DeviceFile",
    "ادب_شيل_يكسيبتيونس_ادب_كوماند_فيلور_استثناء": "adb_shell.exceptions.AdbCommandFailureException",
    "ادب_شيل_يكسيبتيونس_ادب_كونيكتيون_خطأ": "adb_shell.exceptions.AdbConnectionError",
    "ادب_شيل_يكسيبتيونس_ادب_مهلة_خطأ": "adb_shell.exceptions.AdbTimeoutError",
    "ادب_شيل_يكسيبتيونس_بوش_فيليد_خطأ": "adb_shell.exceptions.PushFailedError",
    "ادب_شيل_يكسيبتيونس_تكب_مهلة_استثناء": "adb_shell.exceptions.TcpTimeoutException",
    "ادب_شيل_يكسيبتيونس_ديفيك_اوث_خطأ": "adb_shell.exceptions.DeviceAuthError",
    "ادب_شيل_يكسيبتيونس_ديفيك_مسار_ينفاليد_خطأ": "adb_shell.exceptions.DevicePathInvalidError",
    "ادب_شيل_يكسيبتيونس_وسب_اقرأ_فيليد_خطأ": "adb_shell.exceptions.UsbReadFailedError",
    "ادب_شيل_يكسيبتيونس_وسب_اكتب_فيليد_خطأ": "adb_shell.exceptions.UsbWriteFailedError",
    "ادب_شيل_يكسيبتيونس_وسب_ديفيك_نوت_فاوند_خطأ": "adb_shell.exceptions.UsbDeviceNotFoundError",
    "ادب_شيل_يكسيبتيونس_ينفاليد_ترانسبورت_خطأ": "adb_shell.exceptions.InvalidTransportError",
    "ادب_شيل_يكسيبتيونس_ينفاليد_تشيكسوم_خطأ": "adb_shell.exceptions.InvalidChecksumError",
    "ادب_شيل_يكسيبتيونس_ينفاليد_ريسبونس_خطأ": "adb_shell.exceptions.InvalidResponseError",
    "ادب_شيل_يكسيبتيونس_ينفاليد_كوماند_خطأ": "adb_shell.exceptions.InvalidCommandError",
}

ADB_SHELL_CONSTS = {
    "ادب_شيل_اوث_كيجين_اندرويد_بوبكي_مودولوس_SIZE": "adb_shell.auth.keygen.ANDROID_PUBKEY_MODULUS_SIZE",
    "ادب_شيل_اوث_كيجين_اندرويد_بوبكي_مودولوس_SIZE_WORDS": "adb_shell.auth.keygen.ANDROID_PUBKEY_MODULUS_SIZE_WORDS",
    "ادب_شيل_اوث_كيجين_اندرويد_رسابوبليكي_ستروكت": "adb_shell.auth.keygen.ANDROID_RSAPUBLICKEY_STRUCT",
    "ادب_شيل_كونستانتس_AUTH": "adb_shell.constants.AUTH",
    "ادب_شيل_كونستانتس_AUTH_TOKEN": "adb_shell.constants.AUTH_TOKEN",
    "ادب_شيل_كونستانتس_AUTH_رسابوبليكي": "adb_shell.constants.AUTH_RSAPUBLICKEY",
    "ادب_شيل_كونستانتس_AUTH_سيجناتور": "adb_shell.constants.AUTH_SIGNATURE",
    "ادب_شيل_كونستانتس_CLASS": "adb_shell.constants.CLASS",
    "ادب_شيل_كونستانتس_CLSE": "adb_shell.constants.CLSE",
    "ادب_شيل_كونستانتس_CNXN": "adb_shell.constants.CNXN",
    "ادب_شيل_كونستانتس_DATA": "adb_shell.constants.DATA",
    "ادب_شيل_كونستانتس_DENT": "adb_shell.constants.DENT",
    "ادب_شيل_كونستانتس_DONE": "adb_shell.constants.DONE",
    "ادب_شيل_كونستانتس_FAIL": "adb_shell.constants.FAIL",
    "ادب_شيل_كونستانتس_LIST": "adb_shell.constants.LIST",
    "ادب_شيل_كونستانتس_MAX_ADB_DATA": "adb_shell.constants.MAX_ADB_DATA",
    "ادب_شيل_كونستانتس_MAX_CHUNK_SIZE": "adb_shell.constants.MAX_CHUNK_SIZE",
    "ادب_شيل_كونستانتس_MAX_PUSH_DATA": "adb_shell.constants.MAX_PUSH_DATA",
    "ادب_شيل_كونستانتس_MAX_ليجاسي_ADB_DATA": "adb_shell.constants.MAX_LEGACY_ADB_DATA",
    "ادب_شيل_كونستانتس_OKAY": "adb_shell.constants.OKAY",
    "ادب_شيل_كونستانتس_OPEN": "adb_shell.constants.OPEN",
    "ادب_شيل_كونستانتس_QUIT": "adb_shell.constants.QUIT",
    "ادب_شيل_كونستانتس_RECV": "adb_shell.constants.RECV",
    "ادب_شيل_كونستانتس_SEND": "adb_shell.constants.SEND",
    "ادب_شيل_كونستانتس_STAT": "adb_shell.constants.STAT",
    "ادب_شيل_كونستانتس_SYNC": "adb_shell.constants.SYNC",
    "ادب_شيل_كونستانتس_WRTE": "adb_shell.constants.WRTE",
    "ادب_شيل_كونستانتس_افتراضي_AUTH_مهلة_S": "adb_shell.constants.DEFAULT_AUTH_TIMEOUT_S",
    "ادب_شيل_كونستانتس_افتراضي_PUSH_MODE": "adb_shell.constants.DEFAULT_PUSH_MODE",
    "ادب_شيل_كونستانتس_افتراضي_READ_مهلة_S": "adb_shell.constants.DEFAULT_READ_TIMEOUT_S",
    "ادب_شيل_كونستانتس_بروتوكول": "adb_shell.constants.PROTOCOL",
    "ادب_شيل_كونستانتس_سوبكلاس": "adb_shell.constants.SUBCLASS",
    "ادب_شيل_كونستانتس_فيرسيون": "adb_shell.constants.VERSION",
    "ادب_شيل_كونستانتس_فيليسينك_LIST_فورمات": "adb_shell.constants.FILESYNC_LIST_FORMAT",
    "ادب_شيل_كونستانتس_فيليسينك_PULL_فورمات": "adb_shell.constants.FILESYNC_PULL_FORMAT",
    "ادب_شيل_كونستانتس_فيليسينك_PUSH_فورمات": "adb_shell.constants.FILESYNC_PUSH_FORMAT",
    "ادب_شيل_كونستانتس_فيليسينك_STAT_فورمات": "adb_shell.constants.FILESYNC_STAT_FORMAT",
    "ادب_شيل_كونستانتس_ميساج_SIZE": "adb_shell.constants.MESSAGE_SIZE",
    "ادب_شيل_كونستانتس_ميساج_فورمات": "adb_shell.constants.MESSAGE_FORMAT",
}

IMPORT_MODULES = ['adb_shell', 'adb_shell.adb_device', 'adb_shell.adb_device_async', 'adb_shell.adb_message', 'adb_shell.auth.keygen', 'adb_shell.auth.sign_cryptography', 'adb_shell.auth.sign_pycryptodome', 'adb_shell.auth.sign_pythonrsa', 'adb_shell.constants', 'adb_shell.exceptions', 'adb_shell.hidden_helpers', 'adb_shell.transport.base_transport', 'adb_shell.transport.base_transport_async', 'adb_shell.transport.tcp_transport', 'adb_shell.transport.tcp_transport_async']
IMPORT_CHECK = r"(?<![\w.])(?:adb_shell)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADB_SHELL_HELP = [
    "# adb_shell - مكتبة adb_shell للغة APL",
]

_ADB_SHELL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adb_shell_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADB_SHELL_CONSTS:
        return ADB_SHELL_CONSTS[word]
    if word in ADB_SHELL_FUNCS:
        return ADB_SHELL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADB_SHELL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADB_SHELL_TOKEN.sub(_adb_shell_replace, text)
