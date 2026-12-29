Last updated: 2026-12-02

# مكتبة cairosvg للغة APL

تحويل SVG. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cairosvg`.

## التثبيت

```
عمار مكتبة تحميل cairosvg
```

أو من داخل مشروعك:

```apl
استورد cairosvg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cairosvg`، فلازم تكون متسطبة:

```
pip install cairosvg
```

## الكلمات اللي بتضيفها

**117 عنصراً عربياً** (الدوال: 110، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كايرو_إس_في_جي_بارسير_تري` | `cairosvg.parser.Tree` | دالة |
| `كايرو_إس_في_جي_بارسير_نود` | `cairosvg.parser.Node` | دالة |
| `كايرو_إس_في_جي_بارسير_نود_جلب_هريف` | `cairosvg.parser.Node.get_href` | دالة |
| `كايرو_إس_في_جي_بارسير_نود_فيتش_ورل` | `cairosvg.parser.Node.fetch_url` | دالة |
| `كايرو_إس_في_جي_بارسير_نود_نص_تشيلدرين` | `cairosvg.parser.Node.text_children` | دالة |
| `كايرو_إس_في_جي_بارسير_نورماليز_ستيل_ديكلاراتيون` | `cairosvg.parser.normalize_style_declaration` | دالة |
| `كايرو_إس_في_جي_بارسير_نورماليز_فونت_ستيل_ديكلاراتيون` | `cairosvg.parser.normalize_font_style_declaration` | دالة |
| `كايرو_إس_في_جي_بارسير_نورماليز_نوب_ستيل_ديكلاراتيون` | `cairosvg.parser.normalize_noop_style_declaration` | دالة |
| `كايرو_إس_في_جي_بارسير_نورماليز_ورل_ستيل_ديكلاراتيون` | `cairosvg.parser.normalize_url_style_declaration` | دالة |
| `كايرو_إس_في_جي_بارسير_هاندل_وهيت_سباسيس` | `cairosvg.parser.handle_white_spaces` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_انجل` | `cairosvg.bounding_box.angle` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_بوليلين` | `cairosvg.bounding_box.bounding_box_polyline` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_جمّع` | `cairosvg.bounding_box.bounding_box_group` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_ريكت` | `cairosvg.bounding_box.bounding_box_rect` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_سطر` | `cairosvg.bounding_box.bounding_box_line` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_سيركل` | `cairosvg.bounding_box.bounding_box_circle` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_مسار` | `cairosvg.bounding_box.bounding_box_path` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_نص` | `cairosvg.bounding_box.bounding_box_text` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_وس` | `cairosvg.bounding_box.bounding_box_use` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_يليبتيكال_ارك` | `cairosvg.bounding_box.bounding_box_elliptical_arc` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_باوندينج_بوكس_يليبس` | `cairosvg.bounding_box.bounding_box_ellipse` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_كالكولات_باوندينج_بوكس` | `cairosvg.bounding_box.calculate_bounding_box` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_كومبين_باوندينج_بوكس` | `cairosvg.bounding_box.combine_bounding_box` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_مدّد_باوندينج_بوكس` | `cairosvg.bounding_box.extend_bounding_box` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_يس_فاليد_باوندينج_بوكس` | `cairosvg.bounding_box.is_valid_bounding_box` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_يس_نون_يمبتي_باوندينج_بوكس` | `cairosvg.bounding_box.is_non_empty_bounding_box` | دالة |
| `كايرو_إس_في_جي_ديفس_ابلي_صفّي_بعد_بينتينج` | `cairosvg.defs.apply_filter_after_painting` | دالة |
| `كايرو_إس_في_جي_ديفس_ابلي_صفّي_قبل_بينتينج` | `cairosvg.defs.apply_filter_before_painting` | دالة |
| `كايرو_إس_في_جي_ديفس_باتيرن` | `cairosvg.defs.pattern` | دالة |
| `كايرو_إس_في_جي_ديفس_بارس_ديف` | `cairosvg.defs.parse_def` | دالة |
| `كايرو_إس_في_جي_ديفس_بارس_كل_ديفس` | `cairosvg.defs.parse_all_defs` | دالة |
| `كايرو_إس_في_جي_ديفس_بريبار_صفّي` | `cairosvg.defs.prepare_filter` | دالة |
| `كايرو_إس_في_جي_ديفس_بينت_ماسك` | `cairosvg.defs.paint_mask` | دالة |
| `كايرو_إس_في_جي_ديفس_جرادينت_ور_باتيرن` | `cairosvg.defs.gradient_or_pattern` | دالة |
| `كايرو_إس_في_جي_ديفس_حدّث_ديف_هريف` | `cairosvg.defs.update_def_href` | دالة |
| `كايرو_إس_في_جي_ديفس_دراو_باتيرن` | `cairosvg.defs.draw_pattern` | دالة |
| `كايرو_إس_في_جي_ديفس_دراو_جرادينت` | `cairosvg.defs.draw_gradient` | دالة |
| `كايرو_إس_في_جي_ديفس_راديال_جرادينت` | `cairosvg.defs.radial_gradient` | دالة |
| `كايرو_إس_في_جي_ديفس_صفّي` | `cairosvg.defs.filter_` | دالة |
| `كايرو_إس_في_جي_ديفس_كليب_مسار` | `cairosvg.defs.clip_path` | دالة |
| `كايرو_إس_في_جي_ديفس_لينير_جرادينت` | `cairosvg.defs.linear_gradient` | دالة |
| `كايرو_إس_في_جي_ديفس_ماركير` | `cairosvg.defs.marker` | دالة |
| `كايرو_إس_في_جي_ديفس_ماسك` | `cairosvg.defs.mask` | دالة |
| `كايرو_إس_في_جي_ديفس_وس` | `cairosvg.defs.use` | دالة |
| `كايرو_إس_في_جي_سفج_2_بدف` | `cairosvg.svg2pdf` | دالة |
| `كايرو_إس_في_جي_سفج_2_بس` | `cairosvg.svg2ps` | دالة |
| `كايرو_إس_في_جي_سفج_2_بنج` | `cairosvg.svg2png` | دالة |
| `كايرو_إس_في_جي_سفج_2_سفج` | `cairosvg.svg2svg` | دالة |
| `كايرو_إس_في_جي_سفج_2_يبس` | `cairosvg.svg2eps` | دالة |
| `كايرو_إس_في_جي_سفج_سفج` | `cairosvg.svg.svg` | دالة |
| `كايرو_إس_في_جي_سورفاك_EPS_سورفاك` | `cairosvg.surface.EPSSurface` | دالة |
| `كايرو_إس_في_جي_سورفاك_PDF_سورفاك` | `cairosvg.surface.PDFSurface` | دالة |
| `كايرو_إس_في_جي_سورفاك_PNG_سورفاك` | `cairosvg.surface.PNGSurface` | دالة |
| `كايرو_إس_في_جي_سورفاك_PNG_سورفاك_فينيش` | `cairosvg.surface.PNGSurface.finish` | دالة |
| `كايرو_إس_في_جي_سورفاك_PS_سورفاك` | `cairosvg.surface.PSSurface` | دالة |
| `كايرو_إس_في_جي_سورفاك_SVG_سورفاك` | `cairosvg.surface.SVGSurface` | دالة |
| `كايرو_إس_في_جي_سورفاك_بارس_فونت` | `cairosvg.surface.parse_font` | دالة |
| `كايرو_إس_في_جي_سورفاك_سورفاك` | `cairosvg.surface.Surface` | دالة |
| `كايرو_إس_في_جي_سورفاك_سورفاك_دراو` | `cairosvg.surface.Surface.draw` | دالة |
| `كايرو_إس_في_جي_سورفاك_سورفاك_ضبط_كونتيكست_حجم` | `cairosvg.surface.Surface.set_context_size` | دالة |
| `كايرو_إس_في_جي_سورفاك_سورفاك_طبّق_كولور` | `cairosvg.surface.Surface.map_color` | دالة |
| `كايرو_إس_في_جي_سورفاك_سورفاك_فينيش` | `cairosvg.surface.Surface.finish` | دالة |
| `كايرو_إس_في_جي_سورفاك_سورفاك_كونفيرت` | `cairosvg.surface.Surface.convert` | دالة |
| `كايرو_إس_في_جي_شابيس_بوليجون` | `cairosvg.shapes.polygon` | دالة |
| `كايرو_إس_في_جي_شابيس_بوليلين` | `cairosvg.shapes.polyline` | دالة |
| `كايرو_إس_في_جي_شابيس_ريكت` | `cairosvg.shapes.rect` | دالة |
| `كايرو_إس_في_جي_شابيس_سطر` | `cairosvg.shapes.line` | دالة |
| `كايرو_إس_في_جي_شابيس_سيركل` | `cairosvg.shapes.circle` | دالة |
| `كايرو_إس_في_جي_شابيس_يليبس` | `cairosvg.shapes.ellipse` | دالة |
| `كايرو_إس_في_جي_فيتوريس_سوبورت_لانجواجيس` | `cairosvg.features.support_languages` | دالة |
| `كايرو_إس_في_جي_فيتوريس_طابق_فيتوريس` | `cairosvg.features.match_features` | دالة |
| `كايرو_إس_في_جي_فيتوريس_يملك_فيتوريس` | `cairosvg.features.has_features` | دالة |
| `كايرو_إس_في_جي_كس_بارس_ديكلاراتيونس` | `cairosvg.css.parse_declarations` | دالة |
| `كايرو_إس_في_جي_كس_بارس_ستيليشيتس` | `cairosvg.css.parse_stylesheets` | دالة |
| `كايرو_إس_في_جي_كس_جد_ستيليشيتس` | `cairosvg.css.find_stylesheets` | دالة |
| `كايرو_إس_في_جي_كس_جد_ستيليشيتس_روليس` | `cairosvg.css.find_stylesheets_rules` | دالة |
| `كايرو_إس_في_جي_كس_جلب_ديكلاراتيونس` | `cairosvg.css.get_declarations` | دالة |
| `كايرو_إس_في_جي_كولورس_كولور` | `cairosvg.colors.color` | دالة |
| `كايرو_إس_في_جي_كولورس_نيجات_كولور` | `cairosvg.colors.negate_color` | دالة |
| `كايرو_إس_في_جي_مسار_دراو_ماركيرس` | `cairosvg.path.draw_markers` | دالة |
| `كايرو_إس_في_جي_مسار_مسار` | `cairosvg.path.path` | دالة |
| `كايرو_إس_في_جي_نص_بوينت_فولوينج_مسار` | `cairosvg.text.point_following_path` | دالة |
| `كايرو_إس_في_جي_نص_مسار_طول` | `cairosvg.text.path_length` | دالة |
| `كايرو_إس_في_جي_نص_نص` | `cairosvg.text.text` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_اسحب_روتاتيون` | `cairosvg.helpers.pop_rotation` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_اضمم_ليتيرس` | `cairosvg.helpers.zip_letters` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_بريسيرف_راتيو` | `cairosvg.helpers.preserve_ratio` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_بوينت` | `cairosvg.helpers.point` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_بوينت_انجل` | `cairosvg.helpers.point_angle` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_بوينت_خطأ` | `cairosvg.helpers.PointError` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_بينت` | `cairosvg.helpers.paint` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_ترانسفورم` | `cairosvg.helpers.transform` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_حجم` | `cairosvg.helpers.size` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_دوّر` | `cairosvg.helpers.rotate` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_ديستانك` | `cairosvg.helpers.distance` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_روتاتيونس` | `cairosvg.helpers.rotations` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_سطّح` | `cairosvg.helpers.flatten` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_كليب_ريكت` | `cairosvg.helpers.clip_rect` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_كليب_ماركير_بوكس` | `cairosvg.helpers.clip_marker_box` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_كوادراتيك_بوينتس` | `cairosvg.helpers.quadratic_points` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_نود_فورمات` | `cairosvg.helpers.node_format` | دالة |
| `كايرو_إس_في_جي_هيلبيرس_نورماليز` | `cairosvg.helpers.normalize` | دالة |
| `كايرو_إس_في_جي_ورل_اقرأ_ورل` | `cairosvg.url.read_url` | دالة |
| `كايرو_إس_في_جي_ورل_بارس_ورل` | `cairosvg.url.parse_url` | دالة |
| `كايرو_إس_في_جي_ورل_ساف_فيتش` | `cairosvg.url.safe_fetch` | دالة |
| `كايرو_إس_في_جي_ورل_فيتش` | `cairosvg.url.fetch` | دالة |
| `كايرو_إس_في_جي_ورل_نت_كومباتيبل_مسار` | `cairosvg.url.nt_compatible_path` | دالة |
| `كايرو_إس_في_جي_ورل_نورماليز_ورل` | `cairosvg.url.normalize_url` | دالة |
| `كايرو_إس_في_جي_يماج_يماج` | `cairosvg.image.image` | دالة |
| `كايرو_إس_في_جي_يماج_ينفيرت_يماج` | `cairosvg.image.invert_image` | دالة |
| `كايرو_إس_في_جي_باوندينج_بوكس_PATH_ليتيرس` | `cairosvg.bounding_box.PATH_LETTERS` | ثابت |
| `كايرو_إس_في_جي_فيتوريس_ROOT` | `cairosvg.features.ROOT` | ثابت |
| `كايرو_إس_في_جي_فيتوريس_لغة` | `cairosvg.features.LOCALE` | ثابت |
| `كايرو_إس_في_جي_فيرسيون` | `cairosvg.VERSION` | ثابت |
| `كايرو_إس_في_جي_مسار_PATH_ليتيرس` | `cairosvg.path.PATH_LETTERS` | ثابت |
| `كايرو_إس_في_جي_هيلبيرس_PATH_ليتيرس` | `cairosvg.helpers.PATH_LETTERS` | ثابت |
| `كايرو_إس_في_جي_ورل_فيرسيون` | `cairosvg.url.VERSION` | ثابت |
