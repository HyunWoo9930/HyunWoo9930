"""README에 들어가는 이미지(assets/*.svg)를 만드는 스크립트.

아래 '데이터'만 고치고 다시 실행하면 이미지가 새로 만들어집니다.

    pip install fonttools uharfbuzz
    python tools/build_assets.py

글자는 모두 윤곽선으로 바꿔 넣습니다. GitHub은 SVG 안에서 웹 폰트를 불러오지
못하게 막기 때문에, 이렇게 해야 어느 기기에서나 같은 모양으로 보입니다.
글꼴은 처음 실행할 때 tools/.fonts/ 에 내려받습니다(약 20MB, Git에는 올리지 않음).
수치나 수상을 바꾸면 README.md 안의 alt 문구도 같이 고쳐 주세요.
"""
from __future__ import annotations

import math
import urllib.request
from html import escape
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

# ============================================================
#  데이터: 여기만 고치면 이미지가 바뀝니다.
# ============================================================
NAME = "오현우"
SEAL = ("오현", "우인")
ROLE = "Java, Spring Boot 백엔드 개발자"
MOTTO = ("추측으로 고르지 않고,", "실험으로 검증한 뒤 선택합니다.")
FORM = [
    ("직무", "백엔드 개발자"),
    ("소속", "BNK시스템 SM사업2부"),
    ("담당", "BNK캐피탈 종합감사, 책무구조도 시스템"),
    ("기간", "2026.08 ~ 현재"),
]

# (측정 항목, 프로젝트, 개선 전, 개선 후, 방법 두 줄). 개선 전이 없으면 None
LEDGER = [
    ("지도 검색 API p95", "RumiClean", "16s", "562ms",
     ("화면 범위로 먼저 거르기, Projection,", "복합 인덱스 적용")),
    ("같은 예산으로 가능한 AI 호출", "StudyPot", "160회", "500회",
     ("권한과 주차 기준으로 필요한 데이터만", "골라 프롬프트 조립")),
    ("수집 파이프라인 데이터 손실률", "AtlasNetworks", "70%", "10%",
     ("Consumer 4대 병렬화, manual ack,", "실패 메시지는 DLQ로 분리")),
    ("80명 부하 테스트 중 5xx 오류", "말랑교실", None, "0건",
     ("평균 응답 5ms,", "4학급 40명까지 안정 동작 확인")),
]

# 연도별 (도장 글자 한두 줄, 상 이름, 대회, 프로젝트)
AWARDS = [
    ("2026", [
        (("최우수",), "최우수상", "SSAFY 관통 프로젝트", "StudyPot, 반 1등"),
        (("우수",), "우수상", "SSAFY 공통 프로젝트", "말랑교실"),
        (("성적", "우수"), "성적우수상", "SSAFY 1학기", "종합성적"),
    ]),
    ("2025", [
        (("우수",), "우수상", "Kakao × Goorm 시즌톤", "Wedit"),
        (("은상",), "은상", "HUFS Coding Festival", "2025.11"),
    ]),
    ("2024", [
        (("최우수",), "최우수상", "HufsThon 융합 해커톤", "소상공인 AI 입지 추천"),
        (("대상",), "대상", "멋쟁이사자처럼 12기", "미니프로젝트"),
        (("특별",), "특별상", "구름톤 유니브 단풍톤", "LottieFiles"),
    ]),
]

# 프로젝트 제목 옆에 찍는 도장
STAMPS = [("stamp-best", ("최우수",)), ("stamp-good", ("우수",))]

LINKS = [
    ("link-portfolio", "포트폴리오"),
    ("link-velog", "기술 블로그"),
    ("link-linkedin", "LinkedIn"),
    ("link-email", "이메일"),
]

# ============================================================
#  색: 포트폴리오(portfolio.ohw.co.kr)와 같은 장부 색
# ============================================================
LIGHT = dict(paper="#ffffff", ink="#0b1530", sub="#3d4a66", blue="#1f4fbf",
             rule="#9db4e6", red="#c8102e")
