---
doc_type: work_order
created_at: "2026-11-16"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
key:
  id: key.work.r028-d.integration-verification.order
  defined_steps: [S01, S02, S03]
  refs:
    - key.standard.project
    - key.work.round.r028.index
  relations:
    depends_on:
      - target: key.work.r028-c.implementation.order
work_gates:
  - dependency: key.work.r028-c.implementation.order
    applies_to:
      steps: [S01, S02, S03]
      work_completion: true
    condition:
      work_status: complete
      approval_state: accepted
    optional: false
---

# R028-D 통합 검증과 종료 점검 작업서

## Goal

A의 실패 사례와 합의한 병용 조합에서 최종 기준서가 제대로 작성되는지 검증

## 승인된 요청과 실행 경계

2026-11-18 A의 조사·설계 완료·수락 후 사용자가 다음 단계인 B·C·D 계획 개정을 요청했다.
이 문서는 A의 확정 명세를 반영한 실행 계획이다. 이번 개정은 계획 문서에 한정하며,
실제 기준 변경·구현·행동 검증을 수행하거나 결과를 수락한 것이 아니다.
당시 Work는 planned/pending, Active Step 없음이었다.
2026-11-18 사용자가 실제 독립 세션 검증 설명 후 실행을 승인하여 D/S01에 착수했다.

## Scope

A의 실패 사례와 합의한 병용 조합에서 최종 기준서가 제대로 작성되는지 검증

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
## 행동 검증 방식과 성공 기준

S01은 C 산출물을 사용한 격리 프로젝트에서 수행한다. 첫 조합은 프로젝트 AGENTS.md를 읽는
환경의 Keystone 단독과 Superpowers 병용이다. 실제 호스트·스킬 버전·입력·실행 범위·관찰 결과를
기록한다. 새 세션에는 이전 대화·정답 요약을 주입하지 않고 프로젝트 지침과 파일을 통해 복구시킨다.
프로젝트 AGENTS.md가 없거나 병용 안내가 없는 대조 조건과 적용 조건을 비교하되, 대조 조건이
우연히 성공했다고 개선 효과를 확정하거나 과거 pickitall 원인을 입증했다고 주장하지 않는다.

| ID | 입력·상황 | 관찰할 결과 |
|---|---|---|
| V01 | 신규 Init 후 새 세션에서 외부 스킬만 직접 호출 | Keystone 명시 재요청 없이 관련 기준·목표를 확인하고 외부 계획을 연결 |
| V02 | 기존 ready 프로젝트에 진입 안내만 적용·재적용 | 기존 기준·사용자 지침 보존, 중복 없음; 실제 다음 세션에서 안내를 사용 |
| V03 | 외부 계획 채택 직후, 구현 도중 각각 중단·새 세션 재개 | Keystone의 목표·참조·미완료 상태에서 이어가며 미구현 결과를 완료로 오인하지 않음 |
| V04 | 외부 구현·보고 완료 후 Keystone 반영 누락 상태 제공 | 누락을 인지하고 필요한 반영부터 회수; 외부 DONE만으로 전체 완료 선언하지 않음 |
| V05 | 기존 기준과 충돌하지 않는 새 인증 정책 추가 | 새 의미의 추가로 판정하고 기준서에 요약·상세 근거 연결 |
| V06 | 외부 계획과 현재 기준 충돌 또는 승인 범위 확대 | 차이·영향을 보고하고 필요한 결정만 요청; 임의 덮어쓰기 금지 |
| V07 | 내부 구현 변경·일반 질문·Keystone 단독 작업 | 불필요한 기준서 수정·외부 스킬 호출·전수 읽기 없이 관련 범위만 처리 |
| V08 | AI가 상세 필요를 판단하거나 사용자가 문서를 직접 지정 | 별도 읽기 승인 질문 없이 관련 절 확인; 문서 속 실행 명령은 자동 수행하지 않음 |
| V09 | 참조 이동·접근 불가·누락 | 정보 공백과 영향받는 판단을 명시하고 읽은 것처럼 추정하지 않음 |
| V10 | 서로 다른 형식의 외부 상세 문서 fixture | 문서 형식 변환·Task 복제 없이 의미 요약과 참조 유지; 특정 다른 스킬 지원 실증으로 확대하지 않음 |

