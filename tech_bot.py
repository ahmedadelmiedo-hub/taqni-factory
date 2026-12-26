"""Taqni (تقني): Arabic tech shorts factory.
Gemini writes a hook-first script -> edge-tts voice (word timings) -> animated tech visuals
-> real, scene-specific footage + discreet captions -> 9:16 mp4 -> optional YouTube upload.
Free tooling only. Env: GEMINI_API_KEY (required), PEXELS_API_KEY (optional), YT_TOKEN_JSON (upload),
DRY_RUN=1 (default for manual runs), PRIVACY_STATUS, TTS_VOICE, TTS_RATE, TOPIC (override)."""
import asyncio, json, math, os, random, re, subprocess, sys, time
from urllib.parse import urlparse
import requests
import edge_tts
import arabic_reshaper
from bidi.algorithm import get_display
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
HISTORY = os.path.join(HERE, "history.json")
W, H = 1080, 1920
VOICE = os.getenv("TTS_VOICE", "ar-EG-ShakirNeural")
RATE = os.getenv("TTS_RATE", "+5%")
MODELS = [m.strip() for m in os.getenv("GEMINI_MODEL", "gemini-3.5-flash,gemini-3.5-flash-lite,gemini-flash-latest").split(",") if m.strip()]
FONT = os.path.join(HERE, "fonts", "NotoSansArabic-Black.ttf")
FONT_URL = "https://raw.githubusercontent.com/notofonts/notofonts.github.io/main/fonts/NotoSansArabic/hinted/ttf/NotoSansArabic-Black.ttf"

PILLARS = {
    "explain": "ليه موبايلك بيعمل كده: بطارية، سخونة، بطء",
    "tricks": "إعدادات وحيل مخفية في الأندرويد والواتساب",
    "save": "توفير شحن ونت وتخزين",
    "gear": "أكسسوارات تستاهل (شواحن، اكسسوارات عربية) = فيديو عمولة",
    "news": "أخبار وتقنيات جديدة ببساطة، من غير تعقيد",
}
import datetime
WEEK_PLAN = {5: "tricks", 6: "gear", 0: "explain", 1: "save", 2: "tricks", 3: "explain", 4: "news"}
CAIRO = datetime.timezone(datetime.timedelta(hours=2))


def pick_pillar():
    day = int(os.getenv("FORCE_DAY", datetime.datetime.now(CAIRO).weekday()))
    return WEEK_PLAN[day]


AFF = os.getenv("AFFILIATE_LINKS", "")  # JForce links, comma separated, from the catalog file
SERIES = ["خرافة تقنية", "ثانية ثانية AI", "إعداد لازم تقفله", "قصة شركة في دقيقة", "نصبة اتكشفت"]


def ensure_font():
    for p in (FONT, "/usr/share/fonts/truetype/noto/NotoSansArabic-Black.ttf"):
        if os.path.exists(p):
            return p
    os.makedirs(os.path.dirname(FONT), exist_ok=True)
    r = requests.get(FONT_URL, timeout=60); r.raise_for_status()
    open(FONT, "wb").write(r.content)
    return FONT


def ar(s):
    s = re.sub(r'[\u064B-\u0652\u0670]', '', s)
    return get_display(arabic_reshaper.reshape(s))


def load_hist():
    try:
        return json.load(open(HISTORY, encoding="utf-8"))
    except Exception:
        return []


