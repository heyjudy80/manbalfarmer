import os
OUT='/home/user/manbalfarmer/signs/drafts'
G = {
 'men':  dict(ko1='남성', ko='남성 탈의실', en="MEN'S LOCKER ROOM", c='#1f5aa6', dark='#12355f', soft='#e6eef9', acc='#f3b229'),
 'women':dict(ko1='여성', ko='여성 탈의실', en="WOMEN'S LOCKER ROOM", c='#d8436f', dark='#8e1f43', soft='#fce8ee', acc='#f3b229'),
}
FONTS='<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;900&family=Montserrat:wght@600;800&family=Gowun+Batang:wght@700&family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Jua&display=block" rel="stylesheet">'
BASE='@page{size:A4;margin:0}*{margin:0;padding:0;box-sizing:border-box}html,body{width:210mm;height:297mm;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#fff}.page{width:210mm;height:297mm;padding:11mm}'
def pin(fill, stripe, w=8, h=24):
    return f'<svg viewBox="0 0 20 60" width="{w}mm" height="{h}mm"><path d="M10 0C6 0 5 4 5.5 8 6 12 7.5 14 7 18 6.5 22 2 28 2 38 2 50 5 58 7 60H13C15 58 18 50 18 38 18 28 13.5 22 13 18 12.5 14 14 12 14.5 8 15 4 14 0 10 0Z" fill="{fill}"/><rect x="6.6" y="14.5" width="6.8" height="1.8" fill="{stripe}"/><rect x="6.9" y="18" width="6.2" height="1.8" fill="{stripe}"/></svg>'
def ball(x,y,r,fill,hole='#fff'):
    k=r/10
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'+''.join(f'<circle cx="{x+dx*k}" cy="{y+dy*k}" r="{1.5*k}" fill="{hole}"/>' for dx,dy in [(-2.6,-3.8),(1.6,-4.8),(-0.4,-0.8)])

# ---------- A: line art ----------
POSE = [("M53 66 L41 84 L24 97 L17 99",9),("M53 66 L70 80 L75 99 L86 99",9),("M69 39 L54 66",14),
        ("M66 42 L49 49 L35 42",7.5),("M70 43 L83 53 L95 56",7.5)]
def lineart(v,gender):
    dark=v['dark']; s=''
    for d,w in POSE: s+=f'<path d="{d}" fill="none" stroke="{dark}" stroke-width="{w+2.6}" stroke-linecap="round" stroke-linejoin="round"/>'
    s+=f'<circle cx="76" cy="26" r="10.8" fill="{dark}"/>'
    if gender=='women': s+=f'<path d="M69 21 Q64 31 53 33 Q59 28 58.5 22 Q58.5 15 66 14.5 Z" fill="{dark}"/>'
    for d,w in POSE: s+=f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    s+='<circle cx="76" cy="26" r="9.5" fill="#fff"/>'
    if gender=='men': s+=f'<path d="M66.6 24 Q68 15.5 77 16 Q84.5 16.8 85.6 24 Q80 19.5 73 21 Q69 22 66.6 24Z" fill="{dark}"/>'
    else: s+=f'<path d="M66.6 24 Q68 15.5 77 16 Q84.5 16.8 85.6 24 Q79 18.5 70 22Z" fill="{dark}"/>'
    s+=f'<line x1="14" y1="104" x2="106" y2="104" stroke="{v["c"]}" stroke-width="1.3" stroke-linecap="round"/>'
    s+=ball(27,37,10.5,v['acc'],'#fff').replace('/>',f' stroke="{dark}" stroke-width="1.3"/>',1)
    for i,x in enumerate([96,104,112]):
        pass
    svg=f'<svg viewBox="8 6 104 104" class="fig">{s}</svg>'
    css=BASE+f'''.card{{height:100%;border:1.2mm solid {dark};padding:3mm}}.in{{height:100%;border:.5mm solid {v['c']};display:flex;flex-direction:column;align-items:center}}
.brand{{margin-top:16mm;font-family:'Cormorant Garamond',serif;font-weight:700;font-size:22px;letter-spacing:.35em;color:{dark}}}
.brand small{{display:block;text-align:center;font-style:italic;font-weight:600;letter-spacing:.1em;font-size:15px;color:{v['c']};margin-top:1mm}}
.fig{{width:125mm;height:125mm;margin-top:10mm}}
h1{{margin-top:8mm;font-family:'Gowun Batang',serif;font-weight:700;font-size:92px;letter-spacing:.08em;color:{dark}}}
.rule{{display:flex;align-items:center;gap:3mm;margin:6mm 0}}.rule i{{width:24mm;height:.5mm;background:{v['c']}}}.rule b{{width:2.6mm;height:2.6mm;background:{v['acc']};transform:rotate(45deg)}}
.en{{font-family:'Cormorant Garamond',serif;font-weight:700;font-size:30px;letter-spacing:.18em;color:{v['c']}}}
.sub{{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:600;font-size:20px;letter-spacing:.12em;color:{dark};margin-top:1mm}}'''
    body=f'''<div class="card"><div class="in"><div class="brand">ONE'S WAY BOWL<small>bowling lounge</small></div>{svg}
<h1>{v['ko']}</h1><div class="rule"><i></i><b></b><i></i></div><div class="en">{v['en']}</div><div class="sub">Changing Room</div></div></div>'''
    return css,body

