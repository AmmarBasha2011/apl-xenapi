"""مولّد تلقائياً — مكتبة xenapi لـ APL.

مكتبة XenAPI للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية XenAPI، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XENAPI_FUNCS = {
    "كسين_API_كسين_API_UDS_ترانسبورت": "XenAPI.XenAPI.UDSTransport",
    "كسين_API_كسين_API_UDS_ترانسبورت_أضف_يكسترا_هيدير": "XenAPI.XenAPI.UDSTransport.add_extra_header",
    "كسين_API_كسين_API_UDS_ترانسبورت_ماك_كونيكتيون": "XenAPI.XenAPI.UDSTransport.make_connection",
    "كسين_API_كسين_API_UDS_ترانسبورت_ويث_تراسيكونتيكست": "XenAPI.XenAPI.UDSTransport.with_tracecontext",
    "كسين_API_كسين_API_UDS_ترانسبورت_ويث_وريجيناتور": "XenAPI.XenAPI.UDSTransport.with_originator",
    "كسين_API_كسين_API_سيسيون": "XenAPI.XenAPI.Session",
    "كسين_API_كسين_API_سيسيون_كسينابي_ريكويست": "XenAPI.XenAPI.Session.xenapi_request",
    "كسين_API_كسين_API_فيلور": "XenAPI.XenAPI.Failure",
    "كسين_API_كسين_API_كسابي_لوكال": "XenAPI.XenAPI.xapi_local",
    "كسين_API_كسين_API_نوتيمبليمينتيد": "XenAPI.XenAPI.notimplemented",
    "كسين_API_كسين_API_ودشتب_كونيكتيون": "XenAPI.XenAPI.UDSHTTPConnection",
    "كسين_API_كسين_API_ودشتب_كونيكتيون_كونيكت": "XenAPI.XenAPI.UDSHTTPConnection.connect",
}

XENAPI_CONSTS = {
    "كسين_API_API_فيرسيون_1_1": "XenAPI.API_VERSION_1_1",
    "كسين_API_API_فيرسيون_1_2": "XenAPI.API_VERSION_1_2",
    "كسين_API_كسين_API_API_فيرسيون_1_1": "XenAPI.XenAPI.API_VERSION_1_1",
    "كسين_API_كسين_API_API_فيرسيون_1_2": "XenAPI.XenAPI.API_VERSION_1_2",
}

IMPORT_MODULES = ['XenAPI', 'XenAPI.XenAPI']
IMPORT_CHECK = r"(?<![\w.])(?:XenAPI)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XENAPI_HELP = [
    "# xenapi - مكتبة XenAPI للغة APL",
]

_XENAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xenapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XENAPI_CONSTS:
        return XENAPI_CONSTS[word]
    if word in XENAPI_FUNCS:
        return XENAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XENAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XENAPI_TOKEN.sub(_xenapi_replace, text)
