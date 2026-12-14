# 요약 카드(1080x1350)와 주간 모음(00-overview.png) 생성
# 사용: python3 cards.py posts_YYYYMMDD.py ../YYYY-MM-DD [tmpdir] && node shot.js [tmpdir]/jobs.json
import sys, html, importlib.util, pathlib, base64
src, outdir = sys.argv[1], pathlib.Path(sys.argv[2])
spec = importlib.util.spec_from_file_location("p", src); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
FONT = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap" rel="stylesheet">'
CSS = """*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:'Noto Sans KR';background:#F5F2EB;display:flex;flex-direction:column}
.top{background:#2F5D3A;color:#fff;padding:70px 70px 60px}.tag{display:inline-block;background:#C9EE8F;color:#1E3A24;font-weight:900;font-size:30px;padding:12px 26px;border-radius:40px}
h1{font-size:62px;font-weight:900;line-height:1.3;margin:34px 0 26px;word-break:keep-all}.herb{font-size:30px;opacity:.9}
.list{flex:1;padding:60px 70px}.row{display:flex;gap:30px;margin-bottom:46px;align-items:flex-start}.n{flex:none;width:64px;height:64px;border-radius:50%;background:#2F5D3A;color:#fff;font-weight:900;font-size:30px;display:flex;align-items:center;justify-content:center}
.t{font-size:36px;line-height:1.55;color:#333;word-break:keep-all;padding-top:4px}.foot{background:#2F5D3A;color:#fff;text-align:center;font-size:30px;font-weight:700;padding:38px}"""
def card(p):
    rows = "".join(f'<div class="row"><div class="n">{i}</div><div class="t">{html.escape(s)}</div></div>' for i, s in enumerate(p['card_steps'], 1))
    return f"""<html><head>{FONT}<style>{CSS}</style></head><body><div class="top"><span class="tag">#{html.escape(p['tag'])}</span>
<h1>{html.escape(p['card_title'])}</h1><div class="herb">🌿 {html.escape(p['herb'])}</div></div><div class="list">{rows}</div>
<div class="foot">충남 예산 맨발의농부 · 당일 수확 생허브</div></body></html>"""
def overview(P):
    cells = ""
    for p in P:
        b64 = base64.b64encode((outdir/"photos"/p['photos'][0][0]).read_bytes()).decode()
        cells += f'<div class="c"><img src="data:image/jpeg;base64,{b64}"><div class="cap"><b>{p["slug"][:2]}</b> {html.escape(p["card_title"])}</div></div>'
    return f"""<html><head>{FONT}<style>*{{margin:0;box-sizing:border-box}}body{{width:1600px;font-family:'Noto Sans KR';background:#F5F2EB;padding:40px}}
h1{{font-size:44px;color:#2F5D3A;margin-bottom:30px}}.g{{display:grid;grid-template-columns:repeat(5,1fr);gap:20px}}.c{{background:#fff;border-radius:14px;overflow:hidden}}
img{{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}}.cap{{padding:12px 14px;font-size:20px;line-height:1.4;word-break:keep-all;min-height:86px}}b{{color:#2F5D3A}}</style></head>
<body><h1>이번 주 허브 소식글 {len(P)}편 · {outdir.name}</h1><div class="g">{cells}</div></body></html>"""
import json
tmp = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else "/tmp/cards"); tmp.mkdir(parents=True, exist_ok=True)
jobs = []
for p in m.P:
    (tmp/f"{p['slug']}.html").write_text(card(p), encoding="utf-8"); jobs.append([str(tmp/f"{p['slug']}.html"), str((outdir/f"{p['slug']}.png").resolve()), 1080, 1350, False])
(tmp/"00-overview.html").write_text(overview(m.P), encoding="utf-8"); jobs.append([str(tmp/"00-overview.html"), str((outdir/"00-overview.png").resolve()), 1600, 900, True])
(tmp/"jobs.json").write_text(json.dumps(jobs)); print("node shot.js", tmp/"jobs.json")
