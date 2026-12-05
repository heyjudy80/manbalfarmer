import sys, importlib.util, pathlib, html
src, outdir = sys.argv[1], pathlib.Path(sys.argv[2])
spec = importlib.util.spec_from_file_location("p", src); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
outdir.mkdir(parents=True, exist_ok=True)
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:'Noto Sans KR';word-break:keep-all;background:#f7f4ec;color:#26392b}
.top{background:#2f5d3a;color:#fff;padding:70px 70px 60px}.tag{display:inline-block;background:#c8f08f;color:#1e3f27;font-weight:900;font-size:30px;padding:8px 22px;border-radius:30px}
h1{font-size:60px;line-height:1.3;font-weight:900;margin-top:26px}.herb{margin-top:18px;font-size:30px;color:#dfeedd}
ol{list-style:none;padding:54px 70px 0;counter-reset:s}li{counter-increment:s;display:flex;gap:26px;align-items:flex-start;font-size:36px;line-height:1.5;margin-bottom:34px}
li::before{content:counter(s);flex:none;width:64px;height:64px;border-radius:50%;background:#2f5d3a;color:#fff;font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center;margin-top:2px}
.foot{position:absolute;left:0;right:0;bottom:0;background:#2f5d3a;color:#fff;text-align:center;padding:30px;font-size:30px;font-weight:700}"""
pages=[]
for p in m.P:
    s=[x for x in p['steps']]
    shorten=lambda t: t if len(t)<=48 else t[:46]+'…'
    body="".join(f"<li>{html.escape(x)}</li>" for x in s)
    h=f"""<!doctype html><html><head><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;900&display=swap" rel=stylesheet><style>{CSS}</style></head><body style="position:relative">
<div class=top><span class=tag>#{html.escape(p['tag'])}</span><h1>{html.escape(p['title'])}</h1><div class=herb>🌿 {html.escape(p['herb'])}</div></div><ol>{body}</ol><div class=foot>충남 예산 맨발의농부 · 당일 수확 생허브</div></body></html>"""
    (outdir/f"{p['slug']}.html").write_text(h,encoding='utf-8')
    src_md="\n".join(f"- [{a}]({b})" if b else f"- {a}" for a,b in p['sources'])
    md=f"""---
title: "{p['title']}"
date: 2026-12-07
tags: [{p['tag']}, {p['herb']}, 맨발의농부]
thumbnail: {p['slug']}.png
status: 사장님 확인 대기
---

# {p['title']}

{p['lead']}

![{p['title']}]({p['slug']}.png)

## 이렇게 해 보세요
""" + "\n".join(f"{i}. {x}" for i,x in enumerate(p['steps'],1)) + f"""

> 💡 {p['tip']}

## 맨발의농부 {p['herb']}
충남 예산 무농약 인증 농장에서 평일 낮 12시 전 주문은 그날 수확해 당일 발송합니다. [{m.STORE} 바로가기](스마트스토어_링크)

---
참고한 자료 (내용을 우리말로 다시 정리했습니다. 사진은 직접 만든 정보 카드입니다):
{src_md}
"""
    (outdir/f"{p['slug']}.md").write_text(md,encoding='utf-8'); pages.append(p['slug'])
print("\n".join(pages))
