---
doc_type: work_order
created_at: "2026-11-16"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-11-18", accepted_by: main}
key:
  id: key.work.r029-a.planning.order
  defined_steps: [S01, S02, S03, S04]
  refs:
    - key.standard.project
    - key.work.round.r029.index
---

# R029-A 문제 조사와 계획 구체화 작업서

## Goal

마케터·기획자 등 비개발 참여자가 필요한 기준서를 활용하면서 코드 저장소 접근을 부여받지 않아도 되는 문서·코드 분리 방안을 마련하고, 선택된 범위에서 정합성과 작업 복구를 유지한다. 실제 수정에 앞서 문제·대안·의사결정·검증 조건을 구체화한다.

## 승인된 요청과 실행 경계

사용자는 2026-11-16 부모 R029와 A~D 하위 Round의 준비를 요청했다. 생성 당시 planned/pending,
Active Step 없음으로 준비했다. 생성은 실행·수락·설치·이전 승인이 아니다.
이번 A는 조사와 계획 구체화에 한정한다. 제품 코드·스킬·정책을 직접 변경하는 Step은 없다.

2026-11-18 사용자와 브레인스토밍·질답을 진행했고, 합의 내용을 이 작업서와 B·C·D 계획에
반영하도록 요청받았다. 아래 합의는 후속 설계 입력이며 현행 공통 기준서·스킬 변경이나
실제 원격 실행의 승인이 아니다. 당시 계획 개정에서는 Step 완료·수락을 선언하지 않았다.
이후 최종 검토에서 A의 조사·계획 결과를 Main이 수락했으며 근거는 진행 기록에 남긴다.

## Scope

문서 전용 저장소와 코드 저장소의 책임·접근 범위, 문서 편집 흐름, 원천/배포본 구분, 교차 저장소 식별·연결, 변경 동기화·버전 정합성, 코드 접근 없는 Reader 동작, 이전·복구 방안을 비교한다.

제외: 실제 원격 저장소 생성, 조직·계정 권한 변경, 코드·문서·Git 이력 이동 및 공개, 외부 서비스 도입·비용 지출, 비밀정보 복사, R028의 외부 스킬 병용 구현. 실제 이전은 선택된 대상과 승인 범위를 별도로 확정한다.
검토 후보는 제안이며 수락된 기준이나 확정된 사용자 결정으로 취급하지 않는다.

적용 대상은 Keystone 소비 프로젝트다. Keystone 개발 저장소 자체의 문서 분리는 하지 않는다.
기준서의 저장 위치(내부·외부), 적용 역할(공통·프로젝트), 문서 책임(기준서·작업 기록)을 분리한다.
팀·개인 저장소 운영 방식은 각 팀이 정하며 Keystone이 강제하지 않는다.

## Source Context

- 00_docs/standards/01_key-project-standard.md — STD-KEYSTONE-001, 010, 015, 019, 026, 051, 057, 059, 061, 062
- 00_docs/standards/bootstrap/key-standard-bootstrap.md — 문서 root·초기화·프로젝트 권위
- 00_docs/standards/artifacts/key-standard-artifact-graph.md — owner/ref·locator·freshness·탐색 경계
- 00_docs/standards/skills/reader/key-standard-reader.md — 읽기 범위·작업 복구
- 00_docs/standards/skills/author/key-standard-author.md — source 소유·쓰기 범위
- `00_docs/standards/key-standard-management-review.md`: Round 연결 점검·Step 정의.
- [부모 목표·경계](../../00_key-index.md).
- [질답 로그 Q01~Q05](clarify/20261118T070733Z-external-standards-workflow.md).
- 현재 대화의 로컬 문서 트리·독립 Git·상위 저장소 추적 제외 합의. 폴더명 예시는 확정 이름이 아니다.

## 초기 문제와 조사 범위

사용자는 기준서와 코드가 같은 저장소에 있어 비개발 참여자도 코드를 함께 보게 되는 접근 범위 문제를 제기했다. 현재 권한 설정이나 실제 노출 사고는 확인하지 않았으며 저장소 분리와 문서 공개 범위의 설계를 함께 검토한다.

