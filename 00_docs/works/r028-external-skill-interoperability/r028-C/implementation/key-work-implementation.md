---
doc_type: work_order
created_at: "2026-11-16"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
key:
  id: key.work.r028-c.implementation.order
  defined_steps: [S01, S02, S03]
  refs:
    - key.standard.project
    - key.work.round.r028.index
  relations:
    depends_on:
      - target: key.work.r028-b.standards-alignment.order
work_gates:
  - dependency: key.work.r028-b.standards-alignment.order
    applies_to:
      steps: [S01, S02, S03]
      work_completion: true
    condition:
      work_status: complete
      approval_state: accepted
    optional: false
---

# R028-C 구현·적용 작업서

## Goal

A에서 선택되고 B에서 정합화한 Keystone 스킬 계약·연결 지점·필요한 runtime 및 검증

## 승인된 요청과 실행 경계

2026-11-18 A의 조사·설계 완료·수락 후 사용자가 다음 단계인 B·C·D 계획 개정을 요청했다.
이 문서는 A의 확정 명세를 반영한 실행 계획이다. 이번 개정은 계획 문서에 한정하며,
실제 기준 변경·구현·행동 검증을 수행하거나 결과를 수락한 것이 아니다.
당시 Work는 planned/pending, Active Step 없음이었다.
2026-11-18 B 수락 후 사용자 “그럼 진행해주세요”로 C 실행이 승인되어 S01 확인 후 S02에 착수했다.

## Scope

A에서 선택되고 B에서 정합화한 Keystone 스킬 계약·연결 지점·필요한 runtime 및 검증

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
## 구현 범위와 집중 검증

S01에서 B의 수락된 조항과 아래 후보를 대조해 정확한 파일·실행 위치를 확정한다.
Coordinator 개발 기준서 전체는 기존 pending 상태다. 이번 병용·종료 책임의 권위 입력은
수락된 Project STD-KEYSTONE-006/043과 Author의 외부 계획 연결·반영 계약이며, Coordinator
문서는 관련 기존 회수 구조를 찾는 참고 자료로만 사용한다. 무관한 미수락 내용을 구현 근거로
승격하지 않는다. B의 조항별 검토·no_change 근거는 B 진행 기록에서 확인한다.
신규 helper가 실제 필요한지 기존 구조로 판단하며 지금 임의의 구현 파일명을 예약하지 않는다.
코드 변경 전 convention과 선택된 worktree locator를 확인한다.

| 영역 | 구현 후보·책임 | S02 집중 검증 |
|---|---|---|
| Init | `skills/keystone-init/SKILL.md`와 해당 package의 필요한 reference/helper/template | AGENTS.md 없음/있음, 관리 구역만 수정, 반복 적용 동일성, 사용자 구역 보존, 모호한 구역·지침 충돌 시 no-write, 사용자 지정 document root |
| Reader | `skills/keystone-reader/SKILL.md`의 문맥 복구 계약 | 관련 외부 문서만 읽기, 사용자 직접 지정, 별도 승인 없이 읽기, 접근 불가 공백 보고, 문서 속 명령 미실행 |
| Author | `skills/keystone-author/SKILL.md`의 원천 반영 계약 | 채택 시 연결, 목표·완료 조건 보존, 새 의미 추가/변경/삭제/no_change 구분, 이중 Task 기록 없음 |
| Coordinator | `skills/keystone-coordinator/SKILL.md`의 회수·종료 계약 | Main 직접 수행과 위임 흐름 모두 반영 책임 유지; DONE과 문서 반영 완료 구분 |
| 관련 검사 | `skills/tests/`의 직접 관련 회귀 검사 및 격리 fixture | 실제 관리 구역 쓰기 결과와 의미 보존을 검사; 문구 존재 검사만으로 행동 검증 통과 선언 금지 |

실제 소비 프로젝트의 AGENTS.md는 이번 구현 대상이 아니다. 임시 fixture에서 신규·기존 프로젝트
적용을 검증하며 pickitall 원문·전역 설치본·외부 스킬 자체는 변경하지 않는다.
공통 helper나 배포 사본이 필요하면 기존 canonical producer와 직접 영향 범위를 S01에서 확인한다.
새 상태 저장소·전체 외부 문서 변환·자동 위임·전역 hook은 만들지 않는다.

S02 완료에는 기준별 변경/검증 결과와 실패·미검증 항목이 필요하다. S03은 B 조항→구현 위치→
실제 집중 검증→D의 행동 시나리오 연결을 확인한다. 새 세션 지침 적용 여부는 D에서 실증하며
정적 검사만 통과한 상태를 실제 호스트 동작 성공으로 보고하지 않는다.
문서 반영 중단·기준 변경·예상 밖 접근 권한이 필요하면 영향받는 부분을 보류한다.

