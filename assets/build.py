"""프로필 그림(밝은 모드·어두운 모드 두 벌)을 만듦.  python3 assets/build.py
글을 바꾸려면 아래 HERO·CARDS 를 고치고 다시 실행. 움직임이 멈춘 환경에서도 완성된 모습으로 보이게 그림
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent
FONT = "-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Segoe UI','Malgun Gothic','Noto Sans KR',sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
W = 840

THEMES = {
    "light": dict(bg="#f5f6f8", line="#d9dde4", ink="#14171c", body="#4b535f", mute="#6b7480", accent="#2f6bde", dot="#1f9d63"),
    "dark": dict(bg="#12161d", line="#2a313c", ink="#f1f4f8", body="#b3bcc8", mute="#8c96a4", accent="#7aa7ff", dot="#4fd394"),
}

HERO = dict(
    label="BACKEND ENGINEER",
    lines=["만들고, 배포하고,", "계속 운영합니다."],
    path=["Client", "Nginx", "Spring", "MariaDB"],
)


def text(x, y, value, size, fill, weight=400, spacing=0, family=FONT, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'letter-spacing="{spacing}" fill="{fill}" text-anchor="{anchor}">{escape(value)}</text>')


def frame(height, title, t, body, style=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
<style>{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect x=".5" y=".5" width="{W - 1}" height="{height - 1}" rx="24" fill="{t['bg']}" stroke="{t['line']}"/>
{body}
</svg>
'''


def hero(t):
    y = 338
    xs = [64, 300, 536, 776]
    parts = [text(56, 78, HERO["label"], 17, t["mute"], 600, 3.4)]
    for i, line in enumerate(HERO["lines"]):
        parts.append(text(52, 160 + i * 76, line, 64, t["ink"], 700, -3))
    # 요청 하나가 DB 까지 갔다 돌아오는 길. 운영 중인 두 서비스의 실제 구성
    parts.append(f'<path d="M{xs[0]} {y}H{xs[-1]}" stroke="{t["line"]}" stroke-width="2"/>')
    for x, name in zip(xs, HERO["path"]):
        anchor = "start" if x == xs[0] else "end" if x == xs[-1] else "middle"
        shift = -8 if anchor == "start" else 8 if anchor == "end" else 0
        parts.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{t["bg"]}" stroke="{t["ink"]}" stroke-width="2.5"/>')
        parts.append(text(x + shift, y + 38, name, 19, t["body"], 500, 0, anchor=anchor))
    parts.append(f'<circle class="go" cx="{xs[-1]}" cy="{y}" r="5" fill="{t["accent"]}"/>')
    back = xs[0] - xs[-1]
    style = (f".go{{animation:go 5.2s cubic-bezier(.6,0,.3,1) infinite}}"
             f"@keyframes go{{0%,100%{{transform:translateX(0)}}45%,55%{{transform:translateX({back}px)}}}}")
    return frame(410, "yvescobain, 백엔드 엔지니어. 만들고, 배포하고, 계속 운영합니다.", t, "\n".join(parts), style)


def road(t):
    """오도로그의 주행선. 지나온 길, 지금, 다음 정비"""
    y, now = 268, 250
    parts = [f'<path d="M56 {y}H{now}" stroke="{t["ink"]}" stroke-width="5" stroke-linecap="round"/>',
             f'<path d="M{now} {y}H784" stroke="{t["line"]}" stroke-width="2"/>']
    for x in range(296, 784, 46):
        parts.append(f'<path d="M{x} {y}v8" stroke="{t["line"]}" stroke-width="2"/>')
    parts.append(f'<path class="needle" d="M{now} {y - 17}v34" stroke="{t["ink"]}" stroke-width="4" stroke-linecap="round"/>')
    for x, name in ((342, "엔진오일"), (526, "타이어"), (680, "배터리")):
        parts.append(f'<path d="M{x} {y - 44}V{y}" stroke="{t["mute"]}" stroke-width="1.5"/>')
        parts.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{t["bg"]}" stroke="{t["ink"]}" stroke-width="2.5"/>')
        parts.append(text(x + 10, y - 30, name, 18, t["body"], 500))
    return parts, ".needle{animation:n 4s ease-in-out infinite}@keyframes n{0%,100%{transform:translateX(0)}50%{transform:translateX(7px)}}"


def week(t):
    """방송 일정표. 한 주의 칸, 방송 중인 날 하나"""
    parts = []
    live = 4
    heights = [0, 34, 0, 46, 58, 28, 50]
    for i, day in enumerate("월화수목금토일"):
        x = 56 + i * 104.6
        parts.append(f'<path d="M{x} 280h92" stroke="{t["line"]}" stroke-width="2"/>')
        if heights[i]:
            fill = t["accent"] if i == live else t["line"]
            cls = ' class="live"' if i == live else ""
            parts.append(f'<rect{cls} x="{x}" y="{274 - heights[i]}" width="92" height="{heights[i]}" rx="8" fill="{fill}"/>')
        parts.append(text(x + 46, 304, day, 17, t["ink"] if i == live else t["mute"], 600 if i == live else 400, anchor="middle"))
    return parts, ".live{animation:l 3.2s ease-in-out infinite}@keyframes l{0%,100%{opacity:1}50%{opacity:.62}}"


CARDS = {
    "odolog": ("OdoLog", "odolog.dev", "정비와 주유를 적으면 다음 정비와 연비를 계산하는 앱", road),
    "yeti": ("YETI-125", "yeti-125.com", "방송 상태, 클립, 일정을 모아 보는 팬 아카이브", week),
}


def card(name, url, line, art, t):
    parts = [text(54, 86, name, 46, t["ink"], 700, -1.6),
             f'<circle cx="{W - 64}" cy="70" r="6" fill="{t["dot"]}"/>',
             text(W - 80, 77, url, 20, t["body"], 500, 0, MONO, "end"),
             text(56, 132, line, 24, t["body"], 400, -0.4)]
    drawing, style = art(t)
    return frame(334, f"{name}. {line}. {url} 에서 운영 중", t, "\n".join(parts + drawing), style)


for theme, colors in THEMES.items():
    (OUT / f"hero-{theme}.svg").write_text(hero(colors), encoding="utf-8")
    for key, (name, url, line, art) in CARDS.items():
        (OUT / f"{key}-{theme}.svg").write_text(card(name, url, line, art, colors), encoding="utf-8")
