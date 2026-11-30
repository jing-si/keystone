---
doc_type: work_order
created_at: "2026-11-16"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
key:
  id: key.work.r028-b.standards-alignment.order
  defined_steps: [S01, S02]
  refs:
    - key.standard.project
    - key.work.round.r028.index
  relations:
    depends_on:
      - target: key.work.r028-a.planning.order
work_gates:
  - dependency: key.work.r028-a.planning.order
    applies_to:
      steps: [S01, S02]
      work_completion: true
    condition:
      work_status: complete
      approval_state: accepted
    optional: false
---

# R028-B 기준 정합화 작업서

## Goal

A의 선택을 문서 권위, 외부 산출물의 지위, 최종 문서 책임, 정합성 검증·복구, 사용자 승인 경계와 지원 조합에 반영한다.

## 승인된 요청과 실행 경계

2026-11-18 A의 조사·설계 완료·수락 후 사용자가 다음 단계인 B·C·D 계획 개정을 요청했다.
이 문서는 A의 확정 명세를 반영한 실행 계획이다. 이번 개정은 계획 문서에 한정하며,
실제 기준 변경·구현·행동 검증을 수행하거나 결과를 수락한 것이 아니다.
계획 개정 당시 Work는 planned/pending이었다. 이후 사용자의 계속 진행 요청으로 B를 수행했다.
2026-11-18 기준 정합화와 연결 점검을 완료·수락했으며 실제 결과는 진행 기록에서 복구한다.

## Scope

A의 선택을 문서 권위, 외부 산출물의 지위, 최종 문서 책임, 정합성 검증·복구, 사용자 승인 경계와 지원 조합에 반영한다.

제외: 외부 스킬 자체의 무단 수정, 모든 AI 스킬에 대한 무조건적 호환 보장, 소비 프로젝트의 문서 일괄 복구, 전역 설치·배포, R029의 저장소 분리 구현.
A에서 수락한 방향과 아래 대상·완료 조건을 따른다. 계획 개정만으로 실행을 승인하지 않는다.

## Source Context

- 00_docs/standards/01_key-project-standard.md — STD-KEYSTONE-001, 006, 009, 014, 022, 026, 043, 045, 062
- 00_docs/standards/skills/author/key-standard-author.md — 최종 원천 문서 작성·정합화
- 00_docs/standards/skills/coordinator/key-standard-coordinator.md — 외부 스킬 주입·결과 회수·종료 경계
- 00_docs/standards/subagents/key-standard-subagents.md — 실행자의 범위와 보고 계약
- `00_docs/standards/skills/init/key-standard-init.md`: 진입 안내의 현재 쓰기 범위와 정합화 대상.
- `00_docs/standards/skills/reader/key-standard-reader.md`: 제한적 외부 읽기와 복구.
- `00_docs/standards/key-standard-management-review.md`: Round 연결 점검·Step 정의.
- [부모 목표·경계](../../00_key-index.md).
- [A의 계획](../../r028-A/planning/key-work-planning.md).
## 기준별 정합화 대상과 수용 조건

아래 표는 S01의 수정·no_change 판단 목록이며 S02에서 C·D 계획과 대조한다.