# ---------- B: cute chibi ----------
def chibi(v,gender):
    skin='#f7d3bb'; hair='#3a2a24'; c=v['c']; dark=v['dark']; acc=v['acc']
    s=f'<ellipse cx="100" cy="208" rx="62" ry="8" fill="{dark}" opacity=".15"/>'
    # legs + shoes
    pants = '#3b4a63' if gender=='men' else '#4a2433'
    s+=f'<rect x="78" y="168" width="18" height="34" rx="8" fill="{pants}"/><rect x="104" y="168" width="18" height="34" rx="8" fill="{pants}"/>'
    s+=f'<ellipse cx="84" cy="203" rx="15" ry="7" fill="#fff" stroke="{dark}" stroke-width="2.5"/><ellipse cx="116" cy="203" rx="15" ry="7" fill="#fff" stroke="{dark}" stroke-width="2.5"/>'
    s+=f'<path d="M71 203h12M117 203h12" stroke="{c}" stroke-width="3" stroke-linecap="round"/>'
    # body
    s+=f'<rect x="62" y="118" width="76" height="60" rx="24" fill="{c}" stroke="{dark}" stroke-width="2.5"/>'
    s+=f'<path d="M84 119 L100 134 L116 119 Z" fill="#fff" stroke="{dark}" stroke-width="2.2" stroke-linejoin="round"/>'
    s+=f'<path d="M84 119 L92 130 M116 119 L108 130" stroke="{acc}" stroke-width="3" stroke-linecap="round"/>'
    # arms + ball + hands
    s+=f'<path d="M66 132 Q56 150 78 160" fill="none" stroke="{c}" stroke-width="15" stroke-linecap="round"/><path d="M134 132 Q144 150 122 160" fill="none" stroke="{c}" stroke-width="15" stroke-linecap="round"/>'
    s+=ball(100,158,22,acc,'#fff').replace('/>',f' stroke="{dark}" stroke-width="2.5"/>',1)
    s+=f'<circle cx="79" cy="160" r="8" fill="{skin}" stroke="{dark}" stroke-width="2"/><circle cx="121" cy="160" r="8" fill="{skin}" stroke="{dark}" stroke-width="2"/>'
    # head
    if gender=='women':
        s+=f'<path d="M150 60 Q178 70 170 108 Q166 124 152 128 Q162 104 146 78Z" fill="{hair}" stroke="{dark}" stroke-width="2"/>'
    s+=f'<circle cx="100" cy="72" r="50" fill="{skin}" stroke="{dark}" stroke-width="2.5"/>'
    if gender=='men':
        s+=f'<path d="M51 70 Q50 22 100 21 Q150 22 149 70 Q140 52 120 46 Q118 56 100 54 Q78 52 70 44 Q56 54 51 70Z" fill="{hair}" stroke="{dark}" stroke-width="2"/>'
    else:
        s+=f'<path d="M50 78 Q46 20 100 20 Q154 20 150 78 Q146 54 128 44 Q108 58 74 50 Q58 58 50 78Z" fill="{hair}" stroke="{dark}" stroke-width="2"/>'
        s+=f'<circle cx="148" cy="62" r="7" fill="{c}" stroke="{dark}" stroke-width="2"/>'
    s+=f'<ellipse cx="80" cy="80" rx="6" ry="7.5" fill="{hair}"/><ellipse cx="120" cy="80" rx="6" ry="7.5" fill="{hair}"/><circle cx="82" cy="77" r="2.2" fill="#fff"/><circle cx="122" cy="77" r="2.2" fill="#fff"/>'
    s+=f'<ellipse cx="68" cy="96" rx="8" ry="5" fill="#f49aa8" opacity=".75"/><ellipse cx="132" cy="96" rx="8" ry="5" fill="#f49aa8" opacity=".75"/>'
    s+=f'<path d="M90 96 Q100 106 110 96" fill="none" stroke="{dark}" stroke-width="3" stroke-linecap="round"/>'
    # sparkles
    for x,y,r,col in [(28,60,7,acc),(176,150,6,acc),(36,140,4,c),(170,40,4,c)]:
        s+=f'<path d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z" fill="{col}"/>'
    svg=f'<svg viewBox="0 0 200 220" class="fig">{s}</svg>'
    css=BASE+f'''.card{{height:100%;border-radius:12mm;background:{v['soft']};border:2mm solid {c};display:flex;flex-direction:column;align-items:center;position:relative;overflow:hidden}}
.brand{{margin-top:12mm;background:{c};color:#fff;font-family:Montserrat,sans-serif;font-weight:800;font-size:19px;letter-spacing:.2em;padding:2.4mm 8mm;border-radius:20mm}}
.bubble{{margin-top:8mm;width:150mm;height:150mm;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center}}
.fig{{width:122mm;height:134mm}}
h1{{margin-top:8mm;font-family:Jua,'Noto Sans KR',sans-serif;font-size:100px;color:{dark};letter-spacing:.04em}}
.en{{margin-top:3mm;font-family:Montserrat,sans-serif;font-weight:800;font-size:27px;letter-spacing:.1em;color:{c}}}
.sub{{font-family:Montserrat,sans-serif;font-weight:600;font-size:16px;letter-spacing:.3em;color:{dark};margin-top:1.5mm}}
.pins{{position:absolute;bottom:8mm;right:12mm;display:flex;gap:1mm;align-items:flex-end}}.pins.l{{left:12mm;right:auto}}'''
    pins=''.join(pin('#fff',c,6.5,19.5) for _ in range(3))
    body=f'''<div class="card"><div class="brand">ONE'S WAY BOWL</div><div class="bubble">{svg}</div>
<h1>{v['ko']}</h1><div class="en">{v['en']}</div><div class="sub">CHANGING ROOM</div><div class="pins">{pins}</div><div class="pins l">{pins}</div></div>'''
    return css,body