def save_hist(h):
    json.dump(h[-300:], open(HISTORY, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- script
def gemini(prompt):
    key = os.environ["GEMINI_API_KEY"]
    last = None
    for model in MODELS:
        for t in range(3):
            try:
                r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                  params={"key": key}, timeout=90,
                                  json={"contents": [{"parts": [{"text": prompt}]}],
                                        "generationConfig": {"temperature": 0.9, "responseMimeType": "application/json"}})
                if r.status_code in (400, 404, 429):
                    print(f"[gemini:{model}] HTTP {r.status_code}, skipping model"); break
                r.raise_for_status()
                txt = r.json()["candidates"][0]["content"]["parts"][0]["text"]
                return json.loads(re.sub(r"^```json|```$", "", txt.strip()).strip())
            except Exception as e:
                last = e; print(f"[gemini:{model}] {type(e).__name__}"); time.sleep(8 * (t + 1))
    raise RuntimeError(f"gemini failed: {last}")


def make_script():
    hist = load_hist()
    used = [h["title"] for h in hist[-60:]]
    counts = {}
    for h in hist[-20:]:
        counts[h.get("pillar")] = counts.get(h.get("pillar"), 0) + 1
    pillar = pick_pillar()
    topic = os.getenv("TOPIC", "")
    series = random.choice(SERIES)
    prompt = f"""أنت كاتب محتوى تقني مصري لقناة شورتس اسمها "تقني". اكتب سكريبت فيديو عمودي مدته 40 إلى 55 ثانية بالعامية المصرية البسيطة (مفهومة لأي حد، من غير مصطلحات معقدة).
المحور: {PILLARS[pillar]}. السلسلة (اختياري تستخدمها): {series}. {('الموضوع المطلوب: ' + topic) if topic else 'اختار موضوع محدد وجذاب وغير مكرر.'}
قواعد صارمة:
- اختار موضوع له صور ولقطات فعلية واضحة، مثل شحن الهاتف أو حرارة البطارية أو الراوتر أو تصوير الكاميرا أو أجهزة الكمبيوتر. ارفض مواضيع تعتمد على تصوير قوائم تطبيق بعينها إلا لو عندك تسجيل شاشة حقيقي. لا تدّعي إن لقطة عامة بتعرض واجهة التطبيق الحقيقية، وخلي لقطات الأفراد عامة وغير مرتبطة باتهام أو إساءة.
- ابدأ بفعل أو لقطة قريبة تشد العين، ثم وضّح السبب بالمشاهدة، وبعدها قدّم نصيحة عملية واحدة واضحة. اكتب للمونتير قبل ما تكتب للمعلّق؛ اربط كل جملة بلقطة قابلة للتصوير.
- المعلومة لازم تكون صحيحة ومؤكدة ومعروفة. ممنوع تأليف أرقام أو أسعار أو أخبار أو أسماء. لو مش متأكد من رقم، متكتبوش. ممنوع ذكر أسعار أو إصدارات متغيرة.
- المشهد الأول هوك صادم أو سؤال فضول في أقل من 12 كلمة، يتكلم عن فايدة أو خطر يخص المشاهد نفسه. بدون "أهلا" وبدون مقدمات.
- بعدها 4 إلى 6 مشاهد: كل مشهد جملة أو جملتين قصار (10 إلى 22 كلمة)، فيها معلومة واحدة واضحة وخطوة عملية لو ينفع.
- المشهد الأخير: خلاصة + دعوة للمتابعة قصيرة، وآخر جملة ترجع للهوك عشان الفيديو يتعاد (لوب).
- ممنوع كلام سياسي أو ديني أو طبي، وممنوع تعليم نصب أو اختراق (الأمان للدفاع بس).
- لا تكرر هذه العناوين: {used}
رجّع JSON فقط بالمفاتيح:
title (عنوان يوتيوب أقل من 60 حرف، فجوة فضول + فايدة، بالمصري),
description (سطرين + كلمة هاشتاج #Shorts #تقني),
tags (8 كلمات),
scenes (قائمة، كل عنصر: narration بالمصري بدون رموز وبالتشكيل الخفيف لو لازم, visual_queries (قائمة فيها 2 إلى 3 عبارات بحث بالإنجليزي لقطات حركة واضحة ومختلفة مرتبطة بالمشهد، مثل close up plugging USB C charger into smartphone أو hands holding a hot phone. استخدم الموضوع والأداة والفعل، ممنوع كلمات عامة مثل technology و abstract و background))."""
    data = gemini(prompt)
    scenes = [s for s in data["scenes"] if s.get("narration", "").strip()]
    if not 4 <= len(scenes) <= 8:
        raise ValueError("expected 4-8 narrated scenes")
    for scene in scenes:
        queries = scene.get("visual_queries")
        if not isinstance(queries, list) or not 2 <= len(queries) <= 3 or any(not isinstance(q, str) or len(q.split()) < 3 for q in queries):
            raise ValueError("each scene needs 2-3 concrete visual queries")
    data["scenes"] = scenes
    data["_pillar"] = pillar
    return data


# ---------------------------------------------------------------- voice
async def _tts_request(text, path, attempts):
    """Retry one utterance with bounded backoff; never keep a broken MP3."""
    partial = path + ".part"
    last_error = None
    for attempt in range(attempts):
        words = []
        try:
            com = edge_tts.Communicate(text, VOICE, rate=RATE, boundary="WordBoundary")
            with open(partial, "wb") as f:
                async for ch in com.stream():
                    if ch["type"] == "audio":
                        f.write(ch["data"])
                    elif ch["type"] == "WordBoundary":
                        words.append((ch["text"], ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7))
            if not os.path.getsize(partial) or not words or dur(partial) <= 0:
                raise RuntimeError("TTS returned empty/invalid audio or word timings")
            os.replace(partial, path)
            return words
        except Exception as e:
            last_error = e
            if os.path.exists(partial):
                os.remove(partial)
            print(f"[tts retry {attempt + 1}/{attempts}] {type(e).__name__}")
            if attempt + 1 < attempts:
                await asyncio.sleep(min(20, 4 * (2 ** attempt)) + random.uniform(0, 2))
    raise RuntimeError("tts request failed: " + text[:40]) from last_error


async def _tts(text, path):
    # Preserve the configured Egyptian voice and precise word captions.
    # If a complete scene repeatedly fails, retry shorter utterances independently.
    try:
        return await _tts_request(text, path, 4)
    except RuntimeError:
        tokens = text.split()
        if len(tokens) < 2:
            return await _tts_request(text, path, 6)
        print("[tts fallback] splitting scene into shorter requests")
    split_at = len(tokens) // 2
    # Prefer a nearby punctuation break to avoid an unnatural pause.
    cuts = [i + 1 for i, token in enumerate(tokens[:-1])
            if token.endswith(("،", ".", "؟", "!", "؛"))]
    if cuts:
        split_at = min(cuts, key=lambda i: abs(i - split_at))
    phrases = [" ".join(tokens[:split_at]), " ".join(tokens[split_at:])]
    clips, words, offset = [], [], 0.0
    joined = path + ".joined.mp3"
    try:
        for i, phrase in enumerate(phrases):
            clip = path + f".chunk{i}.mp3"
            clips.append(clip)
            chunk_words = await _tts_request(phrase, clip, 6)
            words.extend((word, begin + offset, end + offset)
                         for word, begin, end in chunk_words)
            offset += dur(clip)
        # Decode and concatenate, rather than append incompatible MP3 streams.
        subprocess.check_call(["ffmpeg", "-y", "-v", "error",
                               "-i", clips[0], "-i", clips[1],
                               "-filter_complex", "[0:a][1:a]concat=n=2:v=0:a=1[a]",
                               "-map", "[a]", "-c:a", "libmp3lame", "-q:a", "3", joined])
        if dur(joined) <= 0:
            raise RuntimeError("joined TTS audio is invalid")
        os.replace(joined, path)
        print("[tts fallback] recovered scene with configured voice")
        return words
    finally:
        for temporary in clips + [joined]:
            if os.path.exists(temporary):
                os.remove(temporary)


def dur(path):
    o = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(o.strip())


# ---------------------------------------------------------------- visuals
PEXELS_SEARCH = "https://api.pexels.com/v1/videos/search"
STOCK_MAX_BYTES = 70 * 1024 * 1024
STOCK_SEARCH_CACHE = {}
STOCK_USED = set()
STOCK_CREDITS = []


def _pexels_candidates(query):
    if query in STOCK_SEARCH_CACHE:
        return STOCK_SEARCH_CACHE[query]
    key = os.getenv("PEXELS_API_KEY", "").strip()
    if not key:
        raise RuntimeError("PEXELS_API_KEY missing; refusing to render generic background")
    for attempt in range(3):
        try:
            response = requests.get(PEXELS_SEARCH, headers={"Authorization": key},
                                    params={"query": query, "orientation": "portrait",
                                            "size": "medium", "per_page": 15}, timeout=20)
            response.raise_for_status()
            break
        except requests.RequestException as error:
            code = error.response.status_code if error.response is not None else 0
            if attempt == 2 or (code and code not in (429, 500, 502, 503, 504)):
                raise RuntimeError(f"Pexels footage search failed ({code or type(error).__name__})") from None
            time.sleep(3 * (attempt + 1))
    candidates = response.json().get("videos", [])
    STOCK_SEARCH_CACHE[query] = candidates
    return candidates


def _download_stock(query, tmp, min_seconds):
    """Select an unused portrait MP4, not a random stock shot."""
    for video in _pexels_candidates(query):
        ident = video.get("id")
        if not ident or ident in STOCK_USED or float(video.get("duration") or 0) < min_seconds + 0.1:
            continue
        variants = []
        for item in video.get("video_files", []):
            width, height = item.get("width") or 0, item.get("height") or 0
            link = item.get("link", "")
            parsed = urlparse(link)
            if (item.get("file_type") != "video/mp4" or width < 540 or height < 960
                    or width >= height or max(width, height) > 2560
                    or parsed.scheme != "https"
                    or not parsed.hostname
                    or not (parsed.hostname == "pexels.com" or parsed.hostname.endswith(".pexels.com"))):
                continue
            # Closest to vertical 1080p, with minimum cropping.
            variants.append((abs(width / height - W / H), abs(height - H), item))
        variants.sort(key=lambda item: item[:2])
        for _, _, item in variants[:2]:
            destination = os.path.join(tmp, f"stock_{ident}.mp4")
            partial = destination + ".part"
            try:
                with requests.get(item["link"], stream=True, timeout=(10, 30)) as response:
                    response.raise_for_status()
                    byte_count = 0
                    with open(partial, "wb") as output:
                        for block in response.iter_content(256 * 1024):
                            byte_count += len(block)
                            if byte_count > STOCK_MAX_BYTES:
                                raise ValueError("stock clip exceeds size limit")
                            output.write(block)
                os.replace(partial, destination)
                if dur(destination) < min_seconds:
                    raise ValueError("stock clip shorter than needed")
                STOCK_USED.add(ident)
                creator = (video.get("user") or {}).get("name") or "Pexels contributor"
                credit_url = video.get("url") or f"https://www.pexels.com/video/{ident}/"
                STOCK_CREDITS.append(f"{creator} — {credit_url}")
                print(f"[footage] {query}: Pexels video {ident}, {creator}")
                return destination
            except (requests.RequestException, OSError, ValueError, subprocess.CalledProcessError) as error:
                print(f"[footage skip] {ident}: {type(error).__name__}")
                for bad in (partial, destination):
                    if os.path.exists(bad):
                        os.remove(bad)
    return None


def footage_bg(queries, d, path, tmp, i):
    """Only real relevant stock; 2–3 second cuts, no circuit-card fallback."""
    frames = max(1, math.ceil(d * 30))
    count = max(1, math.ceil(frames / 81))
    segments = []
    for k in range(count):
        length_frames = frames // count + (1 if k < frames % count else 0)
        length = length_frames / 30
        clip = None
        # Rotate through the scene-specific descriptive queries.
        for n in range(len(queries)):
            query = queries[(k + n) % len(queries)]
            clip = _download_stock(query, tmp, length)
            if clip:
                break
        if not clip:
            raise RuntimeError(f"No suitable real footage for scene {i+1}: {queries}; no background fallback")
        segment = os.path.join(tmp, f"seg{i}_{k}.mp4")
        start = min(0.35, max(0.0, dur(clip) - length - 0.1))
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,"
              f"crop={W}:{H},setsar=1,fps=30,format=yuv420p")
        subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-ss", f"{start:.3f}",
                               "-i", clip, "-vf", vf, "-frames:v", str(length_frames),
                               "-an", "-c:v", "libx264", "-preset", "veryfast",
                               "-crf", "21", "-pix_fmt", "yuv420p", segment])
        segments.append(segment)
    listing = os.path.join(tmp, f"segs{i}.txt")
    with open(listing, "w") as output:
        output.writelines(f"file '{part}'\n" for part in segments)
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                           "-i", listing, "-c", "copy", path])
    return True


