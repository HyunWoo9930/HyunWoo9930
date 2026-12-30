<!-- 이미지 속 글자는 tools/build_assets.py 맨 위 데이터를 고치고 다시 실행하면 바뀝니다. -->

<p>
<picture>
  <source media="(max-width: 600px), (min-width: 768px) and (max-width: 920px)" srcset="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/cover-mobile.svg">
  <img src="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/cover.svg" width="100%" alt="오현우, Java와 Spring Boot 백엔드 개발자. 추측으로 고르지 않고, 실험으로 검증한 뒤 선택합니다. BNK시스템 SM사업2부, 2026.08부터 현재까지 재직">
</picture>
</p>

<p>
  <a href="https://portfolio.ohw.co.kr"><img src="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/link-portfolio.svg" height="40" alt="포트폴리오"></a>
  <a href="https://velog.io/@ohw9930"><img src="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/link-velog.svg" height="40" alt="기술 블로그"></a>
  <a href="https://www.linkedin.com/in/%ED%98%84%EC%9A%B0-%EC%98%A4-31b445164/"><img src="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/link-linkedin.svg" height="40" alt="LinkedIn"></a>
  <a href="mailto:hw62459930@gmail.com"><img src="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/link-email.svg" height="40" alt="이메일"></a>
</p>

Java와 Spring Boot로 서비스를 만들고 배포, 모니터링, 부하 테스트까지 직접 해 왔습니다. 지금은 BNK시스템에서 BNK캐피탈의 종합감사시스템과 책무구조도 시스템을 운영하고 유지보수합니다.

<p>
<picture>
  <source media="(max-width: 600px), (min-width: 768px) and (max-width: 920px)" srcset="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/ledger-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/ledger-dark.svg">
  <img src="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/ledger-light.svg" width="100%" alt="실적 원장. RumiClean 지도 검색 API p95 16s에서 562ms. StudyPot 같은 예산으로 가능한 AI 호출 160회에서 500회. AtlasNetworks 수집 파이프라인 데이터 손실률 70%에서 10%. 말랑교실 80명 부하 테스트 중 5xx 오류 0건">
</picture>
</p>

## 경력 내역

### BNK시스템
`2026.08 ~ 현재` SM사업2부

- BNK캐피탈 종합감사시스템과 책무구조도 시스템 운영 및 유지보수

### AtlasNetworks
`2021.11 ~ 2024.02` 산업기능요원, SKT 협력 프로젝트 백엔드

- 네트워크 스위치 250대 이상에 SSH로 접속해 하루 10,000건 넘는 명령 응답을 수집하고 처리
- RabbitMQ Consumer를 1대에서 4대로 늘리고, 저장 전에 메시지가 지워지던 auto-ack를 manual ack(nack, DLQ)로 바꿔 데이터 손실률 70% → 10%, 처리 속도 20% 향상
- Kafka, Elasticsearch 파이프라인 안정화와 Grafana 모니터링 대시보드 구축
- 자주 바뀌는 발주사 요구사항을 회의 방식과 문서화를 개선해 관리

`Java` `Spring Boot` `RabbitMQ` `Kafka` `Elasticsearch` `Grafana`

### 교육과 활동

- **SSAFY 15기** `2026.01 ~ 2026.08` 말랑교실 백엔드 리드와 인프라, StudyPot 백엔드
- **멋쟁이사자처럼 13기 대표** `2025` 30명 넘는 개발자 트랙 운영, 배포 완수율 60% → 100%
- **한국외국어대학교** 전자물리학, 컴퓨터공학 복수전공

## 프로젝트 내역

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/stamp-good-dark.svg"><img src="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/stamp-good-light.svg" align="right" width="68" alt="우수상"></picture>