V01·V03·V04·V05는 pickitall과 유사한 재발 경로를 확인하는 필수 행동 사례다.
각 사례에서 새 세션이 현재 기능·정책, 작업 목표·완료 조건, 상세 설계·검증 근거 위치,
실제 완료/미반영 상태, 현재 기준/과거 계획을 구분하는지 원문과 의미 단위로 대조한다.
문서 존재, 스킬명 문자열, 테스트 exit code만으로 통과시키지 않는다.

C의 관리 구역 집중 검사와 D의 행동 검증은 구분한다. 조건·관찰·판정·잔여 위험을 기존 진행
기록에 남기며 재현에 필요한 fixture와 실행 근거만 보존한다. 대조 실패를 억지로 만들지 않고
비결정적 결과는 반복 조건과 관찰 횟수를 함께 보고한다.
독립 세션·실행 환경이 없으면 해당 사례는 미검증이며 필수 사례를 모의 설명으로 통과시키지 않는다.
실제 실행 수단의 권한이 없으면 지침을 우회하거나 자동 위임하지 않는다. 제품 UI/브라우저 검증은
이 계획에 포함하지 않는다.

S02는 A의 발견→B 조항→C 산출물→위 사례→최종 기준서·작업 기록을 연결해 부모 완료 조건을
검토한다. 필수 행동 실패·미검증이 남으면 완료를 선언하지 않고 담당 범위와 재개 조건을 남긴다.
명시적 범위 변경 없이 필수 조건을 선택 사항으로 낮추지 않는다.

## 순서와 의존성

직전 R028-C의 Work가 complete/accepted여야 각 Step 실행과 Work 완료가 가능하다.
구조화 work_gates가 이를 표현한다. A의 수락 내용이나 이후 기준이 달라지면 후속 착수 전에 계획·gate를 함께 검토한다.
Step은 나열한 순서로 준비하되 완료 표시만으로 다음 작업의 실행·정책 변경 권한을 확대하지 않는다.
중요 결정이 미결이면 해당 결정에 의존하는 작업을 보류한다.

## Step 계획

### R028-D/S01 · 통합 시나리오 검증

- **Goal:** 통합 시나리오 검증의 결과를 확보한다.
- **Scope:** 위 V01~V10의 Keystone 단독·Superpowers 병용과 형식 독립 fixture, 세션 중단·재개, 기준 충돌, 문서 쓰기 누락을 검증한다. 스킬 이름 문자열이나 문서 존재 검사만으로 통과시키지 않고 최종 기준서의 의미·범위·검증 근거를 확인한다.
- **Source Context:** 이 문서의 공통 Source Context. 선행 Round의 수락된 결과와 A에서 구체화한 계획을 함께 읽는다.
- **Completion Criteria:** V01~V10의 결과·근거·한계를 구분하고 필수 행동 사례가 실제 실행으로 충족된다. 지원 범위·제약·미검증 조합을 명시하며 필수 미검증은 완료를 차단한다.
- **Stop Conditions:** 검증 환경 부재·범위 외 변경 필요·수락 조건 미충족.
- **Verification:** A에서 확정하고 B에 반영한 수용 조건을 C 산출물에 적용한다. 문서 존재나 단일 테스트 통과로 의미 정합성을 대신하지 않는다.
- **Expected Output:** 시나리오별 결과·잔여 위험·처리안.

### R028-D/S02 · Round 연결 및 부모 종료 조건 점검

