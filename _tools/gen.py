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
       ('projects.html', '시공실적'), ('guide.html', '가이드'), ('contact.html', '상담문의')]
# 두목 12-26 "새 홈페이지에도 기존 로고": 기존 홈피 SD 로고(원본 로고244, 글자만 흰색). 되돌리려면 LOGO_IMG = LOGO + '스페이스D'
LOGO_IMG = '<img class="logo-sd" src="img/logo_sd.png" width="216" height="104" alt="스페이스D SD 로고">'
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
    <a class="logo" href="index.html" aria-label="스페이스D 홈">{LOGO_IMG}</a>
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
    <div><a class="fb-btn" href="https://www.facebook.com/profile.php?id=61597258871233" target="_blank" rel="noopener"><span>f</span>페이스북에서 새 현장 보기</a><br>© 2026 스페이스D. All rights reserved.</div>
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
<nav class="mbar" aria-label="바로 상담"><a href="tel:16683034"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.400 11.400 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.500a1 1 0 0 1 1 1c0 1.250.200 2.450.570 3.570a1 1 0 0 1-.250 1z"/></svg>전화</a><a class="k" href="http://pf.kakao.com/_CYgxmX/chat" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3C6.5 3 2 6.6 2 11c0 2.8 1.9 5.3 4.7 6.7l-1 3.6c-.1.3.3.6.6.4l4.2-2.8c.5.1 1 .1 1.5.1 5.5 0 10-3.6 10-8S17.5 3 12 3z"/></svg>카톡</a><a class="p" href="contact.html#photo"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 4 7.200 6H4a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-3.200L15 4zm3 4.500a4.500 4.500 0 1 1 0 9 4.500 4.500 0 0 1 0-9z"/></svg>사진 보내기</a></nav>
<!-- Smartlog -->
<script type="text/javascript">
var hpt_info={{'_account':'UHPT-12873'}};
</script>
<style>#smtg_logo_div{{left:1px!important;right:auto!important;top:auto!important;bottom:1px!important;transform:scale(.7);transform-origin:left bottom}}#smtg_kao_div{{display:none!important}}@media(max-width:900px){{#smtg_logo_div{{display:block!important;position:static!important;transform:none;width:140px;box-sizing:border-box;margin:0 0 4px 4px}}}}</style>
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
# ---- 디자인 개선(두목 12-24): 첫 화면 영상, 시공실적 띠는 실제 사례로, 내릴 때 나타나기 ----
_hv = [('img/hero/open', '남해 리조트 대형 테라스 스카이어닝 지붕이 열리는 모습', '지붕 열림'),
       ('img/hero/ship', '울릉크루즈 대형 여객선 갑판 위 스카이어닝 드론 영상', '울릉크루즈'),
       ('img/hero/night', '야간 조명이 켜진 대형 테라스 스카이어닝 지붕', '야간 조명')]
if all(os.path.exists(os.path.join(OUT, v + '.mp4')) for v, _, _ in _hv):
    _sl = ''.join(f'<div class="slide{" on" if k == 0 else ""}"><video src="{v}.mp4" poster="{v}.jpg" muted playsinline loop preload="{"auto" if k == 0 else "none"}" aria-label="{a}"></video></div>' for k, (v, a, _) in enumerate(_hv))
    hero = re.sub(r'(<section class="hero" id="top">\s*)(<div class="slide.*?</div>\s*)+(?=<div class="copy">)', lambda m: m.group(1) + _sl + '\n  ', hero, flags=re.S)
    _dt = ''.join(f'<button{" class=\"on\"" if k == 0 else ""} aria-label="{k+1}번 영상"><span>{t}</span></button>' for k, (_, _, t) in enumerate(_hv))
    hero = re.sub(r'<div class="dots" id="dots">.*?</div>', f'<div class="dots" id="dots">{_dt}</div>', hero, flags=re.S)
    script = script.replace("slides.forEach((s,k)=>s.classList.toggle('on',k===cur));",
        "slides.forEach((s,k)=>{s.classList.toggle('on',k===cur);const v=s.querySelector('video');if(v){if(k===cur){v.preload='auto';v.currentTime=0;if(!still)v.play().catch(()=>{})}else v.pause()}});")
    script = script.replace("timer=setTimeout(()=>show(cur+1),6000)", "timer=setTimeout(()=>show(cur+1),9000)")
import sys as _s9; _s9.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cases_data as _cd0
_strip = ''.join(f'<a class="case rv" href="case-{c["slug"]}.html"><img src="img/cases/{c["slug"]}/01.jpg" alt="{c["name"]} {c["type"]} 시공사례" loading="lazy"><b>{c["name"]}</b><span>{c["type"]}</span></a>' for c in _cd0.CASES if c['tab'] == 'sky')
mid = re.sub(r'(<div class="strip" id="strip">).*?(</div>\s*</div>\s*</section>)', lambda m: m.group(1) + _strip + '\n    ' + m.group(2), mid, count=1, flags=re.S)
mid = mid.replace('<div class="pics">\n      <img', '<div class="pics">\n      <img class="rv"').replace('<img src="img/sd_night.jpg" alt="야간', '<img class="rv" src="img/sd_night.jpg" alt="야간').replace('<img src="img/ul_in.jpg"', '<img class="rv" src="img/ul_in.jpg"')
script = script.replace("if(!still&&'IntersectionObserver' in window){", """if(!still&&'IntersectionObserver' in window){
    const rv=[...document.querySelectorAll('.rv')];document.documentElement.classList.add('rv-on');
    const io2=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io2.unobserve(en.target)}}),{threshold:.15,rootMargin:'0px 0px -40px 0px'});
    rv.forEach((e,i)=>{e.style.transitionDelay=(i%4)*90+'ms';io2.observe(e)});""",1)
