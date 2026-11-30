---
doc_type: progress
created_at: "2026-11-16"
document_lifecycle: active
approval: {state: pending}
work_status: in_progress
work_ref: R029-D/r029-d-integration-verification
key:
  id: key.work.r029-d.integration-verification.progress
  refs:
    - key.work.r029-d.integration-verification.order
---

# R029-D 통합 검증과 종료 점검 진행 기록

## 현재 상태

- Active Steps: [R029-D/S01]
- Planned Steps: [R029-D/S02]
- 통합 검증에서는 [부모 연결과 내부 기준서의 PR 조회](#부모-연결과-내부-기준서의-pr-조회)를 보완했다. 두 복제본의 원문 식별, Mac의 실제 PR 생성·병합과 Windows 실기 검증도 남아 있다.
- 2026-11-26 작업서 반영: [C의 로컬 구현 결과](../../r029-C/implementation/key-progress-implementation.md)와 임시판의 관찰을 대조해 S01에 수용 조건을 추가했다. 이번 반영에서는 시뮬레이션을 다시 실행하지 않았다. 후속 보완의 정식 구현과 실제 OS별 인증·PR 검증은 대기 중이다.

## 2026-11-16 생성 기록

- 사용자의 부모 Round와 A~D 준비 요청을 문서화했다.
- 후속 역할과 Step은 A에서 조정할 초안이며 해결책·기준 변경을 수락하지 않았다.
- planned/pending으로 생성했으며 조사·구현·설치·이전·권한 변경을 수행하지 않았다.
- 기존 legacy 상태 소유 구조를 유지한다. managed 이전·review mode 선택은 이번 범위가 아니다.

## 2026-11-18 D 실행 착수

사용자가 C 완료 뒤 D 진행을 요청했다. 현재 macOS에서 Git은 사용 가능하지만 gh/GCM은
PATH에서 발견되지 않았고 Windows 실행 환경도 확인되지 않았다. 테스트 저장소·실행 환경을
질문했으며 실제 로그인·설치·원격 쓰기는 수행하지 않는다. 임시 저장소와 GitHub/인증 응답
fixture를 사용한 통합 검증 및 현재 Work의 결과 기록을 진행한다.

## 2026-11-18 로컬 통합·Mac 준비 결과

- 원천→개발자/마케터 독립 clone→push/PR→정책 실패→병합→다른 clone fetch/ff-only sync를
  실제 로컬 Git과 응답 fixture로 검증했다. 다섯 구성의 읽기·쓰기·Git 소유권도 확인했다.
- 깊은 외부 source의 local namespace 오분류를 재현하고 helper의 경로 소유 검증으로 수정했다.
  새 통합 검사 3개와 기존 관련 27개가 통과했다. fixture의 Context Map 누락도 보완했다.
- 전체 package 263개(1개 skip), producer check·diff·repository graph 검증을 통과했다.
  새 테스트의 metadata 관계는 self-host 기대 목록과 정합화했다.
- 사용자는 Mac 실검증을 먼저 완료하고 Windows 컴퓨터에서 추후 사용 검증하도록 지정했다.
  Windows 환경이 있다는 답변을 이 세션에서 실행 가능하거나 테스트가 완료됐다는 뜻으로 보지 않는다.
- 기존 테스트 저장소 URL을 질문했다. Mac에는 Homebrew/gh/GCM이 없어 공식 gh/GCM ARM64
  archive를 임시 폴더에 준비했고 release SHA256 및 version 실행을 확인했다. 기존 osxkeychain
  helper 설정은 유지했으며 실제 로그인·OS 저장소 쓰기·원격 변경은 아직 수행하지 않았다.
- 세부 시나리오별 통과/fixture/미검증과 Mac 준비·다음 절차는 작업서에 기록했다.
  D/S01 진행 중, S02 planned, 부모 미수락을 유지한다.

## 2026-11-18 Connect 구현과 추가 Step 수락

- 사용자 승인에 따라 S03 기준 정렬 → S04 구현·로컬 검증을 수행했다. STD-KEYSTONE-068,
  Connect 기준서와 역할 목록을 추가하고 Init/Author/Coordinator를 연결했다.
- 새 독립 `skills/keystone-connect`에 공통 helper 생성 사본과 생명주기 계약을 제공한다.
  repo-create/repo-status는 등록된 외부 remote만 대상으로 개인/조직·공개 범위를 확인하고
  README 최초 commit, 실제 기본 branch 확인 및 실패 후 상태 조회를 지원한다.
- 기존 인증·clone·check·sync·push·PR·merge를 재사용한다. 기준서 내용은 Author가 소유한다.
  설치 목록/manifest/release 검증에 8번째 패키지를 등록했다.
- 설치 검증에서 격리 모드의 package-local import 실패를 발견했다. 재현 테스트 후 공통
  helper의 script root import 경로를 수정했다. 전체 272 tests 통과(기존 1 skip),
  임시 CODEX_HOME 설치·parity·실행 검사, producer check·compile·diff 검사를 통과했다.
- Skill Creator quick_validate는 PyYAML 부재로 실행 불가였다. 의존성을 설치하지 않고 기존
  YAML subset parser로 frontmatter·이름·설명·placeholder·참조 경로 검사를 통과했다.
- Main은 S03/S04의 기준 정렬·구현·로컬 검증 결과를 수락한다. S01은 실제 Mac 인증·생성·
  연결·PR 검증을 위해 재개하고 S02/부모는 미완료를 유지한다. Windows 실검증은 이후다.
- 실제 원격 저장소 생성·로그인·사용자 skill directory 설치는 하지 않았다. 임시 설치만 수행했다.

검증 로그: `/private/tmp/r029-connect-package-final.log`, `/private/tmp/r029-connect-install.log`.
로그는 폐기 가능한 실행 근거이며 이 기록의 결과와 승인 경계를 대신하는 상태 저장소가 아니다.

## 2026-11-18 Init 준비 방식 선택 후속 반영

- 사용자의 추가 요청·수락으로 Init 기준서에 최초 저장 방식 질답과 재개·기존 구성 재사용을
  먼저 명시한 뒤, 같은 의미를 Init SKILL과 실제 Workflow handoff 단계에 반영했다.
- 내부 새 작성 / 별도 GitHub 새 작성 / 기존 GitHub 연결 중 미결인 첫 묶음의 선택만 묻는다.
  추가 묶음은 한 질문씩 이어가되 이미 명시된 전체 구성이나 추가 없음은 재질문하지 않는다.
  Author의 내용 작성 전에 Connect 준비를 연결하고 외부 전용의 내부 중복 생성을 금지한다.
- 새 기능은 스킬 지침 변경이며 실행 helper·schema·인증 동작은 변경하지 않았다. 기존 contract
  테스트 9개와 diff 검사를 통과했다. 정적 검토는 새 세션의 실제 질문 행동 검증을 대신하지 않는다.
- Main은 이 후속 기준·지침 정렬을 확인했다. 기존 S03/S04 수락 이력은 유지하고 S01 실제
  Mac 초기화·GitHub 검증 및 S02 종료 점검은 계속 미완료로 둔다. 사용자 환경 설치는 수행하지 않았다.

## 2026-11-20 인증 진단·동일 경로 검증 보완

- 사용자 보고: 독립 curl과 하위 프로세스 경로의 차이, 브라우저 이전 keychain 조회 -50,
  trustd 관련 차단 정황. 공개 GCM 소스에서 저장소 조회가 신규 인증보다 앞서는 순서를 확인했다.
  해당 환경의 차단 원인은 직접 재현하지 않았으며 -50만으로 sandbox 원인을 확정하지 않는다.
- 사용자 승인에 따라 S05 기준 정렬 후 S06 구현을 수행했다. Connect 계약에 실행 경계,
  동일 경로 검사, 신규 프로세스 인증 재사용과 호스트 승인/일반 터미널 대안 조건을 추가했다.
- helper는 기존 code/v1 호환을 유지하고 선택적 details에 실패 단계·종료/OS 코드·허용된
  증상 이름만 기록한다. 원문 출력·명령 인자·환경·토큰은 반환하지 않는다. fetch 실패의
  remote_diagnostic을 보존하면서 현재 작업 단위 ask_local 조건을 유지한다.
- auth-check는 도구 실행→비대화식 credential lookup→GitHub 계정 확인을 수행한다.
  login은 저장 후 새 GCM 프로세스로 재조회하고 새 인증으로 API 계정을 확인한다.
  Git 전송은 not_checked로 구분하며 원격 전체 접근 완료를 선언하지 않는다.
- 실패 재현 후 수정: 신규 unit 9개, 실제 subprocess fixture 2개, fetch 진단/gate 1개.
  전체 package 284 tests, 실패 0, 기존 skip 1. 임시 설치, producer parity, compile, diff 통과.
  증거: /private/tmp/r029-auth-package.log, /private/tmp/r029-auth-install.log.
- Main은 S05/S06 기준·구현·로컬 검증 결과를 수락한다. S01은 실제 Mac 인증·키체인·전송과
  호스트 실행 권한 확인을 위해 재개하며 S02/부모 미완료를 유지한다. Windows는 별도 실검증이다.
- 이번 구현 과정에서 실제 로그인·키체인 저장·원격 쓰기·전역 인증 설정 변경은 수행하지 않았다.

- 후속 검증: Work State와 repository graph 모두 오류/경고 0. 사용자 승인 경로로 기존
  설치본을 백업하고 `/Users/joung/.codex/skills`의 8개 패키지를 업데이트했으며 설치 검증 통과.
  실제 인증·네트워크 실행 권한 검증은 별도이며 이 설치 성공으로 대체하지 않는다.

## 2026-11-20 필수 도구 설치 동의 안내 후속 반영

사용자는 필요한 도구를 승인받아 설치하되 공식 출처·경로 등을 실제 값으로 안내하도록 요청했고,
안내 예시의 “안내합니다”를 지적한 뒤 구체 정보 확인 후 동의를 받는 지침 반영을 수락했다.
Connect 기준을 먼저 정렬하고 SKILL·공통 reference에 설치 제안을 구체화하는 절차를 반영했다.
임시 다운로드와 지속 설치 구분, 정확한 변경 범위·권한·검증 결과·제거 방법, 승인 후 설치와
동일 helper 경로 검증·원래 작업 재개를 포함한다. 실제 GCM/gh 설치·로그인은 이번 변경에 포함하지 않는다.
이 변경은 지침이며 새 자동 installer나 실행 helper 변경이 아니다. S01 실환경 검증은 계속 필요하다.

## 2026-11-20 Init 의도 분기와 공통 연결 경로 결과

- 사용자 합의에 따라 S07 기준 정렬 후 S08을 구현했다. 미초기화는 최초 질문, 중단 상태는
  재개, ready/목적 불명확은 실제 값과 설명의 번호 목록, 명확한 목적은 해당 작업으로 바로
  연결한다. 명시적 inspect는 읽기 전용이다. 초기화 질문의 기존 답변은 재사용한다.
- 코드 기반 기준서 갱신은 bootstrap repair가 아니라 관련 차이 조사와 Author 문서 변경으로
  연결하며, 최신 코드만으로 기준을 덮어쓰거나 전체 재생성하지 않는다.
- Init은 실제 Connect SKILL/공통 reference를 읽고 설치·승인·인증·재개 절차를 적용한다.
  DNS/쓰기 실패와 호스트 승인 불가를 구분하며 명시적 정책/기능 부재/실제 거부가 있을 때만
  수동 대안을 안내한다. 선택적 제목 실패는 독립 기록하고 가능한 local Git 준비를 분리한다.
- Git의 정확한 credential-manager 하위 명령 미발견 메시지를 tool_gcm 단계에서만
  not_found로 분류한다. 기존 error code/v1 유지, 다른 exit 1과 keychain 오류는 원인 미확정이다.
- 새 회귀 검사 3개를 포함해 전체 287 tests 실패 0, 기존 skip 1. 임시 설치·producer·compile·
  diff 통과. 로그: /private/tmp/r029-init-routing-tests.log, /private/tmp/r029-init-routing-install.log.
- 지침의 여섯 시나리오(미초기화, ready/목적 불명확, 연결 중단, 명확한 문서 갱신, 명시적 inspect,
  명확한 연결 변경)를 정적으로 대조했다. 새 세션의 실제 분기 행동을 검증했다는 뜻은 아니다.
- Main은 S07/S08 정렬·구현·로컬 검증 결과를 수락한다. S01 실제 Mac Init/Connect 실행과
  인증·전송·권한 검증 및 S02는 미완료를 유지한다. 소비 프로젝트와 실제 도구 설치는 변경하지 않았다.

## 2026-11-20 Init/Connect Git 준비와 선택적 실행 승인 설정

- 사용자 요청에 따라 S09 기준 정렬 뒤 S10 지침을 반영했다. Init/Connect는 필요한 도구,
  local Git 소유·remote/base·OS 인증 및 선택적 프로젝트 승인 설정에 같은 절차를 적용한다.
- 프로젝트 `.codex/config.toml`의 approval_policy/on-request, approvals_reviewer/user,
  sandbox_mode/workspace-write를 실제 현재 값·변경 효과와 함께 제안하고 구체 동의 범위에서만
  적용한다. 기존 granular 정책의 변경 의미와 프로젝트 전체 영향, 제목 동의와 별도 선택을 명시했다.
- TOML 최소 patch·변경 직전 baseline·파싱 검증, top-level/table 충돌 방지, 다른 설정·주석
  보존을 규정했다. 전역 config·trust·관리 정책·network_access·writable_roots는 변경 범위 밖이다.
- 설정 파일 작성과 새 trusted 세션의 실제 정책 확인을 분리한다. 상위 정책이 강제하는 차단을
  우회하거나 현재 세션 권한을 자동 변경하지 않는다. 로컬 commit identity와 GitHub 인증도 구분한다.
- 변경은 스킬/공통 reference와 기준서이며 새로운 config 편집 helper나 자동 installer는 추가하지
  않았다. 실제 현재 프로젝트/소비 프로젝트 config, Git 설정, 인증 정보는 변경하지 않았다.
- 기존 contract 검사 52개 중 실패 0, 기존 skip 1. producer parity·diff 검사 통과.
  로그: /private/tmp/r029-git-setup-contracts.log. 지침 검증은 실제 호스트 정책 적용 증거가 아니다.
- Main은 S09/S10 기준·지침 정렬을 수락한다. S01에서 실제 Init/Connect 설정 제안·선택·적용과
  새 세션 정책 및 Git 인증을 검증한다. S02와 부모 상태는 미완료를 유지한다.

## S01 로컬·Mac 재현 결과

2026-11-26. 개발 저장소의 로컬 HEAD와 원격 main은 모두 `f84fc8fbd753`였고 기준 브랜치에 열린 PR은 0건이었다. 재현에는 미커밋 변경을 포함한 현재 작업본을 사용했다. 공용 `standards_runtime.py`의 SHA-256 앞 12자리는 `3e6d86e8f379`, `github_workflow.py`는 `7ed94b8f4e89`, Linker의 `connected_standards.py`는 `03d1c56f35d0`이었다.

### 로컬 시나리오

기존 두 테스트 모듈은 `python3 -m unittest discover -s skills/tests -p 'test_connected_standards*.py' -v`로 37개 모두 통과했다. 추가 실험은 실제 임시 Git 저장소에 C→A→B와 C→A2→B를 구성하고 GitHub·GCM 응답만 대역으로 제공했다. 기본 14건의 원래 입력 전체와 50개 검증 항목의 대응표는 작업서에서 복구할 수 없었다. 아래는 [작업서에 남은 기본 네 가지 조건과 후속 일곱 가지 조건](key-work-integration-verification.md#다중-저장소-검증)을 현재 CLI로 재구성한 결과다.

| 기본 조건과 입력 | 기대값 | 관찰 결과 |
|---|---|---|
| A의 동일 설정 파일을 바꾸는 #41(B의 기준 브랜치)과 #42(무관한 재고 항목) | B를 검사하면 #41만 표시 | B 검사에는 두 PR이 모두 빠졌다. A의 설정 경로를 별도로 검사하면 두 PR이 모두 표시됐다. |
| C의 내부 기준서에 열린 #52 | 내부 기준서 검사에서 #52 표시 | 결합 검사에는 PR 조회 결과 자체가 없었다. 같은 자료를 명시적 `local / pr-changes`로 조회하면 #52가 나타났다. |
| B에 로컬 미추적 파일, 원격 main의 새 파일, 원문을 수정하는 열린 PR을 동시에 준비 | 세 종류를 구분하고 로컬 파일 보존 | `changed_paths`, `remote_changed_paths`, `open_prs`에 각각 해당 항목이 나왔고 로컬 파일이 보존됐다. |
| 두 부모 아래 B의 같은 조문을 복제한 뒤 한쪽 내용만 변경 | 내용이 같으면 제출 대상 한 곳, 다르면 작업자 선택 | 두 복제 경로는 모두 사용 가능했다. 소유자 조회는 동일·상이한 내용 모두 후보 2개와 `ambiguous`를 반환했다. 실제 편집 선택·PR 제출은 미검증이다. |

| 후속 입력 | 기대값 | 관찰 결과 |
|---|---|---|
| B의 필수 원문을 원격 삭제하고 ff-only 반영 후 재검사 | 복구까지 해당 원문에 의존하는 작업 보류 | 첫 검사 `review_changes`, 다음 검사 `unchanged`. 원문 해시는 null이고 `inspect`는 `entrypoint_missing`이었다. |
| 두 복제본 중 한쪽에서 대상 ID 제거 | 누락 위치를 알려 소유자 선택 보류 | 양쪽 경로를 모두 조회했으나 대상 ID 후보는 1개, 모호성 없음, 탐색 완료로 표시됐다. |
| 한 복제본에서 같은 ID와 같은 내용을 새 경로로 이동 | 이동 근거로 원천을 식별하거나 작업자에게 확인 | 새 경로까지 지정해도 후보 2개와 `ambiguous`가 나왔다. 작업자에게 어떤 질문이 전달되는지는 미검증이다. |
| #41 조회 성공 후 API 장애, 복구 시 열린 목록에서 #41 제거 | 마지막 성공 상태와 비교해 종료·병합 여부 확인 | 장애 직후 기록을 쓰면 `unchanged`, 마지막 성공 기록을 쓰면 `review_remote`였다. 두 경로 모두 PR이 닫힌 이유는 제공하지 않았다. |
| A에서 B의 main을 release로 변경. 두 브랜치는 같은 커밋 | 기존 편집을 보존하고 선언·체크아웃 차이를 보여 준 뒤 재개 | 깨끗한 main에서 `sync_target_mismatch`, 미커밋 파일이 있으면 `local_changes_require_review`였다. main과 파일은 보존됐고 진단에는 브랜치 쌍이 없었다. 작업자 선택 후 재개는 미검증이다. |
| 원문을 stage한 뒤 작업 파일만 HEAD 내용으로 복원하고 미추적 파일 추가 | 인덱스·작업 파일·미추적 경로 각각 보고 | Git의 인덱스와 작업 파일 diff에는 원문이 각각 있었다. helper는 미추적 파일 하나만 보고했다. |
| 같은 작업·커밋·PR로 이전 기록을 넘겨 세 진입점에서 재확인 | 같은 판단 근거에 대한 기존 답 재사용 | 공용·Author·Coordinator의 확인 CLI는 모두 `review_remote`였다. 새 세션에서 같은 질문이 실제로 두 번 표시되는지는 미검증이다. |

### Mac 실환경

- Darwin arm64, Git 2.54.0, GCM 3.0.2, gh 2.105.0. 설치된 Connect의 `auth-check`는 기본 실행 환경에서 `credential_read` 종료값 255였고 호스트 승인 경로에서는 기존 키체인 자격 증명 재사용과 GitHub 계정 `ian-joung` 조회에 성공했다.
- 지정한 `ian-joung/keystone-connect-standards`의 기본 브랜치 main을 조회하고 임시 소비 프로젝트에 단독 복제했다. 로컬 HEAD와 origin/main은 `524c026451db`로 일치했고 연결 원문 `key-standard.md`가 존재했다. 상위 Git의 추적 제외도 확인했다.
- 설치본은 `check --fetch --open-prs`의 `--open-prs` 인자를 거절했다. 저장소 작업본의 Connect에서는 fetch가 성공했고 원격·로컬 HEAD가 일치했으나 PR 조회가 실패해 `ask_local`이었다. 같은 계정과 엔드포인트로 단순 조회는 성공했다. 실제 gh 2.105.0은 helper가 함께 넘기는 `--slurp`와 `--jq`의 조합을 인자 검사에서 거절한다. 기존 GitHub 대역은 이 조합을 허용해 회귀 검사에서 발견되지 않았다.
- 남은 실환경 항목은 Mac의 신규 브라우저 로그인·취소·만료, 실제 push·PR·정책에 따른 병합과 다른 복제본 반영, 새 세션의 질문·권한 동작, Windows 실기 검증이다. 실제 원격 쓰기를 시작할 때에는 사용할 브랜치·파일·PR 범위를 확정한다.

S01은 진행 중이다. STD-KEYSTONE-065~068과 대조한 우선 보완 대상은 실제 gh와 호환되는 PR 조회, 필수 원문 부재 및 인덱스·작업 파일 변경 검출이다. 연결 경로별 PR 판별, 복제본별 조문 확인과 직전 성공 기록 보존도 작업서의 수용 조건에 남아 있다.

## S01 우선 세 건 수정과 재검증

2026-11-26. 수정 전 회귀 검사에서 PR 조회 실패, 원문 누락 두 경우, 스테이징 변경 누락을 재현했다. 공용 `scripts/github_workflow.py`, `scripts/standards_runtime.py`, 여섯 스킬의 생성 사본과 연결 기준서 테스트 두 모듈에 반영했다.

| 수정 | 확인한 결과 |
|---|---|
| 열린 PR 조회 | gh의 페이지별 jq 필터에서 필요한 필드만 한 줄씩 받아 처리한다. Mac의 gh 2.105.0으로 저장소 작업본의 Connect를 실행했다. 지정 저장소의 main fetch와 관련 열린 PR 조회가 모두 성공했고, 대상 기준서에 해당하는 열린 PR은 0건이었다. 이름이 바뀐 파일과 조회 범위가 불완전한 PR 후보는 회귀 검사에서 확인했다. |
| 필수 원문 누락 | 등록 진입점 또는 명시적으로 선택한 원문이 없으면 CLI가 종료값 1과 `required_source_missing`을 반환한다. 결과의 `missing_sources`에서 경로를 확인할 수 있다. 작업별 로컬 사용을 허용하고 이전 결과로 재검사해도 차단됐으며 원문 복구 후 통과했다. |
| 스테이징 변경 누락 | 같은 경로에서 인덱스 변경과 작업 파일 변경이 상쇄돼도 각각 `staged_paths`와 `unstaged_paths`에 표시된다. 미추적 경로는 `untracked_paths`에, 전체 경로는 기존 `changed_paths`에 표시됨을 실제 임시 Git 저장소에서 확인했다. |

직접 관련 검사 41개가 통과했다. 이를 포함한 공용 검사 295개 중 294개 통과·1개 건너뜀, 패키지 검사 545개 통과. 생성 사본 일치, Python 컴파일과 diff 공백 검사를 통과했다. Mac 실환경 확인에는 저장소의 수정본을 사용했다. 사용자 설치본 갱신, 실제 PR 생성·병합, Windows 실기 검증은 이번 수정 결과에 포함되지 않는다.

## 부모 연결과 내부 기준서의 PR 조회

2026-11-26. 소비 프로젝트 C가 A를, A가 B를 연결하는 임시 Git 저장소와 GitHub 응답 대역으로 Connect의 `check --fetch --open-prs`를 실행했다. 수정 전 B 검사에서는 부모 PR이 빠졌고 내부 기준서 검사에서는 PR 조회 자체가 생략됐다.

| 검사 입력 | 수정 후 결과 |
|---|---|
| A의 설정에서 #41은 B의 기준 브랜치를, #42는 무관한 항목을 변경 | B를 한 번 검사해 A의 #41만 확인했다. PR의 공통 조상과 head에서 해당 연결 항목을 비교한다. 비교 자료를 얻을 수 없는 경우에는 #42도 확인 범위가 제한된 후보로 표시했다. |
| C의 작업 브랜치는 feature이고 #52는 내부 기준서를, #53은 다른 파일을 변경 | C의 GitHub 기본 브랜치 main을 대상으로 조회해 #52만 확인했다. 외부 기준서에는 등록된 기준 브랜치를 사용한다. |
| C와 A에 번호가 같은 관련 PR이 하나씩 있음 | C의 #41과 A의 #41을 저장소와 기준 브랜치로 구분했다. C의 조회만 실패한 경우에는 A의 후보를 유지하고 전체 조회 상태를 미확인으로 표시했다. |

공용 검사 296개 중 295개 통과·1개 건너뜀, 패키지 검사 545개 통과. 생성 사본 일치와 컴파일을 확인했다. 이 사례의 GitHub PR은 모의 응답이며 S01은 진행 중이다.

## 조문 이동과 부분 반영 재개

2026-11-26. STD-KEYSTONE-066에 조문 이동 시 사용처를 함께 갱신하고, 재개·종료 시 확인한
기준 브랜치 커밋에서 양쪽을 대조하는 조건을 반영했다. Linker는 지정한 원문 ID와 절, 각
참조 문서의 링크와 선언된 참조를 검사한다. 이전 위치의 누락 시 가까운 첫 부모 이력에서
부모와 자식 본문을 비교한다. Connect는 필수 파일이 사라지면 해당 경로의 커밋과 날짜를
제공하며, 열린 PR 조회 장애를 거쳐도 마지막 성공 결과와 비교할 수 있다.

두 개의 임시 Git 원격과 로컬 복제본에서 Linker CLI를 실행했다. 이동 전, 원문만 이동,
로컬 양쪽 수정, 원문만 병합한 네 단계에서 종료 검사가 실패했다. 참조 문서를 squash 병합한
뒤 양쪽 기준 브랜치와 작업본이 통과했다. 작업본의 링크만 옛 주소로 바꾸자 기준 브랜치는
통과했지만 작업본은 실패했다. 다른 회귀 사례에서는 한 문서에 남은 옛 링크, 옮겨진 ID가
가리키는 절의 불일치와 로컬·공유 조문의 내용 차이를 검출했다.

변경 없는 Connect 오프라인 검사에서 기존 설치본과 수정본을 번갈아 각각 16회 측정했다.
중앙값은 기존 103.4ms, 수정 후 101.8ms였다. 소규모 로컬 저장소에서 Python 시작과 Git
실행을 포함한 값이다. 실제 GitHub 지연과 Windows 실기 검증은 S01에 남는다.

공용 테스트 298개 중 297개 통과·1개 건너뜀, 패키지 테스트 545개 통과. 작업 상태·그래프·
생성 사본·컴파일과 임시 설치·롤백을 확인했다. 0.6.0-dev를 로컬에 재설치하고 설치본에서
정상 링크 통과, 이동 중 불일치 검출, 누락 경로의 Git 이력 반환을 재확인했다.

실사용 검증 01에서 확보한 근거와 다음 재개 지점은 [R029-E 진행 기록](../../r029-E/init/key-progress.md)에 있다.
