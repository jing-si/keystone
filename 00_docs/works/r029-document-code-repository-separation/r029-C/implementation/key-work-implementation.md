---
doc_type: work_order
created_at: "2026-11-16"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
key:
  id: key.work.r029-c.implementation.order
  defined_steps: [S01, S02, S03]
  refs:
    - key.standard.project
    - key.standard.project.std-keystone-065
    - key.standard.project.std-keystone-066
    - key.standard.project.std-keystone-067
    - key.standard.artifact.graph.connected-repositories
    - key.work.round.r029.index
  relations:
    depends_on:
      - target: key.work.r029-b.standards-alignment.order
work_gates:
  - dependency: key.work.r029-b.standards-alignment.order
    applies_to:
      steps: [S01, S02, S03]
      work_completion: true
    condition:
      work_status: complete
      approval_state: accepted
    optional: false
---

# R029-C 구현·적용 작업서

## Goal

A에서 선택되고 B에서 정합화한 로컬 기준서 트리·다중 Git 연결·제한적 변경 확인·승인 기반
GitHub 협업을 구현하고, 기존 내부 전용 사용과 작업 상태 소유권을 보존한다.

## 승인된 요청과 실행 경계

사용자는 2026-11-16 부모 R029와 A~D 하위 Round의 준비를 요청했다. 생성 당시 planned/pending,
Active Step 없음으로 준비했다. 생성은 실행·수락·설치·이전 승인이 아니다.
2026-11-18 A의 질답·로컬 트리 합의를 바탕으로 구현 항목과 검증 경계를 구체화했다.
당시 개정은 계획 작성이며 C의 구현·설치·인증·원격 실행 승인이 아니었다.
이후 사용자가 B 완료 뒤 C 진행을 요청하여 구현·격리 검증을 수행했다.
실제 로그인·원격 변경·전역 설치는 이 구현에 포함하지 않았다.

## Scope

소비 프로젝트의 의미별 기준서 묶음, 트리 내부의 독립 Git 복제본, 작업 저장소와 기준서
저장소의 분리, 최초 연결 및 GitHub 협업을 지원하는 skill/runtime과 격리된 검증을 다룬다.

제외: 실제 원격 저장소 생성, 조직·계정 권한 변경, 코드·문서·Git 이력 이동 및 공개, 외부 서비스 도입·비용 지출, 비밀정보 복사, R028의 외부 스킬 병용 구현. 실제 이전은 선택된 대상과 승인 범위를 별도로 확정한다.
B의 수락된 계약과 C/S01의 파일 범위 확인 뒤 구현한다. 실제 소비 프로젝트 문서 이동과
Word·PPT·이미지 자동 병합 기능은 제외한다. 실행 환경의 접근 권한 확대를 묵시적으로 수행하지 않는다.

## Source Context

- 00_docs/standards/01_key-project-standard.md — STD-KEYSTONE-001, 010, 015, 019, 026, 051, 057, 059, 061, 062
- 00_docs/standards/bootstrap/key-standard-bootstrap.md — 문서 root·초기화·프로젝트 권위
- 00_docs/standards/artifacts/key-standard-artifact-graph.md — owner/ref·locator·freshness·탐색 경계
- 00_docs/standards/skills/reader/key-standard-reader.md — 읽기 범위·작업 복구
- 00_docs/standards/skills/author/key-standard-author.md — source 소유·쓰기 범위
- `00_docs/standards/key-standard-management-review.md`: Round 연결 점검·Step 정의.
- [부모 목표·경계](../../00_key-index.md).
- [A의 계획](../../r029-A/planning/key-work-planning.md).

## 구현 항목과 조사할 source 범위

경로는 저장소 기준 후보이며 전체 수정 목록이 아니다. S01에서 canonical producer와 재사용
가능성을 확인하고 정확한 파일 범위를 정한다. 기존 R028 등 다른 변경을 덮어쓰지 않는다.

