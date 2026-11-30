---
doc_type: work_order
created_at: "2026-11-16"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
key:
  id: key.work.r029-b.standards-alignment.order
  defined_steps: [S01, S02]
  refs:
    - key.standard.project
    - key.work.round.r029.index
  relations:
    depends_on:
      - target: key.work.r029-a.planning.order
work_gates:
  - dependency: key.work.r029-a.planning.order
    applies_to:
      steps: [S01, S02]
      work_completion: true
    condition:
      work_status: complete
      approval_state: accepted
    optional: false
---

# R029-B 기준 정합화 작업서

## Goal

A의 선택을 원천 저장소 권위, 역할별 읽기·쓰기, 문서 분류, 교차 저장소 ID/locator·revision, 동기화·접근 실패·이전 복구 정책에 반영한다.

## 승인된 요청과 실행 경계

사용자는 2026-11-16 부모 R029와 A~D 하위 Round의 준비를 요청했다. 생성 당시 planned/pending,
Active Step 없음으로 준비했다. 생성은 실행·수락·설치·이전 승인이 아니다.
2026-11-18 A의 질답·로컬 트리 합의를 바탕으로 계획을 구체화했다. 이번 개정은 후속 계획의
작성 승인에 따른 것이며 당시 B의 실행·기준서 변경·수락을 뜻하지 않았다.
이후 사용자가 A 완료 뒤 B 기준 정합화를 계속하도록 요청했다. 이 승인 범위에서 기준서를
수정·검토했으며 결과는 진행 기록에 남긴다. 스킬·코드와 실제 원격 작업은 이번 실행 대상이 아니다.

## Scope

A의 선택을 원천 저장소 권위, 역할별 읽기·쓰기, 문서 분류, 교차 저장소 ID/locator·revision, 동기화·접근 실패·이전 복구 정책에 반영한다.

제외: 실제 원격 저장소 생성, 조직·계정 권한 변경, 코드·문서·Git 이력 이동 및 공개, 외부 서비스 도입·비용 지출, 비밀정보 복사, R028의 외부 스킬 병용 구현. 실제 이전은 선택된 대상과 승인 범위를 별도로 확정한다.
소비 프로젝트의 내부·외부 기준서 통합 탐색과 Git 협업 계약을 대상으로 한다. Keystone 개발
저장소 자체를 분리하지 않는다. A의 완료·수락 gate와 B의 실행 승인 전에는 아래 기준을 수정하지 않는다.

## Source Context

- 00_docs/standards/01_key-project-standard.md — STD-KEYSTONE-001, 010, 015, 019, 026, 051, 057, 059, 061, 062
- 00_docs/standards/bootstrap/key-standard-bootstrap.md — 문서 root·초기화·프로젝트 권위
- 00_docs/standards/artifacts/key-standard-artifact-graph.md — owner/ref·locator·freshness·탐색 경계
- 00_docs/standards/skills/reader/key-standard-reader.md — 읽기 범위·작업 복구
- 00_docs/standards/skills/author/key-standard-author.md — source 소유·쓰기 범위
- `00_docs/standards/key-standard-management-review.md`: Round 연결 점검·Step 정의.
- [부모 목표·경계](../../00_key-index.md).
- [A의 계획](../../r029-A/planning/key-work-planning.md).

## 기준 정합화 대상과 완료 기준

아래 경로는 `00_docs/standards/` 기준이다. 대상 조항을 먼저 대조하고 충분한 기존 규칙은
no_change로 남긴다. 실제 runtime/skill source 구현은 C가 담당한다.

