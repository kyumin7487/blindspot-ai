<div align="center">
  <h1>BLINDSPOT AI</h1>
  <p><strong>시설물 안전관리 증거 공백 탐지 및 후속 검증 지원</strong></p>
  <p>Find the missing evidence. Turn it into action.</p>
  <p>v1.0 · Contest Prototype · HTML / CSS / JavaScript · Node.js · Ollama</p>
</div>

![BLINDSPOT AI 종합 대시보드](assets/screenshots/01-dashboard.png)

> 2026 국토안전관리원 AI·공공데이터·정보공개 대국민 혁신 아이디어 공모전 제안용 독립 프로토타입입니다. 국토안전관리원의 공식 서비스가 아닙니다. 화면의 시설물 및 수치는 가상 시연 데이터입니다.

## 프로젝트 소개

시설물 안전관리에서는 손상 발견뿐 아니라 보수·보강 이후 확인에 필요한 근거의 연결이 중요합니다. BLINDSPOT AI는 기존 FMS를 대체하지 않고, 점검·진단·보수·검증 기록의 연계를 지원하여 제공된 자료에서 확인되지 않는 근거를 후속 검토 과업으로 전환하는 서비스입니다. 실제 현장의 정보 공백 발생률은 아직 검증하지 않았으며, 기관 협력 시범사업을 통해 검증해야 하는 업무 가설입니다.

- **Evidence first** — 원문 근거와 출처를 보존하며 미확인 기록을 실제 미조치 또는 위험 확정과 구분합니다.
- **Human in the loop** — AI 추출 결과는 담당자가 원문과 대조하여 승인한 경우에만 문서 교차검증에 사용합니다.
- **From findings to action** — 검토 후보를 담당자 배정, 처리 기한, 의견, 보고서까지 연결합니다.

## 빠른 체험

압축을 풀고 `index.html`을 열면 설치 없이 실행됩니다. 상단 **심사위원용 시연 시작**을 선택하면 독립된 가상 작업공간에서 6단계 체험을 시작할 수 있습니다. 기존 일반 작업공간은 변경하지 않습니다. 시연 결과는 현재 탭에만 유지되므로 필요하면 보고서나 백업을 내려받으세요.

![6단계 심사위원용 시연](assets/screenshots/02-guided-demo.png)

| 단계 | 체험 내용 |
| --- | --- |
| 01 종합 대시보드 | 가상 기록의 증거 공백과 검토 현황 확인 |
| 02 증거 공백 검토 | DEMO-A 원문 확인, 담당자·기한·검토 의견 저장 |
| 03 시설물 지도 | 가상 위치 및 시설물 관리 이력 탐색 |
| 04 데이터 관리 | 공식 공공데이터 출처 및 입력 구조 확인 |
| 05 AI 문서 분석 | 가상 문서 3건 불러오기, 근거 후보 검토 및 승인 |
| 06 과업 및 보고서 | 검토 일정과 처리 이력 확인, HTML 보고서·CSV·JSON 다운로드 |

가상 문서 후보는 사전 정의된 예시이며 실제 모델 호출 결과가 아닙니다. 실제 AI 및 API는 로컬 실행 환경에서 별도로 연결해야 합니다.

## 주요 기능

### 01. 증거 공백 검토

![증거 공백 검토 화면](assets/screenshots/03-evidence-review.png)

동일 시설물·부재 단위의 손상, 보수, 검증 기록을 비교하여 근거 확인 후보를 생성합니다. 보수 후 검증 근거가 확인되지 않는 경우 추가 자료 확인 과업을 제시합니다. 식별정보가 부족하면 임의로 연결하지 않고 검토 보류로 분류합니다.

### 02. 시설물 지도 및 이력

![시설물 지도 및 관리 이력](assets/screenshots/04-facility-map.png)

지역별 검토 후보, 시설물 목록 및 관리 이력을 함께 탐색합니다. 배경은 Natural Earth 저해상도 개략도이며 좌표가 없거나 충돌하는 기록은 지도에 표시하지 않습니다. 지도와 집계는 실제 위험도나 발생률을 뜻하지 않습니다.

### 03. 공공데이터 연계

공식 명세에 맞춘 CSV 가져오기, 출처 추적, 데이터 품질 검사, 선택형 API 어댑터를 제공합니다. [데이터 관리 화면 보기](assets/screenshots/05-public-data.png)

