"""이상한마케팅 채널 스터디: 오늘 볼 영상 4개(최신 2 + 과거 2)를 고르고 Gemini로 분석합니다.

사용법:  python3 study/run.py            → 영상 선택 + 분석, 결과를 study/raw/날짜.json 에 저장
        python3 study/run.py --dry-run  → 어떤 영상이 선택될지만 출력

필요한 것: 환경의 Network secrets 에
  - www.googleapis.com (YouTube Data API 키, 헤더 x-goog-api-key)
  - generativelanguage.googleapis.com (Gemini API 키, 헤더 x-goog-api-key)
키 값은 프록시가 붙여 주므로 이 코드에는 키가 없습니다.
"""
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PROGRESS = os.path.join(HERE, "progress.json")
RAW_DIR = os.path.join(HERE, "raw")

UPLOADS_PLAYLIST = "UU9pTIR9Rj7UvdUQANDUKtqw"  # @isanghan_marketing
START_DATE = "2025-12-01"                       # '1년 전' 기준일
N_LATEST, N_PAST = 2, 2
# 무료 사용량에서 잘 응답하는 순서대로 시도합니다.
MODELS = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite", "gemini-3.5-flash"]

PROMPT = """너는 마케팅 스터디 조교야. 이 유튜브 영상을 보고 한국어로 정리해줘.
1) 핵심 요약 3줄
2) 영상에서 말한 구체적인 방법/단계 (최대 5개, 실제로 따라할 수 있게)
3) 영상 속 사례나 숫자가 있으면 적기
영상에 없는 내용은 지어내지 말고, 확실하지 않으면 '영상에서 확인 안 됨'이라고 써."""


def get_json(url, body=None, timeout=60):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"} if data else {})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def list_videos():
    vids, token = [], ""
    while True:
        url = ("https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails,snippet"
               f"&maxResults=50&playlistId={UPLOADS_PLAYLIST}" + (f"&pageToken={token}" if token else ""))
        d = get_json(url)
        stop = False
        for it in d["items"]:
            pub = it["contentDetails"].get("videoPublishedAt", "")
            if pub < START_DATE:
                stop = True
                break
            vids.append({"id": it["contentDetails"]["videoId"], "date": pub[:10], "title": it["snippet"]["title"]})
        token = d.get("nextPageToken")
        if stop or not token:
            return vids  # 최신순


def pick(vids, covered):
    todo = [v for v in vids if v["id"] not in covered]
    latest = todo[:N_LATEST]
    rest = [v for v in todo if v not in latest]
    past = list(reversed(rest))[:N_PAST]  # 가장 오래된 것부터
    for v in latest:
        v["kind"] = "최신"
    for v in past:
        v["kind"] = "과거"
    return latest + past


def analyze(video_id):
    body = {
        "contents": [{"parts": [
            {"file_data": {"file_uri": f"https://www.youtube.com/watch?v={video_id}"}},
            {"text": PROMPT}]}],
        "generationConfig": {"mediaResolution": "MEDIA_RESOLUTION_LOW"},
    }
    last_err = ""
    for attempt in range(2):
        for m in MODELS:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"
            try:
                d = get_json(url, body, timeout=240)
                return m, d["candidates"][0]["content"]["parts"][0]["text"]
            except urllib.error.HTTPError as e:
                last_err = f"{m}: HTTP {e.code} {e.read()[:200]!r}"
            except Exception as e:  # 시간 초과 등
                last_err = f"{m}: {e}"
        time.sleep(20)
    return None, last_err


def main():
    progress = json.load(open(PROGRESS))
    covered = set(progress["covered"])
    vids = list_videos()
    picks = pick(vids, covered)
    remaining = len([v for v in vids if v["id"] not in covered])
    if "--dry-run" in sys.argv:
        print(f"남은 영상 {remaining}개")
        for v in picks:
            print(v["kind"], v["date"], v["title"])
        return
    today = datetime.date.today().isoformat()
    results = []
    for v in picks:
        model, text = analyze(v["id"])
        v.update({"url": f"https://www.youtube.com/watch?v={v['id']}", "model": model,
                  "ok": model is not None, "analysis": text})
        results.append(v)
        if model:
            progress["covered"].append(v["id"])
    os.makedirs(RAW_DIR, exist_ok=True)
    out = os.path.join(RAW_DIR, f"{today}.json")
    json.dump({"date": today, "remaining_before": remaining, "videos": results},
              open(out, "w"), ensure_ascii=False, indent=1)
    json.dump(progress, open(PROGRESS, "w"), ensure_ascii=False, indent=1)
    print(out)
    for v in results:
        print(("OK " if v["ok"] else "FAIL ") + v["kind"], v["date"], v["title"])


if __name__ == "__main__":
    main()
