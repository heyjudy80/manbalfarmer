import sys, importlib.util, pathlib
src, outdir = sys.argv[1], pathlib.Path(sys.argv[2]); DATE = sys.argv[3] if len(sys.argv)>3 else "2026-12-07"
spec = importlib.util.spec_from_file_location("p", src); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for p in m.P:
    ph = p['photos']
    L = ["---", f'title: "{p["title"]}"', f"date: {DATE}", f"tags: [{p['tag']}, {p['herb']}, 맨발의농부]",
         f"thumbnail: photos/{ph[0][0]}", "status: 사장님 확인 대기", "---", "", f"# {p['title']}", ""]
    L += [para+"\n" for para in p['lead']]
    L += [f"![{ph[0][1]}](photos/{ph[0][0]})", f"*{ph[0][1]}*", ""]
    if p['prep']:
        L += ["## 준비물"] + [f"- {x}" for x in p['prep']] + [""]
    L += ["## 이렇게 만들어요" if p['prep'] else "## 꼭 알아 두세요"] + [f"{i}. {x}" for i,x in enumerate(p['steps'],1)] + [""]
    for f,c in ph[1:]:
        L += [f"![{c}](photos/{f})", f"*{c}*", ""]
    L += ["## 더 잘하는 팁"] + [f"- {x}" for x in p['tips']] + [""]
    L += ["## 카페·베이커리 사장님이라면"] + [f"- {x}" for x in p['cafe']] + [""]
    L += [f"![한눈에 보는 요약]({p['slug']}.png)", "*한눈에 보는 요약 카드*", ""]
    L += [f"## 맨발의농부 추천: {p['product']}", p['product_note'], "",
          "충남 예산 무농약 인증 농장에서 평일 낮 12시 전 주문은 그날 수확해 당일 발송합니다.", "",
          "👉 [맨발의농부 스마트스토어에서 보기](스마트스토어_링크)", "", "---", "",
          "<!-- 참고한 자료 (화면에 보이지 않게 주석으로 보관, 사장님 요청 2026-12-14)"]
    L += [f"- {a}: {b}" if b else f"- {a}" for a,b in p['sources']]
    L += ["-->", "", "*이 글의 사진은 AI로 만든 연출 이미지이며, 실제 맨발의농부 상품 사진이 아닙니다.*", ""]
    (outdir/f"{p['slug']}.md").write_text("\n".join(L), encoding='utf-8')
    print(p['slug'], len("".join(L)))
