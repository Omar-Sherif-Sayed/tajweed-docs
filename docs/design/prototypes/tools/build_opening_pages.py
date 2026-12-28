"""Build the disk preview for task 11A. Run with python -I, or add --check to audit the saved HTML."""
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import build_round7 as source  # The existing verified 1405H layout and word map, read only.

OUT = TOOLS.parent / "opening-pages.html"
ROOT = OUT.parents[4]
WEB = ROOT / "tajweed-frontend"
TANZIL = ROOT / "tajweed-backend/src/main/resources/content/tanzil/quran-uthmani.txt"
DIGEST = "6933e133dd56db778c801bf738848454e43648105a151e8d84d86a7cae39ec5f"


def require(ok, message):
    """Keep the integrity checks on even under python -O."""
    if not ok:
        raise ValueError(message)


def read(file):
    """Read a repository file without a locale-dependent code page."""
    return file.read_text(encoding="utf-8")


def pages():
    """Use the backend file as input to the shared verifier. Keep the heading prefix of 2:1 intact."""
    require(hashlib.sha256(TANZIL.read_bytes()).hexdigest() == DIGEST, "unexpected Tanzil file")
    source.TANZIL = str(TANZIL)
    q = source.quran()
    result = []
    for page, rows in enumerate(q["lines"][:2], 1):
        name, _, _, count, _ = q["suras"][page - 1]
        require(rows[0] == ["h", page] and len(rows) == 8 and page not in q["fallback"], "page header")
        lines = []
        for row in rows[1:]:
            if row[0] == "b":
                require(page == 2 and not lines, "unnumbered heading")
                lines.append([dict(key="2:1", heading=True, text="".join(source.word_groups(q["verses"][7])[:4]),
                                   code=" ".join(q["basmalaGlyphs"]))])
                continue
            require(row[0] == "t", "unexpected line")
            line = []
            for index, start, end, numbered, glyphs in row[1:]:
                surah, number = q["keys"][index]
                line.append(dict(key=f"{surah}:{number}", text=q["verses"][index][start:end],
                                 code=glyphs.strip(), end=number if numbered else None))
            lines.append(line)
        result.append(dict(name=name, count=count, lines=lines))
    return result


def verify(pair):
    """Independently reassemble raw UTF-8 bytes from the serialized runs, including every original space."""
    original = [line.split(b"|", 2) for line in TANZIL.read_bytes().splitlines()[:12]]
    expected = {f"{int(s)}:{int(n)}": text for s, n, text in original}
    rebuilt, ends = {}, []
    for page in pair:
        for line in page["lines"]:
            for run in line:
                key = run["key"]
                rebuilt[key] = rebuilt.get(key, b"") + run["text"].encode()
                if run.get("end"):
                    ends.append(key)
    require(ends == list(expected) and rebuilt == expected, "ayah bytes or numbering differ")
    require(pair[0]["lines"][0][0]["end"] == 1 and pair[1]["lines"][0][0]["heading"], "basmalas")
    print("12/12 ayahs byte-identical to backend Tanzil, 7 + 7 printed rows, both basmalas checked.")


MUSHAF = {
    "ar": "ألوان المصحف", "en": "Mushaf colours", "ru": "Цвета мусхафа", "es": "Colores del mushaf",
    "de": "Mushaf-Farben", "it": "Colori del mushaf", "fr": "Couleurs du moushaf", "ur": "مصحف کے رنگ",
    "hi": "मुसहफ़ के रंग", "ko": "무스하프 색상", "id": "Warna mushaf", "ja": "ムスハフの色",
    "zh": "古兰经配色", "tr": "Mushaf renkleri", "bn": "মুসহাফের রং", "fa": "رنگ‌های مصحف",
    "ms": "Warna mushaf", "sw": "Rangi za msahafu", "ha": "Launukan Mushafi", "pt": "Cores do mushaf",
    "ps": "د مصحف رنګونه", "uz": "Mushaf ranglari",
}


def controls(palettes):
    """Reuse the site's labels in each locale. The printed pair always stays Arabic and right-to-left."""
    result = {}
    for lang in source.LANGS:
        j = json.loads(read(WEB / f"src/i18n/{lang}.json"))
        intro = j["firstLaunch"]
        result[lang] = dict(language=source.NATIVE[lang], colours=intro["colours"], day=intro["day"],
                            night=intro["night"], lang=intro["language"], page=j["quran"]["page"],
                            now=j["player"]["now"], marker=j["markers"]["reflect"], appearance=j["settings"]["appearance"],
                            directions={k: MUSHAF[lang] if k == "mushaf" else j["directions"][k] for k in palettes})
    return result


# Original ornament in local coordinates. The open end of a sprig sits on its parent stem.
def use(name, transform=""):
    """Reference one motif, keeping the definitions common to the two leaves."""
    placement = f' transform="{transform}"' if transform else ""
    return f'<use href="#{name}"{placement}/>'


def reflected(markup):
    """Reflect across the stem, without rotating the petals upside down."""
    return markup + f'<g transform="scale(-1 1)">{markup}</g>'


def group(name, content):
    """Give a drawing a single reusable identity."""
    return f'<g id="{name}">{content}</g>\n'


