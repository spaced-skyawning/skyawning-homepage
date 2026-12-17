import json, os, re
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
SITE = 'https://skyawning-korea.com'
TEL = '1668-3034'

base = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'base.css')).read()
extra = """
/* sub pages */
header.solid{position:sticky;top:0;background:var(--navy);border-bottom:0}
.sub-hero{position:relative;color:#fff;background:var(--navy);overflow:hidden;padding:clamp(80px,12vw,160px) 0 clamp(48px,7vw,88px)}
.sub-hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.35}
.sub-hero .wrap{position:relative}
.sub-hero .en{color:#9fcbff}
.sub-hero h1{font-size:clamp(34px,5.4vw,68px);line-height:1.08;margin:0 0 16px;font-weight:800;letter-spacing:-.03em}
.sub-hero p{max-width:52ch;margin:0;font-size:18px;color:#dbe4f5}
.crumb{font-size:14px;color:#9fb0d0;margin-bottom:18px}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,5vw,72px);align-items:center}
.two img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:4px}
@media(max-width:820px){.two{grid-template-columns:1fr}}
.feats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin-top:48px;border-top:2px solid var(--navy)}
.feats div{padding:28px 24px 28px 0;border-bottom:1px solid var(--line)}
.feats b{display:block;font-size:21px;margin-bottom:6px}
.feats span{color:var(--mute)}
@media(max-width:820px){.feats{grid-template-columns:1fr}}
.uses{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:40px}
.uses div{background:#fff;border:1px solid var(--line);border-radius:4px;padding:24px}
.uses b{display:block;font-size:19px;color:var(--navy)}
.uses span{color:var(--mute);font-size:15px}
@media(max-width:900px){.uses{grid-template-columns:repeat(2,minmax(0,1fr))}}
.faq{margin-top:40px;border-top:2px solid var(--navy)}
.faq details{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;padding:22px 0;font-weight:700;font-size:18px;list-style:none;display:flex;justify-content:space-between;gap:16px}
.faq summary::after{content:"+";font-size:24px;line-height:1;color:var(--sky)}
.faq details[open] summary::after{content:"−"}
.faq p{margin:0 0 22px;color:var(--mute);max-width:70ch}
.gal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:40px}
.gal figure{margin:0}
.gal img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:4px}
.gal figcaption{margin-top:10px}
.gal figcaption b{display:block;font-size:18px}
.gal figcaption span{color:var(--mute);font-size:15px}
@media(max-width:900px){.gal{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.gal{grid-template-columns:1fr}}
.cta-row{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 28px;border-radius:999px;font-weight:700;font-size:17px}
.btn.n{background:var(--navy);color:#fff}.btn.l{border:1.5px solid var(--navy);color:var(--navy)}
.btn.w{background:#fff;color:var(--navy)}
.mnav,.mbtn{display:none}
@media(max-width:860px){header .call{display:none}.mbtn{display:flex;margin-left:auto;width:46px;height:46px;align-items:center;justify-content:center;background:rgba(0,0,0,.15);border:1px solid rgba(255,255,255,.6);border-radius:6px;color:#fff;font-size:24px;line-height:1;cursor:pointer}
.mnav.open{display:flex;flex-direction:column;position:fixed;inset:0;z-index:100000;background:var(--navy);padding:84px max(6vw,20px) 24px;overflow:auto}
.mnav a{color:#fff;font-size:21px;font-weight:700;padding:16px 0;border-bottom:1px solid rgba(255,255,255,.15)}.mnav a[aria-current]{color:#9fcbff}
.mnav .mclose{position:absolute;top:17px;right:max(5vw,16px);width:46px;height:46px;background:none;border:1px solid rgba(255,255,255,.6);border-radius:6px;color:#fff;font-size:24px;cursor:pointer}
.mnav a.mtel{margin-top:28px;border:0;background:#fff;color:var(--navy);text-align:center;border-radius:6px;padding:15px}}
"""
css = (base + extra).replace('.note{', '.note-x{')
open(OUT + 'style.css', 'w').write(css)

NAV = [('about.html', '회사소개'), ('skyawning.html', '스카이어닝'), ('pergola.html', '시스템 파고라'),
       ('projects.html', '시공실적'), ('contact.html', '상담문의')]
LOGO = '''<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="8" fill="#fff"/><path d="M8 17 L20 9 L32 17" fill="none" stroke="#3a9bff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M11 20h18M11 25h18M11 30h18" stroke="#0a1a3f" stroke-width="2.6" stroke-linecap="round"/></svg>'''