| 데이터 | 제공기관 | 지원 범위 |
| --- | --- | --- |
| [시설물 점검진단이력](https://www.data.go.kr/data/15130443/fileData.do) | 국토교통부 | CSV 수동 가져오기 |
| [기반시설 관리실행계획 점검 진단 항목](https://www.data.go.kr/data/15125672/fileData.do) | 국토안전관리원 | CSV 참조표 |
| [노후화된 공공시설물현황](https://www.data.go.kr/data/15017291/openapi.do) | 국토안전관리원 | 로컬 API 어댑터 구현, 인증 응답 미검증 |
| [시설물 보수보강이력](https://www.data.go.kr/data/15061063/openapi.do) | 국토교통부 | 후속 연계 대상 |

실제 공공데이터 원본 및 인증키는 포함하지 않습니다. FMS 내부 연계에는 기관 협조가 필요합니다.

### 04. AI 문서 분석 및 교차검증

![AI 문서 분석 및 근거 후보 검토](assets/screenshots/06-document-analysis.png)

복수 문서를 등록하고 Ollama로 근거 후보를 추출하도록 설계했습니다. 원문 인용 위치와 일자를 검증하며, 담당자가 승인한 기록만 분석에 반영합니다. 텍스트 PDF의 페이지별 추출을 지원합니다(로컬 Poppler 필요). 실제 Ollama 추론은 미검증입니다.

### 05. 검토 과업 및 보고서

![검토 과업 및 보고서](assets/screenshots/07-workflow-report.png)

담당자, 내부 처리 기한, 처리 상태와 변경 이력을 관리합니다. 보고서 HTML은 브라우저의 인쇄 기능으로 PDF 저장이 가능하며 과업 목록 CSV, 작업공간 JSON 백업·복원도 지원합니다. 일반 작업공간은 브라우저 저장소 기반이며 다중 사용자 인증이나 중앙 DB는 제공하지 않습니다.

## 시스템 구조

```mermaid
flowchart TD
    A[공공데이터 CSV / API] --> C[정규화 및 식별정보 검증]
    B[안전점검 · 보수 · 검증 문서] --> D[Ollama 근거 추출]
    D --> E[원문 대조 및 담당자 승인]
    E --> C
    C --> F[규칙 기반 증거 공백 분석]
    F --> G[검토 후보 및 후속 과업]
    G --> H[대시보드 · 지도 · 검토 보고서]
```

## 로컬 실행

Node.js 18 이상에서 별도 npm 의존성 설치 없이 실행할 수 있습니다.

```bash
npm start
```

브라우저에서 `http://localhost:8787` 접속. 시연 모드: `http://localhost:8787/?demo=1`.

### 로컬 생성형 AI 연결 (선택)

[Ollama](https://ollama.com/download/mac)를 설치·실행한 후:

```bash
ollama pull qwen2.5:7b
npm start
```

AI 문서 분석 → 모델 연결 확인을 선택합니다. 텍스트 PDF를 가져오려면 Mac에서 `brew install poppler`를 실행하세요. 스캔 전용 PDF는 OCR로 텍스트 레이어를 준비해야 합니다.

### 공공데이터 API 연결 (선택)

공공데이터포털에서 15017291 활용신청 및 인증키 발급 후 Mac 터미널에서 다음을 실행합니다.

```bash
printf '공공데이터 인증키: '
read -s PUBLIC_DATA_SERVICE_KEY
export PUBLIC_DATA_SERVICE_KEY
printf '\n'
npm start
```

데이터 관리 → 국토안전관리원 API 조회를 사용합니다. 인증키를 소스코드, README 또는 GitHub에 포함하지 마세요. 실제 API 응답 검증이 필요합니다.

더 자세한 입력 형식, 모델 설정, 검토 방법은 [상세 사용 가이드](docs/USAGE.md)를 참고하세요.

## GitHub 배포

공모전의 미발표 순수 창작물 요건과 외부 링크 제출 가능 여부를 담당 기관에 확인한 뒤에만 공개하세요. Private 저장소라도 Pages 사이트 자체는 공개될 수 있습니다. 확인 전에는 저장소만 비공개로 보관하고 외부에 배포하지 마세요.

1. GitHub에서 `blindspot-ai` 저장소를 생성하고 **이 폴더 내부 파일 전체**를 저장소 루트에 올립니다. `.github` 등 숨김 파일도 포함합니다.
2. 공개 허용을 확인한 뒤 Settings → Pages → Build and deployment → Source를 **GitHub Actions**로 설정합니다.
3. Actions → **Publish BLINDSPOT AI demo** → Run workflow를 선택합니다. 테스트가 통과한 정적 파일만 배포합니다. 자동 공개를 방지하기 위해 수동 실행 방식으로 설정했습니다.
4. 성공 후 Pages에 표시된 주소를 확인하고 `?demo=1`을 붙인 링크를 제출 자료에 사용합니다. 실제 주소 접속을 검증한 뒤 기획서에 기재하세요.

GitHub Pages에서는 정적 가상 시연과 CSV 가져오기, 검토, 지도, 내보내기만 지원합니다. 서버 기반 API, 실제 AI 추론 및 PDF 추출은 로컬 서버가 필요합니다. [GitHub Pages 공식 안내](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## 검증 및 제한사항

```bash
npm test
```

기본 분석, 공공데이터 모의 응답, 문서 근거 및 승인, 지도, 과업 및 백업, 정적 파일 검증 테스트가 포함되어 있습니다. Chromium 인라인 테스트는 선택적으로 `python tests/browser_check.py`로 실행할 수 있습니다(Python Playwright 및 Chromium 필요). 스크린샷은 실제 구현된 UI의 가상 사례를 캡처한 것입니다.

- 실제 AI 추론 및 공공데이터 인증 응답 미검증, 공식 CSV 원본 미확보.
- 브라우저 URL 탐색 제한으로 인라인 HTML/JS 및 모의 저장소를 사용한 테스트이며 실제 URL 배포·재접속은 미검증.
- 구조 안전성, 안전등급 및 법정 점검 적정성을 자동 판단하지 않음.
- 실사용 시 기관 권한, 데이터 보호, 전문가 검토 및 성능 실증 필요.

## 개발 이력

| 버전 | 내용 |
| --- | --- |
| v0.1 | 증거 공백 분석 엔진 |
| v0.2 | 업무용 대시보드 및 검토 UI |
| v0.3 | 공공데이터 어댑터 |
| v0.4 | AI 문서 분석 및 교차검증 |
| v0.5 | 시설물 지도 및 관리 이력 |
| v0.6 | 검토 과업·보고서·백업 |
| v1.0 | 독립 시연 모드, 배포 워크플로, 이미지 README, 통합 검증 |

---

**BLINDSPOT AI** · 독립 제안 프로토타입 · 안전성 판정 용도 아님