# ---- 첫 화면 시안 9(두목 12-26 "9번을 적용해 줘"): 네 현장 큰 사진 슬라이드. 되돌리려면 HERO9 = False ----
HERO9 = True
_H9 = [('img/hero9/nh03.jpg', 'center', 'NAMHAE', '바다 앞 41m,', '하늘을 여닫는 지붕', '남해 리조트 해변 테라스 · 기본 양개형 + 파고라 · 약 41m × 19m', '남해 리조트', 'case-namhae-solbeach.html', '남해 리조트 해변 테라스 대형 스카이어닝 지붕'),
       ('img/hero9/yp03.jpg', 'center', 'YANGYANG', '수영장 옆 26m,', '건물 지붕을 통째로', '양양 리조트 수영장 옆 대형 지붕 · 기본 양개형 · 26m × 19m', '양양 리조트', 'case-yangyang-pool-terrace.html', '양양 리조트 수영장 옆 대형 스카이어닝 지붕'),
       ('img/hero9/gw05.jpg', 'center', 'JEONGSEON', '44m 아치 지붕,', '리조트 레스토랑을 덮다', '정선 강원랜드 야외 레스토랑 · 아치 양개형 · 44m × 19.6m', '정선 강원랜드', 'case-gangwonland-bbq.html', '정선 강원랜드 야외 레스토랑 아치 양개형 스카이어닝'),
       ('img/hero9/cant2.jpg', 'fit', 'CHEONGJU', '기둥 없이,', '길게 뻗은 지붕', '청주 공장 하역장 · 캔틸레버형 · 앞 기둥 없음', '청주 공장', 'projects.html', '청주 공장 하역장 캔틸레버형 스카이어닝을 아래에서 올려다본 모습')]
if HERO9:
    _h9css = '''<style>
.h9{position:relative;height:100vh;height:100svh;min-height:600px;overflow:hidden;overflow:clip;color:#fff;background:#0b1e2c}
.h9 .hs{position:absolute;inset:0;opacity:0;transition:opacity 1.4s ease;z-index:1}.h9 .hs.on{opacity:1;z-index:2}
.h9 .bgi{position:absolute;inset:0;background-size:cover;background-position:center;transform:scale(1.14);transition:transform 9s linear}.h9 .hs.on .bgi{transform:scale(1.02)}
.h9 .hs:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0007 0,#0000 30%,#0000 45%,#0b1e2cd9 100%)}@media(max-width:760px){.h9 .hs:after{background:linear-gradient(180deg,#0007 0,#0000 22%,#0b1e2c55 40%,#0b1e2ce6 72%,#0b1e2cf2 100%)}.h9 .in{text-shadow:0 1px 3px #000a,0 0 14px #0006}}
.h9 .in{position:absolute;left:5vw;right:5vw;bottom:19vh;z-index:3}
.h9 small{display:inline-block;font-size:14px;letter-spacing:.2em;font-weight:500;margin-bottom:18px;opacity:0;transform:translateY(20px);transition:.9s .3s}
.h9 h1,.h9 .h{font-size:clamp(36px,6vw,88px);line-height:1.12;margin:0;font-weight:900;letter-spacing:-2px;color:#fff}
.h9 .h span{display:block;overflow:hidden}.h9 .h span i{display:block;font-style:normal;transform:translateY(105%);transition:transform 1.1s cubic-bezier(.2,.8,.2,1) .4s}
.h9 .h span:nth-child(2) i{transition-delay:.58s}
.h9 .cap{font-size:15px;line-height:1.7;margin:26px 0 0;border-left:2px solid #F2B705;padding-left:14px;opacity:0;transform:translateY(20px);transition:.9s .9s;color:#fff}
.h9 .cap a{color:#fff;text-decoration:underline;text-underline-offset:3px;margin-left:8px;opacity:.85}
.h9 .hs.on small,.h9 .hs.on .cap{opacity:.95;transform:none}.h9 .hs.on .h span i{transform:none}
.h9 .tabs{position:absolute;left:5vw;right:5vw;bottom:6vh;z-index:5;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.h9 .tabs button{background:none;border:0;color:#fff;text-align:left;cursor:pointer;padding:14px 0 0;position:relative;font:inherit;opacity:.6;transition:.3s}
.h9 .tabs button:before{content:"";position:absolute;left:0;right:0;top:0;height:2px;background:#ffffff40}
.h9 .tabs button i{position:absolute;left:0;top:0;height:2px;width:0;background:#F2B705}
.h9 .tabs button.on{opacity:1}.h9 .tabs button.on i{animation:h9fill 6s linear forwards}
.h9 .tabs b{font-size:13px;color:#F2B705;margin-right:8px}.h9 .tabs span{font-size:15px;font-weight:700}
@keyframes h9fill{to{width:100%}}
.h9 .hcta{position:absolute;right:5vw;top:50%;z-index:5;background:#fff;color:#0E2233;padding:16px 30px;border-radius:50px;font-weight:700;text-decoration:none}
.h9 .hask{position:absolute;right:5vw;top:calc(50% + 72px);z-index:5;color:#fff;text-decoration:none;font-size:15px;line-height:1.5;background:#0b1c2bb8;border:1px solid #ffffff59;border-radius:12px;padding:10px 16px}.h9 .hask b{display:block;font-size:17px}.h9 .hask span{display:block}
.h9 .pause{position:absolute;right:5vw;bottom:calc(6vh + 52px);z-index:5;background:#0004;border:1px solid #fff6;color:#fff;width:40px;height:40px;border-radius:50%;cursor:pointer}
.h9 .hs.fit .bgi{transform:none!important}.h9 .fg{position:absolute;z-index:1;right:4vw;top:100px;width:62vw;height:calc(100vh - 6vh - 164px);object-fit:contain;object-position:right center}.h9:has(.hs.fit.on) .hcta,.h9:has(.hs.fit.on) .hask{opacity:0;pointer-events:none}.h9 .hs.fit .in{left:5vw;right:auto;width:28vw;bottom:auto;top:50%;transform:translateY(-50%)}.h9 .hs.fit .h{font-size:clamp(34px,3.6vw,58px)}
@media(max-width:900px){.h9 .hcta{display:none}.h9 .fg{left:0;right:0;top:72px;bottom:auto;width:100%;height:36vh;object-position:center top}.h9 .hs.fit .in{left:5vw;width:auto;right:5vw;top:auto;bottom:20vh;transform:none}.h9 .pause{bottom:calc(6vh + 120px)}.h9 .tabs{gap:8px}.h9 .tabs span{font-size:12px;display:block}.h9 .tabs b{display:block}.h9 .in{bottom:20vh}
.h9{height:100svh}.h9 .tabs{bottom:84px}.h9 .hask{left:5vw;right:5vw;top:auto;bottom:170px;text-align:left;font-size:14px}@media(max-width:350px){.h9 .hask{font-size:12.5px;letter-spacing:-.3px}}@media(max-width:900px){.h9:has(.hs.fit.on) .hask{opacity:1;pointer-events:auto}.h9 .in,.h9 .hs.fit .in{bottom:254px}.h9 .pause{bottom:auto;top:92px}}
@media(prefers-reduced-motion:reduce){.h9 *{animation:none!important;transition:none!important}.h9 .h span i{transform:none}}
</style>'''
    _hs = ''
    for k, (img, pos, en, l1, l2, cap, tab, href, alt) in enumerate(_H9):
        tag = 'h1' if k == 0 else 'p'
        if pos == 'fit':  # 두목 12-26: 캔틸레버는 어닝 전체가 다 보이게(자르지 않음, 확대 없음), 남는 곳은 같은 사진 흐림
            _bg = f'<div class="bgi" style="background-image:url({img[:-4]}bg.jpg)"></div><img class="fg" src="{img}" alt="{alt}">'
        else:
            _bg = f'<div class="bgi" role="img" aria-label="{alt}" style="background-image:url({img});background-position:{pos}"></div>'
        _hs += (f'<div class="hs{" on" if k == 0 else ""}{" fit" if pos == "fit" else ""}">{_bg}'
                f'<div class="in"><small>SKYAWNING · {en}</small><{tag} class="h"><span><i>{l1}</i></span><span><i>{l2}</i></span></{tag}>'
                f'<p class="cap">{cap}<a href="{href}">자세히 보기</a></p></div></div>')
    _tb = ''.join(f'<button type="button"{" class=\"on\"" if k == 0 else ""} aria-label="{t[6]}"><i></i><b>0{k+1}</b><span>{t[6]}</span></button>' for k, t in enumerate(_H9))
    hero = (_h9css + f'<section class="h9" id="top">{_hs}<a class="hcta" href="contact.html">현장 상담 받기 →</a><a class="hask" href="contact.html#photo"><b>사진 한 장 보내 주세요</b><span>설치할 곳을 보고 맞는 형태를 알려 드려요</span></a>'
            f'<button type="button" class="pause" id="h9ps" aria-label="멈춤">❚❚</button><div class="tabs" id="h9tb">{_tb}</div></section>'
            '<script>(function(){const hero=document.getElementById("top"),HS=[...hero.querySelectorAll(".hs")],TB=[...document.getElementById("h9tb").children],ps=document.getElementById("h9ps");let hi=0,ht,run=!matchMedia("(prefers-reduced-motion: reduce)").matches;'
            'function hshow(i){hi=i;HS.forEach((h,j)=>h.classList.toggle("on",j==i));TB.forEach((b,j)=>{b.classList.remove("on");void b.offsetWidth;b.classList.toggle("on",j==i)});clearTimeout(ht);if(run)ht=setTimeout(()=>hshow((hi+1)%HS.length),6000)}'
            'TB.forEach((b,i)=>b.onclick=()=>hshow(i));'
            'ps.onclick=()=>{run=!run;ps.textContent=run?"❚❚":"▶";ps.setAttribute("aria-label",run?"멈춤":"재생");TB.forEach(b=>b.querySelector("i").style.animationPlayState=run?"running":"paused");if(run)hshow(hi);else clearTimeout(ht)};'
            'let tx=null;hero.addEventListener("touchstart",e=>tx=e.touches[0].clientX,{passive:true});hero.addEventListener("touchend",e=>{if(tx===null)return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>50)hshow((hi+(d<0?1:-1)+HS.length)%HS.length);tx=null});'
            'hshow(0)})()</script>')
    script = script.replace('  show(0);', '  if(slides.length)show(0);', 1)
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


