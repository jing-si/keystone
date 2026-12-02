---
doc_type: work_order
created_at: "2026-11-16"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-01", accepted_by: main}
key:
  id: key.work.r029-d.integration-verification.order
  defined_steps: [S01, S02, S03, S04, S05, S06, S07, S08, S09, S10]
  refs:
    - key.standard.project
    - key.standard.project.std-keystone-065
    - key.standard.project.std-keystone-066
    - key.standard.project.std-keystone-067
    - key.standard.artifact.graph.connected-repositories
    - key.work.round.r029.index
  relations:
    depends_on:
      - target: key.work.r029-c.implementation.order
work_gates:
  - dependency: key.work.r029-c.implementation.order
    applies_to:
      steps: [S01, S02]
      work_completion: true
    condition:
      work_status: complete
      approval_state: accepted
    optional: false
---

# R029-D 통합 검증과 종료 점검 작업서

## Goal

소비 프로젝트의 로컬 문서 트리에서 내부·외부 기준서 탐색, GitHub 협업, 역할별 접근과
실패 복구를 검증하고 기존 내부 전용 사용의 호환성을 확인한다.

## 승인된 요청과 실행 경계

사용자는 2026-11-16 부모 R029와 A~D 하위 Round의 준비를 요청했다. 생성 당시 planned/pending,
Active Step 없음으로 준비했다. 생성은 실행·수락·설치·이전 승인이 아니다.
2026-11-18 A의 질답·로컬 트리 합의를 바탕으로 아래 검증 시나리오를 구체화했다.
당시 개정은 검증 계획이며 D 실행·원격 계정 사용·브라우저 검증의 승인이 아니었다.
이후 사용자가 C 완료 뒤 D 진행과 Mac 우선 검증을 요청했다.
2026-12-01 사용자 결정으로 Windows 실기 시험은 S01의 사전 검증 범위에서 제외했다.
Windows 호환성은 미검증으로 기록하고, 실제 사용 중 오류가 발생하면 해당 사례를 확인한다.

## Scope

아래 시나리오를 격리된 로컬 저장소·GitHub 응답 fixture 및 별도로 승인된 실환경에서 검증한다.

제외: 실제 원격 저장소 생성, 조직·계정 권한 변경, 코드·문서·Git 이력 이동 및 공개, 외부 서비스 도입·비용 지출, 비밀정보 복사, R028의 외부 스킬 병용 구현. 실제 이전은 선택된 대상과 승인 범위를 별도로 확정한다.
실제 소비 프로젝트의 파일·Git 이력 이전은 수행하지 않는다. macOS에서의 성공을 Windows
성공으로 확대하지 않고, 브라우저 OAuth·OS 보안 저장소 검증은 해당 OS의 실제 근거가 필요하다.

## Source Context

- 00_docs/standards/01_key-project-standard.md — STD-KEYSTONE-001, 010, 015, 019, 026, 051, 057, 059, 061, 062
- 00_docs/standards/bootstrap/key-standard-bootstrap.md — 문서 root·초기화·프로젝트 권위
- 00_docs/standards/artifacts/key-standard-artifact-graph.md — owner/ref·locator·freshness·탐색 경계
- 00_docs/standards/skills/reader/key-standard-reader.md — 읽기 범위·작업 복구
- 00_docs/standards/skills/author/key-standard-author.md — source 소유·쓰기 범위
- `00_docs/standards/key-standard-management-review.md`: Round 연결 점검·Step 정의.
- [부모 목표·경계](../../00_key-index.md).
- [A의 계획](../../r029-A/planning/key-work-planning.md).

## 검증 시나리오와 수용 조건

