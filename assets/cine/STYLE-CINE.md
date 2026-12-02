# ستايل حكايات جدو المعتمد: سينمائي 3D

اعتمده أحمد بتاريخ 2 ديسمبر 2026 بكلمة «المستوي دا» على نسختي المشهد السينمائي (A و B).
الستايل ده يحل محل الرسم الكودي القديم (flat vector) نهائياً.

## 1) وصف الستايل
فيلم أنيميشن 3D بجودة استوديو كبير (Pixar/DreamWorks). فرو بشعيرات فردية مع subsurface scattering، خامات حقيقية (صوف الكوفية، الساتان في الفيونكة، الطحلب والحجر المبلول)، إضاءة سينمائية (شمس منخفضة، volumetric god rays، rim light دافي على الفرو، ظلال تيل باردة)، وعمق مشهد بطبقات (foreground تفاصيل، mid-ground، خلفية بعيدة بـ haze).

## 2) الشخصيات (ثابتة، ممنوع تغييرها)
| الشخصية | الوصف | اللون الأساسي |
|---|---|---|
| لولو | تعلب برتقالي، بطن وكمامة كريمي، كوفية صوف أزرق | #FF8C29 / #FFF6E8 / كوفية #256FC4 |
| بيبو | فيل أزرق فاتح، ودان وردي من جوه، فيونكة صفرا على الراس | #78BEF5 / #FFD728 |
| فيلفيل | فيل بيبي، منديل رقبة أحمر | #78BEF5 / #EF4444 |

قواعد: نفس الوش والنِسَب والألوان والإكسسوار. ممنوع إضافة أو حذف أي إكسسوار. ممنوع تغيير ستايل الفرو.

## 3) الملفات المرجعية (استخدمها كـ reference images في أي توليد)
- /downloads/hakayat/art/lulu_v2.png
- /downloads/hakayat/art/bibo_v2.png
- /downloads/hakayat/art/filfil_v2.png
- شيت التعبيرات والأوضاع: /downloads/hakayat/art/characters_cine_bible.png (9 أوضاع لكل شخصية)
- المشهدين المعتمدين: /downloads/hakayat/art/scene_cine_a.png و scene_cine_b.png

## 4) قالب البرومبت (إنجليزي، املأ الأقواس)
```
Cinematic children's film still, ultra high detail, 16:9 wide shot.
The exact same two mascots from the reference images (<CHARACTERS>) - keep their faces,
proportions, colors and accessories IDENTICAL - <ACTION>.
RENDER QUALITY: premium 3D animated feature film look (Pixar/DreamWorks grade).
Individual fur strands, soft fur shading with subsurface scattering; matte skin with
subtle sheen; knitted wool stitches on the scarf; realistic wet moss and stone reflections.
ENVIRONMENT: <PLACE, 3 LAYERS: foreground detail / mid-ground action / distant background>.
LIGHTING: <TIME OF DAY>, volumetric light shafts, warm rim light on fur edges,
cool teal ambient shadow, glowing dust motes.
Camera: 35mm or 50mm, shallow depth of field, creamy bokeh, cinematic color grading
(warm highlights, teal shadows). No text, no logos, no watermark.
```

## 5) قواعد إنتاج مهمة
1. أي نص عربي (عنوان، كابشن) يترسم في الكود مش في الصورة المولدة. الصور بتطلع من غير أي حروف.
2. كل صورة تتحفظ 16:9. الرندر بيرجع 1672x941 تقريباً، وده مقاس كافي للمونتاج 1080p.
3. لو محتاج 4K: upscale بخطوتين Lanczos + unsharp خفيف (الكود تحت). متعملش resize مرة واحدة.
4. كل شخصية جديدة في مشهد: لازم تمرر صورة الشخصية كـ reference، وإلا الوش بيتغير.
5. اللقطة الواحدة متحطش فيها أكتر من 3 عناصر كبيرة، عشان تفضل واضحة على الموبايل.

## 6) كود الـ 4K
```python
from PIL import Image, ImageFilter
def up4k(src, dst):
    im = Image.open(src).convert("RGB"); w, h = im.size
    s = im.resize((int(w*1.45), int(h*1.45)), Image.LANCZOS)
    s = s.resize((3840, round(h*3840/w)), Image.LANCZOS)
    if s.height != 2160:
        top = max(0, (s.height-2160)//2); s = s.crop((0, top, 3840, top+2160))
    s.filter(ImageFilter.UnsharpMask(radius=1.4, percent=70, threshold=3)).save(dst, "PNG", optimize=True)
```

## 7) البالِت
برتقالي #FF8C29 · كريمي #FFF6E8 · أزرق الكوفية #256FC4 · أزرق الفيل #78BEF5 · أصفر الفيونكة #FFD728 · أصفر العنوان #FFE131 · برقوقي #2A093E · سماوي #6CB6FF → #AADCFF · أخضر تلة #60B056 · وردي #F068A0

## 8) اللي ممنوع
- الرسم الكودي/الفلات فيكتور القديم.
- أي كتابة أو لوجو أو watermark جوه الصورة المولدة.
- تغيير ملامح أو إكسسوارات الشخصيات.
- ألوان فاقعة بدون تدرج سينمائي.
