# 메인 페이지 — 허브 역할. 모든 키워드를 밀어 넣지 않고 상세 페이지로 연결한다.
from .site import BASE_URL, BRAND, PHONE, PHONE_DISPLAY
from .pricing import PRICING

_JSONLD = f"""<meta name="naver-site-verification" content="6d9e7a4bac55b38fae0707a1ddc9703e1db39735" />
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "HealthAndBeautyBusiness",
  "name": "{BRAND}",
  "telephone": "{PHONE}",
  "url": "{BASE_URL}/",
  "image": "{BASE_URL}/assets/og-image.png",
  "description": "서울 중구 전지역 방문 출장마사지·홈타이 예약 안내",
  "areaServed": {{
    "@type": "AdministrativeArea",
    "name": "서울특별시 중구"
  }},
  "openingHours": "Mo-Su 00:00-24:00",
  "priceRange": "₩90,000 - ₩180,000"
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {{
      "@type": "Question",
      "name": "중구 전지역 방문이 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "예약 시간, 정확한 위치, 배정 상황에 따라 가능 여부가 달라집니다. 지역별 안내 페이지에서 소공동, 명동, 을지로동, 신당동, 약수동, 중림동 등 행정동 기준으로 확인할 수 있습니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "명동역이나 서울역 근처도 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "주요 역세권은 역 상세 페이지에서 주변 생활권과 함께 안내합니다. 명동역은 숙소·관광권, 서울역은 중림동·회현동 생활권 기준으로 정리되어 있으며 정확한 가능 여부는 예약 시 위치로 확인합니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "중구 홈타이는 어떤 서비스인가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "홈타이는 자택, 숙소, 사무실 인근에서 예약 가능 여부를 먼저 확인한 뒤 이용하는 방문형 관리 서비스입니다. 오일 없이 편한 옷차림으로 받는 지압·스트레칭 구성이라 처음 이용하는 분도 부담이 적습니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "당일 예약도 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "가능할 수 있지만 평일 저녁, 퇴근 시간대, 주말 관광 시간대는 문의가 많을 수 있어 사전 예약을 권장합니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "예약 전에 무엇을 확인해야 하나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "방문 가능 주소, 관리 가능 시간, 추가 이동비, 결제 방식, 취소 기준, 서비스 범위를 먼저 확인하시는 것이 좋습니다. 자세한 내용은 예약안내와 이용 전 확인사항 페이지에 정리되어 있습니다."
      }}
    }}
  ]
}}
</script>
"""

_HERO = f"""<section class="hero">
  <div class="hero-inner">
    <p class="hero-badge">Premium Visiting Spa · 서울 중구 전지역</p>
    <h1>중구 출장마사지·홈타이<br>지역별 예약 안내</h1>
    <p class="hero-lead">샵까지 갈 필요 없이, 계신 곳에서 받는 프리미엄 방문 관리.<br>자택·오피스·호텔·숙소 어디든 전화 한 통이면 예약이 끝납니다.</p>
    <div class="hero-actions">
      <a class="hero-btn primary" href="tel:{PHONE}">📞 {PHONE_DISPLAY}</a>
      <a class="hero-btn" href="/courses/">코스 안내 보기</a>
    </div>
    <ul class="hero-stats">
      <li><strong>15개</strong><span>행정동 안내</span></li>
      <li><strong>15개</strong><span>역세권 안내</span></li>
      <li><strong>14개</strong><span>관리 테마</span></li>
      <li><strong>24시간</strong><span>예약 상담</span></li>
    </ul>
  </div>
</section>
"""