| 시나리오 | 확인할 결과 |
|---|---|
| 저장 조합 5종 | 외부 공통+내부 프로젝트, 외부 공통+외부 프로젝트, 외부 프로젝트+내부 프로젝트, 내부 프로젝트만, 외부 프로젝트만에서 로컬 트리·참조·쓰기 동작 일치 |
| 역할별 독립 복제 | 개발·마케팅 프로젝트에 같은 기준서 저장소가 각각 존재하며, 코드 접근 없이 기준서·자기 작업 기록만 사용 가능 |
| Git 소유권 | 외부 기준서 변경은 해당 독립 Git에서만 추적; 상위 프로젝트의 add/commit에 중복 포함되지 않음; 기존 추적 파일을 자동 이전하지 않음 |
| 최초 준비·재실행 | 설정된 누락 저장소를 승인받아 복제; 기존 복제본은 재사용; 거절·복제 실패·잘못된 경로·다른 remote·중간 실패 시 기존 파일 보존 |
| 로컬 상태 복구 | 외부 저장소의 works/state를 현재 프로젝트의 Work State로 합치지 않음; 기존 내부 전용 및 legacy/managed 경계 유지 |
| 기준서 권위 | 내부/외부 여부로 우선순위를 만들지 않음; 공통/프로젝트 및 복수 프로젝트의 의미 충돌은 먼저 질문 |
| 예외와 편입 | 연결된 공통 기준에 대한 프로젝트 조정은 예외 명시; 조문 가져오기는 출처를 남기고 독립 편입하며 원래 기준과 자동 동기화하지 않음 |
| 변경 없는 작업 | Step 시작·재개·수정 전에 Git 변경 유무 확인; 관련 변경이 없을 때 전체 기준서 본문을 재읽지 않음을 읽은 파일/byte 근거로 확인 |
| 관련·무관 변경 | 관련 변경만 필요한 문맥과 함께 읽음; 무관 본문은 제외; 이동·삭제·새 기준·참조 변경·미커밋 변경·ID 충돌을 놓치지 않음 |
| 확인 경로 누락 | Author·Coordinator와 Main 직접 코드 수정 모두 같은 확인 조건 적용; 한 경로만 우회해 오래된 기준으로 수정하지 않음 |
| 원격 확인 실패 | 현재 로컬 사용 여부를 한 번 묻고 허용/거절에 따라 진행/보류; 허용은 현재 작업만 유효하며 다음 작업으로 이어지지 않음; 원문 부재를 로컬 최신으로 위장하지 않음 |
| OS별 인증 | macOS에서 브라우저 GitHub 로그인, OS 보안 저장소, 재사용·만료·취소 동작과 토큰 비노출을 점검한다. Windows는 실제 사용 중 발생한 오류를 대상으로 한다. |
| Git와 GitHub API | pull/push뿐 아니라 PR 생성·병합 인증도 실제 확인; 권한 부족을 성공으로 처리하지 않음; 인증 helper 지원만으로 전체 통합을 통과 처리하지 않음 |
| 작업 단위 위임 | 승인된 저장소·브랜치·범위에서 병합까지 진행; 의미 충돌·범위 확장은 질문; 실행 환경의 필수 승인·GitHub 리뷰/검증 조건 우회 없음 |
| 제출 중 변경·충돌 | 로컬 수정 보존, 원격 head 변경 후 재검증, 의미 충돌 선질문 및 답변 기록·반영·재검증 |
| 부분 병합·재개 | 병합된 기준서는 유지, 실패한 코드 PR은 남은 작업으로 복구; 전체 완료 오판·이미 완료한 병합 반복·자동 되돌리기 없음 |
| 접근·경로 경계 | 연결 설정 밖 저장소·경로의 탐색/수정 및 인증 정보 노출 없음; 민감 문서의 공유 가능성을 Git 분리만으로 판단하지 않음 |
| 인증 보관 실패 | OS 보안 저장소 불가 시 평문 파일로 조용히 fallback하지 않음; 기존 계정/helper 설정 보존; 인증 성공 코드만으로 요구 충족을 판정하지 않음 |
| 독립 저장소·worktree 구분 | 외부 기준서가 다른 Git common directory에 있어도 등록한 연결로 처리; Work Order 실행 locator 검증은 기존대로 유지 |
| 같은 ID·외부 전용 초기화 | 서로 다른 기준서 저장소의 같은 ID를 묵시적으로 합치지 않음; 외부 프로젝트 기준서만으로 진입점을 복구하고 내부 중복 기준서 생성 없이 준비 상태 판정 |

기계적 동작은 임시 Git 저장소와 제어 가능한 응답으로 재현하고, 스킬의 질문·판단 흐름은
구체적인 사용자 시나리오로 확인한다. 통과/실패/미검증과 실행 환경·근거를 구분해 기록한다.
실제 원격·브라우저 테스트에 필요한 승인이나 OS가 없으면 해당 검증은 미검증으로 남기고
Windows·macOS 전체 지원 완료를 선언하지 않는다. 안전한 대체 검증과 남은 실환경 절차를 함께 보고한다.

2026-12-01 사용자 결정으로 실제 토큰 만료와 만료 후 재로그인 안내를 미검증으로 남기고 S01을 완료했다. [S02 종료 점검](key-progress-closure-review.md)에 부모 범위의 결과와 제한을 기록했다.

## 순서와 의존성