ORG = {
  "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
  "name": "스페이스D", "alternateName": ["스페이스D 스카이어닝", "Space D"],
  "url": SITE + "/", "telephone": "+82-1668-3034", "email": "spaced-rok@naver.com", "image": SITE + "/img/hero.jpg",
  "description": "자동 개폐형 스카이어닝·시스템 파고라 전문 시공. 2026년 현재 시공 현장 2,000곳 돌파, 17년 시공 경험.",
  "areaServed": "KR", "knowsAbout": ["스카이어닝", "어닝", "시스템 파고라", "전동 어닝", "테라스 어닝"]
}

def header(solid, cur):
    links = ''.join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h, t in NAV)
    return f'''<header class="{'solid' if solid else ''}">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="스페이스D 홈">{LOGO}스페이스D</a>
    <nav>{links}</nav>
    <a class="call" href="tel:16683034">{TEL}</a>
    <button class="mbtn" type="button" aria-label="메뉴 열기" onclick="document.getElementById('mnav').classList.add('open')">☰</button>
  </div>
</header>
<div class="mnav" id="mnav"><button class="mclose" type="button" aria-label="메뉴 닫기" onclick="this.parentNode.classList.remove('open')">✕</button>{links}<a class="mtel" href="tel:16683034">전화 상담 {TEL}</a></div>'''

FOOT = f'''<section class="contact">
  <img src="img/h3.jpg" alt="">
  <div class="wrap">
    <div>
      <p class="en" style="color:#9fcbff">Contact</p>
      <h2>우리 공간에도 될까?<br>전화 한 통이면 됩니다</h2>
      <p class="lead">방문 실측과 상담을 해 드려요. 최종 금액은 실측·상담 후 견적서로 안내합니다.</p>
    </div>
    <div>
      <a class="tel" href="tel:16683034">{TEL}</a>
      <small>스카이어닝 · 시스템 파고라 상담 / A/S 유지보수 상담</small>
    </div>
  </div>
</section>
<footer>
  <div class="wrap">
    <div><b>스페이스D</b> · 스카이어닝 · 시스템 파고라 전문 시공<br>대표전화 {TEL} · 메일 <a href="mailto:spaced-rok@naver.com" style="color:inherit">spaced-rok@naver.com</a></div>
    <div>© 2026 스페이스D. All rights reserved.</div>
  </div>
</footer>'''

def page(fn, title, desc, body, solid=True, script='', ld=None, img='img/hero.jpg', cta=True):
    url = SITE + '/' + ('' if fn == 'index.html' else fn)
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="스페이스D 스카이어닝">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{img}">
<meta property="og:locale" content="ko_KR">
<meta name="google-site-verification" content="3prwVKH3E7erUJhSweCbIeTpUGO6SpaGD5h8LY3_s5A">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="style.css">
{lds}
</head>
<body>
{header(solid, fn)}
<main>
{body}
</main>
{FOOT if cta else FOOT[FOOT.index('<footer>'):]}
{script}
<a href="http://pf.kakao.com/_CYgxmX/chat" target="_blank" rel="noopener" id="sd-kakao" aria-label="카카오톡 상담" style="position:fixed;right:18px;bottom:90px;z-index:99999;display:flex;align-items:center;gap:8px;background:#fee500;color:#191919;padding:12px 16px;border-radius:30px;box-shadow:0 4px 14px rgba(0,0,0,.25);font:700 15px/1 'Malgun Gothic',sans-serif;text-decoration:none"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path fill="#191919" d="M12 3C6.5 3 2 6.6 2 11c0 2.8 1.9 5.3 4.7 6.7l-1 3.6c-.1.3.3.6.6.4l4.2-2.8c.5.1 1 .1 1.5.1 5.5 0 10-3.6 10-8S17.5 3 12 3z"/></svg>카톡 상담</a>
<!-- Smartlog -->
<script type="text/javascript">
var hpt_info={{'_account':'UHPT-12873'}};
</script>
<script language="javascript" src="//a19.smlog.co.kr/smart.js" charset="utf-8"></script>
<noscript><img src="//a19.smlog.co.kr/smart_bda.php?_account=12873" style="display:none;width:0;height:0;" border="0"/></noscript>
</body>
</html>
'''
    open(OUT + fn, 'w').write(html)

def sub(en, h1, p, img, crumb):
    return f'''<section class="sub-hero"><img src="{img}" alt=""><div class="wrap">