| 대상 | 정합화할 의미 | B에서 확인할 결과 |
|---|---|---|
| `01_key-project-standard.md` | 저장 위치와 기준 권위 분리, 다섯 저장 조합, 작업 기록의 현재 저장소 소유 | 내부·외부를 별도 권위 계층으로 만들지 않고 공통 기준의 상위 관계를 표현 |
| `bootstrap/key-standard-bootstrap.md`, `skills/init/key-standard-init.md` | 의미별 로컬 기준서 트리, 외부 독립 Git·상위 추적 제외, 최초 누락 복제·연결 | 내부 전용 호환, 기존 파일 보존, 실제 이전·권한 변경의 승인 경계 |
| `artifacts/key-standard-artifact-graph.md`, `skills/linker/key-standard-linker.md` | 저장소가 다른 owner/ref·로컬 locator·revision과 제한 탐색 | 경로/ID 모호성을 숨기지 않고 관련 변경만 확인하는 계약 |
| `skills/reader/key-standard-reader.md` | 연결된 로컬 기준서 탐색과 현재 저장소의 Work State 복구 | 외부 works 혼입 금지, 최초 연결 안내, 미접근 문서 처리 |
| `skills/author/key-standard-author.md`, `skills/coordinator/key-standard-coordinator.md`, 프로젝트 직접 실행 안내 | Step 시작·재개·수정 전 버전 확인, Git 목록 선확인, 관련 문맥 재읽기 | Coordinator 없는 수정 경로도 포함, 오프라인 허용은 현재 작업 한정 |
| `skills/clarify/key-standard-clarify.md`, Author 관련 조항 | 충돌 선질문, 프로젝트 예외와 조문 완전 편입 구분 | 공통 수정/프로젝트 예외/독립 편입을 혼동하지 않음; 기존 질답 계약은 재사용 |
| Init·Coordinator·Author 및 프로젝트 관련 조항 | GitHub 브라우저 인증, OS 보안 저장소, 작업 단위 원격 위임, 부분 병합 복구 | 호스트 승인·GitHub 정책 준수, 토큰 수동 입력 배제, 전체 완료 오판 방지 |

공통 기준에 연결된 프로젝트 조정은 예외를 명시한다. 반면 연결을 대신해 가져온 조문은
출처를 보존하는 독립 프로젝트 기준이다. 연결된 기준과 편입본에 같은 동기화 규칙을 적용하지 않는다.
GitHub 로그인 도구·설정 schema는 미검증 후보를 확정 기능으로 서술하지 않는다.

### A 기술 조사에서 넘어온 정합화 항목

- 외부 기준서만 있을 때의 초기화 ready·프로젝트 기준 진입점을 명시한다. 내부 기준서 사본을
  억지로 만들거나 한 프로젝트 기준서 경로만 유효하다고 가정하지 않는다.
- 외부 독립 저장소 연결을 동일 Git common directory가 필요한 `key.worktree.path`와 구분한다.
  다중 저장소의 같은 문서 ID는 암묵적으로 병합하지 않으며 기존 ID의 일괄 migration도 하지 않는다.
- 원격 revision·로컬 내용 digest·작업에 적용한 기준 버전을 구분한다. Git 변경 확인 때문에
  전체 기준서 본문을 매번 다시 읽거나 초기 orientation을 반복하지 않는다.
- 범위 내 기존 locator 경고(section: Coordinator/Init/Linker/Reader verification,
  Reader session-focus)는 정합화 대상 section을 읽을 때 확인한다. 범위 밖 owner를 전수 보강하지 않는다.
- 보안 저장소 요구는 인증 성공 여부와 별도로 검증한다. 평문 fallback은 사용자 요구를 충족한
  것으로 취급하지 않는다. Git/API 인증 도구 선택은 기술 근거에 따라 C에서 검증한다.

## 순서와 의존성

직전 R029-A의 Work가 complete/accepted여야 각 Step 실행과 Work 완료가 가능하다.
구조화 work_gates가 이를 표현한다. A에서 선택이 달라지면 후속 착수 전에 계획·gate를 함께 검토한다.
Step은 나열한 순서로 준비하되 완료 표시만으로 다음 작업의 실행·정책 변경 권한을 확대하지 않는다.
중요 결정이 미결이면 해당 결정에 의존하는 작업을 보류한다.

## Step 계획

### R029-B/S01 · 기준 정합화

- **Goal:** 기준 정합화의 결과를 확보한다.
- **Scope:** A에서 수용한 방향과 현행 기준의 차이를 좁혀 필요한 기준·결정·작업서를 정합화한다. 대상: 원천 저장소 권위, 역할별 읽기·쓰기, 문서 분류, 교차 저장소 ID/locator·revision, 동기화·접근 실패·이전 복구 정책.
- **Source Context:** 이 문서의 공통 Source Context. 선행 Round의 수락된 결과와 A에서 구체화한 계획을 함께 읽는다.
- **Completion Criteria:** 위 대상별 변경 전후 의미·적용 경계·검증 기준이 명확하고 충분한 기존 기준은 이유 있는 no_change로 남긴다. A의 Q01~Q05 및 로컬 트리 합의가 누락 없이 C 작업 항목과 D 검증 시나리오에 연결된다.
- **Stop Conditions:** A의 핵심 결정 미결, 유효한 기준 간 충돌 또는 범위 확대.
- **Verification:** A의 결정·요구사항을 기준 조항 및 C·D 완료 조건과 대조한다. 내부 전용, 외부 전용, 혼합 구성에서 같은 권위·쓰기 규칙을 적용해 문서 시나리오로 확인한다.
- **Expected Output:** 수락 대상 기준 변경 또는 근거 있는 no_change.