직전 R029-C의 Work가 complete/accepted여야 각 Step 실행과 Work 완료가 가능하다.
구조화 work_gates가 이를 표현한다. A에서 선택이 달라지면 후속 착수 전에 계획·gate를 함께 검토한다.
Step은 나열한 순서로 준비하되 완료 표시만으로 다음 작업의 실행·정책 변경 권한을 확대하지 않는다.
중요 결정이 미결이면 해당 결정에 의존하는 작업을 보류한다.

## Step 계획

### R029-D/S01 · 통합 시나리오 검증

- **Goal:** 통합 시나리오 검증의 결과를 확보한다.
- **Scope:** 위 시나리오 표를 실행하고 내부 전용 회귀, 역할별 접근, 제한 읽기, 인증·승인, 부분 병합 재개를 검증한다. 저장소 간 자동 rollback을 성공 조건으로 요구하지 않는다.
- **Source Context:** 이 문서의 공통 Source Context. 선행 Round의 수락된 결과와 A에서 구체화한 계획을 함께 읽는다.
- **Completion Criteria:** 합의한 성공·실패·복구 시나리오에 실제 근거가 있고 지원 범위·제약·미검증 조합을 구분한다.
- **Stop Conditions:** 검증 환경 부재·범위 외 변경 필요·수락 조건 미충족.
- **Verification:** A에서 확정하고 B에 반영한 수용 조건을 C 산출물에 적용한다. 문서 존재나 단일 테스트 통과로 의미 정합성을 대신하지 않는다.
- **Expected Output:** 시나리오별 결과·잔여 위험·처리안.

#### 다중 저장소 검증