DARK = dict(paper="#0d1117", ink="#e9eefc", sub="#a9b6d3", blue="#8fb1ff",
            rule="#34477a", red="#ff6f80")

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
FONT_DIR = Path(__file__).resolve().parent / ".fonts"
CDN = "https://cdn.jsdelivr.net/npm/@expo-google-fonts"
FONT_FILES = {
    "serif": f"{CDN}/noto-serif-kr@0.4.4/900Black/NotoSerifKR_900Black.ttf",
    "sans": f"{CDN}/ibm-plex-sans-kr@0.4.1/400Regular/IBMPlexSansKR_400Regular.ttf",
    "bold": f"{CDN}/ibm-plex-sans-kr@0.4.1/700Bold/IBMPlexSansKR_700Bold.ttf",
}


class Font:
    """글자를 SVG 윤곽선으로 바꾼다."""

    def __init__(self, key: str, url: str):
        path = FONT_DIR / url.rsplit("/", 1)[-1]
        if not path.exists():
            FONT_DIR.mkdir(parents=True, exist_ok=True)
            print(f"글꼴 내려받는 중: {path.name}")
            urllib.request.urlretrieve(url, path)
        self.key = {"serif": "r", "sans": "n", "bold": "b"}[key]
        self.tt = TTFont(path)
        self.glyphs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.cmap = self.tt.getBestCmap()
        self.upem = self.tt["head"].unitsPerEm
        self.hb = hb.Font(hb.Face(path.read_bytes()))

    def shape(self, text: str, spacing: float = 0.0):
        missing = [c for c in text if ord(c) not in self.cmap]
        if missing:
            raise ValueError(f"글꼴에 없는 글자: {missing} ({text})")
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True})
        x, run = 0.0, []
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            run.append((info.codepoint, x + pos.x_offset))
            x += pos.x_advance + spacing * self.upem
        return run, x - spacing * self.upem

    def outline(self, gid: int) -> str:
        pen = SVGPathPen(self.glyphs, ntos=lambda v: str(round(v)))
        self.glyphs[self.order[gid]].draw(TransformPen(pen, (1, 0, 0, -1, 0, 0)))
        return pen.getCommands()


FONTS: dict[str, Font] = {}


def font(key: str) -> Font:
    if key not in FONTS:
        FONTS[key] = Font(key, FONT_FILES[key])
    return FONTS[key]


def n(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".")


class Svg:
    def __init__(self, w: float, h: float, title: str):
        self.w, self.h, self.title = w, h, title
        self.defs: dict[str, str] = {}
        self.body: list[str] = []
        self.css: list[str] = []

    def add(self, markup: str):
        self.body.append(markup)

    def width(self, s: str, face: str, size: float, spacing: float = 0.0) -> float:
        f = font(face)
        return f.shape(s, spacing)[1] * size / f.upem

    def text(self, x: float, y: float, s: str, face: str, size: float, cls: str,
             anchor: str = "start", spacing: float = 0.0, maxw: float | None = None) -> float:
        """maxw를 주면 칸보다 긴 글자를 칸에 맞게 줄인다."""
        f = font(face)
        run, adv = f.shape(s, spacing)
        k = size / f.upem
        if maxw and adv * k > maxw:
            print(f"  글자가 길어 {maxw / (adv * k):.0%}로 줄였습니다: {s}")
            k = maxw / adv
        w = adv * k
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        uses = []
        for gid, gx in run:
            gl = f"{f.key}{gid}"
            if gl not in self.defs:
                self.defs[gl] = f.outline(gid)
            if self.defs[gl]:
                uses.append(f'<use href="#{gl}"' + (f' x="{n(gx)}"' if gx else "") + "/>")
        self.add(f'<g class="{cls}" transform="translate({n(x)} {n(y)}) scale({k:.5f})">{"".join(uses)}</g>')
        return w

    def rect(self, x, y, w, h, cls):
        self.add(f'<rect class="{cls}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>')

    def hline(self, x1, x2, y, cls):
        self.add(f'<path class="{cls}" d="M{n(x1)} {n(y)}H{n(x2)}"/>')

    def save(self, name: str):
        used = "".join(f'<path id="{k}" d="{d}"/>' for k, d in self.defs.items() if d)
        title = escape(self.title)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{n(self.w)}" height="{n(self.h)}" '
               f'viewBox="0 0 {n(self.w)} {n(self.h)}" role="img" aria-label="{title}">'
               f'<title>{title}</title><style>{"".join(self.css)}</style>'
               f'<defs>{used}</defs>{"".join(self.body)}</svg>\n')
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        print(f"assets/{name}.svg  {len(svg.encode()) / 1024:.0f} KB")


