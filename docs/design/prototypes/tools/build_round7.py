"""Design 7 · independent snapshot of Design 6 with original paintings for every direction.

Run python -I build_round7.py. Read the shared fonts, texts, colour tokens, verified reader inputs
and fallback drawings without writing to Design 6. Only round-7.html is generated here.
Use encode_round7.cjs after replacing a source painting.
"""

import hashlib
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.normpath(os.path.join(HERE, ".."))
DESIGN = os.path.normpath(os.path.join(PROTO, ".."))
WORKSPACE = os.path.normpath(os.path.join(DESIGN, "..", "..", ".."))
FRONTEND = os.path.join(WORKSPACE, "tajweed-frontend")
ASSETS = os.path.join(PROTO, "assets")
I18N = os.path.join(PROTO, "i18n")
OUT = os.path.join(PROTO, "round-7.html")
FONTS_OUT = os.path.join(DESIGN, "elements", "design-6", "fonts")

sys.path.insert(0, HERE)
import verify_mushaf_layout as layout  # noqa: E402  (our own committed checker beside this script)

LAYOUT = os.path.join(ASSETS, "digitalkhatt", "quran_text_old_madinah.ts")
TANZIL = os.path.join(ASSETS, "tanzil", "quran-uthmani.txt")
META = os.path.join(ASSETS, "tanzil", "quran-data.xml")
CODES = os.path.join(ASSETS, "kfgqpc", "mushaf.txt")
SHA = {  # recorded in assets/README.md and assets/tanzil/README.md
    LAYOUT: "08972d48c6c250fda4ce9c58a2f23be52c17b0cf097ac093a040e3c392b79f07",
    CODES: "307c073476a759ef182bb67229c05a843c5eecce91a81119c349951e421703f3",
}

LANGS = ["ar", "en", "ru", "es", "de", "it", "fr", "ur", "hi", "ko", "id", "ja", "zh", "tr", "bn", "fa", "ms", "sw",
         "ha", "pt", "ps", "uz"]
NATIVE = {"ar": "العربية", "en": "English", "ru": "Русский", "es": "Español", "de": "Deutsch", "it": "Italiano",
          "fr": "Français", "ur": "اردو", "hi": "हिन्दी", "ko": "한국어", "id": "Bahasa Indonesia", "ja": "日本語",
          "zh": "中文", "tr": "Türkçe", "bn": "বাংলা", "fa": "فارسی", "ms": "Bahasa Melayu", "sw": "Kiswahili",
          "ha": "Hausa", "pt": "Português", "ps": "پښتو", "uz": "Oʻzbekcha"}
RTL = ["ar", "ur", "fa", "ps"]

# The interface fonts, copied from the web's own packages (@fontsource, SIL OFL 1.1): package -> subsets, weights.
FONTS = {
    "amiri": (["arabic", "latin"], [400, 700]),
    "amiri-quran": (["arabic"], [400]),
    "ibm-plex-sans-arabic": (["arabic", "latin"], [400, 600, 700]),
    "inter": (["latin", "latin-ext", "cyrillic"], [400, 600, 700]),
    "vazirmatn": (["arabic"], [400, 700]),
    "noto-naskh-arabic": (["arabic"], [400, 700]),
    "noto-nastaliq-urdu": (["arabic"], [400, 700]),
    "noto-sans-devanagari": (["devanagari"], [400, 700]),
    "noto-sans-bengali": (["bengali"], [400, 700]),
}

# Where each colour of a direction sits on its drawing (viewBox 360 × 120), for the points of F19. The roles and their
# order are design 3's own (`WHY` in round-3.html); the place is the part of the drawing the colour is named after
# (design-3-meanings.md §3.1 – §3.28). A position is a design choice, not an interpretation.
POINTS = {
    "suhuf": {"bg": (252, 86), "card": (92, 66), "dot": (58, 104), "ink": (228, 28)},
    "hira": {"primary": (150, 72), "card": (110, 106), "dot": (258, 70), "bg": (52, 30)},
    "ghar": {"primary": (176, 18), "card": (60, 24), "dot": (118, 55), "bg": (60, 108)},
    "taybah": {"primary": (68, 28), "second": (262, 34), "dot": (282, 48), "card": (170, 92)},
    "uhud": {"primary": (182, 56), "card": (122, 96), "dot": (62, 80), "second": (60, 16)},
    "ibil": {"card": (240, 86), "primary": (150, 16), "second": (62, 72), "dot": (196, 92)},
    "fajr": {"primary": (60, 108), "dot": (200, 30), "second": (130, 66), "bg": (300, 22)},
    "duha": {"primary": (180, 110), "dot": (292, 46), "second": (196, 66), "card": (60, 100)},
    "ghaith": {"primary": (212, 26), "dot": (120, 100), "second": (150, 60), "card": (58, 32)},
    # design 6's watercolour (watercolour.py): deep canopy, a pomegranate, a palm's crown, the garden's body
    "jannatan": {"primary": (240, 60), "dot": (122, 68), "second": (296, 34), "card": (160, 90)},
    # a direction design 6 adds (tokens-design-6.json); its drawing until its painting exists is watercolour.py's
    "sinwan": {"bg": (156, 92), "primary": (282, 84), "dot": (60, 30), "second": (26, 40)},
    "tin": {"primary": (56, 70), "dot": (266, 64), "second": (150, 100), "card": (286, 102)},
    "kawthar": {"primary": (100, 96), "second": (200, 102), "dot": (290, 24), "card": (236, 80)},
    "qamar": {"primary": (180, 16), "dot": (86, 56), "second": (190, 86), "card": (292, 26)},
    "dhariyat": {"primary": (180, 100), "dot": (300, 76), "second": (120, 46), "card": (312, 40)},
    "zar": {"primary": (100, 106), "dot": (90, 80), "second": (200, 96), "card": (300, 106)},
    "mara": {"primary": (180, 86), "dot": (232, 110), "second": (300, 100), "card": (60, 72)},
    "shajara": {"primary": (200, 12), "dot": (150, 108), "second": (290, 110), "card": (180, 60)},
    "tayr": {"primary": (100, 20), "dot": (240, 106), "second": (200, 40), "card": (292, 86)},
    "zill": {"primary": (130, 110), "dot": (300, 96), "second": (62, 70), "card": (220, 100)},
    "fulk": {"primary": (60, 106), "dot": (190, 60), "second": (300, 66), "card": (180, 106)},
    "asr": {"primary": (180, 40), "dot": (60, 56), "second": (300, 40), "card": (150, 110)},
    "mamdud": {"primary": (180, 26), "dot": (290, 106), "second": (120, 90), "card": (200, 100)},
    "anhar": {"primary": (120, 100), "dot": (270, 96), "second": (60, 80), "card": (240, 76)},
    "ghuraf": {"primary": (180, 90), "dot": (183, 16), "second": (300, 106), "card": (180, 58)},
    "qutuf": {"primary": (130, 40), "dot": (75, 108), "second": (300, 96), "card": (180, 100)},
    "khiyam": {"primary": (165, 60), "dot": (300, 96), "second": (215, 62), "card": (100, 86)},
    "nur": {"primary": (180, 70), "dot": (180, 100), "second": (266, 56), "card": (306, 102)},
    "mountains": {"bg": (60, 20), "dot": (190, 96), "text": (100, 102)},
}

# The home's sections, icons side by side (the author, 2026-12-24): what is used every day first, then design 3's order. The
# groups are only on «all sections».
TILES = [("nav.quran", "book"), ("nav.recitation", "ear"), ("nav.prayer", "shadow"), ("feature.f12", "hand"),
         ("nav.qibla", "kaaba"), ("nav.misbaha", "ex-misbaha"), ("feature.f6", "madd"), ("feature.f23", "ex-dua"),
         ("feature.f14", "sheet"), ("nav.hadith", "qalam"), ("nav.radio", "radio"), ("nav.search", "search"), ("feature.f52", "lexicon"),
         ("nav.mosques", "pin"), ("nav.hijri", "ex-cal"), ("nav.virtues", "mark"), ("nav.islamicDays", "marked-day"),
         ("feature.f39", "d3-names"), ("feature.f48", "d3-pnames"), ("nav.hifz", "d3-hifz"), ("nav.khatma", "progress"),
         ("nav.notes", "pencil"), ("nav.tracker", "sun"), ("nav.kids", "kite"), ("nav.zakat", "coins"),
         ("nav.sources", "volumes"), ("nav.settings", "dots")]
LIVES = [("nav.prophets", "lv-prophets"), ("nav.companions", "lv-companions"), ("nav.caliphs", "lv-caliphs"),
         ("nav.scholars", "d3-scholars")]
# The order of the groups on «all sections»; the groups themselves are the web's own (tajweed-frontend sections.ts).
GROUP_ORDER = ("quran", "listen", "prayer", "dhikr", "hifz", "know", "guides", "app", "lives")
ICONS = sorted({i for _, i in TILES + LIVES} | {"home", "book", "ear", "d3-all", "search", "moon", "sun", "dots",
                                                 "hand", "kaaba", "ex-misbaha", "prev", "next", "globe"})

# F19 positions in the displayed 360 × 120 panel, checked in both light conditions.
PAINTINGS = {
    "suhuf": {"bg": (199, 103), "card": (223, 92), "dot": (113, 101), "ink": (147, 103)},
    "hira": {"primary": (166, 79), "card": (108, 97), "dot": (149, 68), "bg": (238, 48)},
    "ghar": {"primary": (201, 99), "card": (79, 39), "dot": (151, 89), "bg": (99, 107)},
    "taybah": {"primary": (137, 81), "second": (188, 63), "dot": (201, 78), "card": (192, 98)},
    "ghaith": {"primary": (182, 72), "dot": (158, 110), "second": (199, 92), "card": (95, 43)},
    "uhud": {"primary": (225, 89), "dot": (138, 90), "second": (103, 36), "card": (175, 106)},
    "ibil": {"card": (150, 91), "primary": (200, 31), "second": (112, 83), "dot": (177, 109)},
    "fajr": {"primary": (155, 104), "dot": (191, 100), "second": (95, 106), "bg": (248, 48)},
    "duha": {"primary": (132, 106), "dot": (176, 90), "second": (255, 46), "card": (213, 103)},
    "tin": {"primary": (129, 75), "dot": (205, 91), "second": (146, 84), "card": (219, 102)},
    "qamar": {"primary": (125, 61), "dot": (196, 76), "second": (245, 88), "card": (153, 104)},
    "dhariyat": {"primary": (144, 94), "dot": (178, 88), "second": (91, 108), "card": (209, 103)},
    "zar": {"primary": (178, 80), "dot": (178, 56), "second": (160, 92), "card": (194, 94)},
    "mara": {"primary": (135, 99), "dot": (101, 106), "second": (212, 101), "card": (175, 104)},
    "shajara": {"primary": (148, 65), "dot": (172, 73), "second": (166, 48), "card": (159, 104)},
    "tayr": {"primary": (149, 71), "dot": (247, 104), "second": (209, 82), "card": (99, 45)},
    "zill": {"primary": (142, 108), "dot": (223, 102), "second": (271, 110), "card": (185, 105)},
    "fulk": {"primary": (192, 106), "dot": (132, 101), "second": (247, 94), "card": (148, 81)},
    "asr": {"primary": (127, 108), "dot": (105, 97), "second": (289, 99), "card": (197, 98)},
    "jannatan": {"primary": (63, 90), "dot": (93, 94), "second": (85, 60), "card": (268, 91)},
    "sinwan": {"bg": (169, 100), "primary": (262, 99), "dot": (130, 77), "second": (73, 68)},
    "kawthar": {"primary": (202, 99), "dot": (258, 100), "second": (102, 100), "card": (155, 109)},
    "mamdud": {"primary": (110, 70), "dot": (179, 61), "second": (147, 52), "card": (185, 108)},
    "anhar": {"primary": (90, 96), "dot": (268, 95), "second": (176, 94), "card": (115, 76)},
    "ghuraf": {"primary": (266, 92), "dot": (246, 86), "second": (208, 107), "card": (275, 75)},
    "qutuf": {"primary": (150, 79), "dot": (210, 101), "second": (187, 85), "card": (160, 110)},
    "khiyam": {"primary": (180, 98), "dot": (200, 85), "second": (150, 94), "card": (176, 75)},
    "nur": {"primary": (157, 81), "dot": (180, 96), "second": (181, 76), "card": (202, 102)},
    "mountains": {"bg": (157, 84), "dot": (232, 91), "text": (117, 86)},
}

# Reciters for the example recitation screen (AGENTS.md §7.3, verified on mp3quran): Arabic and Latin names.
RECITERS = [("محمد صديق المنشاوي", "Muhammad Siddiq al-Minshawi", ["MURATTAL", "MUJAWWAD", "MUALLIM"]),
            ("محمود خليل الحصري", "Mahmoud Khalil al-Husary", ["MURATTAL", "MUJAWWAD", "MUALLIM"]),
            ("عبد الباسط عبد الصمد", "Abdul Basit Abdus Samad", ["MURATTAL", "MUJAWWAD"]),
            ("محمد محمود الطبلاوي", "Muhammad Mahmoud al-Tablawi", ["MURATTAL", "MUJAWWAD"])]

