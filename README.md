# 마음쉼 심리상담센터 정적 사이트

원본 https://mindrest.quv.kr/ (큐샵/QUV 빌더)을 이전용 정적 HTML/CSS로 다시 만든 것입니다.
서버 없이 아무 웹호스팅(Netlify, GitHub Pages, 카페24 등)에 폴더째 올리면 됩니다.

## 페이지
| 파일 | 원본 주소 | 메뉴 |
|---|---|---|
| `index.html` | `/` | 메인 |
| `about.html` | `/about` (= `/2`) | 센터 소개 |
| `guide.html` | `/civil` (= `/3`) | 상담 안내 |
| `test.html` | `/criminal` | 심리검사 |
| `counseling.html` | `/case` | 심리상담 |
| `therapy.html` | `/customer` | 심리치료 |

원본 주소로 들어오는 링크(네이버 블로그 등)를 살리려면 호스팅에서 위 표대로 리다이렉트를 걸어 주세요.

## 이미지
- `img/` 에는 웹용으로 변환한 WebP 44장(합계 약 1.1MB)이 들어 있습니다. 원본 PNG/JPEG(약 32MB)에서 화질 80으로 변환했고, 육안으로는 차이가 없습니다.
- `img-original/` 은 원본 보관용입니다. 호스팅에는 올리지 않아도 됩니다.
- 원본이 다시 필요하면 `bash download-images.sh` 로 `img-original/` 에 받을 수 있습니다(cdn.quv.kr이 살아 있는 동안만).
- 이미지를 새로 바꿀 때도 WebP(가로 1920px 이하, 화질 75~85)로 넣는 것을 권장합니다.

## 수정 방법
- 각 페이지 본문은 `_src/페이지명.html`, 공통 헤더·푸터·메뉴는 `_src/build.py` 에 있습니다.
- 수정 후 사이트 폴더에서 `python3 _src/build.py` 를 실행하면 루트의 html 파일이 다시 만들어집니다. (html을 직접 고쳐도 되지만, 다음 빌드 때 덮어써집니다.)
- 스타일은 `css/style.css` 하나입니다. 메인 색상: 초록 `#3a5340`, 배경 `#f8f4ee`, 헤더/푸터 `#f5efe6`.
- 폰트(Noto Serif KR, 나눔명조, Lato)는 Google Fonts, 아이콘은 Font Awesome 4.7 / Simple Line Icons / Ionicons CDN을 씁니다.

## 원본과 다른 점
- 메인 특징 4칸 아이콘은 비슷한 모양의 SVG로 다시 그렸습니다.
- 상담사 소개의 사람 아이콘은 Simple Line Icons로 대체했습니다.
- 오시는 길 지도는 원본의 API 키를 쓰지 않고, 키가 필요 없는 구글 지도 임베드로 바꿨습니다.
- 큐샵 광고 바, "Powerd by QUV", 로그인/회원가입 메뉴(빌더 기능)는 제외했습니다.
- 상담 안내의 "첫 단주를" 오타를 "첫 단추를"로 고쳤습니다.
- 모바일(900px 이하)에서는 햄버거 메뉴와 1단 레이아웃으로 바뀝니다.

## 검색 노출 · 방문자 분석 · 배포
설정은 모두 `_src/build.py` 맨 위 변수에 있고, 바꾼 뒤 `python3 _src/build.py` 를 실행하면 6페이지와 `sitemap.xml`, `robots.txt` 가 다시 만들어집니다.

| 변수 | 내용 |
|---|---|
| `SITE_URL` | 사이트 주소. GitHub Pages면 `https://아이디.github.io/저장소이름`, 도메인 연결 후엔 `https://도메인` |
| `GOOGLE_VERIFY` | 구글 서치콘솔 → 속성 추가(URL 접두어) → HTML 태그 방식의 `content` 값 |
| `NAVER_VERIFY` | 네이버 서치어드바이저 → 사이트 등록 → HTML 태그 방식의 `content` 값 |
| `GA_ID` | 구글 애널리틱스 4 측정 ID (`G-` 로 시작) |

페이지마다 제목·설명·대표 이미지(`img/og-image.jpg`, 카카오톡·SNS 미리보기)·canonical이 들어가고, 메인에는 지도/검색용 업체 정보(JSON-LD)가 들어갑니다.

### GitHub Pages로 올리기 (도메인 없이)
1. GitHub에서 공개 저장소를 만들고(예: `mindrest-site`) 이 폴더를 올립니다. `img-original/` 은 `.gitignore` 로 제외됩니다.
2. 저장소 Settings → Pages → Branch를 `main` / `/(root)` 로 저장하면 몇 분 뒤 `https://아이디.github.io/mindrest-site/` 로 열립니다.
3. `SITE_URL` 을 그 주소로 바꾸고 다시 빌드해서 올립니다.
4. 서치콘솔·서치어드바이저에 사이트를 등록하고 인증 값을 넣어 빌드·업로드한 뒤 인증 → `sitemap.xml` 주소를 제출합니다.

참고: 저장소 하위 경로(`github.io/저장소`)에서는 `robots.txt` 가 적용되지 않습니다. 사이트맵은 직접 제출하면 되고, 나중에 도메인을 연결하면 `robots.txt` 도 정상 동작합니다. 도메인을 연결하면 검색 등록을 새 주소로 한 번 더 해야 하므로, 도메인 계획이 있으면 연결 후 등록하는 것이 효율적입니다.