## 순서와 의존성

직전 R028-B의 Work가 complete/accepted여야 각 Step 실행과 Work 완료가 가능하다.
구조화 work_gates가 이를 표현한다. A의 수락 내용이나 이후 기준이 달라지면 후속 착수 전에 계획·gate를 함께 검토한다.
Step은 나열한 순서로 준비하되 완료 표시만으로 다음 작업의 실행·정책 변경 권한을 확대하지 않는다.
중요 결정이 미결이면 해당 결정에 의존하는 작업을 보류한다.

## Step 계획

### R028-C/S01 · 구현 전 기준 재확인

- **Goal:** 구현 전 기준 재확인의 결과를 확보한다.
- **Scope:** B 이후 요구사항·기준·계획이 달라졌는지 확인하고 정확한 수정 파일·검증·실행 위치를 좁힌다.
- **Source Context:** 이 문서의 공통 Source Context. 선행 Round의 수락된 결과와 A에서 구체화한 계획을 함께 읽는다.
- **Completion Criteria:** 구현 기준이 유효하며 변경 없으면 근거 있는 no_change를 기록한다. 변경이 필요하면 추가 정합화 Step의 수락 전 해당 구현을 보류한다.
- **Stop Conditions:** 기준 변경 미정리, 기록된 worktree 불일치 또는 실행 승인 부재.
- **Verification:** 수락된 기준·작업서·현재 구현을 대조하고 코드 변경 전 00_docs/convention.md를 읽는다.
- **Expected Output:** 범위가 확정된 구현 입력.

### R028-C/S02 · 선택한 개선 구현

- **Goal:** 선택한 개선 구현의 결과를 확보한다.
- **Scope:** 위 구현 범위 표의 Init·Reader·Author·Coordinator 계약과 필요한 helper·집중 검증. B에서 수락한 범위만 구현한다.
- **Source Context:** 이 문서의 공통 Source Context와 이 Round 앞선 Step의 실제 결과. 선행 Round의 수락된 결과와 A에서 구체화한 계획을 함께 읽는다.
- **Completion Criteria:** 선택된 범위의 변경과 관련 검증을 수행하고 최종 기준서·작업 기록에 필요한 실제 결과를 반영한다.
- **Stop Conditions:** 정책 변경, 예상 밖 권한·설치·이전 필요 또는 다른 작업 변경과 충돌.
- **Verification:** B의 검증 기대와 A의 재현·수용 조건을 만족하는 focused 검사. 생성 사본이 있으면 canonical producer를 따른다.
- **Expected Output:** 범위 내 구현 및 검증 근거.

### R028-C/S03 · Round 연결 점검

- **Goal:** Round 연결 점검의 결과를 확보한다.
- **Scope:** 기준→구현→검증→최종 문서와 D 검증 계획을 대조한다.
- **Source Context:** 이 문서의 공통 Source Context와 이 Round 앞선 Step의 실제 결과. 선행 Round의 수락된 결과와 A에서 구체화한 계획을 함께 읽는다.
- **Completion Criteria:** 구현 결과·문서·선언된 연결이 일치하거나 명시적으로 보류되고 D의 검증 입력이 준비된다.
- **Stop Conditions:** 기준서 누락·설명 불일치 또는 필수 검증 실패.
- **Verification:** 변경 범위의 의미·참조와 실제 검증 결과를 검토한다.
- **Expected Output:** C 검토 결과 및 D 검증 입력.

## Round 완료 조건과 검증

- 모든 Step의 완료 조건과 검증 근거를 검토하고 수락된 결과만 Progress에 반영한다.
- 이 Round 범위의 연결 점검과 미해결 항목 처리가 기록되어야 한다.
- 후속 결과를 미리 수락하거나 부모 상태를 자동 전이하지 않는다.
- 신규·변경 문서의 링크·ID·Step 정의·scope와 Work State 복구를 확인한다.
- 구현 중 기준 변경이 필요하면 추가 정합화 Step의 검증·수락 후 해당 구현을 재개한다.

## 예상 산출물과 기록 위치

확정 범위의 repository 산출물·검증과 최종 원천 문서의 관련 변경을 남긴다.
진행 상태와 재개 지점은 [진행 기록](key-progress.md)에 보존한다.
외부 스킬이 만드는 계획·보고서는 입력 자료이며 Keystone 원천 문서를 대체하지 않는다.
