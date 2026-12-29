Last updated: 2026-12-05

# مكتبة torchrunx للغة APL

مكتبة torchrunx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `torchrunx`.

## التثبيت

```
عمار مكتبة تحميل torchrunx
```

أو من داخل مشروعك:

```apl
استورد torchrunx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `torchrunx`، فلازم تكون متسطبة:

```
pip install torchrunx
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 47، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تورتشرونكس_اجينت_مين` | `torchrunx.agent.main` | دالة |
| `تورتشرونكس_لاونتشير_لاونتش_نتيجة` | `torchrunx.launcher.LaunchResult` | دالة |
| `تورتشرونكس_لاونتشير_لاونتش_نتيجة_رانك` | `torchrunx.launcher.LaunchResult.rank` | دالة |
| `تورتشرونكس_لاونتشير_لاونتش_نتيجة_فروم_ريتورنس` | `torchrunx.launcher.LaunchResult.from_returns` | دالة |
| `تورتشرونكس_لاونتشير_لاونتش_نتيجة_فهرس` | `torchrunx.launcher.LaunchResult.index` | دالة |
| `تورتشرونكس_لاونتشير_لاونتشير` | `torchrunx.launcher.Launcher` | دالة |
| `تورتشرونكس_لاونتشير_لاونتشير_شغّل` | `torchrunx.launcher.Launcher.run` | دالة |
| `تورتشرونكس_لاونتشير_لاونتشير_ضبط_تسجيل_هاندليرس` | `torchrunx.launcher.Launcher.set_logging_handlers` | دالة |
| `تورتشرونكس_وتيلس_سجل_ستريمينج_بدء_تسجيل_سيرفير` | `torchrunx.utils.log_streaming.start_logging_server` | دالة |
| `تورتشرونكس_وتيلس_سجل_ستريمينج_تسجيل_سيرفير_ارجس` | `torchrunx.utils.log_streaming.LoggingServerArgs` | دالة |
| `تورتشرونكس_وتيلس_سجل_ستريمينج_تسجيل_سيرفير_ارجس_سيرياليز` | `torchrunx.utils.log_streaming.LoggingServerArgs.serialize` | دالة |
| `تورتشرونكس_وتيلس_سجل_ستريمينج_تسجيل_سيرفير_ارجس_فروم_بايتات` | `torchrunx.utils.log_streaming.LoggingServerArgs.from_bytes` | دالة |
| `تورتشرونكس_وتيلس_سجل_ستريمينج_ريديريكت_ستديو_إلى_لوجير` | `torchrunx.utils.log_streaming.redirect_stdio_to_logger` | دالة |
| `تورتشرونكس_وتيلس_سجل_ستريمينج_سجل_ريكوردس_إلى_سوكيت` | `torchrunx.utils.log_streaming.log_records_to_socket` | دالة |
| `تورتشرونكس_وتيلس_سجل_ستريمينج_وركير_سجل_ريكورد` | `torchrunx.utils.log_streaming.WorkerLogRecord` | دالة |
| `تورتشرونكس_وتيلس_سجل_ستريمينج_وركير_سجل_ريكورد_فروم_ريكورد` | `torchrunx.utils.log_streaming.WorkerLogRecord.from_record` | دالة |
| `تورتشرونكس_وتيلس_سجل_هاندلينج_افتراضي_هاندليرس` | `torchrunx.utils.log_handling.default_handlers` | دالة |
| `تورتشرونكس_وتيلس_سجل_هاندلينج_جلب_هاندلير_صفّي` | `torchrunx.utils.log_handling.get_handler_filter` | دالة |
| `تورتشرونكس_وتيلس_سجل_هاندلينج_ريديريكت_هاندلير` | `torchrunx.utils.log_handling.RedirectHandler` | دالة |
| `تورتشرونكس_وتيلس_سجل_هاندلينج_ريديريكت_هاندلير_يميت` | `torchrunx.utils.log_handling.RedirectHandler.emit` | دالة |
| `تورتشرونكس_وتيلس_سجل_هاندلينج_ملف_هاندليرس` | `torchrunx.utils.log_handling.file_handlers` | دالة |
| `تورتشرونكس_وتيلس_كوم_اجينت_بيلود` | `torchrunx.utils.comm.AgentPayload` | دالة |
| `تورتشرونكس_وتيلس_كوم_اجينت_ستاتوس` | `torchrunx.utils.comm.AgentStatus` | دالة |
| `تورتشرونكس_وتيلس_كوم_اجينت_ستاتوس_فروم_نتيجة` | `torchrunx.utils.comm.AgentStatus.from_result` | دالة |
| `تورتشرونكس_وتيلس_كوم_جلب_افتح_بورت` | `torchrunx.utils.comm.get_open_port` | دالة |
| `تورتشرونكس_وتيلس_كوم_لاونتشير_اجينت_جمّع` | `torchrunx.utils.comm.LauncherAgentGroup` | دالة |
| `تورتشرونكس_وتيلس_كوم_لاونتشير_اجينت_جمّع_تزامن_اجينت_ستاتوسيس` | `torchrunx.utils.comm.LauncherAgentGroup.sync_agent_statuses` | دالة |
| `تورتشرونكس_وتيلس_كوم_لاونتشير_اجينت_جمّع_تزامن_بيلودس` | `torchrunx.utils.comm.LauncherAgentGroup.sync_payloads` | دالة |
| `تورتشرونكس_وتيلس_كوم_لاونتشير_اجينت_جمّع_شوتدون` | `torchrunx.utils.comm.LauncherAgentGroup.shutdown` | دالة |
| `تورتشرونكس_وتيلس_كوم_لاونتشير_بيلود` | `torchrunx.utils.comm.LauncherPayload` | دالة |
| `تورتشرونكس_وتيلس_يرورس_اجينت_فيليد_خطأ` | `torchrunx.utils.errors.AgentFailedError` | دالة |
| `تورتشرونكس_وتيلس_يرورس_استثناء_فروم_وركير` | `torchrunx.utils.errors.ExceptionFromWorker` | دالة |
| `تورتشرونكس_وتيلس_يرورس_وركير_فيليد_خطأ` | `torchrunx.utils.errors.WorkerFailedError` | دالة |
| `تورتشرونكس_وتيلس_ينفيرونمينت_اوتو_هوستس` | `torchrunx.utils.environment.auto_hosts` | دالة |
| `تورتشرونكس_وتيلس_ينفيرونمينت_بويلد_لاونتش_كوماند` | `torchrunx.utils.environment.build_launch_command` | دالة |
| `تورتشرونكس_وتيلس_ينفيرونمينت_جلب_جبوس_بير_هوست` | `torchrunx.utils.environment.get_gpus_per_host` | دالة |
| `تورتشرونكس_وتيلس_ينفيرونمينت_جلب_كبوس_بير_هوست` | `torchrunx.utils.environment.get_cpus_per_host` | دالة |
| `تورتشرونكس_وتيلس_ينفيرونمينت_ريسولف_ينفيرونمينت` | `torchrunx.utils.environment.resolve_environment` | دالة |
| `تورتشرونكس_وتيلس_ينفيرونمينت_سلورم_هوستس` | `torchrunx.utils.environment.slurm_hosts` | دالة |
| `تورتشرونكس_وتيلس_ينفيرونمينت_يكسيكوت_كوماند` | `torchrunx.utils.environment.execute_command` | دالة |
| `تورتشرونكس_وتيلس_ينفيرونمينت_ين_سلورم_جوب` | `torchrunx.utils.environment.in_slurm_job` | دالة |
| `تورتشرونكس_وركير_وركير_ارجس` | `torchrunx.worker.WorkerArgs` | دالة |
| `تورتشرونكس_وركير_وركير_ارجس_سيرياليز` | `torchrunx.worker.WorkerArgs.serialize` | دالة |
| `تورتشرونكس_وركير_وركير_ارجس_فروم_بايتات` | `torchrunx.worker.WorkerArgs.from_bytes` | دالة |
| `تورتشرونكس_وركير_وركير_ينتريبوينت` | `torchrunx.worker.worker_entrypoint` | دالة |
| `تورتشرونكس_ينتيجراتيونس_كلي_أضف_تورتشرونكس_ارجومينت_جمّع` | `torchrunx.integrations.cli.add_torchrunx_argument_group` | دالة |
| `تورتشرونكس_ينتيجراتيونس_كلي_لاونتشير_فروم_ارجس` | `torchrunx.integrations.cli.launcher_from_args` | دالة |
| `تورتشرونكس_وتيلس_سجل_ستريمينج_TYPE_تشيكينج` | `torchrunx.utils.log_streaming.TYPE_CHECKING` | ثابت |
| `تورتشرونكس_وتيلس_سجل_هاندلينج_TYPE_تشيكينج` | `torchrunx.utils.log_handling.TYPE_CHECKING` | ثابت |
| `تورتشرونكس_وتيلس_كوم_TYPE_تشيكينج` | `torchrunx.utils.comm.TYPE_CHECKING` | ثابت |
| `تورتشرونكس_وركير_TYPE_تشيكينج` | `torchrunx.worker.TYPE_CHECKING` | ثابت |
| `تورتشرونكس_ينتيجراتيونس_كلي_TYPE_تشيكينج` | `torchrunx.integrations.cli.TYPE_CHECKING` | ثابت |