현재 document-root와 same-repository/worktree 가정, 역할별 필요한 자료, 문서에 포함될 수 있는 코드·운영 정보와 링크를 제한된 표본으로 조사한다. 권한 현황을 볼 수 없으면 unknown으로 남기고 접근 확대 없이 비교 모델을 만든다.

## 아이디어 스케치 출발점 — 미수락 후보

| 검토 후보 | 기대 효과 | 비용·확인할 점 |
|---|---|---|
| 기준서 원천 저장소와 코드 저장소를 독립 운영 | 문서와 코드 접근 권한·편집 책임을 분리 | 교차 저장소 ID·revision 연결과 변경 순서·실패 복구 |
| 제한된 원천에서 허용 문서만 배포하는 별도 저장소 | 공개 범위를 선별하고 민감한 원천을 유지 | 배포본의 비권위 표시·갱신 지연·역방향 편집 정책 |
| 문서 저장소를 개발 환경에서 선택적으로 함께 연결 | 비개발자는 문서만, 개발자는 두 저장소의 문맥을 사용 | 로컬 연결 설정·자격 증명·revision 불일치·탐색 범위 |

위 표는 최초 탐색 후보의 이력이다. 이후 사용자는 외부 원천을 로컬 문서 트리 안의 독립 Git
저장소로 연결하는 방향을 선택했다. 선별 배포본 방식은 이번 기본 구현 대상으로 선택하지 않았다.
문서에 코드 조각·내부 경로·운영 정보가 있을 수 있으므로 Git 저장소 분리만으로 공유 가능성을
보증하지 않는다. 실제 저장소 권한·민감도는 소비 프로젝트가 정한다.

## 합의한 설계 방향

### 로컬 문서 트리와 저장소 소유

1. 내부·외부 기준서는 동등한 탐색 대상으로 취급한다. 외부 여부 자체는 문서 권위를 정하지 않는다.
2. `00_docs/standards/` 아래에 의미별 기준서 묶음을 두고 실제 파일과 로컬 참조를 사용한다.
   `internal/external`을 필수 분류로 만들지 않는다. 정확한 묶음 이름·깊이·설정 key는 B·C에서
   현행 index 기반 탐색과 맞춰 정하며 불필요한 고정 깊이를 강제하지 않는다.
3. 내부 묶음은 현재 프로젝트 Git이 추적한다. 외부 묶음은 트리 안에 복제한 독립 Git이 추적하고
   상위 Git에서는 제외한다. 외부 파일을 상위 저장소에 중복 커밋하지 않는다. Git submodule은
   이번 기본 구성으로 채택하지 않는다. 이미 추적 중인 파일의 이전은 별도 승인 범위다.
4. 작업서·진행 기록은 현재 작업 저장소의 `works/`와 기존 상태 소유 위치에 둔다. 기준서 저장소의
   작업 기록을 현재 프로젝트의 Round·Step으로 합치지 않는다. 팀/개인 운영 여부는 강제하지 않는다.
5. 지원 조합은 외부 공통+내부 프로젝트, 외부 공통+외부 프로젝트, 외부 프로젝트+내부 프로젝트,
   내부 프로젝트만, 외부 프로젝트만이다. 공통·프로젝트 역할과 내부·외부 저장 방식은 독립적이다.
6. 같은 외부 기준서 저장소를 개발자와 마케터의 각 작업 폴더에 별도로 복제할 수 있다.
   로컬 파일은 양쪽에 있지만 각자의 상위 Git에는 들어가지 않는다.
7. 최초 설정자는 기준서 묶음과 저장소 연결을 정한다. 이후 작업자는 위치를 일일이 지정하지 않아도
   로컬 트리를 탐색한다. 누락된 복제본은 발견 후 승인을 받아 복제·연결한다(Q05).

### 기준 권위와 조문 편입

1. 공통 기준서는 프로젝트 기준서의 상위 기준이다. 실제 의미 충돌은 항상 먼저 질문한다(Q02).
   사용자가 공통 기준 수정을 선택하면 공통 원문을, 프로젝트 조정을 선택하면 프로젝트 원문을
   수정하며 후자에는 공통 기준의 예외이고 해당 프로젝트에만 적용됨을 명시한다.