# ---------- 제품정보 (기존 홈피 제품정보 그대로 옮김, 두목 12-17) ----------
_P11 = [('Rafter (L)','가이드레일 (대형)'),('Rafter','가이드레일 (기본형)'),('Post','포스트'),('Support Profile','연결대'),('Puller Profile','메인바'),('Fabric support','중간바'),('Gutter','물받이'),('Bracket - A type','A형 브라켓'),('Bracket - C type','C형 브라켓'),('Bracket - D type','D형 브라켓'),('Bracket - N type','N형 브라켓')]
_PC = [('Rafter','가이드레일 (기본형)'),('Post','포스트'),('Support Profile','연결대'),('Puller Profile','메인바'),('Fabric support','중간바'),('Louver Bar','루버바'),('Cantilever Bracket','캔틸레버 브라켓'),('Cantilever Wall Plate','캔틸레버 벽 플레이트'),('Cantilever Pipe','캔틸레버 파이프')]
_BIG7 = ('7,000mm 이상 가이드레일 대형 적용', 'Rafter Large Type')
_BIGA = ('항상 가이드레일 대형 적용', 'Rafter Large Type')
SKY_TYPES = [
 ('basic','BASIC TYPE','기본형','2,000mm ~ 12,000mm','2,000mm ~ 7,000mm',_BIG7,_P11),
 ('plaza','PLAZA TYPE','프라자형(직선양개)','2,000mm ~ 12,000mm','2,000mm ~ 7,000mm',_BIG7,_P11),
 ('cantilever','CANTILEVER TYPE','캔틸레버형','2,000mm ~ 12,000mm','2,000mm ~ 6,000mm',('전면 기둥 없이 상부에서 스틸 파이프로 가이드레일을 잡아주는 형태','Installation to hold the Rafter with steel pipe without Post'),_PC),
 ('arch','ARCH TYPE','아치형','2,000mm ~ 12,000mm','2,000mm ~',_BIGA,_P11),
 ('twin','TWIN TYPE','트윈형(아치양개)','2,000mm ~ 12,000mm','2,000mm ~',_BIGA,_P11),
 ('dome','DOME TYPE','돔형','2,000mm ~ 12,000mm','2,000mm ~',_BIGA,_P11),
]
def _type_html(i, t):
    key, en, ko, w, pr, note, parts = t
    pl = ''.join(f'<li><img src="img/product/type{i}_{k}.png" alt="{ko} {e} {kn} 단면" loading="lazy"><b>{e}</b><span>{kn}</span></li>' for k, (e, kn) in enumerate(parts, 1))
    return f"""<div class="ptype" id="type-{key}">
  <p class="en">SKY AWNING {en}</p><h3>스카이어닝 {ko}</h3>
  <div class="ptop"><img src="img/product/type{i}.jpg" alt="스카이어닝 {ko} 구조도" loading="lazy">
  <div class="pmod"><h4>MODULE</h4><dl><dt>길이 <small>Width</small></dt><dd>{w}</dd><dt>돌출 <small>Projection</small></dt><dd>{pr}</dd></dl>
  <p class="pnote">{note[0]}<small>{note[1]}</small></p><a class="btn l" href="projects.html">시공사례 보기</a></div></div>
  <h4 class="pdh">PROFILE DETAIL</h4><ul class="parts">{pl}</ul></div>"""
