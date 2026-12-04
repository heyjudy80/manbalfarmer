# 30초 쇼츠 프롬프트 v2 — 애플민트 음료 비포·애프터 (맨발의농부)

v1(18초 샘플) 대비 바뀐 점: 30초로 늘림 / 첫 1초 훅 강화 / 농장 수확 장면 추가(신뢰 증거) / 마지막에 행동 유도(CTA) / 장면별 카메라·조명·소리까지 지정 / 자막은 생성하지 말고 편집에서 넣기.

## A. 영상 생성 AI용 프롬프트 (영어, 장면별로 하나씩 넣기)

공통 스타일 (모든 장면 앞에 붙이기):
> Vertical 9:16, photorealistic, shot on smartphone in 4K, natural soft window light, warm and fresh color grading, shallow depth of field, slow smooth camera movement, no text, no subtitles, no logos, no watermarks.

| 시간 | 장면 프롬프트 |
|---|---|
| 0–3초 (훅) | Extreme close-up of a single bright green apple mint sprig dropping in slow motion onto a glass of iced lemonade, tiny water droplets splashing, sunlight sparkling through the glass. |
| 3–8초 (비포) | Static shot of a plain glass of iced lemonade with a lemon slice on a light wooden cafe table, no herbs, slightly flat and ordinary look, muted colors. |
| 8–15초 (농장) | Early morning inside a Korean vinyl greenhouse herb farm, soft mist, rows of lush apple mint; a farmer's hands gently cut fresh mint sprigs and place them into a small basket, dew on the leaves. Handheld, slow push-in. |
| 15–22초 (애프터) | Close-up of a hand placing a fresh apple mint sprig on top of the iced lemonade, then the camera slowly orbits the glass; the drink now looks vivid, fresh and premium. |
| 22–27초 (반응) | Over-the-shoulder shot of a young customer in a cozy cafe lifting a smartphone to photograph the mint-garnished lemonade, smiling. |
| 27–30초 (마무리) | Top-down shot of a kraft paper box with neatly packed fresh herbs (apple mint, rosemary) on a wooden table, morning light, calm ending frame. |

주의:
- **8–15초 농장 장면은 가능하면 사장님이 실제로 찍은 영상**으로 바꾸기. 실제 농장이 나와야 믿음을 줍니다.
- 27–30초 포장 장면도 실제 맨발의농부 박스 사진이나 영상이 있으면 그걸 쓰기.
- 영상 AI는 글씨를 잘 못 쓰니 **자막과 상호는 편집에서** 넣습니다.

## B. 나레이션 (한국어, 약 26초 분량 / 목소리 2번, 1.1배)
| 시간 | 나레이션 | 자막 (3번 예능 스타일, 노랑 = 강조) |
|---|---|---|
| 0–3초 | 카페 사장님, 이 한 잎이 음료 가격을 바꿉니다. | **이 한 잎**이 / 음료 가격을 바꿉니다 |
| 3–8초 | 똑같은 레몬에이드, 그냥 내면 이 정도죠. | 그냥 내면 / **이 정도** |
| 8–15초 | 그런데 오늘 아침, 예산 농장에서 딴 애플민트를 | 오늘 아침 / **예산 농장**에서 딴 |
| 15–22초 | 하나만 올려 보세요. 향부터 달라집니다. | 하나만 올리면 / **향부터** 달라져요 |
| 22–27초 | 손님이 마시기 전에 사진부터 찍어요. | 마시기 전에 / **사진부터** 찰칵 |
| 27–30초 | 평일 열두 시 전 주문, 당일 수확 당일 발송. 맨발의농부. | **당일 수확 · 당일 발송** / 맨발의농부 |

## C. 편집 지시 (Claude 편집 시 기준)
- 첫 컷은 0.5초 안에 화면이 움직이게 (정지 화면으로 시작하지 않기).
- 3–8초 비포 구간은 채도를 살짝 낮추고, 15초 애프터에서 원래 색으로 확 돌아오게 해 대비를 줍니다.
- 배경음: 잔잔한 어쿠스틱(저작권 없는 음원), 나레이션보다 작게.
- 효과음: 0초 민트 떨어질 때 '톡', 22초 사진 찍을 때 '찰칵'.
- 캡션(인스타 본문): "카페 음료가 달라지는 한 잎 🌿 #애플민트 #카페메뉴 #음료가니쉬 #생허브 #맨발의농부" + 스마트스토어 링크 안내.

## D. 크리스마스 버전으로 바꿀 때
레몬에이드 → 뱅쇼, 애플민트 → 로즈마리로 바꾸고, 훅을 "뱅쇼 위에 이 한 줄기, 크리스마스 분위기가 완성됩니다"로 교체.