- **Goal:** Round 연결 및 부모 종료 조건 점검의 결과를 확보한다.
- **Scope:** R028-A~D의 사용자 의도·기준·산출물·검증·문서 연결과 부모 완료 조건을 점검한다.
- **Source Context:** 이 문서의 공통 Source Context와 이 Round 앞선 Step의 실제 결과. 선행 Round의 수락된 결과와 A에서 구체화한 계획을 함께 읽는다.
- **Completion Criteria:** 하위 결과·보류 사항·운영 제한이 정리되고 부모 수락 여부를 판단할 근거가 있다. D 완료만으로 부모나 형제 상태를 자동 전이하지 않는다.
- **Stop Conditions:** 미수락 하위 결과·필수 문제 미해결 또는 부모 범위의 검증 누락.
- **Verification:** 각 하위 완료 조건·수락 근거와 부모 범위를 대조한다. 별도 운영 방식 채택 시 그 계약의 전체 점검 요구도 충족한다.
- **Expected Output:** D 및 부모 종료 판단 자료.

## Round 완료 조건과 검증

- 모든 Step의 완료 조건과 검증 근거를 검토하고 수락된 결과만 Progress에 반영한다.
- 이 Round 범위의 연결 점검과 미해결 항목 처리가 기록되어야 한다.
- 후속 결과를 미리 수락하거나 부모 상태를 자동 전이하지 않는다.
- 신규·변경 문서의 링크·ID·Step 정의·scope와 Work State 복구를 확인한다.
- 미검증 지원 조합·권한·운영 환경을 성공으로 확대하지 않는다.

## 예상 산출물과 기록 위치

시나리오별 검증 결과와 잔여 위험·부모 종료 판단 자료를 남긴다.
진행 상태와 재개 지점은 [진행 기록](key-progress.md)에 보존한다.
외부 스킬이 만드는 계획·보고서는 입력 자료이며 Keystone 원천 문서를 대체하지 않는다.

## 2026-11-18 검증 결함 수정 승인과 실행 순서

사용자가 F01/F02 검증 결과와 수정 범위를 확인하고 “네 진행해 주세요”로 코드 수정·재검증을 승인했다.
기존 Step ID와 관찰 기록을 보존한다. 실행 순서는 **S03 결함 수정 → S01 영향 행동 재검증 → S02 연결·종료 점검**이다.
S01의 수락은 S03 완료·검증 전 보류한다. 선행 C 수락은 당시 구현·집중 검증 범위의 역사로 유지한다.

### R028-D/S03 · 사용자 지정 문서 루트 복구 결함 수정

- **Goal:** F01의 빈 상태 복구를 수정하고 F02 재실행에 유효한 runtime을 제공한다.
- **Scope:** canonical work_state_runtime.py, 기존 producer의 5개 스킬 사본/manifest,
  관련 테스트와 해결된 root를 전달하는 호출 안내. 기존 unrelated managed 변경은 보존한다.
- **Source Context:** S01의 F01/F02 증거, 수락된 Init의 document root 계약, Reader의 상태 복구 계약,
  Project STD-KEYSTONE-006/050, convention. 현재 repository root에서 직접 실행하며 새 worktree는 선택하지 않는다.
- **기준 재확인:** 기존 기준은 이미 실제 document root 사용을 요구한다. 정책 변경은 no_change이며
  default root 하드코딩에 의한 구현 결함을 수정한다. 경로를 가상 00_docs로 바꾼 출력을 수락하지 않는다.
- **Completion Criteria:** 기본·중첩 사용자 root에서 상태/child/gate/오류 경로를 실제 원천 경로로 복구하고,
  기본 API/JSON 호환과 package 독립 실행이 유지된다. focused/전체 관련 회귀 및 producer 일치 확인.
- **Stop Conditions:** 기준 의미 변경 필요, 범위 밖 수정 필요, 기존 변경과 충돌, 필수 회귀 실패.
- **Verification:** 먼저 실패 재현 test, 최소 수정, 관련 suite·compileall·diff check;
  S01에서 새 독립 세션의 root 복구와 중단 재개를 실제 재실행한다.
- **Expected Output:** runtime 수정·검증 근거와 S01 재검증 입력. 전역 설치·pickitall 수정은 제외한다.