_chips = ''.join(f'<a href="#type-{t[0]}">{t[2]}</a>' for t in SKY_TYPES)
_types = ''.join(_type_html(i, t) for i, t in enumerate(SKY_TYPES, 1))
_clear = [('6002-20183','#fefefc',0),('6002-10387','#ffefcb',0),('6002-20191','#caa88c',0),('6002-20001','#c6ccca',0),('6002-20165','#6a584a',1),('6002-20024','#989da1',1),('6002-20205','#3c3f46',1),('6002-20007','#231f20',1),('6002-20189','#172b50',1),('6002-20184','#04483b',1),('6002-20186','#63212d',1)]
_dark = [('6002-20213','#fefefc',0),('6002-20211','#ffefcb',0),('6002-20209','#c5cbc9',0)]
def _sw(lst): return ''.join(f'<li><div style="background:{c};{"color:#fff;" if w else ""}">{n}</div></li>' for n, c, w in lst)
SKY_PRODUCT = f"""<section><div class="wrap">
  <p class="en">Sky Awning</p><h2>스카이어닝 제품정보</h2>
  <nav class="pchips">{_chips}<a href="#fabric">원단</a></nav>
  {_types}
</div></section>
<section id="fabric" style="background:var(--soft)"><div class="wrap">
  <p class="en">Fabric</p><h2>스카이어닝 원단</h2>
  <div class="two fab">
    <img src="img/product/fabric_main.jpg" alt="Serge Ferrari 원단을 쓴 개폐형 지붕 테라스" loading="lazy">
    <div><h4 class="pdh">SPECIAL ADVANTAGE · 원단 특장점</h4>
    <ul class="adv"><li>완벽한 방수 원단</li><li>무광 엠보싱 처리 직조 섬유 텍스쳐</li><li>오염 방지를 위한 PVDF 표면처리</li><li>강한 형태안정성</li><li>환경성능 : GREENGUARD, 無 프탈레이트</li><li>강한 내후성 – 내습, 내열, 내UV</li><li>장기간 사용에도 유연성 유지</li><li>항진균 제품</li><li>네츄럴 톤 칼라</li></ul>
    <img class="nolim" src="img/product/fabric_certs.jpg" alt="원단 인증 마크" style="max-width:384px;width:100%;margin-top:18px">
    <img class="nolim" src="img/product/fabric_sf.jpg" alt="Serge Ferrari" style="max-width:260px;width:60%;margin-top:14px;display:block"></div>
  </div>
  <h4 class="pdh" style="margin-top:48px">FABRIC COLOR · 원단 칼라</h4>
  <p class="swt">STAM6002 투광</p><ul class="sw">{_sw(_clear)}</ul>
  <p class="swt">STAM6002 암막</p><ul class="sw">{_sw(_dark)}</ul>
  <h4 class="pdh" style="margin-top:48px">INSTRUCTIONS · 사양서</h4>
  <div class="tscroll"><table class="spec2 spec3">
    <tr><th>기술사양</th><th>규격</th><th>6002</th><th>6002 암막</th></tr>
    <tr><td>원사</td><td></td><td>550/110 detex PES HT</td><td>550/110 detex PES HT</td></tr>
    <tr><td>중량</td><td></td><td>630 g/m²</td><td>730 g/m²</td></tr>
    <tr><td>폭</td><td></td><td>260 cm</td><td>260 cm</td></tr>
    <tr><th>물리적 사양</th><th>규격</th><th></th><th></th></tr>
    <tr><td>인장강도</td><td>EN ISO 1421</td><td>250/250 daN/5cm</td><td>250/250 daN/5cm</td></tr>
    <tr><td>인열강도</td><td>DIN 53.363</td><td>20/20 daN</td><td>20/20 daN</td></tr>
    <tr><td>접합</td><td>EN ISO 2311</td><td>8/8 daN/5cm</td><td>8/8 daN/5cm</td></tr>
    <tr><th>방염성능</th><th colspan="3">등급 / 기준</th></tr>
    <tr><td colspan="4">M2 / NFP 92-506 · B1 / DIN 4102-1 · Class2 / UNI9177 · VKF5.3 / SN 198898 · BS 7837 · 1530.3 / AS/NZS Method2 · NFPA701 ClassA · ASTM84 · CSFMT19 · CAN ULS 109 · M2 / UNE23727 · CPAI84 · M2 / NFP92-507 · B1 / DIN 4102-1 · Euroclass 방염성능 B-s2,d0 / EN 13501-1</td></tr>
    <tr><th>관리시스템</th><th colspan="3">규격</th></tr>
    <tr><td>Quality</td><td colspan="3">ISO 9001 · 인증서, 라벨, 워런티, 리사이클링</td></tr>
  </table></div>
</div></section>
"""
PG_PRODUCT = f"""<section><div class="wrap two">
  <div><p class="en">What is COMOREBI?</p><h2>COMOREBI(코모레비)</h2>
  <p class="lead">COMOREBI(코모레비)는 '나뭇잎 사이로 비치는 햇빛'을 의미하는 단어입니다. 과거의 획일화 된 차양시설과 다르게 알루미늄을 주 소재로 하는 COMOREBI는 지붕개폐형 프리미엄 차양시설입니다.</p>
  <p class="lead">완벽한 방수 시스템으로 모든 빗물은 거터를 통해 기둥 하단부로 배출됩니다. 기후 조건이나 개인의 취향에 따라 차양을 조절함으로써 프리미엄한 야외공간을 구성할 수 있습니다.</p>
  <div class="cta-row"><a class="btn n" href="tel:16683034">전화 상담 {TEL}</a><a class="btn l" href="projects.html">파고라 시공사례 보기</a></div></div>
  <table class="spec2" style="margin:0">
    <tr><th>최대 사이즈</th><td>4000mm(가로) × 4900mm(세로) × 2500mm(높이)<br><small>＊사이즈 변경 가능</small></td></tr>
    <tr><th>개폐 시스템</th><td>수동식</td></tr>
    <tr><th>주요재질</th><td>알루미늄</td></tr>
    <tr><th>배수량</th><td>1,260L/h</td></tr>
    <tr><th>하중시험</th><td>55kg/sqm</td></tr>
    <tr><th>풍동시험</th><td>25m/s (9 Beaufort)</td></tr>
    <tr><th>품질보증</th><td>기본프레임 5년, 구동 시스템 2년</td></tr>
  </table>
</div></section>
<section style="padding-top:0"><div class="wrap">
  <p class="en">Product Details</p>
  <img class="pgimg" src="img/product/pg1.jpg" alt="시스템 파고라 COMOREBI 루프탑 설치 모습" loading="lazy">
</div></section>
<section style="background:var(--soft)"><div class="wrap">
  <p class="en">Product Outline</p><h2>제품 개요</h2>
  <div class="two" style="align-items:start">
  <div><h4 class="pdh">IDENTITY · OUTDOOR LIVING SPACE</h4>
  <p class="lead">야외공간은 더 이상 버려진 공간이 아닙니다. 우리의 계획이자 우리의 목표는 궁극적으로 생활 가능한 야외공간을 만드는 것입니다. 스페이스D는 단순 제품 시공에 그치지 않고 보다 특별하고 효율적인 공간을 연출하기 위한 고민을 아끼지 않습니다. 완벽한 야외공간의 창출을 위해 끊임없이 노력해왔습니다. 야외공간은 단순히 기능에 국한된 공간이 아닌 아름다움과, 내구성 나아가 감성이 갖춰져 있는 공간이어야 합니다.</p></div>
  <div><h4 class="pdh">ULTIMATELY DESIGN YOUR OUTDOOR LIFE!</h4>
  <p class="lead">제품을 넘어 작품으로!! 단순히 구조물을 만드는 것이 아닙니다. 간결하고 심플하지만 평범하지 않은 제품. 한치의 오차도 없는 깔끔한 외관 마감을 위해 정성을 다합니다.</p></div>
  </div>
  <img class="pgimg" src="img/product/pg2.jpg" alt="시스템 파고라 색상별 모습" loading="lazy">
  <img class="pgimg" src="img/product/pg3.jpg" alt="시스템 파고라 구성: 기둥 내부 배수, 햇빛 차단, 통풍, LED 간접등, 100% 알루미늄" loading="lazy">
</div></section>
<section><div class="wrap">
  <p class="en">Product Feature</p><h2>제품 특징</h2>
  <div class="feats">
    <div><b>1 소재 <small>Material</small></b><span>100% 알루미늄 구조물<br>반영구적 사용 가능</span></div>
    <div><b>2 배수 <small>Drainage</small></b><span>기둥 하단부로 이어지는 배수 시스템<br>우천 시 최대 시간당 1260L 배수 가능</span></div>
    <div><b>3 차양 <small>Sunshade</small></b><span>블레이드 각도 조절을 통해<br>차양 및 통풍 효과</span></div>
    <div><b>4 작동 <small>Operation</small></b><span>수동식 개폐 장치<br>전기 시설과 관계없이 설치 가능</span></div>
    <div><b>5 안전성 <small>Safety</small></b><span>하중시험 : 55kg/sqm<br>풍동시험 : 25m/s</span></div>
    <div><b>6 생산 <small>Production</small></b><span>국내 생산으로<br>빠른 공급과 A/S 가능</span></div>
  </div>
  <img class="pgimg" src="img/product/pg4.jpg" alt="프레임을 통해 기둥 내부로 배수, 햇빛차단, 통풍" loading="lazy">
  <img class="pgimg" src="img/product/pg5.jpg" alt="시스템 파고라 시공 모습 모음" loading="lazy">
</div></section>
<section style="background:var(--soft)"><div class="wrap">
  <p class="en">Process</p><h2>진행 과정</h2>
  <ol class="psteps"><li><img src="img/product/pg_icon1.png" alt=""><b>문의</b></li><li><img src="img/product/pg_icon2.png" alt=""><b>방문, 실측 후 견적</b></li><li><img src="img/product/pg_icon3.png" alt=""><b>생산 및 가공</b></li><li><img src="img/product/pg_icon4.png" alt=""><b>현장설치</b></li></ol>
</div></section>
"""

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
{SKY_PRODUCT}
<section><div class="wrap">
  <p class="en">FAQ</p><h2>스카이어닝 자주 묻는 질문</h2>
  <div class="faq">{faq_html}</div>