def washes(path, layers):
    """Rule a contour in successive widths, outside first."""
    return "".join(f'<path d="{path}" stroke="var(--{tone})" stroke-width="{width}"/>' for tone, width in layers)


def flowers():
    """Five cupped petals, a split acanthus, a coiled branch and a spear of light."""
    rose = """<path fill="var(--milk)" d="M-3-4C-7-13 7-13 3-4C10-10 15 3 5 2C14 6 2 15 0 5C-2 15-14 6-5 2C-15 3-10-10-3-4Z"/>"""
    rose += '<circle r="3.6" fill="var(--blush)"/><circle r="1.5" fill="var(--edge)" stroke="none"/>'
    leaf = """<path fill="var(--bud)" d="M0 0C-11-2-12-14-19-14C-12-20-1-14 0 0Z"/>
<path d="M0 0Q-6-11-12-12"/>"""
    # The little scroll ends at the heart of the blossom.
    curl = """<path d="M0 0C2-29 17-50 39-47C67-43 59-5 35-10C17-14 25-37 39-31Q46-28 42-22"/>
<path fill="var(--milk)" d="M5-22Q1-41 21-45Q12-42 12-33Q9-35 5-22ZM48-13Q62-26 55-40Q66-24 48-13Z"/>
<path fill="var(--blush)" d="M17-35Q16-46 30-45Q26-36 17-35Z"/>
<path d="M17-35Q24-42 27-42"/>""" + use("rose", "translate(40 -23) scale(.69)") + use("leaf", "translate(25 -22) rotate(-18) scale(.64)")
    half = """<path fill="var(--bud)" d="M0 0C-23 2-33-17-24-24C-28-32-19-39-14-36Q-15-44-6-48L0-59"/>
<path fill="var(--milk)" d="M0-5C-10-1-26-13-20-22Q-16-28-10-20C-15-26-28-27-32-34Q-23-32-20-35Q-13-38-8-30Q-14-40-5-45L0-54"/>
<path fill="var(--blush)" d="M0-8C-13-9-17-20-13-19Q-8-15-4-17Q-9-25-5-30L0-37"/>
<path d="M-1-9Q-5-20-14-30M-3-10Q-17-9-18-17M0-3Q-11 5-18-2Q-11 1-9-5"/>
<circle cx="-8" cy="-12" r="1.8" fill="var(--edge)" stroke="none"/>"""
    palm = reflected(half) + """<path fill="var(--milk)" d="M0-16Q-12-26 0-40Q12-26 0-16Z"/>
<path fill="var(--edge)" d="M0-20Q-5-27 0-32Q5-27 0-20Z"/>
<path d="M0 1V-12"/><circle cy="-5" r="3" fill="var(--milk)"/>"""
    ray = '<path d="M0 0V-18"/><path fill="var(--edge)" d="M0-15Q-4-17 0-24Q4-17 0-15Z"/>'
    return "".join(group(*pair) for pair in (("rose", rose), ("leaf", leaf), ("curl", curl),
                                              ("palm", palm), ("ray", ray)))


EDGE = (("edge", 5), ("blush", 3), ("edge", 1))
RIM = (("edge", 7), ("milk", 5), ("gold", 3), ("edge", .9))


def border(kind):
    """One full front from valley to valley and a separate diagonal planting."""
    fine = kind == "c"
    edge = ("M-60-47C-48-47-47-54-39-53Q-35-59-28-58C-20-67-12-59 0-76"
            "C12-59 20-67 28-58Q35-59 39-53C47-54 48-47 60-47" if fine else
            "M-60-47Q-48-47-44-56C-36-53-25-56-23-63Q-7-63 0-78Q7-63 23-63C25-56 36-53 44-56Q48-47 60-47")
    corner = ("M-47 0Q-47-12-54-16Q-51-24-61-31Q-60-38-66-42Q-64-54-75-75"
              "Q-54-64-42-66Q-38-60-31-61Q-24-51-16-54Q-12-47 0-47")
    mantle = '<path fill="var(--ground)" stroke="none" d="' + edge + 'V0H-60Z"/>'
    # Bleed the two valley edges under the first and last repeats.
    elbow = '<path fill="var(--ground)" stroke="none" d="' + corner + 'h3V3H-47Z"/>'

    if not fine:
        mantle += f"""<path fill="var(--sea)" d="{edge}V-25Q40-25 35-15Q20-18 17-7Q6-8 0 0Q-6-8-17-7Q-20-18-35-15Q-40-25-60-25Z"/>"""
        elbow += '<path fill="var(--sea)" d="' + corner + 'V-25Q-15-25-15-15Q-25-15-25 0Z"/>'
    mantle += '<path fill="url(#lace)" stroke="none" d="' + edge + 'V0H-60Z"/>'
    mantle += washes(edge, EDGE) + use("ray", f"translate(0 {-78 if fine else -80}) scale(.65)")
    elbow += washes(corner, EDGE) + use("ray", "translate(-76 -76) rotate(-45) scale(1.28)")
    # Stems rise from the same baseline as the little valley palmettes.
    side = """<path d="M-60-3C-35-3-45-35-29-39Q-12-44-9-28"/>
<path fill="var(--bud)" d="M-24-47Q-25-58-10-60Q-13-48-24-47Z"/>
<circle cx="-10" cy="-56" r="2" fill="var(--milk)"/>"""
    side += """<path fill="var(--bud)" d="M-39-5Q-34-12-26-9Q-31-3-39-5Z"/>
<path d="M-51-39Q-41-44-43-51M-28-33Q-23-46-16-39"/>
<circle cx="-49" cy="-42" r="2" fill="var(--milk)"/>"""
    side += use("curl", "translate(-55 -4) scale(.68 .86)")
    side += '<g class="minor">' + use("rose", "translate(-32 -48) scale(.59)") + '</g>'
    mantle += '<g class="fine">' + reflected(side) + '</g>'
    mantle += use("palm", "translate(0 -6) scale(.79 .98)")
    elbow += '<path fill="url(#lace)" stroke="none" d="' + corner + 'V0Z"/>'
    elbow += use("curl", "translate(-4 -4) scale(-.65 .78)") + use("curl", "translate(-4 -4) rotate(-90) scale(.65 .78)")
    elbow += use("palm", "translate(-13 -13) rotate(-45) scale(.7 1.08)") + use("rose", "translate(-7 -7) scale(.61)")
    return group(kind+"lobe", mantle) + group(kind+"corner", elbow)


