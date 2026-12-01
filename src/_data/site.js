// 사이트 기본 정보. 주소(url)는 Netlify가 연결된 도메인으로 자동 설정합니다.
module.exports = {
  url: (process.env.URL || "https://manbal-farmer.com").replace(/\/$/, ""),
  name: "맨발의농부",
  title: "맨발의농부 | 당일 수확 · 무농약 인증 생허브 (카페·베이커리·학교 실습용)",
  description: "평일 낮 12시까지 주문하면 당일 수확·당일 발송. 무농약 인증 생허브 전문 맨발의농부의 로즈마리, 음료용·데코용 애플민트, 스피아민트, 커먼타임, 레몬타임, 학자스민, 캣닢, 스머지스틱.",
  phone: "010-7272-9799",
  orderCutoffShort: "평일 낮 12시",
  orderCutoff: "평일(월~금, 공휴일 제외) 낮 12시까지 결제 완료 시 당일 수확·당일 발송",
  smartstore: "https://smartstore.naver.com/manbalfarmer",
  // 쿠팡 스토어(또는 대표 상품) 링크를 받으면 여기에 넣습니다. 비어 있으면 쿠팡 버튼이 숨겨집니다.
  coupang: "",
  blog: "https://blog.naver.com/manbal-farmer",
  instagram: "https://www.instagram.com/herbfarm_herbbucket",
  cert: {
    number: "제13303077호",
    type: "무농약농산물",
    valid: "2026.1.28 ~ 2027.1.27",
    issuer: "(주)한국유기농인증원"
  },
  // 검색엔진 소유 확인 코드 (도메인 연결 후 입력)
  naverVerification: "a13eaa58b2eb4262808703639d5e54e37842de67",
  googleVerification: "XFLvzrQp4dWA1wovxsIxnc1aUCj2HgUrPMnAnwIoJgw"
};
