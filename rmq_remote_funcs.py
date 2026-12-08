"""مولّد تلقائياً — مكتبة rmq_remote لـ APL.

مكتبة remote للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية remote، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RMQ_REMOTE_FUNCS = {
    "ريموت_برودوسير_ريموت_استدعاء": "remote.producer.remote_call",
    "ريموت_برودوسير_ريموت_تاسك": "remote.producer.remote_task",
    "ريموت_برودوسير_ريموت_تاسك_رد_نداء": "remote.producer.remote_task_callback",
    "ريموت_برودوسير_ريموت_رد_نداء": "remote.producer.remote_callback",
    "ريموت_برودوسير_ينيت_تشانيل_بول": "remote.producer.init_channel_pool",
    "ريموت_كونسومير_ريموت_كونسومير": "remote.consumer.RemoteConsumer",
    "ريموت_كونسومير_ريموت_كونسومير_استهلك": "remote.consumer.RemoteConsumer.consume",
    "ريموت_كونسومير_ريموت_كونسومير_كانسيل": "remote.consumer.RemoteConsumer.cancel",
    "ريموت_كونسومير_ريموت_كونسومير_كويوي_اسم": "remote.consumer.RemoteConsumer.queue_name",
    "ريموت_وتيل_فيريفي_ريموت_رد_نداء_سيجناتور": "remote.util.verify_remote_callback_signature",
    "ريموت_وتيل_كالابل_حسب_فقن": "remote.util.callable_by_fqn",
}

RMQ_REMOTE_CONSTS = {
}

IMPORT_MODULES = ['remote', 'remote.consumer', 'remote.producer', 'remote.util']
IMPORT_CHECK = r"(?<![\w.])(?:remote)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RMQ_REMOTE_HELP = [
    "# rmq_remote - مكتبة remote للغة APL",
]

_RMQ_REMOTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rmq_remote_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RMQ_REMOTE_CONSTS:
        return RMQ_REMOTE_CONSTS[word]
    if word in RMQ_REMOTE_FUNCS:
        return RMQ_REMOTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RMQ_REMOTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RMQ_REMOTE_TOKEN.sub(_rmq_remote_replace, text)