def palette(c: dict) -> str:
    return (f'.paper{{fill:{c["paper"]}}}.ink{{fill:{c["ink"]}}}.sub{{fill:{c["sub"]}}}'
            f'.blue{{fill:{c["blue"]}}}.red{{fill:{c["red"]}}}'
            f'.rule{{fill:none;stroke:{c["rule"]};stroke-width:1}}'
            f'.head{{fill:none;stroke:{c["blue"]};stroke-width:2}}'
            f'.thin{{fill:none;stroke:{c["blue"]};stroke-width:1}}'
            f'.pen{{fill:none;stroke:{c["red"]};stroke-width:1.6;stroke-linecap:round}}'
            f'.ring{{fill:none;stroke:{c["red"]};stroke-width:2.4}}')


def themed_css(theme: str) -> str:
    """light / dark 는 고정색, auto 는 기기 설정을 따라간다(모바일용)."""
    if theme == "auto":
        return palette(LIGHT) + "@media (prefers-color-scheme:dark){" + palette(DARK) + "}"
    return palette(LIGHT if theme == "light" else DARK)


# 움직임은 두 곳뿐이다: 표지 도장, 원장의 정정선(빨간 두 줄).
# 멈춘 화면이나 인쇄물에서도 내용이 빠지지 않도록 숫자와 상 이름은 움직이지 않는다.
STAMP_MOTION = (
    "@media (prefers-reduced-motion:no-preference){"
    ".stamp{transform-box:fill-box;transform-origin:center;animation:stamp .26s cubic-bezier(.2,.9,.3,1) .6s backwards}}"
    "@keyframes stamp{from{opacity:0;transform:scale(1.9)}60%{opacity:1}}"
)
CUT_MOTION = (
    "@media (prefers-reduced-motion:no-preference){"
    ".cut{stroke-dasharray:1;animation:cut .32s ease-out backwards}}"
    "@keyframes cut{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
)


def guilloche(cx: float, cy: float, r: float, petals: int, copies: int, depth: float) -> tuple[str, str]:
    """지폐나 통장에 쓰는 보안 무늬. 물결 고리 하나를 조금씩 돌려 겹친다."""
    pts = []
    steps = petals * 12
    for i in range(steps + 1):
        t = 2 * math.pi * i / steps
        rr = r * (1 - depth + depth * math.cos(petals * t))
        pts.append((rr * math.cos(t), rr * math.sin(t)))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    m = len(pts) - 1
    for i in range(m):
        p0, p1, p2, p3 = pts[(i - 1) % m], pts[i], pts[i + 1], pts[(i + 2) % m]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    key = f"w{petals}-{int(r)}"
    step = 360 / petals / copies
    rings = "".join(f'<use href="#{key}" transform="rotate({n(step * i)})"/>' for i in range(copies))
    return f'<path id="{key}" d="{d}Z"/>', f'<g transform="translate({n(cx)} {n(cy)})">{rings}</g>'


def seal(s: Svg, cx: float, cy: float, r: float, lines, size: float, tilt: float):
    """빨간 도장. 글자는 한 줄 또는 두 줄."""
    s.add(f'<g transform="translate({n(cx)} {n(cy)}) rotate({n(tilt)})"><g class="stamp">')
    s.add(f'<circle class="ring" r="{n(r)}"/>')
    lh = size * 1.04
    top = -(len(lines) - 1) * lh / 2 + size * 0.36
    for i, line in enumerate(lines):
        s.text(0, top + i * lh, line, "serif", size, "red", "middle")
    s.add("</g></g>")


