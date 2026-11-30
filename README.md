<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0D9488,50:F97316,100:E11D48&height=220&section=header&text=Backend%20Engineer&fontSize=52&fontColor=fff&desc=Java%20%C2%B7%20Spring%20Boot%20%C2%B7%20Kubernetes&descAlignY=75&descSize=18" />

<div align="center">

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=EA580C&center=true&vCenter=true&width=650&lines=Java+%2F+Spring+Boot+Backend+Developer;Builds%2C+Deploys%2C+and+Monitors+to+the+End;Kubernetes+%26+DevOps+Enthusiast)](https://git.io/typing-svg)

<br/>

![HUFS](https://img.shields.io/badge/HUFS-전자물리학%20%2F%20컴퓨터공학%20복수전공-0D9488?style=flat-square&logo=googlescholar&logoColor=white)
![SSAFY](https://img.shields.io/badge/SSAFY-15기-F59E0B?style=flat-square&logo=samsung&logoColor=white)
![Location](https://img.shields.io/badge/Seoul,%20Korea-E11D48?style=flat-square&logo=googlemaps&logoColor=white)

<br/>

[![Portfolio](https://img.shields.io/badge/Portfolio-portfolio.ohw.co.kr-EA580C?style=for-the-badge&logo=googlechrome&logoColor=white)](https://portfolio.ohw.co.kr)
[![Velog](https://img.shields.io/badge/Velog-Tech%20Blog-20C997?style=for-the-badge&logo=velog&logoColor=white)](https://velog.io/@ohw9930)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-오현우-0A66C2?style=for-the-badge&logo=inspire&logoColor=white)](https://www.linkedin.com/in/%ED%98%84%EC%9A%B0-%EC%98%A4-31b445164/)
[![Email](https://img.shields.io/badge/Email-hw62459930@gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:hw62459930@gmail.com)

</div>

---

## About

Java / Spring Boot 기반 백엔드 개발자입니다. 코드 작성에서 끝나지 않고 K8s 배포, Prometheus/Grafana 모니터링, 성능 튜닝까지 서비스의 전체 생명주기를 책임지는 것을 지향합니다.

<div align="center">

![](https://img.shields.io/badge/지도%20검색%20API%20p95-16s%20→%20562ms-0D9488?style=for-the-badge)
![](https://img.shields.io/badge/데이터%20손실률-70%25%20→%2010%25-F97316?style=for-the-badge)
![](https://img.shields.io/badge/부하%20테스트%2045%2C000%20req-에러율%200%25-E11D48?style=for-the-badge)

</div>

- **AtlasNetworks** 산업기능요원 — SKT 네트워크 스위치 데이터 파이프라인 운영 (250+ 스위치, 일 10,000+ 건 처리)
- **SSAFY 15기** 재학 중 (2026.01 ~ )
- 멋쟁이사자처럼 13기 대표 — 30+ 개발자 리딩, 배포 완수율 60% → 100%

```yaml
open_to: ["Backend Engineer", "Platform / DevOps", "Java · Kotlin · Spring Ecosystem"]
```

---

## Experience

### SM2부 · **BNK 시스템** 
`2026.08 ~ 현재`

BNK 캐피탈 종합감사시스템, 책무시스템 운영 및 유지 보수

### Backend Engineer · **AtlasNetworks** <sub>(SKT 파트너사)</sub>
`2021.11 — 2024.02` · 산업기능요원

SKT 네트워크 스위치 데이터 수집 파이프라인의 백엔드를 담당했습니다.

- SSH 원격 접속으로 **250+ 스위치**, 일 **10,000+ 건** CMD 응답 수집/처리 파이프라인 운영
- RabbitMQ Consumer **1대 → 4대 병렬화** + auto-ack → **manual ack(nack/DLQ)** 전환으로 데이터 손실률 **70% → 10%**, 처리 속도 **+20%**
- Kafka / ElasticSearch 파이프라인 안정화, Grafana 모니터링 대시보드 구축
- 잦은 발주사 요구사항 변경을 회의 체계·문서화 개선으로 관리

`Java` `Spring Boot` `RabbitMQ` `Kafka` `ElasticSearch` `Grafana` `Flutter`

---

## Featured Projects

<details open>
<summary><b>RumiClean — 에어비앤비 호스트 ↔ 청소업체 O2O 매칭 플랫폼</b></summary>
<br/>

에어비앤비 호스트와 전문 청소업체를 연결하는 O2O 마켓플레이스. **6인 팀 백엔드 리드**로 API 설계, 성능 최적화, 인프라/모니터링 전반을 담당했습니다.

| 항목 | 내용 |
|:---|:---|
| **Stack** | Java 21 · Spring Boot 3.x · JPA · QueryDSL · MySQL 8 · Redis · K3s · ArgoCD · Prometheus · Grafana · Loki · GitHub Actions |
| **Scale** | cleaning_requests 약 3만 건 · 옵션 4.5만 건 · JMeter 부하 테스트 45,000 req (3,000 users) 에러율 0% |
| **Performance** | 지도 검색 API **p95 16s → 562ms** (쿼리 209ms → 65ms) — 줌레벨별 쿼리 분리(Bounds/Cluster/Marker), 카디널리티 기반 복합 인덱스, JPA Projection |
| **Infra** | K3s + HPA로 pod당 40,000 req 처리, Sealed Secrets, CPU limit/probe 튜닝으로 고부하 재시작 이슈 해결 |
| **Quality** | Playwright 기반 QA 자동화 사이트 운영 (15개 테스트 시나리오) |
| **Repository** | Private |

EXPLAIN ANALYZE 기반 병목 분석 → 인덱스/쿼리 구조 개선 → 부하 테스트 검증까지, "측정하고 개선하고 다시 측정하는" 사이클을 끝까지 돌린 프로젝트입니다.

</details>

<details>
<summary><b>StudyPot — AI 팀장이 있는 스터디 관리 플랫폼 (SSAFY 관통 프로젝트 최우수상)</b></summary>
<br/>

주간 스터디 사이클(과제 → 수행 체크 → 미수행 사유 → AI 회고 챗봇)을 AI가 팀장처럼 관리해주는 플랫폼. **2인 팀** 백엔드 담당.

| 항목 | 내용 |
|:---|:---|
| **Stack** | Java · Spring Boot · MySQL · RabbitMQ · OpenAI API (GPT-4o / 4o-mini) |
| **Architecture** | RabbitMQ 기반 **LLM 비동기 워커** — API 응답과 LLM 처리 분리로 사용자 대기시간 최소화 |
| **Data Modeling** | 5개 도메인 **21엔티티 ERD** (v0.1 → v0.6 반복 개선), 자주 조회하는 키는 컬럼 + 가변 데이터는 JSON인 MySQL 하이브리드 구조 |
| **Engineering Culture** | **ADR 5건** 작성 — 기술 선택의 근거를 문서로 남기는 의사결정 프로세스 |
| **Cost Design** | 태스크 복잡도에 따른 GPT-4o / 4o-mini 티어링으로 LLM 비용 최적화 |
| **Recognition** | SSAFY 1학기 관통 프로젝트 **최우수상 (1등)** |

</details>

<details>
<summary><b>Wedit — 결혼 준비 통합 플랫폼 (GoormThon 2024 LottieFiles 특별상)</b></summary>
<br/>

웨딩 벤더 탐색부터 계약·결제까지 이어지는 결혼 준비 플랫폼.

| 항목 | 내용 |
|:---|:---|
| **Stack** | Java 21 · Spring Boot 3.5.x · MySQL · QueryDSL · OAuth2 + JWT · AWS S3 · Kubernetes |
| **Payment** | TossPayments **에스크로 결제** 연동 |
| **File Handling** | S3 Presigned URL 기반 업로드 파이프라인 |
| **Search** | QueryDSL 동적 조건 검색 구현 |
| **Recognition** | 구름톤 유니브 3기 단풍톤 LottieFiles 특별상 |

</details>

---

## Achievements

<div align="center">

<!-- 대표 수상 3개 하이라이트 -->
<img src="https://img.shields.io/badge/SSAFY%201학기%20관통%20프로젝트-최우수상%20·%201등-E11D48?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/SSAFY%201학기-성적%20우수상-F97316?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/HufsThon%20융합해커톤-최우수상-0D9488?style=for-the-badge&logoColor=white" />

<br/><br/>

| | Recognition | Details | When |
|:---:|:---|:---|:---:|
| ![](https://img.shields.io/badge/1st-E11D48?style=flat-square) | **SSAFY 1학기 관통 프로젝트 최우수상** | StudyPot — AI 스터디 관리 플랫폼 | 2026 |
| ![](https://img.shields.io/badge/Award-F97316?style=flat-square) | **SSAFY 1학기 성적 우수상** | 학기 성적 우수 | 2026 |
| ![](https://img.shields.io/badge/1st-E11D48?style=flat-square) | **HufsThon 융합해커톤 최우수상** | 소상공인 AI 입지 추천 서비스 | 2024.11 |
| ![](https://img.shields.io/badge/2nd-F59E0B?style=flat-square) | **Kakao X Goorm 시즌톤 우수상** | | 2025 |
| ![](https://img.shields.io/badge/Special-0D9488?style=flat-square) | **GoormThon 유니브 3기 LottieFiles 특별상** | Wedit 웨딩 플랫폼 | 2024.11 |
| ![](https://img.shields.io/badge/3rd-14B8A6?style=flat-square) | **HUFS Coding Festival 은상** | | 2025.11 |
| ![](https://img.shields.io/badge/1st-E11D48?style=flat-square) | **멋쟁이사자처럼 12기 미니프로젝트 대상** | | 2024 |
| ![](https://img.shields.io/badge/Lead-EA580C?style=flat-square) | **멋쟁이사자처럼 13기 대표** | 30+ 개발자 리딩 · 배포 완수율 60% → 100% | 2025 |
| ![](https://img.shields.io/badge/Finalist-F43F5E?style=flat-square) | **SSAFY × Kakao Tech Bootcamp AI Hackathon** | AI 인허가 도우미 — VLM + Rule Engine + 3-tier RAG | 2026 |

</div>

---

## Tech Stack

<div align="center">

### Languages
<img src="https://skillicons.dev/icons?i=java,kotlin,python,c,cpp,cs&theme=light" />

### Backend & Databases
<img src="https://skillicons.dev/icons?i=spring,hibernate,mysql,postgres,redis,rabbitmq,elasticsearch&theme=light" />

### Cloud, DevOps & Tooling
<img src="https://skillicons.dev/icons?i=aws,kubernetes,docker,linux,prometheus,grafana,githubactions,nginx&theme=light" />

### Mobile & Etc
<img src="https://skillicons.dev/icons?i=flutter,dart,unity,pytorch,tensorflow,idea,figma,notion&theme=light" />

</div>

---

## AI / ML Expertise

<div align="center">

| Domain | Proficiency | Details |
|:---|:---:|:---|
| **LLM Application** | ★★★★☆ | GPT-4o / 4o-mini 태스크 복잡도별 티어링, RabbitMQ 비동기 LLM 워커, RAG 파이프라인 (법령 500+ 조문 3-tier RAG) |
| **VLM / Vision** | ★★★☆☆ | Qwen2.5-VL 기반 VQA (Kaggle LB 0.94495), GPT-4o Vision + OCR 도면 분석 파이프라인 |
| **Deep Learning** | ★★★☆☆ | 멀티모달 폐암 조기 예측 (ResNet-18 + FC, 정확도 96.5%, 단일 모달 대비 +7.3%p) — 학부 졸업논문 |
| **MLOps 연계** | ★★★☆☆ | Spring Boot ↔ Flask AI 서버 연동, 앙상블 전략 설계 (Optuna Bayesian Optimization, Stacking) |

</div>

---

## Certifications

<div align="center">

### 국가기술자격
![정보처리기사](https://img.shields.io/badge/정보처리기사-2026.06-0D9488?style=for-the-badge&logo=googletasks&logoColor=white)
![SQLD](https://img.shields.io/badge/SQLD-2026.03-F59E0B?style=for-the-badge&logo=mysql&logoColor=white)
![정보처리기능사](https://img.shields.io/badge/정보처리기능사-2023.09-E11D48?style=for-the-badge&logo=googletasks&logoColor=white)

### 역량 · 어학
![Samsung SW A형](https://img.shields.io/badge/Samsung%20SW%20역량테스트%20A형-2026.02-EA580C?style=for-the-badge&logo=samsung&logoColor=white)
![TOEIC](https://img.shields.io/badge/TOEIC-830-10B981?style=for-the-badge&logo=bookstack&logoColor=white)
![OPIc](https://img.shields.io/badge/OPIc-IM1-FB923C?style=for-the-badge&logo=bookstack&logoColor=white)

</div>

---

## Coding Profiles

<div align="center">

[![Solved.ac](http://mazassumnida.wtf/api/v2/generate_badge?boj=ohw9930)](https://solved.ac/ohw9930/)

![Baekjoon](https://img.shields.io/badge/Baekjoon-Gold%20Tier-EFBF04?style=for-the-badge&logo=baekjoon&logoColor=white)
![Language](https://img.shields.io/badge/Solve%20with-Java-EA580C?style=for-the-badge&logo=openjdk&logoColor=white)

</div>

---

## Current Focus

```yaml
learning:
  - "김영한 JPA 로드맵 — 영속성 컨텍스트부터 성능 최적화까지"
  - "Kubernetes 운영 심화 (HPA 튜닝, 리소스 최적화)"
building:
  - "StudyPot — LLM 비동기 워커 기반 AI 스터디 플랫폼"
  - "RumiClean — 프로덕션 HA 아키텍처 마이그레이션"
exploring:
  - "LLM 서빙 아키텍처와 비용 최적화"
  - "관측 가능성(Observability) — Prometheus / Grafana / Loki 스택"
open_to:
  - "Backend Engineer 포지션"
  - "기술 블로그 협업 & 스터디"
```

---

## Latest Blog Posts

<!-- BLOG-POST-LIST:START -->
<!-- GitHub Actions(blog-post-workflow)로 Velog 최신 글이 자동 갱신되는 영역 -->
<!-- BLOG-POST-LIST:END -->

➡️ 더 많은 글은 [Velog](https://velog.io/@ohw9930)에서

---

## Connect

<div align="center">

[![Gmail](https://img.shields.io/badge/Gmail-hw62459930@gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:hw62459930@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-HyunWoo9930-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/HyunWoo9930)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-오현우-0A66C2?style=for-the-badge&logo=inspire&logoColor=white)](https://www.linkedin.com/in/%ED%98%84%EC%9A%B0-%EC%98%A4-31b445164/)
[![Velog](https://img.shields.io/badge/Velog-@ohw9930-20C997?style=for-the-badge&logo=velog&logoColor=white)](https://velog.io/@ohw9930)
[![Portfolio](https://img.shields.io/badge/Portfolio-portfolio.ohw.co.kr-EA580C?style=for-the-badge&logo=googlechrome&logoColor=white)](https://portfolio.ohw.co.kr)

</div>

---

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0D9488,50:F97316,100:E11D48&height=150&section=footer" />