2. 여러 프로젝트 기준서끼리 충돌해도 임의 순서로 덮어쓰지 않는다. 질답 결과에 따라 필요한
   여러 문서를 조정한다. 연결 순서나 저장 위치를 묵시적 우선순위로 사용하지 않는다.
3. 필요한 공통 기준서가 미연결이면 연결을 요청한다. 사용자가 원하지 않으면 해당 조문을
   프로젝트 기준서에 가져와 링크를 대체하고 공통 기준서에서 가져왔다는 출처를 남긴다(Q02-A).
4. 가져온 조문은 프로젝트 기준에 완전히 편입된다. 이후 수정은 공통 기준의 예외로 취급하지
   않으며 자동 동기화 대상으로도 두지 않는다(Q02-B). 실제 원문을 확보할 수 없으면 추측하여
   편입하지 않는다. 원문 확보 방법·출처 버전 표현은 후속 기술 설계에서 구체화한다.

### 변경 확인과 수정 전 조건

1. Step 시작·재개 및 코드 수정 전에 기준서 변경을 확인한다. Author·Coordinator뿐 아니라
   Main 직접 수정 경로에도 같은 조건을 적용한다(Q01·Q01-A).
2. 기준서 전체를 다시 읽지 않는다. 마지막 확인 기준과 Git 변경 목록을 먼저 비교하고 현재
   작업에 적용되는 기준서·연결 문서의 관련 변경만 읽는다. 새 문서·삭제·이동·관계 변경,
   로컬 미커밋 변경의 누락 방지와 경로 충돌 처리는 C·D의 검증 항목이다.
3. 원격 변경 확인과 작업 파일 반영은 구분한다. 로컬 변경을 덮어쓰지 않으며 충돌 시 질답한다.
4. 원격 확인 실패 시 연결할 수 없음을 알리고 현재 로컬을 바탕으로 진행할지 한 번 묻는다.
   답변에 따라 진행·보류하며 허용은 해당 작업에만 유지한다. 세션 전체나 다음 작업에
   전파하지 않는다(Q01-A·Q01-B). 로컬 원문 자체가 없는 상황의 대체 승인은 아니다.

### GitHub 인증·위임·부분 실패

1. GitHub와 Windows·macOS를 대상으로 한다. 사용자는 브라우저로 로그인하며 OS 보안 저장소를
   사용한다. 토큰을 직접 발급·복사하게 하는 흐름은 채택하지 않는다.
2. Git 인증과 PR·병합 API 인증을 연결하는 실제 도구 구성은 미검증이다. Git Credential Manager
   등은 검토 후보이며 단일 로그인이나 양 OS 동작을 이미 구현·검증했다고 주장하지 않는다.
3. 대상 저장소·브랜치·수행 범위를 작업 단위로 승인받으면 AI가 push·PR 생성·최종 병합까지
   이어서 수행한다(Q04). 의미 충돌·범위 변경은 질문하고 실행 환경의 필수 승인 및 GitHub의
   리뷰·검증 조건은 준수한다. 이 제품 동작 합의는 현재 세션의 실제 원격 실행 승인이 아니다.
4. 일부 저장소만 병합되면 이미 병합된 결과는 유지하고 전체 작업은 미완료로 둔다. AI는
   승인 범위 안에서 남은 실패를 해결하고 의미 충돌·범위 변경은 질문한다(Q03). 자동 되돌리기나
   여러 저장소의 원자적 병합을 보장하지 않는다. 재개 시 저장소별 PR·반영 결과를 확인한다.

## 현행 구현 관찰과 후속 확인

읽기 전용으로 확인한 표본은 다음과 같다. 전체 구현·graph 검토 결과는 아니다.

- `skills/keystone-init/SKILL.md`: 하나의 document root 아래 standards·works scaffold를 구성한다.
- `skills/keystone-reader/scripts/work_state_runtime.py`의 `_discover_sources`: repository-relative
  root를 요구하고 document root의 symlink를 거부한다. 이 조건만으로 트리 안의 독립 기준서
  저장소 지원을 판단할 수는 없으며, 외부 저장소의 works가 섞이지 않는지도 확인해야 한다.