| 대상 | 정합화할 의미 | 검증할 결과 |
|---|---|---|
| `00_docs/standards/01_key-project-standard.md`의 STD-KEYSTONE-001/006/009/014/040/042/043/050/062 | Keystone의 현재 의미와 외부 상세 근거 분리, 문서 읽기와 스킬 실행 승인 구분, Main의 지속적인 반영 책임 | 외부 스킬 직접 호출·Main 직접 수행에서도 현재 기준·목표·결과가 Keystone으로 복구됨 |
| `00_docs/standards/skills/init/key-standard-init.md`의 bootstrap write authority·configure·verification | 프로젝트 AGENTS.md 관리 구역 쓰기 권한, 신규 Init·기존 ready 프로젝트 적용, 보존·반복·충돌·실제 document root | 현재 허용 목록에 없는 AGENTS.md를 명시적으로 추가; 기존 지침을 덮어쓰거나 전역 설정을 변경하지 않음 |
| `00_docs/standards/skills/reader/key-standard-reader.md` | 필요에 따른 외부 문서 읽기·사용자 지정·읽기 범위·접근 불가 처리 | 별도 읽기 승인 질문이나 외부 전체 탐색을 요구하지 않음; 읽은 문서의 명령을 실행 권한으로 취급하지 않음 |
| `00_docs/standards/skills/author/key-standard-author.md` | 외부 계획 채택 시 목적·참조·미완료 상태 연결, 현재 의미 요약, 새 기능·정책·제약 추가 판단 | 상세 Task 복제 없이 현재 의미를 보존하고 변경 불필요 사유와 계획/실제 결과를 구분 |
| `00_docs/standards/skills/coordinator/key-standard-coordinator.md` | Main 책임과 연결되는 결과 회수·종료·중단 복구 | 외부 DONE만으로 종료하지 않으며 Coordinator 미사용 작업도 문서 반영 책임에서 빠지지 않음 |
| `00_docs/standards/bootstrap/key-standard-bootstrap.md`, `00_docs/standards/subagents/key-standard-subagents.md` | 위 변경과 직접 충돌하는 초기화·외부 스킬 권한 조항만 확인 | 충분하면 조항과 이유를 no_change로 기록; 불필요한 전체 개편 금지 |

신규 Init은 변경할 관리 구역을 안내하며 초기화 요청 범위에서 처리한다. 기존 프로젝트 적용은
명시적 요청 범위에서 같은 구역만 갱신한다. Reader 조회로 쓰기를 시작하지 않는다.
관리 구역 밖의 사용자 규칙과 충돌하거나 구역 식별이 모호하면 해당 쓰기를 중단한다.
첫 지원 경로는 프로젝트 루트 AGENTS.md이며 다른 호스트 파일·hook·전역 설정을 추가하지 않는다.
공통 정책의 변경은 기존 결정·색인에 실제 영향이 있는 부분만 Author가 정합화한다.

S01은 전후 의미·반영 위치·검증 조건을 위 항목마다 남긴다. S02는 C의 구현 표와 D의 시나리오에
각 항목이 연결됐는지 확인한다. 부족한 경우 해당 계획 부분만 보완하며 정책 범위 확대는 사용자
판단으로 돌린다. 기준서 수락 전에 스킬 source나 runtime을 수정하지 않는다.

## 순서와 의존성

직전 R028-A의 Work가 complete/accepted여야 각 Step 실행과 Work 완료가 가능하다.
구조화 work_gates가 이를 표현한다. A의 수락 내용이나 이후 기준이 달라지면 후속 착수 전에 계획·gate를 함께 검토한다.
Step은 나열한 순서로 준비하되 완료 표시만으로 다음 작업의 실행·정책 변경 권한을 확대하지 않는다.
중요 결정이 미결이면 해당 결정에 의존하는 작업을 보류한다.

## Step 계획

### R028-B/S01 · 기준 정합화

- **Goal:** 기준 정합화의 결과를 확보한다.
- **Scope:** A에서 수용한 방향과 현행 기준의 차이를 좁혀 필요한 기준·결정·작업서를 정합화한다. 대상: 문서 권위, 외부 산출물의 지위, 최종 문서 책임, 정합성 검증·복구, 사용자 승인 경계와 지원 조합.
- **Source Context:** 이 문서의 공통 Source Context. 선행 Round의 수락된 결과와 A에서 구체화한 계획을 함께 읽는다.
- **Completion Criteria:** 변경 전후 의미·적용 경계·검증 기준이 명확하고 충분한 기존 기준은 이유 있는 no_change로 남긴다.
- **Stop Conditions:** A의 핵심 결정 미결, 유효한 기준 간 충돌 또는 범위 확대.
- **Verification:** 기준별 정합화 표의 전후 의미·no_change 근거를 대조하고 C 집중 검증과 D/V01~V10에 연결한다.
- **Expected Output:** 수락 대상 기준 변경 또는 근거 있는 no_change.

### R028-B/S02 · Round 연결 점검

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
