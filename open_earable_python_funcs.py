"""مولّد تلقائياً — مكتبة open_earable_python لـ APL.

مكتبة open_earable_python للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية open_earable_python، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPEN_EARABLE_PYTHON_FUNCS = {
    "افتح_يرابل_بيثون_بارسير_بارس_نتيجة": "open_earable_python.parser.ParseResult",
    "افتح_يرابل_بيثون_بارسير_بارس_نتيجة_ميك_سامبليس_إلى_ستيريو": "open_earable_python.parser.ParseResult.mic_samples_to_stereo",
    "افتح_يرابل_بيثون_بارسير_بارسير": "open_earable_python.parser.Parser",
    "افتح_يرابل_بيثون_بارسير_بارسير_بارس": "open_earable_python.parser.Parser.parse",
    "افتح_يرابل_بيثون_بارسير_بارسير_فروم_سينسور_ستشيميس": "open_earable_python.parser.Parser.from_sensor_schemes",
    "افتح_يرابل_بيثون_بارسير_بيلود_بارسير": "open_earable_python.parser.PayloadParser",
    "افتح_يرابل_بيثون_بارسير_بيلود_بارسير_بارس": "open_earable_python.parser.PayloadParser.parse",
    "افتح_يرابل_بيثون_بارسير_بيلود_بارسير_شاولد_بويلد_دف": "open_earable_python.parser.PayloadParser.should_build_df",
    "افتح_يرابل_بيثون_بارسير_ستشيم_بيلود_بارسير": "open_earable_python.parser.SchemePayloadParser",
    "افتح_يرابل_بيثون_بارسير_ستشيم_بيلود_بارسير_بارس": "open_earable_python.parser.SchemePayloadParser.parse",
    "افتح_يرابل_بيثون_بارسير_ستشيم_بيلود_بارسير_بارس_باكيت": "open_earable_python.parser.SchemePayloadParser.parse_packet",
    "افتح_يرابل_بيثون_بارسير_ستشيم_بيلود_بارسير_تشيك_حجم": "open_earable_python.parser.SchemePayloadParser.check_size",
    "افتح_يرابل_بيثون_بارسير_ستشيم_بيلود_بارسير_هل_بوفيريد": "open_earable_python.parser.SchemePayloadParser.is_buffered",
    "افتح_يرابل_بيثون_بارسير_ميك_باكيت": "open_earable_python.parser.MicPacket",
    "افتح_يرابل_بيثون_بارسير_ميك_باكيت_إلى_ستيريو_فراميس": "open_earable_python.parser.mic_packet_to_stereo_frames",
    "افتح_يرابل_بيثون_بارسير_ميك_بيلود_بارسير": "open_earable_python.parser.MicPayloadParser",
    "افتح_يرابل_بيثون_بارسير_ميك_بيلود_بارسير_بارس": "open_earable_python.parser.MicPayloadParser.parse",
    "افتح_يرابل_بيثون_بارسير_ميك_بيلود_بارسير_شاولد_بويلد_دف": "open_earable_python.parser.MicPayloadParser.should_build_df",
    "افتح_يرابل_بيثون_بارسير_ينتيرليفيد_ميك_إلى_ستيريو": "open_earable_python.parser.interleaved_mic_to_stereo",
    "افتح_يرابل_بيثون_داتاسيت_حمّل_ريكوردينجس": "open_earable_python.dataset.load_recordings",
    "افتح_يرابل_بيثون_داتاسيت_سينسور_داتاسيت": "open_earable_python.dataset.SensorDataset",
    "افتح_يرابل_بيثون_داتاسيت_سينسور_داتاسيت_بارس": "open_earable_python.dataset.SensorDataset.parse",
    "افتح_يرابل_بيثون_داتاسيت_سينسور_داتاسيت_بلي_اوديو": "open_earable_python.dataset.SensorDataset.play_audio",
    "افتح_يرابل_بيثون_داتاسيت_سينسور_داتاسيت_جلب_اوديو_داتافرام": "open_earable_python.dataset.SensorDataset.get_audio_dataframe",
    "افتح_يرابل_بيثون_داتاسيت_سينسور_داتاسيت_جلب_داتافرام": "open_earable_python.dataset.SensorDataset.get_dataframe",
    "افتح_يرابل_بيثون_داتاسيت_سينسور_داتاسيت_جلب_سينسور_داتافرام": "open_earable_python.dataset.SensorDataset.get_sensor_dataframe",
    "افتح_يرابل_بيثون_داتاسيت_سينسور_داتاسيت_ساف_اوديو": "open_earable_python.dataset.SensorDataset.save_audio",
    "افتح_يرابل_بيثون_داتاسيت_سينسور_داتاسيت_ساف_كسف": "open_earable_python.dataset.SensorDataset.save_csv",
    "افتح_يرابل_بيثون_داتاسيت_سينسور_داتاسيت_قائمة_سينسورس": "open_earable_python.dataset.SensorDataset.list_sensors",
    "افتح_يرابل_بيثون_داتاسيت_سينسور_داتاسيت_يكسبورت_كسف": "open_earable_python.dataset.SensorDataset.export_csv",
    "افتح_يرابل_بيثون_ستشيم_بارس_نوع": "open_earable_python.scheme.ParseType",
    "افتح_يرابل_بيثون_ستشيم_بويلد_افتراضي_سينسور_ستشيميس": "open_earable_python.scheme.build_default_sensor_schemes",
    "افتح_يرابل_بيثون_ستشيم_سينسور_ستشيم": "open_earable_python.scheme.SensorScheme",
    "افتح_يرابل_بيثون_ستشيم_سينسور_كومبونينت_جمّع_ستشيم": "open_earable_python.scheme.SensorComponentGroupScheme",
    "افتح_يرابل_بيثون_ستشيم_سينسور_كومبونينت_ستشيم": "open_earable_python.scheme.SensorComponentScheme",
}

OPEN_EARABLE_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['open_earable_python', 'open_earable_python.dataset', 'open_earable_python.parser', 'open_earable_python.scheme']
IMPORT_CHECK = r"(?<![\w.])(?:open_earable_python)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPEN_EARABLE_PYTHON_HELP = [
    "# open_earable_python - مكتبة open_earable_python للغة APL",
]

_OPEN_EARABLE_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _open_earable_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPEN_EARABLE_PYTHON_CONSTS:
        return OPEN_EARABLE_PYTHON_CONSTS[word]
    if word in OPEN_EARABLE_PYTHON_FUNCS:
        return OPEN_EARABLE_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPEN_EARABLE_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPEN_EARABLE_PYTHON_TOKEN.sub(_open_earable_python_replace, text)
