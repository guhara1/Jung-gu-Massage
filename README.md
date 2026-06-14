# 간다GO — 중구 출장마사지·홈타이 안내 사이트

서울 중구 전지역 방문 관리(출장마사지·홈타이) 안내용 정적 사이트입니다.
상호: **간다GO** / 예약전화: **0508-202-4719**

## 구조

- 정적 HTML 사이트 — 어느 호스팅(GitHub Pages, Netlify, 일반 웹서버)에서든 그대로 서빙 가능
- `build.py` + `content/` 패키지에서 페이지를 생성하는 빌드 방식
- 생성물(각 디렉터리의 `index.html`, `sitemap.xml`, `robots.txt`)도 저장소에 포함

```
build.py            # 빌드 스크립트 (레이아웃·글자수 검사·sitemap 생성)
content/
  site.py           # 상호·전화·BASE_URL·메뉴 구조
  main.py           # 메인 페이지 (+ LocalBusiness/FAQPage JSON-LD)
  areas.py          # 지역별: 중구 허브 + 행정동 15개
  stations.py       # 지하철역별: 허브 + 역 15개
  themes.py         # 테마별: 허브 + 14개 테마
  info.py           # 출장마사지 안내·코스·예약·가이드·후기·고객센터·약관
assets/             # CSS, 모바일 내비 JS
```

## URL 구조

- 메인: `/`
- 지역 허브: `/junggu/` · 행정동: `/junggu/<동-slug>/` (예: `/junggu/sogong-dong/`)
- 역 허브: `/junggu/stations/` · 역: `/junggu/stations/<역-slug>/` (예: `/junggu/stations/seoul-station/`)

## 빌드

```bash
python3 build.py
```

빌드 시 페이지별 본문 글자수 리포트가 출력됩니다.

## SEO 운영 원칙 (빌드에 강제됨)

- 본문 **2,000자 미만 페이지는 자동 `noindex`** 처리되고 sitemap에서 제외
- 지역은 중구 행정동 15개 — 각 동마다 상권·교통·생활권을 다르게 작성
- 역은 역 1개당 페이지 1개 — 환승역도 URL 하나, 출구별 페이지 없음
- **지역+역+테마 조합 페이지 없음** (도어웨이 방지) — 테마는 독립 페이지로만 운영
- 상단/하위 메뉴와 푸터에 키워드·지역명·역명 대량 나열 없음
- 모든 페이지 본문은 페이지별 고유 작성 (지역명만 바꾼 복붙 없음)
- 네이버 검색 설명문(`desc`)은 80자 이내로 작성

## 색인/인덱싱 (빠른 색인 설정)

빌드 시 자동 생성되는 색인 자산:

| 파일 | 용도 |
| --- | --- |
| `sitemap.xml` | 색인 페이지 목록 (lastmod·changefreq·priority 포함) |
| `rss.xml` | 매거진 글 RSS 피드 — 신규 글 발견 가속, 페이지 `<head>`에 alternate 링크 |
| `robots.txt` | 크롤 허용 + sitemap 위치 |
| `<INDEXNOW_KEY>.txt` | IndexNow 인증 키 파일 (루트 게시) |

### IndexNow — Bing·네이버·Yandex 즉시 통보

키는 `content/site.py`의 `INDEXNOW_KEY`. 키 파일은 빌드 시 루트에 생성됩니다.
**배포가 끝난 뒤** 실행하세요(키 파일이 라이브여야 통보가 승인됨).

```bash
python3 tools/indexnow.py                     # sitemap 전체 통보
python3 tools/indexnow.py /magazine/새글/      # 특정 글만 통보(권장)
```

GitHub Actions(`.github/workflows/indexnow.yml`)가 **main에 push될 때마다**
빌드 → 배포 대기 → IndexNow 통보를 자동 수행합니다. (별도 시크릿 불필요)

### 구글 Indexing API — 구글 직접 통보 (선택)

구글은 IndexNow에 참여하지 않으므로 별도 경로입니다.

1. Google Cloud에서 Indexing API 사용 설정 → 서비스 계정 JSON 키 발급
2. Search Console 속성에 서비스 계정 이메일을 **소유자**로 추가
3. `pip install google-auth requests`
4. `export GOOGLE_SA_JSON=/path/key.json` (키는 커밋 금지 — `.gitignore` 처리됨)

```bash
python3 tools/google_indexing.py --sitemap        # 전체
python3 tools/google_indexing.py /magazine/새글/   # 특정 글
```

### 검색엔진 등록

- **네이버 서치어드바이저**: 메인페이지 인증 메타 태그 이미 적용됨 → 사이트 등록 후 `sitemap.xml`·`rss.xml` 제출
- **구글 서치콘솔**: 속성 등록 후 `sitemap.xml` 제출
- 참고: 구글·빙의 `sitemap ping` 엔드포인트는 2023년 폐지됨 → 대신 위 IndexNow / Indexing API 사용

## 배포 전 해야 할 일

1. `content/site.py`의 `BASE_URL`을 실제 도메인으로 변경 (완료: `jung-gu-massage.pages.dev`)
2. `python3 build.py` 재실행 (canonical·sitemap·rss·robots·키 파일 반영됨)
3. 배포 후 `python3 tools/indexnow.py` 1회 실행해 전체 색인 통보
4. Google Search Console·네이버 서치어드바이저에 `sitemap.xml` 제출