| 항목 | 후보 source | 필요한 동작·완료 근거 |
|---|---|---|
| 연결 설정·최초 준비 | `skills/keystone-init/SKILL.md`, `skills/keystone-init/scripts/`, project config 계약 | 내부 전용은 기존 방식으로 동작; 외부 묶음은 승인된 경로에 복제하고 기존 복제본은 재사용; 상위 Git 중복 추적 제외 |
| 문서 탐색·상태 분리 | `skills/keystone-reader/`, `skills/keystone-author/`, `scripts/work_state_runtime.py`, managed state 관련 producer | 기준서는 내부·외부 통합 탐색, works/state는 현재 저장소에서만 복구; 외부 문서로 같은 작업을 중복 등록하지 않음 |
| owner/ref·변경 범위 | `skills/keystone-linker/scripts/graph_runtime/` 및 관련 계약 | 저장소별 로컬 locator·revision, 변경 목록과 작업 관련 경로의 교차 확인; 관련 문맥만 읽고 unresolved/새 관계 변경 누락을 드러냄 |
| 수정 전 공통 확인 | Author·Coordinator·Reader 계약, `skills/keystone-init/scripts/project_guidance.py` | Step 시작·재개·코드 수정 전 확인; 직접 수정 경로 포함; 해당 작업만 유효한 오프라인 허용 |
| 인증·Git 실행 | 패키지 내 Git 연결 helper의 재사용/추가 위치를 S01에서 확정 | Windows·macOS 브라우저 인증과 OS 보안 저장소; Git 전송과 GitHub PR API 인증 흐름 검증; 토큰 수동 입력·로그 노출 없음 |
| 원격 위임·복구 | Coordinator·Main 직접 실행 안내와 Git helper | 승인된 저장소·브랜치·범위에서 push·PR·병합, 필수 정책 준수; 부분 성공 보존과 남은 작업 재개 |
| 충돌·조문 편입 | Clarify·Author 계약 | 의미 충돌 선질문, 연결된 공통 기준의 예외 명시, 가져온 조문의 출처·독립 편입과 로컬 참조 |
| 회귀·생성 사본 | `skills/tests/`, 대상별 테스트, 기존 생성 스크립트 | 각 저장 조합·실패 경로·기존 내부 전용 호환을 검증하고 사본은 확인한 producer로 갱신 |

S02 안의 작업 순서는 설정·탐색 → 변경 확인 → 인증·원격 실행 → 충돌·복구 통합을 기본으로
제안한다. 이는 새 Step이나 상태 gate가 아닌 구현 계획이며 결과에 따라 bounded Task로 조정한다.
실제 Git 동작은 저장소 경계를 확인한 뒤 실행한다. .gitignore만으로 이미 추적된 파일이
제외된다고 가정하지 않고 그런 경우 이전 승인 필요를 보고한다. 연결 설정이 임의 명령 실행이나
대상 밖 경로 변경의 권한으로 해석되지 않게 한다.

## 구현 전 해결할 기술 검증

A 조사에서 `gh auth login`의 브라우저·시스템 보안 저장소와 `gh auth setup-git`의 credential
helper 지원을 확인했다. GitHub CLI로 HTTPS Git과 PR API를 함께 다루는 경로를 우선 검증 후보로
삼되 아직 구현 선택으로 확정하지 않는다. 평문 저장 fallback은 요구사항 불충족이며, 이를
막는 방법과 기존 계정/helper 설정 보존을 양 OS에서 확인한 뒤 채택한다. 근거 URL은 A에 있다.

`scripts/generate_work_state_runtimes.py`가 package-local Work State·managed state·integration·
dependency 사본의 producer다. 관련 변경은 canonical source에서 수행하고 생성 검사를 사용한다.
`ReferenceScanner`는 Git 추적과 독립적으로 파일을 읽지만 단일 root identity와 ID 공간을 사용한다.
하위 저장소의 provenance·revision을 추가할 때 기존 raw-byte freshness와 bounded paths 처리를
재사용한다. `.gitignore`를 문서 탐색 제외 규칙으로 해석하지 않는다.

- 단일 document root와 외부 기준서 묶음을 구분하는 설정·resolver 확장 방식, 저장소/문서 ID 충돌 처리.
- 관련 기준서 집합과 마지막 확인 버전의 재개 방식. 미커밋 변경·이동·삭제·새 참조를 함께 처리하고
  모든 문서 본문 재읽기로 해결하지 않는다. fetch 결과와 실제 적용 기준을 구분한다.
- Windows·macOS의 Git HTTPS 인증과 GitHub API 인증을 브라우저 기반으로 준비하는 도구 조합.
  실제 도구가 중복 로그인·권한 문제를 만들면 숨기지 않고 해결 방안 또는 미검증 제한을 보고한다.