<div class="crumb"><a href="index.html">홈</a> › {crumb}</div>
<p class="en">{en}</p><h1>{h1}</h1><p>{p}</p></div></section>'''

# ---------- index ----------
s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sample_index.html')).read()
hero = re.search(r'(<section class="hero".*?</section>)', s, re.S).group(1)
hero = hero.replace('<h1>시공 이력이 증명하는 기업, 스페이스D</h1>', '<h1>시공 이력이 증명하는 기업, 스페이스D</h1>')
hero = hero.replace('<p>2,000곳이 넘는 현장', '<p>자동 개폐형 스카이어닝 전문 시공. 2,000곳이 넘는 현장').replace('리조트와 대형 여객선까지 맡겨 온 스카이어닝 전문 기업입니다.', '리조트와 대형 여객선까지 맡겨 온 기업입니다.')
mid = re.search(r'(<section class="nums".*?)<section class="contact"', s, re.S).group(1)
mid = mid.replace('href="#projects"', 'href="projects.html"')
mid = mid.replace('<a class="panel big" href="projects.html">', '<a class="panel big" href="skyawning.html">')
mid = mid.replace('<a class="panel" href="projects.html"><img src="img/nh_front.jpg"', '<a class="panel" href="pergola.html"><img src="img/nh_front.jpg"')
mid = mid.replace('<h2>사업영역</h2>', '<h2>사업영역</h2>')
script = re.search(r'(<script>.*?</script>)', s, re.S).group(1)
body = f'<div style="position:relative">{header(False,"index.html")}{hero}</div>' + mid
# index builds its own transparent header inside hero wrapper
page_html_body = body
def page_index():
    url = SITE + '/'
    title = '스카이어닝 전문 시공 스페이스D | 자동 개폐형 스카이어닝·시스템 파고라'
    desc = '스카이어닝 전문 시공 기업 스페이스D. 2026년 현재 시공 현장 2,000곳 돌파, 17년 경험. 리조트·대형 여객선까지 시공한 자동 개폐형 스카이어닝, 방문 실측 상담 1668-3034.'
    page('index.html', title, desc, '', solid=False, script=script, ld=[ORG])
    h = open(OUT + 'index.html').read()
    # replace default header + empty main with hero version
    h = re.sub(r'<header class="">.*?<main>\s*</main>', lambda m: page_html_body, h, flags=re.S)
    open(OUT + 'index.html', 'w').write(h)
page_index()

# ---------- skyawning ----------
faq = [
 ('스카이어닝은 어떤 제품인가요?', '지붕 부분을 리모컨으로 열고 닫을 수 있는 자동 개폐형 차양 시스템입니다. 맑은 날엔 열어서 하늘과 바람을, 비 오는 날엔 닫아서 공간을 그대로 쓸 수 있습니다.'),
 ('어떤 곳에 설치할 수 있나요?', '카페·식당 테라스, 주택 마당과 옥상, 리조트·호텔, 공공시설, 선박 갑판까지 다양한 현장에 시공했습니다. 현장마다 구조가 달라 방문 실측 후 맞춤으로 제안해 드립니다.'),
 ('가격은 어떻게 되나요?', '크기와 현장 조건에 따라 달라집니다. 방문 실측과 상담 후 견적서로 정확하게 안내해 드립니다. 대표전화 1668-3034로 문의해 주세요.'),
 ('시공 후 A/S는 되나요?', '시공 후에도 A/S와 유지보수 상담을 대표전화 1668-3034에서 받습니다.'),
 ('큰 현장도 가능한가요?', '네. 남해 리조트 대형 테라스, 울릉크루즈 대형 여객선 갑판처럼 규모가 큰 현장도 시공한 경험이 있습니다.'),
]
faq_html = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
  {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
body = sub('Sky Awning', '스카이어닝', '리모컨 하나로 지붕을 열고 닫는 자동 개폐형 차양 시스템. 맑은 날엔 하늘을, 비 오는 날엔 공간을 지킵니다.', 'img/nh_sea.jpg', '스카이어닝') + f'''
<section><div class="wrap two">
  <div><p class="en">Why Sky Awning</p><h2>열면 테라스, 닫으면 실내처럼</h2>
  <p class="lead">스카이어닝은 날씨에 따라 지붕을 열고 닫아 야외 공간을 1년 내내 쓸 수 있게 해 줍니다. 스페이스D는 2,000곳이 넘는 현장 경험으로 공간에 꼭 맞는 스카이어닝을 설계하고 시공합니다.</p>
  <div class="cta-row"><a class="btn n" href="tel:16683034">전화 상담 {TEL}</a><a class="btn l" href="projects.html">시공실적 보기</a></div></div>
  <img src="img/nh_in.jpg" alt="넓은 테라스를 덮은 스카이어닝 지붕 내부 모습">
