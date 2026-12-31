#!/usr/bin/env python3
"""프로필 맨 위 그림(assets/banner.svg)을 만든다.  실행: python3 tools/banner.py
그림 부품은 이력서 저장소(sihhub.github.io)의 tools/covers.py 와 같다. 글자는 그림에 넣지 않고 README 본문에 쓴다."""
import os
W, B, BD, SK = "#FFFFFF", "#2F7BF6", "#1B4FB8", "#BFD8FF"
INK, G1, G2, G3 = "#1F2A3D", "#E9EEF5", "#CBD5E3", "#8B9AB0"
GR, GRL, RD, RDL, YE, YEL, PU, PUL, MT, OR = "#1FB57A", "#CFF3E3", "#F0565B", "#FFDCDD", "#FFC53D", "#FFF0C7", "#7A5CF5", "#E3DCFF", "#19B8B0", "#FF8A3D"
def R(x, y, w, h, r=12, f=W, e=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
def O(x, y, r, f=W, e=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def P(d, s=INK, w=6, f="none", e=""): return f'<path d="{d}" stroke="{s}" stroke-width="{w}" fill="{f}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def S(d, f=W, e=""): return f'<path d="{d}" fill="{f}" {e}/>'
def g(*a, t="", s=False, e=""): return f'<g{f" transform=%s" % chr(34)+t+chr(34) if t else ""}{" filter=%surl(#s)%s" % (chr(34),chr(34)) if s else ""} {e}>{"".join(a)}</g>'
def L(x, y, w, f=G2, h=8): return R(x, y, w, h, h/2, f)
def LS(x, y, ws, f=G2, gap=20, h=8): return "".join(L(x, y+i*gap, w, f, h) for i, w in enumerate(ws))
def card(x, y, w, h, *a, r=16, f=W): return g(R(x, y, w, h, r, f), *a, s=True)
def phone(x, y, w, h, *a): return g(R(x, y, w, h, 24, INK), R(x+7, y+7, w-14, h-14, 18, "#F4F7FB"), R(x+w/2-16, y+14, 32, 6, 3, INK), *a, s=True)
def bub(x, y, w, h=26, f=W, me=False):
    tx = x+w-10 if me else x+10
    return R(x, y, w, h, 13, f)+S(f"M{tx-7} {y+h-8}h14l{4 if me else -4} 15z" if me else f"M{tx-7} {y+h-8}h14l-18 15z", f)
def win(x, y, w, h, *a, bar=G1): return g(R(x, y, w, h, 14), S(f"M{x} {y+28}v-14a14 14 0 0 1 14-14h{w-28}a14 14 0 0 1 14 14v14z", bar), O(x+17, y+14, 4, RD), O(x+31, y+14, 4, YE), O(x+45, y+14, 4, GR), *a, s=True)
def ok(x, y, r=16, f=GR): return O(x, y, r, f)+P(f"M{x-r*.42} {y+r*.04}l{r*.3} {r*.32}l{r*.56} {-r*.62}", W, r*.24)
def ar(x1, y, x2, s=W, w=7): d = 11 if x2 > x1 else -11; return P(f"M{x1} {y}H{x2}M{x2-d} {y-11}L{x2} {y}L{x2-d} {y+11}", s, w)
def cloud(x, y, s=1, f=W): return g(S("M-52 30a28 28 0 0 1 -2 -56a40 40 0 0 1 76 -12a33 33 0 0 1 34 68z", f), t=f"translate({x} {y}) scale({s})", s=True)
def spark(x, y, s=1, f=YE): return S(f"M{x} {y-14*s}Q{x+2*s} {y-2*s} {x+14*s} {y}Q{x+2*s} {y+2*s} {x} {y+14*s}Q{x-2*s} {y+2*s} {x-14*s} {y}Q{x-2*s} {y-2*s} {x} {y-14*s}z", f)
A = [
    O(1040, 20, 220, W, 'opacity=".22"'), O(120, 300, 170, W, 'opacity=".22"'),
    # 웹
    win(110, 62, 380, 214, R(130, 112, 78, 144, 9, "#EAF2FF"), LS(142, 132, [52, 38, 48, 30], SK, 26), R(224, 112, 246, 62, 9, B), L(242, 132, 130), L(242, 150, 80, SK), R(224, 188, 116, 68, 9, YEL), S("M270 238v-32l30 16z", OR), R(354, 188, 116, 68, 9, GRL), ok(412, 222, 19)),
    # 앱
    phone(546, 40, 128, 252, bub(564, 84, 76, f=SK), bub(578, 128, 78, f=B, me=True), bub(564, 172, 64, f=SK), bub(598, 212, 58, f=B, me=True), R(564, 252, 92, 24, 12, W)),
    # 서버
    cloud(908, 106, 1.25), P("M908 144V196M908 196H796V212M908 196V212M908 196H1020V212", B, 5),
    *[g(R(x-46, 212, 92, 54, 11), O(x-24, 239, 8, c), L(x-8, 235, 38), s=True) for x, c in ((796, OR), (908, GR), (1020, PU))],
    L(884, 98, 48, SK), L(884, 116, 32, SK),
    ar(502, 168, 536, B, 6), ar(690, 168, 726, B, 6),
    spark(1106, 92, 1.4), spark(62, 78, 1.1, PU),
]
HEAD = '<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#E3F0FF"/><stop offset="1" stop-color="#C4DEFF"/></linearGradient><clipPath id="c"><rect width="1200" height="330" rx="24"/></clipPath><filter id="s" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="7" stdDeviation="8" flood-color="#0B1E45" flood-opacity=".2"/></filter></defs>'
if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets/banner.svg")
    open(out, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 330" width="1200" height="330">{HEAD}<g clip-path="url(#c)"><rect width="1200" height="330" fill="url(#b)"/>{"".join(A)}</g></svg>\n')