def wings(kind):
    """The wing of one register, from its outside edge into the central cartouche."""
    outline = ("M209 57Q219 8 175 8H64Q60 19 44 16Q42 26 25 28Q26 41 15 45Q20 60 4 75"
               "Q20 90 15 105Q26 109 25 122Q42 124 44 134Q60 131 64 142H175Q219 142 209 93" if kind == "c" else
               "M184 75Q192 48 160 45Q151 18 120 26Q98 4 76 26Q45 18 36 45Q4 48 12 75"
               "Q4 102 36 105Q45 132 76 124Q98 146 120 124Q151 132 160 105Q192 102 184 75Z")
    ground = "ground" if kind == "c" else "sea"
    wing = f'<path stroke="none" d="{outline}" fill="var(--{ground})"/>' + washes(outline, RIM)
    if kind == "c":
        wing += '<path fill="url(#lace)" stroke="none" d="' + outline + '"/>'
        twig = """<path d="M194 33Q140 7 102 47T31 63M59 26Q97 60 126 43Q162 24 160 48"/>
<path fill="var(--blush)" d="M70 38Q52 43 47 31Q60 29 70 38Z"/>"""
        twig += use("curl","translate(75 66) rotate(-20) scale(.86)") + use("curl","translate(112 71) rotate(-2) scale(1.02)")
        twig += use("palm","translate(125 58) rotate(-53) scale(.73)") + use("rose","translate(136 29) scale(.74)")
        wing += twig + '<g transform="translate(0 150) scale(1 -1)">' + twig + '</g>'
        wing += use("palm", "translate(106 75) rotate(-90) scale(1.42)") + use("rose","translate(117 75)")
    else:
        wing += '<path fill="var(--ground)" d="M53 75Q43 57 77 57Q98 26 119 57Q153 57 143 75Q153 93 119 93Q98 124 77 93Q43 93 53 75Z"/>'
        wing += use("curl","translate(98 75) rotate(-67) scale(.7)") + use("curl","translate(98 75) rotate(113) scale(.7)")
        wing += use("rose","translate(98 75) scale(1.77)") + use("rose","translate(35 75) scale(.8)")
    return group(kind+"wing", wing)


def spandrel(kind):
    """Quiet, self-contained quarter of the field. No fill continues behind a word."""
    edge = ("M203 0C170 4 184 34 144 33Q133 48 124 43Q115 64 98 53"
            "Q104 74 81 77Q73 98 57 91C52 114 22 95 22 134Q14 147 18 163Q1 174 0 218" if kind == "c" else
            "M203 0Q191 25 153 28Q144 54 97 53Q91 83 53 86Q42 119 19 136Q18 191 0 218")
    quarter = f'<path fill="var(--mist)" d="{edge}V0Z"/>'
    quarter += f'<path fill="url(#lace)" stroke="none" d="{edge}V0Z"/>'
    quarter += use("curl", "translate(6 5) rotate(90) scale(1.15 1.31)")
    quarter += use("curl", "translate(71 6) rotate(90) scale(.52 .85)")
    quarter += use("curl", "translate(5 66) rotate(90) scale(.64 .6)")
    quarter += '<path d="M5 187Q9 124 28 103M114 18Q144 5 172 6M31 84Q68 81 74 41"/>'
    quarter += use("leaf", "translate(15 124) rotate(40) scale(.6)") + use("leaf", "translate(133 12) rotate(95) scale(.65)")
    return group(kind+"quarter", quarter + washes(edge, (("blush", 7), ("edge", 3.2), ("milk", 1))))


def size(value):
    """Avoid machine-dependent tails on placement coordinates."""
    return f"{value:.4f}".rstrip("0").rstrip(".")


def repeat(width):
    """Scale the running wave so both ends terminate on the baseline."""
    length = round(width/24)*24
    return (f'<rect x="0" y="-6" width="{length}" height="12" transform="scale({size(width/length)} 1)" '
            'fill="url(#ripple)" stroke="none"/>')