# Example prayer times — shown with the note «مثال» (d6_example); the app calculates them on the device (§8.5).
EXAMPLE_TIMES = [("fajr", "05:12"), ("sunrise", "06:41"), ("dhuhr", "11:52"), ("asr", "14:41"), ("maghrib", "17:02"),
                 ("isha", "18:23")]

# Texts the script names through a variable (the regex over `T("…")` cannot see them).
EXTRA_KEYS = {"nav.home", "nav.quran", "nav.recitation", "sections.title", "sections.waiting", "sections.phones",
              "quran.makki", "quran.madani"}


def check(condition, where):
    """Stop without writing anything if a check fails."""
    if not condition:
        raise SystemExit("CHECK FAILED: " + str(where))


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def flat(d, prefix=""):
    out = {}
    for k, v in d.items():
        if isinstance(v, dict):
            out.update(flat(v, prefix + k + "."))
        else:
            out[prefix + k] = v
    return out


# ---------------------------------------------------------------------------------------------------------------
# The Quran: Tanzil text, the printed lines, the page-font codes
# ---------------------------------------------------------------------------------------------------------------

def word_groups(text):
    """Split an ayah into slices that cover it whole: a word with the pause marks and spaces that follow it."""
    starts = [m.start() for m in re.finditer(r"\S+", text) if layout.skeleton(m.group())]
    check(starts and starts[0] == 0, "an ayah begins with a mark")
    return [text[a:b] for a, b in zip(starts, starts[1:] + [len(text)])]


def quran():
    """Read the three files, check them, and place every Tanzil word on its printed line."""
    for path, digest in SHA.items():
        check(sha(path) == digest, path)
    tanzil = layout.parse_tanzil(TANZIL)
    check(len(tanzil) == 6236, "6236 ayahs")
    keys = sorted(tanzil)
    verses = [tanzil[k] for k in keys]
    check(all(ord(c) <= 0xFFFF for v in verses for c in v), "offsets in UTF-16 units equal Python's")
    root = ET.parse(META).getroot()
    suras = [dict(s.attrib) for s in root.iter("sura")]
    check(len(suras) == 114, "114 surahs")
    page_starts, quarter_starts, juz_starts, counts = layout.parse_meta(META)
    check(len(page_starts) == 604 and len(quarter_starts) == 240 and len(juz_starts) == 30, "metadata counts")
    # The quarter at 15:49 as printed (the author's mushaf, 2026-11-17; Tanzil gives 15:50) — AGENTS.md §8.1.
    check(quarter_starts[105] == (15, 50), "quarter 106 before the correction")
    quarter_starts[105] = (15, 49)
    index_of = {k: i for i, k in enumerate(keys)}
    layout.BASMALA_SKELETON = layout.skeleton(verses[0].replace(" ", ""))
    raw = layout.parse_layout(LAYOUT)
    check(len(raw) == 604 and all(len(p) == 15 for p in raw[2:]), "604 pages of 15 lines")
    with open(CODES, encoding="utf-8") as f:
        codes = [row.split(",", 1) for row in f.read().splitlines() if row]
    check(len(codes) == 6236, "a code row per ayah")

    groups = [word_groups(v) for v in verses]
    lines = [[None for _ in page] for page in raw]
    quarters = []                      # [page, line, verse index, quarter number]
    mismatch = set()                   # pages whose font codes do not follow the layout word by word
    offset = [0] * 6236
    vi = wi = gpos = 0
    pending_rub = False
    for page, line, kind, data in layout.walk_layout(raw, counts):
        row = lines[page - 1][line - 1]
        if kind == "rub":
            pending_rub = True
            continue
        if kind == "header":
            check(keys[vi] == (data, 1), ("header", page, line))
            lines[page - 1][line - 1] = ["h", data]
            continue
        if kind == "basmala":
            check(keys[vi] == (data, 1) and wi == 0 and data != 1, ("basmala", page, line))
            basmala = "".join(groups[vi][:4])
            check(layout.skeleton(basmala.replace(" ", "")) == layout.BASMALA_SKELETON, ("basmala words", page))
            offset[vi], wi = len(basmala), 4
            lines[page - 1][line - 1] = ["b", data]
            continue
        if row is None:
            row = lines[page - 1][line - 1] = ["t"]
        check(index_of[page_starts[page - 1]] <= vi < (index_of[page_starts[page]] if page < 604 else 6236),
              ("ayah outside its page", page, keys[vi]))
        glyph_page, glyphs = codes[vi]
        if kind == "end":
            check(data == keys[vi][1] and wi == len(groups[vi]) and offset[vi] == len(verses[vi]),
                  ("ayah end", page, line, keys[vi]))
            if int(glyph_page) != page or gpos + 1 != len(glyphs):
                mismatch.add(page)
            if len(row) == 1 or row[-1][0] != vi:
                row.append([vi, offset[vi], offset[vi], 0, ""])
            row[-1][3] = 1
            row[-1][4] += glyphs[gpos:gpos + 1]
            vi, wi, gpos = vi + 1, 0, 0
            continue
        check(kind == "word" and wi < len(groups[vi]), ("word", page, line, keys[vi]))
        piece = groups[vi][wi]
        check(layout.skeleton(piece.replace(" ", "")) == layout.skeleton(data), ("word differs", page, line, keys[vi]))
        prefix = ""
        if pending_rub:
            quarters.append([page, line, vi, quarter_starts.index(keys[vi]) + 1])
            prefix, gpos, pending_rub = glyphs[0] + " ", gpos + 1, False
        # One page-font glyph for the word and one for every mark Tanzil writes apart after it (a pause mark, the
        # saktah's small seen, the sajdah sign); a mark inside a word (the small seen of 2:245) is part of its glyph.
        take = len(piece.split())
        if len(row) == 1 or row[-1][0] != vi:
            row.append([vi, offset[vi], offset[vi], 0, ""])
        offset[vi] += len(piece)
        row[-1][2] = offset[vi]
        row[-1][4] += prefix + glyphs[gpos:gpos + take] + " "
        gpos += take
        wi += 1
    check(vi == 6236 and not pending_rub, "every ayah placed")
    check(all(offset[i] == len(v) for i, v in enumerate(verses)), "no letter skipped")
    check(all(r is not None for p in lines for r in p), "no empty line")
    check(sum(len(p) for p in lines) == 9046, "9046 lines")
    check(len(quarters) == 199, "199 printed quarter marks (none before an ayah 1)")
    # Rebuild every ayah from its slices on the lines: the page shows exactly the Tanzil text.
    rebuilt = [""] * 6236
    for p in lines:
        for r in p:
            if r[0] == "b":
                rebuilt[index_of[(r[1], 1)]] += "".join(groups[index_of[(r[1], 1)]][:4])
            elif r[0] == "t":
                for vi_, a, b, _, _ in r[1:]:
                    check(a == len(rebuilt[vi_]), ("slices in order", keys[vi_]))
                    rebuilt[vi_] += verses[vi_][a:b]
    check(rebuilt == verses, "the lines rebuild the Tanzil text exactly")
    # Pages whose page-font codes do not follow the layout word by word are drawn in Amiri Quran (checked 2026-12-19).
    check(sorted(mismatch) == [12, 254, 566, 589], ("pages without page-font codes", sorted(mismatch)))
    for page in mismatch:                       # those pages are drawn in Amiri Quran: no codes kept
        for r in lines[page - 1]:
            for run in r[1:] if r[0] == "t" else []:
                run[4] = ""
    for p in lines:
        for r in p:
            for run in r[1:] if r[0] == "t" else []:
                run[4] = run[4].strip()
    juz_of_verse, j = [], 0
    juz_index = [index_of[k] for k in juz_starts]
    for i in range(6236):
        while j + 1 < 30 and i >= juz_index[j + 1]:
            j += 1
        juz_of_verse.append(j + 1)
    return {
        "verses": verses,
        "keys": [list(k) for k in keys],
        "suras": [[s["name"], s["tname"], "K" if s["type"] == "Meccan" else "D", int(s["ayas"]), int(s["start"])] for s in suras],
        "pages": [index_of[k] for k in page_starts],
        "juz": juz_index,
        "juzOf": juz_of_verse,
        "lines": lines,
        "quarters": quarters,
        "fallback": sorted(mismatch),
        "basmala": "".join(groups[0][:4]).strip(),
        "basmalaGlyphs": codes[0][1][:4],
    }


# ---------------------------------------------------------------------------------------------------------------
# Colours, F19 data, texts
# ---------------------------------------------------------------------------------------------------------------

