// 사이트 기본 정보. 주소(url)는 Netlify가 연결된 도메인으로 자동 설정합니다.
module.exports = {
  url: (process.env.URL || "https://manbal-farmer.com").replace(/\/$/, ""),
  name: "맨발의농부",
  title: "맨발의농부 | 당일 수확 · 무농약 인증 생허브 (카페·베이커리·학교 실습용)",
  // 사장님 확정 '가게 소개 한 장'(2026-12-09). 모든 채널에서 같은 문구를 씁니다.
  intro: "충남 예산에서 로즈마리, 애플민트, 스피아민트, 커먼타임, 레몬타임, 학자스민, 캣닢을 키우고 스머지스틱까지 판매하는 무농약 인증 생허브 농장입니다. 평일 낮 12시 전 주문은 그날 수확해 당일 발송합니다. 카페·베이커리의 음료와 케이크 장식, 가정의 요리, 반려묘 보호자를 위한 캣닢까지 필요한 만큼 소량으로도 주문할 수 있습니다. 보내 드리는 모든 허브는 출고 전에 철저히 검수합니다.",
  description: "충남 예산에서 로즈마리, 애플민트, 스피아민트, 커먼타임, 레몬타임, 학자스민, 캣닢을 키우고 스머지스틱까지 판매하는 무농약 인증 생허브 농장입니다. 평일 낮 12시 전 주문은 그날 수확해 당일 발송합니다. 카페·베이커리의 음료와 케이크 장식, 가정의 요리, 반려묘 보호자를 위한 캣닢까지 필요한 만큼 소량으로도 주문할 수 있습니다. 보내 드리는 모든 허브는 출고 전에 철저히 검수합니다.",
  phone: "010-7272-9799",
  // 허브버킷 체험 예약 (전화 예약만)
  experiencePhone: "010-5949-8480",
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
  // 방문자 통계 코드 (사장님께 받으면 입력)
  gaId: "G-SXVJQ4ETCX",
  naverAnalyticsId: "910aae3eb3aff0",
  naverVerification: "a13eaa58b2eb4262808703639d5e54e37842de67",
  press: [
    { outlet: "월간새농사", date: "2026-10-01", title: "장식용 허브 재배하면서 체험관광형 캠핑장도 시도한 농장!", url: "https://www.saenongsa.net/news/article.html?no=23403" }
  ],
  googleVerification: "XFLvzrQp4dWA1wovxsIxnc1aUCj2HgUrPMnAnwIoJgw"
};