### 말랑교실
**시골 초등학교 복식학급용 화상 수업 서비스** ([시연 영상](https://www.youtube.com/watch?v=TZ-ywJqZjIQ))<br>
`2026.07 ~ 2026.08` SSAFY 공통 프로젝트, 5인 팀에서 백엔드 리드와 인프라 담당

- REST API 92개, STOMP destination 10개 설계. 팀 커밋 573개 중 342개 작성
- 새로고침하면 퇴장이 기록되지 않던 출석을 LiveKit 웹훅 기준으로 바꿔 해결
- 선생님이 모두 수업 중일 때 쌓이던 질문을 Redis 대기열로 받아 수업이 끝나는 대로 배정
- Jenkins 블루-그린 배포와 모니터링 구성, 부하 테스트로 4학급 40명까지 안정 동작 확인

`Java 17` `Spring Boot 4.1` `PostgreSQL 16` `Redis 7` `STOMP` `LiveKit` `Jenkins` `Grafana`

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/stamp-best-dark.svg"><img src="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/stamp-best-light.svg" align="right" width="68" alt="최우수상"></picture>

### StudyPot
**AI가 커리큘럼, 할 일, 회고 피드백을 만들어 주는 스터디 관리 서비스** ([코드](https://github.com/StudyPot/StudyPot_BE), [설계 문서](https://github.com/StudyPot/StudyPot_BE/tree/main/docs/specs/adr))<br>
`2026.04 ~ 2026.06` SSAFY 관통 프로젝트(반 1등), 2인 팀에서 백엔드 전담

- 프롬프트에 필요한 데이터만 골라 넣어 같은 예산의 AI 호출을 약 160회에서 500회로 확대
- 커리큘럼 생성은 `gpt-5-mini`, 나머지는 `gpt-5-nano`로 나누고 기능별 출력 토큰 상한 적용
- AI 응답과 알림을 RabbitMQ 워커로 넘겨 API가 AI 처리를 기다리지 않게 분리
- 테이블 26개 설계, 기술 선택의 근거를 ADR 19건으로 기록

`Java 21` `Spring Boot 4` `MySQL 8` `Redis` `RabbitMQ` `OpenAI API` `Docker` `GitHub Actions`

### RumiClean
**에어비앤비 호스트와 청소업체를 연결하는 O2O 매칭 플랫폼** ([쿼리 분석 글](https://velog.io/@ohw9930/EXPLAIN-ANALYZE-1))<br>
`2025.10부터` 6인 팀 백엔드 리드, 비공개 저장소

- 지도 검색 API p95 16s → 562ms. 화면 범위 조건, Projection, 복합 인덱스로 쿼리 209ms → 65ms
- 공간 인덱스도 실험했지만 154ms로 더 느려 복합 인덱스를 선택
- JMeter 부하 테스트(3,000명, 45,000건) 에러율 0%, 주요 흐름은 Playwright QA 사이트로 검증
- K3s로 운영하다가 유지 비용을 낮추려고 EC2 2대, ALB, RDS, ElastiCache 구조로 전환
- 서버 2대에서 스케줄러가 중복 실행되어 생긴 deadlock을 ShedLock으로 해결

`Java 21` `Spring Boot 3` `JPA` `QueryDSL` `MySQL 8` `Redis` `K3s` `ArgoCD` `Prometheus` `Grafana` `Loki`

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/stamp-good-dark.svg"><img src="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/stamp-good-light.svg" align="right" width="68" alt="우수상"></picture>

### Wedit
**웨딩홀, 스튜디오, 드레스, 메이크업 업체를 찾고 예약하는 결혼 준비 플랫폼** ([시즌톤 버전](https://github.com/wedit-official/2025_SEASONTHON_TEAM_29_BE), [재설계 버전](https://github.com/wedit-official/wedit-backend))<br>
`2025.08부터` Kakao × Goorm 시즌톤, 백엔드

- 지역, 가격, 스타일, 하객 수를 조합하는 업체 검색을 QueryDSL 동적 쿼리로 구현
- 카카오, 구글, 네이버 OAuth2 소셜 로그인과 JWT 인증 구현

`Java 21` `Spring Boot 3.5` `JPA` `QueryDSL` `MySQL 8` `OAuth2` `JWT` `AWS`

<details>
<summary><b>AI 관련 작업 더 보기</b></summary>
<br>

- **AI 인허가 도우미** `2026` SSAFY × Kakao AI 해커톤 본선. VLM과 OCR로 도면을 읽고, 판정은 Java 룰 엔진이 맡고, 500개 넘는 법령 조문을 3단계 RAG로 찾아 근거 제시
- **SSAFY AI 챌린지 (VQA)** `2026` Qwen2.5-VL 기반 모델, Kaggle 리더보드 0.94495
- **멀티모달 폐암 조기 예측** `2025` 학부 졸업논문. ResNet-18과 FC를 결합해 정확도 96.5% (단일 모달보다 7.3%p 높음), Spring Boot와 Flask로 예측 서비스 구현

</details>

## 기술 내역

<p>
<picture>
  <source media="(max-width: 600px), (min-width: 768px) and (max-width: 920px)" srcset="https://skillicons.dev/icons?i=java%2Cspring%2Chibernate%2Cmysql%2Cpostgres%2Credis%2Crabbitmq%2Ckafka%2Ckubernetes%2Cdocker%2Caws%2Cjenkins%2Cgithubactions%2Cprometheus%2Cgrafana%2Clinux&amp;perline=8&amp;theme=light">
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=java%2Cspring%2Chibernate%2Cmysql%2Cpostgres%2Credis%2Crabbitmq%2Ckafka%2Ckubernetes%2Cdocker%2Caws%2Cjenkins%2Cgithubactions%2Cprometheus%2Cgrafana%2Clinux&amp;perline=16&amp;theme=dark">
  <img src="https://skillicons.dev/icons?i=java%2Cspring%2Chibernate%2Cmysql%2Cpostgres%2Credis%2Crabbitmq%2Ckafka%2Ckubernetes%2Cdocker%2Caws%2Cjenkins%2Cgithubactions%2Cprometheus%2Cgrafana%2Clinux&amp;perline=16&amp;theme=light" alt="Java, Spring, Hibernate, MySQL, PostgreSQL, Redis, RabbitMQ, Kafka, Kubernetes, Docker, AWS, Jenkins, GitHub Actions, Prometheus, Grafana, Linux">
</picture>
</p>

- **Java, Spring Boot** 실무 2년 4개월, 위 프로젝트 전부
- **JPA, QueryDSL** RumiClean 지도 검색 Projection, Wedit 조건별 업체 검색
- **MySQL, PostgreSQL** 실행 계획으로 병목 분석, 복합 인덱스와 공간 인덱스 비교 실험
- **RabbitMQ, Kafka** manual ack와 DLQ로 유실 추적, AI 응답과 알림 비동기 처리
- **Redis** AI 호출 횟수 제한, 실시간 배정 대기열
- **WebSocket(STOMP), LiveKit** 실시간 채팅 배정, 웹훅 기반 출석 처리
- **Kubernetes, ArgoCD, AWS** EC2에 K3s 직접 구축, HPA, ALB와 RDS 이중화 구성
- **Jenkins, GitHub Actions** 블루-그린 배포, CI/CD
- **Prometheus, Grafana, Loki** 모니터링 대시보드, 부하 테스트 측정

## 수상 내역

<p>
<picture>
  <source media="(max-width: 600px), (min-width: 768px) and (max-width: 920px)" srcset="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/awards-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/awards-dark.svg">
  <img src="https://raw.githubusercontent.com/HyunWoo9930/HyunWoo9930/main/assets/awards-light.svg" width="100%" alt="2026 최우수상 SSAFY 관통 프로젝트 StudyPot(반 1등), 우수상 SSAFY 공통 프로젝트 말랑교실, 성적우수상 SSAFY 1학기 종합성적. 2025 우수상 Kakao × Goorm 시즌톤 Wedit, 은상 HUFS Coding Festival. 2024 최우수상 HufsThon 융합 해커톤 소상공인 AI 입지 추천, 대상 멋쟁이사자처럼 12기 미니프로젝트, 특별상 구름톤 유니브 단풍톤 LottieFiles">
</picture>
</p>

## 자격과 어학

- **자격** 정보처리기사 `2026.06`, SQLD `2026.03`
- **코딩** Samsung SW 역량테스트 A형 `2026.02`, [solved.ac Gold II](https://solved.ac/profile/ohw9930)
- **어학** TOEIC 830 `2025.11`, OPIc IM1 `2026.02`

## 최근 글

<!-- BLOG-POST-LIST:START -->
- `2026.12.29` [HashMap은 왜 O&lpar;1&rpar;인가 — 해시 충돌·리사이징·트리화, 그리고 equals/hashCode 계약](https://velog.io/@ohw9930/HashMap%EC%9D%80-%EC%99%9C-O1%EC%9D%B8%EA%B0%80-%ED%95%B4%EC%8B%9C-%EC%B6%A9%EB%8F%8C%EB%A6%AC%EC%82%AC%EC%9D%B4%EC%A7%95%ED%8A%B8%EB%A6%AC%ED%99%94-%EA%B7%B8%EB%A6%AC%EA%B3%A0-equalshashCode-%EA%B3%84%EC%95%BD)
- `2026.07.16` [WebRTC - &lpar;1&rpar;](https://velog.io/@ohw9930/WebRTC-1)
- `2026.07.16` [SSAFY/싸피 15기 성적우수자, 관통프로젝트 최우수상 1학기 리뷰](https://velog.io/@ohw9930/SSAFY%EC%8B%B8%ED%94%BC-15%EA%B8%B0-%EC%84%B1%EC%A0%81%EC%9A%B0%EC%88%98%EC%9E%90-%EA%B4%80%ED%86%B5%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8-%EC%B5%9C%EC%9A%B0%EC%88%98%EC%83%81-1%ED%95%99%EA%B8%B0-%EB%A6%AC%EB%B7%B0)
- `2026.06.16` [EXPLAIN ANALYZE &lpar;1&rpar;](https://velog.io/@ohw9930/EXPLAIN-ANALYZE-1)
- `2026.06.13` [Spring Boot + RabbitMQ &lpar;6&rpar;](https://velog.io/@ohw9930/Spring-Boot-RabbitMQ-6)

<!-- BLOG-POST-LIST:END -->

전체 글은 [Velog](https://velog.io/@ohw9930)에 있습니다.