</div>
<div class="wrap"><div class="feats">
  <div><b>자동 개폐</b><span>리모컨으로 지붕을 열고 닫습니다</span></div>
  <div><b>비·햇빛 차단</b><span>비 오는 날도, 한여름 햇볕 아래서도 편안하게</span></div>
  <div><b>현장 맞춤 설계</b><span>방문 실측 후 공간 크기와 구조에 맞춰 제작</span></div>
</div></div></section>
<section style="background:var(--soft)"><div class="wrap">
  <p class="en">Product Types</p><h2>현장에 맞춘 6가지 형태</h2>
  <p class="lead">벽 구조, 공간 크기, 원하는 분위기에 따라 형태를 고릅니다. 모든 형태는 방문 실측 후 현장에 맞춰 제작합니다.</p>
  <div class="types">
    <div><img src="img/types/t1.jpg" alt="스카이어닝 기본형 구조도" loading="lazy"><b>기본형</b><span>벽면 쪽에서 앞쪽 기둥까지 지붕이 열고 닫히는 가장 기본적인 형태입니다. 카페·주택 테라스에 많이 씁니다.</span><em>길이 2~12m · 돌출 2~7m (7m 이상 대형 레일)</em></div>
    <div><img src="img/types/t2.jpg" alt="스카이어닝 프라자형 직선양개 구조도" loading="lazy"><b>프라자형 (직선 양개)</b><span>가운데를 기준으로 양쪽으로 열리는 직선 지붕입니다. 넓은 마당과 리조트 가든에 잘 맞습니다.</span><em>길이 2~12m · 돌출 2~7m (7m 이상 대형 레일)</em></div>
    <div><img src="img/types/t3.jpg" alt="스카이어닝 캔틸레버형 구조도" loading="lazy"><b>캔틸레버형</b><span>앞쪽 기둥 없이 위에서 잡아 주는 형태라 아래 공간이 탁 트입니다. 하역장·통로처럼 기둥이 걸리는 곳에 좋습니다.</span><em>길이 2~12m · 돌출 2~6m</em></div>
    <div><img src="img/types/t4.jpg" alt="스카이어닝 아치형 구조도" loading="lazy"><b>아치형</b><span>지붕이 부드럽게 휘어진 형태로 빗물이 잘 흐르고 외관이 고급스럽습니다.</span><em>길이 2~12m · 대형 레일 적용</em></div>
    <div><img src="img/types/t5.jpg" alt="스카이어닝 트윈형 아치양개 구조도" loading="lazy"><b>트윈형 (아치 양개)</b><span>아치 지붕 두 개가 가운데에서 양쪽으로 열립니다. 대형 레스토랑·리조트 현장에 씁니다.</span><em>길이 2~12m · 대형 레일 적용</em></div>
    <div><img src="img/types/t6.jpg" alt="스카이어닝 돔형 구조도" loading="lazy"><b>돔형</b><span>둥근 돔 모양 지붕으로 호텔 옥상, 루프탑처럼 보이는 모습이 중요한 곳에 어울립니다.</span><em>길이 2~12m · 대형 레일 적용</em></div>
  </div>
  <p class="lead" style="margin-top:28px;font-size:15px">주요 구성: 가이드레일(일반·대형) · 기둥 · 연결대 · 메인바 · 중간바 · 물받이 · 브라켓. 모든 프레임은 알루미늄입니다.</p>