# ---------- C: typography ----------
def typo(v,gender):
    c=v['c']; dark=v['dark']; acc=v['acc']
    pins=pin(c,'#fff',13,39)+pin(c,'#fff',15.5,46.5)+pin(c,'#fff',13,39)
    ballsvg=f'<svg viewBox="0 0 30 30" width="26mm" height="26mm">{ball(15,15,14,dark,"#fff")}</svg>'
    css=BASE+f'''.card{{height:100%;border:2.4mm solid {dark};border-radius:6mm;display:flex;flex-direction:column;align-items:center;padding:0 14mm}}
.brand{{margin-top:14mm;width:100%;display:flex;align-items:center;gap:4mm;font-family:Montserrat,sans-serif;font-weight:800;font-size:20px;letter-spacing:.25em;color:{dark}}}.brand i{{flex:1;height:1mm;background:{dark}}}
.icons{{margin-top:auto;display:flex;align-items:flex-end;gap:3mm}}.icons svg:first-child{{margin-right:5mm}}
.big{{margin-top:12mm;font-family:'Noto Sans KR',sans-serif;font-weight:900;font-size:230px;line-height:1;color:{c};letter-spacing:.02em}}
.room{{font-family:'Noto Sans KR',sans-serif;font-weight:900;font-size:120px;line-height:1.1;color:{dark};letter-spacing:.12em;margin-left:.12em}}
.bar{{margin-top:9mm;width:100%;background:{c};color:#fff;text-align:center;padding:5mm 0;border-radius:3mm;font-family:Montserrat,sans-serif;font-weight:800;font-size:30px;letter-spacing:.12em}}
.bar small{{display:block;font-weight:600;font-size:15px;letter-spacing:.35em;margin-top:1.5mm;color:#fff;opacity:.9}}
.dots{{margin-top:auto;margin-bottom:10mm;display:flex;gap:3mm}}.dots span{{width:3.4mm;height:3.4mm;border-radius:50%;background:{acc}}}.dots span:nth-child(2){{background:{c}}}'''
    body=f'''<div class="card"><div class="brand"><i></i>ONE'S WAY BOWL<i></i></div><div class="icons">{ballsvg}{pins}</div>
<div class="big">{v['ko1']}</div><div class="room">탈의실</div><div class="bar">{v['en']}<small>CHANGING ROOM</small></div><div class="dots"><span></span><span></span><span></span></div></div>'''
    return css,body

for style,fn in [('A',lineart),('B',chibi),('C',typo)]:
    for g,v in G.items():
        css,body=fn(v,g)
        open(f'{OUT}/{style}_{g}.html','w').write(f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{v["ko"]}</title>{FONTS}<style>{css}</style></head><body><div class="page">{body}</div></body></html>')