def luminance(hex_colour):
    c = [int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted([luminance(a), luminance(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def why_from_design3():
    """Design 3's own F19 data (`var WHY` in round-3.html): note, roles, ayahs and hadith of every direction."""
    with open(os.path.join(PROTO, "round-3.html"), encoding="utf-8") as f:
        page = f.read()
    a = page.index("var WHY = {") + len("var WHY = ")
    b = page.index("\n  };", a) + 4
    js = re.sub(r"([{,]\s*)([A-Za-z_][A-Za-z0-9_]*)\s*:", r'\1"\2":', page[a:b])
    return json.loads(js)


def texts():
    """Every interface text of the page, per language."""
    out = {lang: {} for lang in LANGS}
    for lang in LANGS:
        out[lang].update(flat(read_json(os.path.join(FRONTEND, "src", "i18n", lang + ".json"))))
    for folder, keys_wanted in (("round3", None), ("round2", {"disclaimer"}), ("design3", {"f19"})):
        keys = read_json(os.path.join(I18N, folder, "keys.json"))
        for k in keys:
            if keys_wanted is None or k["id"] in keys_wanted:
                out["ar"][k["id"]] = k["ar"]
                out["en"][k["id"]] = k["en"]
        for lang in LANGS[2:]:
            for key, value in read_json(os.path.join(I18N, folder, lang + ".json")).items():
                if not key.startswith("_") and (keys_wanted is None or key in keys_wanted):
                    out[lang][key] = value
    new = read_json(os.path.join(I18N, "round6", "texts.json"))
    # Scope the artwork-specific note to this edition, leaving the shared design texts intact.
    new.update(read_json(os.path.join(I18N, "round7", "texts.json")))
    # Only the edition number changes. Keep the numeral system of each translated banner.
    for lang, banner in new["d6_banner"].items():
        translated = banner.translate(str.maketrans("6٦۶৬", "7٧۷৭"))
        check(translated != banner, ("edition number", lang))
        new["d6_banner"][lang] = translated
    for key, per in new.items():
        if key.startswith("_"):
            continue
        check(sorted(per) == sorted(LANGS), ("new text in every language", key))
        for lang in LANGS:
            out[lang][key] = per[lang]
    return out


# ---------------------------------------------------------------------------------------------------------------
# Files: fonts, icons
# ---------------------------------------------------------------------------------------------------------------

def shared_fonts():
    """Check the shared OFL fonts and licences and build the font declarations read-only."""
    rules = []
    for pkg, (subsets, weights) in FONTS.items():
        src = os.path.join(FRONTEND, "node_modules", "@fontsource", pkg)
        licence = os.path.join(FONTS_OUT, pkg + "-LICENSE.txt")
        check(os.path.isfile(licence), ("licence", pkg))
        with open(licence, encoding="utf-8") as f:
            check("SIL OPEN FONT LICENSE" in f.read().upper(), ("OFL", pkg))
        for weight in weights:
            css_path = os.path.join(src, f"{weight}.css")
            css = open(css_path, encoding="utf-8").read() if os.path.isfile(css_path) else ""
            for subset in subsets:
                name = f"{pkg}-{subset}-{weight}-normal.woff2"
                target = os.path.join(FONTS_OUT, name)
                check(os.path.isfile(target), ("font", name))
                block = re.search(r"/\* " + re.escape(f"{pkg}-{subset}-{weight}-normal") + r" \*/\s*@font-face \{(.*?)\}",
                                  css, flags=re.S)
                check(block, ("unicode range", name))
                family = re.search(r"font-family: '([^']+)'", block.group(1)).group(1)
                urange = re.search(r"unicode-range: ([^;]+);", block.group(1)).group(1)
                rules.append(f"@font-face{{font-family:'{family}';font-weight:{weight};font-display:swap;"
                             f"src:url(../elements/design-6/fonts/{name}) format('woff2');unicode-range:{urange}}}")
    return "\n".join(rules)


# The six previously shared tiles use the same 24-unit grid and stroke as the catalogue.
HOME_PATHS = {
    "marked-day": "M4 6H20V20H4Z M8 3V7 M16 3V7 M4 10H20 M12 15m-1.6 0a1.6 1.6 0 1 0 3.2 0a1.6 1.6 0 1 0 -3.2 0",
    "progress": "M19 6A9 9 0 1 0 21 12 M8 12L11 15L20 5",
    "pencil": "M4 16L16 4Q18 2 20 4Q22 6 20 8L8 20L3 21Z M14 6L18 10 M13 20H21",
    "kite": "M12 2L20 8L12 17L4 8Z M12 17C11 21 17 18 16 22 M9 8L12 6L15 8",
    "coins": "M3 12a6 6 0 1 0 12 0a6 6 0 1 0 -12 0 M13 5a7 7 0 1 1 2 14 M7 12H11",
    "lexicon": "M7 3H19V21H7A2 2 0 0 1 5 19V5A2 2 0 0 1 7 3Z M5 19A2 2 0 0 1 7 17H19 M10 7H15 M10 11H13",
    "volumes": "M3 4H7V20H3Z M10 6H13V20H10Z M15 5L18.5 4L22 19L18.5 20Z",
}


def section_groups():
    """Every feature in the web's own groups, read from tajweed-frontend, in GROUP_ORDER: [group, [[feature, state]]]."""
    path = os.path.join(FRONTEND, "src", "app", "shared", "constants", "sections.ts")
    with open(path, encoding="utf-8") as f:
        source = f.read()
    found = {}
    for block in re.finditer(r"id: '([a-z]+)',\s*sections: \[(.*?)\n    \]", source, flags=re.S):
        found[block.group(1)] = [list(m) for m in re.findall(r"id: '(f\d+)', state: '(\w+)'", block.group(2))]
    check(sorted(found) == sorted(GROUP_ORDER), ("the same groups as the web", sorted(found)))
    ids = [f for items in found.values() for f, _ in items]
    check(sorted(ids, key=lambda f: int(f[1:])) == ["f%d" % n for n in range(1, 52)], "every feature F1 - F51 once")
    for items in found.values():
        for item in items:
            # The author, 2026-12-24: «Why this design?» is shown with design 7.
            item[1] = "ready" if item[1] in ("ready", "inside") or item[0] == "f19" else item[1]
            check(item[1] in ("ready", "waiting", "phones"), ("a known state", item))
        items.sort(key=lambda item: item[1] != "ready")
    return [[g, found[g]] for g in GROUP_ORDER]


def icons():
    out = {}
    folder = os.path.join(DESIGN, "elements", "design-3", "icons")
    for name in ICONS:
        if name in HOME_PATHS:
            out[name] = ("<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.6' "
                         f"stroke-linecap='round' stroke-linejoin='round'><path d='{HOME_PATHS[name]}'/></svg>")
            continue
        with open(os.path.join(folder, name + ".svg"), encoding="utf-8") as f:
            svg = f.read().strip()
        check(set(re.findall(r"#[0-9A-Fa-f]{6}", svg)) <= {"#3A3024"}, ("one icon colour", name))
        svg = svg.replace("#3A3024", "currentColor")
        svg = re.sub(r" width='24' height='24'", "", svg)
        out[name] = svg
    with open(os.path.join(DESIGN, "elements", "design-3", "logo.svg"), encoding="utf-8") as f:
        logo = f.read().strip()
    check(set(re.findall(r"#[0-9A-Fa-f]{6}", logo)) == {"#26211A", "#8C5A2B"}, "the logo's two colours")
    # The logo in the direction's own ink and dots, by day and by night.
    logo = re.sub(r"(stroke|fill)='#26211A'", r"style='\1:var(--t-ink)'", logo)
    out["logo"] = re.sub(r"(stroke|fill)='#8C5A2B'", r"style='\1:var(--t-dot)'", logo)
    return out


def no_cross(svg_texts):
    """No plus sign or four-armed star: no path that is a pair of crossing straight strokes (AGENTS.md §8.10)."""
    for name, svg in svg_texts.items():
        for d in re.findall(r"d=['\"]([^'\"]+)['\"]", svg):
            hv = re.fullmatch(r"\s*M\s*([\d.]+)\s+([\d.]+)\s*[Hh]\s*[\d.]+\s*M\s*([\d.]+)\s+([\d.]+)\s*[Vv]\s*[\d.]+\s*", d)
            check(not hv, ("cross shape", name))


# ---------------------------------------------------------------------------------------------------------------
# The page
# ---------------------------------------------------------------------------------------------------------------

def export_web(directions, text, artwork):
    """Publish only design data. Quran text, demo times and reader data stay out of the web manifest."""
    keys = {"directions.sinwan", "listen", "d6_surah", "d6_dirs_sub", "disclaimer", "f19", "book_b", "book_m",
            "d6_from_quran", "d6_from_sunnah", "d6_points", "d6_logo", "d6_logo_note", "d6_why_sub", "d6_open_tafsir"}
    records = {}
    for entry in directions:
        name = entry["id"]
        day = entry["ppoints"]
        night = day.copy()
        if name == "mountains":
            night.update(bg=day["text"], text=day["bg"])
        elif name == "suhuf":
            night.update(bg=[96, 43], ink=day["bg"])
        elif name == "sinwan":
            night.update(bg=[212, 26])
        elif name == "asr":
            night.update(dot=[313, 97], second=[91, 73])
        keys.add(entry["note"])
        keys.update("role_" + role for role in entry["roles"])
        keys.update(h["subject"] for h in entry["hadith"] if h["subject"])
        records[name] = {key: entry[key] for key in ("light", "dark", "roles", "note", "ayat", "hadith")}
        records[name].update(name="directions." + name, painting=name, points={"day": day, "night": night})
    data = {"directions": records, "tiles": TILES + [("sections.title", "d3-all")], "lives": LIVES,
            "icons": {key: artwork[key] for key in HOME_PATHS},
            "texts": {lang: {key: text[lang][key] for key in sorted(keys)} for lang in LANGS}}
    with open(os.path.join(DESIGN, "design-7.json"), "w", encoding="utf-8", newline="\n") as output:
        json.dump(data, output, ensure_ascii=False, indent=2)
        output.write("\n")


def main():
    tokens = read_json(os.path.join(DESIGN, "tokens-design-3.json"))["directions"]
    check(len(tokens) == 28, "28 directions")
    why = why_from_design3()
    check(sorted(why) == sorted(tokens), "a reason for every direction")
    # the directions design 6 adds (tokens-design-6.json), before Mountains, which stays last
    added = read_json(os.path.join(DESIGN, "tokens-design-6.json"))["directions"]
    merged = {}
    for d, v in tokens.items():
        if d == "mountains":
            for n, nv in added.items():
                merged[n] = {k: nv[k] for k in ("name", "minimum_contrast", "light", "dark")}
                why[n] = dict(nv["why"])
        merged[d] = v
    tokens = merged
    check(sorted(why) == sorted(tokens) and list(tokens)[-1] == "mountains", "every direction has its reason")
    check(set(PAINTINGS) == set(tokens), "every direction has a painting")
    web = os.path.join(DESIGN, "elements", "design-7", "paintings", "web")
    for d, places in PAINTINGS.items():
        for x, y in places.values():
            check(0 <= x <= 360 and 0 <= y <= 120, ("point outside painting", d))
        for theme in ("day", "night"):
            for width in (384, 768, 1536):
                name = f"{d}-{theme}-{width}.webp"
                with open(os.path.join(web, name), "rb") as image:
                    check(image.read(12)[8:] == b"WEBP", ("invalid WebP", name))
        check(sorted(places) == sorted(why[d]["roles"]), ("a painting point for every role", d))
    for d, w in why.items():
        check(sorted(w["roles"]) == sorted(POINTS[d]), ("a point for every role", d))
        for x, y in POINTS[d].values():
            check(0 <= x <= 360 and 0 <= y <= 120, ("point inside the drawing", d))
        for mode in ("light", "dark"):
            t = tokens[d][mode]
            need = tokens[d]["minimum_contrast"]
            # Every text / background pair this page uses — design 3's own and the ones design 6 adds
            # (the dock's current link, the outlined button, the reference links, the banner, the margin label).
            for fg, bg in (("text", "bg"), ("text", "surface"), ("muted", "surface"), ("onprimary", "primary"),
                           ("oncard", "card"), ("ink", "page"), ("primary", "secondsoft"), ("primary", "surface"),
                           ("primary", "surface2"), ("ink", "secondsoft"), ("text", "dotsoft"), ("text", "secondsoft"),
                           ("muted", "bg"), ("muted", "surface2"), ("muted", "page"), ("dot", "page"),
                           # design 6 on design 5's layout: the current link, the titles, the eyebrow on the page itself
                           ("primary", "bg"), ("ink", "bg"), ("dot", "bg")):
                check(contrast(t[fg], t[bg]) >= need, (d, mode, fg, bg, round(contrast(t[fg], t[bg]), 2)))
    text = texts()
    keys3 = {k["en"]: k["id"] for k in read_json(os.path.join(I18N, "round3", "keys.json"))}
    dirs = []
    for d in tokens:
        w = why[d]
        note = w["note"] if isinstance(w["note"], str) else keys3.get(w["note"]["en"], "d6_note_mountains" if d == "mountains" else None)
        if d == "taybah":
            note = "d7_note_taybah"
        check(note, ("note text", d))
        hadith = []
        for h in w["hadith"]:
            m = re.fullmatch(r"Sahih (al-Bukhari|Muslim) (\d+)", h["en"])
            check(m, ("hadith reference", h["en"]))
            hadith.append({"book": "b" if m.group(1) == "al-Bukhari" else "m", "n": int(m.group(2)),
                           "subject": keys3.get(h.get("s", {}).get("en", ""))})
        dirs.append({"id": d, "light": tokens[d]["light"], "dark": tokens[d]["dark"], "roles": w["roles"],
                     "points": {r: list(POINTS[d][r]) for r in w["roles"]}, "ayat": w["ayat"], "hadith": hadith,
                     "ppoints": {r: list(PAINTINGS[d][r]) for r in w["roles"]},
                     "note": note})
    # The two book names, per language, from design 3's translated references («صحيح البخاري ٤٩٨٦», «صحيح مسلم ١٣٨٥»).
    for lang in LANGS:
        for key, book in (("r4_b4986", "book_b"), ("r4_m1385", "book_m")):
            pattern = re.sub(r"[0-9٠-٩۰-۹০-৯०-९]+", "{{n}}", text[lang][key])
            check(pattern.count("{{n}}") == 1, (lang, key))
            text[lang][book] = pattern
    ic = icons()
    no_cross(ic)
    export_web(dirs, text, ic)
    if "--data-only" in sys.argv:
        return
    q = quran()
    fonts_css = shared_fonts()

    groups = section_groups()
    used = {k for k in re.findall(r"""T\(['"]([A-Za-z0-9_.]+)['"]""", JS) if k[-1] not in "._"} | {t for t, _ in TILES + LIVES} | \
        {"sections.group." + g for g in GROUP_ORDER} | {"feature." + f for _, fs in groups for f, _ in fs} | \
        {"prayer." + p for p, _ in EXAMPLE_TIMES} | EXTRA_KEYS | {"directions." + d for d in tokens} | \
        {"role_" + r for d in dirs for r in d["roles"]} | {d["note"] for d in dirs} | \
        {h["subject"] for d in dirs for h in d["hadith"] if h["subject"]} | {"player." + s for r in RECITERS for s in r[2]}
    for lang in LANGS:
        missing = sorted(k for k in used if not text[lang].get(k))
        check(not missing, (lang, "missing texts", missing))
    slim = {lang: {k: text[lang][k] for k in sorted(used | {"book_b", "book_m"})} for lang in LANGS}

    # each direction's SVG drawing: design 3's, or for a direction design 6 adds, watercolour.py's
    svgdir = {}
    for d in tokens:
        for folder in ("design-3", "design-6"):
            if all(os.path.isfile(os.path.join(DESIGN, "elements", folder, "landscapes", "%s-%s.svg" % (d, m)))
                   for m in ("day", "night")):
                svgdir[d] = folder
                break
        check(d in svgdir, ("a drawing for every direction", d))
    data = {"q": q, "dirs": dirs, "svgdir": svgdir, "texts": slim, "langs": [[l, NATIVE[l], l in RTL] for l in LANGS],
            "tiles": TILES, "lives": LIVES,
            "groups": groups, "icons": ic, "reciters": RECITERS, "times": EXAMPLE_TIMES}
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = HTML.replace("/*FONTS*/", fonts_css).replace("/*CSS*/", CSS).replace("/*JS*/", JS) \
        .replace("/*DATA*/", blob)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    print("Wrote", os.path.relpath(OUT, PROTO), f"({len(page.encode('utf-8')) // 1024} KB);",
          len(q["fallback"]), "pages drawn in Amiri Quran (page codes differ):", q["fallback"])


HTML = r"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>تجويد — التصميم ٧</title>
<!-- Written by tools/build_round7.py — do not edit by hand. Design 7 · all directions. -->
<style>
/*FONTS*/
/*CSS*/
</style>
</head>
<body data-direction="suhuf" data-night="false">
<p class="banner" id="banner"></p>
<header class="top"><div class="topin">
  <a class="brand" href="#home" id="brand"></a>
  <nav class="links" id="links"></nav>
  <div class="tools">
    <span class="clock" id="clock"></span>
    <a class="ib" href="#search" id="b-search"></a>
    <button class="ib" id="b-night" type="button"></button>
    <a class="ib" href="#settings" id="b-settings"></a>
  </div>
</div></header>
<main id="view"></main>
<nav class="dock" id="dock"></nav>
<script>
var DATA = /*DATA*/;
/*JS*/
</script>
</body>
</html>
"""

CSS = r"""
:root { --qcf-base: url(../../../../tajweed-frontend/public/qf-fonts/); }
* { box-sizing: border-box; }
html, body { margin: 0; }
body { background: var(--t-bg); color: var(--t-text); font: 15px/1.6 var(--ui); min-height: 100vh;
  --ui: 'IBM Plex Sans Arabic', 'Inter', system-ui, sans-serif; }
body[data-script="latin"] { --ui: 'Inter', 'IBM Plex Sans Arabic', system-ui, sans-serif; }
body[data-lang="ur"] { --ui: 'Noto Nastaliq Urdu', 'IBM Plex Sans Arabic', serif; line-height: 2; }
body[data-lang="fa"] { --ui: 'Vazirmatn', 'IBM Plex Sans Arabic', sans-serif; }
body[data-lang="ps"] { --ui: 'Noto Naskh Arabic', 'IBM Plex Sans Arabic', serif; }
body[data-lang="hi"] { --ui: 'Noto Sans Devanagari', 'Inter', sans-serif; }
body[data-lang="bn"] { --ui: 'Noto Sans Bengali', 'Inter', sans-serif; }
body[data-lang="ja"] { --ui: 'Inter', 'Hiragino Sans', 'Yu Gothic UI', 'Noto Sans JP', sans-serif; }
body[data-lang="zh"] { --ui: 'Inter', 'PingFang SC', 'Microsoft YaHei UI', 'Noto Sans SC', sans-serif; }
body[data-lang="ko"] { --ui: 'Inter', 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', sans-serif; }
a { color: inherit; text-decoration: none; }
button { font: inherit; color: inherit; }
.ar { font-family: 'Amiri', serif; }
.quran { font-family: 'Amiri Quran', 'Amiri', serif; line-height: 2.1; }
.muted { color: var(--t-muted); }
.banner { margin: 0; padding: 4px 12px; background: var(--t-dotsoft); color: var(--t-text); font-size: 12px; text-align: center; }

/* ---- design 6 on design 5's layout (the author, 2026-12-20: «خلي التصميم كله زي تصميم 5 … الصورة واخده معظم
   الشاشة»): a light page, a short header with a dot under the current link, a big painting, large Amiri titles, thin
   lines instead of cards. The colours stay each direction's own (design 3's tokens and design 6's). ---- */
.top { position: sticky; top: 0; z-index: 5; background: var(--t-bg); border-bottom: 1px solid var(--t-border); }
.topin { display: flex; align-items: center; gap: 22px; width: min(1216px, 92%); min-height: 84px; margin: 0 auto; }
.brand { display: flex; flex-direction: column; align-items: center; padding: 6px 0; color: var(--t-primary);
  font: 700 2rem/1 'Amiri', serif; }
.brand svg { width: 34px; height: 34px; margin-bottom: 2px; }
.links { display: flex; gap: 2px; }
.links a { display: inline-flex; align-items: center; gap: 8px; min-height: 44px; padding: 0 13px; border-radius: 24px; color: var(--t-text); }
.links a:hover, .ib:hover, .caption a:hover { background: color-mix(in srgb, var(--t-primary) 9%, transparent); }
.links a.on { color: var(--t-primary); font-weight: 700; }
.links a.on::before { content: ''; width: 7px; height: 7px; border-radius: 50%; background: var(--t-dot); }
.tools { display: flex; align-items: center; gap: 5px; margin-inline-start: auto; }
.clock { display: flex; gap: 12px; margin-inline-end: 15px; padding-inline-end: 22px; border-inline-end: 1px solid var(--t-border);
  color: var(--t-text); font-size: .97rem; white-space: nowrap; }
.clock b { font-variant-numeric: tabular-nums; }
.ib { display: grid; place-items: center; width: 44px; height: 44px; border: 0; border-radius: 50%; background: none;
  color: var(--t-primary); cursor: pointer; }
.ib svg { width: 21px; height: 21px; }
.dock { display: none; }
@media (max-width: 1100px) { .links a { padding: 0 7px; } .clock { flex-direction: column; gap: 2px; margin: 0; padding-inline: 9px; } }
@media (max-width: 960px) {
  .links { display: none; }
  .topin { min-height: 71px; gap: 6px; }
  .dock { position: fixed; inset-inline: 0; bottom: 0; z-index: 6; display: grid; grid-template-columns: repeat(4, 1fr);
    padding: 4px 4px calc(4px + env(safe-area-inset-bottom)); background: var(--t-bg); border-top: 1px solid var(--t-border); }
  .dock a { display: grid; justify-items: center; gap: 4px; padding: 6px 0; border-radius: 10px; font-size: .76rem; color: var(--t-text); }
  .dock a svg { width: 21px; height: 21px; }
  .dock a.on { color: var(--t-primary); font-weight: 700; }
  main { padding-bottom: 96px !important; }
}
@media (max-width: 720px) { .brand { font-size: 1.6rem; } .brand svg { width: 28px; height: 28px; } .clock { font-size: .77rem; gap: 0; }
  .tools { gap: 0; min-width: 0; }
  .ib { flex: none; }
  .clock { min-width: 0; }
  .clock span { white-space: normal; overflow-wrap: anywhere; } }

main { width: min(1240px, 92%); margin: 0 auto; padding: 34px 0 65px; }
main.wide { width: min(1440px, 96%); }
h1 { margin: 0 0 6px; font: 700 clamp(2.1rem, 4vw, 3.2rem)/1.35 'Amiri', serif; color: var(--t-ink); text-wrap: balance; }
h2 { margin: 0 0 12px; font: 700 1.48rem/1.4 'Amiri', serif; color: var(--t-ink); }
.sub { margin: 0 0 24px; color: var(--t-muted); font-size: .97rem; }
.card { background: var(--t-surface); border: 1px solid var(--t-border); border-radius: 22px; padding: clamp(16px, 2.6vw, 30px); }
.btn { display: inline-flex; align-items: center; justify-content: center; gap: 12px; min-height: 46px; padding: 0 24px;
  border: 1px solid var(--t-primary); border-radius: 30px; background: var(--t-primary); color: var(--t-onprimary); font-weight: 700; cursor: pointer; }
.btn:hover { filter: brightness(1.12); }
.btn.ghost { background: none; border-color: transparent; color: var(--t-primary); }
.btn svg { width: 20px; height: 20px; }
.chip { display: inline-flex; align-items: center; gap: 6px; min-height: 40px; padding: 0 16px; border: 1px solid var(--t-border);
  border-radius: 24px; background: none; color: var(--t-text); cursor: pointer; font-size: .92rem; white-space: nowrap; }
.chip svg { width: 18px; height: 18px; }
.chip.on { border-color: var(--t-primary); background: var(--t-primary); color: var(--t-onprimary); font-weight: 700; }

/* Reserve the panel before decoding. */
.art { position: relative; width: 100%; aspect-ratio: 3 / 1; overflow: hidden;
  -webkit-mask-image: linear-gradient(90deg, transparent, #000 10%, #000 90%, transparent), linear-gradient(transparent, #000 12%, #000 86%, transparent);
  -webkit-mask-composite: source-in; mask-image: linear-gradient(90deg, transparent, #000 10%, #000 90%, transparent),
  linear-gradient(transparent, #000 12%, #000 86%, transparent); mask-composite: intersect; }
.art img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: center bottom; }
.art.flat { -webkit-mask-image: none; mask-image: none; border-radius: 12px; }

/* ---- home: the painting takes most of the screen; continue reading beside it; the next prayer and the
   time left until it, beside the illustrative sun path ---- */
/* The opening has the same air from the header above and the prayer rule below, even on tall screens. */
main:has(> .landing) { padding-top: 0; }
.landing { max-width: 1140px; margin-inline: auto; }
.opening { margin: 0; padding-block: clamp(36px, 7svh, 90px); }
.opening, .utilities { display: grid; grid-template-columns: 39% 61%; align-items: center; text-align: center; }
.details { padding-block: 10px; }
.hint { display: inline-flex; align-items: center; gap: 14px; color: var(--t-muted); font-size: 1.13rem; }
.hint::before, .hint::after { content: ''; width: 26px; height: 1px; background: var(--t-dot); opacity: .6; }
.details h1 { margin: 14px 0 0; font-size: clamp(3rem, 5.2vw, 5rem); font-weight: 400; line-height: 1.3; }
.details p { margin: 0; color: var(--t-muted); font-size: 1.2rem; }
.nw { white-space: nowrap; }
.details .acts { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin-top: 30px; }
.details .btn { min-height: 52px; padding: 0 32px; gap: 20px; }
.caption { display: flex; align-items: center; justify-content: center; gap: 6px; margin-top: 12px; color: var(--t-muted); font-size: .92rem; }
.caption a { display: inline-flex; align-items: center; gap: 8px; min-height: 40px; padding: 0 10px; border-radius: 20px; }
.caption i { width: 11px; height: 11px; border-radius: 50%; background: var(--t-primary); }
.caption .sep { width: 1px; height: 15px; background: var(--t-border); }
.caption svg { width: 16px; height: 16px; transform: rotate(90deg); }
/* Keep the path below the painting. Its six columns run in the language's reading direction. */
.utilities { border-top: 1px solid var(--t-border); padding-top: clamp(18px, 4vh, 52px);
  grid-template-areas: "next path"; }
.sunpath { grid-area: path; min-width: 0; padding-inline: 3%; }
.sunpath > svg { display: block; width: 100%; height: clamp(60px, 7vw, 88px); }
[dir="rtl"] .sunpath > svg { transform: scaleX(-1); }
.sunpath .orbit { stroke: var(--t-dot); stroke-width: 1.6; stroke-dasharray: 2 5; stroke-linecap: round; }
.sunpath .horizon { stroke: var(--t-rule); stroke-width: 1; }
.sunpath path { vector-effect: non-scaling-stroke; fill: none; }
.stops { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); padding: 0; margin: 4px 0 0;
  list-style: none; color: var(--t-muted); font-size: .9rem; }
.stops li { display: flex; flex-direction: column; justify-content: space-between; gap: 3px; padding: 0 2px;
  overflow-wrap: anywhere; hyphens: auto; }
/* A compound boundary also works when the browser has no German dictionary. */
.stops:lang(de) span { -webkit-hyphens: auto; hyphens: auto; }
.stops time { display: block; overflow-wrap: normal; font-variant-numeric: tabular-nums; color: var(--t-ink); }
.stops [aria-current], .stops [aria-current] time { color: var(--t-primary); font-weight: 700; }
.stops [aria-current] time { text-decoration: underline; text-underline-offset: 4px; }
.prayer { grid-area: next; display: flex; align-items: center; justify-content: center; gap: 26px; color: var(--t-muted); }
.prayer strong { display: block; margin-top: 5px; color: var(--t-ink); font: 700 1.8rem/1.3 'Amiri', serif; }
.prayer .left { display: block; margin-top: 4px; font-size: 1rem; }
.prayer bdi { display: inline-block; margin: 0 9px; font: 400 1.45rem/1 var(--ui); }
.prayer svg { width: 22px; height: 22px; color: var(--t-muted); }
.test { margin-inline-start: 6px; padding: 1px 6px; border: 1px solid currentColor; border-radius: 5px; font-size: .76rem; vertical-align: middle; }
.note { margin: 10px 0 0; color: var(--t-muted); font-size: .85rem; }
@media (max-width: 960px) { .stops { font-size: .8rem; } .sunpath { padding-inline: 0; } }
@media (max-width: 960px) { .opening, .utilities { grid-template-columns: 43% 57%; } .details h1 { font-size: 2.8rem; } }
@media (max-width: 720px) {
  .landing { max-width: 490px; }
  .opening { padding-block: 16px; }
  .opening, .utilities { grid-template-columns: 100%; }
  .opening .painting { order: -1; }
  .details { padding: 2px 0; }
  .details h1 { font-size: 2.75rem; margin-top: 3px; }
  .details .acts { margin-top: 11px; }
  .details .btn { min-height: 46px; padding: 0 22px; }
  .caption { margin: 3px 0 8px; font-size: .84rem; }
  .utilities { padding-top: 3px; grid-template-areas: "next" "path"; }
  .sunpath { padding: 0 0 13px; }
  .stops { font-size: .77rem; }
  /* Align the period on its own line for every stop, even with a two-digit hour. */
  .stops time .period { display: block; }
  .prayer { justify-content: space-between; padding: 8px 2px; text-align: start; }
  .prayer strong { font-size: 1.34rem; margin-top: 0; }
}

/* ---- the home's sections: icons side by side ---- */
/* Use a quiet directory beneath the prayer band. Only screens present in the prototype are links. */
.directory { --space: clamp(24px, 3.8svh, 48px); border-top: 1px solid var(--t-border);
  margin-top: var(--space); padding-top: calc(var(--space) * .6); }
.directory h2 { text-align: start; margin: 24px 0 12px; font-size: 1.58rem; }
.directory ul { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 8px;
  list-style: none; margin: 0; padding: 0; }
.directory .biographies { grid-template-columns: repeat(4, minmax(0, 1fr)); }
.destination { display: flex; flex-direction: column; align-items: center; gap: 9px; padding: 17px 5px;
  text-align: center; font-size: .98rem; line-height: 1.55; overflow-wrap: anywhere; text-wrap: balance; }
.destination svg { width: 27px; height: 27px; color: var(--t-primary); }
a.destination { border-radius: 16px; color: var(--t-primary); font-weight: 700; }
a.destination:hover, a.destination:focus-visible { background: color-mix(in srgb, var(--t-primary) 8%, transparent); }
@media (max-width: 960px) { .directory ul { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
@media (max-width: 720px) {
  .directory { --space: 20px; }
  .directory ul { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 4px; }
  .directory .biographies { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .directory h2 { margin: 20px 0 6px; }
  .destination { font-size: .9rem; padding: 13px 2px; gap: 6px; }
  .destination svg { width: 24px; height: 24px; }
}

/* ---- all sections: a heading over a thin line, then quiet rows; no boxes. The header already names the page ---- */
.sections { max-width: 1140px; margin-inline: auto; }
.sections h1 { position: absolute; width: 1px; height: 1px; margin: 0; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.groups { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(28px, 4.5svh, 52px) clamp(28px, 5vw, 72px); }
.group h2 { overflow-wrap: anywhere; hyphens: auto; margin: 0 0 8px; padding-bottom: 8px; border-bottom: 1px solid var(--t-border);
  font-size: 1.5rem; text-align: start; }
.group ul { list-style: none; margin: 0; padding: 0; }
.entry { display: flex; align-items: center; min-height: 46px; padding: 7px 10px; margin-inline: -10px; border-radius: 14px;
  color: var(--t-ink); font-size: 1.02rem; line-height: 1.5; }
.entry > span { min-width: 0; overflow-wrap: anywhere; }
.entry small { display: block; font-size: .82rem; font-weight: 400; }
.entry.off { color: var(--t-muted); }
a.entry:hover, a.entry:focus-visible { background: color-mix(in srgb, var(--t-primary) 8%, transparent); }
@media (max-width: 960px) { .groups { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 720px) {
  .groups { gap: 26px 20px; }
  .group h2 { font-size: 1.22rem; margin-bottom: 4px; padding-bottom: 5px; }
  .entry { padding: 6px; margin-inline: -6px; font-size: .94rem; min-height: 44px; }
}

/* ---- index ---- */
.list { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 10px; }
.row { display: flex; align-items: center; gap: 13px; padding: 14px 16px; border: 1px solid var(--t-border); border-radius: 14px; background: var(--t-surface); }
.num { display: grid; place-items: center; width: 2.4rem; height: 2.4rem; flex: none; border: 1px solid var(--t-border); border-radius: 50%;
  color: var(--t-dot); font-weight: 700; font-size: .9rem; }
.row .nm { font-family: 'Amiri', serif; font-size: 20px; color: var(--t-ink); line-height: 1.2; }
.row .meta { font-size: .8rem; color: var(--t-muted); }
.row .pg { margin-inline-start: auto; font-size: .8rem; color: var(--t-muted); }

/* ---- the reader: design 3's printed page (tajweed-frontend mushaf.scss) ---- */
.rtools { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-bottom: 14px; }
.rtools .pgno { padding: 0 6px; font-weight: 700; color: var(--t-ink); }
.rtools .sp { margin-inline-start: auto; display: flex; gap: 6px; align-items: center; }
.reader { display: grid; grid-template-columns: 14rem 1fr; gap: 20px; }
.juzlist { align-self: start; position: sticky; top: 80px; max-height: calc(100vh - 100px); overflow: auto; padding: 14px; }
.juzlist h2 { font-family: 'Amiri', serif; font-size: 20px; }
.juzlist a { display: flex; justify-content: space-between; gap: 6px; padding: 6px 8px; border-radius: 10px; font-size: 14px; }
.juzlist a.on { background: var(--t-secondsoft); font-weight: 700; color: var(--t-ink); }
.juzlist small { color: var(--t-muted); }
@media (max-width: 1023.98px) { .reader { grid-template-columns: 1fr; } .juzlist { display: none; } .mpage.other { display: none; } }
.spread { display: flex; gap: 14px; direction: rtl; }
.mpage { flex: 1; min-width: 0; display: flex; flex-direction: column; aspect-ratio: 0.68; container-type: inline-size;
  padding: 1.4cqw 1.6cqw 1.2cqw; border-radius: 3px; background: var(--t-page); color: var(--t-ink); box-shadow: 0 1px 6px rgb(0 0 0 / .08); }
.mhead { display: flex; justify-content: space-between; padding: 0 3cqw .8cqw; }
.mhead .tab { padding: .3cqw 1.6cqw; border: 1px solid var(--t-dot); border-radius: 1.2cqw 1.2cqw .3cqw .3cqw; font-family: 'Amiri', serif;
  font-size: 2.2cqw; font-weight: 700; line-height: 1.5; }
.mframe { flex: 1; min-height: 0; display: flex; padding: 1.5cqw; border: .35cqw solid var(--t-dot); border-radius: .6cqw;
  background: radial-gradient(circle, var(--t-dot) 0 .28cqw, transparent .32cqw) 0 0 / 1.5cqw 1.5cqw,
    radial-gradient(circle, transparent 0 .45cqw, var(--t-dot) .48cqw .56cqw, transparent .6cqw) .75cqw .75cqw / 1.5cqw 1.5cqw, var(--t-dotsoft); }
.minner { flex: 1; min-width: 0; display: flex; flex-direction: column; padding: 1.4cqw 2.4cqw; border: 1px solid var(--t-dot); border-radius: .3cqw;
  background: var(--t-page); box-shadow: inset 0 0 0 .4cqw var(--t-page), inset 0 0 0 .55cqw var(--t-rule); }
.mlines { flex: 1; display: grid; grid-template-rows: repeat(15, 1fr); font-family: 'Amiri Quran', serif; font-size: 5.2cqw; line-height: 1; }
.mlines.qcf { font-size: 5.6cqw; }
.mpage.opening .mframe { padding: 4cqw; background: radial-gradient(circle, var(--t-dot) 0 .4cqw, transparent .45cqw) 0 0 / 2.4cqw 2.4cqw,
    radial-gradient(circle, transparent 0 .9cqw, var(--t-dot) .95cqw 1.1cqw, transparent 1.15cqw) 1.2cqw 1.2cqw / 2.4cqw 2.4cqw, var(--t-dotsoft); }
.mpage.opening .minner { gap: 2cqw; padding: 2.4cqw; }
.cartouche { flex: 1; display: flex; align-items: center; justify-content: center; padding: 7% 14%; border: .5cqw double var(--t-dot);
  border-radius: 50% / 26%; background: radial-gradient(ellipse at center, var(--t-page) 62%, var(--t-dotsoft) 100%); }
.mpage.opening .mlines { width: 100%; height: 100%; grid-template-rows: repeat(var(--rows), 1fr); align-content: center; font-size: 4.7cqw; }
.mpage.opening .mlines.qcf { font-size: 7cqw; }
.mpage.opening .ml.text .fit { text-align: center; text-align-last: center; }
.opening-foot { display: flex; justify-content: center; }
.opening-foot span { padding: .8cqw 4cqw; border: .35cqw solid var(--t-dot); border-radius: 999px; background: var(--t-dotsoft);
  font-family: 'Amiri', serif; font-size: 3cqw; font-weight: 700; }
.ml { position: relative; display: flex; align-items: center; justify-content: center; min-width: 0; white-space: nowrap; }
.ml.text .fit { display: block; width: 100%; text-align: justify; text-align-last: justify; }
.w { display: inline-block; }
.ayah { border-radius: 4px; cursor: pointer; }
.ayah.lit { background: color-mix(in srgb, var(--t-dot) 16%, transparent); }
.ayah.mark { background: color-mix(in srgb, var(--t-dot) 26%, transparent); }
.qg { font-feature-settings: normal; word-spacing: .05em; }
.basmala { font-size: .95em; }
.basmala.qg { font-size: 1.3em; }
.ayah-end { display: inline-grid; place-items: center; min-width: 1.55em; height: 1.55em; margin-inline: .08em; border: 1.5px solid var(--t-dot);
  border-radius: 999px; outline: 1.5px dotted var(--t-dot); outline-offset: 1px; font-family: 'IBM Plex Sans Arabic', sans-serif;
  font-size: .56em; vertical-align: middle; }
.rub { color: var(--t-dot); }
.qtag { position: absolute; top: 50%; display: grid; width: 4.6cqw; padding: .4cqw 0; transform: translateY(-50%); border: 1px solid var(--t-dot);
  border-radius: .8cqw; background: var(--t-page); color: var(--t-dot); font-family: 'IBM Plex Sans Arabic', sans-serif; font-size: 1.15cqw;
  line-height: 1.25; text-align: center; white-space: normal; left: -7.4cqw; }
.qtag b { font-size: 1.5cqw; }
.mpage.odd .qtag { left: auto; right: -7.4cqw; }
.band { display: flex; align-items: center; gap: 1cqw; width: 100%; height: 86%; padding: 0 .8cqw; border: .3cqw solid var(--t-dot);
  border-radius: 1.2cqw; background: radial-gradient(circle, var(--t-dot) 0 .18cqw, transparent .22cqw) 0 0 / 1.1cqw 1.1cqw, var(--t-dotsoft);
  box-shadow: inset 0 0 0 .35cqw var(--t-dotsoft), inset 0 0 0 .5cqw var(--t-dot); }
.band .name { flex: 1; align-self: stretch; display: grid; place-items: center; margin: .7cqw 0; border: 1px solid var(--t-dot); border-radius: 999px;
  background: var(--t-page); color: var(--t-ink); font-family: 'Amiri', serif; font-size: 3.3cqw; font-weight: 700; line-height: 1; }
.band .name.qname { flex: 0 1 50%; margin: .8cqw auto; padding-inline: 3cqw; font-family: 'qcf-names', 'Amiri', serif; font-size: 6.2cqw; font-weight: 400; }
.band .name.qname .qpair { white-space: nowrap; transform: translateY(-.5cqw); }
.band .name.qname .qpair > span { display: inline-block; }
.band .medal { display: grid; place-items: center; align-content: center; width: 5.4cqw; aspect-ratio: 1; border: .25cqw solid var(--t-dot);
  border-radius: 50%; background: var(--t-page); color: var(--t-ink); font-family: 'IBM Plex Sans Arabic', sans-serif; font-size: 1.6cqw;
  font-weight: 700; line-height: 1.05; }
.band .medal small { font-size: 1.05cqw; font-weight: 500; color: var(--t-muted); }
.band.big { height: 9cqw; flex: none; }
.band.big .name { font-size: 4.6cqw; }
.band.big .name.qname { font-size: 7.6cqw; }
.band.big .medal { width: 7cqw; font-size: 2cqw; }
.mfoot { display: flex; justify-content: center; padding-top: 1cqw; }
.mfoot span { position: relative; display: grid; place-items: center; min-width: 10cqw; height: 4.2cqw; padding: 0 2cqw; border: .3cqw double var(--t-dot);
  border-radius: 999px; background: var(--t-dotsoft); font-family: 'IBM Plex Sans Arabic', sans-serif; font-size: 2cqw; font-weight: 700; }
.mfoot span::before, .mfoot span::after { content: ''; position: absolute; top: 50%; width: 1cqw; height: 1cqw; border-radius: 50%;
  background: var(--t-dot); transform: translateY(-50%); }
.mfoot span::before { right: -1.6cqw; } .mfoot span::after { left: -1.6cqw; }
.credit { margin-top: 10px; font-size: 12px; color: var(--t-muted); }

/* ---- recitation ---- */
.reciters { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 10px; }
.player { display: flex; align-items: center; gap: 16px; margin-top: 22px; }
.player .play { display: grid; place-items: center; width: 64px; height: 64px; flex: none; border: 0; border-radius: 50%; background: var(--t-primary); color: var(--t-onprimary); }
.player .play svg { width: 28px; height: 28px; }
.bar { height: 6px; margin: 8px 0; border-radius: 3px; background: var(--t-surface2); overflow: hidden; }
.bar i { display: block; width: 32%; height: 100%; background: var(--t-dot); }

/* ---- F19: why this design — as design 5: the direction's name and the colour beside the painting, its points on it ---- */
.whytop { display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 10px 20px; }
.whyhead { display: flex; gap: 6px; margin: 10px 0 24px; padding-bottom: 6px; overflow-x: auto; scrollbar-width: thin; }
.whyhead .chip { flex: none; }
.whysplit { display: grid; grid-template-columns: 1fr 1.75fr; gap: 4%; align-items: center; }
.whyinfo .eyebrow { color: var(--t-dot); font-weight: 700; }
.whyinfo h2 { margin: 4px 0 12px; font-size: clamp(1.75rem, 3vw, 2.45rem); }
.swrow { display: flex; align-items: center; gap: 12px; margin-bottom: 12px; }
.swatch { width: 35px; height: 35px; flex: none; border: 1px solid var(--t-border); border-radius: 50%; }
.swrow code { color: var(--t-muted); direction: ltr; }
.figure { position: relative; }
.figure > svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.pt { cursor: pointer; }
.pt circle.halo { fill: var(--t-surface); opacity: .95; }
.pt.on circle.halo { fill: var(--t-ink); }
.roles { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin-top: 14px; }
.roles .chip i { width: 14px; height: 14px; border-radius: 50%; border: 1px solid var(--t-border); }
.disc { margin-top: 14px; padding: 4px 12px; border-inline-start: 3px solid var(--t-dot); color: var(--t-muted); font-size: .88rem; }
.whybody { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 34px; }
.ayahq { padding: 16px 0; border-top: 1px solid var(--t-border); }
.ayahq .quran { color: var(--t-ink); font-size: 1.6rem; line-height: 2.3; text-align: center; }
.ayahq .ref { display: flex; justify-content: space-between; gap: 8px; color: var(--t-muted); font-size: .85rem; }
.ayahq .ref a { color: var(--t-primary); font-weight: 700; }
.logo-row { display: flex; align-items: center; gap: 18px; }
.logo-row svg { width: 96px; height: 96px; flex: none; }
@media (max-width: 960px) { .whysplit, .whybody { grid-template-columns: 1fr; } .figure { order: -1; } }

/* ---- search, settings ---- */
.search { width: 100%; min-height: 52px; padding: 0 20px; border: 1px solid var(--t-border); border-radius: 30px; background: var(--t-surface); color: var(--t-text); font: inherit; }
.langs { display: flex; flex-wrap: wrap; gap: 8px; }
.dirs { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 14px; }
.dirpick { display: grid; gap: 8px; padding: 5px 5px 12px; border: 2px solid var(--t-border); border-radius: 16px; background: var(--t-surface);
  color: var(--t-text); cursor: pointer; text-align: center; font: inherit; font-size: .9rem; }
.dirpick.on { border-color: var(--t-primary); font-weight: 700; }
.sw { display: flex; justify-content: center; gap: 4px; }
.sw i { width: 14px; height: 14px; border-radius: 50%; border: 1px solid var(--t-border); }
.fontnote { margin: 0 0 10px; padding: 8px 12px; border-radius: 12px; background: var(--t-dotsoft); font-size: 13px; }
"""

JS = r"""
(function () {
  "use strict";
  var Q = DATA.q, body = document.body, view = document.getElementById("view");
  var state = { lang: "ar", dir: "suhuf", night: false, page: 42, why: "suhuf", point: null };
  try { Object.assign(state, JSON.parse(localStorage.getItem("tajweed-d7") || "{}")); } catch (e) { /* first visit */ }
  var DIRS = {}; DATA.dirs.forEach(function (d) { DIRS[d.id] = d; });
  var QCF = { ok: {}, failed: false, names: false };
  var ROLES = ["bg", "surface", "surface2", "border", "rule", "text", "muted", "ink", "page", "primary", "onprimary", "dot",
               "dotsoft", "second", "secondsoft", "card", "oncard"];

  function save() { localStorage.setItem("tajweed-d7", JSON.stringify({ lang: state.lang, dir: state.dir, night: state.night, page: state.page })); }
  function T(key, vars) {
    var s = DATA.texts[state.lang][key];
    if (s === undefined) s = key;
    if (vars) Object.keys(vars).forEach(function (k) { s = s.split("{{" + k + "}}").join(vars[k]); });
    return s;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function locale() { return state.lang === "ar" ? "ar-EG" : state.lang; }
  function num(n) { return new Intl.NumberFormat(locale(), { useGrouping: false }).format(n); }
  function mus(n) { return new Intl.NumberFormat("ar-EG", { useGrouping: false }).format(n); }
  function icon(name) { return DATA.icons[name] || ""; }
  function rtl() { return ["ar", "ur", "fa", "ps"].indexOf(state.lang) >= 0; }
  function arabicScript() { return rtl(); }
  function landscape(id) { return "../elements/" + DATA.svgdir[id] + "/landscapes/" + id + "-" + (state.night ? "night" : "day") + ".svg"; }
  // Load just the visible panel. A failed painting switches its drawing and F19 coordinates together.
  var missing = new Set();
  function panelKey(id) { return id + (state.night ? "-night" : "-day"); }
  function painted(id) { return !!DIRS[id].ppoints && !missing.has(panelKey(id)); }
  function art(id, extra, figure) {
    var active = painted(id), src = landscape(id), responsive = "";
    if (active) {
      var base = "../elements/design-7/paintings/web/" + panelKey(id) + "-";
      var sizes = extra ? "200px" : figure ? "(max-width: 960px) 92vw, min(57vw, 758px)" :
        "(max-width: 720px) min(92vw, 490px), (max-width: 960px) 53vw, min(57vw, 696px)";
      src = base + "768.webp";
      responsive = " sizes='" + sizes + "' srcset='" + [384, 768, 1536].map(function (w) {
        return base + w + ".webp " + w + "w";
      }).join(", ") + "'";
    }
    return "<div class='art " + (extra || "") + "'><img alt='' width='768' height='256'" +
      (extra ? " loading='lazy' decoding='async'" : " fetchpriority='high'") +
      (active ? " data-panel='" + panelKey(id) + "'" : "") + responsive + " src='" + src + "'></div>";
  }
  document.addEventListener("error", function (event) {
    var img = event.target;
    if (!img.isConnected || !img.dataset || !img.dataset.panel || missing.has(img.dataset.panel)) return;
    missing.add(img.dataset.panel);
    render();
  }, true);
  /** Follow the night pigments when their lightness or position changes. */
  function pointsOf(d) {
    if (!painted(d.id)) return d.points;
    if (!state.night) return d.ppoints;
    if (d.id === "mountains") return Object.assign({}, d.ppoints, { bg: d.ppoints.text, text: d.ppoints.bg });
    if (d.id === "suhuf") return Object.assign({}, d.ppoints, { bg: [96, 43], ink: d.ppoints.bg });
    if (d.id === "sinwan") return Object.assign({}, d.ppoints, { bg: [212, 26] });
    if (d.id === "asr") return Object.assign({}, d.ppoints, { dot: [313, 97], second: [91, 73] });
    return d.ppoints;
  }
  function suraName(s) { return arabicScript() ? DATA.q.suras[s - 1][0] : DATA.q.suras[s - 1][1]; }
  function verseIndex(s, a) { return Q.suras[s - 1][4] + a - 1; }
  function pageOf(vi) { var p = 0; while (p + 1 < 604 && Q.pages[p + 1] <= vi) p++; return p + 1; }

  /* ---- theme ---- */
  function applyTheme() {
    var d = DIRS[state.dir], c = state.night ? d.dark : d.light;
    ROLES.forEach(function (r) { body.style.setProperty("--t-" + r, c[r]); });
    body.dataset.direction = state.dir; body.dataset.night = String(state.night);
    document.documentElement.style.colorScheme = state.night ? "dark" : "light";
    document.documentElement.lang = state.lang; document.documentElement.dir = rtl() ? "rtl" : "ltr";
    body.dataset.lang = state.lang; body.dataset.script = rtl() ? "arabic" : "latin";
  }

  /* ---- chrome ---- */
  var NAV = [["home", "nav.home", "home"], ["quran", "nav.quran", "book"], ["listen", "nav.recitation", "ear"], ["all", "sections.title", "d3-all"]];
  function chrome(route) {
    document.getElementById("banner").textContent = T("d6_banner");
    document.getElementById("brand").innerHTML = icon("logo") + "<span>" + esc(T("app.name")) + "</span>";
    var cur = route === "page" ? "quran" : route;
    var links = NAV.map(function (n) { return "<a href='#" + n[0] + "' class='" + (cur === n[0] ? "on" : "") + "'>" + esc(T(n[1])) + "</a>"; }).join("");
    document.getElementById("links").innerHTML = links;
    document.getElementById("dock").innerHTML = NAV.map(function (n) {
      return "<a href='#" + n[0] + "' class='" + (cur === n[0] ? "on" : "") + "'>" + icon(n[2]) + "<span>" + esc(T(n[1])) + "</span></a>"; }).join("");
    var s = document.getElementById("b-search"); s.innerHTML = icon("search"); s.title = T("common.search"); s.setAttribute("aria-label", T("common.search"));
    var g = document.getElementById("b-settings"); g.innerHTML = icon("dots"); g.title = T("nav.settings"); g.setAttribute("aria-label", T("nav.settings"));
    var n = document.getElementById("b-night"); n.innerHTML = icon(state.night ? "sun" : "moon");
    n.title = state.night ? T("firstLaunch.day") : T("firstLaunch.night"); n.setAttribute("aria-label", n.title);
    clock();
  }
  function clock() {
    var now = new Date(), hijri;
    try { hijri = new Intl.DateTimeFormat(locale() + "-u-ca-islamic-umalqura", { day: "numeric", month: "long", year: "numeric" }).format(now); }
    catch (e) { hijri = ""; }
    var time = new Intl.DateTimeFormat(locale(), { hour: "numeric", minute: "2-digit" }).format(now);
    document.getElementById("clock").innerHTML = "<span>" + esc(hijri) + "</span><b>" + esc(time) + "</b>";
  }
  document.getElementById("b-night").addEventListener("click", function () { state.night = !state.night; save(); render(); });

  /* ---- home ---- */
  function nextPrayer() {
    var now = new Date(), m = now.getHours() * 60 + now.getMinutes(), i;
    for (i = 0; i < DATA.times.length; i++) {
      var p = DATA.times[i][1].split(":"); if (+p[0] * 60 + +p[1] > m && DATA.times[i][0] !== "sunrise") return i;
    }
    return 0;
  }
  /** The hours and minutes until the next prayer, after midnight too. */
  function timeLeft(next) {
    var now = new Date(), p = DATA.times[next][1].split(":");
    var m = (+p[0] * 60 + +p[1] - now.getHours() * 60 - now.getMinutes() + 1440) % 1440;
    return T("prayer.in", { h: num(Math.floor(m / 60)), m: num(m % 60) });
  }
  /** Illustrate design 3 §5. Sunrise and sunset meet the horizon. The arc is not a time calculation.
   * Path coordinates use twelfths of the width. The circles live outside the stretched viewBox to stay round. */
  function sunPath(next) {
    var heights = [82, 59, 18, 29, 59, 82];
    var s = "<div class='sunpath'><svg aria-hidden='true' focusable='false'>" +
      "<svg width='100%' height='100%' viewBox='0 0 12 100' preserveAspectRatio='none'>" +
      "<path class='horizon' d='M0 59H12'/><path class='orbit' d='M1 82 Q2 76 3 59 C4 42 4 18 5 18 " +
      "Q6 18 7 29 C8 40 8 44 9 59 Q10 74 11 82'/></svg>";
    DATA.times.forEach(function (t, i) {
      var at = " cx='" + (2 * i + 1) * 100 / 12 + "%' cy='" + heights[i] + "%'";
      if (i === next) s += "<circle" + at + " r='9' fill='var(--t-bg)' stroke='var(--t-primary)' stroke-width='1.5'/>";
      s += "<circle" + at + " r='" + (i === next ? 5.5 : 3.5) + "' fill='" +
        (i === next ? "var(--t-primary)" : "var(--t-dot)") + "'/>";
    });
    s += "</svg><ol class='stops' aria-label='" + esc(T("nav.prayer")) + "'>";
    DATA.times.forEach(function (t, i) {
      var label = esc(T("prayer." + t[0]));
      if (state.lang === "de" && label === "Sonnenaufgang") label = "Sonnen&shy;aufgang";
      s += "<li" + (next === i ? " aria-current='time'" : "") + "><span>" + label +
        "</span><time dir='ltr' datetime='" + t[1] + "'>" + fmtTime(t[1], true) + "</time></li>";
    });
    return s + "</ol></div>";
  }
  /** Keep the example badge and the next event next to the path, even on narrow screens. */
  function prayerStrip(next) {
    return "<a class='prayer' href='#all' data-next='" + next + "'><span>" + esc(T("prayer.next")) +
      "<span class='test'>" + esc(T("d6_example_short")) + "</span><strong>" + esc(T("prayer." + DATA.times[next][0])) +
      "<bdi dir='ltr'>" + fmtTime(DATA.times[next][1]) + "</bdi></strong><span class='left'>" + esc(timeLeft(next)) + "</span></span>" + icon(rtl() ? "prev" : "next") +
      "</a>" + sunPath(next);
  }
  function viewHome() {
    var vi = Q.pages[state.page - 1], s = Q.keys[vi][0], next = nextPrayer(), arrow = icon(rtl() ? "prev" : "next");
    var h = "<div class='landing'><section class='opening'><div class='details'>";
    h += "<span class='hint'>" + esc(T("home.continue")) + "</span>";
    h += "<h1>" + esc(T("d6_surah", { name: "\u0001" })).replace("\u0001", "<span class='nw'>" + esc(suraName(s)) + "</span>") + "</h1>";
    h += "<p>" + esc(T("quran.page", { n: num(state.page) })) + " · " + esc(T("quran.juz", { n: num(Q.juzOf[vi]) })) + "</p>";
    h += "<div class='acts'><a class='btn' href='#page/" + state.page + "'>" + esc(T("home.resume")) + arrow + "</a>";
    h += "<a class='btn ghost' href='#listen'>" + icon("ear") + esc(T("listen")) + "</a></div></div>";
    h += "<div class='painting'>" + art(state.dir) + "<div class='caption'><a href='#settings'><i></i>" + esc(T("directions." + state.dir)) + icon("next") +
      "</a><span class='sep'></span><a href='#why/" + state.dir + "'>" + esc(T("f19")) + "</a></div></div></section>";
    h += "<section class='utilities'>" + prayerStrip(next);
    return h + "</section>" + homeDirectory() + "</div>";
  }
  /** Render a translated entry, linking only to screens the prototype includes. */
  function homeEntry(item) {
    var route = HOME_ROUTES[item[0]];
    return "<li>" + (route ? "<a href='#" + route + "'" : "<div") + " class='destination'>" +
      icon(item[1]) + "<span>" + esc(T(item[0])) + "</span>" + (route ? "</a>" : "</div>") + "</li>";
  }
  var HOME_ROUTES = { "nav.quran": "quran", "nav.recitation": "listen", "nav.search": "search",
    "nav.settings": "settings", "sections.title": "all" };
  /** Match the application home order. Keep the main list named for assistive technology. */
  function homeDirectory() {
    return "<div class='directory'><ul aria-label='" + esc(T("sections.title")) + "'>" +
      DATA.tiles.map(homeEntry).join("") + homeEntry(["sections.title", "d3-all"]) + "</ul>" +
      "<section aria-labelledby='lives-title'><h2 id='lives-title'>" + esc(T("nav.lives")) + "</h2>" +
      "<ul class='biographies'>" + DATA.lives.map(homeEntry).join("") + "</ul></section></div>";
  }
  /** Use one locale format for the next prayer and all six stops. */
  function fmtTime(hm, stop) {
    var p = hm.split(":"), options = { hour: "numeric", minute: "2-digit" };
    var time = new Date(2026, 0, 1, +p[0], +p[1]);
    return new Intl.DateTimeFormat(locale(), options).formatToParts(time).map(function (part) {
      var value = esc(part.value);
      return stop && part.type === "dayPeriod" ? "<span class='period'>" + value + "</span>" : value;
    }).join("");
  }

  /* ---- all sections: every feature in the web's groups. The header names the page, so the title is for screen readers ---- */
  var FEATURE_ROUTES = { f1: "settings", f2: "quran", f3: "listen", f16: "search", f18: "settings", f19: "why" };
  /** One feature: a link only for the screens the prototype includes; what is not ready says so. */
  function entry(f) {
    var route = FEATURE_ROUTES[f[0]], off = f[1] !== "ready";
    return "<li>" + (route ? "<a href='#" + route + "'" : "<div") + " class='entry" + (off ? " off" : "") + "'><span>" +
      esc(T("feature." + f[0])) + (off ? "<small>" + esc(T(f[1] === "phones" ? "sections.phones" : "sections.waiting")) + "</small>" : "") +
      "</span>" + (route ? "</a>" : "</div>") + "</li>";
  }
  function viewAll() {
    return "<div class='sections'><h1>" + esc(T("sections.title")) + "</h1><div class='groups'>" + DATA.groups.map(function (g) {
      return "<section class='group' aria-labelledby='g-" + g[0] + "'><h2 id='g-" + g[0] + "'>" + esc(T("sections.group." + g[0])) +
        "</h2><ul>" + g[1].map(entry).join("") + "</ul></section>";
    }).join("") + "</div></div>";
  }

  /* ---- the index ---- */
  function viewQuran(tab) {
    var h = "<h1>" + esc(T("quran.index")) + "</h1><p class='sub'>" + esc(T("quran.indexSub")) + "</p>";
    h += "<div class='whyhead'><a class='chip " + (tab !== "juz" ? "on" : "") + "' href='#quran'>" + esc(T("quran.surahs")) + "</a>";
    h += "<a class='chip " + (tab === "juz" ? "on" : "") + "' href='#quran/juz'>" + esc(T("quran.juzs")) + "</a>";
    h += "<a class='chip' href='#page/" + state.page + "'>" + esc(T("quran.page", { n: num(state.page) })) + "</a></div><div class='list'>";
    if (tab === "juz") {
      Q.juz.forEach(function (vi, j) {
        var k = Q.keys[vi], p = pageOf(vi);
        h += "<a class='row' href='#page/" + p + "'><span class='num'>" + num(j + 1) + "</span><span><div class='nm'>" + esc(T("quran.juz", { n: num(j + 1) })) +
          "</div><div class='meta'>" + esc(T("quran.juzStarts", { name: suraName(k[0]), s: num(k[0]), a: num(k[1]) })) + "</div></span><span class='pg'>" + num(p) + "</span></a>";
      });
    } else {
      Q.suras.forEach(function (s, i) {
        var p = pageOf(s[4]);
        h += "<a class='row' href='#page/" + p + "'><span class='num'>" + num(i + 1) + "</span><span><div class='nm' lang='ar'>" + esc(s[0]) +
          (arabicScript() ? "" : " <small class='muted'>" + esc(s[1]) + "</small>") + "</div><div class='meta'>" +
          esc(T("quran.indexLine", { type: T(s[2] === "K" ? "quran.makki" : "quran.madani"), n: num(s[3]) })) + "</div></span><span class='pg'>" + num(p) + "</span></a>";
      });
    }
    return h + "</div>";
  }

  /* ---- the reader ---- */
  var JUZ_AR = ["الأول", "الثاني", "الثالث", "الرابع", "الخامس", "السادس", "السابع", "الثامن", "التاسع", "العاشر", "الحادي عشر", "الثاني عشر",
    "الثالث عشر", "الرابع عشر", "الخامس عشر", "السادس عشر", "السابع عشر", "الثامن عشر", "التاسع عشر", "العشرون", "الحادي والعشرون",
    "الثاني والعشرون", "الثالث والعشرون", "الرابع والعشرون", "الخامس والعشرون", "السادس والعشرون", "السابع والعشرون", "الثامن والعشرون",
    "التاسع والعشرون", "الثلاثون"];
  var QUARTER_AR = ["الحزب", "ربع الحزب", "نصف الحزب", "ثلاثة أرباع الحزب"];
  function useQcf(p) { return QCF.ok[p] && Q.fallback.indexOf(p) < 0; }
  function loadFont(family, file) {
    if (!window.FontFace) return Promise.resolve(false);
    var f = new FontFace(family, "url(../../../../tajweed-frontend/public/qf-fonts/" + file + ")");
    return f.load().then(function (x) { document.fonts.add(x); return true; }, function () { return false; });
  }
  function ensureFonts(pages) {
    var want = pages.concat([1]).filter(function (p) { return QCF.ok[p] === undefined; });
    if (!want.length || QCF.failed) return;
    want.forEach(function (p) { QCF.ok[p] = false; });
    Promise.all(want.map(function (p) { return loadFont("qcf-p" + p, "v1/p" + p + ".woff2").then(function (ok) { QCF.ok[p] = ok; return ok; }); }))
      .then(function (res) {
        if (res.every(function (x) { return !x; })) QCF.failed = true;
        return QCF.names ? true : loadFont("qcf-names", "sura_names.woff2").then(function (ok) { QCF.names = ok; });
      }).then(function () { if (location.hash.indexOf("#page/") === 0) render(); });
  }
  function band(s, big) {
    var name = QCF.names
      ? "<span class='name qname' dir='rtl' aria-label='سورة " + esc(Q.suras[s - 1][0]) + "'><span class='qpair' aria-hidden='true'><span>surah</span><span>" +
        String(s).padStart(3, "0") + "</span></span></span>"
      : "<span class='name'>سورة " + esc(Q.suras[s - 1][0]) + "</span>";
    return "<div class='band" + (big ? " big" : "") + "'><span class='medal'><small>ترتيبها</small>" + mus(s) + "</span>" + name +
      "<span class='medal'><small>آياتها</small>" + mus(Q.suras[s - 1][3]) + "</span></div>";
  }
  function units(text) {
    /* display only: a pause mark or the sajdah sign is drawn attached to its word (the author, 2026-11-27) */
    var out = [];
    text.trim().split(" ").forEach(function (u) {
      if (out.length && /^[\u06D6-\u06DC\u06E9]+$/.test(u)) out[out.length - 1] += u; else if (u) out.push(u);
    });
    return out;
  }
  function lineHtml(row, p, qcf, li) {
    if (row[0] === "h") return "<div class='ml'>" + band(row[1], false) + "</div>";
    if (row[0] === "b") {
      return qcf && QCF.ok[1] ? "<div class='ml'><span class='basmala qg' style=\"font-family:'qcf-p1'\" aria-label='" + esc(Q.basmala) + "'>" + Q.basmalaGlyphs + "</span></div>"
        : "<div class='ml'><span class='basmala'>" + esc(Q.basmala) + "</span></div>";
    }
    var q = Q.quarters.filter(function (x) { return x[0] === p && x[1] === li + 1; })[0];
    var h = "<div class='ml text'><span class='fit" + (qcf ? " qg' style=\"font-family:'qcf-p" + p + "'\"" : "'") + ">";
    row.slice(1).forEach(function (r) {
      var vi = r[0], k = Q.keys[vi], attr = " data-v='" + vi + "' title='" + esc(suraName(k[0]) + " " + num(k[1])) + "'";
      if (qcf) {
        h += "<span class='ayah'" + attr + ">" + esc(r[4]) + "</span> ";
      } else {
        var pre = q && q[2] === vi && r[1] === 0 ? "<span class='rub'>۞</span> " : "";
        var u = units(Q.verses[vi].slice(r[1], r[2]));
        if (u.length) h += "<span class='ayah'" + attr + ">" + pre + u.map(function (w) { return "<span class='w'>" + esc(w) + "</span>"; }).join(" ") + "</span> ";
        if (r[3]) h += "<span class='ayah-end ayah'" + attr + ">" + mus(k[1]) + "</span> ";
      }
    });
    h += "</span>";
    if (q) h += "<span class='qtag' aria-hidden='true'>" + QUARTER_AR[(q[3] - 1) % 4] + "<b>" + mus(Math.ceil(q[3] / 4)) + "</b></span>";
    return h + "</div>";
  }
  function pageHtml(p, other) {
    var lines = Q.lines[p - 1], vi = Q.pages[p - 1], s = Q.keys[vi][0], qcf = useQcf(p);
    var h = "<section class='mpage" + (other ? " other" : "") + (p <= 2 ? " opening" : "") + (p % 2 ? " odd" : "") + "' lang='ar' dir='rtl' aria-label='" + esc(T("quran.page", { n: num(p) })) + "'>";
    h += "<header class='mhead'><span class='tab'>الجزء " + JUZ_AR[Q.juzOf[vi] - 1] + "</span><span class='tab'>سورة " + esc(Q.suras[s - 1][0]) + "</span></header>";
    h += "<div class='mframe'><div class='minner'>";
    if (p <= 2) {
      h += band(s, true) + "<div class='cartouche'><div class='mlines" + (qcf ? " qcf" : "") + "' style='--rows:" + (lines.length - 1) + "'>";
      lines.forEach(function (r, i) { if (r[0] !== "h") h += lineHtml(r, p, qcf, i); });
      h += "</div></div><div class='opening-foot'><span>آياتها " + mus(Q.suras[s - 1][3]) + "</span></div>";
    } else {
      h += "<div class='mlines" + (qcf ? " qcf" : "") + "'>";
      lines.forEach(function (r, i) { h += lineHtml(r, p, qcf, i); });
      h += "</div>";
    }
    return h + "</div></div><footer class='mfoot'><span>" + mus(p) + "</span></footer></section>";
  }
  function viewPage(p, mark) {
    p = Math.min(604, Math.max(1, p | 0)); state.page = p; save();
    var right = p % 2 ? p : p - 1, left = right + 1, j = Q.juzOf[Q.pages[p - 1]];
    ensureFonts(left <= 604 ? [right, left] : [right]);
    var h = "<div class='rtools'><a class='chip' href='#quran'>" + esc(T("quran.index")) + "</a><div class='sp'>";
    h += "<a class='chip' href='#page/" + Math.max(1, p - 1) + "'>" + esc(T("reader.previousPage")) + "</a><span class='pgno'>" + esc(T("quran.page", { n: num(p) })) +
      "</span><a class='chip' href='#page/" + Math.min(604, p + 1) + "'>" + esc(T("reader.nextPage")) + "</a></div></div>";
    if (QCF.failed) h += "<p class='fontnote'>" + esc(T("d6_fonts_missing")) + "</p>";
    h += "<div class='reader'><aside class='card juzlist'><h2>" + esc(T("quran.juz", { n: num(j) })) + "</h2>";
    var from = Q.juz[j - 1], to = j < 30 ? Q.juz[j] : 6236, seen = {};
    for (var vi = from; vi < to; vi++) {
      var s = Q.keys[vi][0]; if (seen[s]) continue; seen[s] = 1;
      var sp = pageOf(vi);
      h += "<a href='#page/" + sp + "' class='" + (sp <= p && pageOf(Math.min(to, Q.suras[s - 1][4] + Q.suras[s - 1][3]) - 1) >= p ? "on" : "") + "'><span lang='ar'>" +
        esc(suraName(s)) + (Q.keys[vi][1] > 1 ? " <small>" + esc(T("player.from")) + " " + num(Q.keys[vi][1]) + "</small>" : "") + "</span><small>" + num(sp) + "</small></a>";
    }
    h += "</aside><div><div class='spread'>" + pageHtml(right, right !== p) + (left <= 604 ? pageHtml(left, left !== p) : "") + "</div>";
    h += "<p class='credit' dir='ltr'>Tanzil Quran Text (CC BY 3.0) · DigitalKhatt layout, old Madinah 1405H (MIT) · " +
      (QCF.failed ? "Amiri Quran (OFL)" : "QCF V1 — King Fahd Complex, via the Quran Foundation") + "</p></div></div>";
    setTimeout(function () { wireAyahs(mark); }, 0);
    return h;
  }
  function wireAyahs(mark) {
    var spans = view.querySelectorAll(".ayah[data-v]");
    function tint(v, on) { spans.forEach(function (e) { if (e.dataset.v === v) e.classList.toggle("lit", on); }); }
    spans.forEach(function (e) {
      e.addEventListener("mouseenter", function () { tint(e.dataset.v, true); });
      e.addEventListener("mouseleave", function () { tint(e.dataset.v, false); });
      if (mark !== undefined && +e.dataset.v === mark) e.classList.add("mark");
    });
  }

  /* ---- recitation (an example of design 3's screen) ---- */
  function viewListen() {
    var vi = Q.pages[state.page - 1], s = Q.keys[vi][0];
    var h = "<h1>" + esc(T("nav.recitation")) + "</h1><p class='sub'>" + esc(T("d6_reciters_note")) + "</p><h2>" + esc(T("player.choose")) + "</h2><div class='reciters'>";
    DATA.reciters.forEach(function (r, i) {
      h += "<div class='row'><span class='num'>" + num(i + 1) + "</span><span><div class='nm'>" + esc(arabicScript() ? r[0] : r[1]) + "</div><div class='meta'>" +
        r[2].map(function (x) { return esc(T("player." + x)); }).join(" · ") + "</div></span></div>";
    });
    h += "</div><div class='card player'><button class='play' type='button' aria-label='" + esc(T("listen")) + "'>" + icon("ear") + "</button><div style='flex:1'>";
    h += "<div class='nm ar' style='font-size:20px'>" + esc(T("player.surah")) + " " + esc(suraName(s)) + "</div><div class='bar'><i></i></div>";
    h += "<div class='meta muted'>" + esc(T("player.modeEndless")) + "</div></div></div>";
    return h;
  }

  /* ---- search: a surah by name or number, an ayah by reference ---- */
  function plain(s) { return s.normalize("NFD").replace(/[\u064B-\u065F\u0670\u06D6-\u06ED\u0640]/g, "").replace(/[أإآٱ]/g, "ا").replace(/^ال/, "").replace(/\s+/g, "").toLowerCase(); }
  function viewSearch() {
    return "<h1>" + esc(T("common.search")) + "</h1><input class='search' id='q' autocomplete='off' placeholder='" + esc(T("d6_search_ph")) + "'><div class='list' id='res' style='margin-top:14px'></div>";
  }
  function wireSearch() {
    var q = document.getElementById("q"), res = document.getElementById("res");
    function run() {
      var v = q.value.trim().replace(/[٠-٩]/g, function (d) { return "٠١٢٣٤٥٦٧٨٩".indexOf(d); }), out = [], m = v.match(/^(\d{1,3})\s*[:：]\s*(\d{1,3})$/);
      if (m && +m[1] >= 1 && +m[1] <= 114 && +m[2] >= 1 && +m[2] <= Q.suras[+m[1] - 1][3]) {
        var vi = verseIndex(+m[1], +m[2]);
        out.push("<a class='row' href='#page/" + pageOf(vi) + "/" + vi + "'><span class='num'>" + num(+m[1]) + "</span><span><div class='nm'>" + esc(suraName(+m[1])) + " " + num(+m[2]) +
          "</div><div class='meta quran' lang='ar'>" + esc(Q.verses[vi].slice(0, 60)) + "…</div></span></a>");
      } else if (v) {
        var pv = plain(v);
        Q.suras.forEach(function (s, i) {
          if (String(i + 1) === v || plain(s[0]).indexOf(pv) >= 0 || s[1].toLowerCase().replace(/[^a-z]/g, "").indexOf(v.toLowerCase().replace(/[^a-z]/g, "")) >= 0 && /[a-z]/i.test(v)) {
            out.push("<a class='row' href='#page/" + pageOf(s[4]) + "'><span class='num'>" + num(i + 1) + "</span><span><div class='nm' lang='ar'>" + esc(s[0]) + " <small class='muted'>" + esc(s[1]) + "</small></div></span><span class='pg'>" + num(pageOf(s[4])) + "</span></a>");
          }
        });
      }
      res.innerHTML = out.length ? out.slice(0, 40).join("") : (v ? "<p class='muted'>" + esc(T("common.noMatch")) + "</p>" : "");
    }
    q.addEventListener("input", run); q.focus();
  }

  /* ---- settings: language, colours, day / night ---- */
  function swatches(d) { var c = state.night ? d.dark : d.light; return "<span class='sw'>" + ["bg", "primary", "dot", "card"].map(function (r) { return "<i style='background:" + c[r] + "'></i>"; }).join("") + "</span>"; }
  function viewSettings() {
    var h = "<h1>" + esc(T("nav.settings")) + "</h1><h2>" + esc(T("settings.language")) + "</h2><div class='langs'>";
    DATA.langs.forEach(function (l) { h += "<button type='button' class='chip " + (l[0] === state.lang ? "on" : "") + "' data-lang='" + l[0] + "' dir='" + (l[2] ? "rtl" : "ltr") + "' lang='" + l[0] + "'>" + esc(l[1]) + "</button>"; });
    h += "</div><h2 style='margin-top:22px'>" + esc(T("settings.appearance")) + "</h2><div class='whyhead'>";
    h += "<button type='button' class='chip " + (!state.night ? "on" : "") + "' data-night='0'>" + icon("sun") + esc(T("firstLaunch.day")) + "</button>";
    h += "<button type='button' class='chip " + (state.night ? "on" : "") + "' data-night='1'>" + icon("moon") + esc(T("firstLaunch.night")) + "</button>";
    h += "<a class='chip' href='#why'>" + esc(T("f19")) + "</a></div>";
    h += "<h2>" + esc(T("firstLaunch.colours")) + "</h2><p class='sub'>" + esc(T("d6_dirs_sub", { n: num(DATA.dirs.length) })) + "</p><div class='dirs'>";
    DATA.dirs.forEach(function (d) { h += "<button type='button' class='dirpick " + (d.id === state.dir ? "on" : "") + "' data-dir='" + d.id + "'>" + art(d.id, "flat") + esc(T("directions." + d.id)) + swatches(d) + "</button>"; });
    return h + "</div>";
  }
  function wireSettings() {
    view.querySelectorAll("[data-lang]").forEach(function (b) { b.addEventListener("click", function () { state.lang = b.dataset.lang; save(); render(); }); });
    view.querySelectorAll("[data-night]").forEach(function (b) { b.addEventListener("click", function () { state.night = b.dataset.night === "1"; save(); render(); }); });
    view.querySelectorAll("[data-dir]").forEach(function (b) { b.addEventListener("click", function () { state.dir = b.dataset.dir; state.why = b.dataset.dir; save(); render(); }); });
  }

  /* ---- F19: why this design — points on the drawing ---- */
  function hadithLabel(h) { return T(h.book === "b" ? "book_b" : "book_m", { n: num(h.n) }); }
  function viewWhy(id) {
    var d = DIRS[id] || DIRS[state.dir], c = state.night ? d.dark : d.light, sel = state.point && d.points[state.point] ? state.point : d.roles[0];
    var h = "<div class='whytop'><div><h1>" + esc(T("f19")) + "</h1><p class='sub' style='margin:0'>" + esc(T("d6_why_sub")) + "</p></div></div><div class='whyhead'>";
    DATA.dirs.forEach(function (x) { h += "<a class='chip " + (x.id === d.id ? "on" : "") + "' href='#why/" + x.id + "'>" + esc(T("directions." + x.id)) + "</a>"; });
    h += "</div><section class='whysplit'><div class='whyinfo'><div class='eyebrow'>" + esc(T("directions." + d.id)) + "</div><h2>" + esc(T("role_" + sel)) + "</h2>";
    h += "<div class='swrow'><span class='swatch' style='background:" + c[sel] + "'></span><code>" + c[sel] + "</code></div>";
    h += "<p>" + esc(T(d.note)) + "</p><p class='disc'>" + esc(T("disclaimer")) + "</p></div>";
    h += "<div><div class='figure'>" + art(d.id, null, true) + "<svg viewBox='0 0 360 120' preserveAspectRatio='xMidYMid meet'>";
    var pts = pointsOf(d);
    d.roles.forEach(function (r) {
      var p = pts[r];
      h += "<g class='pt" + (r === sel ? " on" : "") + "' data-role='" + r + "' tabindex='0' role='button' aria-label='" + esc(T("role_" + r)) + "'>" +
        "<circle class='halo' cx='" + p[0] + "' cy='" + p[1] + "' r='" + (r === sel ? 8.5 : 7) + "'/><circle cx='" + p[0] + "' cy='" + p[1] + "' r='" + (r === sel ? 5.5 : 4.5) +
        "' fill='" + c[r] + "' stroke='" + c.text + "' stroke-width='.8'/></g>";
    });
    h += "</svg></div><div class='roles'>";
    d.roles.forEach(function (r) { h += "<button type='button' class='chip " + (r === sel ? "on" : "") + "' data-role='" + r + "'><i style='background:" + c[r] + "'></i>" + esc(T("role_" + r)) + "</button>"; });
    h += "</div><p class='note' style='text-align:center'>" + esc(T("d6_points")) + "</p></div></section><div class='whybody'><section>";
    if (d.ayat.length) {
      h += "<h2>" + esc(T("d6_from_quran")) + "</h2>";
      d.ayat.forEach(function (ref) {
        var sa = ref.split(":"), vi = verseIndex(+sa[0], +sa[1]);
        h += "<div class='ayahq'><div class='quran' lang='ar' dir='rtl'>" + esc(Q.verses[vi]) + "</div><div class='ref'><span>" + esc(suraName(+sa[0])) + " " + num(+sa[0]) + ":" + num(+sa[1]) +
          "</span><a href='#page/" + pageOf(vi) + "/" + vi + "'>" + esc(T("d6_open_tafsir")) + "</a></div></div>";
      });
    }
    h += "</section><section>";
    if (d.hadith.length) {
      h += "<h2>" + esc(T("d6_from_sunnah")) + "</h2>";
      d.hadith.forEach(function (x) { h += "<div class='ayahq'><b>" + esc(hadithLabel(x)) + "</b>" + (x.subject ? "<div class='muted'>" + esc(T(x.subject)) + "</div>" : "") + "</div>"; });
    }
    h += "<h2" + (d.hadith.length ? " style='margin-top:24px'" : "") + ">" + esc(T("d6_logo")) + "</h2><div class='logo-row ayahq'>" + icon("logo") + "<p>" + esc(T("d6_logo_note")) + "</p></div>";
    return h + "</section></div>";
  }
  function wireWhy(id) {
    view.querySelectorAll("[data-role]").forEach(function (e) {
      function pick() { state.point = e.dataset.role; render(); }
      e.addEventListener("click", pick);
      e.addEventListener("keydown", function (ev) { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); pick(); } });
    });
  }

  /* ---- routing ---- */
  function render() {
    var parts = (location.hash || "#home").slice(1).split("/"), route = parts[0] || "home";
    applyTheme(); chrome(route); view.classList.toggle("wide", route === "page");
    if (route === "page") { view.innerHTML = viewPage(+parts[1] || state.page, parts[2] !== undefined ? +parts[2] : undefined); }
    else if (route === "quran") view.innerHTML = viewQuran(parts[1]);
    else if (route === "all") view.innerHTML = viewAll();
    else if (route === "listen") view.innerHTML = viewListen();
    else if (route === "search") { view.innerHTML = viewSearch(); wireSearch(); }
    else if (route === "settings") { view.innerHTML = viewSettings(); wireSettings(); }
    else if (route === "why") { view.innerHTML = viewWhy(parts[1] || state.dir); wireWhy(); }
    else view.innerHTML = viewHome();
  }
  var lastRoute = "";
  window.addEventListener("hashchange", function () {
    var r = location.hash.split("/")[0];
    if (r !== lastRoute || r === "#why") { state.point = null; window.scrollTo(0, 0); }
    lastRoute = r; render();
  });
  // Refresh the example when a prayer passes, without disturbing the page or its keyboard focus.
  setInterval(function () {
    clock();
    var link = view.querySelector(".prayer"), next = nextPrayer();
    if (link && +link.dataset.next !== next) {
      var strip = document.createElement("div");
      strip.innerHTML = prayerStrip(next);
      link.dataset.next = strip.firstElementChild.dataset.next;
      link.innerHTML = strip.firstElementChild.innerHTML;
      view.querySelector(".sunpath").replaceWith(strip.lastElementChild);
    }
  }, 30000);
  render();
})();
"""

if __name__ == "__main__":
    main()
