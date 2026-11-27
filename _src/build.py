#!/usr/bin/env python3
"""공통 헤더/푸터를 붙여 _src/*.html 본문으로 최종 페이지를 만듭니다.
사용법: python3 _src/build.py  (사이트 루트에서 실행)"""
import os, json, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_src')

PAGES = [
    # 파일명, 제목, 메뉴 키, 검색 설명(80~120자 권장)
    ('index.html', '마음쉼 심리상담센터', None,
     '서울 영등포구 당산역 인근 마음쉼 심리상담센터입니다. 개인·커플/부부·가족·아동·청소년·기업(EAP) 상담과 심리검사, 심리치료를 따뜻한 공감과 전문성으로 함께합니다.'),
    ('about.html', '센터 소개 | 마음쉼 심리상담센터', 'about',
     '13년 이상의 임상 경험을 가진 임상심리전문가 전순란 센터장과 상담사를 소개합니다. 마음쉼의 상담 공간, 상담 시간, 오시는 길을 안내합니다.'),
    ('guide.html', '상담 안내 | 마음쉼 심리상담센터', 'guide',
     '마음쉼 심리상담센터의 초기상담과 상담 절차(예약 신청, 일정 조율, 초기상담, 맞춤형 상담 방향 안내), 개인정보와 비밀보장 원칙을 안내합니다.'),
    ('test.html', '심리검사 | 마음쉼 심리상담센터', 'test',
     'TCI, MMPI, MBTI, HTP, 동적 가족화, 문장완성검사, 홀랜드 적성탐색, 부모양육태도, 풀배터리 종합검사 등 마음쉼의 심리검사 종류와 추천 대상을 안내합니다.'),
    ('counseling.html', '심리상담 | 마음쉼 심리상담센터', 'counseling',
     '아동, 청소년, 청년, 성인 개인상담과 커플·부부 상담, 가족 상담, 기업(EAP) 상담까지 마음의 어려움에 맞춘 마음쉼의 심리상담 프로그램을 소개합니다.'),
    ('therapy.html', '심리치료 | 마음쉼 심리상담센터', 'therapy',
     '아이들의 감정 표현과 건강한 성장을 돕는 독서치료, 미술치료, 집단 사회성 프로그램의 시간, 인원, 효과를 안내합니다.'),
]

# ---- 사이트 주소 / 검색 등록 / 방문자 분석 설정 ----
# 끝에 / 없이. GitHub Pages면 'https://아이디.github.io/저장소이름', 도메인을 연결하면 'https://도메인'
SITE_URL = 'https://mindrestcenter.github.io/mindrest-site'
SITE_NAME = '마음쉼 심리상담센터'
OG_IMAGE = 'img/og-image.jpg'   # 카카오톡·SNS 공유 미리보기 이미지 (1200x630)
GOOGLE_VERIFY = ''   # 구글 서치콘솔 HTML 태그의 content 값
NAVER_VERIFY = ''    # 네이버 서치어드바이저 HTML 태그의 content 값
GA_ID = 'G-Q0RQJQTWGX'         # 구글 애널리틱스 4 측정 ID (예: G-XXXXXXXXXX). 비우면 분석 코드가 들어가지 않습니다.
# ---------------------------------------------------------------

# ---- 연락처 설정: 여기만 바꾸고 build.py를 다시 실행하세요 ----
TEL = '02-6338-1078'          # 전화/문자에 연결할 번호
TALK_URL = 'https://talk.naver.com/ct/wk7mbpp'   # 네이버 톡톡 주소. 비워 두면 톡톡 버튼이 숨겨집니다.
# ---------------------------------------------------------------

MENU = [('about', 'about.html', '센터 소개'), ('guide', 'guide.html', '상담 안내'),
        ('test', 'test.html', '심리검사'), ('counseling', 'counseling.html', '심리상담'),
        ('therapy', 'therapy.html', '심리치료')]

HEAD = '''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{site}">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{image}">
<meta name="theme-color" content="#3a5340">
{extra}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700&family=Nanum+Myeongjo:wght@400;700&family=Noto+Serif+KR:wght@300;400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/simple-line-icons/2.5.5/css/simple-line-icons.min.css">
<link rel="stylesheet" href="https://unpkg.com/ionicons@4.5.10-0/dist/css/ionicons.min.css">
<link rel="stylesheet" href="css/style.css">
</head>
<body class="page-{key}">
'''