- `skills/keystone-author/scripts/managed_work_state.py`의 `StateStore`: 한 repository와 document
  root에 상태를 둔다. 외부 기준서를 연결하더라도 작업 상태 소유권은 유지해야 한다.
- `skills/keystone-init/scripts/project_guidance.py`: 로컬 문서 위치와 직접 실행 경로의 안내를
  생성한다. R028의 기존 변경을 덮어쓰지 않고 필요한 연결·수정 전 조건만 정합화해야 한다.

아직 확정하지 않은 기술 항목은 연결 설정 schema와 저장소 식별, 경로/ID 충돌·local locator,
마지막 확인 버전과 적용 문서 집합의 복구, Git/API 인증 도구 조합, 브랜치 정책 연동,
중단·재시도 기록 방식이다. 기존 계약과 재사용 가능성을 조사한 뒤 B·C에서 좁힌다.
정책상 새 선택이 필요하면 구현자가 추정하지 않고 Clarify로 돌아온다. 실제 소비 프로젝트
이전과 Word·PPT·이미지의 자동 병합 기능은 이번 합의로 추가 승인되지 않는다.

## 2026-11-18 기술 조사와 제한적 연결 점검

### 관찰 결과와 후속 처리

| 관찰 | 근거 | 판단·후속 책임 |
|---|---|---|
| 외부 파일은 상위 Git의 추적 여부와 별개로 읽을 수 있음 | `ReferenceScanner._walk/_admitted/exact_paths`는 `.git` 등 고정 제외 및 명시 includes/excludes를 쓰고 `.gitignore`를 읽지 않음 | 트리 안 독립 clone을 탐색할 기반은 있음. Git 추적 제외와 문서 탐색 제외를 같은 것으로 구현하지 않음(C·D) |
| 현재 스캐너의 identity는 단일 root 중심 | `scanner.py`의 `_worktree_identity`, `index_model.py`의 `OwnerRecord(id,path,locator)`와 `FreshnessToken` | 하위 Git의 저장소 identity·remote revision은 별도 식별이 필요. 현재 raw-byte digest 검증은 재사용하고 원격 최신 확인과 혼동하지 않음(B·C) |
| 문서 ID가 여러 저장소에서 겹칠 수 있음 | 현재 owner 집합은 동일 ID를 같은 scope에서 검색하며 저장소 자격이 없음; 기본 프로젝트 기준서 ID는 `key.standard.project` | 다중 기준서에 기존 ID를 무조건 일괄 변경하지 않음. 모호성 진단과 저장소별 해석 계약을 B에서 정하고 C에서 구현 |
| Work State는 루트 works를 대상으로 함 | `scripts/work_state_runtime.py::_discover_sources`는 document root의 고정 진입점과 `works/`를 수집 | `standards/` 아래 외부 clone의 works가 현재 작업 상태에 자동 합쳐질 이유는 없음. Linker의 docs 전체 탐색은 별도이므로 문서 source scope를 명시적으로 제한해야 함 |
| 기본 초기화는 최상위 프로젝트 기준서 경로를 고정 참조 | Init scaffold, Reader common workflow, `project_guidance.py::render_guidance` | 외부 프로젝트 기준서만 있는 구성을 ready로 판정하고 올바른 진입점을 찾는 계약이 필요. 빈 내부 기준서를 의무 생성하는 우회는 하지 않음(B) |
| linked worktree와 외부 저장소는 다른 개념 | Author Worktree locator 규칙은 동일 Git common directory를 요구 | 외부 기준서를 `key.worktree.path`로 연결하거나 기존 worktree 검증을 완화하지 않음. 작업 실행 위치와 문서 저장소 연결을 별도 표현(B·C) |
| 제한 탐색은 재사용 가능 | `bounded_discovery.py`의 명시 paths·digest·depth/budget, `readiness.py` targeted 경로 | 전체 scan 대신 Git 변경 경로와 현재 적용 문서 경로를 입력으로 사용. 추가/삭제/새 참조 처리와 미커밋 digest를 보강하고 무관 본문 읽기를 측정(C·D) |
| 직접 실행 안내를 확장할 지점이 있음 | `skills/keystone-init/scripts/project_guidance.py`와 `skills/tests/test_project_guidance.py` | Author·Coordinator 안내만 바꾸지 않고 직접 실행의 수정 전 확인도 포함. 안내 문구만으로 호스트 권한 강제가 보장된다고 주장하지 않음 |
| runtime 사본의 producer가 확인됨 | `scripts/generate_work_state_runtimes.py`는 root runtime·managed state·integration·dependency에서 각 package 사본 생성 | 패키지별 파일을 독립 수정하지 않고 producer에서 변경한 뒤 관련 사본을 검증(C) |

