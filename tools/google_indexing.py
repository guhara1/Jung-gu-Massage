#!/usr/bin/env python3
"""구글 Indexing API 통보 — 구글에 URL 색인/삭제를 직접 요청한다.

구글은 IndexNow에 참여하지 않으므로 별도 경로가 필요하다. 이 스크립트는
Google Indexing API(urlNotifications:publish)로 URL 변경을 통보한다.

준비물:
  1) Google Cloud 프로젝트에서 "Indexing API" 사용 설정
  2) 서비스 계정 생성 → JSON 키 발급
  3) Search Console 속성에 그 서비스 계정 이메일을 "소유자"로 추가
  4) pip install google-auth requests
  5) 서비스 계정 키 경로를 환경변수로 지정: export GOOGLE_SA_JSON=/path/key.json
     (키 파일은 절대 저장소에 커밋하지 말 것 — .gitignore에 이미 제외)

사용법:
  python3 tools/google_indexing.py /junggu/sindang-dong/ /magazine/...   # 특정 경로
  python3 tools/google_indexing.py --sitemap                              # sitemap 전체
  python3 tools/google_indexing.py --delete /old-path/                    # 삭제 통보

주의: 공식적으로는 JobPosting/BroadcastEvent 대상이지만 일반 페이지에도 널리 쓰인다.
일일 할당량(기본 200건)이 있으므로 새 글/수정 글 위주로 통보하는 것이 좋다.
"""
import os
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from content.site import BASE_URL

BASE = BASE_URL.rstrip("/")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENDPOINT = "https://indexing.googleapis.com/v3/urlNotifications:publish"
SCOPES = ["https://www.googleapis.com/auth/indexing"]


def sitemap_urls():
    tree = ET.parse(os.path.join(ROOT, "sitemap.xml"))
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [loc.text for loc in tree.findall(".//s:loc", ns)]


def to_url(arg):
    return arg if arg.startswith("http") else BASE + "/" + arg.lstrip("/")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__); return 1
    notif_type = "URL_UPDATED"
    if "--delete" in args:
        notif_type = "URL_DELETED"; args.remove("--delete")
    if "--sitemap" in args:
        urls = sitemap_urls()
    else:
        urls = [to_url(a) for a in args]

    try:
        from google.oauth2 import service_account
        from google.auth.transport.requests import AuthorizedSession
    except ImportError:
        print("의존성 누락: pip install google-auth requests"); return 1

    sa_path = os.environ.get("GOOGLE_SA_JSON")
    if not sa_path or not os.path.exists(sa_path):
        print("환경변수 GOOGLE_SA_JSON 에 서비스 계정 키 경로를 지정하세요."); return 1

    creds = service_account.Credentials.from_service_account_file(sa_path, scopes=SCOPES)
    session = AuthorizedSession(creds)

    ok = 0
    for url in urls:
        body = {"url": url, "type": notif_type}
        r = session.post(ENDPOINT, json=body, timeout=30)
        status = "OK" if r.status_code == 200 else f"ERR {r.status_code}"
        print(f"  [{status}] {notif_type} {url}")
        if r.status_code != 200:
            print(f"        {r.text[:200]}")
        else:
            ok += 1
    print(f"\n{ok}/{len(urls)} 통보 성공")
    return 0 if ok == len(urls) else 2


if __name__ == "__main__":
    raise SystemExit(main())