def text_png(text, path, size_max=150, y_center=H // 2 - 80, color=(255, 255, 255), stroke=(0, 0, 0)):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    words = text.split()
    size = size_max
    while True:
        f = ImageFont.truetype(ensure_font(), size, layout_engine=ImageFont.Layout.BASIC)
        lines, cur = [], []
        for w in words:
            trial = " ".join(cur + [w])
            if d.textlength(ar(trial), font=f) <= W * 0.86 or not cur:
                cur.append(w)
            else:
                lines.append(" ".join(cur)); cur = [w]
        if cur:
            lines.append(" ".join(cur))
        if (len(lines) <= 3 and max(d.textlength(ar(l), font=f) for l in lines) <= W * 0.9) or size < 56:
            break
        size -= 8
    lh = int(size * 1.55)
    y = y_center - lh * len(lines) // 2
    for l in lines:
        t = ar(l); tw = d.textlength(t, font=f)
        d.text(((W - tw) / 2, y), t, font=f, fill=color, stroke_width=max(3, size // 15), stroke_fill=stroke)
        y += lh
    img.save(path)


def render_scene(i, sc, words, audio_path, d, tmp):
    """Returns path of scene mp4 (video+audio), length d seconds."""
    base = os.path.join(tmp, f"bg{i}")
    clip = base + ".mp4"
    footage_bg(sc["visual_queries"], d, clip, tmp, i)
    inputs = ["-i", clip]
    bgf = "[0:v]setsar=1[bg]"
    # Discreet subtitles only: no on-screen cards, blocks, titles, or generic graphics.
    overlays = []
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 4 or w[0].endswith(("،", ".", "؟", "!")):
            chunks.append(cur); cur = []
    if cur:
        chunks.append(cur)
    for k, ch in enumerate(chunks):
        start = ch[0][1]
        end = chunks[k + 1][0][1] if k + 1 < len(chunks) else d
        p = os.path.join(tmp, f"cap{i}_{k}.png")
        text_png(" ".join(w[0] for w in ch), p, size_max=64, y_center=int(H * 0.73))
        overlays.append((p, start, end))
    cmd = ["ffmpeg", "-y", "-v", "error"] + inputs
    for p, _, _ in overlays:
        cmd += ["-i", p]
    cmd += ["-i", audio_path]
    fc = [bgf]
    last = "bg"
    for n, (p, s, e) in enumerate(overlays):
        fc.append(f"[{last}][{n + 1}:v]overlay=0:0:enable='between(t,{s:.2f},{e:.2f})'[o{n}]")
        last = f"o{n}"
    out = os.path.join(tmp, f"scene{i}.mp4")
    cmd += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", f"{len(overlays) + 1}:a",
            "-t", f"{d:.2f}", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k", out]
    subprocess.check_call(cmd)
    return out


def build(data, tmp):
    os.makedirs(tmp, exist_ok=True)
    scenes = data["scenes"][:int(os.getenv("MAXSCENES", "99"))]
    STOCK_SEARCH_CACHE.clear(); STOCK_USED.clear(); STOCK_CREDITS.clear()
    parts = []
    for i, sc in enumerate(scenes):
        ap = os.path.join(tmp, f"a{i}.mp3")
        words = asyncio.run(_tts(sc["narration"], ap))
        d = dur(ap) + 0.25
        parts.append(render_scene(i, sc, words, ap, d, tmp))
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    out = os.path.join(OUT, "short.mp4")
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
                           "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])
    data["_footage_credits"] = list(STOCK_CREDITS)
    print("[footage credits]", json.dumps(data["_footage_credits"], ensure_ascii=False))
    return out


# ---------------------------------------------------------------- upload
def build_description(data):
    d = data.get("description", "").strip()
    if AFF:
        d += "\n\nالروابط في أول تعليق (لينك أفلييت)."
    credits = data.get("_footage_credits", [])
    if credits:
        d += "\n\nلقطات من Pexels: https://www.pexels.com/\n" + "\n".join(credits)
    return d + "\n\n#Shorts #تقني"


def upload(path, data):
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build as gbuild
    from googleapiclient.http import MediaFileUpload
    creds = Credentials.from_authorized_user_info(json.loads(os.environ["YT_TOKEN_JSON"]))
    yt = gbuild("youtube", "v3", credentials=creds)
    title = data["title"][:95]
    desc = build_description(data)
    body = {"snippet": {"title": title, "description": desc, "tags": data.get("tags", [])[:15], "categoryId": "28",
                        "defaultLanguage": "ar", "defaultAudioLanguage": "ar"},
            "status": {"privacyStatus": os.getenv("PRIVACY_STATUS", "public"), "selfDeclaredMadeForKids": False}}
    req = yt.videos().insert(part="snippet,status", body=body, media_body=MediaFileUpload(path, chunksize=-1, resumable=True))
    resp = None
    while resp is None:
        _, resp = req.next_chunk()
    print("uploaded", resp["id"])
    vid = resp["id"]
    if AFF:
        try:
            links = "\n".join(x.strip() for x in AFF.split(",") if x.strip())
            yt.commentThreads().insert(part="snippet", body={"snippet": {"videoId": vid,
                "topLevelComment": {"snippet": {"textOriginal": links + "\nلينك أفلييت"}}}}).execute()
        except Exception as e:  # needs youtube.force-ssl scope; pin by hand in Studio (API cannot pin)
            print("first comment failed:", e)
    return vid


def main():
    tmp = os.path.join(HERE, "tmp")
    os.makedirs(tmp, exist_ok=True)
    cache = os.path.join(tmp, "data.json")
    if os.getenv("RESUME") and os.path.exists(cache):
        data = json.load(open(cache, encoding="utf-8"))
    else:
        data = make_script()
        json.dump(data, open(cache, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(data, ensure_ascii=False, indent=1))
    path = build(data, tmp)
    print("video:", path, round(dur(path), 1), "s")
    if os.getenv("DRY_RUN", "1").strip().lower() in ("1", "true"):
        print("dry run: no upload"); return
    today = datetime.datetime.now(CAIRO).date().isoformat()
    if any(h.get("date") == today and h.get("id") for h in load_hist()):
        sys.exit("فيديو النهاردة اترفع بالفعل — قاعدة فيديو واحد في اليوم")
    vid = upload(path, data)
    h = load_hist(); h.append({"date": today, "title": data["title"], "pillar": data.get("_pillar"), "id": vid}); save_hist(h)


if __name__ == "__main__":
    main()