</div></section>
<section><div class="wrap">
  <p class="en">Fabric</p><h2>스카이어닝 원단</h2>
  <img src="img/types/fabric_logo.jpg" alt="Serge Ferrari 원단 인증 마크 (Phthalate Free, GREENGUARD, 리사이클, Swiss Made)" style="max-width:520px;width:100%;margin:8px 0 18px">
  <p class="lead">스카이어닝 지붕에는 프랑스 Serge Ferrari(세르지 페라리)의 6002 원단을 씁니다. 빛이 은은하게 들어오는 투광 원단과 햇빛을 막는 암막 원단 중에서 고를 수 있습니다.</p>
  <div class="feats">
    <div><b>완벽한 방수</b><span>비가 새지 않는 방수 원단, 무광 엠보싱 직조 질감</span></div>
    <div><b>오염 방지</b><span>PVDF 표면 처리로 때가 덜 타고 관리가 쉽습니다</span></div>
    <div><b>강한 내후성</b><span>습기·열·자외선에 강하고 오래 써도 유연함 유지</span></div>
    <div><b>형태 안정성</b><span>잘 늘어나지 않아 주름 모양이 오래 유지됩니다</span></div>
    <div><b>방염 성능</b><span>유럽·미국 방염 기준 충족 (B1, M2, NFPA701 등)</span></div>
    <div><b>환경 성능</b><span>GREENGUARD 인증 · 무(無) 프탈레이트 · 항진균 원단</span></div>
  </div>
  <table class="spec2">
    <tr><th>종류</th><td>투광 (12가지 색) / 암막 (3가지 색) · 상담 때 실물 샘플로 고릅니다</td></tr>
    <tr><th>원사</th><td>550/110 dtex 고강력 폴리에스터</td></tr>
    <tr><th>중량</th><td>투광 630 g/㎡ · 암막 730 g/㎡</td></tr>
    <tr><th>원단 폭</th><td>260 cm</td></tr>
    <tr><th>인장강도</th><td>250/250 daN/5cm (EN ISO 1421)</td></tr>
    <tr><th>인열강도</th><td>20/20 daN (DIN 53.363)</td></tr>
    <tr><th>방염</th><td>B1 (DIN 4102-1) · M2 (NFP 92-506) · NFPA701 Class A · Euroclass B-s2,d0 (EN 13501-1) 등</td></tr>
    <tr><th>환경성능</th><td>GREENGUARD · 무(無) 프탈레이트</td></tr>
    <tr><th>품질관리</th><td>제조사 ISO 9001</td></tr>
  </table>
</div></section>
<section ><div class="wrap">
  <p class="en">Where</p><h2>이런 공간에 시공합니다</h2>
  <div class="uses">
    <div><b>카페·식당 테라스</b><span>날씨와 상관없이 테라스 좌석 운영</span></div>
    <div><b>주택 마당·옥상</b><span>우리 집 야외 거실</span></div>
    <div><b>리조트·호텔</b><span>대형 테라스와 산책로</span></div>
    <div><b>선박·공공시설</b><span>대형 현장도 맡길 수 있는 경험</span></div>
  </div>
</div></section>
<section><div class="wrap">
  <p class="en">FAQ</p><h2>스카이어닝 자주 묻는 질문</h2>
  <div class="faq">{faq_html}</div>
</div></section>'''
page('skyawning.html', '스카이어닝 | 자동 개폐형 지붕 시공 - 스페이스D',
     '스카이어닝은 리모컨으로 지붕을 열고 닫는 자동 개폐형 차양 시스템입니다. 카페 테라스·주택·리조트·선박까지 시공 현장 2,000곳, 스페이스D 1668-3034.',
     body, ld=[faq_ld], img='img/nh_sea.jpg')

# ---------- pergola ----------
body = sub('System Pergola', '시스템 파고라', '루버 날개 각도를 조절해 햇빛과 바람을 다루는 알루미늄 파고라. 마당과 정원, 루프탑에 머물고 싶은 쉼터를 만듭니다.', 'img/cases/sokcho-rooftop-cafe/01.jpg', '시스템 파고라') + f'''
<section><div class="wrap two">
  <div><p class="en">System Pergola</p><h2>날개를 열면 햇살, 닫으면 지붕</h2>
  <p class="lead">시스템 파고라는 알루미늄으로 만든 독립형 야외 구조물입니다. 지붕의 루버(날개) 각도를 조절해 햇빛을 가리거나 바람이 통하게 하고, 날개를 모두 닫으면 비를 막는 지붕이 됩니다. 빗물은 지붕 물받이를 따라 기둥 속으로 내려가 바닥으로 빠집니다.</p>
  <p class="lead">벽이 없는 마당이나 루프탑에도 세울 수 있고, 지붕에 스카이어닝을 더하거나 LED 조명을 넣을 수도 있습니다.</p>
  <div class="cta-row"><a class="btn n" href="tel:16683034">전화 상담 {TEL}</a><a class="btn l" href="projects.html">파고라 시공사례 보기</a></div></div>
  <img src="img/cases/suji-cafe/01.jpg" alt="카페 테라스에 시공한 루버형 시스템 파고라">