# ============================================================
#  그리기
# ============================================================
def cover(name: str, mobile: bool):
    w, h = (400, 452) if mobile else (880, 300)
    s = Svg(w, h, f"경력 원장 표지. {NAME}, {ROLE}. " + ", ".join(f"{k} {v}" for k, v in FORM))
    c = LIGHT
    s.css.append(palette(c) + STAMP_MOTION +
                 ".cloth{fill:#1f4fbf}.white{fill:#fff}.pale{fill:#e4ecff}"
                 ".frame{fill:none;stroke:#fff;stroke-opacity:.42}"
                 ".wave{fill:none;stroke:#fff;stroke-width:.7;stroke-opacity:.2}"
                 ".shade{fill:#163c94}")
    s.add(f'<clipPath id="book"><rect width="{w}" height="{h}" rx="8"/></clipPath><g clip-path="url(#book)">')
    s.rect(0, 0, w, h, "cloth")
    # 글자 뒤에서는 무늬를 옅게 한다
    fade = 'x1="0" y1="1" x2="0" y2="0"' if mobile else 'x1="0" y1="0" x2="1" y2="0"'
    s.add(f'<defs><linearGradient id="fade" {fade}><stop offset=".08" stop-color="#666"/>'
          f'<stop offset=".5" stop-color="#fff"/></linearGradient>'
          f'<mask id="soft"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask></defs><g mask="url(#soft)">')
    gx, gy, gr = (330, 30, 260) if mobile else (400, 300, 330)
    for petals, rr, depth in ((18, gr, .13), (12, gr * .66, .2), (8, gr * .36, .32)):
        d, g = guilloche(gx, gy, rr, petals, 9, depth)
        s.add(f'<defs>{d}</defs><g class="wave">{g}</g>')
    s.add("</g></g>")
    s.add(f'<rect class="frame" x="11.5" y="11.5" width="{w - 23}" height="{h - 23}" rx="3" stroke-width="1.5"/>'
          f'<rect class="frame" x="15.5" y="15.5" width="{w - 31}" height="{h - 31}" rx="1.5" stroke-width=".75"/>')

    if mobile:
        s.text(36, 116, NAME, "serif", 78, "white", spacing=-.03)
        s.text(38, 156, ROLE, "bold", 19, "white")
        for i, line in enumerate(MOTTO):
            s.text(38, 184 + i * 22, line, "sans", 15.5, "pale", maxw=324)
        lx, ly, lw, row, key = 32, 236, 336, 40, 52
    else:
        s.text(44, 148, NAME, "serif", 96, "white", spacing=-.03)
        s.text(47, 200, ROLE, "bold", 21, "white")
        s.text(47, 231, " ".join(MOTTO), "sans", 16.3, "pale", maxw=380)
        lx, ly, lw, row, key = 452, 48, 388, 44, 62

    pad = 18
    lh = row * len(FORM) + pad * 2 - 8
    s.rect(lx + 4, ly + 4, lw, lh, "shade")
    s.rect(lx, ly, lw, lh, "paper")
    s.hline(lx + pad, lx + lw - pad, ly + pad - 4, "head")
    for i, (k, v) in enumerate(FORM):
        by = ly + pad - 4 + row * i
        s.text(lx + pad, by + row / 2 + 5.5, k, "bold", 15 if mobile else 16, "blue")
        s.text(lx + pad + key, by + row / 2 + 5.5, v, "sans", 15 if mobile else 16.6, "ink",
               maxw=lw - pad * 2 - key)
        s.hline(lx + pad, lx + lw - pad, by + row, "rule")
    r = 28 if mobile else 31
    seal(s, lx + lw - r - 13, ly + lh - r - 1, r, SEAL, r * .61, -10)
    s.save(name)


