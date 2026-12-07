"""مولّد تلقائياً — مكتبة datarobot_predict لـ APL.

مكتبة datarobot_predict للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datarobot_predict، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATAROBOT_PREDICT_FUNCS = {
    "داتاروبوت_بريديكت_ديبلويمينت_امسح_كونتيكست": "datarobot_predict.deployment.clear_context",
    "داتاروبوت_بريديكت_ديبلويمينت_بريديكت": "datarobot_predict.deployment.predict",
    "داتاروبوت_بريديكت_ديبلويمينت_بريديكت_ونستروكتوريد": "datarobot_predict.deployment.predict_unstructured",
    "داتاروبوت_بريديكت_ديبلويمينت_بريديكتيون_نتيجة": "datarobot_predict.deployment.PredictionResult",
    "داتاروبوت_بريديكت_ديبلويمينت_جلب_كلينت": "datarobot_predict.deployment.get_client",
    "داتاروبوت_بريديكت_ديبلويمينت_هتب_كلينت": "datarobot_predict.deployment.HttpClient",
    "داتاروبوت_بريديكت_ديبلويمينت_ونستروكتوريد_بريديكتيون_نتيجة": "datarobot_predict.deployment.UnstructuredPredictionResult",
    "داتاروبوت_بريديكت_سكورينج_كود_سكورينج_كود_موديل": "datarobot_predict.scoring_code.ScoringCodeModel",
    "داتاروبوت_بريديكت_سكورينج_كود_سكورينج_كود_موديل_بريديكت": "datarobot_predict.scoring_code.ScoringCodeModel.predict",
    "داتاروبوت_بريديكت_سكورينج_كود_سكورينج_كود_موديل_شوتدون": "datarobot_predict.scoring_code.ScoringCodeModel.shutdown",
    "داتاروبوت_بريديكت_وقت_سيريس_نوع": "datarobot_predict.TimeSeriesType",
}

DATAROBOT_PREDICT_CONSTS = {
    "داتاروبوت_بريديكت_ديبلويمينت_ريكويست_LIMIT_BYTES": "datarobot_predict.deployment.REQUEST_LIMIT_BYTES",
    "داتاروبوت_بريديكت_ديبلويمينت_ريكويست_MAX_RETRY": "datarobot_predict.deployment.REQUEST_MAX_RETRY",
    "داتاروبوت_بريديكت_ديبلويمينت_ريكويست_RETRY_SLEEP": "datarobot_predict.deployment.REQUEST_RETRY_SLEEP",
    "داتاروبوت_بريديكت_سكورينج_كود_BATCH_بروسيسور_JAR": "datarobot_predict.scoring_code.BATCH_PROCESSOR_JAR",
}

IMPORT_MODULES = ['datarobot_predict', 'datarobot_predict.deployment', 'datarobot_predict.scoring_code']
IMPORT_CHECK = r"(?<![\w.])(?:datarobot_predict)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATAROBOT_PREDICT_HELP = [
    "# datarobot_predict - مكتبة datarobot_predict للغة APL",
]

_DATAROBOT_PREDICT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datarobot_predict_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATAROBOT_PREDICT_CONSTS:
        return DATAROBOT_PREDICT_CONSTS[word]
    if word in DATAROBOT_PREDICT_FUNCS:
        return DATAROBOT_PREDICT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATAROBOT_PREDICT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATAROBOT_PREDICT_TOKEN.sub(_datarobot_predict_replace, text)