### R029-B/S02 · Round 연결 점검

- **Goal:** Round 연결 점검의 결과를 확보한다.
- **Scope:** 변경한 기준·결정과 C·D 계획의 연결·일관성을 점검한다.
- **Source Context:** 이 문서의 공통 Source Context와 이 Round 앞선 Step의 실제 결과. 선행 Round의 수락된 결과와 A에서 구체화한 계획을 함께 읽는다.
- **Completion Criteria:** 필요한 참조가 해소되고 생산 구현이 따를 기준과 검증 기대가 수락된다.
- **Stop Conditions:** 문서 권위나 구현 전제 충돌이 남아 있다.
- **Verification:** 변경 범위의 문서·메타데이터·후속 계획 대조 및 Main 검토.
- **Expected Output:** B 검토 결과 및 C 진입 조건.

## Round 완료 조건과 검증

- 모든 Step의 완료 조건과 검증 근거를 검토하고 수락된 결과만 Progress에 반영한다.
- 이 Round 범위의 연결 점검과 미해결 항목 처리가 기록되어야 한다.
- 후속 결과를 미리 수락하거나 부모 상태를 자동 전이하지 않는다.
- 신규·변경 문서의 링크·ID·Step 정의·scope와 Work State 복구를 확인한다.
- 기준 정합화 완료 전 생산 구현으로 넘어가지 않는다.

## 예상 산출물과 기록 위치

관련 기준의 필요한 조항, 결정과 후속 작업서만 변경한다.
진행 상태와 재개 지점은 [진행 기록](key-progress.md)에 보존한다.
외부 스킬이 만드는 계획·보고서는 입력 자료이며 Keystone 원천 문서를 대체하지 않는다.

## 2026-11-18 기준 반영과 후속 연결

프로젝트 STD-KEYSTONE-065~067 및 아래 역할별 계약을 조사·계획의 수락된 의미와 대조했다.
이 기준 수락은 구현 지원 완료가 아니다. C는 현재 source와의 차이를 구현하며 D는 실제 동작을
검증한다. 도구·schema의 세부 선택은 요구 의미를 보존하는 기술 판단으로 남긴다.

| A 합의·관찰 | 수락한 기준 | C·D의 확인 지점 |
|---|---|---|
| 저장 위치/권위 분리, 다섯 조합, 로컬 트리·독립 Git | STD-KEYSTONE-065; Bootstrap·Init·Reader 연결 section | 연결 설정·탐색, 저장 조합·역할별 독립 복제·Git 소유권 |
| 작업 기록의 현재 저장소 소유 | STD-KEYSTONE-065; Reader·Graph 연결 section | Work State 분리, 외부 works/state 혼입 금지 |
| Q01 및 파생 답변: 변경 선확인·현재 작업 한정 오프라인 | STD-KEYSTONE-066; Author·Coordinator·Reader·Linker 연결 section | 수정 전 공통 확인, 관련 변경·새 참조·원격 실패·직접 Main 경로 |
| Q02 및 파생 답변: 공통 상위·충돌 선질문·독립 편입 | STD-KEYSTONE-065; Clarify·Author 연결 section | 충돌 처리, 프로젝트 예외와 출처 보존 독립 편입 |
| Q03: 부분 병합 성공 보존·나머지 복구 | STD-KEYSTONE-067; Coordinator·Author 연결 section | 원격 위임·복구, 부분 병합·재개 시나리오 |
| Q04: 작업 단위 승인·AI 병합 | STD-KEYSTONE-067; Coordinator 연결 section | Git/PR 실행 범위·호스트 승인·필수 정책·충돌 선질문 |
| Q05: 승인된 누락 clone·GitHub 브라우저 인증·두 OS | STD-KEYSTONE-065·067; Init 연결 section | 최초 준비·재실행, Git/API 인증·보안 저장소 실패 |
| 동일 ID·revision·외부 전용 ready·worktree 구분 | Graph·Bootstrap 연결 section; STD-KEYSTONE-065·066 | owner/ref 확장, ID 모호성·외부 전용·실행 locator 회귀 |

기존 규칙 재사용(no_change): Clarify의 한 질문·답변 기록/readback·그룹 적용, Author의
legacy/managed 상태 소유, worktree의 Git common directory 검증, Linker의 targeted discovery와
fail-soft, 관리 기준의 Round 범위 연결 검토는 충분하여 해당 계약을 바꾸지 않았다.
직접 실행 안내의 생성 코드는 C에서 바꾸며 이번에는 프로젝트·Init 기준에 요구만 연결했다.
