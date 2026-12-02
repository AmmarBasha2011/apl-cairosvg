"""مولّد تلقائياً — مكتبة cairosvg لـ APL.

تحويل SVG.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cairosvg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CAIROSVG_FUNCS = {
    "كايرو_إس_في_جي_بارسير_تري": "cairosvg.parser.Tree",
    "كايرو_إس_في_جي_بارسير_نود": "cairosvg.parser.Node",
    "كايرو_إس_في_جي_بارسير_نود_جلب_هريف": "cairosvg.parser.Node.get_href",
    "كايرو_إس_في_جي_بارسير_نود_فيتش_ورل": "cairosvg.parser.Node.fetch_url",
    "كايرو_إس_في_جي_بارسير_نود_نص_تشيلدرين": "cairosvg.parser.Node.text_children",
    "كايرو_إس_في_جي_بارسير_نورماليز_ستيل_ديكلاراتيون": "cairosvg.parser.normalize_style_declaration",
    "كايرو_إس_في_جي_بارسير_نورماليز_فونت_ستيل_ديكلاراتيون": "cairosvg.parser.normalize_font_style_declaration",
    "كايرو_إس_في_جي_بارسير_نورماليز_نوب_ستيل_ديكلاراتيون": "cairosvg.parser.normalize_noop_style_declaration",
    "كايرو_إس_في_جي_بارسير_نورماليز_ورل_ستيل_ديكلاراتيون": "cairosvg.parser.normalize_url_style_declaration",
    "كايرو_إس_في_جي_بارسير_هاندل_وهيت_سباسيس": "cairosvg.parser.handle_white_spaces",
    "كايرو_إس_في_جي_باوندينج_بوكس_انجل": "cairosvg.bounding_box.angle",
    "كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_بوليلين": "cairosvg.bounding_box.bounding_box_polyline",
    "كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_جمّع": "cairosvg.bounding_box.bounding_box_group",
    "كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_ريكت": "cairosvg.bounding_box.bounding_box_rect",
    "كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_سطر": "cairosvg.bounding_box.bounding_box_line",
    "كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_سيركل": "cairosvg.bounding_box.bounding_box_circle",
    "كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_مسار": "cairosvg.bounding_box.bounding_box_path",
    "كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_نص": "cairosvg.bounding_box.bounding_box_text",
    "كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_وس": "cairosvg.bounding_box.bounding_box_use",
    "كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_يليبتيكال_ارك": "cairosvg.bounding_box.bounding_box_elliptical_arc",
    "كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_يليبس": "cairosvg.bounding_box.bounding_box_ellipse",
    "كايرو_إس_في_جي_باوندينج_بوكس_كالكولات_باوندينج_بوكس": "cairosvg.bounding_box.calculate_bounding_box",
    "كايرو_إس_في_جي_باوندينج_بوكس_كومبين_باوندينج_بوكس": "cairosvg.bounding_box.combine_bounding_box",
    "كايرو_إس_في_جي_باوندينج_بوكس_مدّد_باوندينج_بوكس": "cairosvg.bounding_box.extend_bounding_box",
    "كايرو_إس_في_جي_باوندينج_بوكس_يس_فاليد_باوندينج_بوكس": "cairosvg.bounding_box.is_valid_bounding_box",
    "كايرو_إس_في_جي_باوندينج_بوكس_يس_نون_يمبتي_باوندينج_بوكس": "cairosvg.bounding_box.is_non_empty_bounding_box",
    "كايرو_إس_في_جي_ديفس_ابلي_صفّي_بعد_بينتينج": "cairosvg.defs.apply_filter_after_painting",
    "كايرو_إس_في_جي_ديفس_ابلي_صفّي_قبل_بينتينج": "cairosvg.defs.apply_filter_before_painting",
    "كايرو_إس_في_جي_ديفس_باتيرن": "cairosvg.defs.pattern",
    "كايرو_إس_في_جي_ديفس_بارس_ديف": "cairosvg.defs.parse_def",
    "كايرو_إس_في_جي_ديفس_بارس_كل_ديفس": "cairosvg.defs.parse_all_defs",
    "كايرو_إس_في_جي_ديفس_بريبار_صفّي": "cairosvg.defs.prepare_filter",
    "كايرو_إس_في_جي_ديفس_بينت_ماسك": "cairosvg.defs.paint_mask",
    "كايرو_إس_في_جي_ديفس_جرادينت_ور_باتيرن": "cairosvg.defs.gradient_or_pattern",
    "كايرو_إس_في_جي_ديفس_حدّث_ديف_هريف": "cairosvg.defs.update_def_href",
    "كايرو_إس_في_جي_ديفس_دراو_باتيرن": "cairosvg.defs.draw_pattern",
    "كايرو_إس_في_جي_ديفس_دراو_جرادينت": "cairosvg.defs.draw_gradient",
    "كايرو_إس_في_جي_ديفس_راديال_جرادينت": "cairosvg.defs.radial_gradient",
    "كايرو_إس_في_جي_ديفس_صفّي": "cairosvg.defs.filter_",
    "كايرو_إس_في_جي_ديفس_كليب_مسار": "cairosvg.defs.clip_path",
    "كايرو_إس_في_جي_ديفس_لينير_جرادينت": "cairosvg.defs.linear_gradient",
    "كايرو_إس_في_جي_ديفس_ماركير": "cairosvg.defs.marker",
    "كايرو_إس_في_جي_ديفس_ماسك": "cairosvg.defs.mask",
    "كايرو_إس_في_جي_ديفس_وس": "cairosvg.defs.use",
    "كايرو_إس_في_جي_سفج_2_بدف": "cairosvg.svg2pdf",
    "كايرو_إس_في_جي_سفج_2_بس": "cairosvg.svg2ps",
    "كايرو_إس_في_جي_سفج_2_بنج": "cairosvg.svg2png",
    "كايرو_إس_في_جي_سفج_2_سفج": "cairosvg.svg2svg",
    "كايرو_إس_في_جي_سفج_2_يبس": "cairosvg.svg2eps",
    "كايرو_إس_في_جي_سفج_سفج": "cairosvg.svg.svg",
    "كايرو_إس_في_جي_سورفاك_EPS_سورفاك": "cairosvg.surface.EPSSurface",
    "كايرو_إس_في_جي_سورفاك_PDF_سورفاك": "cairosvg.surface.PDFSurface",
    "كايرو_إس_في_جي_سورفاك_PNG_سورفاك": "cairosvg.surface.PNGSurface",
    "كايرو_إس_في_جي_سورفاك_PNG_سورفاك_فينيش": "cairosvg.surface.PNGSurface.finish",
    "كايرو_إس_في_جي_سورفاك_PS_سورفاك": "cairosvg.surface.PSSurface",
    "كايرو_إس_في_جي_سورفاك_SVG_سورفاك": "cairosvg.surface.SVGSurface",
    "كايرو_إس_في_جي_سورفاك_بارس_فونت": "cairosvg.surface.parse_font",
    "كايرو_إس_في_جي_سورفاك_سورفاك": "cairosvg.surface.Surface",
    "كايرو_إس_في_جي_سورفاك_سورفاك_دراو": "cairosvg.surface.Surface.draw",
    "كايرو_إس_في_جي_سورفاك_سورفاك_ضبط_كونتيكست_حجم": "cairosvg.surface.Surface.set_context_size",
    "كايرو_إس_في_جي_سورفاك_سورفاك_طبّق_كولور": "cairosvg.surface.Surface.map_color",
    "كايرو_إس_في_جي_سورفاك_سورفاك_فينيش": "cairosvg.surface.Surface.finish",
    "كايرو_إس_في_جي_سورفاك_سورفاك_كونفيرت": "cairosvg.surface.Surface.convert",
    "كايرو_إس_في_جي_شابيس_بوليجون": "cairosvg.shapes.polygon",
    "كايرو_إس_في_جي_شابيس_بوليلين": "cairosvg.shapes.polyline",
    "كايرو_إس_في_جي_شابيس_ريكت": "cairosvg.shapes.rect",
    "كايرو_إس_في_جي_شابيس_سطر": "cairosvg.shapes.line",
    "كايرو_إس_في_جي_شابيس_سيركل": "cairosvg.shapes.circle",
    "كايرو_إس_في_جي_شابيس_يليبس": "cairosvg.shapes.ellipse",
    "كايرو_إس_في_جي_فيتوريس_سوبورت_لانجواجيس": "cairosvg.features.support_languages",
    "كايرو_إس_في_جي_فيتوريس_طابق_فيتوريس": "cairosvg.features.match_features",
    "كايرو_إس_في_جي_فيتوريس_يملك_فيتوريس": "cairosvg.features.has_features",
    "كايرو_إس_في_جي_كس_بارس_ديكلاراتيونس": "cairosvg.css.parse_declarations",
    "كايرو_إس_في_جي_كس_بارس_ستيليشيتس": "cairosvg.css.parse_stylesheets",
    "كايرو_إس_في_جي_كس_جد_ستيليشيتس": "cairosvg.css.find_stylesheets",
    "كايرو_إس_في_جي_كس_جد_ستيليشيتس_روليس": "cairosvg.css.find_stylesheets_rules",
    "كايرو_إس_في_جي_كس_جلب_ديكلاراتيونس": "cairosvg.css.get_declarations",
    "كايرو_إس_في_جي_كولورس_كولور": "cairosvg.colors.color",
    "كايرو_إس_في_جي_كولورس_نيجات_كولور": "cairosvg.colors.negate_color",
    "كايرو_إس_في_جي_مسار_دراو_ماركيرس": "cairosvg.path.draw_markers",
    "كايرو_إس_في_جي_مسار_مسار": "cairosvg.path.path",
    "كايرو_إس_في_جي_نص_بوينت_فولوينج_مسار": "cairosvg.text.point_following_path",
    "كايرو_إس_في_جي_نص_مسار_طول": "cairosvg.text.path_length",
    "كايرو_إس_في_جي_نص_نص": "cairosvg.text.text",
    "كايرو_إس_في_جي_هيلبيرس_اسحب_روتاتيون": "cairosvg.helpers.pop_rotation",
    "كايرو_إس_في_جي_هيلبيرس_اضمم_ليتيرس": "cairosvg.helpers.zip_letters",
    "كايرو_إس_في_جي_هيلبيرس_بريسيرف_راتيو": "cairosvg.helpers.preserve_ratio",
    "كايرو_إس_في_جي_هيلبيرس_بوينت": "cairosvg.helpers.point",
    "كايرو_إس_في_جي_هيلبيرس_بوينت_انجل": "cairosvg.helpers.point_angle",
    "كايرو_إس_في_جي_هيلبيرس_بوينت_خطأ": "cairosvg.helpers.PointError",
    "كايرو_إس_في_جي_هيلبيرس_بينت": "cairosvg.helpers.paint",
    "كايرو_إس_في_جي_هيلبيرس_ترانسفورم": "cairosvg.helpers.transform",
    "كايرو_إس_في_جي_هيلبيرس_حجم": "cairosvg.helpers.size",
    "كايرو_إس_في_جي_هيلبيرس_دوّر": "cairosvg.helpers.rotate",
    "كايرو_إس_في_جي_هيلبيرس_ديستانك": "cairosvg.helpers.distance",
    "كايرو_إس_في_جي_هيلبيرس_روتاتيونس": "cairosvg.helpers.rotations",
    "كايرو_إس_في_جي_هيلبيرس_سطّح": "cairosvg.helpers.flatten",
    "كايرو_إس_في_جي_هيلبيرس_كليب_ريكت": "cairosvg.helpers.clip_rect",
    "كايرو_إس_في_جي_هيلبيرس_كليب_ماركير_بوكس": "cairosvg.helpers.clip_marker_box",
    "كايرو_إس_في_جي_هيلبيرس_كوادراتيك_بوينتس": "cairosvg.helpers.quadratic_points",
    "كايرو_إس_في_جي_هيلبيرس_نود_فورمات": "cairosvg.helpers.node_format",
    "كايرو_إس_في_جي_هيلبيرس_نورماليز": "cairosvg.helpers.normalize",
    "كايرو_إس_في_جي_ورل_اقرأ_ورل": "cairosvg.url.read_url",
    "كايرو_إس_في_جي_ورل_بارس_ورل": "cairosvg.url.parse_url",
    "كايرو_إس_في_جي_ورل_ساف_فيتش": "cairosvg.url.safe_fetch",
    "كايرو_إس_في_جي_ورل_فيتش": "cairosvg.url.fetch",
    "كايرو_إس_في_جي_ورل_نت_كومباتيبل_مسار": "cairosvg.url.nt_compatible_path",
    "كايرو_إس_في_جي_ورل_نورماليز_ورل": "cairosvg.url.normalize_url",
    "كايرو_إس_في_جي_يماج_يماج": "cairosvg.image.image",
    "كايرو_إس_في_جي_يماج_ينفيرت_يماج": "cairosvg.image.invert_image",
}

CAIROSVG_CONSTS = {
    "كايرو_إس_في_جي_باوندينج_بوكس_PATH_ليتيرس": "cairosvg.bounding_box.PATH_LETTERS",
    "كايرو_إس_في_جي_فيتوريس_ROOT": "cairosvg.features.ROOT",
    "كايرو_إس_في_جي_فيتوريس_لغة": "cairosvg.features.LOCALE",
    "كايرو_إس_في_جي_فيرسيون": "cairosvg.VERSION",
    "كايرو_إس_في_جي_مسار_PATH_ليتيرس": "cairosvg.path.PATH_LETTERS",
    "كايرو_إس_في_جي_هيلبيرس_PATH_ليتيرس": "cairosvg.helpers.PATH_LETTERS",
    "كايرو_إس_في_جي_ورل_فيرسيون": "cairosvg.url.VERSION",
}

IMPORT_MODULES = ['cairosvg', 'cairosvg.bounding_box', 'cairosvg.colors', 'cairosvg.css', 'cairosvg.defs', 'cairosvg.features', 'cairosvg.helpers', 'cairosvg.image', 'cairosvg.parser', 'cairosvg.path', 'cairosvg.shapes', 'cairosvg.surface', 'cairosvg.svg', 'cairosvg.text', 'cairosvg.url']
IMPORT_CHECK = r"(?<![\w.])(?:cairosvg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CAIROSVG_HELP = [
    "# cairosvg - تحويل SVG",
]

_CAIROSVG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cairosvg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CAIROSVG_CONSTS:
        return CAIROSVG_CONSTS[word]
    if word in CAIROSVG_FUNCS:
        return CAIROSVG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CAIROSVG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CAIROSVG_TOKEN.sub(_cairosvg_replace, text)