- 브랜치 생성·선택·worktree와 팀 Git 정책 연동, 변경된 원격 head에 대한 재검증, 저장소별 PR·반영
  상태의 중단 후 복구. 여러 저장소를 하나의 원자적 transaction으로 간주하지 않는다.

## 순서와 의존성

직전 R029-B의 Work가 complete/accepted여야 각 Step 실행과 Work 완료가 가능하다.
구조화 work_gates가 이를 표현한다. A에서 선택이 달라지면 후속 착수 전에 계획·gate를 함께 검토한다.
Step은 나열한 순서로 준비하되 완료 표시만으로 다음 작업의 실행·정책 변경 권한을 확대하지 않는다.
중요 결정이 미결이면 해당 결정에 의존하는 작업을 보류한다.

## Step 계획

### R029-C/S01 · 구현 전 기준 재확인

- **Goal:** 구현 전 기준 재확인의 결과를 확보한다.
- **Scope:** B 이후 요구사항·기준·계획이 달라졌는지 확인하고 정확한 수정 파일·검증·실행 위치를 좁힌다.
- **Source Context:** 이 문서의 공통 Source Context. 선행 Round의 수락된 결과와 A에서 구체화한 계획을 함께 읽는다.
- **Completion Criteria:** 구현 기준이 유효하며 변경 없으면 근거 있는 no_change를 기록한다. 변경이 필요하면 추가 정합화 Step의 수락 전 해당 구현을 보류한다.
- **Stop Conditions:** 기준 변경 미정리, 기록된 worktree 불일치 또는 실행 승인 부재.
- **Verification:** 수락된 기준·작업서·현재 구현을 대조하고 코드 변경 전 00_docs/convention.md를 읽는다.
- **Expected Output:** 범위가 확정된 구현 입력.

### R029-C/S02 · 선택한 개선 구현

- **Goal:** 선택한 개선 구현의 결과를 확보한다.
- **Scope:** 위 구현 항목 중 S01에서 좁힌 파일·계약과 격리된 검증을 수행한다. 하나의 공통 수정 전 확인 계약을 Author·Coordinator·직접 실행에 적용한다.
- **Source Context:** 이 문서의 공통 Source Context와 이 Round 앞선 Step의 실제 결과. 선행 Round의 수락된 결과와 A에서 구체화한 계획을 함께 읽는다.
- **Completion Criteria:** 구현 항목별 동작과 실패 경로가 검증되고, 내부 전용 회귀 및 다중 저장소의 독립 소유를 보존한다. 인증·원격 실환경 미검증은 fixture 통과와 분리해 D에 넘긴다. 최종 기준서·작업 기록에 실제 결과를 반영한다.
- **Stop Conditions:** 정책 변경, 예상 밖 권한·설치·이전 필요 또는 다른 작업 변경과 충돌.
- **Verification:** B의 검증 기대와 A의 재현·수용 조건을 만족하는 focused 검사. 생성 사본이 있으면 canonical producer를 따른다.
- **Expected Output:** 범위 내 구현 및 검증 근거.

### R029-C/S03 · Round 연결 점검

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

## 2026-11-18 B에서 수락한 구현·검증 기준

[프로젝트 기준](../../../../standards/01_key-project-standard.md)의 STD-KEYSTONE-065~067과
[연결 저장소 graph 계약](../../../../standards/artifacts/key-standard-artifact-graph.md)의
identity·locator·revision 규칙을 따른다. B 작업서의 합의→기준→C·D 대조 표가 범위 연결 근거다.
기준 수락만으로 현재 구현·인증 검증 완료를 주장하지 않으며 이 Round의 실행 상태는 유지한다.

## 2026-11-18 구현 결과와 D 검증 입력

### 수정 범위와 소유

- `scripts/standards_runtime.py`: strict v1 JSON 연결 설정, 로컬 bundle·Git 원천 확인,
  승인된 clone/기존 clone 재사용·상위 추적 제외, task/registry/branch/repository에 결속한
  변경 확인과 원격 revision·로컬 HEAD·적용 byte digest 분리.