</div></section>'''
page('skyawning.html', '스카이어닝 | 자동 개폐형 지붕 시공 - 스페이스D',
     '스카이어닝은 리모컨으로 지붕을 열고 닫는 자동 개폐형 차양 시스템입니다. 카페 테라스·주택·리조트·선박까지 시공 현장 2,000곳, 스페이스D 1668-3034.',
     body, ld=[faq_ld], img='img/nh_sea.jpg')

# ---------- pergola ----------
body = sub('System Pergola', '시스템 파고라', '루버 날개 각도를 조절해 햇빛과 바람을 다루는 알루미늄 파고라. 마당과 정원, 루프탑에 머물고 싶은 쉼터를 만듭니다.', 'img/cases/sokcho-rooftop-cafe/01.jpg', '시스템 파고라') + f'''
{PG_PRODUCT}'''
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
.pchips{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 8px}.pchips a{border:1.5px solid var(--navy);color:var(--navy);border-radius:30px;padding:8px 16px;font-size:15px;font-weight:600}
.ptype{padding:56px 0;border-bottom:1px solid var(--line);scroll-margin-top:90px}.ptype h3{font-size:clamp(24px,3vw,34px);margin:4px 0 24px;color:var(--navy)}
.ptop{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:36px;align-items:center}.ptop>img{width:100%;background:#fff}
.pmod h4,.pdh{font-size:15px;letter-spacing:.08em;color:var(--navy);margin:0 0 14px}
.pmod dl{display:grid;grid-template-columns:auto 1fr;gap:10px 18px;margin:0 0 16px;border-top:2px solid var(--navy);padding-top:14px}.pmod dt{font-weight:700}.pmod dt small{display:block;color:var(--mute);font-weight:400}.pmod dd{margin:0}
.pnote{background:var(--soft);padding:12px 14px;border-radius:4px;font-size:15px;margin:0 0 18px}.pnote small{display:block;color:var(--mute)}
.parts{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px}
.parts li{border:1px solid var(--line);border-radius:4px;padding:10px;text-align:center;background:#fff}.parts img{width:100%;aspect-ratio:141/187;object-fit:contain}.parts b{display:block;font-size:13px;margin-top:6px}.parts span{font-size:13px;color:var(--mute)}
.two img.nolim{aspect-ratio:auto;object-fit:contain;border-radius:0;height:auto}
.adv{margin:0;padding-left:20px;line-height:2}.fab>img{width:100%;border-radius:4px}
.swt{font-weight:700;margin:18px 0 8px}.sw{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}.sw div{height:64px;border:1px solid var(--line);text-align:right;padding:8px 10px;font-size:13px}
.tscroll{overflow-x:auto}.spec3 th,.spec3 td{width:auto}.spec3 th{background:var(--soft)}
.pgimg{width:100%;display:block;margin-top:28px;border-radius:4px}
.psteps{list-style:none;padding:0;margin:28px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;counter-reset:s}.psteps li{background:#fff;border:1px solid var(--line);border-radius:6px;padding:24px 12px;text-align:center}.psteps img{height:56px}.psteps b{display:block;margin-top:12px}
.feats small{color:var(--mute);font-weight:400;font-size:13px}
@media(max-width:900px){.ptop{grid-template-columns:1fr}.parts{grid-template-columns:repeat(3,minmax(0,1fr))}.sw{grid-template-columns:repeat(3,minmax(0,1fr))}.psteps{grid-template-columns:repeat(2,minmax(0,1fr))}}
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
.hero .slide video{width:100%;height:100%;object-fit:cover;display:block}.rv-on .rv{opacity:0;transform:translateY(28px);transition:opacity .9s ease,transform .9s cubic-bezier(.2,.7,.2,1)}.rv-on .rv.in{opacity:1;transform:none}a.case{color:inherit;text-decoration:none;display:block}
.vpair{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin:34px 0 0}.vcol{background:#fff;border:1px solid var(--line);border-radius:8px;padding:18px}.vcol.ai{background:#fffaf0;border-color:#f1dfb8}.vcol b{display:block;font-size:19px;margin:10px 0 12px}.vcol video{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:6px;background:#000;display:block}.vcol p{font-size:14px;color:#5c6b78;margin:10px 0 0;line-height:1.6}@media(max-width:800px){.vpair{grid-template-columns:1fr;gap:16px}.vcol{padding:14px}}
.msec .cphotos img:nth-child(even):last-child{grid-column:1/-1;aspect-ratio:16/9}.msec{margin:44px 0 0}.mhead{margin:0 0 18px}.mhead h2{font-size:26px;margin:8px 0 6px}.mhead p{color:#5c6b78;font-size:15.5px;margin:0}
.ytlink{display:inline-block;margin-top:10px;font-size:14px;font-weight:700;color:#c4302b;text-decoration:none}.ytlink:hover{text-decoration:underline}
.mtag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.02em;padding:5px 12px;border-radius:99px}.mtag.real{background:#e6eef8;color:#08397C}.mtag.aitag{background:#fff2d6;color:#8a5a00}
.msec.ai{background:#f6f8fb;border:1px solid var(--line);border-radius:8px;padding:28px}.aivid{margin:0}.aivid video{width:100%;border-radius:6px;background:#000;display:block}.aivid figcaption{font-size:14px;color:#5c6b78;margin-top:10px;line-height:1.6}
@media(max-width:600px){.msec.ai{padding:18px 14px}.mhead h2{font-size:22px}}
.fb-btn{display:inline-flex;align-items:center;gap:8px;background:#1877F2;color:#fff!important;font-weight:700;font-size:14px;padding:9px 18px;border-radius:22px;text-decoration:none;margin:0 0 10px}.fb-btn span{display:inline-flex;justify-content:center;width:20px;height:20px;border-radius:50%;background:#fff;color:#1877F2;font:900 15px/20px Arial,sans-serif}
.cstory{max-width:820px;margin:44px 0 10px}.cstory h2{font-size:26px;margin:0 0 16px}.cstory h3{font-size:19px;margin:30px 0 10px}.cstory p{font-size:16.5px;line-height:1.85;color:#333;margin:0 0 14px}.cstory a{color:#08397C;font-weight:700}.crel-h{font-size:22px;margin:56px 0 18px}
"""
# 두목 12-29: 스마트로그가 따로 띄우는 둥근 TALK 버튼(오픈채팅)은 중복이라 숨기고, 부정클릭방지 표시는 폰에서 맨 아래로
# 두목 12-29: 폰 아래에 전화·카톡·사진 보내기 버튼 (노란 카톡 동그라미는 폰에서 숨김)
extra_css += '''
.mbar{display:none}
@media(max-width:900px){#sd-kakao{display:none!important}
.mbar{gap:0;position:fixed;left:0;right:0;bottom:0;z-index:99998;display:grid;grid-template-columns:1fr 1fr 1.45fr;background:#0E2233;padding-bottom:env(safe-area-inset-bottom);box-shadow:0 -4px 16px #0003}
.mbar a{display:flex;align-items:center;justify-content:center;gap:7px;height:60px;color:#fff;font-size:17px;font-weight:700;text-decoration:none;white-space:nowrap}
.mbar a.k{background:#fee500;color:#191919}.mbar a.p{background:#F2B705;color:#0E2233}
.mbar svg{width:21px;height:21px;fill:currentColor;flex:none}
body{padding-bottom:calc(60px + env(safe-area-inset-bottom))}}
@media(max-width:350px){.mbar a{font-size:15px;gap:5px}}
'''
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

# 12-26 두목 "필요한 건 바로 적용": 시공사례 화면에서 내릴 때 사진·글이 부드럽게 올라옴(움직임 줄이기 설정이면 안 움직임). 되돌리기: _CASE_RV = ''
_AI_YT = {"namhae-solbeach": "mzrPMe7BcnY"}  # AI 연출 영상 유튜브 주소
_CASE_RV = """<script>(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window))return;
var el=[].slice.call(document.querySelectorAll('.cphotos img,.aivid,.cstory,.crel a,.mhead'));document.documentElement.classList.add('rv-on');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -30px 0px'});
el.forEach(function(e,i){e.classList.add('rv');e.style.transitionDelay=(i%2)*90+'ms';io.observe(e)})})();</script>"""
for c in CASES:
    fn = f'case-{c["slug"]}.html'
    photos = ''.join(f'<img src="img/cases/{c["slug"]}/{k:02d}.jpg" alt="{c["name"]} {c["type"]} 시공 사진 {k} ({c["place"]}) - 스페이스D 스카이어닝" loading="{"eager" if k==1 else "lazy"}">' for k in range(1, c['n']+1))
    vids = ''.join(f'<video src="img/cases/{c["slug"]}/{v}" poster="img/cases/{c["slug"]}/{v[:-4]}.jpg" controls playsinline preload="none" style="width:100%;border-radius:6px;margin:0 0 18px;background:#000"></video>' for v in c.get('videos', []))
    # 두목 12-26: 실제 시공 사진 + 'AI로 연출한 활용 모습' 영상(있을 때만). 파일 img/cases/<slug>/ai_video.mp4(+ai_video.jpg), 두목 OK 후에만 넣기
    _aivid = ''
    _media = f'{vids}<div class="cphotos">{photos}</div>'
    if os.path.exists(os.path.join(OUT, f'img/cases/{c["slug"]}/ai_video.mp4')):
        # 두목 12-26 "윗쪽에 실제 영상과 AI 영상을 나란히": 위 = 영상 두 개 나란히(실제 촬영 | AI 연출), 아래 = 실제 사진. 휴대폰은 위아래
        _rv = c.get('videos', [])
        _real = (f'<div class="vcol"><span class="mtag real">실제 촬영</span><b>실제 시공 영상</b><video src="img/cases/{c["slug"]}/{_rv[0]}" poster="img/cases/{c["slug"]}/{_rv[0][:-4]}.jpg" controls playsinline preload="none"></video>'
                 f'<p>스페이스D가 시공한 현장을 그대로 찍은 영상입니다.</p></div>') if _rv else ''
        _ai = (f'<div class="vcol ai"><span class="mtag aitag">AI 연출</span><b>이 공간, 이렇게 쓰여요</b><video src="img/cases/{c["slug"]}/ai_video.mp4" poster="img/cases/{c["slug"]}/ai_video.jpg" controls playsinline preload="none"></video>'
               f'<p>※ 이 공간의 활용 모습을 AI로 연출했습니다. 실제 시공 모습은 옆 영상과 아래 사진에서 볼 수 있습니다.</p>'
               + (f'<a class="ytlink" href="https://www.youtube.com/watch?v={_AI_YT[c["slug"]]}" target="_blank" rel="noopener">▶ 유튜브에서 크게 보기</a>' if c["slug"] in _AI_YT else '')
               + '</div>')
        _media = (f'<div class="vpair">{_real}{_ai}</div>'
                  f'<div class="msec"><div class="mhead"><span class="mtag real">실제 촬영</span><h2>실제 시공 사진</h2><p>스페이스D가 시공한 현장을 그대로 찍은 사진입니다.</p></div><div class="cphotos">{photos}</div></div>')
    spec = f'<div><small>제품</small><b>{c["type"]}</b></div><div><small>현장</small><b>{c["place"]}</b></div><div><small>크기</small><b>{c["size"] or "현장 맞춤"}</b></div>'
    import cases_body as _cb
    _paras = ''.join(f'<p>{t}</p>' for t in _cb.BODY.get(c['slug'], []))
    if c['tab'] == 'sky':
        _ti = _cb.type_info(c['type'])
        _info = (f'<h3>{c["type"].split(" +")[0]}이란?</h3><p>{_ti}</p>' if _ti else '') + f'<h3>스카이어닝이란?</h3><p>{_cb.COMMON}</p><p><a href="skyawning.html">스카이어닝 형태별 제품 정보 보기 ›</a></p>'
    else:
        _info = f'<h3>시스템 파고라란?</h3><p>{_cb.PERGOLA_INFO}</p><p><a href="pergola.html">시스템 파고라 제품 정보 보기 ›</a></p>'
    _story = f'<div class="cstory"><h2>현장 소개</h2>{_paras}{_info}</div>' if _paras else ''
    _key = next((k for k, _ in _cb.TYPE_INFO if k in c['type']), None) if c['tab'] == 'sky' else None
    _rel = [o for o in CASES if o['slug'] != c['slug'] and o['tab'] == c['tab'] and (_key is None or _key in o['type'])][:3]
    if len(_rel) < 3:
        _rel += [o for o in CASES if o['slug'] != c['slug'] and o['tab'] == c['tab'] and o not in _rel][:3 - len(_rel)]
    _relhtml = f'<h2 class="crel-h">비슷한 시공사례</h2><div class="cgrid crel">{"".join(card(o) for o in _rel)}</div>'
    others = ''.join(card(o) for o in CASES if o['slug'] != c['slug'])[:0]
    body = sub('Project', c['name'], c['type'] + ' 시공사례', f'img/cases/{c["slug"]}/01.jpg', '<a href="projects.html">시공실적</a> › ' + c['name']) + f'''
<section><div class="wrap">
  <div class="spec">{spec}</div>
  <p class="lead">{c["desc"]}</p>
  {_media}{_aivid}
  {_story}
  <div class="cta-row"><a class="btn n" href="contact.html">우리 현장도 상담받기</a><a class="btn l" href="projects.html">다른 시공사례 보기</a></div>
  {_relhtml}
</div></section>'''
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "시공실적", "item": SITE + "/projects.html"},
        {"@type": "ListItem", "position": 3, "name": c['name'], "item": SITE + "/" + fn}]}
    page(fn, f'{c["name"]} {c["type"]} 시공사례 | 스카이어닝 스페이스D',
         f'{c["name"]}({c["place"]}) {c["type"]} 시공사례. {c["desc"][:60]}', body, ld=[ld], img=f'img/cases/{c["slug"]}/01.jpg', script=_CASE_RV)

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

# ---------- 스카이어닝 가이드 (구글 검색용 안내 글, 구글 노출 스레드 관리) ----------
from guides_data import GUIDES
open(OUT + 'style.css', 'a').write("""
.gdoc{max-width:820px}.gdoc h2{font-size:clamp(22px,2.6vw,28px);margin:44px 0 14px;color:var(--navy)}.gdoc p{font-size:17px;line-height:1.9;color:#333;margin:0 0 14px}.gdoc a{color:#0a63c9;text-decoration:underline}
.gdoc .glead{font-size:19px;color:#222;border-left:4px solid var(--sky);padding-left:16px}
.glist{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:36px}.glist a{display:block;border:1px solid var(--line);border-radius:6px;overflow:hidden;background:#fff}
.glist img{width:100%;aspect-ratio:16/9;object-fit:cover}.glist b{display:block;font-size:20px;padding:16px 18px 4px;color:var(--navy)}.glist span{display:block;color:var(--mute);font-size:15px;padding:0 18px 18px}
@media(max-width:700px){.glist{grid-template-columns:1fr}}
""")
_cmap = {c['slug']: c for c in CASES}
for g in GUIDES:
    fn = f'guide-{g["slug"]}.html'
    secs = ''.join(f'<h2>{h}</h2>' + ''.join(f'<p>{t}</p>' for t in ps) for h, ps in g['sections'])
    gfaq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in g['faq'])
    rel = ''.join(card(_cmap[k]) for k in g['cases'] if k in _cmap)
    more = ''.join(f'<a href="guide-{o["slug"]}.html"><img src="{o["img"]}" alt="{o["h1"]}" loading="lazy"><b>{o["h1"]}</b><span>{o["desc"][:60]}…</span></a>' for o in GUIDES if o['slug'] != g['slug'])[:100000]
    body = sub('Sky Awning Guide', g['h1'], g['desc'][:80] + ('…' if len(g['desc']) > 80 else ''), g['img'], '<a href="guide.html">스카이어닝 가이드</a> › ' + g['h1']) + f'''
<section><div class="wrap">
  <article class="gdoc"><p class="glead">{g["lead"]}</p>{secs}</article>
  <div class="cta-row"><a class="btn n" href="contact.html">우리 공간 상담받기</a><a class="btn l" href="tel:16683034">전화 {TEL}</a></div>
</div></section>
<section style="background:var(--soft)"><div class="wrap">
  <p class="en">Projects</p><h2>관련 시공사례</h2><div class="cgrid">{rel}</div>
</div></section>
<section><div class="wrap">
  <p class="en">FAQ</p><h2>자주 묻는 질문</h2><div class="faq">{gfaq}</div>
  <h2 style="margin-top:56px">다른 스카이어닝 가이드</h2><div class="glist">{more}</div>
</div></section>'''
    lds = [{"@context": "https://schema.org", "@type": "Article", "headline": g['h1'], "description": g['desc'],
            "image": SITE + '/' + g['img'], "author": {"@type": "Organization", "name": "스페이스D"},
            "publisher": {"@type": "Organization", "name": "스페이스D", "url": SITE + "/"}, "mainEntityOfPage": SITE + '/' + fn,
            "datePublished": "2026-12-26"},
           {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g['faq']]},
           {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "스카이어닝 가이드", "item": SITE + "/guide.html"},
            {"@type": "ListItem", "position": 3, "name": g['h1'], "item": SITE + "/" + fn}]}]
    page(fn, g['title'], g['desc'], body, ld=lds, img=g['img'])
_gl = ''.join(f'<a href="guide-{g["slug"]}.html"><img src="{g["img"]}" alt="{g["h1"]}" loading="lazy"><b>{g["h1"]}</b><span>{g["desc"][:70]}…</span></a>' for g in GUIDES)
body = sub('Sky Awning Guide', '스카이어닝 가이드', '스카이어닝을 알아볼 때 많이 묻는 것들을 시공 현장 경험으로 정리했습니다.', 'img/nh_sea.jpg', '스카이어닝 가이드') + f'''
<section><div class="wrap"><p class="en">Guide</p><h2>스카이어닝, 이것부터 알아보세요</h2>
<p class="lead">종류, 시스템 파고라와의 차이, 설치 전 확인할 것, 견적이 달라지는 이유까지. 2026년 현재 시공 현장 2,000곳 돌파, 스페이스D가 정리했습니다.</p>
<div class="glist">{_gl}</div></div></section>'''
page('guide.html', '스카이어닝 가이드 | 종류·차이·설치 전 확인·견적 - 스페이스D',
     '스카이어닝 종류, 시스템 파고라와 차이, 설치 전 확인할 것, 견적이 달라지는 이유, 접이식 어닝과 차이를 정리한 스페이스D 스카이어닝 가이드.',
     body, img='img/nh_sea.jpg')
# ---------- sitemap / robots ----------
pages = ['', 'skyawning.html', 'pergola.html', 'projects.html', 'about.html', 'contact.html', 'guide.html'] + [f'guide-{g["slug"]}.html' for g in GUIDES] + [f'case-{c["slug"]}.html' for c in CASES]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     ''.join(f'  <url><loc>{SITE}/{p}</loc><lastmod>2026-12-17</lastmod></url>\n' for p in pages) + '</urlset>\n'
open(OUT + 'sitemap.xml', 'w').write(sm)
open(OUT + 'robots.txt', 'w').write(f'User-agent: *\nDisallow: /gbp/\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
print('ok')