def tile(kind):
    """Paint a whole valley-to-valley repeat once, even on the long edges."""
    unit = use(kind+"lobe", "translate(60 110)")
    return (f'<pattern id="{kind}tile" patternUnits="userSpaceOnUse" width="120" height="110">'
            f'<g fill="none" stroke="var(--edge)" stroke-linecap="round" stroke-linejoin="round">{unit}</g></pattern>')


def fringe(kind, name, length, count, depth, small):
    """Use an exact valley at each end. The corner takes the two last small flowers."""
    sprig = use("palm", "translate(0 -3) scale(.41 .54)")
    units = f'<rect y="-103" width="{120*count}" height="103" fill="url(#{kind}tile)" stroke="none"/>'
    units += "".join(f'<g transform="translate({120*i} 0)">{sprig}</g>' for i in range(1, count))
    if not small:
        units += "".join(use("ray", f"translate({120*i} -49) scale(.54)") for i in range(1, count))
    return group(name, f'<g transform="scale({size(length/(120*count))} {depth})">{units}</g>')


def frame(x, y, width, height, layers):
    """Closed rectangular rulings with a clean turn instead of intersecting rules."""
    return "".join(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" stroke="var(--{tone})" '
                   f'stroke-width="{weight}"/>' for tone, weight in layers)


def register(kind, x):
    """Make a complete end panel, reused unchanged for the ayah count."""
    fine = kind == "c"
    span = (316 if fine else 293) - x
    wing = use(kind+"wing", f"translate({x+10} -75) scale({size(span/195)} 1)")
    body = f'<rect x="{x}" y="-87" width="{1000-2*x}" height="174" fill="var(--mist)"/>'
    body += f'<rect x="{x}" y="-87" width="{1000-2*x}" height="174" fill="url(#lace)" opacity=".68" stroke="none"/>'
    body += frame(x+5, -82, 990-2*x, 164, (("blush", 6), ("milk", 3), ("edge", .9)))
    body += wing + f'<g transform="translate(1000 0) scale(-1 1)">{wing}</g>'
    # A continuous contour, with the closing edge along the top of the tablet.
    if fine:
        path = ("M-147-66H147Q176-66 181-43Q205-42 206-21Q226-14 226 0Q226 14 206 21Q205 42 181 43"
                "Q176 66 147 66H-147Q-176 66-181 43Q-205 42-206 21Q-226 14-226 0"
                "Q-226-14-206-21Q-205-42-181-43Q-176-66-147-66Z")
        name = f'<path stroke="none" d="{path}" fill="var(--panel)"/>' + washes(path, RIM)
    else:
        half = ("M0-79Q18-64 64-65H117Q154-65 159-43Q193-48 196-23Q203-12 227 0"
                "Q203 12 196 23Q193 48 159 43Q154 65 117 65H64Q18 64 0 79")
        name = reflected(f'<path stroke="none" d="{half}" fill="var(--panel)"/>' + washes(half, RIM))
    shrink = ".88 .94" if fine else "1 .97"
    body += f'<g transform="translate(500 0) scale({shrink})">' + reflected(name) + '</g>'
    return body


def drawing(kind, small):
    """Use separate narrow and full spreads. Only the visible border is painted."""
    k = kind + ("n" if small else "w")
    fine = kind == "c"
    x, y = (64 if small else 108), 136
    w, h = 1000-2*x, 1470-2*y
    inset = 20 if small else 28
    field = x+inset
    count = (6 if small else 7) if fine else 4
    depth = ".59" if small else "1"
    defs = fringe(kind, k+"top", w, count, "1", small)
    defs += fringe(kind, k+"side", h, (9 if small else 11) if fine else 7, depth, small)
    defs += group(k+"end", register(kind, field))
    # One wave per side returns to the same baseline, separated at each mitre.
    defs += group(k+"across", repeat(w-2*inset))
    defs += group(k+"along", repeat(h-2*inset))
    pair = use(k+"top") + use(k+"side", f"translate({w} 0) rotate(90)")
    pair = use(kind+"corner", f"scale({depth} 1)") + use(kind+"corner", f"translate({w} 0) scale(-{depth} 1)") + pair
    gap = 12 if small else 18
    bands = use(k+"across", f"translate({inset} {gap})") + use(k+"along", f"translate({w-gap} {inset}) rotate(90)")
    # A little leaf terminates each pair of waves before the mitre.
    tip = '<path fill="var(--blush)" stroke="var(--gold)" d="M-4-4Q7-4 4 4Q-4 7-4-4Z"/>'
    bands += f'<g transform="translate({gap} {gap})">{tip}</g>'
    bands += f'<g transform="translate({w-gap} {gap}) scale(-1 1)">{tip}</g>'
    art = f'<g transform="translate({x} {y})">{pair}<g transform="translate({w} {h}) rotate(180)">{pair}</g></g>'
    art += frame(x+gap, y+gap, w-2*gap, h-2*gap, (("mist", 11),))
    art += f'<g transform="translate({x} {y})">{bands}<g transform="translate({w} {h}) rotate(180)">{bands}</g></g>'
    art += frame(x+4, y+4, w-8, h-8, (("edge", 9), ("blush", 6), ("edge", 2)))
    art += frame(x+inset-2, y+inset-2, w-2*inset+4, h-2*inset+4, (("gold", 2),))
    # Inset the pen slightly at the first and last line, fully open at the third.
    quarter = use(kind+"quarter", "scale(.85 .93)" if small else "scale(.9 .94)")
    corners = f'<g transform="translate({field} 350)">{quarter}</g><g transform="translate({1000-field} 350) scale(-1 1)">{quarter}</g>'
    art += corners + '<g transform="translate(0 1470) scale(1 -1)">' + corners + '</g>'
    art += frame(field, 350, 1000-2*field, 770, (("edge", 2), ("milk", .8)))
    for centre in (252, 1218):
        art += use(k+"end", f"translate(0 {centre})")
        art += use(k+"across", f"translate({field} {345 if centre==252 else 1125}) scale(1 .75)")
    return defs + group(k, art)


