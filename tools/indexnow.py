#!/usr/bin/env python3
"""IndexNow 즉시 색인 통보 — Bing·네이버·Yandex 등에 URL 변경을 한 번에 알린다.

IndexNow는 하나의 엔드포인트로 참여 검색엔진 모두에 전파된다(네이버 포함).
키 파일(<KEY>.txt)이 사이트 루트에 게시되어 있어야 통보가 승인된다 → build.py가 자동 생성.

사용법:
  python3 tools/indexnow.py                # sitemap.xml의 모든 URL 통보
  python3 tools/indexnow.py /junggu/sindang-dong/ /magazine/...   # 특정 경로만 통보

배포(Cloudflare Pages 등)가 끝난 뒤 실행해야 한다. 새 글/수정 글만 넘기는 것이 가장 효율적이다.
"""
import os
import sys
import json
import urllib.request
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from content.site import BASE_URL, INDEXNOW_KEY

BASE = BASE_URL.rstrip("/")
HOST = BASE.split("://", 1)[-1]
ENDPOINT = "https://api.indexnow.org/indexnow"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sitemap_urls():
    path = os.path.join(ROOT, "sitemap.xml")
    tree = ET.parse(path)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [loc.text for loc in tree.findall(".//s:loc", ns)]


def to_url(arg):
    if arg.startswith("http"):
        return arg
    return BASE + "/" + arg.lstrip("/")


def main():
    args = sys.argv[1:]
    urls = [to_url(a) for a in args] if args else sitemap_urls()
    if not urls:
        print("통보할 URL이 없습니다."); return 1
    payload = {
        "host": HOST,
        "key": INDEXNOW_KEY,
        "keyLocation": f"{BASE}/{INDEXNOW_KEY}.txt",
        "urlList": urls,
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT, data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    print(f"IndexNow → {ENDPOINT}")
    print(f"  host={HOST}  urls={len(urls)}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"  HTTP {resp.status} {resp.reason}")
            # 200/202 = 접수됨. 키 검증 실패 시 403, 키 파일 미게시 시 422.
            return 0 if resp.status in (200, 202) else 2
    except urllib.error.HTTPError as e:
        print(f"  HTTP {e.code} {e.reason}")
        print("  403=키 불일치, 422=키 파일 미게시(배포 후 재시도), 400=요청 형식 오류")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