2026-11-26 세션에서 검토한 내용을 S01의 재현·수용 조건으로 편성했다. 대상은 소비 프로젝트다.
C는 작업자의 프로젝트, A는 C가 연결한 기준서, B는 A가 연결한 기준서다. 각 프로젝트는 자기
내부 최상위 기준서에서 목적과 위임 범위를 정한다. 따라서 A는 자기 저장소에서는 최상위이고
C에서는 하위 기준서다. C의 작업서는 C에 남는다. [A의 설계 합의](../../r029-A/planning/key-work-planning.md#후속-합의--기준서-귀속과-재귀-연결)

**검증 출발점.** 저장소 소스에는 범위별 인덱스, 조문 원문 한 곳과 로컬 참조, 부모별 재귀 복제,
순환 차단, 외부 원문 편집 전 작업자 확인이 반영돼 있다. C의 기록상 공용 검사 290개와
패키지 검사 545개가 통과했고 공용 검사 1개를 건너뛰었다. 아래 임시 실험은 로컬 Git과
GitHub·인증 응답 대역을 사용했다. 이 결과를 신규 기능의 저장소 반영이나 실환경 검증으로
계상하지 않는다. [C의 구현·검증 기록](../../r029-C/implementation/key-progress-implementation.md)

**첫 시뮬레이션에서 검토한 네 가지 보완.** 임시판에서 14개 시나리오와 50개 검증 항목을
확인했다. 다음 작업은 저장소 소스에서 같은 입력으로 결과를 대조하는 것이다.

| 작업자가 마주치는 상황 | 저장소 구현의 수용 조건 |
|---|---|
| B 조문은 그대로인데 A에서 B의 연결 설정이 바뀐다 | 수정 전 한 번의 확인으로 C→A→B 경로에 있는 각 부모의 해당 연결 항목까지 점검한다. 같은 설정 파일에서 B의 기준 브랜치를 바꾼 PR #41과 무관한 재고 항목을 바꾼 #42를 구분한다. 파일 경로만 비교하면 둘 다 후보이므로 해당 항목의 변경까지 확인한다. 무관한 하위 기준서 본문은 읽지 않는다. |
| C의 내부 기준서에 열린 PR이 있다 | 내부 기준서도 소유 저장소 C에서 관련 PR을 조회한다. 모의 PR #52를 작업자에게 제시하고, 작업자가 코드 수정 전 영향과 진행 여부를 결정한다. |
| 로컬 작업과 원격 변경이 동시에 있다 | 로컬에서만 바뀐 경로, 원격 기준 브랜치에 반영된 경로, 열린 PR을 각각 표시한다. 작업자가 적용할 버전을 결정할 때까지 기존 편집을 보존한다. |
| 두 부모가 같은 B 조문을 사용한다 | 각 부모 아래의 실제 파일과 로컬 참조를 유지한다. 원천 저장소·기준 브랜치·조문 ID가 같고 내용도 일치하면 수정·PR 대상은 한 곳이다. 내용이 다르면 차이를 제시하고 어느 내용을 적용할지 먼저 묻는다. |

**추가 시뮬레이션 7건에서 남은 확인 사항.** 앞의 네 가지 보완을 가정한 뒤에도 아래 입력에서
별도 처리가 필요했다. 마지막 행은 사용자에게 같은 질문이 실제로 두 번 표시됐는지까지 확인해야 한다.

| 재현 입력과 관찰 | 후속 검증의 통과 조건 |
|---|---|
| 필수 원문을 원격에서 삭제하고 동기화하면 첫 확인은 변경 검토, 다음 확인은 원문 해시가 비어도 `unchanged`였다. 연결 점검은 `entrypoint_missing`을 반환했다. | 원문을 복구하거나 작업자가 유효한 대체 기준을 정할 때까지 그 원문에 의존하는 수정은 보류한다. 이번 작업의 로컬 사용 동의로 원문 부재를 해제할 수 없다. |
| 같은 원천의 복제본 한 곳에서 조문을 삭제하자 남은 복제본만으로 일치 판정이 났다. | 연결상 있어야 할 복제본과 실제 발견한 조문을 비교한다. 누락된 위치를 보여주고 소유 원문 선택을 보류한다. |
| 복제본 한 곳에서 같은 ID의 조문을 옮기자 경로가 달라 두 후보로 분리됐다. | 원천·기준 브랜치·ID와 이동 근거를 함께 확인한다. 근거가 부족하면 질문하고, 서로 다른 원천이나 브랜치의 같은 ID는 합치지 않는다. |
| PR 조회 장애 중 #41이 병합 없이 닫혔다. 장애 직후 기록을 쓰면 복구 시 `unchanged`, 마지막 성공 기록으로 비교하면 변경 검토였다. | 마지막으로 확인한 PR 상태를 오프라인 진행 기록과 구분해 보존한다. 연결 복구 시 해당 PR의 종료·병합 여부를 다시 조회해 작업자에게 달라진 점을 제시한다. |
| A의 병합으로 B의 기준 브랜치가 main에서 release로 바뀌었다. B의 기존 main 복제본은 같은 커밋이어도 동기화 대상 불일치로 중단됐다. | 선언된 브랜치와 실제 체크아웃을 보여준다. 작업 브랜치와 미커밋 수정을 보존하고 작업자의 선택 뒤 올바른 대상에서 재개한다. |
| 파일을 스테이징한 뒤 작업 파일만 HEAD 내용으로 되돌리면 합산 비교가 스테이징된 수정을 놓쳤다. | 스테이징된 변경, 그 뒤의 작업 파일 변경, 미추적 파일을 따로 확인한다. 서로 상쇄되는 두 변경도 관련 경로로 보고한다. |
| 같은 PR과 같은 커밋으로 다시 확인해도 helper가 변경 검토를 반환했다. 호출 경로의 실제 재질문은 미확인이다. | Author·Coordinator·Main 직접 수정에서 같은 작업·원천·기준 브랜치·PR·커밋·적용 범위·관련 연결 내용이면 기존 답을 재사용하는지 확인한다. 판단 근거가 바뀌면 새로 묻는다. 외부 원문 편집 결정은 별도로 받는다. |

**재개 순서.** 먼저 저장소 소스로 위 두 묶음을 재현해 각 사례의 입력·기대값·실제값을
기록한다. 차이가 확인되면 STD-KEYSTONE-065~068과 대조하고, 수정 범위를 확정한 뒤 공용
원본과 적용 스킬의 정상 진입 경로에서 회귀 검증한다. 승인된 GitHub 대상의 macOS 브라우저
로그인·키체인 재사용·복제·PR 흐름은 S01에 기록한다. S02에서는 Windows 미검증을 포함해
재현 결과와 남은 제한을 근거로 종료 여부를 검토한다.

### R029-D/S02 · Round 연결 및 부모 종료 조건 점검

- **Goal:** Round 연결 및 부모 종료 조건 점검의 결과를 확보한다.
- **Scope:** [부모 R029](../../00_key-index.md)에 등록된 하위 Round의 기준·산출물·검증 결과를 부모 완료 조건과 대조한다. 실사용 결과는 [E의 Init 상황](../../r029-E/init/key-progress.md)과 [F의 기준서 분리 상황](../../r029-F/standards-separation/key-progress.md)에서 확인한다.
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

## 2026-11-18 B에서 수락한 구현·검증 기준

[프로젝트 기준](../../../../standards/01_key-project-standard.md)의 STD-KEYSTONE-065~067과
[연결 저장소 graph 계약](../../../../standards/artifacts/key-standard-artifact-graph.md)의
identity·locator·revision 규칙을 따른다. B 작업서의 합의→기준→C·D 대조 표가 범위 연결 근거다.
기준 수락만으로 현재 구현·인증 검증 완료를 주장하지 않으며 이 Round의 실행 상태는 유지한다.

## 2026-11-18 C의 구체 검증 입력

- 실행 계약·schema·명령 예시는 `skills/keystone-init/references/connected-standards.md`,
  구현/격리 검사는 `scripts/standards_runtime.py`, `scripts/github_workflow.py`,
  `skills/keystone-linker/scripts/connected_standards.py`, `skills/tests/test_connected_standards.py`다.
- 실제 인증 조합은 GCM(browser + OS keychain/wincredman)과 gh(API)다. gh login의 평문 fallback에
  의존하지 않는다. 각 OS에서 도구 유무·보안 저장소 실패·취소·만료·계정 선택·동일 계정의 Git/API
  실행과 기존 전역 설정 보존을 확인한다. 소비 프로젝트 자료 이전은 하지 않는다.
- fixture의 동작 증거와 실제 호스트 행동을 분리한다. 특히 Main 직접 수정 전 확인, 한 번의
  현재 작업 한정 오프라인 질문, 실제 충돌 질답·Author 반영은 별도의 행동 시나리오로 검증한다.
- 실제 GitHub에서 필수 review/check, 원격 head/base 변경, pending queue, 부분 병합 후 재개를
  확인한다. head 조건은 base lock이 아니며 성공한 저장소를 자동 rollback하지 않는다.
- HTTPS v1 범위, unsupported transport/OS 실패, repository-qualified 모호성 해소와 현재
  repository Work State 분리를 회귀한다. C의 설치·로그인·원격 실환경 검증은 수행되지 않았다.

## 2026-11-18 통합 검증 결과와 실환경 준비

### 사용자 지정 순서

사용자는 Mac에서 실제 동작을 먼저 확인하고 Windows는 준비된 다른 컴퓨터에서 나중에
검증하겠다고 했다. Windows의 코드·설정 검토를 실제 사용 성공이나 완전한 호환성 증명으로
승격하지 않는다. 현재 Mac 실검증용 기존 GitHub 테스트 저장소 URL을 질문하고 답변을 기다린다.

### 로컬 통합 범위와 결과

`skills/tests/test_connected_standards_integration.py`는 실제 Git으로 임시 원천 bare 저장소와
개발자·마케터 작업 저장소를 만들고, 실제 공개 CLI를 별도 프로세스로 실행한다. GitHub 전송은
로컬 bare 원천으로만 연결하고 GCM/gh 응답만 fixture로 대체한다. 외부 네트워크·브라우저·
OS 자격 증명 저장소와 전역 Git 설정은 이 검사에서 사용/변경하지 않는다.

| 검증 범위 | 현재 결과 | 한계·후속 |
|---|---|---|
| 다섯 저장 조합 | 로컬 읽기·쓰기·독립 commit·상위 추적 제외 통과 | 원격 사용자 권한은 별도 |
| 개발자·마케터 독립 clone | 같은 원천의 별도 clone/reuse 및 개발자 전용 파일 분리 통과 | GitHub 계정 접근 제어는 미검증 |
| clone→push→PR→merge→다른 clone sync | 실제 로컬 Git과 응답 fixture 통합 통과 | 실제 GitHub 서버 동작은 미검증 |
| 필수 검사 실패·재개 | 실패 시 base 보존, 성공 후 병합, 같은 PR 재개 시 중복 병합 방지 통과 | 실제 branch protection/review/queue는 미검증 |
| remote/local 적용 분리 | fetch 후 remote 차이 감지, sync 전 원문 유지, 명시적 ff-only 적용 통과 | 실제 네트워크 실패는 별도 |
| 외부 works/state | 작업 저장소 Work State에 외부 R777이 혼입되지 않음 | 기존 managed 회귀와 실제 소비 환경은 구분 |
| 깊은 외부 source의 local 오분류 | 실패 재현 후 source_repository_mismatch로 거절하도록 수정·통과 | 제외 glob만으로 소유권을 판단하지 않음 |
| 변경 없음·관련 변경·새 기준·삭제·오프라인·동일 ID | C의 관련 실행 검사 27개를 재실행해 통과 | AI의 실제 질문·문맥 판단은 별도 행동 검증 |
| 공통/프로젝트 충돌·예외·독립 편입 | 기준·skill 계약의 연결 확인 | 새 세션의 실제 질답/Author 반영은 미검증 |
| 직접 Main/Author/Coordinator 확인 | 공통 reference·생성 안내 경로 확인 | 호스트가 지침을 실제 따르는지는 미검증 |
| Mac 도구 | 공식 ARM64 gh 2.105.0, GCM 3.0.2의 checksum 및 실행 확인 | OAuth·Keychain 저장/재사용·취소·만료는 미검증 |
| Windows | wincredman 선택과 subprocess argv·계정 전달·경로 계약 검토 | 실제 Windows 실행 전까지 지원 성공 미선언 |

통합 검사 3개와 C의 27개 검사, 총 30개가 통과했다. 전체 package 검사는 Git 자동 유지보수를
해당 프로세스에서만 비활성화한 조건으로 263개 통과(1개 skip)했다. producer 일치·diff 검사와
repository graph 기계 검증은 통과했다. 격리 Git 테스트의 성공을 실제 인증 성공으로 보고하지 않는다.

### 발견 결함과 수정

깊은 외부 경로에 기존 exclude glob이 적용되지 않아 `local` namespace에서 외부 문서를
현재 저장소 owner로 분류할 수 있었다. 연결 조회 helper에서 실제 경로가 등록 외부 root의
자손인지 먼저 확인해 거절하도록 좁게 수정했다. 기준 의미나 기존 graph wire는 바꾸지 않았다.
새 integration test의 verifies 관계와 self-host 예상 관계를 함께 갱신했다.

### Mac 준비와 다음 실제 검증

현재 Mac은 ARM64이며 gh/GCM/Homebrew가 PATH 및 통상 설치 위치에 없었다. 기존 Git helper는
Xcode의 osxkeychain이다. 공식 release archive를 임시 폴더에만 풀어 실행했고 configure·system
installer·전역 helper 변경은 수행하지 않았다. 파일은 저장소 산출물에 포함하지 않는다.

- gh 2.105.0 ARM64 ZIP SHA256: `2a5d03103ae444927383b93d9ffd65579a26e2eb900ce1cf11f55258d5319ded`
- GCM 3.0.2 ARM64 tar.gz SHA256: `2031e8f81683ff0bd835a762e6cfd0831e9d28cdd5a55b10135c73e9498750cc`
- 실제 대상이 정해지면 현재 Git 정책·branch를 읽고, 전용 테스트 branch·작은 변경 파일·PR 범위를
  명시해 준비한다. 준비한 범위에서 브라우저 인증/OS 저장소와 Git/API의 동일 계정 동작을 확인한다.
- 먼저 Mac에서 읽기/clone·인증 재사용, 변경 확인, push·PR·정책에 따른 병합, 다른 clone의 반영을
  확인한다. 의미 충돌·범위 확대·필수 호스트 승인은 기존 계약을 따른다. 테스트용이 아닌 기존
  인증을 지우거나 token을 임의로 폐기하지 않는다.
- 11월 18일 계획에는 Mac 시나리오를 Windows에서 재현하는 절차가 있었다. 12월 1일 결정에 따라
  Windows에서는 실제 사용 중 오류가 발생한 경우에만 해당 동작을 확인한다.

D/S01은 실환경과 호스트 행동 검증을 기다리는 진행 중 상태다. S02·부모 종료는 수락하지 않는다.

## 2026-11-18 Connect 범위 추가와 실행 순서

사용자는 새 `keystone-connect` 스킬에 원격 기준서 생성·연결·가져오기·업데이트를 맡기는
제안을 수락하고 구현 진행을 요청했다. 실제 원격 대상 생성 승인은 여전히 별개다.
실행 순서는 **S03 → S04 → 기존 S01 재개 → S02**다. S01 실환경 검증은 S04의 선행 완료를 기다린다.

### S03 Connect 기준 정렬

- Goal/Scope: STD-KEYSTONE-068과 Connect 계약을 추가하고 기존 역할·승인 경계와 정렬한다.
- Source Context: STD-KEYSTONE-065~067, 사용자 생성·연결·업데이트 역할 합의.
- Completion Criteria: Init/Author/Connect 책임, 초기 commit, 생성 실패 재개와 실제 원격 승인 분리 명시.
- Stop Conditions: 기존 자료 이전이나 권한 확대가 필요하면 중지한다.
- Verification/Expected Output: 기존 기준과 모순 없음 확인, 기준서·색인·이 작업서 변경.
- Main 검토: 합의와 기준 정렬 확인 및 수락. 기존 S01/S02 완료 이력은 변경하지 않는다.

### S04 Connect 구현과 로컬 검증

- Goal/Scope: 독립 스킬 패키지, 공통 helper 생성 사본, 원격 생성·상태 조회와 호출 경로 구현.
- Source Context: S03 결과와 연결/인증 helper, 소비 프로젝트 독립 실행 규약.
- Completion Criteria: 기존 협업 재사용, 개인/조직 생성·실패·branch 차이 검증, package 검사 통과.
- Stop Conditions: 미지정 GitHub 대상 생성, 기존 source 덮어쓰기, 전역 설치가 필요하면 중지한다.
- Verification: 임시 Git와 mock API, 관련/전체 package suite, producer·diff 검사.
- Expected Output: skills/keystone-connect, helper·관련 routing·테스트와 결과 기록.

S03 정렬 수락 뒤 S04를 수행하며, 실제 GitHub·Windows 인증 검증은 S01에 남긴다.

### S04 결과와 S01 재개

2026-11-18 독립 Connect 패키지, 생성/조회 helper와 설치 경로를 구현했다. 개인/조직 생성,
소유자·승인·visibility 검증, branch 차이, 실패 시 무재시도, 상태 조회, 격리된 설치 실행을
검증했다. 전체 272 tests 통과(1 skip), 임시 설치와 producer/compile/diff 검사 통과.
Main은 S03/S04를 수락한다. 실제 GitHub 생성·브라우저 인증·Windows 검증은 미수행이며
S01에서 별도 대상 범위로 검증한다. 기존 테스트 URL을 기다리는 대신 이 초기 설정 흐름으로
테스트 기준서 저장소를 준비할 수 있다. 실제 생성은 대상 확정과 승인 이후 수행한다.

## 2026-11-20 실행 경계 실패에 따른 후속 정렬

사용자는 네트워크 실행 경로 차이·브라우저 이전 Keychain 조회 실패·trustd 접근 문제 보고를
제공하고 분석 후 진단·동일 경로 검증의 보완 실행을 승인했다. 보고된 원인은 재현 확정과 구분한다.
실행 순서는 **S05 → S06 → S01 재개 → S02**다. 기존 수락 Step은 재개하지 않는다.

### S05 인증 실행 경계 기준 정렬

- Goal/Scope: Connect의 도구/저장소/API/Git 진단과 새 프로세스 인증 재사용 조건 정렬.
- Source Context: 사용자 실패 보고, STD-KEYSTONE-067/068, Connect 기준과 현재 helper.
- Completion Criteria: 원인 미확정, 비밀정보 비출력, 호스트 승인 경계와 재개 조건 명시.
- Stop Conditions: 평문 토큰·전역 권한 확대·호스트 우회가 필요하면 중지.
- Verification/Expected Output: 기준과 승인 범위 대조 및 Connect 기준 개정.
- Main: 합의한 수정 방향과 기준 정렬 확인·수락 후 S06 진행.

### S06 인증 진단과 재사용 검증 구현

- Goal/Scope: 기존 오류 code 유지, 선택적 details, auth-check, login 재조회, fetch 진단 보존.
- Source Context: S05 기준, GitHub/standards runtime 및 패키지 생성기.
- Completion Criteria: 실패 단계·증상만 출력, 신규 GCM 조회 실패 시 login 실패, token 비노출.
- Stop Conditions: 실제 로그인·원격 쓰기·불명확한 자동 재시도는 진행하지 않음.
- Verification: 실패 재현 테스트, 관련/전체 package suite, 생성 사본·임시 설치·문서 검증.
- Expected Output: helper·스킬 지침·검증 결과. Mac/Windows 실검증은 S01에 남김.

### S05/S06 결과와 실환경 검증 재개

2026-11-20 실행 경계 기준 정렬과 진단/auth-check/login 재사용 검증을 반영했다.
기존 오류 code·v1 호환, 원문 비출력, API/Git 확인 분리와 task-local offline gate를 유지했다.
전체 284 tests 실패 0(기존 skip 1), 임시 설치·producer·compile·diff 검증 통과로 Main이
S05/S06을 수락한다. Mac/Windows 실제 키체인 접근과 호스트 승인 성공은 미검증이며 S01에 남긴다.

## 2026-11-20 Init 의도 분기와 Connect 공통 복구 보완

사용자는 Init/Connect의 서로 다른 실행 결과를 보고했고, 초기화 완료·목적 불명확 시에만
현재 설정 목록을 제시하는 흐름에 합의했다. 미초기화에는 목록을 띄우지 않으며 명확한 목적과
중단 상태는 해당 작업으로 바로 이어간다. “진행해 주세요”로 구현을 승인했다.
순서는 **S07 → S08 → S01 재개 → S02**이며 S01 관련 행동 검증은 이 보완 뒤 진행한다.

### S07 의도·상태별 기준 정렬

- Goal/Scope: Init 현재 설정 목록의 조건과 Connect 공통 설치·승인·복구 경계 정렬.
- Source Context: 사용자 합의, Init/Connect 기준과 실제 도구 오류.
- Completion Criteria: 미초기화/재개/ready/명확한 요청 구분, 코드 기반 문서 수정의 Author 경계 명시.
- Stop Conditions: 전체 문서 재생성·권한 우회·미승인 설치 범위 확대 시 중지.
- Verification/Expected Output: 합의와 기준 대조, Init/Connect 기준 개정. Main 정렬 수락 후 S08.

### S08 Init/Connect 분기와 GCM 진단 보완

- Goal/Scope: 스킬 지침·공통 reference 및 GCM missing-subcommand 진단 보완.
- Source Context: S07, 공통 helper·생성기·현재 설치본.
- Completion Criteria: 초기화 경로에서 Connect 절차 실제 로드, 근거 없는 수동 실행 안내 방지,
  실제 설정 목록 규칙, 기존 오류 코드 호환 및 secret 비출력.
- Stop Conditions: 소비 프로젝트 수정·실제 도구 설치/로그인은 이 구현 범위에서 수행하지 않음.
- Verification: 진단 회귀 검사, 관련/전체 suite, producer·graph·Work State·설치 검사.
- Expected Output: 스킬·helper·검증 기록. 새 세션의 실제 안내 행동은 S01 실검증에 남긴다.

### S07/S08 결과

2026-11-20 기준 정렬과 의도별 Init 지침, 실제 Connect 계약 로드와 호스트 승인 분기,
GCM 미발견 진단을 반영했다. 287 tests 실패 0(기존 skip 1), 임시 설치·producer·compile·diff
검증으로 Main이 S07/S08을 수락한다. 정적 시나리오 검토는 새 세션의 실제 행동 증거가 아니며
S01에서 미초기화·재개·ready 목록과 실제 인증/연결을 확인한다.

## 2026-11-20 Git 준비·프로젝트 승인 설정 지원

사용자는 최초 Init의 프로젝트 config 승인 옵션 제안을 수락하고 Init/Connect에서 Git에
필요한 설정을 처리하도록 요청했다. 현재 프로젝트의 실제 권한 변경이나 도구 설치는 별도다.
순서는 **S09 → S10 → S01 재개 → S02**이며 기존 수락 Step 이력을 유지한다.

### S09 Git 실행 준비 기준 정렬

- Goal/Scope: Init/Connect 공통 Git 준비와 선택적 세 항목의 프로젝트 승인 설정 계약.
- Source Context: 사용자 요청, 공식 Codex project config/approval/managed policy 문서, 현재 기준.
- Completion Criteria: 구체 동의·최소 patch·상위 정책 보존·실제 적용 별도 확인·전역 변경 제외 명시.
- Stop Conditions: 권한 우회·현재 정책의 허용 범위 밖 변경이 필요하면 중지.
- Verification/Expected Output: 기존 제목 설정 권한과 별도 범위 정렬, 기준 개정. Main 확인 후 S10.

### S10 Init/Connect 지침과 공통 reference 반영

- Goal/Scope: 요청/상태별 기존 분기를 유지하며 Git 준비와 프로젝트 승인 옵션을 연결한다.
- Source Context: S09, Init/Connect SKILL, 생성되는 공통 reference.
- Completion Criteria: 두 진입점의 동일 계약, 실제 값 안내, 승인된 항목만 변경, 재개/거절 처리.
- Stop Conditions: 이번 변경으로 소비 프로젝트 config·전역 설정·키체인을 실제 수정하지 않는다.
- Verification: 기존 contract suite, producer·diff·graph·Work State·설치 검증.
- Expected Output: 지침·공통 reference·작업 기록. 새 세션 권한 적용은 S01 실검증에 남김.

### S09/S10 결과

2026-11-20 공통 Git 준비·세 항목의 선택적 프로젝트 승인 설정 지침과 기준을 정렬했다.
기존 contract 52 tests 실패 0(기존 skip 1), producer/diff 확인으로 Main이 S09/S10을 수락한다.
실제 config 파일 수정·새 세션의 권한 적용은 수행하지 않았으며 S01에서 검증한다.
