"""مولّد تلقائياً — مكتبة appledict2semantic لـ APL.

مكتبة appledict2semantic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية appledict2semantic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APPLEDICT2SEMANTIC_FUNCS = {
    "ابليديكت_2_سيمانتيك_مين_ملف_وركير": "appledict2semantic.main.file_worker",
    "ابليديكت_2_سيمانتيك_مين_مين": "appledict2semantic.main.main",
    "ابليديكت_2_سيمانتيك_هيلبيرس_بروسيس_ديفينيتيون_فراسيس_جمّع_كسو_0_بلوكس": "appledict2semantic.helpers.process_definition_phrases.group_xo0_blocks",
    "ابليديكت_2_سيمانتيك_هيلبيرس_بروسيس_ديفينيتيون_فراسيس_كونفيرت_سوبسينسيس_إلى_قائمة": "appledict2semantic.helpers.process_definition_phrases.convert_subsenses_to_list",
    "ابليديكت_2_سيمانتيك_هيلبيرس_بروسيس_ديفينيتيون_فراسيس_كونفيرت_كس_كسو_بلوكس": "appledict2semantic.helpers.process_definition_phrases.convert_x_xo_blocks",
    "ابليديكت_2_سيمانتيك_هيلبيرس_بروسيس_ديفينيتيون_فراسيس_كونفيرت_كسو_1_إلى_قائمة": "appledict2semantic.helpers.process_definition_phrases.convert_xo1_to_list",
    "ابليديكت_2_سيمانتيك_هيلبيرس_بروسيس_مين_ديفينيتيون_إنشاء_لي_ويث_كونتينتس": "appledict2semantic.helpers.process_main_definition.create_li_with_contents",
    "ابليديكت_2_سيمانتيك_هيلبيرس_بروسيس_مين_ديفينيتيون_بروسيس_ت_كور_بلوكس": "appledict2semantic.helpers.process_main_definition.process_t_core_blocks",
    "ابليديكت_2_سيمانتيك_هيلبيرس_بروسيس_مين_ديفينيتيون_بروسيس_سي_2_بلوكس": "appledict2semantic.helpers.process_main_definition.process_se2_blocks",
    "ابليديكت_2_سيمانتيك_هيلبيرس_بروسيس_مين_ديفينيتيون_كونفيرت_تاج": "appledict2semantic.helpers.process_main_definition.convert_tag",
    "ابليديكت_2_سيمانتيك_هيلبيرس_بروسيس_مين_ديفينيتيون_كونفيرت_سينسيس_إلى_قائمة": "appledict2semantic.helpers.process_main_definition.convert_senses_to_list",
    "ابليديكت_2_سيمانتيك_هيلبيرس_بروسيس_مين_ديفينيتيون_يملك_كلاسيس": "appledict2semantic.helpers.process_main_definition.has_classes",
    "ابليديكت_2_سيمانتيك_هيلبيرس_بروسيس_هتمل_بروسيس_هتمل": "appledict2semantic.helpers.process_html.process_html",
    "ابليديكت_2_سيمانتيك_هيلبيرس_سبان_كونفيرتيرس_كونفيرت_ابل_سبان_ستيليس": "appledict2semantic.helpers.span_converters.convert_apple_span_styles",
    "ابليديكت_2_سيمانتيك_هيلبيرس_سبان_كونفيرتيرس_كونفيرت_سبان_ستيليس": "appledict2semantic.helpers.span_converters.convert_span_styles",
    "ابليديكت_2_سيمانتيك_هيلبيرس_سبان_كونفيرتيرس_هل_ينسيد_يج": "appledict2semantic.helpers.span_converters.is_inside_eg",
    "ابليديكت_2_سيمانتيك_هيلبيرس_سبان_كونفيرتيرس_وراب_ويث_تاجس": "appledict2semantic.helpers.span_converters.wrap_with_tags",
    "ابليديكت_2_سيمانتيك_هيلبيرس_سبان_كونفيرتيرس_وراب_ويث_تاجس_بريسيرفينج_كونتينت": "appledict2semantic.helpers.span_converters.wrap_with_tags_preserving_content",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلاس_تشيك_جد_ونكنون_كلاسيس_ين_ملف": "appledict2semantic.helpers.class_check.find_unknown_classes_in_file",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلاس_تشيك_هل_كلاس": "appledict2semantic.helpers.class_check.is_class",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلاس_تشيك_يملك_كل_كلاسيس": "appledict2semantic.helpers.class_check.has_all_classes",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_احذف_بوليت_سبانس": "appledict2semantic.helpers.cleanup.remove_bullet_spans",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_احذف_يمبتي_تاجس": "appledict2semantic.helpers.cleanup.remove_empty_tags",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_ستريب_تيتل_وهيتيسباك": "appledict2semantic.helpers.cleanup.strip_title_whitespace",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كلين_اتريبوتيس": "appledict2semantic.helpers.cleanup.clean_attributes",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كلينوب_ستوف": "appledict2semantic.helpers.cleanup.cleanup_stuff",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كونفيرت_ديريفاتيفيس_بلوك": "appledict2semantic.helpers.cleanup.convert_derivatives_block",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كونفيرت_فراس_وريجين_إلى_ب": "appledict2semantic.helpers.cleanup.convert_phrase_origin_to_p",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كونفيرت_فراسال_بلوك": "appledict2semantic.helpers.cleanup.convert_phrasal_block",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كونفيرت_فراسال_فيربس_بلوك": "appledict2semantic.helpers.cleanup.convert_phrasal_verbs_block",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كونفيرت_نوت_بلوك": "appledict2semantic.helpers.cleanup.convert_note_block",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كونفيرت_هيدينج_سبانس_إلى_ب": "appledict2semantic.helpers.cleanup.convert_heading_spans_to_p",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كونفيرت_وريجين_بلوك": "appledict2semantic.helpers.cleanup.convert_origin_block",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كونفيرت_وساج_نوت_بلوك": "appledict2semantic.helpers.cleanup.convert_usage_note_block",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كونفيرت_يتيم_لابيل_إلى_وريجين_تيتل": "appledict2semantic.helpers.cleanup.convert_etym_label_to_origin_title",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_كونفيرت_ينلين_وريجين_بلوك": "appledict2semantic.helpers.cleanup.convert_inline_origin_block",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_ونوراب_سبان": "appledict2semantic.helpers.cleanup.unwrap_span",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_ينجيكت_هو_لينيبريكس": "appledict2semantic.helpers.cleanup.inject_hw_linebreaks",
    "ابليديكت_2_سيمانتيك_هيلبيرس_كلينوب_ينسور_سباك_بعد_تاجس": "appledict2semantic.helpers.cleanup.ensure_space_after_tags",
    "ابليديكت_2_سيمانتيك_هيلبيرس_ورابينبراكيتس_وراب_كلاس_نص_ويث_براكيتس": "appledict2semantic.helpers.wrapinbrackets.wrap_class_text_with_brackets",
    "ابليديكت_2_سيمانتيك_هيلبيرس_يو_وتيلس_بروسيس_سينجل_ملف": "appledict2semantic.helpers.io_utils.process_single_file",
    "ابليديكت_2_سيمانتيك_هيلبيرس_يو_وتيلس_بروسيس_فولدير": "appledict2semantic.helpers.io_utils.process_folder",
}

APPLEDICT2SEMANTIC_CONSTS = {
}

IMPORT_MODULES = ['appledict2semantic', 'appledict2semantic.helpers.class_check', 'appledict2semantic.helpers.cleanup', 'appledict2semantic.helpers.io_utils', 'appledict2semantic.helpers.process_definition_phrases', 'appledict2semantic.helpers.process_html', 'appledict2semantic.helpers.process_main_definition', 'appledict2semantic.helpers.span_converters', 'appledict2semantic.helpers.wrapinbrackets', 'appledict2semantic.main']
IMPORT_CHECK = r"(?<![\w.])(?:appledict2semantic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APPLEDICT2SEMANTIC_HELP = [
    "# appledict2semantic - مكتبة appledict2semantic للغة APL",
]

_APPLEDICT2SEMANTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _appledict2semantic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APPLEDICT2SEMANTIC_CONSTS:
        return APPLEDICT2SEMANTIC_CONSTS[word]
    if word in APPLEDICT2SEMANTIC_FUNCS:
        return APPLEDICT2SEMANTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APPLEDICT2SEMANTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APPLEDICT2SEMANTIC_TOKEN.sub(_appledict2semantic_replace, text)