def cut(s: Svg, x1: float, x2: float, y: float, delay: float | None = None):
    """장부의 정정 표시: 고치기 전 값에 빨간 줄 두 개를 긋는다."""
    for i, dy in enumerate((-2.2, 2.6)):
        move = "" if delay is None else f' pathLength="1" style="animation-delay:{n(delay + i * .08)}s"'
        s.add(f'<path class="pen{" cut" if move else ""}"{move} '
              f'd="M{n(x1 - 5)} {n(y + dy + .8)}L{n(x2 + 5)} {n(y + dy - .8)}"/>')


def ledger_alt() -> str:
    rows = [f"{proj} {item} {after}" if before is None else f"{proj} {item} {before}에서 {after}"
            for item, proj, before, after, _ in LEDGER]
    return "실적 원장. " + ", ".join(rows)


def ledger(name: str, theme: str):
    w, top, row = 880, 88, 74
    h = top + row * len(LEDGER) + 6
    s = Svg(w, h, ledger_alt())
    s.css.append(themed_css(theme) + CUT_MOTION)
    s.rect(0, 0, w, h, "paper")
    s.text(0, 34, "실적 원장", "serif", 28, "ink")
    note = "빨간 두 줄로 지운 값이 개선 전입니다"
    nw = s.width(note, "sans", 16)
    s.text(w, 33, note, "sans", 16, "sub", "end")
    cut(s, w - nw - 40, w - nw - 18, 28)
    s.hline(0, w, 53, "head")
    x_before, x_after, x_how = 418, 576, 618
    for x, label, anchor in ((0, "측정 항목", "start"), (x_before, "전", "end"),
                             (x_after, "후", "end"), (x_how, "어떻게", "start")):
        s.text(x, 76, label, "bold", 16, "blue", anchor)
    s.hline(0, w, top, "thin")
    for i, (item, proj, before, after, how) in enumerate(LEDGER):
        y = top + row * i
        t = .55 + i * .22
        s.text(0, y + 32, item, "bold", 18, "ink", maxw=x_before - 80)
        s.text(0, y + 56, proj, "sans", 16, "sub")
        if before:
            bw = s.width(before, "sans", 23)
            s.text(x_before, y + 45, before, "sans", 23, "sub", "end")
            cut(s, x_before - bw, x_before, y + 37, t)
        s.text(x_after, y + 49, after, "serif", 35, "blue", "end", spacing=-.01)
        for j, line in enumerate(how):
            s.text(x_how, y + 32 + j * 24, line, "sans", 16.3, "ink", maxw=w - x_how)
        s.hline(0, w, y + row, "rule")
    s.save(name)


def ledger_mobile(name: str):
    w, pad, top, row = 400, 6, 92, 132
    h = top + row * len(LEDGER) + 6
    s = Svg(w, h, ledger_alt())
    s.css.append(themed_css("auto") + CUT_MOTION)
    s.rect(0, 0, w, h, "paper")
    s.text(pad, 42, "실적 원장", "serif", 27, "ink")
    note = "빨간 두 줄로 지운 값이 개선 전입니다"
    cut(s, pad + 6, pad + 24, 68)
    s.text(pad + 38, 73, note, "sans", 15, "sub")
    s.hline(pad, w - pad, top, "head")
    for i, (item, proj, before, after, how) in enumerate(LEDGER):
        y = top + row * i
        t = .55 + i * .22
        s.text(pad, y + 30, item, "bold", 17.5, "ink")
        s.text(w - pad, y + 30, proj, "sans", 15, "sub", "end")
        x = pad
        if before:
            bw = s.text(x, y + 71, before, "sans", 24, "sub")
            cut(s, x, x + bw, y + 63, t)
            x += bw + 24
        s.text(x, y + 74, after, "serif", 37, "blue", spacing=-.01)
        for j, line in enumerate(how):
            s.text(pad, y + 99 + j * 20, line, "sans", 15, "ink", maxw=w - pad * 2)
        s.hline(pad, w - pad, y + row, "rule")
    s.save(name)


def awards_alt() -> str:
    return "수상 내역. " + ", ".join(f"{y} {prize} {name} {sub}".strip() for y, rows in AWARDS for _, prize, name, sub in rows)


