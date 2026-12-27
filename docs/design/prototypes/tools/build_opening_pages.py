"""Build the disk preview for task 11A. Run with python -I, or add --check to audit the saved HTML."""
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


def controls(palettes):
    """Reuse the site's labels in each locale. The printed pair always stays Arabic and right-to-left."""
    result = {}
    for lang in source.LANGS:
        j = json.loads(read(WEB / f"src/i18n/{lang}.json"))
        intro = j["firstLaunch"]
        result[lang] = dict(language=source.NATIVE[lang], colours=intro["colours"], day=intro["day"],
                            night=intro["night"], lang=intro["language"], page=j["quran"]["page"],
                            now=j["player"]["now"], marker=j["markers"]["reflect"], appearance=j["settings"]["appearance"],
                            directions={k: j["directions"][k] for k in palettes})
    return result


# All coordinates are ours. One shared library for the two facing leaves, reflected only outside the type.
ART = """
<svg xmlns="http://www.w3.org/2000/svg" class="library" aria-hidden="true"><defs>
<g id="bud">
  <path d="M0 0C-3-21-29-27-19-57Q-14-45-6-42Q-15-60 0-85Q15-60 6-42Q14-45 19-57C29-27 3-21 0 0Z" fill="currentColor"/>
  <path d="M0-17Q-1-32-13-42Q-3-38 0-32Q3-38 13-42Q1-32 0-17M0-39Q-8-51 0-69Q8-51 0-39" fill="var(--ground)"/>
  <circle cy="-93" r="3.6" fill="currentColor"/>
</g>
<g id="sprig" fill="currentColor">
  <path d="M0 0Q-10-46 21-88Q-6-43 0 0M-3-12Q-37-27-28-58C-21-40-6-46-3-12M2-24Q26-27 34-49C15-46 5-42 2-24M5-55Q-12-69 4-89Q0-78 5-55M10-61Q37-59 39-79Q29-68 10-61M16-81Q16-110 37-116Q36-92 16-81"/>
  <path d="M-7-21Q-21-31-24-45M10-29Q22-34 27-41" stroke="var(--ground)" stroke-width="1.6" fill="none"/>
</g>
<g id="curl" fill="currentColor">
  <path d="M0 0C26-38 94-48 117-103C143-162 78-180 56-143C37-110 82-91 90-119" stroke="currentColor" stroke-width="3" fill="none"/>
  <circle cx="90" cy="-120" r="6.5"/>
  <path d="M30-27C43-76 86-67 87-100Q46-88 30-27M74-48C106-49 130-54 141-89Q117-70 74-48M108-90Q101-111 118-130Q118-108 108-90"/>
</g>
<g id="fan" fill="currentColor">
  <use href="#bud"/>
  <path d="M-7-6Q-67-10-59-67C-49-47-23-52-7-6M7-6Q67-10 59-67C49-47 23-52 7-6"/>
  <path d="M-19-15Q-37-20-49-47Q-27-30-19-15M19-15Q37-20 49-47Q27-30 19-15" fill="var(--ground)"/>
  <circle cx="-36" cy="-63" r="4"/><circle cx="36" cy="-63" r="4"/>
</g>
<g id="chain" fill="currentColor">
  <path d="M0 0Q35-20 70 0Q35 20 0 0M13 0Q35 9 57 0Q35-9 13 0" fill-rule="evenodd"/>
  <circle cx="35" r="3.7"/><circle cx="81" r="3.7"/>
</g>
<g id="lace" fill="currentColor">
  <path d="M0 0C30-4 56-31 96-21Q60-5 0 0M13 8C43 9 75 34 114 16Q70 12 13 8"/>
  <circle cx="114" cy="-15" r="5"/>
</g>
<g id="finial">
  <path d="M0 0Q-100-15-160 2Q-94-5 0 0" fill="currentColor"/>
  <use href="#lace" transform="translate(-16 -5) scale(-.78 .62)"/>
  <circle cx="-171" cy="3" r="4" fill="currentColor"/>
</g>
<!-- A: cut-paper arch, with an outer pair of vine scrolls and a continuous book hinge. -->
<g id="aSide">
  <path d="M50 392V1082" fill="none" stroke="var(--glint)" stroke-width="2.2" stroke-dasharray="1 12" stroke-linecap="round"/>
  <use href="#chain" transform="translate(68 422) rotate(90) scale(.84)"/>
  <use href="#chain" transform="translate(68 501) rotate(90) scale(.84)"/>
  <use href="#chain" transform="translate(68 580) rotate(90) scale(.84)"/>
  <use href="#chain" transform="translate(68 659) rotate(90) scale(.84)"/>
  <use href="#chain" transform="translate(68 738) rotate(90) scale(.84)"/>
  <use href="#chain" transform="translate(68 817) rotate(90) scale(.84)"/>
  <use href="#chain" transform="translate(68 896) rotate(90) scale(.84)"/>
  <use href="#chain" transform="translate(68 975) rotate(90) scale(.84)"/>
</g>
<g id="aHalf">
  <use href="#aSide" opacity=".78"/>
  <use href="#curl" transform="translate(60 59) scale(.63 -.37)"/>
  <use href="#lace" opacity=".77" transform="translate(173 79) scale(.75 .56)"/>
  <use href="#lace" opacity=".77" transform="translate(270 79) scale(.98 .57)"/>
  <use href="#bud" transform="translate(76 211) scale(.75 .82)"/>
  <use href="#bud" transform="translate(238 152) rotate(25) scale(.55)"/>
  <use href="#curl" transform="translate(60 348) scale(.94 .62)"/>
  <use href="#sprig" transform="translate(202 312) rotate(30) scale(.47)"/>
  <use href="#bud" transform="translate(253 300) rotate(57) scale(.68)"/>
  <use href="#lace" transform="translate(328 287) rotate(-10) scale(.75 .55)"/>
  <path d="M500 279C432 329 320 338 232 338Q215 370 166 371Q163 407 105 423V990Q109 1047 174 1051Q180 1109 249 1119Q255 1170 351 1183Q460 1199 500 1248" fill="none" stroke="var(--t-dot)" stroke-width="2.5"/>
  <use href="#sprig" transform="translate(87 1197) rotate(-12) scale(.72 .97)"/>
  <use href="#fan" transform="translate(178 1218) rotate(-22) scale(.84)"/>
  <use href="#curl" transform="translate(70 1401) scale(1.24 1.08)"/>
  <use href="#bud" transform="translate(94 1330) rotate(-9) scale(.96)"/>
  <use href="#sprig" transform="translate(170 1409) rotate(37) scale(.43)"/>
  <use href="#curl" transform="translate(247 1403) scale(1.13 .94)"/>
  <use href="#bud" transform="translate(268 1336) scale(.88)"/>
  <use href="#fan" transform="translate(374 1410) rotate(18) scale(.54)"/>
  <use href="#bud" transform="translate(455 1280) rotate(-59) scale(.71)"/>
  <circle cx="162" cy="178" r="55" stroke="currentColor" stroke-width="3" fill="var(--t-page)"/>
  <circle cx="162" cy="178" r="49" stroke="var(--t-dot)" stroke-width="1.7" fill="none"/>
</g>
<g id="a" style="--ground:var(--panel);--glint:var(--filigree);color:var(--glint)">
  <rect x="23" y="25" width="954" height="1420" rx="13" fill="none" stroke="var(--t-dot)" stroke-width="3"/>
  <rect x="34" y="36" width="932" height="1398" rx="7" fill="var(--ground)"/>
  <rect x="42" y="44" width="916" height="1382" rx="4" fill="none" stroke="var(--glint)" stroke-width="1.6"/>
  <path d="M500 260C432 315 314 321 219 321Q204 353 151 354Q149 390 89 409V994Q92 1054 158 1066Q166 1124 235 1134Q249 1188 350 1200Q451 1213 500 1268Q549 1213 650 1200Q751 1188 765 1134Q834 1124 842 1066Q908 1054 911 994V409Q851 390 849 354Q796 353 781 321C686 321 568 315 500 260Z" fill="var(--t-page)" stroke="var(--glint)" stroke-width="5"/>
  <use href="#aHalf"/><use href="#aHalf" transform="translate(1000 0) scale(-1 1)"/>
  <path id="aLabel" d="M500 105Q557 123 664 115Q667 140 724 155Q744 171 755 178Q744 185 724 201Q667 216 664 241Q557 233 500 251Q443 233 336 241Q333 216 276 201Q256 185 245 178Q256 171 276 155Q333 140 336 115Q443 123 500 105Z" fill="var(--t-page)" stroke="var(--glint)" stroke-width="4"/>
  <use href="#aLabel" transform="translate(30 16) scale(.94 .91)" style="--glint:var(--t-dot)"/>
  <circle cx="500" cy="1344" r="57" fill="var(--t-page)" stroke="currentColor" stroke-width="3"/>
  <circle cx="500" cy="1344" r="49" fill="none" stroke="var(--t-dot)" stroke-width="2.5"/>
  <use href="#fan" transform="translate(500 1215) scale(.44)" style="color:var(--t-dot);--ground:var(--t-page)"/>
</g>
<!-- B: a high oval, branches along its shoulders, open paper at the outer edges. -->
<g id="bCorner">
  <path d="M48 443V97Q88 96 94 50H350" fill="none" stroke="var(--t-rule)" stroke-width="2.4"/>
  <path d="M64 420V111Q103 107 108 66H310" fill="none" stroke="var(--t-second)" stroke-width="2"/>
  <path d="M88 497C127 308 280 151 440 140Q246 186 88 497Z" fill="var(--t-second)"/>
  <use href="#sprig" transform="translate(101 441) rotate(-9) scale(.69 .82)"/>
  <use href="#sprig" transform="translate(145 355) rotate(-8) scale(1.02 .92)"/>
  <use href="#sprig" transform="translate(210 268) rotate(4) scale(.74 .85)"/>
  <use href="#sprig" transform="translate(264 214) rotate(22) scale(.68)"/>
  <use href="#sprig" transform="translate(327 175) rotate(38) scale(.73)"/>
  <use href="#bud" transform="translate(415 137) rotate(57) scale(.45)" style="color:var(--t-dot)"/>
  <use href="#fan" transform="translate(259 136) rotate(-52) scale(.64)" style="color:var(--t-dot)"/>
  <use href="#bud" transform="translate(98 311) rotate(2) scale(.52)" style="color:var(--t-dot)"/>
</g>
<g id="bHalf">
  <use href="#bCorner"/>
  <use href="#bCorner" transform="translate(0 1470) scale(1 -1)"/>
  <use href="#fan" transform="translate(149 1270) rotate(-139) scale(.83)" style="color:var(--t-dot)"/>
  <path d="M48 500Q17 735 48 970Q31 735 48 500" fill="var(--t-dot)"/>
  <use href="#bud" transform="translate(54 729) scale(.42 1.26)"/>
  <use href="#bud" transform="translate(54 741) scale(.42 -1.26)"/>
  <circle cx="140" cy="173" r="53" fill="var(--t-page)" stroke="var(--t-dot)" stroke-width="2"/>
  <circle cx="140" cy="173" r="46" fill="none" stroke="var(--t-rule)" stroke-width="1.8"/>
  <use href="#finial" transform="translate(452 1399) scale(.68)"/>
</g>
<g id="b" style="--ground:var(--t-page);color:var(--t-second)">
  <rect x="25" y="26" width="950" height="1418" rx="81" stroke="var(--t-second)" stroke-width="3" fill="none"/>
  <ellipse cx="500" cy="735" rx="435" ry="592" fill="var(--t-secondsoft)"/>
  <ellipse cx="500" cy="735" rx="428" ry="585" stroke="var(--t-second)" stroke-width="2.8" fill="none"/>
  <ellipse cx="500" cy="735" rx="421" ry="578" stroke="var(--t-dot)" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="1 11" fill="none"/>
  <ellipse cx="500" cy="735" rx="413" ry="570" stroke="var(--t-rule)" stroke-width="2" fill="var(--ground)"/>
  <use href="#bHalf"/><use href="#bHalf" transform="translate(1000 0) scale(-1 1)"/>
  <use href="#fan" transform="translate(500 1268) scale(.86)"/>
  <use href="#finial" transform="translate(450 1240) scale(.61)"/>
  <use href="#finial" transform="translate(550 1240) scale(-.61 .61)"/>
  <path d="M339 310Q407 325 481 312Q409 335 339 310M661 310Q593 325 519 312Q591 335 661 310" fill="var(--t-dot)"/>
  <circle cx="500" cy="314" r="6" fill="var(--t-dot)"/>
</g>
</defs></svg>"""

