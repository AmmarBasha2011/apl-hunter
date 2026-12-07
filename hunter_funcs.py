"""مولّد تلقائياً — مكتبة hunter لـ APL.

مكتبة hunter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hunter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HUNTER_FUNCS = {
    "هونتير_Q": "hunter.Q",
    "هونتير_إعداد_افتراضي": "hunter.config.Default",
    "هونتير_إعداد_افتراضي_ريسولف": "hunter.config.Default.resolve",
    "هونتير_إعداد_ريسولف": "hunter.config.resolve",
    "هونتير_إيقاف": "hunter.Stop",
    "هونتير_إيقاف_2": "hunter.stop",
    "هونتير_اكتيونس_استدعاء_برينتير": "hunter.actions.CallPrinter",
    "هونتير_اكتيونس_استدعاء_برينتير_كلينوب": "hunter.actions.CallPrinter.cleanup",
    "هونتير_اكتيونس_اكتيون": "hunter.actions.Action",
    "هونتير_اكتيونس_خطأ_سنوبير": "hunter.actions.ErrorSnooper",
    "هونتير_اكتيونس_خطأ_سنوبير_فرّغ_يفينتس": "hunter.actions.ErrorSnooper.dump_events",
    "هونتير_اكتيونس_ديبوجير": "hunter.actions.Debugger",
    "هونتير_اكتيونس_ستاك_برينتير": "hunter.actions.StackPrinter",
    "هونتير_اكتيونس_فارس_برينتير": "hunter.actions.VarsPrinter",
    "هونتير_اكتيونس_فارس_سنوبير": "hunter.actions.VarsSnooper",
    "هونتير_اكتيونس_كسول_يمبورت_بدب": "hunter.actions.LazyImportPdb",
    "هونتير_اكتيونس_كود_برينتير": "hunter.actions.CodePrinter",
    "هونتير_اكتيونس_كولور_تدفق_اكتيون": "hunter.actions.ColorStreamAction",
    "هونتير_اكتيونس_كولور_تدفق_اكتيون_اوتبوت": "hunter.actions.ColorStreamAction.output",
    "هونتير_اكتيونس_كولور_تدفق_اكتيون_بيد_بريفيكس": "hunter.actions.ColorStreamAction.pid_prefix",
    "هونتير_اكتيونس_كولور_تدفق_اكتيون_تري_ريبر": "hunter.actions.ColorStreamAction.try_repr",
    "هونتير_اكتيونس_كولور_تدفق_اكتيون_تري_ساورك": "hunter.actions.ColorStreamAction.try_source",
    "هونتير_اكتيونس_كولور_تدفق_اكتيون_تري_نص": "hunter.actions.ColorStreamAction.try_str",
    "هونتير_اكتيونس_كولور_تدفق_اكتيون_ثريد_بريفيكس": "hunter.actions.ColorStreamAction.thread_prefix",
    "هونتير_اكتيونس_كولور_تدفق_اكتيون_فيلينام_بريفيكس": "hunter.actions.ColorStreamAction.filename_prefix",
    "هونتير_اكتيونس_كولور_تدفق_اكتيون_كلينوب": "hunter.actions.ColorStreamAction.cleanup",
    "هونتير_اكتيونس_مانهول": "hunter.actions.Manhole",
    "هونتير_اند": "hunter.And",
    "هونتير_باكلوج": "hunter.Backlog",
    "هونتير_بريديكاتيس_أساس_محمول": "hunter.predicates.BasePredicate",
    "هونتير_بريديكاتيس_اند": "hunter.predicates.And",
    "هونتير_بريديكاتيس_باكلوج": "hunter.predicates.Backlog",
    "هونتير_بريديكاتيس_باكلوج_صفّي": "hunter.predicates.Backlog.filter",
    "هونتير_بريديكاتيس_فروم": "hunter.predicates.From",
    "هونتير_بريديكاتيس_كويري": "hunter.predicates.Query",
    "هونتير_بريديكاتيس_نوت": "hunter.predicates.Not",
    "هونتير_بريديكاتيس_ور": "hunter.predicates.Or",
    "هونتير_بريديكاتيس_وهين": "hunter.predicates.When",
    "هونتير_تراسير_تراسير": "hunter.tracer.Tracer",
    "هونتير_تراسير_تراسير_إيقاف": "hunter.tracer.Tracer.stop",
    "هونتير_تراسير_تراسير_تراك": "hunter.tracer.Tracer.trace",
    "هونتير_تراك": "hunter.trace",
    "هونتير_حمّل_إعداد": "hunter.load_config",
    "هونتير_ريموت_جدب_بوتستراب": "hunter.remote.gdb_bootstrap",
    "هونتير_ريموت_ريموت_تدفق": "hunter.remote.RemoteStream",
    "هونتير_ريموت_ريموت_تدفق_اكتب": "hunter.remote.RemoteStream.write",
    "هونتير_ريموت_ريموت_تدفق_فلوش": "hunter.remote.RemoteStream.flush",
    "هونتير_ريموت_ريموت_تدفق_يساتي": "hunter.remote.RemoteStream.isatty",
    "هونتير_ريموت_عطّل": "hunter.remote.deactivate",
    "هونتير_ريموت_فعّل": "hunter.remote.activate",
    "هونتير_ريموت_كونيكت_مانهول": "hunter.remote.connect_manhole",
    "هونتير_ريموت_مانهول_بوتستراب": "hunter.remote.manhole_bootstrap",
    "هونتير_ريموت_مين": "hunter.remote.main",
    "هونتير_ريموت_ينستال": "hunter.remote.install",
    "هونتير_فروم": "hunter.From",
    "هونتير_فيندور_كولوراما_انسي_امسح_سطر": "hunter.vendor.colorama.ansi.clear_line",
    "هونتير_فيندور_كولوراما_انسي_امسح_سكرين": "hunter.vendor.colorama.ansi.clear_screen",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك": "hunter.vendor.colorama.ansi.AnsiBack",
    "هونتير_فيندور_كولوراما_انسي_انسي_ستيل": "hunter.vendor.colorama.ansi.AnsiStyle",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور": "hunter.vendor.colorama.ansi.AnsiFore",
    "هونتير_فيندور_كولوراما_انسي_انسي_كوديس": "hunter.vendor.colorama.ansi.AnsiCodes",
    "هونتير_فيندور_كولوراما_انسي_انسي_كورسور": "hunter.vendor.colorama.ansi.AnsiCursor",
    "هونتير_فيندور_كولوراما_انسي_انسي_كورسور_BACK": "hunter.vendor.colorama.ansi.AnsiCursor.BACK",
    "هونتير_فيندور_كولوراما_انسي_انسي_كورسور_DOWN": "hunter.vendor.colorama.ansi.AnsiCursor.DOWN",
    "هونتير_فيندور_كولوراما_انسي_انسي_كورسور_POS": "hunter.vendor.colorama.ansi.AnsiCursor.POS",
    "هونتير_فيندور_كولوراما_انسي_انسي_كورسور_UP": "hunter.vendor.colorama.ansi.AnsiCursor.UP",
    "هونتير_فيندور_كولوراما_انسي_انسي_كورسور_فوروارد": "hunter.vendor.colorama.ansi.AnsiCursor.FORWARD",
    "هونتير_فيندور_كولوراما_انسي_ضبط_تيتل": "hunter.vendor.colorama.ansi.set_title",
    "هونتير_فيندور_كولوراما_انسي_كود_إلى_تشارس": "hunter.vendor.colorama.ansi.code_to_chars",
    "هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32": "hunter.vendor.colorama.ansitowin32.AnsiToWin32",
    "هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_استدعاء_وين_32": "hunter.vendor.colorama.ansitowin32.AnsiToWin32.call_win32",
    "هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_اكتب": "hunter.vendor.colorama.ansitowin32.AnsiToWin32.write",
    "هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_اكتب_اند_كونفيرت": "hunter.vendor.colorama.ansitowin32.AnsiToWin32.write_and_convert",
    "هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_اكتب_بلين_نص": "hunter.vendor.colorama.ansitowin32.AnsiToWin32.write_plain_text",
    "هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_جلب_وين_32_كالس": "hunter.vendor.colorama.ansitowin32.AnsiToWin32.get_win32_calls",
    "هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_ريسيت_كل": "hunter.vendor.colorama.ansitowin32.AnsiToWin32.reset_all",
    "هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_شاولد_وراب": "hunter.vendor.colorama.ansitowin32.AnsiToWin32.should_wrap",
    "هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_كونفيرت_انسي": "hunter.vendor.colorama.ansitowin32.AnsiToWin32.convert_ansi",
    "هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_كونفيرت_وسك": "hunter.vendor.colorama.ansitowin32.AnsiToWin32.convert_osc",
    "هونتير_فيندور_كولوراما_انسيتوين_32_انسي_إلى_وين_32_يكستراكت_بارامس": "hunter.vendor.colorama.ansitowin32.AnsiToWin32.extract_params",
    "هونتير_فيندور_كولوراما_انسيتوين_32_تدفق_غلاف": "hunter.vendor.colorama.ansitowin32.StreamWrapper",
    "هونتير_فيندور_كولوراما_انسيتوين_32_تدفق_غلاف_اكتب": "hunter.vendor.colorama.ansitowin32.StreamWrapper.write",
    "هونتير_فيندور_كولوراما_انسيتوين_32_تدفق_غلاف_يساتي": "hunter.vendor.colorama.ansitowin32.StreamWrapper.isatty",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم": "hunter.vendor.colorama.winterm.WinTerm",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_باك": "hunter.vendor.colorama.winterm.WinTerm.back",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_جلب_اترس": "hunter.vendor.colorama.winterm.WinTerm.get_attrs",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_جلب_بوسيتيون": "hunter.vendor.colorama.winterm.WinTerm.get_position",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ريسيت_كل": "hunter.vendor.colorama.winterm.WinTerm.reset_all",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ستيل": "hunter.vendor.colorama.winterm.WinTerm.style",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ضبط_اترس": "hunter.vendor.colorama.winterm.WinTerm.set_attrs",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ضبط_تيتل": "hunter.vendor.colorama.winterm.WinTerm.set_title",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ضبط_كورسور_بوسيتيون": "hunter.vendor.colorama.winterm.WinTerm.set_cursor_position",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_ضبط_كونسول": "hunter.vendor.colorama.winterm.WinTerm.set_console",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_فور": "hunter.vendor.colorama.winterm.WinTerm.fore",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_كورسور_ادجوست": "hunter.vendor.colorama.winterm.WinTerm.cursor_adjust",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_يراس_سطر": "hunter.vendor.colorama.winterm.WinTerm.erase_line",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_تيرم_يراس_سكرين": "hunter.vendor.colorama.winterm.WinTerm.erase_screen",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_ستيل": "hunter.vendor.colorama.winterm.WinStyle",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_كولور": "hunter.vendor.colorama.winterm.WinColor",
    "هونتير_فيندور_كولوراما_ينيتياليس_دينيت": "hunter.vendor.colorama.initialise.deinit",
    "هونتير_فيندور_كولوراما_ينيتياليس_ريسيت_كل": "hunter.vendor.colorama.initialise.reset_all",
    "هونتير_فيندور_كولوراما_ينيتياليس_رينيت": "hunter.vendor.colorama.initialise.reinit",
    "هونتير_فيندور_كولوراما_ينيتياليس_كولوراما_نص": "hunter.vendor.colorama.initialise.colorama_text",
    "هونتير_فيندور_كولوراما_ينيتياليس_وراب_تدفق": "hunter.vendor.colorama.initialise.wrap_stream",
    "هونتير_فيندور_كولوراما_ينيتياليس_ينيت": "hunter.vendor.colorama.initialise.init",
    "هونتير_نوت": "hunter.Not",
    "هونتير_وتيل_تكرار_سيمبولس": "hunter.util.iter_symbols",
    "هونتير_وتيل_جلب_ارجومينتس": "hunter.util.get_arguments",
    "هونتير_وتيل_جلب_فونك_ين_مرو": "hunter.util.get_func_in_mro",
    "هونتير_وتيل_ساف_ريبر": "hunter.util.safe_repr",
    "هونتير_وتيل_سطّح": "hunter.util.flatten",
    "هونتير_وتيل_فرام_مكرر": "hunter.util.frame_iterator",
    "هونتير_وتيل_مخزّن_بروبيرتي": "hunter.util.cached_property",
    "هونتير_وتيل_يف_سام_كود": "hunter.util.if_same_code",
    "هونتير_ور": "hunter.Or",
    "هونتير_وراب": "hunter.wrap",
    "هونتير_يفينت_يفينت": "hunter.event.Event",
    "هونتير_يفينت_يفينت_ثريدنام": "hunter.event.Event.threadname",
    "هونتير_يفينت_يفينت_ثريديد": "hunter.event.Event.threadid",
    "هونتير_يفينت_يفينت_جلوبالس": "hunter.event.Event.globals",
    "هونتير_يفينت_يفينت_ديتاتش": "hunter.event.Event.detach",
    "هونتير_يفينت_يفينت_ساورك": "hunter.event.Event.source",
    "هونتير_يفينت_يفينت_ستدليب": "hunter.event.Event.stdlib",
    "هونتير_يفينت_يفينت_فولساورك": "hunter.event.Event.fullsource",
    "هونتير_يفينت_يفينت_فونكتيون": "hunter.event.Event.function",
    "هونتير_يفينت_يفينت_فونكتيون_وبجيكت": "hunter.event.Event.function_object",
    "هونتير_يفينت_يفينت_فيلينام": "hunter.event.Event.filename",
    "هونتير_يفينت_يفينت_كلون": "hunter.event.Event.clone",
    "هونتير_يفينت_يفينت_كود": "hunter.event.Event.code",
    "هونتير_يفينت_يفينت_لوكالس": "hunter.event.Event.locals",
    "هونتير_يفينت_يفينت_لينينو": "hunter.event.Event.lineno",
    "هونتير_يفينت_يفينت_مودول": "hunter.event.Event.module",
    "هونتير_يفينت_يفينت_ينستروكتيون": "hunter.event.Event.instruction",
    "هونتير_يفينت_يلد_أسطر": "hunter.event.yield_lines",
}

HUNTER_CONSTS = {
    "هونتير_فيندور_كولوراما_انسي_BEL": "hunter.vendor.colorama.ansi.BEL",
    "هونتير_فيندور_كولوراما_انسي_CSI": "hunter.vendor.colorama.ansi.CSI",
    "هونتير_فيندور_كولوراما_انسي_OSC": "hunter.vendor.colorama.ansi.OSC",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_BLACK": "hunter.vendor.colorama.ansi.AnsiBack.BLACK",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_BLUE": "hunter.vendor.colorama.ansi.AnsiBack.BLUE",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_CYAN": "hunter.vendor.colorama.ansi.AnsiBack.CYAN",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_GREEN": "hunter.vendor.colorama.ansi.AnsiBack.GREEN",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_RED": "hunter.vendor.colorama.ansi.AnsiBack.RED",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_RESET": "hunter.vendor.colorama.ansi.AnsiBack.RESET",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_WHITE": "hunter.vendor.colorama.ansi.AnsiBack.WHITE",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتبلاك_EX": "hunter.vendor.colorama.ansi.AnsiBack.LIGHTBLACK_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتبلوي_EX": "hunter.vendor.colorama.ansi.AnsiBack.LIGHTBLUE_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتجرين_EX": "hunter.vendor.colorama.ansi.AnsiBack.LIGHTGREEN_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتريد_EX": "hunter.vendor.colorama.ansi.AnsiBack.LIGHTRED_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتسيان_EX": "hunter.vendor.colorama.ansi.AnsiBack.LIGHTCYAN_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتماجينتا_EX": "hunter.vendor.colorama.ansi.AnsiBack.LIGHTMAGENTA_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتوهيت_EX": "hunter.vendor.colorama.ansi.AnsiBack.LIGHTWHITE_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_ليغتيلو_EX": "hunter.vendor.colorama.ansi.AnsiBack.LIGHTYELLOW_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_ماجينتا": "hunter.vendor.colorama.ansi.AnsiBack.MAGENTA",
    "هونتير_فيندور_كولوراما_انسي_انسي_باك_يلو": "hunter.vendor.colorama.ansi.AnsiBack.YELLOW",
    "هونتير_فيندور_كولوراما_انسي_انسي_ستيل_DIM": "hunter.vendor.colorama.ansi.AnsiStyle.DIM",
    "هونتير_فيندور_كولوراما_انسي_انسي_ستيل_RESET_ALL": "hunter.vendor.colorama.ansi.AnsiStyle.RESET_ALL",
    "هونتير_فيندور_كولوراما_انسي_انسي_ستيل_بريغت": "hunter.vendor.colorama.ansi.AnsiStyle.BRIGHT",
    "هونتير_فيندور_كولوراما_انسي_انسي_ستيل_نورمال": "hunter.vendor.colorama.ansi.AnsiStyle.NORMAL",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_BLACK": "hunter.vendor.colorama.ansi.AnsiFore.BLACK",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_BLUE": "hunter.vendor.colorama.ansi.AnsiFore.BLUE",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_CYAN": "hunter.vendor.colorama.ansi.AnsiFore.CYAN",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_GREEN": "hunter.vendor.colorama.ansi.AnsiFore.GREEN",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_RED": "hunter.vendor.colorama.ansi.AnsiFore.RED",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_RESET": "hunter.vendor.colorama.ansi.AnsiFore.RESET",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_WHITE": "hunter.vendor.colorama.ansi.AnsiFore.WHITE",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتبلاك_EX": "hunter.vendor.colorama.ansi.AnsiFore.LIGHTBLACK_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتبلوي_EX": "hunter.vendor.colorama.ansi.AnsiFore.LIGHTBLUE_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتجرين_EX": "hunter.vendor.colorama.ansi.AnsiFore.LIGHTGREEN_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتريد_EX": "hunter.vendor.colorama.ansi.AnsiFore.LIGHTRED_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتسيان_EX": "hunter.vendor.colorama.ansi.AnsiFore.LIGHTCYAN_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتماجينتا_EX": "hunter.vendor.colorama.ansi.AnsiFore.LIGHTMAGENTA_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتوهيت_EX": "hunter.vendor.colorama.ansi.AnsiFore.LIGHTWHITE_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_ليغتيلو_EX": "hunter.vendor.colorama.ansi.AnsiFore.LIGHTYELLOW_EX",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_ماجينتا": "hunter.vendor.colorama.ansi.AnsiFore.MAGENTA",
    "هونتير_فيندور_كولوراما_انسي_انسي_فور_يلو": "hunter.vendor.colorama.ansi.AnsiFore.YELLOW",
    "هونتير_فيندور_كولوراما_انسيتوين_32_BEL": "hunter.vendor.colorama.ansitowin32.BEL",
    "هونتير_فيندور_كولوراما_وين_32_ستداوت": "hunter.vendor.colorama.win32.STDOUT",
    "هونتير_فيندور_كولوراما_وين_32_ستدير": "hunter.vendor.colorama.win32.STDERR",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_ستيل_بريغت": "hunter.vendor.colorama.winterm.WinStyle.BRIGHT",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_ستيل_بريغت_باكجراوند": "hunter.vendor.colorama.winterm.WinStyle.BRIGHT_BACKGROUND",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_ستيل_نورمال": "hunter.vendor.colorama.winterm.WinStyle.NORMAL",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_BLACK": "hunter.vendor.colorama.winterm.WinColor.BLACK",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_BLUE": "hunter.vendor.colorama.winterm.WinColor.BLUE",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_CYAN": "hunter.vendor.colorama.winterm.WinColor.CYAN",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_GREEN": "hunter.vendor.colorama.winterm.WinColor.GREEN",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_GREY": "hunter.vendor.colorama.winterm.WinColor.GREY",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_RED": "hunter.vendor.colorama.winterm.WinColor.RED",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_ماجينتا": "hunter.vendor.colorama.winterm.WinColor.MAGENTA",
    "هونتير_فيندور_كولوراما_وينتيرم_وين_كولور_يلو": "hunter.vendor.colorama.winterm.WinColor.YELLOW",
    "هونتير_وتيل_CO_فارارجس": "hunter.util.CO_VARARGS",
    "هونتير_وتيل_CO_فاركيوردس": "hunter.util.CO_VARKEYWORDS",
}

IMPORT_MODULES = ['hunter', 'hunter.actions', 'hunter.config', 'hunter.event', 'hunter.predicates', 'hunter.remote', 'hunter.tracer', 'hunter.util', 'hunter.vendor.colorama.ansi', 'hunter.vendor.colorama.ansitowin32', 'hunter.vendor.colorama.initialise', 'hunter.vendor.colorama.win32', 'hunter.vendor.colorama.winterm']
IMPORT_CHECK = r"(?<![\w.])(?:hunter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HUNTER_HELP = [
    "# hunter - مكتبة hunter للغة APL",
]

_HUNTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hunter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HUNTER_CONSTS:
        return HUNTER_CONSTS[word]
    if word in HUNTER_FUNCS:
        return HUNTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HUNTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HUNTER_TOKEN.sub(_hunter_replace, text)