WAVE = """<pattern id="ripple" patternUnits="userSpaceOnUse" width="24" y="-6" height="12">
<g transform="translate(12 6)" fill="none"><path stroke="var(--gold)" d="M-12-1C-6-11 6 9 12-1"/>
<path stroke="var(--blush)" stroke-width="2" d="M-12 2C-6-8 6 12 12 2"/></g></pattern>"""
LACE = """<pattern id="lace" width="32" height="32" patternTransform="scale(.72)" patternUnits="userSpaceOnUse">
<path stroke="var(--gold)" opacity=".38" fill="none" stroke-width="1.6" d="M0 22C4 33 30 32 29 15C28-1 6 1 6 14C6 26 24 25 22 14Q21 9 15 13M0 22Q7 39 18 26"/>
<circle cx="15" cy="13" r="2" fill="var(--blush)" stroke="none"/></pattern>"""
COMMON = flowers() + WAVE + LACE
DESIGNS = {key: border(key) + tile(key) + wings(key) + spandrel(key) + drawing(key, False) + drawing(key, True)
           for key in "cd"}
ART = '<svg class="library" aria-hidden="true"><defs>' + COMMON + "".join(DESIGNS.values()) + '</defs></svg>'


HTML = r"""<!doctype html>
<html lang="ar" dir="rtl" data-style="c" data-leaf="1">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>تجويد · ١ — ٢</title>
<style>
@font-face{font-family:Amiri;src:url(../elements/design-6/fonts/amiri-arabic-700-normal.woff2);font-weight:700}
@font-face{font-family:Quran;src:url(../elements/design-6/fonts/amiri-quran-arabic-400-normal.woff2)}
@font-face{font-family:Plex;src:url(../elements/design-6/fonts/ibm-plex-sans-arabic-arabic-400-normal.woff2)}
*{box-sizing:border-box}
body{margin:0;font:16px/1.5 Plex,system-ui,sans-serif;background:var(--t-bg);color:var(--t-text)}
button,select{color:inherit;font:inherit;cursor:pointer;min-height:44px;border:0;background:none;border-radius:30px;padding:3px 15px}
select{max-width:14em;border:1px solid var(--t-border);background-color:var(--t-surface)}
button:hover{background:var(--t-surface2)}
:focus-visible{outline:2px solid var(--t-dot);outline-offset:2px}
button[aria-pressed=true]{color:var(--t-onprimary);background:var(--t-primary)}
.pair{display:inline-flex;max-width:96vw;border:1px solid var(--t-border);border-radius:28px;background:var(--t-surface);padding:2px}
.pair button{min-width:48px;overflow-wrap:anywhere;display:flex;align-items:center;justify-content:center;gap:9px}
header{display:flex;gap:12px;align-items:center;justify-content:center;flex-wrap:wrap;border-bottom:1px solid var(--t-border);padding:14px 2%}
#styles button{font:700 23px Amiri,serif;min-width:77px}
.shape{width:18px;height:25px;border:1.6px solid currentColor;display:inline-block;border-radius:3px;position:relative}
.shape:after{content:"";position:absolute;inset:3px 2px;border:1px solid currentColor;border-radius:48% 48% 25% 25%}
[data-design=d] .shape:after{border-radius:50%}
.swatch{display:flex;align-items:center;gap:6px}
.swatch i{display:block;width:12px;height:12px;border-radius:50%;background:var(--t-primary)}
.swatch i:nth-child(2){background:var(--t-dot)}
.swatch i:nth-child(3){background:var(--t-second)}
#leaves{display:none}
.library{display:block;width:0;height:0;position:absolute;overflow:hidden}
main{display:flex;direction:rtl;width:min(1140px,97%);margin:20px auto 12px;justify-content:center;gap:2px}
article{position:relative;flex:1;min-width:0;aspect-ratio:1000/1470;container-type:inline-size;color:var(--t-ink);background:var(--t-page);box-shadow:0 2px 12px #0001,0 14px 35px #0001;border-radius:4px}
article:after{content:"";position:absolute;pointer-events:none;inset:0;background:linear-gradient(to right,#0002,transparent 2.4%);border-radius:inherit}
article+article:after{transform:scaleX(-1)}
.art{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
article+article .art{transform:scaleX(-1)}
.art{fill:none;stroke:var(--edge);stroke-linejoin:round;stroke-linecap:round}
.meta{position:absolute;translate:-50% -50%;left:50%;text-align:center;font:700 3.2cqw/1.2 Amiri,serif;white-space:nowrap}
.juz{top:2.9cqw;font-size:2.8cqw}
.title,.count{color:var(--lit);display:flex;align-items:center;gap:1.4cqw;direction:rtl}
.title{top:25.2cqw;font-size:5.7cqw}
.names .title{font:400 9.6cqw/1 Names;top:24.9cqw}
.title span{display:inline-block;direction:ltr}
.title small{font:700 4.4cqw/1 Amiri,serif}
.count{top:121.8cqw;font-size:5.65cqw}
.folio{top:145.3cqw;font:3cqw/1 Plex,sans-serif}
.lines{position:absolute;inset:36.75cqw 0 auto;display:grid;grid-template-rows:repeat(7,10.5cqw);direction:rtl;font:4.45cqw/1 Quran,serif}
.line{display:flex;align-items:center;justify-content:center;white-space:nowrap}
.fit{display:block;direction:rtl}
.glyph .lines{font:6.4cqw/1 PageOne;word-spacing:-.11em}
.glyph article+article .lines{font-family:PageTwo;word-spacing:.145em}
.glyph .heading{font:1em/1 PageOne;word-spacing:-.11em}
.word{display:inline-block}
.run{position:relative;white-space:nowrap;isolation:isolate}
.run:is(.play,.mark):before{content:"";position:absolute;inset-inline:-.42cqw;top:56%;translate:0 -50%;height:9.5cqw;border-radius:.85cqw;z-index:-1}
.glyph .run:before{top:50%}
.run.play:before{border-bottom:.35cqw solid var(--t-second)}
.run.mark:before{border-bottom:.5cqw dotted var(--mark-rule)}
:root{--mark-rule:color-mix(in srgb,var(--marker) 72%,var(--t-ink))}
:root{--edge:var(--t-dot);--paper:var(--t-page);--milk:color-mix(in srgb,var(--paper) 95%,var(--edge));--gold:var(--t-second);
 --blush:color-mix(in srgb,var(--edge) 40%,var(--paper));--ground:color-mix(in srgb,var(--gold) 34%,var(--paper));
 --mist:color-mix(in srgb,var(--gold) 18%,var(--paper));--bud:color-mix(in srgb,var(--gold) 54%,var(--paper));
 --sea:color-mix(in srgb,var(--edge) 80%,var(--paper));--panel:var(--edge);--lit:var(--t-onprimary)}
:root[data-night=true]{--sea:color-mix(in srgb,var(--edge) 44%,var(--paper));--panel:var(--t-dot);--lit:var(--t-page);--edge:color-mix(in srgb,var(--t-dot) 59%,var(--paper));--gold:color-mix(in srgb,var(--t-second) 68%,var(--paper))}
.legend .play,.run.play:before{background:color-mix(in srgb,var(--t-second) 9%,var(--t-secondsoft))}
.legend .mark,.run.mark:before{background:color-mix(in srgb,var(--marker) 15%,var(--t-page))}
:root[data-night=true] .legend .mark,:root[data-night=true] .run.mark:before{background:color-mix(in srgb,color-mix(in srgb,var(--marker) 80%,var(--t-ink)) 44%,var(--t-page))}
@media(min-width:1024px){
 article:first-child .mark:before,article+article .play:before{display:none}
}
.end{display:inline-grid;place-items:center;vertical-align:middle;font:2.55cqw/1 Plex;width:4.5cqw;height:4.5cqw;border:1px solid var(--t-dot);border-radius:50%}
footer{color:var(--t-muted);text-align:center;font-size:13px;padding:6px 3% 24px;overflow-wrap:anywhere}
footer a{color:inherit}
footer p{margin:10px auto}
.legend{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px 14px;font-size:15px}
.legend span{padding:3px 9px;border-radius:5px;box-shadow:none;color:var(--t-ink)}
.legend .play{border-bottom:2px solid var(--t-second)}
.legend .mark{border-bottom:3px dotted var(--mark-rule)}
#font{font-size:14px;border:1px solid var(--t-border)}
@media(max-width:1023px){
 main{width:min(98%,640px);margin-top:12px}
 [data-leaf="1"] article+article,[data-leaf="2"] article:first-child{display:none}
 #leaves{display:flex}
 article:after{display:none}
}
@media(max-width:640px){
 .fine .minor{display:none}
 .lines{font-size:4.8cqw}
 .glyph .lines{font-size:7cqw}
 header{gap:7px;padding:9px 4px}
 #styles button{min-width:55px}
 button,select{font-size:14px;padding:2px 9px}
 select{max-width:42vw}
 .swatch{gap:3px}
 .swatch i{width:9px;height:9px}
}
</style>
</head>
<body>
<!-- COPYRIGHT -->
ARTWORK
<header>
  <div class="pair" id="styles" role="group"><button data-design="c"><i class="shape"></i>ج</button><button data-design="d"><i class="shape"></i>د</button></div>
  <div class="swatch"><i></i><i></i><i></i></div>
  <select id="palette"></select>
  <div class="pair" id="mode"><button></button><button></button></div>
  <div class="pair" id="leaves"><button></button><button></button></div>
</header>
<main dir="rtl" lang="ar"></main>
<footer>
  <div class="legend"><span class="play"></span><span class="mark"></span><button id="font" dir="ltr">Amiri Quran</button><select id="locale"></select></div>
  <p dir="ltr"><a href="https://tanzil.net/">Tanzil Quran Text</a> (Uthmani 1.1 · CC BY 3.0) ·
  <a href="assets/digitalkhatt/LICENSE-digitalkhatt.org-MIT.txt">DigitalKhatt · 1405H</a> (MIT) ·
  <a href="https://quran.foundation/">Quran fonts provided by Quran Foundation</a></p>
</footer>
<script type="application/json" id="source">PAYLOAD</script>
<script>
const {pages, palettes, languages, marker} = JSON.parse(document.getElementById('source').textContent);
const root = document.documentElement, find = selector => document.querySelector(selector);
const palette = find('#palette'), locale = find('#locale'), font = find('#font');
let night = false, available = false;
const digits = n => String(n).replace(/[0-9]/g, d => String.fromCharCode(1632 + Number(d)));

/** Set a visible state and an accessible pressed state without moving keyboard focus.
 * @param {string} id Button group selector.
 * @param {number} index Zero-based choice. */
function select(id, index) {
  [...find(id).children].forEach((b, i) => b.setAttribute('aria-pressed', String(i === index)));
}

/** Both pages use the very same Design 7 tokens. */
function colours() {
  const tones = palettes[palette.value][night ? 'dark' : 'light'];
  for (const [role, value] of Object.entries(tones)) root.style.setProperty('--t-' + role, value);
  root.style.setProperty('--marker', marker);
  root.dataset.night = String(night);
  root.style.colorScheme = night ? 'dark' : 'light';
  select('#mode', Number(night));
}

/** Only the interface changes language. */
function translate() {
  const lang = locale.value, t = languages[lang], previous = palette.value || 'jannatan';
  root.lang = lang;
  root.dir = ['ar', 'fa', 'ps', 'ur'].includes(lang) ? 'rtl' : 'ltr';
  find('#styles').setAttribute('aria-label', t.appearance);
  locale.setAttribute('aria-label', t.lang);
  palette.setAttribute('aria-label', t.colours);
  palette.replaceChildren(...Object.entries(t.directions).map(([id, name]) => new Option(name,id)));
  palette.value = previous;
  find('#mode').firstElementChild.textContent = t.day;
  find('#mode').lastElementChild.textContent = t.night;
  find('.legend .play').textContent = t.now;
  find('.legend .mark').textContent = t.marker;
  [...find('#leaves').children].forEach((b, i) => {
    b.textContent = t.page.replace('{{n}}', lang === 'ar' ? digits(i+1) : String(i+1));
  });
  colours();
}

/** Derive the visual pause-mark units separately. The stored source and accessible name stay exact.
 * @param {object} r One consecutive source slice in the printed line.
 * @param {boolean} glyph Whether the matching QCF font is ready. */
function drawRun(r, glyph) {
  const el = document.createElement('span');
  el.className = 'run';
  el.setAttribute('role', 'group');
  el.setAttribute('aria-label', r.text);
  if (r.heading) el.classList.add('heading');
  else {
    el.dataset.ayah = r.key;
    if (['1:2','2:2'].includes(r.key)) el.classList.add('play');
    if (['1:4','2:5'].includes(r.key)) el.classList.add('mark');
  }
  if (glyph) el.textContent = r.code;
  else {
    const units = [];
    for (const word of r.text.trim().split(' ')) {
      if (units.length && !/\p{L}/u.test(word)) units[units.length-1] += word;
      else units.push(word);
    }
    for (const text of units) {
      const unit = document.createElement('span');
      unit.className = 'word';
      unit.textContent = text;
      if (el.childNodes.length) el.append(' ');
      el.append(unit);
    }
    if (r.end) {
      const end = document.createElement('span');
      end.className = 'end';
      end.textContent = digits(r.end);
      el.append(' ',end);
    }
  }
  return el;
}

const narrow = matchMedia('(max-width:640px)');
/** Instantiate only the selected design at the current width. Both leaves share its geometry. */
function frame() {
  const id = '#' + root.dataset.style + (narrow.matches ? 'n' : 'w');
  for (const art of document.querySelectorAll('.art use')) art.setAttribute('href', id);
}
narrow.addEventListener('change', frame);

/** The seven lines are fixed by the source. Never justify an opening line.
 * @param {boolean} glyph Whether to show the page font. */
function draw(glyph) {
  root.classList.toggle('glyph',glyph);
  font.textContent = glyph ? 'QCF V1' : 'Amiri Quran';
  find('main').replaceChildren();
  pages.forEach((page, i) => {
    const leaf = document.createElement('article');
    leaf.innerHTML = '<svg class="art" viewBox="0 0 1000 1470" aria-hidden="true"><use/></svg>' +
      '<div class="meta juz">الجزء الأول</div><div class="meta title"></div>' +
      '<div class="meta count">آياتها ' + digits(page.count) + '</div>' +
      '<div class="lines"></div><div class="meta folio">' + digits(i+1) + '</div>';
    const title = leaf.querySelector('.title');
    title.setAttribute('aria-label', 'سورة ' + page.name);
    if (root.classList.contains('names')) title.innerHTML = '<span>surah</span><span>00' + (i+1) + '</span>';
    else title.textContent = title.getAttribute('aria-label');
    const order = document.createElement('small');
    order.textContent = digits(i+1);
    title.append(order);
    title.setAttribute('aria-label', title.getAttribute('aria-label') + '، ترتيبها ' + digits(i+1));
    for (const parts of page.lines) {
      const line = document.createElement('div'), fit = document.createElement('span');
      line.className = 'line';
      fit.className = 'fit';
      for (const part of parts) {
        if (fit.childNodes.length) fit.append(' ');
        fit.append(drawRun(part,glyph));
      }
      line.append(fit);
      leaf.querySelector('.lines').append(line);
    }
    find('main').append(leaf);
  });
  frame();
}

/** The disk preview links to the website's existing local assets. No bundled page fonts.
 * @param {string} name Family for this face.
 * @param {string} path Relative path under the web font directory. */
async function load(name, path) {
  const base = location.protocol === 'file:' ? '../../../../tajweed-frontend/public/qf-fonts/' : '/qf-fonts/';
  try {
    document.fonts.add(await new FontFace(name,'url(' + base + path + ')').load());
    return true;
  } catch { return false; }
}

for (const [id,t] of Object.entries(languages)) locale.add(new Option(t.language,id));
locale.onchange = translate;
palette.onchange = colours;
[...find('#styles').children].forEach((b,i) => b.onclick = () => {
  if (root.dataset.style === b.dataset.design) return;
  root.dataset.style = b.dataset.design;
  select('#styles',i);
  frame();
});
[...find('#mode').children].forEach((b,i) => b.onclick = () => {
  night = Boolean(i);
  colours();
});
[...find('#leaves').children].forEach((b,i) => b.onclick = () => {
  root.dataset.leaf = String(i+1);
  select('#leaves',i);
});
document.addEventListener('keydown', e => {
  if (e.target.tagName === 'SELECT' || e.altKey || e.ctrlKey || e.metaKey || !matchMedia('(max-width:1023px)').matches) return;
  if (['ArrowLeft','ArrowRight'].includes(e.key)) find('#leaves').children[Number(e.key === 'ArrowLeft')].click();
});
font.disabled = true;
font.onclick = () => draw(available && !root.classList.contains('glyph'));
translate();
select('#styles',0);
select('#leaves',0);
draw(false);
Promise.all([load('PageOne','v1/p1.woff2'),load('PageTwo','v1/p2.woff2'),load('Names','sura_names.woff2')])
  .then(([one,two,names]) => {
    available = one && two;
    font.disabled = !available;
    root.classList.toggle('names',names);
    draw(available);
    root.dataset.ready = 'true';
  });
</script>
</body>
</html>
"""