HTML = r"""<!doctype html>
<html lang="ar" dir="rtl" data-style="a" data-leaf="1">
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
[data-design=b] .shape:after{border-radius:50%}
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
[data-style=a] .b,[data-style=b] .a{display:none}
.meta{position:absolute;translate:-50% -50%;left:50%;text-align:center;font:700 3.2cqw/1.2 Amiri,serif;white-space:nowrap}
.juz{top:8cqw;font-size:3.35cqw;color:var(--filigree)}
.title{top:18cqw;display:flex;direction:rtl;align-items:center;justify-content:center;font-size:6cqw}
.names .title{font:400 8cqw/1 Names;top:17.2cqw}
.title span{display:inline-block;direction:ltr}
.medal{top:17.9cqw;font:3.25cqw/1.25 Plex,sans-serif}
.medal small{display:block;font-size:2.15cqw}
.count{left:16.2%}.order{left:83.8%}
.folio{top:134.4cqw;font:4.3cqw/1 Plex,sans-serif}
[data-style=b] .juz{color:var(--t-second);top:7.6cqw}
[data-style=b] .title{top:24.9cqw}
[data-style=b].names .title{top:24cqw}
[data-style=b] .medal{top:17.4cqw}
[data-style=b] .count{left:14%}[data-style=b] .order{left:86%}
[data-style=b] .folio{top:139.7cqw}
.lines{position:absolute;inset:33cqw 0 auto;display:grid;grid-template-rows:repeat(7,12cqw);direction:rtl;font:4.8cqw/1 Quran,serif}
.line{display:flex;align-items:center;justify-content:center;white-space:nowrap}
.fit{display:block;direction:rtl}
.glyph .lines{font:7cqw/1 PageOne;word-spacing:-.11em}
.glyph article+article .lines{font-family:PageTwo;word-spacing:.145em}
.glyph .heading{font:1.3em/1 PageOne;word-spacing:-.11em}
.word{display:inline-block}
.run{position:relative;white-space:nowrap;isolation:isolate}
.run:is(.play,.mark):before{content:"";position:absolute;inset-inline:-.42cqw;top:56%;translate:0 -50%;height:9.5cqw;border-radius:.85cqw;z-index:-1}
.glyph .run:before{top:50%}
.run.play:before{border-bottom:.35cqw solid var(--t-second)}
.run.mark:before{border-bottom:.5cqw dotted var(--mark-rule)}
:root{--mark-rule:color-mix(in srgb,var(--marker) 72%,var(--t-ink));--panel:var(--t-primary);--filigree:var(--t-onprimary)}
:root[data-night=true]{--panel:color-mix(in srgb,var(--t-primary) 22%,var(--t-page));--filigree:var(--t-ink)}
.legend .play,.run.play:before{background:color-mix(in srgb,var(--t-second) 9%,var(--t-secondsoft))}
.legend .mark,.run.mark:before{background:color-mix(in srgb,var(--marker) 15%,var(--t-page))}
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
  <div class="pair" id="styles" role="group"><button data-design="a"><i class="shape"></i>أ</button><button data-design="b"><i class="shape"></i>ب</button></div>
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
  const lang = locale.value, t = languages[lang], previous = palette.value || 'suhuf';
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

/** The seven lines are fixed by the source. Never justify an opening line.
 * @param {boolean} glyph Whether to show the page font. */
function draw(glyph) {
  root.classList.toggle('glyph',glyph);
  font.textContent = glyph ? 'QCF V1' : 'Amiri Quran';
  find('main').replaceChildren();
  pages.forEach((page, i) => {
    const leaf = document.createElement('article');
    leaf.innerHTML = '<svg class="art" viewBox="0 0 1000 1470" aria-hidden="true"><use class="a" href="#a"/><use class="b" href="#b"/></svg>' +
      '<div class="meta juz">الجزء الأول</div><div class="meta title"></div>' +
      '<div class="meta order medal"><small>ترتيبها</small>' + digits(i+1) + '</div>' +
      '<div class="meta count medal"><small>آياتها</small>' + digits(page.count) + '</div>' +
      '<div class="lines"></div><div class="meta folio">' + digits(i+1) + '</div>';
    const title = leaf.querySelector('.title');
    title.setAttribute('aria-label', 'سورة ' + page.name);
    if (root.classList.contains('names')) title.innerHTML = '<span>surah</span><span>00' + (i+1) + '</span>';
    else title.textContent = title.getAttribute('aria-label');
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
  root.dataset.style = b.dataset.design;
  select('#styles',i);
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
    reading = read(WEB / "src/app/shared/service/reading.service.ts")
    marker = re.search(r"id: 'reflect', colour: '(#[0-9A-Fa-f]{6})'", reading).group(1)
    data = dict(pages=pages(), palettes=palettes, languages=controls(palettes), marker=marker)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    copyright_text = read(TANZIL)
    notice = "\n".join(line.rstrip() for line in copyright_text[copyright_text.index("#===="):].splitlines())
    html = HTML.replace("COPYRIGHT", notice).replace("ARTWORK", ART).replace("PAYLOAD", payload)
    require(len(ART.encode()) < 60000, "SVG budget")
    if "--check" in sys.argv:
        require(OUT.read_bytes() == html.encode(), "stale prototype")
    else:
        OUT.write_bytes(html.encode())
    saved = json.loads(read(OUT).split('id="source">')[1].split("</script>")[0])
    verify(saved["pages"])
    print(f"{len(palettes)} directions, {len(data['languages'])} languages. SVG {len(ART.encode())} bytes. HTML {OUT.stat().st_size} bytes.")


if __name__ == "__main__":
    build()
