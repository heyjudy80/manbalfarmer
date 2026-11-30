# 맨발의농부 홈페이지

- 글쓰기·배너·허브 정보 수정: `https://(홈페이지 주소)/admin` 에서 GitHub 계정으로 로그인
- 저장하면 GitHub에 기록되고 Netlify가 1~2분 안에 자동으로 다시 배포합니다.

## 파일 위치
| 내용 | 파일 |
|---|---|
| 농장 소식 글 | `src/news/posts/*.md` |
| 허브 9종 정보·포장단위·스토어 링크 | `src/_data/herbs.json` |
| 상단 시즌 배너 | `src/_data/banner.json` |
| 자주 묻는 질문 | `src/_data/faqs.json` |
| 전화·마감시간·인증·쿠팡 기본 링크·검색 인증코드 | `src/_data/site.js` |

## 로컬 실행
```
npm install
npm start
```