TILTS = (-9, 6, -5, 8, -7, 5, -8, 7)  # 손으로 찍은 것처럼 조금씩 기울인다


def stamp_size(mark) -> float:
    return 18 if len(mark) == 2 else 21 if len(mark[0]) == 2 else 17.5


def awards(name: str, theme: str):
    w, row, left, cell = 880, 92, 100, 262
    h = row * len(AWARDS) + 4
    s = Svg(w, h, awards_alt())
    s.css.append(themed_css(theme))
    s.rect(0, 0, w, h, "paper")
    k = 0
    for r, (year, rows) in enumerate(AWARDS):
        y = row * r
        s.text(0, y + row / 2 + 10, year, "serif", 28, "blue")
        for c, (mark, _, title, sub) in enumerate(rows):
            x = left + cell * c
            seal(s, x + 33, y + row / 2, 31, mark, stamp_size(mark), TILTS[k % len(TILTS)])
            s.text(x + 76, y + row / 2 - 4, title, "bold", 16.6, "ink", maxw=cell - 84)
            s.text(x + 76, y + row / 2 + 20, sub, "sans", 16, "sub", maxw=cell - 84)
            k += 1
        s.hline(0, w, y + row, "rule")
    s.save(name)


def awards_mobile(name: str):
    w, pad, row, gap = 400, 6, 82, 46
    h = sum(gap + row * len(rows) for _, rows in AWARDS) + 14
    s = Svg(w, h, awards_alt())
    s.css.append(themed_css("auto"))
    s.rect(0, 0, w, h, "paper")
    y, k = 8, 0
    for year, rows in AWARDS:
        s.text(pad, y + 31, year, "serif", 25, "blue")
        s.hline(pad, w - pad, y + gap - 4, "head")
        y += gap
        for mark, _, title, sub in rows:
            seal(s, pad + 32, y + row / 2 - 2, 29, mark, stamp_size(mark) * .94, TILTS[k % len(TILTS)])
            s.text(pad + 80, y + 36, title, "bold", 17, "ink", maxw=w - pad * 2 - 80)
            s.text(pad + 80, y + 59, sub, "sans", 15, "sub", maxw=w - pad * 2 - 80)
            s.hline(pad, w - pad, y + row - 4, "rule")
            y += row
            k += 1
    s.save(name)


def link(name: str, label: str):
    """견출지 모양 링크 버튼. 밝은 화면과 어두운 화면에 같은 파일을 쓴다."""
    h, pad = 40, 20
    probe = Svg(0, 0, "")
    w = round(probe.width(label, "bold", 16) + pad * 2)
    s = Svg(w, h, label)
    s.css.append(palette(LIGHT))
    s.add(f'<rect class="paper" x="1" y="1" width="{w - 2}" height="{h - 2}" rx="2.4"/>'
          f'<rect class="head" x="1" y="1" width="{w - 2}" height="{h - 2}" rx="2.4"/>'
          f'<rect class="thin" x="4.5" y="4.5" width="{w - 9}" height="{h - 9}" rx="1"/>')
    s.text(w / 2, 25.7, label, "bold", 16, "blue", "middle")
    s.save(name)


def stamp(name: str, mark, theme: str):
    red = (LIGHT if theme == "light" else DARK)["red"]
    s = Svg(72, 72, "".join(mark) + "상")
    s.css.append(f".red{{fill:{red}}}.ring{{fill:none;stroke:{red};stroke-width:2.4}}")
    seal(s, 36, 36, 31, mark, stamp_size(mark), -9)
    s.save(name)


def main():
    cover("cover", mobile=False)
    cover("cover-mobile", mobile=True)
    for theme in ("light", "dark"):
        ledger(f"ledger-{theme}", theme)
        awards(f"awards-{theme}", theme)
        for name, mark in STAMPS:
            stamp(f"{name}-{theme}", mark, theme)
    ledger_mobile("ledger-mobile")
    awards_mobile("awards-mobile")
    for name, label in LINKS:
        link(name, label)


if __name__ == "__main__":
    main()