</div>
<div class="wrap"><div class="feats">
  <div><b>100% 알루미늄</b><span>녹슬지 않는 알루미늄 구조물로 오래 씁니다</span></div>
  <div><b>차양·통풍 조절</b><span>루버 날개 각도로 햇빛과 바람을 조절</span></div>
  <div><b>기둥 배수</b><span>빗물이 기둥 속으로 빠지는 배수 구조 (시간당 최대 1,260L)</span></div>
  <div><b>튼튼한 구조</b><span>하중 시험 55kg/㎡ · 풍동 시험 25m/s</span></div>
  <div><b>수동 개폐</b><span>전기 공사 없이도 설치할 수 있는 수동식 개폐</span></div>
  <div><b>국내 생산</b><span>국내에서 생산해 공급과 A/S가 빠릅니다</span></div>
</div></div></section>
<section style="background:var(--soft)"><div class="wrap">
  <p class="en">Specification</p><h2>기본 사양</h2>
  <table class="spec2">
    <tr><th>기본 크기</th><td>가로 4,000mm × 세로 4,900mm × 높이 2,500mm (현장에 맞춰 크기 변경 가능)</td></tr>
    <tr><th>주요 재질</th><td>알루미늄</td></tr>
    <tr><th>개폐 방식</th><td>수동식 루버 각도 조절</td></tr>
    <tr><th>배수량</th><td>시간당 1,260L</td></tr>
    <tr><th>하중 시험</th><td>55kg/㎡</td></tr>
    <tr><th>풍동 시험</th><td>25m/s</td></tr>
    <tr><th>색상</th><td>짙은 회색 · 흰색 등 (상담 때 안내)</td></tr>
  </table>
</div></section>
<section><div class="wrap">
  <p class="en">Where</p><h2>이런 공간에 시공합니다</h2>
  <div class="uses">
    <div><b>카페 루프탑·테라스</b><span>바다·정원 전망을 살린 야외 좌석</span></div>
    <div><b>주택 정원·데크</b><span>바비큐와 휴식을 위한 야외 거실</span></div>
    <div><b>수영장 옆 쉼터</b><span>햇빛 양을 조절하는 그늘 공간</span></div>
    <div><b>리조트·상업 공간</b><span>스카이어닝과 함께 쓰는 대형 현장</span></div>
  </div>
