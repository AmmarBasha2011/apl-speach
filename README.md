# مكتبة speach للغة APL

مكتبة speach للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `speach`.

## التثبيت

```
عمار مكتبة تحميل speach
```

أو من داخل مشروعك:

```apl
استورد speach
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `speach`، فلازم تكون متسطبة:

```
pip install speach
```

## الكلمات اللي بتضيفها

**145 عنصراً عربياً** (الدوال: 130، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبيتش_تليج_IG_تدفق_ريدير` | `speach.ttlig.IGStreamReader` | دالة |
| `سبيتش_تليج_IG_رو` | `speach.ttlig.IGRow` | دالة |
| `سبيتش_تليج_IG_رو_إلى_مدة_حياة` | `speach.ttlig.IGRow.to_ttl` | دالة |
| `سبيتش_تليج_IG_رو_إلى_يكسبيكس` | `speach.ttlig.IGRow.to_expex` | دالة |
| `سبيتش_تليج_IG_رو_وفيرلاب` | `speach.ttlig.IGRow.overlap` | دالة |
| `سبيتش_تليج_TTLIG` | `speach.ttlig.TTLIG` | دالة |
| `سبيتش_تليج_TTLIG_اقرأ_تكرار` | `speach.ttlig.TTLIG.read_iter` | دالة |
| `سبيتش_تليج_TTLIG_رو_فورمات` | `speach.ttlig.TTLIG.row_format` | دالة |
| `سبيتش_تليج_TTL_توكينس_بارسير` | `speach.ttlig.TTLTokensParser` | دالة |
| `سبيتش_تليج_TTL_توكينس_بارسير_بارس` | `speach.ttlig.TTLTokensParser.parse` | دالة |
| `سبيتش_تليج_TTL_توكينس_بارسير_بارس_روبي` | `speach.ttlig.TTLTokensParser.parse_ruby` | دالة |
| `سبيتش_تليج_اقرأ` | `speach.ttlig.read` | دالة |
| `سبيتش_تليج_اقرأ_تدفق` | `speach.ttlig.read_stream` | دالة |
| `سبيتش_تليج_اقرأ_تدفق_تكرار` | `speach.ttlig.read_stream_iter` | دالة |
| `سبيتش_تليج_بارس_روبي` | `speach.ttlig.parse_ruby` | دالة |
| `سبيتش_تليج_بارس_فوريجانا` | `speach.ttlig.parse_furigana` | دالة |
| `سبيتش_تليج_توكينيز` | `speach.ttlig.tokenize` | دالة |
| `سبيتش_تليج_روبي_توكين` | `speach.ttlig.RubyToken` | دالة |
| `سبيتش_تليج_روبي_توكين_ألحق` | `speach.ttlig.RubyToken.append` | دالة |
| `سبيتش_تليج_روبي_توكين_إلى_انكي` | `speach.ttlig.RubyToken.to_anki` | دالة |
| `سبيتش_تليج_روبي_توكين_إلى_كود` | `speach.ttlig.RubyToken.to_code` | دالة |
| `سبيتش_تليج_روبي_توكين_إلى_هتمل` | `speach.ttlig.RubyToken.to_html` | دالة |
| `سبيتش_تليج_روبي_توكين_فروم_فوري` | `speach.ttlig.RubyToken.from_furi` | دالة |
| `سبيتش_تليج_روبي_توكين_نص` | `speach.ttlig.RubyToken.text` | دالة |
| `سبيتش_تليج_روبي_فراج` | `speach.ttlig.RubyFrag` | دالة |
| `سبيتش_تليج_روبي_فراج_إلى_هتمل` | `speach.ttlig.RubyFrag.to_html` | دالة |
| `سبيتش_تليج_ماك_روبي_هتمل` | `speach.ttlig.make_ruby_html` | دالة |
| `سبيتش_تليج_ماك_يكسبيكس_جلوس` | `speach.ttlig.make_expex_gloss` | دالة |
| `سبيتش_تليج_مدة_حياة_إلى_يجرو` | `speach.ttlig.ttl_to_igrow` | دالة |
| `سبيتش_تليج_مكتوكين_إلى_فوري` | `speach.ttlig.mctoken_to_furi` | دالة |
| `سبيتش_تليج_نص_إلى_يجرو` | `speach.ttlig.text_to_igrow` | دالة |
| `سبيتش_تليج_يسكاب_لاتيكس` | `speach.ttlig.escape_latex` | دالة |
| `سبيتش_سقليت_CW_لينك` | `speach.sqlite.CWLink` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت` | `speach.sqlite.TTLSQLite` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_جديد_دوك` | `speach.sqlite.TTLSQLite.new_doc` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_جديد_كوربوس` | `speach.sqlite.TTLSQLite.new_corpus` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_جلب_دوك_ميتا` | `speach.sqlite.TTLSQLite.get_doc_meta` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_جلب_دوك_ميتا_حسب_مفتاح` | `speach.sqlite.TTLSQLite.get_doc_meta_by_key` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_جلب_سينت` | `speach.sqlite.TTLSQLite.get_sent` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_جلب_كور_ميتا` | `speach.sqlite.TTLSQLite.get_cor_meta` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_جلب_كور_ميتا_حسب_مفتاح` | `speach.sqlite.TTLSQLite.get_cor_meta_by_key` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_جلب_ميتا` | `speach.sqlite.TTLSQLite.get_meta` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_جلب_ميتا_حسب_مفتاح` | `speach.sqlite.TTLSQLite.get_meta_by_key` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_ساف_سينت` | `speach.sqlite.TTLSQLite.save_sent` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_سيمبليفي_تاج` | `speach.sqlite.TTLSQLite.simplify_tag` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_ضبط_دوك_ميتا` | `speach.sqlite.TTLSQLite.set_doc_meta` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_ضبط_كور_ميتا` | `speach.sqlite.TTLSQLite.set_cor_meta` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_ضبط_ميتا` | `speach.sqlite.TTLSQLite.set_meta` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_ليكسيكون` | `speach.sqlite.TTLSQLite.lexicon` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_ينسور_دوك` | `speach.sqlite.TTLSQLite.ensure_doc` | دالة |
| `سبيتش_سقليت_TTLSQ_ليت_ينسور_كوربوس` | `speach.sqlite.TTLSQLite.ensure_corpus` | دالة |
| `سبيتش_سقليت_جلب_لوجير` | `speach.sqlite.getLogger` | دالة |
| `سبيتش_سقليت_دوك_ميتا` | `speach.sqlite.DocMeta` | دالة |
| `سبيتش_سقليت_كوربوس` | `speach.sqlite.Corpus` | دالة |
| `سبيتش_سقليت_كوربوس_ميتا` | `speach.sqlite.CorpusMeta` | دالة |
| `سبيتش_سقليت_ميتا` | `speach.sqlite.Meta` | دالة |
| `سبيتش_فت_تس_2_سيك` | `speach.vtt.ts2sec` | دالة |
| `سبيتش_فت_سيك_2_تس` | `speach.vtt.sec2ts` | دالة |
| `سبيتش_ميديا_فيرسيون` | `speach.media.version` | دالة |
| `سبيتش_ميديا_كرك_32_بايتات` | `speach.media.crc32_bytes` | دالة |
| `سبيتش_ميديا_كرك_32_ملف` | `speach.media.crc32_file` | دالة |
| `سبيتش_ميديا_كرك_32_نص` | `speach.media.crc32_str` | دالة |
| `سبيتش_ميديا_كوت` | `speach.media.cut` | دالة |
| `سبيتش_ميديا_كونفيرت` | `speach.media.convert` | دالة |
| `سبيتش_ميديا_كونكات` | `speach.media.concat` | دالة |
| `سبيتش_ميديا_لوكات_فمبيج` | `speach.media.locate_ffmpeg` | دالة |
| `سبيتش_ميديا_ميتاداتا` | `speach.media.metadata` | دالة |
| `سبيتش_ورجمود_اقرأ` | `speach.orgmode.read` | دالة |
| `سبيتش_ورجمود_جلب_لوجير` | `speach.orgmode.getLogger` | دالة |
| `سبيتش_ورجمود_ورج_إلى_تليج` | `speach.orgmode.org_to_ttlig` | دالة |
| `سبيتش_يلان_CV_ينتري` | `speach.elan.CVEntry` | دالة |
| `سبيتش_يلان_افتح_يف` | `speach.elan.open_eaf` | دالة |
| `سبيتش_يلان_انوتاتيون` | `speach.elan.Annotation` | دالة |
| `سبيتش_يلان_تس_2_مسيك` | `speach.elan.ts2msec` | دالة |
| `سبيتش_يلان_تير` | `speach.elan.Tier` | دالة |
| `سبيتش_يلان_تير_أضف_اليجنابل_انوتاتيون_كسمل` | `speach.elan.Tier.add_alignable_annotation_xml` | دالة |
| `سبيتش_يلان_تير_أضف_ريف_انوتاتيون_كسمل` | `speach.elan.Tier.add_ref_annotation_xml` | دالة |
| `سبيتش_يلان_تير_جديد_انوتاتيون` | `speach.elan.Tier.new_annotation` | دالة |
| `سبيتش_يلان_تير_جلب_تشيلد` | `speach.elan.Tier.get_child` | دالة |
| `سبيتش_يلان_تير_صفّي` | `speach.elan.Tier.filter` | دالة |
| `سبيتش_يلان_جلب_لوجير` | `speach.elan.getLogger` | دالة |
| `سبيتش_يلان_دوك` | `speach.elan.Doc` | دالة |
| `سبيتش_يلان_دوك_إلى_كسف_روس` | `speach.elan.Doc.to_csv_rows` | دالة |
| `سبيتش_يلان_دوك_إلى_كسمل_بين` | `speach.elan.Doc.to_xml_bin` | دالة |
| `سبيتش_يلان_دوك_إلى_كسمل_نص` | `speach.elan.Doc.to_xml_str` | دالة |
| `سبيتش_يلان_دوك_إنشاء` | `speach.elan.Doc.create` | دالة |
| `سبيتش_يلان_دوك_اقرأ_يف` | `speach.elan.Doc.read_eaf` | دالة |
| `سبيتش_يلان_دوك_انوتاتيون` | `speach.elan.Doc.annotation` | دالة |
| `سبيتش_يلان_دوك_بارس_نص` | `speach.elan.Doc.parse_string` | دالة |
| `سبيتش_يلان_دوك_بارس_يف_تدفق` | `speach.elan.Doc.parse_eaf_stream` | دالة |
| `سبيتش_يلان_دوك_تيرس` | `speach.elan.Doc.tiers` | دالة |
| `سبيتش_يلان_دوك_جديد_انوتاتيون_يد` | `speach.elan.Doc.new_annotation_id` | دالة |
| `سبيتش_يلان_دوك_جديد_تير` | `speach.elan.Doc.new_tier` | دالة |
| `سبيتش_يلان_دوك_جديد_تيميسلوت` | `speach.elan.Doc.new_timeslot` | دالة |
| `سبيتش_يلان_دوك_جديد_فوكاب` | `speach.elan.Doc.new_vocab` | دالة |
| `سبيتش_يلان_دوك_جديد_لينجويستيك_نوع` | `speach.elan.Doc.new_linguistic_type` | دالة |
| `سبيتش_يلان_دوك_جلب_بارتيسيبانت_طبّق` | `speach.elan.Doc.get_participant_map` | دالة |
| `سبيتش_يلان_دوك_جلب_فوكاب` | `speach.elan.Doc.get_vocab` | دالة |
| `سبيتش_يلان_دوك_جلب_لينجويستيك_نوع` | `speach.elan.Doc.get_linguistic_type` | دالة |
| `سبيتش_يلان_دوك_ساف` | `speach.elan.Doc.save` | دالة |
| `سبيتش_يلان_دوك_كلون` | `speach.elan.Doc.clone` | دالة |
| `سبيتش_يلان_دوك_كوت` | `speach.elan.Doc.cut` | دالة |
| `سبيتش_يلان_دوك_ميديا_مسار` | `speach.elan.Doc.media_path` | دالة |
| `سبيتش_يلان_ريف_انوتاتيون` | `speach.elan.RefAnnotation` | دالة |
| `سبيتش_يلان_ريف_انوتاتيون_ريسولف` | `speach.elan.RefAnnotation.resolve` | دالة |
| `سبيتش_يلان_كونتروليد_فوكاب` | `speach.elan.ControlledVocab` | دالة |
| `سبيتش_يلان_كونتروليد_فوكاب_احذف` | `speach.elan.ControlledVocab.remove` | دالة |
| `سبيتش_يلان_كونتروليد_فوكاب_جديد_ينتري` | `speach.elan.ControlledVocab.new_entry` | دالة |
| `سبيتش_يلان_كونتروليد_فوكاب_حسب_قيمة` | `speach.elan.ControlledVocab.by_value` | دالة |
| `سبيتش_يلان_كونتروليد_فوكاب_حسب_يد` | `speach.elan.ControlledVocab.by_id` | دالة |
| `سبيتش_يلان_كونتروليد_فوكاب_يملك_قيمة` | `speach.elan.ControlledVocab.has_value` | دالة |
| `سبيتش_يلان_كونتروليد_فوكاب_يملك_يد` | `speach.elan.ControlledVocab.has_id` | دالة |
| `سبيتش_يلان_كونسترينت` | `speach.elan.Constraint` | دالة |
| `سبيتش_يلان_لانجواج` | `speach.elan.Language` | دالة |
| `سبيتش_يلان_لانجواج_فروم_كسمل` | `speach.elan.Language.from_xml` | دالة |
| `سبيتش_يلان_لغة` | `speach.elan.Locale` | دالة |
| `سبيتش_يلان_ليسينس` | `speach.elan.License` | دالة |
| `سبيتش_يلان_ليسينس_فروم_كسمل` | `speach.elan.License.from_xml` | دالة |
| `سبيتش_يلان_لينجويستيك_نوع` | `speach.elan.LinguisticType` | دالة |
| `سبيتش_يلان_مسيك_2_تس` | `speach.elan.msec2ts` | دالة |
| `سبيتش_يلان_وقت_انوتاتيون` | `speach.elan.TimeAnnotation` | دالة |
| `سبيتش_يلان_وقت_انوتاتيون_وفيرلاب` | `speach.elan.TimeAnnotation.overlap` | دالة |
| `سبيتش_يلان_وقت_سلوت` | `speach.elan.TimeSlot` | دالة |
| `سبيتش_يلان_وقت_سلوت_فروم_تس` | `speach.elan.TimeSlot.from_ts` | دالة |
| `سبيتش_يلان_يكستيرنال_ريف` | `speach.elan.ExternalRef` | دالة |
| `سبيتش_يلان_يكستيرنال_ريف_فروم_كسمل` | `speach.elan.ExternalRef.from_xml` | دالة |
| `سبيتش_يلان_يكستيرنال_كونتروليد_فوكاب_ريساورك` | `speach.elan.ExternalControlledVocabResource` | دالة |
| `سبيتش_يلان_يكستيرنال_كونتروليد_فوكاب_ريساورك_اقرأ_يكف` | `speach.elan.ExternalControlledVocabResource.read_ecv` | دالة |
| `سبيتش_يلان_يكستيرنال_كونتروليد_فوكاب_ريساورك_بارس_تدفق` | `speach.elan.ExternalControlledVocabResource.parse_stream` | دالة |
| `سبيتش_يلان_يكستيرنال_كونتروليد_فوكاب_ريساورك_بارس_نص` | `speach.elan.ExternalControlledVocabResource.parse_string` | دالة |
| `سبيتش_بيانات_ELAN_BLANK_FILE` | `speach.data.ELAN_BLANK_FILE` | ثابت |
| `سبيتش_بيانات_INIT_TTL_سقليت` | `speach.data.INIT_TTL_SQLITE` | ثابت |
| `سبيتش_بيانات_MY_DIR` | `speach.data.MY_DIR` | ثابت |
| `سبيتش_تليج_TTLIG_AUTO_TAG` | `speach.ttlig.TTLIG.AUTO_TAG` | ثابت |
| `سبيتش_تليج_TTLIG_روبوست_TAG` | `speach.ttlig.TTLIG.ROBUST_TAG` | ثابت |
| `سبيتش_تليج_TTLIG_مانوال_TAG` | `speach.ttlig.TTLIG.MANUAL_TAG` | ثابت |
| `سبيتش_سقليت_INIT_TTL_سقليت` | `speach.sqlite.INIT_TTL_SQLITE` | ثابت |
| `سبيتش_يلان_ELAN_BLANK_FILE` | `speach.elan.ELAN_BLANK_FILE` | ثابت |
| `سبيتش_يلان_SAFE_MODE` | `speach.elan.SAFE_MODE` | ثابت |
| `سبيتش_يلان_XML_بارسير` | `speach.elan.XML_PARSER` | ثابت |
| `سبيتش_يلان_تير_INCL` | `speach.elan.Tier.INCL` | ثابت |
| `سبيتش_يلان_تير_NONE` | `speach.elan.Tier.NONE` | ثابت |
| `سبيتش_يلان_تير_SYM_ASSOC` | `speach.elan.Tier.SYM_ASSOC` | ثابت |
| `سبيتش_يلان_تير_SYM_SUB` | `speach.elan.Tier.SYM_SUB` | ثابت |
| `سبيتش_يلان_تير_TIME_SUB` | `speach.elan.Tier.TIME_SUB` | ثابت |