def head_extra(is_home):
    out = ''
    if GOOGLE_VERIFY:
        out += f'<meta name="google-site-verification" content="{GOOGLE_VERIFY}">\n'
    if NAVER_VERIFY:
        out += f'<meta name="naver-site-verification" content="{NAVER_VERIFY}">\n'
    if GA_ID:
        out += (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n'
                '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
                f"gtag('js',new Date());gtag('config','{GA_ID}');</script>\n")
    if is_home:
        ld = {
            "@context": "https://schema.org", "@type": "MedicalBusiness",
            "name": SITE_NAME, "url": SITE_URL + '/', "image": f"{SITE_URL}/{OG_IMAGE}",
            "telephone": "+82-" + TEL.lstrip('0'), "email": "gracehath@hanmail.net",
            "address": {"@type": "PostalAddress", "streetAddress": "영중로 134-1 문성빌딩 4층 402호",
                        "addressLocality": "영등포구", "addressRegion": "서울", "addressCountry": "KR"},
            "openingHoursSpecification": [
                {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "10:00", "closes": "22:00"},
                {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "18:00"}],
            "sameAs": ["https://blog.naver.com/themindrest"]}
        out += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n'
    return out

def header(active):
    links = '\n'.join(
        f'      <a href="{href}"{" class=\"on\"" if k == active else ""}>{label}</a>'
        for k, href, label in MENU)
    return f'''
<header class="header">
  <div class="header-inner">
    <a href="index.html" class="logo">마음쉼 심리상담센터</a>
    <button class="menu-toggle" aria-label="메뉴 열기" aria-expanded="false"><i class="icon-options"></i></button>
    <nav class="gnb">
{links}
    </nav>
  </div>
</header>
'''

FOOTER = '''
<footer class="footer">
  <p><a href="index.html">마음쉼 심리상담센터</a> ｜ <a href="guide.html">상담 안내</a> ｜ <button type="button" class="privacy-open">개인정보처리방침</button></p>
  <p class="copy">© 마음쉼 심리상담센터. All Rights Reserved.</p>
</footer>

<div class="quick-contact" aria-label="상담 문의">
  <button type="button" class="qc-toggle" aria-expanded="false">상담 문의</button>
  <div class="qc-links">
    <a href="tel:{{TEL}}"><i class="fa fa-phone"></i><span>전화</span></a>
    <a href="sms:{{TEL}}"><i class="fa fa-commenting-o"></i><span>문자</span></a>
    {{TALK_BTN}}
  </div>
</div>

<dialog class="privacy-modal" aria-labelledby="privacy-title">
  <button type="button" class="privacy-close" aria-label="닫기">&times;</button>
  <div class="privacy-body">
{{PRIVACY}}
  </div>
  <div class="privacy-foot"><button type="button" class="privacy-close btn-line">닫기</button></div>
</dialog>

<script>
  const pm = document.querySelector('.privacy-modal');
  document.querySelectorAll('.privacy-open').forEach(b => b.addEventListener('click', () => { pm.showModal(); pm.querySelector('.privacy-body').scrollTop = 0; }));
  pm.querySelectorAll('.privacy-close').forEach(b => b.addEventListener('click', () => pm.close()));
  pm.addEventListener('click', e => { if (e.target === pm) pm.close(); });
  const qc = document.querySelector('.qc-toggle');
  qc.addEventListener('click', () => { const o = qc.parentElement.classList.toggle('open'); qc.setAttribute('aria-expanded', o); });
  const t = document.querySelector('.menu-toggle');
  t.addEventListener('click', () => {
    const open = document.body.classList.toggle('nav-open');
    t.setAttribute('aria-expanded', open);
  });
</script>
</body>
</html>
'''

PRIVACY = open(os.path.join(SRC, 'privacy.html'), encoding='utf-8').read().strip()

for fname, title, key, desc in PAGES:
    body = open(os.path.join(SRC, fname), encoding='utf-8').read().strip()
    talk = (f'<a href="{TALK_URL}" target="_blank" rel="noopener"><i class="fa fa-comments-o"></i><span>네이버 톡톡</span></a>' if TALK_URL else '')
    body = body.replace('{{TEL}}', TEL.replace('-', '')).replace('{{TEL_LABEL}}', TEL)
    url = SITE_URL + '/' + ('' if fname == 'index.html' else fname)
    html = HEAD.format(title=title, key=key or 'home', desc=desc, url=url, site=SITE_NAME,
                       image=f'{SITE_URL}/{OG_IMAGE}', extra=head_extra(fname == 'index.html')) \
        + header(key) + '\n' + body + '\n' + FOOTER
    html = html.replace('{{PRIVACY}}', PRIVACY)
    html = html.replace('{{TEL}}', TEL.replace('-', '')).replace('{{TALK_BTN}}', talk)
    open(os.path.join(ROOT, fname), 'w', encoding='utf-8').write(html)
    print('built', fname)

# sitemap.xml / robots.txt
today = datetime.date.today().isoformat()
urls = '\n'.join(
    f'  <url><loc>{SITE_URL}/{"" if f == "index.html" else f}</loc><lastmod>{today}</lastmod>'
    f'<priority>{"1.0" if f == "index.html" else "0.8"}</priority></url>' for f, *_ in PAGES)
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + urls + '\n</urlset>\n')
open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8').write(
    f'User-agent: *\nAllow: /\nDisallow: /_src/\nDisallow: /img-original/\n\nSitemap: {SITE_URL}/sitemap.xml\n')
print('built sitemap.xml, robots.txt')