</div></section>'''
page('pergola.html', '시스템 파고라 시공 | 스카이어닝 결합 파고라 - 스페이스D',
     '마당·정원·리조트에 세우는 독립형 시스템 파고라. 스카이어닝 지붕을 더해 열고 닫는 파고라로 시공합니다. 스페이스D 상담 1668-3034.',
     body, img='img/cases/sokcho-rooftop-cafe/01.jpg')

# ---------- projects (대표 시공사례, 현장별 상세 페이지) ----------
import sys as _s0; _s0.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cases_data import CASES
extra_css = """
.tabs{display:flex;gap:8px;margin-top:36px;border-bottom:2px solid var(--navy)}
.tabs button{font:inherit;font-weight:700;font-size:17px;padding:14px 22px;border:0;background:none;color:var(--mute);cursor:pointer;border-radius:4px 4px 0 0}
.tabs button.on{background:var(--navy);color:#fff}
.cgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:28px}
.cgrid[hidden]{display:none}
.cgrid a{display:block}.cgrid img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:4px;transition:opacity .2s}.cgrid a:hover img{opacity:.85}
.cgrid b{display:block;font-size:19px;margin-top:12px}.cgrid span{color:var(--mute);font-size:15px}
@media(max-width:900px){.cgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:520px){.cgrid{grid-template-columns:1fr}}
.spec{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:2px solid var(--navy);margin:8px 0 36px}
.spec div{padding:18px 16px 18px 0;border-bottom:1px solid var(--line)}.spec small{display:block;color:var(--mute);font-size:14px}.spec b{font-size:18px}
@media(max-width:700px){.spec{grid-template-columns:1fr}}
.types{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;margin-top:36px}
.types div{border:1px solid var(--line);border-radius:6px;padding:18px;background:#fff}
.types img{width:100%;aspect-ratio:4/3;object-fit:contain;background:#fff}
.types b{display:block;font-size:19px;margin:12px 0 6px}.types span{color:var(--mute);font-size:15px;display:block}
.types em{display:block;font-style:normal;font-size:13px;color:var(--navy);margin-top:10px}
.spec2{width:100%;border-collapse:collapse;margin-top:24px;font-size:15px}.spec2 th,.spec2 td{border-bottom:1px solid var(--line);padding:12px 10px;text-align:left;vertical-align:top}.spec2 th{width:30%;color:var(--navy);font-weight:600;background:var(--soft)}
@media(max-width:800px){.types{grid-template-columns:1fr 1fr}}@media(max-width:520px){.types{grid-template-columns:1fr}}
.cphotos{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:28px}
.cphotos img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:4px}.cphotos img:first-child{grid-column:1/-1;aspect-ratio:16/9}
@media(max-width:600px){.cphotos{grid-template-columns:1fr}}
"""
open(OUT + 'style.css', 'a').write(extra_css)

def card(c):
    return f'<a href="case-{c["slug"]}.html"><img src="img/cases/{c["slug"]}/01.jpg" alt="{c["name"]} {c["type"]} 시공사례" loading="lazy"><b>{c["name"]}</b><span>{c["type"]}</span></a>'
sky = ''.join(card(c) for c in CASES if c['tab'] == 'sky')
per = ''.join(card(c) for c in CASES if c['tab'] == 'pergola') or '<p class="lead" style="grid-column:1/-1">파고라시스템 대표 현장을 곧 올립니다.</p>'
body = sub('Projects', '시공실적', '2026년 현재 시공 현장 2,000곳 돌파. 그중 대표 현장을 골라 사진과 함께 소개합니다.', 'img/nh_drone.jpg', '시공실적') + f'''
<section><div class="wrap">
  <p class="en">Featured Projects</p><h2>대표 시공사례</h2>
  <p class="lead">대형 여객선 갑판, 리조트 대형 테라스처럼 규모가 큰 현장도 맡겨 주셨습니다. 현장을 누르면 사진과 설명을 볼 수 있습니다.</p>
  <div class="tabs" role="tablist"><button class="on" data-t="sky">스카이어닝</button><button data-t="pergola">파고라시스템</button></div>
  <div class="cgrid" data-p="sky">{sky}</div>
  <div class="cgrid" data-p="pergola" hidden>{per}</div>
</div></section>'''
tabjs = '<script>document.querySelectorAll(".tabs button").forEach(b=>b.onclick=()=>{document.querySelectorAll(".tabs button").forEach(x=>x.classList.toggle("on",x===b));document.querySelectorAll(".cgrid").forEach(g=>g.hidden=g.dataset.p!==b.dataset.t)});</script>'
page('projects.html', '스카이어닝 시공사례 | 리조트·여객선 대형 현장 - 스페이스D',
     '울릉크루즈 대형 여객선, 남해 쏠비치 리조트, 강원랜드 야외 레스토랑 등 스페이스D 스카이어닝 대표 시공사례. 2026년 현재 시공 현장 2,000곳 돌파.',
     body, script=tabjs, img='img/cases/ulleung-cruise/01.jpg')

for c in CASES:
    fn = f'case-{c["slug"]}.html'
    photos = ''.join(f'<img src="img/cases/{c["slug"]}/{k:02d}.jpg" alt="{c["name"]} {c["type"]} 시공 사진 {k}" loading="{"eager" if k==1 else "lazy"}">' for k in range(1, c['n']+1))
    vids = ''.join(f'<video src="img/cases/{c["slug"]}/{v}" poster="img/cases/{c["slug"]}/{v[:-4]}.jpg" controls playsinline preload="none" style="width:100%;border-radius:6px;margin:0 0 18px;background:#000"></video>' for v in c.get('videos', []))
    spec = f'<div><small>제품</small><b>{c["type"]}</b></div><div><small>현장</small><b>{c["place"]}</b></div><div><small>크기</small><b>{c["size"] or "현장 맞춤"}</b></div>'
    others = ''.join(card(o) for o in CASES if o['slug'] != c['slug'])[:0]
    body = sub('Project', c['name'], c['type'] + ' 시공사례', f'img/cases/{c["slug"]}/01.jpg', '<a href="projects.html">시공실적</a> › ' + c['name']) + f'''
<section><div class="wrap">
  <div class="spec">{spec}</div>
  <p class="lead">{c["desc"]}</p>
  {vids}<div class="cphotos">{photos}</div>
  <div class="cta-row"><a class="btn n" href="contact.html">우리 현장도 상담받기</a><a class="btn l" href="projects.html">다른 시공사례 보기</a></div>