위 판단은 실제 기능 구현·양 OS 동작 검증이 아닌 source 조사다. 관련 회귀 후보는
`skills/tests/test_work_state_runtime.py`, `skills/tests/test_project_guidance.py`,
`skills/tests/test_r006_context_readiness_contracts.py`이며 이 조사에서 제품 테스트를 실행하지 않았다.

### GitHub 인증 경로 조사

GitHub CLI의 [auth login 공식 문서](https://cli.github.com/manual/gh_auth_login)는 브라우저 로그인과
시스템 보안 저장소 사용을 설명한다. 동시에 보안 저장소가 없거나 오류가 나면 평문 파일로
fallback할 수 있다고 명시한다. 따라서 로그인 exit code만으로 OS 보안 저장소 요구 충족을
판정하지 않고, 평문 fallback 방지·실패 처리·민감 정보 비노출을 실제 검증해야 한다.

[auth setup-git 공식 문서](https://cli.github.com/manual/gh_auth_setup-git)는 GitHub CLI를 Git의
credential helper로 연결할 수 있다고 명시한다. 이를 근거로 **gh 브라우저 인증 + HTTPS Git
credential helper + gh PR 명령**을 우선 검증 후보로 둔다. 별도 GCM과 GitHub API 로그인을
무조건 이중 설치하는 구성보다 인증 흐름을 묶을 가능성이 있으나, 아직 채택·구현 완료는 아니다.
기존 helper·계정·호스트 설정에 미치는 영향과 저장소 접근 권한은 검증 항목으로 남긴다.

[GCM 보관 방식 문서](https://github.com/git-ecosystem/git-credential-manager/blob/main/docs/credstores.md)의
Windows Credential Manager·macOS Keychain 지원은 대안 근거다. GCM의 Git 인증만으로 PR API
인증까지 해결됐다고 간주하지 않는다. OS별 실제 로그인, 재사용·만료·취소와 PR 병합 검증은
승인된 C·D 환경에서 수행한다. 이번 조사에서는 로그인·원격 접속·전역 설정 변경을 하지 않았다.

### 점검 범위·결과·한계

R029 A~D 작업서·Progress, 부모 index, 직접 관련 기준 10개와 runtime/회귀 후보를 포함한
명시 경로 28개에 Linker targeted discovery를 적용했다. `follow_refs=false`, `max_depth=0`으로
전체 저장소 탐색을 하지 않았고 28개 파일을 모두 읽었다. raw-byte digest와 현재 root identity로
결과를 결속했다. 이 결과는 이후 문서 수정 전 snapshot이며 최신 근거는 재확인해야 한다.

- 오류 0, 경고 47: 지정 scope에서 ref owner 미확인 41, 기존 기준 section의 machine locator 경고 5,
  bounded coverage incomplete 1. 범위 밖 owner 미확인을 삭제·구현 누락으로 해석하지 않는다.
- R029 작업서의 direct ref와 B→A, C→B, D→C dependency target은 이 범위에서 확인됐다.
  선행 상태는 planned/pending이므로 세 gate 모두 waiting이며 자동으로 진행 가능 상태가 되지 않는다.
- 기존 locator 경고는 Coordinator·Init·Linker·Reader verification 및 Reader session-focus section에
  해당한다. 현재 계획의 변경 필요성을 판단하는 본문은 직접 읽되, 기계적 locator 완전성을
  주장하지 않는다. 네 verification anchor는 다른 anchor와 heading 앞에 연속 배치되어 있고,
  Reader session-focus는 historical compatibility 본문에 남아 있다. 관련 기준을 정합화하는
  B에서 의미·이력을 보존한 locator 처리를 검토하도록 넘기며 이번에는 수정하지 않는다.
- A의 합의 → B의 기준 대상 → C의 구현 항목 → D의 시나리오 연결은 검토했다. 현행 기준 변경은
  B의 책임이며 C 산출물은 아직 없다. 전체 graph closure나 제품 동작 검증 완료를 선언하지 않는다.

이번 조사에서 추가 사용자 정책 결정을 요구하는 새로운 충돌은 확인되지 않았다. 남은 항목은
B의 계약 구체화와 C·D의 구현·실환경 검증에 배정한다. A의 최종 완료·수락은 해당 Step의
완료 조건과 위 제한을 Main이 별도로 판단한 뒤 상태에 기록한다.

## 검증 설계의 출발점

검증 항목은 [D의 시나리오 표](../../r029-D/integration-verification/key-work-integration-verification.md)에
구체화한다. 다섯 저장 조합, 역할별 접근, 상위 Git 추적 제외, 기준 충돌·편입, 제한적 변경 읽기,
작업 한정 오프라인 예외, OS별 인증, 승인 범위, 부분 병합 후 재개를 검증한다. 실제 원격·브라우저
검증은 별도 승인된 환경에서 수행하고, fixture 성공과 실제 인증 성공을 구분한다.

## 후속 합의 · 기준서 귀속과 재귀 연결

소비 프로젝트는 내부 최상위 기준서 하나에서 목적과 위임 범위를 안내한다. 새 기준서의 전체
또는 지정 범위를 확인하고 인덱스에 원문의 범위와 로컬 진입점을 둔다. 교차 주제의 원문은
한 곳만 수정하고 필요한 곳에서 참조한다. 기존 외부 전용 구성의 의미와 원문은 보존한다.

C가 A를 가져오면 A에 등록된 B도 A의 상대 경로로 가져온다. 각 부모가 직속 연결을 소유한다.
순환은 차단하고 반복 사용된 원천은 경로를 유지하되 같은 조문의 수정·PR은 한 곳에서 진행한다.
작업자는 코드 수정 전 관련 Git 변경과 열린 PR의 영향 및 처리 방법을 고른다. 외부 원문을
수정할 때에는 알려진 영향과 미확인 범위를 보고 별도로 선택을 받으며 GitHub 정책을 따른다.
구현·검증은 [구현 기록](../../r029-C/implementation/key-progress-implementation.md)에 연결한다.

## 순서와 의존성

선행 Round 의존성은 없다. R028-A와 R029-A는 독립적으로 계획을 구체화할 수 있다.
Step은 나열한 순서로 준비하되 완료 표시만으로 다음 작업의 실행·정책 변경 권한을 확대하지 않는다.
중요 결정이 미결이면 해당 결정에 의존하는 작업을 보류한다.

## Step 계획

### R029-A/S01 · 문제와 현행 계약 조사

- **Goal:** 문제와 현행 계약 조사의 결과를 확보한다.
- **Scope:** 현재 document-root와 same-repository/worktree 가정, 역할별 필요한 자료, 문서에 포함될 수 있는 코드·운영 정보와 링크를 제한된 표본으로 조사한다. 권한 현황을 볼 수 없으면 unknown으로 남기고 접근 확대 없이 비교 모델을 만든다.
- **Source Context:** 이 문서의 공통 Source Context. 자료 접근 범위는 현재 요청과 사용자가 제공한 사례로 제한한다.
- **Completion Criteria:** 현재 증거·기대 동작·차이·미확인 사항을 구분한 문제 목록이 있다.
- **Stop Conditions:** 접근 불가 자료나 실제 사용자 결정 없이는 원인을 확정할 수 없다.
- **Verification:** 사례별 원천과 관찰 결과를 대조한다. 증거 미확보는 재현 성공으로 표현하지 않는다.
- **Expected Output:** 근거가 연결된 문제·가설 목록.

### R029-A/S02 · 아이디어 스케치와 대안 비교

- **Goal:** 아이디어 스케치와 대안 비교의 결과를 확보한다.
- **Scope:** 이 문서의 초기 후보를 출발점으로 유지·수정·조합하고 사용자 흐름과 실패·복구 흐름을 비교한다.
- **Source Context:** 이 문서의 공통 Source Context와 이 Round 앞선 Step의 실제 결과. 자료 접근 범위는 현재 요청과 사용자가 제공한 사례로 제한한다.
- **Completion Criteria:** 후보별 적합성·장단점·제약·운영 부담·미확정 결정을 보여준다. 선택을 사용자 결정으로 위장하지 않는다.
- **Stop Conditions:** 지원 범위·정보 접근·문서 권위에 관한 선택을 임의로 확정해야 한다.
- **Verification:** 문제 목록에 대한 후보별 대응과 누락을 확인한다.
- **Expected Output:** 대안 비교와 권고안 초안.

### R029-A/S03 · 방향 결정과 B·C·D 계획 구체화

- **Goal:** 방향 결정과 B·C·D 계획 구체화의 결과를 확보한다.
- **Scope:** 중요 결정은 Clarify의 한 번에 한 질문·질문별 기록 절차로 정리하고 Author가 해당 원천 문서에 반영한다.
- **Source Context:** 이 문서의 공통 Source Context와 이 Round 앞선 Step의 실제 결과. 자료 접근 범위는 현재 요청과 사용자가 제공한 사례로 제한한다.
- **Completion Criteria:** 선택 이유, 범위·제외, 대상 기준, B·C·D 산출물·검증·중단 조건이 구체적이다. 미결 정책이 구현 허가로 남지 않는다.
- **Stop Conditions:** 핵심 선택 미결, 추가 Round 필요 또는 승인 범위 확장.
- **Verification:** 사용자 결정과 작성된 계획을 대조하고 후속 실행에 필요한 정보를 검토한다.
- **Expected Output:** 수용 가능한 설계·후속 계획과 필요한 결정 기록.

### R029-A/S04 · Round 연결 점검

- **Goal:** Round 연결 점검의 결과를 확보한다.
- **Scope:** A의 문제·결정·계획과 기존 기준, 후속 B·C·D 연결을 이 Round 범위에서 검토한다.
- **Source Context:** 이 문서의 공통 Source Context와 이 Round 앞선 Step의 실제 결과. 자료 접근 범위는 현재 요청과 사용자가 제공한 사례로 제한한다.
- **Completion Criteria:** 미확인·충돌·보류 항목에 처리가 기록되고 후속 계획과 의미가 일치한다.
- **Stop Conditions:** 기준 충돌이나 후속 계획의 실행 범위를 해결하지 못했다.
- **Verification:** 문서·ID·링크·gate 및 Main의 의미 검토. 조사만 수행했다면 구현 산출물 부재를 결함으로 보지 않는다.
- **Expected Output:** A 검토 결과와 후속 재개 조건.

## Round 완료 조건과 검증

- 모든 Step의 완료 조건과 검증 근거를 검토하고 수락된 결과만 Progress에 반영한다.
- 이 Round 범위의 연결 점검과 미해결 항목 처리가 기록되어야 한다.
- 후속 결과를 미리 수락하거나 부모 상태를 자동 전이하지 않는다.
- 신규·변경 문서의 링크·ID·Step 정의·scope와 Work State 복구를 확인한다.
- A의 정책 선택·계획 수락은 실제 수정 착수와 구분한다.

## 예상 산출물과 기록 위치

문제 분석·대안 비교·선택 이유와 후속 계획은 우선 이 작업서에 반영한다. 길거나 독립 검토가 필요할 때만 해당 Round 안의 상세 문서로 분리한다.
진행 상태와 재개 지점은 [진행 기록](key-progress.md)에 보존한다.
외부 스킬이 만드는 계획·보고서는 입력 자료이며 Keystone 원천 문서를 대체하지 않는다.