def build():
    """Emit a self-contained data snapshot with references to local fonts and a shared SVG library."""
    directions = json.loads(read(OUT.parents[1] / "design-7.json"))["directions"]
    roles = "bg surface surface2 border page primary onprimary text muted ink rule dot second secondsoft".split()
    palettes = {key: {mode: {role: spec[mode][role] for role in roles} for mode in ("light", "dark")}
                for key, spec in directions.items()}
    palettes["mushaf"] = {
        "light": dict(palettes["suhuf"]["light"], dot="#213F72", primary="#213F72", second="#AB823E",
                      secondsoft="#F4E8CE", page="#FFF9EC", ink="#1C1814"),
        "dark": dict(palettes["suhuf"]["dark"], dot="#93ACD7", primary="#93ACD7", second="#D1AB60",
                     secondsoft="#423520", page="#101C34", ink="#FBF1DA", bg="#0A1223"),
    }
    reading = read(WEB / "src/app/shared/service/reading.service.ts")
    marker = re.search(r"id: 'reflect', colour: '(#[0-9A-Fa-f]{6})'", reading).group(1)
    data = dict(pages=pages(), palettes=palettes, languages=controls(palettes), marker=marker)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    copyright_text = read(TANZIL)
    notice = "\n".join(line.rstrip() for line in copyright_text[copyright_text.index("#===="):].splitlines())
    html = HTML.replace("COPYRIGHT", notice).replace("ARTWORK", ART).replace("PAYLOAD", payload)
    for key, design in DESIGNS.items():
        svg = (COMMON + design).encode()
        compressed = len(gzip.compress(svg))
        require(len(svg) <= 150000 and compressed <= 40000, "SVG budget")
        print(f"{key}: {len(svg)} bytes, {compressed} gzip including shared motifs")
    if "--check" in sys.argv:
        require(OUT.read_bytes() == html.encode(), "stale prototype")
    else:
        OUT.write_bytes(html.encode())
    saved = json.loads(read(OUT).split('id="source">')[1].split("</script>")[0])
    verify(saved["pages"])
    print(f"{len(palettes)} palettes, {len(data['languages'])} languages. SVG {len(ART.encode())} bytes. HTML {OUT.stat().st_size} bytes.")


if __name__ == "__main__":
    build()