_BODY = f"""
<section id="service">
<h2>중구에서 출장마사지를 찾는 이유</h2>
<p>중구 출장마사지를 찾는 분들은 대부분 현재 위치에서 이동 시간을 줄이고, 예약 가능한 방문형 관리 서비스를 빠르게 확인하고 싶어 합니다. 서울 중구는 명동, 을지로, 충무로, 서울역, 시청, 신당, 약수처럼 업무·관광·숙박·주거권이 함께 있는 지역입니다. 그래서 중구 홈타이 페이지는 단순한 홍보 문구보다, 사용자가 본인 위치에 맞는 지역과 역세권을 빠르게 찾을 수 있도록 구성하는 것이 중요합니다. 이 페이지는 중구 전체 구조를 설명하는 허브 역할을 하며, 더 자세한 내용은 행정동별·지하철역별·테마별 안내 페이지에서 확인하실 수 있습니다. {BRAND}는 예약 확인부터 방문 관리까지 정해진 절차에 따라 진행하며, 처음 이용하시는 분도 어렵지 않게 예약할 수 있도록 각 단계를 명확하게 안내해 드립니다.</p>
</section>

<section id="hometai">
<h2>중구 홈타이 이용 전 확인할 사항</h2>
<p>홈타이 키워드는 출장마사지와 함께 자연스럽게 이해하시는 것이 좋습니다. 중구 홈타이는 자택, 숙소, 사무실 인근에서 예약 가능 여부를 먼저 확인한 뒤 이용하는 방문형 관리 서비스입니다. 오일을 쓰지 않고 편한 옷차림으로 받는 지압·스트레칭 구성이라 샤워 부담이 적어 처음 이용하는 분이 시작하기 좋습니다. 예약 전에는 방문 가능 주소, 관리 가능 시간, 추가 이동비, 결제 방식, 취소 기준, 서비스 범위를 먼저 확인하시는 것이 좋습니다. 중구는 같은 구 안에서도 명동·을지로·신당·약수·서울역 생활권의 이동 시간이 달라질 수 있어, 예약 가능 시간을 명확히 확인해 두면 이용 만족도가 높아집니다. 관리 방식 자체는 <a href="/themes/thai/">타이마사지 테마</a>에서, 시간 구성은 <a href="/courses/#hometai">홈타이 코스</a>에서 확인하실 수 있습니다.</p>
</section>

<section id="coverage">
<h2>중구 전지역 방문 가능 안내</h2>
<p>방문 범위는 서울 중구 전체입니다. 중구는 행정동별 성격이 뚜렷합니다. 소공동과 명동은 호텔·오피스·관광 수요가 많고, 을지로동과 광희동은 업무와 상권 중심의 이동이 활발합니다. 회현동은 남대문시장과 서울역 생활권을 함께 고려해야 하고, 필동과 장충동은 충무로·동대입구 주변 이용 동선이 중요합니다. 신당동, 다산동, 약수동, 청구동, 신당5동, 동화동, 황학동은 주거권과 역세권이 함께 연결되어 있어 예약 가능 시간과 방문 범위를 자세히 안내하는 것이 좋습니다. 각 동의 생활권 특징과 방문 조건은 행정동 페이지에서 동마다 다르게 설명합니다.</p>
</section>

<section id="areas">
<h2>행정동별 방문 가능 지역 안내</h2>
<p>지역별 안내는 중구 행정동 기준으로 구성됩니다. 각 페이지에서는 해당 생활권의 특징, 가까운 역세권, 방문 전 확인사항, 예약 가능 시간, 어울리는 테마를 동마다 고유한 내용으로 설명합니다. 아래에서 거주하시거나 머무시는 동을 선택해 주세요.</p>
<ul class="card-grid">
<li><a href="/junggu/sogong-dong/">소공동</a></li>
<li><a href="/junggu/hoehyeon-dong/">회현동</a></li>
<li><a href="/junggu/myeongdong/">명동</a></li>
<li><a href="/junggu/pil-dong/">필동</a></li>
<li><a href="/junggu/jangchung-dong/">장충동</a></li>
<li><a href="/junggu/gwanghui-dong/">광희동</a></li>
<li><a href="/junggu/euljiro-dong/">을지로동</a></li>
<li><a href="/junggu/sindang-dong/">신당동</a></li>
<li><a href="/junggu/dasan-dong/">다산동</a></li>
<li><a href="/junggu/yaksu-dong/">약수동</a></li>
<li><a href="/junggu/cheonggu-dong/">청구동</a></li>
<li><a href="/junggu/sindang5-dong/">신당5동</a></li>
<li><a href="/junggu/donghwa-dong/">동화동</a></li>
<li><a href="/junggu/hwanghak-dong/">황학동</a></li>
<li><a href="/junggu/jungnim-dong/">중림동</a></li>
</ul>
<p>중구 전체 구조가 궁금하시면 <a href="/junggu/">중구 전체 안내</a>에서 한눈에 확인하실 수 있습니다.</p>
</section>

<section id="stations">
<h2>지하철역별 출장마사지 검색 구조</h2>
<p>지하철역별 페이지도 중구 지역 안내에서 중요한 역할을 합니다. 명동역, 충무로역, 을지로3가역, 서울역처럼 실제 검색어와 가까운 제목을 사용하면 검색 의도가 명확해집니다. 다만 역 이름만 바꾸고 같은 본문을 반복하면 품질 낮은 페이지로 보일 수 있어, 각 역 페이지에는 주변 상권, 가까운 행정동, 이동 특성, 예약 전 확인사항을 다르게 작성했습니다. 명동역은 관광객과 숙소 이용자 중심, 을지로입구역은 오피스와 평일 저녁 수요 중심, 충무로역은 필동·광희동·장충동 연결, 신당역은 신당동·황학동·동화동 생활권, 서울역은 회현동·중림동·소공동 생활권으로 묶어 안내합니다.</p>
<ul class="card-grid">
<li><a href="/junggu/stations/seoul-station/">서울역</a></li>
<li><a href="/junggu/stations/cityhall-station/">시청역</a></li>
<li><a href="/junggu/stations/euljiro1ga-station/">을지로입구역</a></li>
<li><a href="/junggu/stations/euljiro3ga-station/">을지로3가역</a></li>
<li><a href="/junggu/stations/euljiro4ga-station/">을지로4가역</a></li>
<li><a href="/junggu/stations/myeongdong-station/">명동역</a></li>
<li><a href="/junggu/stations/chungmuro-station/">충무로역</a></li>
<li><a href="/junggu/stations/hoehyeon-station/">회현역</a></li>
<li><a href="/junggu/stations/dongdaemun-history-culture-park-station/">동대문역사문화공원역</a></li>
<li><a href="/junggu/stations/dongguk-univ-station/">동대입구역</a></li>
<li><a href="/junggu/stations/sindang-station/">신당역</a></li>
<li><a href="/junggu/stations/cheonggu-station/">청구역</a></li>
<li><a href="/junggu/stations/yaksu-station/">약수역</a></li>
<li><a href="/junggu/stations/beotigogae-station/">버티고개역</a></li>
<li><a href="/junggu/stations/chungjeongno-station/">충정로역</a></li>
</ul>
</section>

<section id="themes">
<h2>테마별 관리 안내</h2>
<p>테마별 안내에서는 관리 유형별 특징, 추천 대상, 예약 전 확인사항을 설명합니다. 테마는 각각 독립 페이지로 운영하며, 지역 페이지와 역 페이지에서는 관련 테마로 연결만 해 드립니다. 특정 역과 테마를 조합한 페이지는 운영하지 않으니, 원하시는 관리 유형을 먼저 고른 뒤 예약 시 위치를 알려주시면 됩니다.</p>
<ul class="card-grid">
<li><a href="/themes/swedish/">스웨디시</a></li>
<li><a href="/themes/lomilomi/">로미로미</a></li>
<li><a href="/themes/thai/">타이마사지</a></li>
<li><a href="/themes/chinese/">중국마사지</a></li>
<li><a href="/themes/aroma/">아로마테라피</a></li>
<li><a href="/themes/homecare/">홈케어</a></li>
<li><a href="/themes/hotel-style/">호텔식마사지</a></li>
<li><a href="/themes/foot/">발마사지</a></li>
<li><a href="/themes/sports/">스포츠·경락</a></li>
<li><a href="/themes/skincare/">스킨케어</a></li>
<li><a href="/themes/waxing/">왁싱</a></li>
<li><a href="/themes/couple/">커플 관리</a></li>
<li><a href="/themes/24hours/">24시간</a></li>
<li><a href="/themes/overnight/">수면 가능</a></li>
</ul>
</section>

<section id="course">
<h2>코스 선택 안내</h2>
<p>코스는 이용 목적과 그날의 컨디션에 따라 선택하시는 것이 좋습니다. 누적된 피로를 풀고 싶은 분, 편안한 휴식이 필요한 분, 출장·관광으로 많이 걸어 다리가 무거운 분, 호텔이나 숙소로 방문을 원하시는 분, 커플이 함께 받고 싶은 분 등 상황에 맞는 선택 기준을 <a href="/courses/">코스안내</a> 페이지에서 자세히 다룹니다. 고민되시면 예약 전화에서 상태를 말씀해 주세요. 함께 정해 드립니다.</p>
</section>

<section id="how">
<h2>예약 진행 방식</h2>
<p>예약은 다섯 단계로 진행됩니다. 먼저 희망 지역 또는 역 인근 위치를 확인하고, 희망 시간을 확인한 뒤, 코스와 인원을 정하고, 방문 가능 여부를 안내받은 다음, 예약을 확정합니다. 평일 저녁이나 퇴근 시간대, 주말 관광 시간대에는 문의가 몰릴 수 있으므로 한두 시간 이상 여유를 두고 예약하시기를 권장합니다. 자세한 절차는 <a href="/reservation/">예약안내</a>에서 확인하실 수 있습니다.</p>
</section>

<section id="check">
<h2>예약 전 꼭 확인해야 할 기준</h2>
<p>원활한 방문 관리를 위해 정확한 주소, 공동현관 출입 방법, 주차 가능 여부, 조용한 공간 확보 여부를 미리 확인해 주시면 좋습니다. 호텔이나 오피스로 방문을 요청하실 때는 건물 출입 안내와 예약 시간대 연락 가능 여부를 함께 알려주세요. 중구는 평일 저녁, 주말 관광 시간대, 퇴근 시간대에 이동 상황이 달라질 수 있으므로 예약 가능 시간을 명확히 확인해 두는 것이 좋습니다. 준비사항 전체는 <a href="/guide/">이용가이드</a>에 정리되어 있습니다.</p>
</section>

<section id="safety">
<h2>중구 출장마사지 사이트 이용 가이드</h2>
<p>중구 출장마사지 사이트는 메인페이지 하나에 모든 키워드를 몰아넣기보다, 메인페이지는 전체 안내를 맡고 하위 페이지는 행정동과 지하철역 검색 의도를 나눠 담당하게 만드는 방식으로 구성했습니다. 메인에서 소공동, 명동, 을지로동, 신당동, 약수동, 중림동 페이지로 연결하고, 다시 명동역, 충무로역, 을지로3가역, 서울역, 신당역, 약수역 페이지로 이어지면 내부링크 구조가 자연스럽게 만들어집니다. 또한 과장된 표현보다 신뢰를 주는 안내형 문장으로 구성하고, 불법 서비스나 선정적인 표현, 허위 후기, 과도한 가격 할인 문구는 사용하지 않습니다. 정상적인 방문 관리 서비스로서 이용 가능 지역, 예약 절차, 취소 기준, 고객 유의사항, 개인정보 처리 기준을 분명하게 안내합니다.</p>
</section>

<section id="faq">
<h2>자주 묻는 질문</h2>
<div class="faq-item">
<h3>중구 전지역 방문이 가능한가요?</h3>
<p>예약 시간, 정확한 위치, 배정 상황에 따라 가능 여부가 달라집니다. 지역별 안내 페이지에서 소공동, 명동, 을지로동, 신당동, 약수동, 중림동 등 행정동 기준으로 확인할 수 있습니다.</p>
</div>
<div class="faq-item">
<h3>명동역이나 서울역 근처도 가능한가요?</h3>
<p>주요 역세권은 역 상세 페이지에서 주변 생활권과 함께 안내합니다. 명동역은 숙소·관광권, 서울역은 중림동·회현동 생활권 기준으로 정리되어 있으며 정확한 가능 여부는 예약 시 위치로 확인합니다.</p>
</div>
<div class="faq-item">
<h3>중구 홈타이는 어떤 서비스인가요?</h3>
<p>홈타이는 자택, 숙소, 사무실 인근에서 예약 가능 여부를 먼저 확인한 뒤 이용하는 방문형 관리 서비스입니다. 오일 없이 편한 옷차림으로 받는 지압·스트레칭 구성이라 처음 이용하는 분도 부담이 적습니다.</p>
</div>
<div class="faq-item">
<h3>당일 예약도 가능한가요?</h3>
<p>가능할 수 있지만 평일 저녁, 퇴근 시간대, 주말 관광 시간대는 문의가 많을 수 있어 사전 예약을 권장합니다.</p>
</div>
<div class="faq-item">
<h3>테마별 관리는 어디에서 확인하나요?</h3>
<p>스웨디시, 타이마사지, 홈케어 등 테마별 안내 페이지에서 특징과 추천 대상을 확인할 수 있습니다.</p>
</div>
</section>

{PRICING}
<section id="contact" class="cta">
<h2>예약문의</h2>
<p>중구 방문 관리 예약과 상담은 전화로 가장 빠르게 진행됩니다. 위치와 희망 시간을 알려주시면 가능 여부를 바로 확인해 드립니다.</p>
<a class="cta-phone" href="tel:{PHONE}">{PHONE_DISPLAY}</a>
</section>
"""

PAGE = {
    "path": "",
    "title": "중구 출장마사지｜서울 중구 홈타이 지역별 예약 안내",
    "desc": "중구 출장마사지·홈타이 예약 전 지역, 역세권, 이용 기준을 쉽게 정리했습니다.",
    "h1": "중구 출장마사지 · 서울 중구 홈타이 지역별 예약 안내",
    "body": _BODY,
    "extra_head": _JSONLD,
    "breadcrumb": [],
    "hero": _HERO,
}
