Last updated: 2026-12-07

# مكتبة hunter للغة APL

مكتبة hunter للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hunter`.

## التثبيت

```
عمار مكتبة تحميل hunter
```

أو من داخل مشروعك:

```apl
استورد hunter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hunter`، فلازم تكون متسطبة:

```
pip install hunter
```

## الكلمات اللي بتضيفها

**191 عنصراً عربياً** (الدوال: 134، الثوابت: 57).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هونتير_Q` | `hunter.Q` | دالة |
| `هونتير_إعداد_افتراضي` | `hunter.config.Default` | دالة |
| `هونتير_إعداد_افتراضي_ريسولف` | `hunter.config.Default.resolve` | دالة |
| `هونتير_إعداد_ريسولف` | `hunter.config.resolve` | دالة |
| `هونتير_إيقاف` | `hunter.Stop` | دالة |
| `هونتير_إيقاف_2` | `hunter.stop` | دالة |
| `هونتير_اكتيونس_استدعاء_برينتير` | `hunter.actions.CallPrinter` | دالة |
| `هونتير_اكتيونس_استدعاء_برينتير_كلينوب` | `hunter.actions.CallPrinter.cleanup` | دالة |
| `هونتير_اكتيونس_اكتيون` | `hunter.actions.Action` | دالة |
| `هونتير_اكتيونس_خطأ_سنوبير` | `hunter.actions.ErrorSnooper` | دالة |
| `هونتير_اكتيونس_خطأ_سنوبير_فرّغ_يفينتس` | `hunter.actions.ErrorSnooper.dump_events` | دالة |
| `هونتير_اكتيونس_ديبوجير` | `hunter.actions.Debugger` | دالة |
| `هونتير_اكتيونس_ستاك_برينتير` | `hunter.actions.StackPrinter` | دالة |
| `هونتير_اكتيونس_فارس_برينتير` | `hunter.actions.VarsPrinter` | دالة |
| `هونتير_اكتيونس_فارس_سنوبير` | `hunter.actions.VarsSnooper` | دالة |
| `هونتير_اكتيونس_كسول_يمبورت_بدب` | `hunter.actions.LazyImportPdb` | دالة |
| `هونتير_اكتيونس_كود_برينتير` | `hunter.actions.CodePrinter` | دالة |
| `هونتير_اكتيونس_كولور_تدفق_اكتيون` | `hunter.actions.ColorStreamAction` | دالة |
| `هونتير_اكتيونس_كولور_تدفق_اكتيون_اوتبوت` | `hunter.actions.ColorStreamAction.output` | دالة |
| `هونتير_اكتيونس_كولور_تدفق_اكتيون_بيد_بريفيكس` | `hunter.actions.ColorStreamAction.pid_prefix` | دالة |
| `هونتير_اكتيونس_كولور_تدفق_اكتيون_تري_ريبر` | `hunter.actions.ColorStreamAction.try_repr` | دالة |
| `هونتير_اكتيونس_كولور_تدفق_اكتيون_تري_ساورك` | `hunter.actions.ColorStreamAction.try_source` | دالة |
| `هونتير_اكتيونس_كولور_تدفق_اكتيون_تري_نص` | `hunter.actions.ColorStreamAction.try_str` | دالة |
| `هونتير_اكتيونس_كولور_تدفق_اكتيون_ثريد_بريفيكس` | `hunter.actions.ColorStreamAction.thread_prefix` | دالة |
| `هونتير_اكتيونس_كولور_تدفق_اكتيون_فيلينام_بريفيكس` | `hunter.actions.ColorStreamAction.filename_prefix` | دالة |
| `هونتير_اكتيونس_كولور_تدفق_اكتيون_كلينوب` | `hunter.actions.ColorStreamAction.cleanup` | دالة |
| `هونتير_اكتيونس_مانهول` | `hunter.actions.Manhole` | دالة |
| `هونتير_اند` | `hunter.And` | دالة |
| `هونتير_باكلوج` | `hunter.Backlog` | دالة |
| `هونتير_بريديكاتيس_أساس_محمول` | `hunter.predicates.BasePredicate` | دالة |
| `هونتير_بريديكاتيس_اند` | `hunter.predicates.And` | دالة |
| `هونتير_بريديكاتيس_باكلوج` | `hunter.predicates.Backlog` | دالة |
| `هونتير_بريديكاتيس_باكلوج_صفّي` | `hunter.predicates.Backlog.filter` | دالة |
| `هونتير_بريديكاتيس_فروم` | `hunter.predicates.From` | دالة |
| `هونتير_بريديكاتيس_كويري` | `hunter.predicates.Query` | دالة |
| `هونتير_بريديكاتيس_نوت` | `hunter.predicates.Not` | دالة |
| `هونتير_بريديكاتيس_ور` | `hunter.predicates.Or` | دالة |
| `هونتير_بريديكاتيس_وهين` | `hunter.predicates.When` | دالة |
| `هونتير_تراسير_تراسير` | `hunter.tracer.Tracer` | دالة |
| `هونتير_تراسير_تراسير_إيقاف` | `hunter.tracer.Tracer.stop` | دالة |
| `هونتير_تراسير_تراسير_تراك` | `hunter.tracer.Tracer.trace` | دالة |
| `هونتير_تراك` | `hunter.trace` | دالة |
| `هونتير_حمّل_إعداد` | `hunter.load_config` | دالة |
| `هونتير_ريموت_جدب_بوتستراب` | `hunter.remote.gdb_bootstrap` | دالة |
| `هونتير_ريموت_ريموت_تدفق` | `hunter.remote.RemoteStream` | دالة |
| `هونتير_ريموت_ريموت_تدفق_اكتب` | `hunter.remote.RemoteStream.write` | دالة |
| `هونتير_ريموت_ريموت_تدفق_فلوش` | `hunter.remote.RemoteStream.flush` | دالة |
| `هونتير_ريموت_ريموت_تدفق_يساتي` | `hunter.remote.RemoteStream.isatty` | دالة |
| `هونتير_ريموت_عطّل` | `hunter.remote.deactivate` | دالة |
| `هونتير_ريموت_فعّل` | `hunter.remote.activate` | دالة |
| `هونتير_ريموت_كونيكت_مانهول` | `hunter.remote.connect_manhole` | دالة |
| `هونتير_ريموت_مانهول_بوتستراب` | `hunter.remote.manhole_bootstrap` | دالة |
| `هونتير_ريموت_مين` | `hunter.remote.main` | دالة |
| `هونتير_ريموت_ينستال` | `hunter.remote.install` | دالة |
| `هونتير_فروم` | `hunter.From` | دالة |
| `هونتير_فيندور_كولوراما_انسي_امسح_سطر` | `hunter.vendor.colorama.ansi.clear_line` | دالة |
| `هونتير_فيندور_كولوراما_انسي_امسح_سكرين` | `hunter.vendor.colorama.ansi.clear_screen` | دالة |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك` | `hunter.vendor.colorama.ansi.AnsiBack` | دالة |
| `هونتير_فيندور_كولوراما_انسي_انسي_ستيل` | `hunter.vendor.colorama.ansi.AnsiStyle` | دالة |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور` | `hunter.vendor.colorama.ansi.AnsiFore` | دالة |
| `هونتير_فيندور_كولوراما_انسي_انسي_كوديس` | `hunter.vendor.colorama.ansi.AnsiCodes` | دالة |
| `هونتير_فيندور_كولوراما_انسي_انسي_كورسور` | `hunter.vendor.colorama.ansi.AnsiCursor` | دالة |
| `هونتير_فيندور_كولوراما_انسي_انسي_كورسور_BACK` | `hunter.vendor.colorama.ansi.AnsiCursor.BACK` | دالة |
| `هونتير_فيندور_كولوراما_انسي_انسي_كورسور_DOWN` | `hunter.vendor.colorama.ansi.AnsiCursor.DOWN` | دالة |
| `هونتير_فيندور_كولوراما_انسي_انسي_كورسور_POS` | `hunter.vendor.colorama.ansi.AnsiCursor.POS` | دالة |
| `هونتير_فيندور_كولوراما_انسي_انسي_كورسور_UP` | `hunter.vendor.colorama.ansi.AnsiCursor.UP` | دالة |
| `هونتير_فيندور_كولوراما_انسي_انسي_كورسور_فوروارد` | `hunter.vendor.colorama.ansi.AnsiCursor.FORWARD` | دالة |
| `هونتير_فيندور_كولوراما_انسي_ضبط_تيتل` | `hunter.vendor.colorama.ansi.set_title` | دالة |
| `هونتير_فيندور_كولوراما_انسي_كود_إلى_تشارس` | `hunter.vendor.colorama.ansi.code_to_chars` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32` | `hunter.vendor.colorama.ansitowin32.AnsiToWin32` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_استدعاء_وين_32` | `hunter.vendor.colorama.ansitowin32.AnsiToWin32.call_win32` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_اكتب` | `hunter.vendor.colorama.ansitowin32.AnsiToWin32.write` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_اكتب_اند_كونفيرت` | `hunter.vendor.colorama.ansitowin32.AnsiToWin32.write_and_convert` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_اكتب_بلين_نص` | `hunter.vendor.colorama.ansitowin32.AnsiToWin32.write_plain_text` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_جلب_وين_32_كالس` | `hunter.vendor.colorama.ansitowin32.AnsiToWin32.get_win32_calls` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_ريسيت_كل` | `hunter.vendor.colorama.ansitowin32.AnsiToWin32.reset_all` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_شاولد_وراب` | `hunter.vendor.colorama.ansitowin32.AnsiToWin32.should_wrap` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_كونفيرت_انسي` | `hunter.vendor.colorama.ansitowin32.AnsiToWin32.convert_ansi` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_كونفيرت_وسك` | `hunter.vendor.colorama.ansitowin32.AnsiToWin32.convert_osc` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_يكستراكت_بارامس` | `hunter.vendor.colorama.ansitowin32.AnsiToWin32.extract_params` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_تدفق_غلاف` | `hunter.vendor.colorama.ansitowin32.StreamWrapper` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_تدفق_غلاف_اكتب` | `hunter.vendor.colorama.ansitowin32.StreamWrapper.write` | دالة |
| `هونتير_فيندور_كولوراما_انسيتوين_32_تدفق_غلاف_يساتي` | `hunter.vendor.colorama.ansitowin32.StreamWrapper.isatty` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم` | `hunter.vendor.colorama.winterm.WinTerm` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_باك` | `hunter.vendor.colorama.winterm.WinTerm.back` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_جلب_اترس` | `hunter.vendor.colorama.winterm.WinTerm.get_attrs` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_جلب_بوسيتيون` | `hunter.vendor.colorama.winterm.WinTerm.get_position` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ريسيت_كل` | `hunter.vendor.colorama.winterm.WinTerm.reset_all` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ستيل` | `hunter.vendor.colorama.winterm.WinTerm.style` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ضبط_اترس` | `hunter.vendor.colorama.winterm.WinTerm.set_attrs` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ضبط_تيتل` | `hunter.vendor.colorama.winterm.WinTerm.set_title` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ضبط_كورسور_بوسيتيون` | `hunter.vendor.colorama.winterm.WinTerm.set_cursor_position` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ضبط_كونسول` | `hunter.vendor.colorama.winterm.WinTerm.set_console` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_فور` | `hunter.vendor.colorama.winterm.WinTerm.fore` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_كورسور_ادجوست` | `hunter.vendor.colorama.winterm.WinTerm.cursor_adjust` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_يراس_سطر` | `hunter.vendor.colorama.winterm.WinTerm.erase_line` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_يراس_سكرين` | `hunter.vendor.colorama.winterm.WinTerm.erase_screen` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_ستيل` | `hunter.vendor.colorama.winterm.WinStyle` | دالة |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_كولور` | `hunter.vendor.colorama.winterm.WinColor` | دالة |
| `هونتير_فيندور_كولوراما_ينيتياليس_دينيت` | `hunter.vendor.colorama.initialise.deinit` | دالة |
| `هونتير_فيندور_كولوراما_ينيتياليس_ريسيت_كل` | `hunter.vendor.colorama.initialise.reset_all` | دالة |
| `هونتير_فيندور_كولوراما_ينيتياليس_رينيت` | `hunter.vendor.colorama.initialise.reinit` | دالة |
| `هونتير_فيندور_كولوراما_ينيتياليس_كولوراما_نص` | `hunter.vendor.colorama.initialise.colorama_text` | دالة |
| `هونتير_فيندور_كولوراما_ينيتياليس_وراب_تدفق` | `hunter.vendor.colorama.initialise.wrap_stream` | دالة |
| `هونتير_فيندور_كولوراما_ينيتياليس_ينيت` | `hunter.vendor.colorama.initialise.init` | دالة |
| `هونتير_نوت` | `hunter.Not` | دالة |
| `هونتير_وتيل_تكرار_سيمبولس` | `hunter.util.iter_symbols` | دالة |
| `هونتير_وتيل_جلب_ارجومينتس` | `hunter.util.get_arguments` | دالة |
| `هونتير_وتيل_جلب_فونك_ين_مرو` | `hunter.util.get_func_in_mro` | دالة |
| `هونتير_وتيل_ساف_ريبر` | `hunter.util.safe_repr` | دالة |
| `هونتير_وتيل_سطّح` | `hunter.util.flatten` | دالة |
| `هونتير_وتيل_فرام_مكرر` | `hunter.util.frame_iterator` | دالة |
| `هونتير_وتيل_مخزّن_بروبيرتي` | `hunter.util.cached_property` | دالة |
| `هونتير_وتيل_يف_سام_كود` | `hunter.util.if_same_code` | دالة |
| `هونتير_ور` | `hunter.Or` | دالة |
| `هونتير_وراب` | `hunter.wrap` | دالة |
| `هونتير_يفينت_يفينت` | `hunter.event.Event` | دالة |
| `هونتير_يفينت_يفينت_ثريدنام` | `hunter.event.Event.threadname` | دالة |
| `هونتير_يفينت_يفينت_ثريديد` | `hunter.event.Event.threadid` | دالة |
| `هونتير_يفينت_يفينت_جلوبالس` | `hunter.event.Event.globals` | دالة |
| `هونتير_يفينت_يفينت_ديتاتش` | `hunter.event.Event.detach` | دالة |
| `هونتير_يفينت_يفينت_ساورك` | `hunter.event.Event.source` | دالة |
| `هونتير_يفينت_يفينت_ستدليب` | `hunter.event.Event.stdlib` | دالة |
| `هونتير_يفينت_يفينت_فولساورك` | `hunter.event.Event.fullsource` | دالة |
| `هونتير_يفينت_يفينت_فونكتيون` | `hunter.event.Event.function` | دالة |
| `هونتير_يفينت_يفينت_فونكتيون_وبجيكت` | `hunter.event.Event.function_object` | دالة |
| `هونتير_يفينت_يفينت_فيلينام` | `hunter.event.Event.filename` | دالة |
| `هونتير_يفينت_يفينت_كلون` | `hunter.event.Event.clone` | دالة |
| `هونتير_يفينت_يفينت_كود` | `hunter.event.Event.code` | دالة |
| `هونتير_يفينت_يفينت_لوكالس` | `hunter.event.Event.locals` | دالة |
| `هونتير_يفينت_يفينت_لينينو` | `hunter.event.Event.lineno` | دالة |
| `هونتير_يفينت_يفينت_مودول` | `hunter.event.Event.module` | دالة |
| `هونتير_يفينت_يفينت_ينستروكتيون` | `hunter.event.Event.instruction` | دالة |
| `هونتير_يفينت_يلد_أسطر` | `hunter.event.yield_lines` | دالة |
| `هونتير_فيندور_كولوراما_انسي_BEL` | `hunter.vendor.colorama.ansi.BEL` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_CSI` | `hunter.vendor.colorama.ansi.CSI` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_OSC` | `hunter.vendor.colorama.ansi.OSC` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_BLACK` | `hunter.vendor.colorama.ansi.AnsiBack.BLACK` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_BLUE` | `hunter.vendor.colorama.ansi.AnsiBack.BLUE` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_CYAN` | `hunter.vendor.colorama.ansi.AnsiBack.CYAN` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_GREEN` | `hunter.vendor.colorama.ansi.AnsiBack.GREEN` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_RED` | `hunter.vendor.colorama.ansi.AnsiBack.RED` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_RESET` | `hunter.vendor.colorama.ansi.AnsiBack.RESET` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_WHITE` | `hunter.vendor.colorama.ansi.AnsiBack.WHITE` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتبلاك_EX` | `hunter.vendor.colorama.ansi.AnsiBack.LIGHTBLACK_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتبلوي_EX` | `hunter.vendor.colorama.ansi.AnsiBack.LIGHTBLUE_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتجرين_EX` | `hunter.vendor.colorama.ansi.AnsiBack.LIGHTGREEN_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتريد_EX` | `hunter.vendor.colorama.ansi.AnsiBack.LIGHTRED_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتسيان_EX` | `hunter.vendor.colorama.ansi.AnsiBack.LIGHTCYAN_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتماجينتا_EX` | `hunter.vendor.colorama.ansi.AnsiBack.LIGHTMAGENTA_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتوهيت_EX` | `hunter.vendor.colorama.ansi.AnsiBack.LIGHTWHITE_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتيلو_EX` | `hunter.vendor.colorama.ansi.AnsiBack.LIGHTYELLOW_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_ماجينتا` | `hunter.vendor.colorama.ansi.AnsiBack.MAGENTA` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_باك_يلو` | `hunter.vendor.colorama.ansi.AnsiBack.YELLOW` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_ستيل_DIM` | `hunter.vendor.colorama.ansi.AnsiStyle.DIM` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_ستيل_RESET_ALL` | `hunter.vendor.colorama.ansi.AnsiStyle.RESET_ALL` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_ستيل_بريغت` | `hunter.vendor.colorama.ansi.AnsiStyle.BRIGHT` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_ستيل_نورمال` | `hunter.vendor.colorama.ansi.AnsiStyle.NORMAL` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_BLACK` | `hunter.vendor.colorama.ansi.AnsiFore.BLACK` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_BLUE` | `hunter.vendor.colorama.ansi.AnsiFore.BLUE` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_CYAN` | `hunter.vendor.colorama.ansi.AnsiFore.CYAN` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_GREEN` | `hunter.vendor.colorama.ansi.AnsiFore.GREEN` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_RED` | `hunter.vendor.colorama.ansi.AnsiFore.RED` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_RESET` | `hunter.vendor.colorama.ansi.AnsiFore.RESET` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_WHITE` | `hunter.vendor.colorama.ansi.AnsiFore.WHITE` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتبلاك_EX` | `hunter.vendor.colorama.ansi.AnsiFore.LIGHTBLACK_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتبلوي_EX` | `hunter.vendor.colorama.ansi.AnsiFore.LIGHTBLUE_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتجرين_EX` | `hunter.vendor.colorama.ansi.AnsiFore.LIGHTGREEN_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتريد_EX` | `hunter.vendor.colorama.ansi.AnsiFore.LIGHTRED_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتسيان_EX` | `hunter.vendor.colorama.ansi.AnsiFore.LIGHTCYAN_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتماجينتا_EX` | `hunter.vendor.colorama.ansi.AnsiFore.LIGHTMAGENTA_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتوهيت_EX` | `hunter.vendor.colorama.ansi.AnsiFore.LIGHTWHITE_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتيلو_EX` | `hunter.vendor.colorama.ansi.AnsiFore.LIGHTYELLOW_EX` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_ماجينتا` | `hunter.vendor.colorama.ansi.AnsiFore.MAGENTA` | ثابت |
| `هونتير_فيندور_كولوراما_انسي_انسي_فور_يلو` | `hunter.vendor.colorama.ansi.AnsiFore.YELLOW` | ثابت |
| `هونتير_فيندور_كولوراما_انسيتوين_32_BEL` | `hunter.vendor.colorama.ansitowin32.BEL` | ثابت |
| `هونتير_فيندور_كولوراما_وين_32_ستداوت` | `hunter.vendor.colorama.win32.STDOUT` | ثابت |
| `هونتير_فيندور_كولوراما_وين_32_ستدير` | `hunter.vendor.colorama.win32.STDERR` | ثابت |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_ستيل_بريغت` | `hunter.vendor.colorama.winterm.WinStyle.BRIGHT` | ثابت |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_ستيل_بريغت_باكجراوند` | `hunter.vendor.colorama.winterm.WinStyle.BRIGHT_BACKGROUND` | ثابت |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_ستيل_نورمال` | `hunter.vendor.colorama.winterm.WinStyle.NORMAL` | ثابت |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_BLACK` | `hunter.vendor.colorama.winterm.WinColor.BLACK` | ثابت |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_BLUE` | `hunter.vendor.colorama.winterm.WinColor.BLUE` | ثابت |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_CYAN` | `hunter.vendor.colorama.winterm.WinColor.CYAN` | ثابت |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_GREEN` | `hunter.vendor.colorama.winterm.WinColor.GREEN` | ثابت |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_GREY` | `hunter.vendor.colorama.winterm.WinColor.GREY` | ثابت |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_RED` | `hunter.vendor.colorama.winterm.WinColor.RED` | ثابت |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_ماجينتا` | `hunter.vendor.colorama.winterm.WinColor.MAGENTA` | ثابت |
| `هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_يلو` | `hunter.vendor.colorama.winterm.WinColor.YELLOW` | ثابت |
| `هونتير_وتيل_CO_فارارجس` | `hunter.util.CO_VARARGS` | ثابت |
| `هونتير_وتيل_CO_فاركيوردس` | `hunter.util.CO_VARKEYWORDS` | ثابت |
