# مجلة حكايات جدو — magazine template

Code-generated A4 kids magazine matching the approved UI/UX design (issue 1, 2026-12-02).
Layout is HTML/CSS → PDF via headless Chrome. Free tools only.

## Files
- `template.html` — all 5 page templates (cover, story, letters, colors/numbers, games).
  Issue content lives in the `ISSUE` object at the bottom; swap it per issue.
- `fonts/` — Marhey (display) + Cairo (body), variable TTFs, OFL licensed (Google Fonts).
- `assets/` — illustration slots. Current files are reference crops from the approved
  design mock; production issues get renders from the STYLE-CINE pipeline (kids_cine.py).
- `build/` — output PDFs (gitignored content is fine to keep local).

## Render
```bash
google-chrome --headless=new --disable-gpu --virtual-time-budget=10000 \
  --print-to-pdf=build/issue1_draft.pdf --no-pdf-header-footer template.html
```

## Asset slots per issue (for the STYLE-CINE renderer)
- `cover_hero` — cover scene: لولو + بيبو + عنصر العدد (هنا: بالونة حمراء)، غروب/طبيعة.
- `story_header` — مشهد القصة الرئيسي (لولو عند الشباك والبالونة على الشجرة).
- `letters_header` — مشهد حرف العدد مع كلماته.
- `card_*` ×3 — صورة كل كلمة من كلمات الحرف (بطة/بيت/بالونة للعدد ١).
- `numbers_header` — بيبو مع عناصر العدّ (٣ نجوم للعدد ١).
- `games_header` — لولو وبيبو في مشهد مرح.
- `diff_a` / `diff_b` — مشهدان متطابقان مع ٣ اختلافات.

## Palette (sampled from approved design)
purple #24003C · pink #F0609C · yellow #FCD830 · cream #FFFBF0 · pale chip #FCF0C0 · pill #D9F2F2

## Rules (from Ahmed)
- No issue publishes before Ahmed reviews and approves it.
- Approved style only: current STYLE-CINE (approved 2026-12-02 4:04) once it passes the test-scene review.
- Every issue also gets a video version (same characters + cinematic style).