- `scripts/github_workflow.py`: GCM 보안 저장소·browser 인증, gh PR/API 실행, 작업 범위·HEAD·
  branch·origin/push URL 확인, ff-only sync, head/base 확인과 PR 병합·부분 성공 재개 결과.
  Git과 API는 같은 선택 계정을 사용하며 토큰은 출력/파일에 남기지 않는다.
- `skills/keystone-linker/scripts/connected_standards.py`: 저장소별 기존 graph v2 조회를
  감싸는 v1 응답, `(repository, id)` owner와 모호성 표현. 외부 works/state는 제외한다.
  기존 graph serializer를 public `readiness_response`로 노출하고 이전 이름을 호환 유지했다.
- Init·Reader·Author·Coordinator·Linker의 SKILL은 공통 연결 reference로 연결했다. Clarify는
  충돌 선질문·예외/독립 편입의 차이를 명시했다. Init `project_guidance.py`는 Main 직접 수정
  전에도 같은 확인을 안내한다. 실제 호스트가 이를 따르는지는 D의 행동 검증 대상이다.
- 기존 `generate_work_state_runtimes.py`가 두 runtime과 공통 reference의 package-local 사본을
  생성한다. 사본은 package별 고유 anchor를 갖고 단독 설치에서도 다른 skill import가 없다.
- `skills/tests/test_connected_standards.py`와 self-host graph 예상 관계를 갱신했다. 기존 테스트·
  런타임의 R028 등 다른 변경은 유지했다. Work State 실행 코드는 변경할 필요가 없었다.

### 기술 선택과 호환 경계

원천 config는 `.keystone/standards.json` v1이며 기존 `.keystone/config.yaml`의 문서 root를
대체하지 않는다. 이미 해석한 root와 일치하는지 검증한다. 설정이 없는 내부 전용 사용은 기존
경로를 유지한다. 등록된 외부 전용에서는 local entrypoint를 복구하며 내부 사본을 만들지 않는다.
inspect의 available은 source 수락이나 ready 선언이 아니다.

GitHub HTTPS를 v1 전송 경로로 제한한다. 다른 host·SSH·자격 증명 포함 URL은 임의 변환하지 않고
명시 실패한다. 경로는 로컬 트리 내부이며 Unicode·공백을 지원하지만 symlink·상위 이탈·Git
메타데이터·모호한 pattern은 거절한다. GitHub CLI의 hidden secure-storage 옵션은 평문 fallback
방지책이 아니므로 gh login 대신 GCM의 명시적 keychain/wincredman 저장소를 선택했다.
GCM·gh가 없거나 보안 저장소를 사용할 수 없으면 실패하며 설치나 다른 보관 방식으로 우회하지 않는다.

근거: [GitHub CLI login source](https://github.com/cli/cli/blob/trunk/pkg/cmd/auth/login/login.go),
[GCM 환경 설정](https://github.com/git-ecosystem/git-credential-manager/blob/main/docs/environment.md),
[GCM 보안 저장소](https://github.com/git-ecosystem/git-credential-manager/blob/main/docs/credstores.md).

### 구현·검증 경계

- Helper의 task 승인 필드는 caller가 실제 사용자 위임과 대조할 입력이며 호스트 권한을 대신하지
  않는다. 의미 충돌 판단·질문·답변 기록, 승인된 파일만 stage/commit, 팀 branch 정책은 AI가
  기존 스킬 계약으로 처리한다. CLI가 임의 commit/force push/충돌 해결을 수행하지 않는다.
- remote fetch 결과와 working copy 적용을 구분한다. 관련 본문만 hash/read하며 새 기준·삭제·
  이동·관계 변경은 검토 후보로 보고한다. empty source 목록을 기준 부재로 해석하지 않는다.
- 연결 조회는 repository-qualified bounded owner/ref 탐색이다. 기존 graph wire/ID를 일괄
  migration하지 않으며 모호한 cross-repository ref는 명시적 저장소·경로로 해소해야 한다.
- GitHub head guard는 head에 대한 조건이다. base의 동시 변경을 원자적으로 잠그지 못하므로
  서버의 필수 checks/review와 병합 후 확인이 필요하다. pending/queue는 merged가 아니다.
- 실제 브라우저 인증, 두 OS 보안 저장소 쓰기·재사용·만료·취소, 실제 GitHub 권한·필수 checks,
  새 세션의 직접 수정 전 확인 행동은 미검증이다. fixture 통과와 분리해 D에서 검증한다.
