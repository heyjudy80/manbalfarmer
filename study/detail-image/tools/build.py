# 상품별 상세페이지 FAQ 이미지용 HTML 생성
import re, pathlib
base = pathlib.Path(__file__).resolve().parent.parent
src = (base/'faq-catnip.html').read_text(encoding='utf-8')
head = src[:src.index('<div class="wrap">')]
foot = src[src.index('<div class="foot">'):]
cards = re.findall(r'  <div class="card">.*?\n  </div>\n(?=  <div class="card">|</div>\n<div class="foot">)', src, re.S)
c = {i+1: x for i, x in enumerate(cards)}  # 1..7

RT = '<div><h3>{t}</h3><ol><li>밀폐용기에 키친타월 깔기</li><li>분무기로 살짝 적시기</li><li>자른 면에도 살짝 분무<br>(흥건하지 않게)</li><li>냉장 보관, 마르면 재분무</li></ol></div>'
MINT = '<div><h3>{t}</h3><ol><li><b>구멍 없는 봉지</b>로 옮겨 담기<br><span style="font-size:17px;color:#6b776d">(배송 봉지는 숨구멍이 있어요)</span></li><li>분무기로 물을 살짝</li><li>냉장 보관, 중간중간 재분무</li></ol></div>'
JAS = '<div><h3>{t}</h3><ol><li>보내 드린 <b>플라스틱 용기 그대로</b> 사용</li><li>잎이 마르지 않게 가끔 살짝 분무</li></ol></div>'

def storage(boxes, days=True, warn=True):
    n = '<b>5</b>'
    big = ('<p class="a" style="display:flex;align-items:center;gap:24px"><span class="big">7~14<small>일</small></span>'
           '<span>냉장 보관 시 보통 이 정도 사용하세요.<br>(보관 방법과 환경에 따라 달라요)</span></p>') if days else ''
    cols = '1fr 1fr' if len(boxes) > 1 else '1fr'
    return (f'  <div class="card">\n    <div class="q">{n}얼마나, 어떻게 보관하나요?</div>\n    {big}\n'
            f'    <div class="keep" style="grid-template-columns:{cols}">{"".join(boxes)}</div>\n'
            + ('    <div class="warn">냉동 보관은 안 돼요!</div>\n' if warn else '') + '  </div>\n')

SMUDGE = ('  <div class="card">\n    <div class="q"><b>5</b>받으면 어떻게 쓰나요?</div>\n'
          '    <p class="a">맨발의농부 스머지스틱은 <strong>말리지 않은 생잎으로 만들어</strong> 보내 드려요.<br>'
          '받으신 뒤 <strong>그대로 쓰셔도 되고, 말려서 쓰셔도 돼요.</strong></p>\n  </div>\n')

def renum(card, k):
    return re.sub(r'<b>\d</b>', f'<b>{k}</b>', card, count=1)

def page(parts):
    body = ''.join(renum(p, i+1) for i, p in enumerate(parts))
    return head + '<div class="wrap">\n' + body + '</div>\n' + foot

V = {
 'faq-mint':     [c[1], c[2], c[3], c[4], storage([MINT.format(t='애플민트 · 스피아민트')]), c[6]],
 'faq-catnip':   [c[1], c[2], c[3], c[4], storage([MINT.format(t='캣닢')]), c[6], c[7]],
 'faq-rosemary-thyme': [c[1], c[2], c[3], c[4], storage([RT.format(t='로즈마리 · 커먼타임 · 레몬타임')]), c[6]],
 'faq-jasmine':  [c[1], c[2], c[3], c[4], storage([JAS.format(t='학자스민')]), c[6]],
 'faq-smudge':   [c[1], c[2], c[3], c[4], SMUDGE, c[6]],
}
for name, parts in V.items():
    (base/f'{name}.html').write_text(page(parts), encoding='utf-8')
    print(name)
