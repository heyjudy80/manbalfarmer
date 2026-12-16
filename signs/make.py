import sys
PIN = '''<svg viewBox="0 0 20 60" class="pin"><path d="M10 0C6 0 5 4 5.5 8 6 12 7.5 14 7 18 6.5 22 2 28 2 38 2 50 5 58 7 60H13C15 58 18 50 18 38 18 28 13.5 22 13 18 12.5 14 14 12 14.5 8 15 4 14 0 10 0Z" fill="#fff"/><rect x="6.6" y="14.5" width="6.8" height="1.8" fill="ACC"/><rect x="6.9" y="18" width="6.2" height="1.8" fill="ACC"/></svg>'''
BALL = '<circle cx="{x}" cy="{y}" r="9.5" fill="DARK"/><circle cx="{a}" cy="{b}" r="1.4" fill="#fff"/><circle cx="{c}" cy="{d}" r="1.4" fill="#fff"/><circle cx="{e}" cy="{f}" r="1.4" fill="#fff"/>'
def ball(x,y): return BALL.format(x=x,y=y,a=x-2.6,b=y-3.6,c=x+1.4,d=y-4.6,e=x-0.6,f=y-0.8)
MAN = '''<circle cx="50" cy="15" r="9"/>
<path d="M39 28h22a6 6 0 0 1 6 6v26H33V34a6 6 0 0 1 6-6z"/>
<rect x="25.5" y="29" width="6.5" height="30" rx="3.25"/><rect x="68" y="29" width="6.5" height="26" rx="3.25"/>
<rect x="38" y="58" width="10" height="36" rx="5"/><rect x="52" y="58" width="10" height="36" rx="5"/>''' + ball(71.2,63)
WOMAN = '''<circle cx="50" cy="15" r="9"/>
<path d="M42 28h16q5 0 6 5l9 33H27l9-33q1-5 6-5z"/>
<rect x="25" y="29" width="6.5" height="28" rx="3.25" transform="rotate(8 28 29)"/><rect x="68.5" y="29" width="6.5" height="24" rx="3.25" transform="rotate(-8 72 29)"/>
<rect x="40" y="64" width="8.5" height="30" rx="4.25"/><rect x="51.5" y="64" width="8.5" height="30" rx="4.25"/>''' + ball(73.8,61)
V = {
 'men':  dict(ko='남성 탈의실', en="MEN'S LOCKER ROOM", c='#1f5aa6', dark='#12355f', soft='#e8f0fa', acc='#f3b229', fig=MAN),
 'women':dict(ko='여성 탈의실', en="WOMEN'S LOCKER ROOM", c='#d8436f', dark='#8e1f43', soft='#fcebf0', acc='#f3b229', fig=WOMAN),
}
TPL = '''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{ko}</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;900&family=Montserrat:wght@600;800&display=block" rel="stylesheet">
<style>
@page{{size:A4;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:210mm;height:297mm;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#fff}}
.page{{width:210mm;height:297mm;padding:11mm}}
.card{{height:100%;border:2.2mm solid {c};border-radius:9mm;overflow:hidden;display:flex;flex-direction:column}}
.top{{background:{c};height:158mm;position:relative;display:flex;flex-direction:column;align-items:center}}
.brand{{margin-top:11mm;display:flex;align-items:center;gap:4mm;color:#fff;font-family:Montserrat,sans-serif;font-weight:800;font-size:21px;letter-spacing:.22em}}
.brand i{{display:block;width:16mm;height:1.2mm;border-radius:1mm;background:{acc}}}
.badge{{margin-top:9mm;width:108mm;height:108mm;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 3.5mm rgba(255,255,255,.28)}}
.badge svg.fig{{width:80mm;height:80mm;fill:{dark}}}
.pins{{position:absolute;bottom:9mm;right:14mm;display:flex;gap:1.6mm;align-items:flex-end}}
.pins .pin{{width:7mm;height:21mm}} .pins .pin:nth-child(2){{width:8.5mm;height:25.5mm}}
.dots{{position:absolute;bottom:13mm;left:16mm;display:flex;gap:3mm}}
.dots span{{width:4mm;height:4mm;border-radius:50%;background:{acc}}} .dots span:nth-child(2){{background:#fff}}
.bottom{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:#fff}}
h1{{font-family:'Noto Sans KR',sans-serif;font-weight:900;font-size:104px;letter-spacing:.04em;color:{dark};line-height:1.05}}
.rule{{display:flex;align-items:center;gap:4mm;margin:6mm 0 5mm}}
.rule i{{width:30mm;height:1.3mm;border-radius:1mm;background:{c}}} .rule b{{width:3.4mm;height:3.4mm;background:{acc};transform:rotate(45deg)}}
.en{{font-family:Montserrat,sans-serif;font-weight:800;font-size:30px;letter-spacing:.12em;color:{c}}}
.sub{{margin-top:2.5mm;font-family:Montserrat,sans-serif;font-weight:600;font-size:17px;letter-spacing:.3em;color:{dark}}}
</style></head><body><div class="page"><div class="card">
<div class="top">
 <div class="brand"><i></i>ONE'S WAY BOWL<i></i></div>
 <div class="badge"><svg class="fig" viewBox="0 0 100 100">{fig}</svg></div>
 <div class="dots"><span></span><span></span><span></span></div>
 <div class="pins">{pin}{pin}{pin}</div>
</div>
<div class="bottom">
 <h1>{ko}</h1>
 <div class="rule"><i></i><b></b><i></i></div>
 <div class="en">{en}</div>
 <div class="sub">CHANGING ROOM</div>
</div></div></div></body></html>'''
for k,v in V.items():
    pin = PIN.replace('ACC', v['c'])
    fig = v['fig'].replace('DARK', v['acc'])
    open(f'/home/user/manbalfarmer/signs/{k}.html','w').write(TPL.format(pin=pin, **{**v,'fig':fig}))
