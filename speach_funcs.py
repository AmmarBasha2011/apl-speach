"""مولّد تلقائياً — مكتبة speach لـ APL.

مكتبة speach للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية speach، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPEACH_FUNCS = {
    "سبيتش_تليج_IG_تدفق_ريدير": "speach.ttlig.IGStreamReader",
    "سبيتش_تليج_IG_رو": "speach.ttlig.IGRow",
    "سبيتش_تليج_IG_رو_إلى_مدة_حياة": "speach.ttlig.IGRow.to_ttl",
    "سبيتش_تليج_IG_رو_إلى_يكسبيكس": "speach.ttlig.IGRow.to_expex",
    "سبيتش_تليج_IG_رو_وفيرلاب": "speach.ttlig.IGRow.overlap",
    "سبيتش_تليج_TTLIG": "speach.ttlig.TTLIG",
    "سبيتش_تليج_TTLIG_اقرأ_تكرار": "speach.ttlig.TTLIG.read_iter",
    "سبيتش_تليج_TTLIG_رو_فورمات": "speach.ttlig.TTLIG.row_format",
    "سبيتش_تليج_TTL_توكينس_بارسير": "speach.ttlig.TTLTokensParser",
    "سبيتش_تليج_TTL_توكينس_بارسير_بارس": "speach.ttlig.TTLTokensParser.parse",
    "سبيتش_تليج_TTL_توكينس_بارسير_بارس_روبي": "speach.ttlig.TTLTokensParser.parse_ruby",
    "سبيتش_تليج_اقرأ": "speach.ttlig.read",
    "سبيتش_تليج_اقرأ_تدفق": "speach.ttlig.read_stream",
    "سبيتش_تليج_اقرأ_تدفق_تكرار": "speach.ttlig.read_stream_iter",
    "سبيتش_تليج_بارس_روبي": "speach.ttlig.parse_ruby",
    "سبيتش_تليج_بارس_فوريجانا": "speach.ttlig.parse_furigana",
    "سبيتش_تليج_توكينيز": "speach.ttlig.tokenize",
    "سبيتش_تليج_روبي_توكين": "speach.ttlig.RubyToken",
    "سبيتش_تليج_روبي_توكين_ألحق": "speach.ttlig.RubyToken.append",
    "سبيتش_تليج_روبي_توكين_إلى_انكي": "speach.ttlig.RubyToken.to_anki",
    "سبيتش_تليج_روبي_توكين_إلى_كود": "speach.ttlig.RubyToken.to_code",
    "سبيتش_تليج_روبي_توكين_إلى_هتمل": "speach.ttlig.RubyToken.to_html",
    "سبيتش_تليج_روبي_توكين_فروم_فوري": "speach.ttlig.RubyToken.from_furi",
    "سبيتش_تليج_روبي_توكين_نص": "speach.ttlig.RubyToken.text",
    "سبيتش_تليج_روبي_فراج": "speach.ttlig.RubyFrag",
    "سبيتش_تليج_روبي_فراج_إلى_هتمل": "speach.ttlig.RubyFrag.to_html",
    "سبيتش_تليج_ماك_روبي_هتمل": "speach.ttlig.make_ruby_html",
    "سبيتش_تليج_ماك_يكسبيكس_جلوس": "speach.ttlig.make_expex_gloss",
    "سبيتش_تليج_مدة_حياة_إلى_يجرو": "speach.ttlig.ttl_to_igrow",
    "سبيتش_تليج_مكتوكين_إلى_فوري": "speach.ttlig.mctoken_to_furi",
    "سبيتش_تليج_نص_إلى_يجرو": "speach.ttlig.text_to_igrow",
    "سبيتش_تليج_يسكاب_لاتيكس": "speach.ttlig.escape_latex",
    "سبيتش_سقليت_CW_لينك": "speach.sqlite.CWLink",
    "سبيتش_سقليت_TTLSQ_ليت": "speach.sqlite.TTLSQLite",
    "سبيتش_سقليت_TTLSQ_ليت_جديد_دوك": "speach.sqlite.TTLSQLite.new_doc",
    "سبيتش_سقليت_TTLSQ_ليت_جديد_كوربوس": "speach.sqlite.TTLSQLite.new_corpus",
    "سبيتش_سقليت_TTLSQ_ليت_جلب_دوك_ميتا": "speach.sqlite.TTLSQLite.get_doc_meta",
    "سبيتش_سقليت_TTLSQ_ليت_جلب_دوك_ميتا_حسب_مفتاح": "speach.sqlite.TTLSQLite.get_doc_meta_by_key",
    "سبيتش_سقليت_TTLSQ_ليت_جلب_سينت": "speach.sqlite.TTLSQLite.get_sent",
    "سبيتش_سقليت_TTLSQ_ليت_جلب_كور_ميتا": "speach.sqlite.TTLSQLite.get_cor_meta",
    "سبيتش_سقليت_TTLSQ_ليت_جلب_كور_ميتا_حسب_مفتاح": "speach.sqlite.TTLSQLite.get_cor_meta_by_key",
    "سبيتش_سقليت_TTLSQ_ليت_جلب_ميتا": "speach.sqlite.TTLSQLite.get_meta",
    "سبيتش_سقليت_TTLSQ_ليت_جلب_ميتا_حسب_مفتاح": "speach.sqlite.TTLSQLite.get_meta_by_key",
    "سبيتش_سقليت_TTLSQ_ليت_ساف_سينت": "speach.sqlite.TTLSQLite.save_sent",
    "سبيتش_سقليت_TTLSQ_ليت_سيمبليفي_تاج": "speach.sqlite.TTLSQLite.simplify_tag",
    "سبيتش_سقليت_TTLSQ_ليت_ضبط_دوك_ميتا": "speach.sqlite.TTLSQLite.set_doc_meta",
    "سبيتش_سقليت_TTLSQ_ليت_ضبط_كور_ميتا": "speach.sqlite.TTLSQLite.set_cor_meta",
    "سبيتش_سقليت_TTLSQ_ليت_ضبط_ميتا": "speach.sqlite.TTLSQLite.set_meta",
    "سبيتش_سقليت_TTLSQ_ليت_ليكسيكون": "speach.sqlite.TTLSQLite.lexicon",
    "سبيتش_سقليت_TTLSQ_ليت_ينسور_دوك": "speach.sqlite.TTLSQLite.ensure_doc",
    "سبيتش_سقليت_TTLSQ_ليت_ينسور_كوربوس": "speach.sqlite.TTLSQLite.ensure_corpus",
    "سبيتش_سقليت_جلب_لوجير": "speach.sqlite.getLogger",
    "سبيتش_سقليت_دوك_ميتا": "speach.sqlite.DocMeta",
    "سبيتش_سقليت_كوربوس": "speach.sqlite.Corpus",
    "سبيتش_سقليت_كوربوس_ميتا": "speach.sqlite.CorpusMeta",
    "سبيتش_سقليت_ميتا": "speach.sqlite.Meta",
    "سبيتش_فت_تس_2_سيك": "speach.vtt.ts2sec",
    "سبيتش_فت_سيك_2_تس": "speach.vtt.sec2ts",
    "سبيتش_ميديا_فيرسيون": "speach.media.version",
    "سبيتش_ميديا_كرك_32_بايتات": "speach.media.crc32_bytes",
    "سبيتش_ميديا_كرك_32_ملف": "speach.media.crc32_file",
    "سبيتش_ميديا_كرك_32_نص": "speach.media.crc32_str",
    "سبيتش_ميديا_كوت": "speach.media.cut",
    "سبيتش_ميديا_كونفيرت": "speach.media.convert",
    "سبيتش_ميديا_كونكات": "speach.media.concat",
    "سبيتش_ميديا_لوكات_فمبيج": "speach.media.locate_ffmpeg",
    "سبيتش_ميديا_ميتاداتا": "speach.media.metadata",
    "سبيتش_ورجمود_اقرأ": "speach.orgmode.read",
    "سبيتش_ورجمود_جلب_لوجير": "speach.orgmode.getLogger",
    "سبيتش_ورجمود_ورج_إلى_تليج": "speach.orgmode.org_to_ttlig",
    "سبيتش_يلان_CV_ينتري": "speach.elan.CVEntry",
    "سبيتش_يلان_افتح_يف": "speach.elan.open_eaf",
    "سبيتش_يلان_انوتاتيون": "speach.elan.Annotation",
    "سبيتش_يلان_تس_2_مسيك": "speach.elan.ts2msec",
    "سبيتش_يلان_تير": "speach.elan.Tier",
    "سبيتش_يلان_تير_أضف_اليجنابل_انوتاتيون_كسمل": "speach.elan.Tier.add_alignable_annotation_xml",
    "سبيتش_يلان_تير_أضف_ريف_انوتاتيون_كسمل": "speach.elan.Tier.add_ref_annotation_xml",
    "سبيتش_يلان_تير_جديد_انوتاتيون": "speach.elan.Tier.new_annotation",
    "سبيتش_يلان_تير_جلب_تشيلد": "speach.elan.Tier.get_child",
    "سبيتش_يلان_تير_صفّي": "speach.elan.Tier.filter",
    "سبيتش_يلان_جلب_لوجير": "speach.elan.getLogger",
    "سبيتش_يلان_دوك": "speach.elan.Doc",
    "سبيتش_يلان_دوك_إلى_كسف_روس": "speach.elan.Doc.to_csv_rows",
    "سبيتش_يلان_دوك_إلى_كسمل_بين": "speach.elan.Doc.to_xml_bin",
    "سبيتش_يلان_دوك_إلى_كسمل_نص": "speach.elan.Doc.to_xml_str",
    "سبيتش_يلان_دوك_إنشاء": "speach.elan.Doc.create",
    "سبيتش_يلان_دوك_اقرأ_يف": "speach.elan.Doc.read_eaf",
    "سبيتش_يلان_دوك_انوتاتيون": "speach.elan.Doc.annotation",
    "سبيتش_يلان_دوك_بارس_نص": "speach.elan.Doc.parse_string",
    "سبيتش_يلان_دوك_بارس_يف_تدفق": "speach.elan.Doc.parse_eaf_stream",
    "سبيتش_يلان_دوك_تيرس": "speach.elan.Doc.tiers",
    "سبيتش_يلان_دوك_جديد_انوتاتيون_يد": "speach.elan.Doc.new_annotation_id",
    "سبيتش_يلان_دوك_جديد_تير": "speach.elan.Doc.new_tier",
    "سبيتش_يلان_دوك_جديد_تيميسلوت": "speach.elan.Doc.new_timeslot",
    "سبيتش_يلان_دوك_جديد_فوكاب": "speach.elan.Doc.new_vocab",
    "سبيتش_يلان_دوك_جديد_لينجويستيك_نوع": "speach.elan.Doc.new_linguistic_type",
    "سبيتش_يلان_دوك_جلب_بارتيسيبانت_طبّق": "speach.elan.Doc.get_participant_map",
    "سبيتش_يلان_دوك_جلب_فوكاب": "speach.elan.Doc.get_vocab",
    "سبيتش_يلان_دوك_جلب_لينجويستيك_نوع": "speach.elan.Doc.get_linguistic_type",
    "سبيتش_يلان_دوك_ساف": "speach.elan.Doc.save",
    "سبيتش_يلان_دوك_كلون": "speach.elan.Doc.clone",
    "سبيتش_يلان_دوك_كوت": "speach.elan.Doc.cut",
    "سبيتش_يلان_دوك_ميديا_مسار": "speach.elan.Doc.media_path",
    "سبيتش_يلان_ريف_انوتاتيون": "speach.elan.RefAnnotation",
    "سبيتش_يلان_ريف_انوتاتيون_ريسولف": "speach.elan.RefAnnotation.resolve",
    "سبيتش_يلان_كونتروليد_فوكاب": "speach.elan.ControlledVocab",
    "سبيتش_يلان_كونتروليد_فوكاب_احذف": "speach.elan.ControlledVocab.remove",
    "سبيتش_يلان_كونتروليد_فوكاب_جديد_ينتري": "speach.elan.ControlledVocab.new_entry",
    "سبيتش_يلان_كونتروليد_فوكاب_حسب_قيمة": "speach.elan.ControlledVocab.by_value",
    "سبيتش_يلان_كونتروليد_فوكاب_حسب_يد": "speach.elan.ControlledVocab.by_id",
    "سبيتش_يلان_كونتروليد_فوكاب_يملك_قيمة": "speach.elan.ControlledVocab.has_value",
    "سبيتش_يلان_كونتروليد_فوكاب_يملك_يد": "speach.elan.ControlledVocab.has_id",
    "سبيتش_يلان_كونسترينت": "speach.elan.Constraint",
    "سبيتش_يلان_لانجواج": "speach.elan.Language",
    "سبيتش_يلان_لانجواج_فروم_كسمل": "speach.elan.Language.from_xml",
    "سبيتش_يلان_لغة": "speach.elan.Locale",
    "سبيتش_يلان_ليسينس": "speach.elan.License",
    "سبيتش_يلان_ليسينس_فروم_كسمل": "speach.elan.License.from_xml",
    "سبيتش_يلان_لينجويستيك_نوع": "speach.elan.LinguisticType",
    "سبيتش_يلان_مسيك_2_تس": "speach.elan.msec2ts",
    "سبيتش_يلان_وقت_انوتاتيون": "speach.elan.TimeAnnotation",
    "سبيتش_يلان_وقت_انوتاتيون_وفيرلاب": "speach.elan.TimeAnnotation.overlap",
    "سبيتش_يلان_وقت_سلوت": "speach.elan.TimeSlot",
    "سبيتش_يلان_وقت_سلوت_فروم_تس": "speach.elan.TimeSlot.from_ts",
    "سبيتش_يلان_يكستيرنال_ريف": "speach.elan.ExternalRef",
    "سبيتش_يلان_يكستيرنال_ريف_فروم_كسمل": "speach.elan.ExternalRef.from_xml",
    "سبيتش_يلان_يكستيرنال_كونتروليد_فوكاب_ريساورك": "speach.elan.ExternalControlledVocabResource",
    "سبيتش_يلان_يكستيرنال_كونتروليد_فوكاب_ريساورك_اقرأ_يكف": "speach.elan.ExternalControlledVocabResource.read_ecv",
    "سبيتش_يلان_يكستيرنال_كونتروليد_فوكاب_ريساورك_بارس_تدفق": "speach.elan.ExternalControlledVocabResource.parse_stream",
    "سبيتش_يلان_يكستيرنال_كونتروليد_فوكاب_ريساورك_بارس_نص": "speach.elan.ExternalControlledVocabResource.parse_string",
}

SPEACH_CONSTS = {
    "سبيتش_بيانات_ELAN_BLANK_FILE": "speach.data.ELAN_BLANK_FILE",
    "سبيتش_بيانات_INIT_TTL_سقليت": "speach.data.INIT_TTL_SQLITE",
    "سبيتش_بيانات_MY_DIR": "speach.data.MY_DIR",
    "سبيتش_تليج_TTLIG_AUTO_TAG": "speach.ttlig.TTLIG.AUTO_TAG",
    "سبيتش_تليج_TTLIG_روبوست_TAG": "speach.ttlig.TTLIG.ROBUST_TAG",
    "سبيتش_تليج_TTLIG_مانوال_TAG": "speach.ttlig.TTLIG.MANUAL_TAG",
    "سبيتش_سقليت_INIT_TTL_سقليت": "speach.sqlite.INIT_TTL_SQLITE",
    "سبيتش_يلان_ELAN_BLANK_FILE": "speach.elan.ELAN_BLANK_FILE",
    "سبيتش_يلان_SAFE_MODE": "speach.elan.SAFE_MODE",
    "سبيتش_يلان_XML_بارسير": "speach.elan.XML_PARSER",
    "سبيتش_يلان_تير_INCL": "speach.elan.Tier.INCL",
    "سبيتش_يلان_تير_NONE": "speach.elan.Tier.NONE",
    "سبيتش_يلان_تير_SYM_ASSOC": "speach.elan.Tier.SYM_ASSOC",
    "سبيتش_يلان_تير_SYM_SUB": "speach.elan.Tier.SYM_SUB",
    "سبيتش_يلان_تير_TIME_SUB": "speach.elan.Tier.TIME_SUB",
}

IMPORT_MODULES = ['speach', 'speach.data', 'speach.elan', 'speach.media', 'speach.orgmode', 'speach.sqlite', 'speach.ttlig', 'speach.vtt']
IMPORT_CHECK = r"(?<![\w.])(?:speach)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPEACH_HELP = [
    "# speach - مكتبة speach للغة APL",
]

_SPEACH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _speach_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPEACH_CONSTS:
        return SPEACH_CONSTS[word]
    if word in SPEACH_FUNCS:
        return SPEACH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPEACH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPEACH_TOKEN.sub(_speach_replace, text)
