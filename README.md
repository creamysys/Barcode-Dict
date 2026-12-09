# 바코드 사전

자주 쓰는 바코드를 용도별 탭에 모아 두고, 필요할 때 화면에 크게 띄워 스캐너로 찍게 하는 현장용 앱.
폰 홈 화면의 Barcodes 앱(스캔 등록 인식률 나쁨·탭 정리 불가·30초 광고)을 대체한다.

## 파일 구성
- `index.html` — 앱 전체 (Code128·QR 생성 내장, 외부 라이브러리 없음)
- `manifest.webmanifest`, `sw.js` — 설치형 웹앱·오프라인 동작
- `icons/` — 앱 아이콘 (192·512·maskable·apple-touch·favicon)
- `font/` — Pretendard GOV Variable (외부 CDN 안 씀)

## 배포
`main`에 push하면 GitHub Actions가 Cloudflare Pages `barcode-dict`에 자동 배포.
시크릿: `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`.

## 지키는 동작
- 데이터는 이 기기 브라우저에만 저장 (localStorage 키 `barcode-dict-v1`) — 백업/복원은 JSON 파일
- 바코드 등록: 카메라 스캔(BarcodeDetector) → 안 되면 사진으로 스캔 → 직접 입력
- 탭 = 상황(기본: ACR 입고·문제처리·재고조사·로그인). 그 상황에 필요한 바코드를 모아 보여줌. 바코드 하나를 여러 상황에 넣을 수 있음(폴더와 다른 점). 밀어서 이동·순서 변경, '값 숨기기'로 비밀번호 같은 값 가림
- 크게 보기 화면에선 화면 꺼짐 방지(wake lock)
- 화면 하단 버전(`v1.0 · 날짜`)을 7번 누르면 개발자 옵션
- 서비스 워커: 화면은 1.5초 안에 안 오면 저장본, 나머지 파일은 저장본 우선
