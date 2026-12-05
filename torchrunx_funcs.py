"""مولّد تلقائياً — مكتبة torchrunx لـ APL.

مكتبة torchrunx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية torchrunx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TORCHRUNX_FUNCS = {
    "تورتشرونكس_اجينت_مين": "torchrunx.agent.main",
    "تورتشرونكس_لاونتشير_لاونتش_نتيجة": "torchrunx.launcher.LaunchResult",
    "تورتشرونكس_لاونتشير_لاونتش_نتيجة_رانك": "torchrunx.launcher.LaunchResult.rank",
    "تورتشرونكس_لاونتشير_لاونتش_نتيجة_فروم_ريتورنس": "torchrunx.launcher.LaunchResult.from_returns",
    "تورتشرونكس_لاونتشير_لاونتش_نتيجة_فهرس": "torchrunx.launcher.LaunchResult.index",
    "تورتشرونكس_لاونتشير_لاونتشير": "torchrunx.launcher.Launcher",
    "تورتشرونكس_لاونتشير_لاونتشير_شغّل": "torchrunx.launcher.Launcher.run",
    "تورتشرونكس_لاونتشير_لاونتشير_ضبط_تسجيل_هاندليرس": "torchrunx.launcher.Launcher.set_logging_handlers",
    "تورتشرونكس_وتيلس_سجل_ستريمينج_بدء_تسجيل_سيرفير": "torchrunx.utils.log_streaming.start_logging_server",
    "تورتشرونكس_وتيلس_سجل_ستريمينج_تسجيل_سيرفير_ارجس": "torchrunx.utils.log_streaming.LoggingServerArgs",
    "تورتشرونكس_وتيلس_سجل_ستريمينج_تسجيل_سيرفير_ارجس_سيرياليز": "torchrunx.utils.log_streaming.LoggingServerArgs.serialize",
    "تورتشرونكس_وتيلس_سجل_ستريمينج_تسجيل_سيرفير_ارجس_فروم_بايتات": "torchrunx.utils.log_streaming.LoggingServerArgs.from_bytes",
    "تورتشرونكس_وتيلس_سجل_ستريمينج_ريديريكت_ستديو_إلى_لوجير": "torchrunx.utils.log_streaming.redirect_stdio_to_logger",
    "تورتشرونكس_وتيلس_سجل_ستريمينج_سجل_ريكوردس_إلى_سوكيت": "torchrunx.utils.log_streaming.log_records_to_socket",
    "تورتشرونكس_وتيلس_سجل_ستريمينج_وركير_سجل_ريكورد": "torchrunx.utils.log_streaming.WorkerLogRecord",
    "تورتشرونكس_وتيلس_سجل_ستريمينج_وركير_سجل_ريكورد_فروم_ريكورد": "torchrunx.utils.log_streaming.WorkerLogRecord.from_record",
    "تورتشرونكس_وتيلس_سجل_هاندلينج_افتراضي_هاندليرس": "torchrunx.utils.log_handling.default_handlers",
    "تورتشرونكس_وتيلس_سجل_هاندلينج_جلب_هاندلير_صفّي": "torchrunx.utils.log_handling.get_handler_filter",
    "تورتشرونكس_وتيلس_سجل_هاندلينج_ريديريكت_هاندلير": "torchrunx.utils.log_handling.RedirectHandler",
    "تورتشرونكس_وتيلس_سجل_هاندلينج_ريديريكت_هاندلير_يميت": "torchrunx.utils.log_handling.RedirectHandler.emit",
    "تورتشرونكس_وتيلس_سجل_هاندلينج_ملف_هاندليرس": "torchrunx.utils.log_handling.file_handlers",
    "تورتشرونكس_وتيلس_كوم_اجينت_بيلود": "torchrunx.utils.comm.AgentPayload",
    "تورتشرونكس_وتيلس_كوم_اجينت_ستاتوس": "torchrunx.utils.comm.AgentStatus",
    "تورتشرونكس_وتيلس_كوم_اجينت_ستاتوس_فروم_نتيجة": "torchrunx.utils.comm.AgentStatus.from_result",
    "تورتشرونكس_وتيلس_كوم_جلب_افتح_بورت": "torchrunx.utils.comm.get_open_port",
    "تورتشرونكس_وتيلس_كوم_لاونتشير_اجينت_جمّع": "torchrunx.utils.comm.LauncherAgentGroup",
    "تورتشرونكس_وتيلس_كوم_لاونتشير_اجينت_جمّع_تزامن_اجينت_ستاتوسيس": "torchrunx.utils.comm.LauncherAgentGroup.sync_agent_statuses",
    "تورتشرونكس_وتيلس_كوم_لاونتشير_اجينت_جمّع_تزامن_بيلودس": "torchrunx.utils.comm.LauncherAgentGroup.sync_payloads",
    "تورتشرونكس_وتيلس_كوم_لاونتشير_اجينت_جمّع_شوتدون": "torchrunx.utils.comm.LauncherAgentGroup.shutdown",
    "تورتشرونكس_وتيلس_كوم_لاونتشير_بيلود": "torchrunx.utils.comm.LauncherPayload",
    "تورتشرونكس_وتيلس_يرورس_اجينت_فيليد_خطأ": "torchrunx.utils.errors.AgentFailedError",
    "تورتشرونكس_وتيلس_يرورس_استثناء_فروم_وركير": "torchrunx.utils.errors.ExceptionFromWorker",
    "تورتشرونكس_وتيلس_يرورس_وركير_فيليد_خطأ": "torchrunx.utils.errors.WorkerFailedError",
    "تورتشرونكس_وتيلس_ينفيرونمينت_اوتو_هوستس": "torchrunx.utils.environment.auto_hosts",
    "تورتشرونكس_وتيلس_ينفيرونمينت_بويلد_لاونتش_كوماند": "torchrunx.utils.environment.build_launch_command",
    "تورتشرونكس_وتيلس_ينفيرونمينت_جلب_جبوس_بير_هوست": "torchrunx.utils.environment.get_gpus_per_host",
    "تورتشرونكس_وتيلس_ينفيرونمينت_جلب_كبوس_بير_هوست": "torchrunx.utils.environment.get_cpus_per_host",
    "تورتشرونكس_وتيلس_ينفيرونمينت_ريسولف_ينفيرونمينت": "torchrunx.utils.environment.resolve_environment",
    "تورتشرونكس_وتيلس_ينفيرونمينت_سلورم_هوستس": "torchrunx.utils.environment.slurm_hosts",
    "تورتشرونكس_وتيلس_ينفيرونمينت_يكسيكوت_كوماند": "torchrunx.utils.environment.execute_command",
    "تورتشرونكس_وتيلس_ينفيرونمينت_ين_سلورم_جوب": "torchrunx.utils.environment.in_slurm_job",
    "تورتشرونكس_وركير_وركير_ارجس": "torchrunx.worker.WorkerArgs",
    "تورتشرونكس_وركير_وركير_ارجس_سيرياليز": "torchrunx.worker.WorkerArgs.serialize",
    "تورتشرونكس_وركير_وركير_ارجس_فروم_بايتات": "torchrunx.worker.WorkerArgs.from_bytes",
    "تورتشرونكس_وركير_وركير_ينتريبوينت": "torchrunx.worker.worker_entrypoint",
    "تورتشرونكس_ينتيجراتيونس_كلي_أضف_تورتشرونكس_ارجومينت_جمّع": "torchrunx.integrations.cli.add_torchrunx_argument_group",
    "تورتشرونكس_ينتيجراتيونس_كلي_لاونتشير_فروم_ارجس": "torchrunx.integrations.cli.launcher_from_args",
}

TORCHRUNX_CONSTS = {
    "تورتشرونكس_وتيلس_سجل_ستريمينج_TYPE_تشيكينج": "torchrunx.utils.log_streaming.TYPE_CHECKING",
    "تورتشرونكس_وتيلس_سجل_هاندلينج_TYPE_تشيكينج": "torchrunx.utils.log_handling.TYPE_CHECKING",
    "تورتشرونكس_وتيلس_كوم_TYPE_تشيكينج": "torchrunx.utils.comm.TYPE_CHECKING",
    "تورتشرونكس_وركير_TYPE_تشيكينج": "torchrunx.worker.TYPE_CHECKING",
    "تورتشرونكس_ينتيجراتيونس_كلي_TYPE_تشيكينج": "torchrunx.integrations.cli.TYPE_CHECKING",
}

IMPORT_MODULES = ['torchrunx', 'torchrunx.agent', 'torchrunx.integrations.cli', 'torchrunx.launcher', 'torchrunx.utils.comm', 'torchrunx.utils.environment', 'torchrunx.utils.errors', 'torchrunx.utils.log_handling', 'torchrunx.utils.log_streaming', 'torchrunx.worker']
IMPORT_CHECK = r"(?<![\w.])(?:torchrunx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TORCHRUNX_HELP = [
    "# torchrunx - مكتبة torchrunx للغة APL",
]

_TORCHRUNX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _torchrunx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TORCHRUNX_CONSTS:
        return TORCHRUNX_CONSTS[word]
    if word in TORCHRUNX_FUNCS:
        return TORCHRUNX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TORCHRUNX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TORCHRUNX_TOKEN.sub(_torchrunx_replace, text)