</div></section>'''
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "시공실적", "item": SITE + "/projects.html"},
        {"@type": "ListItem", "position": 3, "name": c['name'], "item": SITE + "/" + fn}]}
    page(fn, f'{c["name"]} {c["type"]} 시공사례 | 스카이어닝 스페이스D',
         f'{c["name"]}({c["place"]}) {c["type"]} 시공사례. {c["desc"][:60]}', body, ld=[ld], img=f'img/cases/{c["slug"]}/01.jpg')

# ---------- about ----------
body = sub('About Space D', '시공 이력이 증명하는 기업', '스카이어닝 · 시스템 파고라 전문 시공', 'img/h2.jpg', '회사소개') + f'''
<section><div class="wrap" style="max-width:860px">
  <p class="en">Our Story</p><h2>현장을 아는 회사, 스페이스D</h2>
  <p class="lead" style="margin-bottom:16px">스페이스D는 스카이어닝과 시스템 파고라를 전문으로 시공하는 야외 공간 기업입니다. 17년 동안 작은 테라스부터 대형 현장까지 2,000곳이 넘는 현장을 직접 시공해 왔습니다.</p>
  <p class="lead" style="margin-bottom:16px">현장마다 바람, 하중, 배수, 건물 구조가 다릅니다. 직접 방문해 실측하고, 오랜 경험으로 쌓은 노하우로 그 공간에 맞게 설계합니다. 상담부터 시공, A/S까지 한 회사가 끝까지 책임집니다.</p>
  <p class="lead" style="margin-bottom:16px">국내 대기업에서도 규모가 큰 현장을 맡겨 주시는 이유는 하나입니다. 쌓아 온 시공 이력이 실력을 보여 주기 때문입니다.</p>
  <h2 style="font-size:24px;margin-top:40px">주요 시공 분야</h2>
  <p class="lead">호텔·리조트 · 골프장 · 관공서 · 학교 · 기업·공장 · 여객선 · 카페·레스토랑 · 주택</p>
</div></section>'''
page('about.html', '회사소개 | 스카이어닝 시공 17년 스페이스D',
     '시공 이력이 증명하는 기업, 스페이스D. 17년 동안 스카이어닝·시스템 파고라를 시공했고 2026년 현재 시공 현장 2,000곳을 돌파했습니다.',
     body, ld=[ORG], img='img/h2.jpg', cta=False)

# ---------- contact ----------
import sys as _sys; _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contact_block import block as _cblock
body = sub('Customer Center', '상담문의', '방문 실측과 상담을 해 드려요. 양식·전화·카톡 중 편한 방법으로 문의해 주세요.', 'img/nh_sea.jpg', '상담문의') + '<section><div class="wrap">' + _cblock('img/measure.jpg?v=7', SITE + '/thanks.html', '[홈페이지 견적문의] skyawning-korea.com') + '</div></section>'
page('contact.html', '스카이어닝 상담·견적 문의 1668-3034 - 스페이스D',
     '스카이어닝·시스템 파고라 방문 실측과 상담 문의. 대표전화 1668-3034, 실측·상담 후 견적서로 안내합니다.',
     body)

# ---------- thanks ----------
page('thanks.html', '견적문의 접수 완료 | 스페이스D', '견적문의가 접수되었습니다.',
     '<section style="padding:140px 0 120px;text-align:center"><div class="wrap"><h1 style="font-size:30px">견적문의가 접수되었습니다</h1><p style="margin:14px 0 28px">확인 후 빠르게 연락드리겠습니다. 급하시면 1668-3034로 전화 주세요.</p><a class="btn n" href="index.html">처음으로</a></div></section>')
_t = open(OUT + 'thanks.html', encoding='utf-8').read().replace('<head>', '<head>\n<meta name="robots" content="noindex">', 1)
open(OUT + 'thanks.html', 'w', encoding='utf-8').write(_t)

# ---------- sitemap / robots ----------
pages = ['', 'skyawning.html', 'pergola.html', 'projects.html', 'about.html', 'contact.html'] + [f'case-{c["slug"]}.html' for c in CASES]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     ''.join(f'  <url><loc>{SITE}/{p}</loc><lastmod>2026-12-17</lastmod></url>\n' for p in pages) + '</urlset>\n'
open(OUT + 'sitemap.xml', 'w').write(sm)
open(OUT + 'robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
print('ok')
