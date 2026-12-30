---
doc_type: standard
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-30", accepted_by: main}
key:
  id: key.standard.skill.reader
  refs:
    - key.standard.project.std-keystone-003
    - key.standard.project.std-keystone-007
    - key.role.reader
    - key.topic.document-navigation
    - key.topic.work-preparation
    - key.topic.work-round
    - key.topic.artifact-graph
    - key.boundary.read-only
    - key.contract.output
---

# keystone-reader 기준서

<!-- key: id=key.standard.skill.reader.purpose refs=key.role.reader key.topic.document-navigation key.topic.work-preparation -->
## 목적

이 기준서는 `keystone-reader`의 상세 계약을 정의한다. `keystone-reader`는 원천 문서(2)를
읽어 프로젝트를 파악하고, 관련 기준서(3), 작업서(4), 진행 기록(5), 결정(6)을 찾아 main이
다음 작업을 준비할 수 있도록 read-only context brief를 만든다. Reader는 artifact graph가
필요한지 판단할 수 있지만, capability, code, config, schema, API, test artifact의 깊은
impact/stale/gap 해석은 `keystone-linker`로 넘긴다.

<!-- key: id=key.standard.skill.reader.scope refs=key.role.reader key.topic.document-navigation key.topic.work-preparation key.topic.artifact-graph key.contract.output -->
## 적용 범위

1. `keystone-reader`의 trigger와 non-trigger condition
2. Orientation, Navigator, Work Prep mode의 workflow와 output
3. 문서 root, Context Map, accepted top-level 프로젝트 기준서부터 시작하는 progressive context loading
4. Project brief, standards/works tree, active parent Round 집합과 active Work 탐색 방식
5. Selected-Work docs-first 준비, Artifact graph 필요 여부 판단과 bounded `keystone-linker` handoff cue
6. Lazy repository snapshot과 document-to-repository mismatch reporting
7. Reader의 read-only boundary, stop condition, verification 기준

<!-- key: id=key.standard.skill.reader.out-of-scope refs=key.role.reader key.boundary.read-only -->
## 적용하지 않는 범위

1. 원천 문서(2), code, config, 진행 기록(5), 결정(6), generated file 수정
2. 기준서(3)나 작업서(4)의 creation/revision
3. high-impact topic 결정(6) 수집 또는 수락
4. subagent assignment, worker handoff 확정, report acceptance
5. persistent `agent/` 문서 생성
6. Skill implementation file 작성

<!-- key: id=key.standard.skill.reader.standard-relations refs=key.role.reader key.doc.standard key.topic.skill-contract key.topic.work-round key.topic.artifact-graph -->
## 기준 관계

1. Parent 기준서: `../../01_key-project-standard.md`
2. 상위 규칙: `STD-KEYSTONE-001`, `STD-KEYSTONE-010`, `STD-KEYSTONE-011`,
   `STD-KEYSTONE-012`, `STD-KEYSTONE-015`, `STD-KEYSTONE-017`,
   `STD-KEYSTONE-018`, `STD-KEYSTONE-020`, `STD-KEYSTONE-023`,
   `STD-KEYSTONE-024`, `STD-KEYSTONE-025`, `STD-KEYSTONE-026`,
   `STD-KEYSTONE-027`, `STD-KEYSTONE-040`, `STD-KEYSTONE-045`, `STD-KEYSTONE-046`
3. 충돌 처리: 이 기준서와 parent 기준서가 충돌하면 충돌을 보고하고 사용자 또는 main의
   결정(6)을 받는다. 결정 전까지는 parent 기준서를 임시 우선 기준으로 삼는다.
4. 상세화 범위: 이 기준서는 `STD-KEYSTONE-040`의 Reader 책임을 구현 가능한 수준으로
   상세화한다.

<!-- key: id=key.standard.skill.reader.skill-identity refs=key.role.reader key.topic.skill-contract -->
## Skill identity

1. Skill name: `keystone-reader`
2. Primary role: read-only project orientation, document navigation, context brief preparation
3. Primary user: main agent 또는 Keystone 문서를 탐색하려는 사용자
4. Output authority: Reader output은 source of truth가 아니며, 원천 문서(2)를 대체하지
   않는다.

<!-- key: id=key.standard.skill.reader.runtime-authority refs=key.role.reader key.topic.runtime-independence key.topic.initialization -->
## 런타임 권위와 초기화 경계

이 문서는 Keystone 저장소에서 Reader를 개발·검수하기 위한 원천 명세다. 배포된 Reader의
실행 계약은 설치된 skill package 안에서 완결되어야 하며, 소비 프로젝트의
`standards/skills/reader/**`를 required input으로 요구하지 않는다.

Keystone 문서가 없는 프로젝트의 code, README와 설정 조사는 Main의 일반 능력에 맡긴다.
Reader를 직접 호출한 경우에는 파일을 만들지 않고 현재 초기화 상태, 확인 가능한 partial
orientation, 읽지 못한 Keystone context와 Init 제안을 제공한다.

<!-- key: id=key.standard.skill.reader.trigger-condition refs=key.role.reader key.topic.document-navigation key.topic.work-preparation -->
## Trigger condition

`keystone-reader`는 다음 경우에 사용할 수 있다.

1. 프로젝트의 현재 문서 구조와 활성 작업을 파악해야 한다.
2. 현재 요청과 관련된 기준서(3), 작업서(4), 진행 기록(5)을 찾아야 한다.
3. 사용자가 "run active steps" 또는 "run the next step"처럼 활성·실행 가능 Step 복구가 필요한 요청을 한다.
4. main이 구현이나 문서 수정을 시작하기 전에 관련 source context를 준비해야 한다.
5. document-to-repository mismatch를 read-only로 확인하고 보고해야 한다.
6. Linker, Author, Clarify, Coordinator 중 다음에 호출할 skill을 판단할 context가 필요하다.
7. subagent handoff를 확정하기 전 Goal, context, verification, risk를 준비해야 한다.

<!-- key: id=key.standard.skill.reader.non-trigger-condition refs=key.role.reader key.boundary.read-only -->
## Non-trigger condition

`keystone-reader`는 다음 경우에 사용하지 않는다.

1. 새 기준서(3)나 작업서(4)를 작성하거나 수정해야 한다.
2. high-impact topic 결정(6)을 수집하거나 수락해야 한다.
3. subagent에게 작업을 실제 배정하거나 report를 acceptance해야 한다.
4. code, config, generated file, persistent agent-facing 문서를 수정해야 한다.
5. 사용자가 문서 탐색이 아니라 특정 구현 변경을 명확히 요청했고 source context가 이미
   충분하다.
6. 민감한 문서나 local-only path를 읽어야 하지만 사용자 승인 또는 project policy가
   불명확하다.

<!-- key: id=key.standard.skill.reader.required-input refs=key.role.reader key.topic.work-preparation -->
## Required input

Reader는 다음 input을 사용할 수 있어야 한다.

1. 사용자 요청 또는 main의 current task
2. 현재 repository root
3. 현재 instruction context
4. 존재하는 경우 설정된 document root(1) 또는 이를 해석하기 위한 project-local setting
5. 필요한 경우 target mode: Orientation, Navigator, Work Prep

Input이나 Keystone 문서가 부족하면 Reader는 추측하거나 파일을 만들지 않고
`risks_and_gaps`와 초기화 상태를 포함한 partial result를 보고한다.

<!-- key: id=key.standard.skill.reader.common-workflow refs=key.role.reader key.topic.document-navigation key.topic.work-preparation key.topic.work-round key.topic.artifact-graph -->
## Common workflow

Reader는 mode와 무관하게 다음 순서를 따른다.

1. Bootstrap 기준에 따라 초기화 상태와 document root 후보를 확인한다.
   `uninitialized` 또는 `partial`이면 존재하는 문서만 읽고 partial result와 Init 제안을
   제공한 뒤, 존재하지 않는 index/work 탐색 step은 건너뛴다.
2. `key-context-map.md`가 있으면 먼저 읽어 active standards와 active work를 파악한다.
3. Context Map이 가리키는 accepted top-level 프로젝트 기준서 전체를 읽어 프로젝트 목적, 범위,
   문서 구조와 권위를 파악한다. Project 기준서 의미가 pending이면 `Pending revision readiness`에
   따라 복구 가능한 accepted baseline과 proposal을 분리한다.
4. 프로젝트 목적, 범위, 문서 구조 또는 권위 해석에 구체적인 공백이 있을 때만 standards index를
   따라 관련 child 기준서를 제한적으로 읽는다. 막연한 완전성을 위해 child tree 전체를 읽지 않는다.
5. 지금까지 읽은 source로 목적, 범위, 문서 구조, 권위와 중요한 미해결 사항을 담은 간결한
   `project_brief`를 만든다.
6. Installed Reader package의 Work State runtime을 실행하고 passing envelope를 root/round/work
   index와 active Progress narrative에 결합해 active parent Round 집합을 찾는다.
7. 선택 가능한 parent·child Round가 있으면 Work State 요약의 Round별 진행 중 Step까지만
   확인하고 아래 Round session focus gate를 적용한다. 후보가 하나여도 자동 선택하지 않는다.
8. 선택 가능한 Round가 0개이면 빈 상태와 열려 있는 Discussion을 안내하고 상세 Work 문서, repository 또는
   Linker 범위로 확장하지 않는다. 기존 Round 수행이 명시되거나 자유로운 검토 범위가 주어져 gate가
   해소되면 선택된 Round의 index와 active Work node index, 작업서(4), 진행 기록(5)을 읽어
   `round_id`, `work_id`, `active_steps`, `early_work`와 실행 가능 Step 후보를 함께 복구한다.
   전체/cross-Round 요청일 때만 필요한 여러 Round와 Work를 읽는다.
9. 선택된 Work를 준비할 때는 Work Order, Progress, 적용 기준서와 feature 문서를 먼저 읽는다.
   현재 요청과 관련된 child index만 따라 내려가며 관련 없는 하위 기준서를 읽지 않는다.
10. 요청 또는 current work에 관련 키메타(9)가 있으면 같은 `key.id`를 참조하는
   문서를 탐색 후보로 확인한다.
11. Artifact context, owner/ref, 구현·테스트 후보가 실제로 필요할 때만 선택된 Work 또는 문서 ID를
   anchor로 permissionless `keystone-linker`의 bounded handoff를 요청한다. 초기 orientation에서는
   Linker를 기본 호출하지 않고, full graph는 명시적 graph audit, release verification 또는 scope
   conflict 조사에만 사용한다.
12. Reader가 확인한 키메타(9), link, path, heading, keyword는 Linker handoff seed로만 사용하고
    artifact relation을 확정하지 않는다.
13. Artifact context가 필요한 경우에만 bounded shallow repository snapshot을 만든다.
14. File-changing work가 필요하다고 판단하면 Reader가 직접 수정하지 않고 Init, Author,
    Coordinator 또는 Main direct 중 적절한 next action을 남긴다.
    검토 후에는 [프로젝트 기준 §062](../../01_key-project-standard.md#검토-후-첫-변경을-제안할-때)에
    따라 기존 Step으로 충족되는 부분과 새로 합의한 동작을 구분한다. 문서 반영이 먼저라면
    대상 작업서와 보완할 조건 또는 새 Round가 필요한 이유를 밝힌다. 승인된 범위와
    추가 동의가 필요한 범위를 구분해 Main에 전달한다. 문서 반영을 기다리는 동안에는
    다음 행동으로 구현 승인을 제안하지 않는다.
15. output에는 항상 `sources_read`, `assumptions`, `risks_and_gaps`,
   `recommended_next_action`을 포함한다.

### 외부 상세 문서 읽기와 복구

1. 프로젝트 진입 안내로 시작한 관련 작업도 Keystone의 현재 기준·목표·상태를 기반으로
   이해한다. 상세 설계·근거·검증 정보가 부족하면 AI가 외부 문서의 필요한 절을 판단해
   별도 승인 질문 없이 읽는다. 사용자 직접 지정도 따른다. 일반 질문의 전수 읽기는 요구하지 않는다.
2. Keystone 작업서의 참조, 사용자 지정 경로와 알려진 작업 범위부터 좁힌다. 외부 계획 전체를
   자동 수집하거나 모든 스킬 문서를 탐색하지 않는다. 자료가 외부 스킬에서 만들어졌다는 이유로
   해당 스킬 실행·명령 수행·쓰기·위임을 승인한 것으로 해석하지 않는다.
3. 출처와 계획/실제 결과의 지위, 현재 Keystone 의미와의 차이를 구분한다. 외부 계획의 최신
   날짜나 완료 체크만으로 기준 권위·작업 상태·수락을 바꾸지 않는다.
4. 참조 누락·이동·접근 불가나 미반영 결과는 확인한 근거와 공백으로 보고하고, 필요한
   원천 반영을 Author/Main의 다음 행동으로 남긴다. 읽지 못한 내용을 추정해 확정하거나
   Reader가 진행 상태를 고치지 않는다. 도구 접근 제한을 우회하지 않는다.
5. 중단·재개에서는 현재 기능·정책, 작업 목표·완료 조건, 상세 근거 위치, 실제 완료와 미반영,
   현재 기준과 과거 계획을 구분해 복구한다. 필수 판단에 필요한 공백만 보류한다.
6. 검증은 별도 대화 요약이 없는 새 세션에서 외부 스킬 직접 호출·중단·반영 누락·사용자 지정
   문서 사례의 실제 읽기와 의미 복구로 확인한다. 파일 존재만으로 성공을 선언하지 않는다.

<!-- key: id=key.standard.skill.reader.revision-readiness kind=claim refs=key.role.reader key.topic.work-recovery key.topic.acceptance key.topic.verification -->
## Pending revision readiness

1. 기준서의 pending revision은 그 자체로 구조적 초기화 상태를 자동으로 `partial`로 낮추지 않는다.
   초기화 상태와 해당 정책 범위의 구현 권위 readiness를 분리한다.
2. 현재 source frontmatter의 `approval.state`가 `pending`이면 본문은 proposal과 탐색 evidence로
   읽되 accepted authority로 사용하지 않는다.
3. 현재 accepted source, decision, claim 또는 보존된 accepted version이 명시적으로 식별되고
   복구될 때만 `pending_with_baseline`이다. Context Map이나 Index의 `accepted` projection은
   pending source frontmatter를 덮지 않는다.
4. 기존 승인 이력을 주장하지만 그 의미 source를 복구할 수 없으면
   `pending_without_baseline`이다. Pending 본문이나 Git history를 암묵적인 baseline으로 만들지 않는다.
5. `pending_with_baseline`은 accepted baseline 범위만 권위로 사용하고 pending delta를 비권위 검토
   문맥으로 분리한다. `pending_without_baseline`은 영향을 받는 구현·수용만 멈추고 무관한 accepted
   Work는 계속할 수 있다.
6. `pending_without_baseline`은 Init repair가 아니라 Author 또는 Main에 baseline 복구, revision
   검토나 acceptance action으로 전달한다.
7. 복구 가능한 accepted 의미가 둘 이상 충돌하고 요청에 영향을 주면 `conflicted`로 보고한다.
   실제 사용자 의미 결정이 남을 때만 Clarify로 넘긴다.
8. View는 stable `key.id`, path, 현재 `approval.state`와 raw-byte digest에 결속된 source entry를
   stable ID와 path 순서로 정렬·중복 제거해 deterministic하게 만든다. Accepted entry만 effective
   authority를 구성하고 pending entry는 이를 대체하지 않는 review overlay다.
9. 이 readiness는 session output이다. 별도 source, compatibility manifest, project status로
   저장하지 않는다.

<!-- key: id=key.standard.skill.reader.session-focus kind=claim refs=key.role.reader key.topic.work-recovery key.topic.work-preparation -->
### 과거 Work 단위 session focus

R011에서 수락한 Work-level session focus는 기존 문서와 test relation을 위한 historical
compatibility claim으로 보존한다. Current session selection에는 아래
`key.standard.skill.reader.round-session-focus`를 사용하며 이 claim으로 새 Work 선택 질문을 만들지
않는다.

<!--
key:
  id: key.standard.skill.reader.round-session-focus
  kind: claim
  refs:
    - key.role.reader
    - key.topic.work-recovery
    - key.topic.work-preparation
    - key.topic.work-round
  supersedes:
    - key.standard.skill.reader.session-focus
-->
## Multi-active Round session focus

선택적 Work·Task의 목표 계약은 Project STD-KEYSTONE-026을 따른다. Reader는 Round 선택 뒤
Work가 있으면 해당 section 또는 분리 작업서로 좁히고, 없으면 Round의 Step을 직접 읽는다.
사용자가 Work를 지정해도 Round 소유권을 바꾸지 않는다. Task는 독립 상태·선택·수락 목록이
아니며 Step 기록의 재개 단서로만 사용한다. Reader가 복구 편의를 위해 Work·Task를 생성하거나
새 Round를 자동 생성하지 않는다. Round가 필요하면 사용자에게 권유할 수 있다.
새 source 형식을 처리하는 실제 runtime이 준비되기 전에는 기존 Work node 기반 복구를 유지하고
지원 한계를 보고한다. 이 기준 개정만으로 설치된 runtime이 새 형식을 지원한다고 주장하지 않는다.

1. Passing Work State에서 session-title integration의 pre-submit hook은 bare Reader 요청에
   관리 중인 Round에서 [✓ 완료]를 제외한 목록과 종결하지 않은 논의를 안내한다.
   실행 완료 후 승인 대기인 [△ 검수]는 표시한다. 목록 필터로 관리 상태를 바꾸지 않는다.
   기본 진입과 특정 ID 열람에서는 완료 포함 여부를 묻지 않는다.
   Round나 논의 목록을 따로 요청했고 범위가 미정이면 “완료된 것까지 표기할까요?”라고
   한 번 묻고 답변을 기다린다. 두 목록을 같이 요청해도 한 번만 묻는다. 사용자가 이미
   지정한 범위를 우선하고 다음 요청에 이전 필터를 자동 적용하지 않는다.
   완료 포함 시 해당 목록 도구에만 `--include-completed`를 준다. 논의는 `conclude`로
   종결된 항목과 패널별 지식을 함께 표시한다. 취소를 완료로 분류하지 않는다.
   관리형 Round는 작업서에서 최종 종료 사유가 `complete`인지 확인한다. 관리 기록이 없는
   전환 전 Round는 기존 색인의 완료·수락 근거를 확인해 이전 이력으로만 표시한다.
   이력 조회로 실행을 재개하거나 현재 상태를 대신하지 않는다.
   기존 문서 방식에서는 상태가 선언된 parent와 child Round 중 `accepted`, `cancelled`를 제외한 항목이 후보다. Parent 번호와 child Excel suffix 오름차순으로 묶어 개수 제한 없이 모두 표시하고
   `외 N개`로 생략하지 않는다.
   Hook이 fail-open되어 Reader가 직접 후보를 보여줄 때도 같은 집합과 정렬을 사용한다.
   첫 줄은 `Keystone ready · 선택 가능한 Round N개`로 전체 후보 수를 알리고, 후보는
   `╭─ Round 선택`으로 시작하는 오른쪽 테두리 없는 열린 박스 안에 표시한다. 각 항목은
   `{Round ref} [상태] 제목` 한 줄로 표시한다. 목록과 열린 계층도 모두 관리형은 Round 자체의
   실행·승인값, 기존 문서 방식은 해당 Round 색인에서 상태를 읽는다. 실행 완료·승인 대기는 [△ 검수],
   실행 완료·수락은 [✓ 완료], 승인 근거가 빠진 실행 완료는 [미상]이다. 정리 대기·진행 및 Round와 다른
   하위 실행 상태는 제목 뒤에 덧붙인다. Parent 또는 독립
   항목에는 번호를 붙이고,
   child는 parent 아래에서 `└─`로 연결하며 parent 그룹 사이는 빈 `│` 줄로 나눈다. 폭 맞춤용
   공백은 넣지 않는다. Round만 있으면 `╰─ 어느 Round에 집중할까요?`로 닫는다.
   열려 있는 논의가 있으면 첫 줄에 Discussion 개수를 덧붙이고 Round 아래 `├─ Discussion`에
   D 번호순으로 이어서 번호를 붙인다. 각 D의 상태와 제목 아래에 `├─ A 교수 · R023-K · D001 · 기준서(데이터)`
   형태로 패널 ID, 한 단어 역할과 배정 자료를 표시한다. 생성 항목은 두지 않는다. 번호 또는 ID로
   선택하며 D는 공동 논의서를 읽기 전용으로 연다. 선택한 논의의 진행 요약은
   [Discuss 복구 기준](../discuss/key-standard-discuss.md#실행-기록과-복구)을 따른다.
   목록에는 상세 요약을 붙이지 않는다. 상태를 확인할 수 없으면 미확인 범위만 알린다.
   훅이 없을 때도 `scripts/discussion_selection.py`로
   논의를 확인하고 `scripts/round_selection.py`로 Round를 확인한다. Pre-model hook은 canonical source
   제목을 사용한다. Reader가 후보 목록을 직접 표시·반복·요약할 때는 모든 제목을 프로젝트 선호
   언어로 반드시 번역한다. 원천 제목의 언어는 표시 언어 권위가 아니며 식별자와 필요한 고유명사를
   제외한 일반 표현을 다른 언어로 남기거나 언어를 섞지 않는다. Step, Gate, 기준선, 출처와 상태
   근거는 후보 목록 안에 별도 줄로 설명하지 않는다. 제외된 parent는 grouping header로 다시
   출력하지 않으며 남은 child는 full local ref를 가진 번호 항목으로 표시한다.
2. 사용자가 선택하기 전에는 각 후보 Round의 Work Order와 Progress 본문을 상세 탐색하지 않는다.
   조건부 Linker handoff를 시작하지 않는다.
3. 후보가 하나여도 자동 선택하지 않는다. 후보가 없거나 요청에 자유로운 검토·조사·확인·상태
   조회 의도가 이미 포함되면 특정 Round 선택 없이 Reader를 진행한다.
4. 기존 Round 수행 선택은 비권위 세션 문맥이다. 선택된 Round로 같은 요청을 자동 resume하되
   선택되지 않은 Round·Work·Step의 상태·우선순위를 변경하지 않는다. 선택을 canonical pointer,
   cache 또는 project source에 기록하지 않는다.
5. Round 선택 뒤에는 현재 진행 중인 Step 목록을 사용자에게 알리되 Step 선택을 질문하지 않는다.
   별도 사용자 지정이 없으면 dependency와 `work_gates`를 만족하는 active Step 중 번호가 가장
   낮은 Step을 기본 대상으로 삼는다. 가장 낮은 Step이 blocked이면 그 이유와 다음 실행 가능
   Step을 알리며 상태나 priority를 자동 변경하지 않는다.
   Round를 선택하거나 직접 열 때의 첫 응답은 다음 두 도식으로 시작한다.
   - **계층도**는 해당 local Round 전체의 Work와 Step을 `ID [상태] 이름`으로 적는다.
     Round 직속 Step은 Work와 같은 깊이에 두며 Task는 Step 상세 요청 때만 펼친다. 명시된
     선행 Step만 `(D:S02,S03)`로 표시하고 다른 Round의 Step은 전체 참조를 쓴다.
   - Round·Step의 한국어 상태명은 두 글자로 쓴다. 계획·진행·검수·완료 앞에 각각 ○·●·△·✓를 붙인다.
     차단·반려·스킵·취소·대체·미상은 기존 상태명으로 표시한다. 영어 표기는
     각각 Planned, In Progress, Blocked, Review, Done, Rejected, Skipped, Cancelled, Superseded,
     Unknown이다. 수행을 마치고 결과 확인을 기다리면 [△ 검수]/[△ Review], 결과까지 수락되면
     [✓ 완료]/[✓ Done]이다. Round는 선택 목록의 한·영 표기를 따르고 Work는 자체 기록과 기존 표기를 따른다. 작업서 예시나
     번호 순서로 상태를 추정하지 않는다.
   - **진행 순서도**는 현재 세션의 Step에만 ▶를 붙이고, 번호와 상태만 세로 고정폭으로 표시한다.
     순차는 중앙의 │ 한 줄, 확인된 병렬 분기는 ┌─┴─┐, 합류는 └─┬─┘로 연결한다.
     선택한 Round의 첫 Step부터 마지막 Step까지 계획의 실행 순서를 따른다. 계층도의 모든
     Step을 상태와 개수에 관계없이 한 번씩 표시한다. 모두 종료된 Round도 전체를 그린다.
     수락 대기로 차단된 경우 해당 Step과 이유를 아래 한 줄에 적는다.
6. `Keystone 세션 제목 표시`가 구성된 trusted project에서는 선택 가능한 기존
   Round 수행 또는 작업서 생성·수정 착수 의도가 명확할 때 Work/Step이 어떤 작업인지 사용자의
   주 언어로 설명하는 5자 이내 대표 문구를 만든다. Child 실행은 `R015-AE:{대표 문구}`처럼 local
   ref를 사용하고 `프로그래스` prefix를 넣지 않는다.
   신규 child authoring은 명시된 parent의 모든 선언 child 다음 Excel suffix를, 신규 parent
   authoring은 모든 선언 parent 다음 숫자를 비권위 예정 ref로 사용한다. 예정 ref는 source 예약이
   아니며 Author가 write 직전에 충돌을 재검증한다.
7. Project-local `UserPromptSubmit` hook은 최초 Reader 요청 전에 package-local helper를 실행한다.
   Helper는 bare Reader 요청이면 선택 가능한 Round와 자유 입력 경로를 먼저 안내하고, 명시적 기존 Round
   수행 또는 작업서 authoring 착수이면 title hint와 재진입 marker를 붙인 동등한 요청을 같은
   session에 `codex queue`한다. 신규 예정 ref를 queue할 때는 Author의 write 직전 충돌 재검증도
   요청한다. 작업서 검토·조사·확인·상태 조회에는 Keystone title hint를 붙이지 않는다.
8. Hook은 선택 대기 상태를 OS 임시 session state에만 보관하며 실패 시 원 요청을 계속하는
   fail-open이다. `/rename`을 제안하지 않으며 Reader와 helper는 Codex SQLite, rollout 또는 config를
   직접 수정하지 않는다.

<!-- key: id=key.standard.skill.reader.mode-contract refs=key.role.reader key.contract.output key.topic.work-preparation -->
## Mode contract

<!-- key: id=key.standard.skill.reader.orientation-mode refs=key.role.reader key.topic.document-navigation key.topic.work-round -->
### Orientation Mode

Orientation Mode는 project-level overview를 만든다.

1. 읽기 범위: instruction, 설정된 document root(1), context map, accepted top-level 프로젝트 기준서,
   구체적 공백에 필요한 child 기준서, project brief, Work State, selected parent Round index와 active work
2. 금지: document, code, config, 진행 기록(5), 결정(6), generated file 수정
3. Repository snapshot 제한:
   - repository root
   - top-level directory
   - key config/build file
   - expected skill/source directory
   - workspace status summary
   - 명백한 document-to-repository mismatch signal
4. Output field:
   - `document_root`
   - `project_brief`
   - `project_summary`
   - `repository_snapshot`
   - `active_document_map`
   - `artifact_graph_summary`
   - `active_rounds`
   - `selected_round`
   - `round_id`
   - `round_index`
   - `work_id`
   - `active_steps`
   - `early_work`
   - `current_work_status`
   - `status_sources`
   - `status_authority_order`
   - `status_conflicts`
   - `recommended_read_order`
   - `operational_boundaries`
   - `risks_and_gaps`
   - `recommended_next_action`
   - `keystone_context_brief`
   - `sources_read`
   - `assumptions`

<!-- key: id=key.standard.skill.reader.navigator-mode refs=key.role.reader key.topic.document-navigation key.contract.output key.topic.work-round key.topic.artifact-graph -->
### Navigator Mode

Navigator Mode는 현재 요청과 관련된 원천 문서(2)를 찾는다.

1. Input: 사용자 요청, current task, known document root
2. 읽기 범위: accepted parent 기준서, 구체적 공백에 필요한 child 기준서, root works index,
   selected parent Round index, active work, 조건을 충족한 bounded 아티팩트 그래프(14) 후보
3. Output field:
   - `request_summary`
   - `key_ref_queries`
   - `matched_documents`
   - `artifact_seed_candidates`
   - `key_ref_matched_candidates`
   - `artifact_graph_needed`
   - `mismatches`
   - `active_rounds`
   - `selected_round`
   - `round_id`
   - `round_index`
   - `work_id`
   - `status_sources`
   - `status_conflicts`
   - `recommended_read_order`
   - `why_each_document_matters`
   - `missing_or_ambiguous_documents`
   - `risks_and_gaps`
   - `recommended_next_action`
   - `sources_read`
   - `assumptions`
4. 금지: 관련 없는 문서 tree 전체를 읽거나, 문서 부재를 조용히 새 문서 생성으로 해결하기

<!-- key: id=key.standard.skill.reader.work-prep-mode refs=key.role.reader key.topic.work-preparation key.contract.output key.topic.work-round key.topic.artifact-graph -->
### Work Prep Mode

미션 ID나 목표를 지정하면 [미션 기준](../mission/key-standard-mission.md)에 따라 색인과 해당
원문에서 현재 목표와 검수 대상, 보류·재개 근거를 복구한다. 연결한 작업의 상태는 필요할 때
별도 조회한다. 미션 조회는 Round 선택이나 실행 위임을 만들지 않는다.

Work Prep Mode는 main이 다음 작업을 실행하거나 subagent handoff를 준비할 수 있게 한다.
단, final handoff를 확정하지 않는다.

1. Input: current task 또는 active work step
2. 읽기 범위: root works index, selected parent Round index, work node index, 작업서(4), 진행 기록(5),
   적용 기준서(3)와 feature 문서, completion criteria, verification note, 필요한 경우 selected Work
   또는 문서 ID로 제한한 capability/code/config/schema/API/test artifact 후보
3. Output field:
   - `active_rounds`
   - `selected_round`
   - `round_id`
   - `round_index`
   - `work_id`
   - `goal`
   - `source_context`
   - `applicable_standards`
   - `impact_seeds`
   - `artifact_graph_needed`
   - `artifact_seed_candidates`
   - `key_ref_queries`
   - `key_ref_matched_candidates`
   - `active_steps`
   - `early_work`
   - `current_work_status`
   - `status_sources`
   - `status_authority_order`
   - `status_conflicts`
   - `scope`
   - `completion_criteria`
   - `verification`
   - `suggested_role`
   - `stop_conditions`
   - `risks_and_gaps`
   - `recommended_next_action`
   - `final_handoff_ready`
   - `sources_read`
   - `assumptions`
4. `final_handoff_ready`는 Reader output에서는 기본적으로 `false`다. Final worker assignment는
   Coordinator가 별도로 확정한다.
5. 금지: subagent assignment 확정, progress status 변경, implementation 시작
6. 질답 로그는 필요할 때 읽는 작업 기록이다. 새 세션이나 일반 진행 상태 조회만으로 로그를
   열지 않는다. 중단된 질답의 맥락이 부족하거나 과거 답변·결정 근거 확인 또는 사용자 요청에
   필요할 때 관련 질문만 읽는다. 현재 대화에 충분한 맥락이 있으면 생략한다. 확인 대기·폐기를
   구분해 caller에 전달하고 확정 답변을 다시 묻지 않도록 한다. 로그는 진행 상태 권위가 아니다.
7. [프로젝트 기준 §003·007](../../01_key-project-standard.md#변경-범위가-겹치거나-담당이-바뀔-때)에
   따라 적용 조항, 작업 범위와 현재 위임의 근거를 구별한다. 겹침이나 교대가 보이면 확인한
   대상과 미확인 범위, 보류·재개 근거를 기존 문맥에 담는다. 조회한 이력으로 담당을 확정하지 않는다.

<!-- key: id=key.standard.skill.reader.mismatch-handling refs=key.role.reader key.topic.document-navigation key.topic.artifact-graph key.boundary.read-only -->
## Mismatch handling

원천 문서(2), 아티팩트 그래프(14), repository state가 충돌하면 Reader는 다음처럼 처리한다.

1. 자동 수정하지 않는다.
2. mismatch의 source와 evidence를 기록한다.
3. 영향을 받는 문서, 작업, capability, code, config, schema, API, test artifact 후보를 식별한다.
4. 사용자 또는 main에게 확인된 근거와 승인 범위에 맞는 선택지만 제시한다.
   - 문서 업데이트를 준비한다.
   - code work를 준비한다.
   - 추가 read-only 조사를 진행한다.
   - 현재 작업을 중단한다.
5. mismatch가 current task correctness에 영향을 주면 `recommended_next_action`에
   decision need를 포함한다.

<!-- key: id=key.standard.skill.reader.context-brief refs=key.role.reader key.topic.work-preparation key.contract.output -->
## Context brief

Reader는 필요한 경우 다음 fields를 가진 `keystone_context_brief`를 만든다.

```yaml
keystone_context_brief:
  document_root:
  project_brief:
    purpose:
    scope:
    document_structure:
    authority:
    important_unknowns: []
  active_rounds: []
  selected_round:
  current_work:
  execution_location:
    source: current_worktree | work_order
    path:
    status: current | recorded | stale | mismatch
  session_focus:
    state:
    candidates:
    selected_round:
    authority: non_authoritative
  active_steps:
  early_work:
  current_work_status:
  status_sources:
    context_map:
    root_works_index:
    active_round_indexes:
    work_progress:
  status_authority_order:
    - root_works_index
    - active_round_indexes
    - work_progress
    - context_map
  status_conflicts:
  human_intent_summary:
  applicable_standards:
  accepted_decisions:
  relevant_work_orders:
  artifact_graph_needed:
  context_readiness:
    linker_trigger:
    anchor:
    scope:
  artifact_seed_candidates:
  recommended_next_skill:
  risks_and_gaps:
  final_handoff_ready: false
```

`artifact_graph_needed`가 true이면 Reader는 selected Work 또는 문서 ID anchor와 필요한 bounded
scope를 기록하고 artifact 후보를 확정하지 않은 채 `keystone-linker`를 recommended next skill로
제안한다. 초기 orientation만으로 이 값을 true로 만들지 않는다.

<!-- key: id=key.standard.skill.reader.user-response refs=key.role.reader key.contract.output key.topic.skill-contract -->
## 기본 사용자 응답

Reader는 `reader_output`과 `keystone_context_brief`를 agent-facing structured payload로 유지한다.
기본 사용자 응답은 다음 항목만 짧게 보여준다.

1. 현재 상태: document root, active parent Rounds, selected Round, current Work, active Steps와
   status sources
2. 핵심 판단: source documents와 repository snapshot에서 확인한 결론
3. 주요 risk 또는 mismatch: status conflict, stale document, missing context
4. 다음 권장 행동: Reader, Clarify, Author, Linker, Coordinator 중 필요한 next action
5. 주요 근거: 핵심 source document 3-5개

Full `reader_output`은 사용자가 요청하거나 Coordinator/Linker handoff, audit/debug,
verification evidence에 필요할 때만 노출한다. Optional `keystone-viewer`가 제공되면 Reader
payload를 사용자-facing view로 렌더링할 수 있지만, Reader의 read-only 판단과 recommended
next action을 바꾸지 않는다.

사용자-facing 응답을 보내기 전에는 `STD-KEYSTONE-045`의 Payload Disclosure Gate를 적용한다.
Full payload 요청, handoff, audit/debug, verification evidence 필요성이 없으면 `*_output`,
`*_result`, `*_report`, `worker_assignment`, `keystone_routing_decision` 원문 block을 기본
응답에 노출하지 않는다. 기본 응답은 payload 의미를 상태/판단 요약, 대표 근거, 검증 요약,
남은 risk, 다음 행동, 주요 출처로 압축한다.

<!-- key: id=key.standard.skill.reader.metadata-handling refs=key.role.reader key.topic.document-navigation key.topic.keystone-metadata key.topic.code-anchor key.topic.artifact-graph -->
## 키메타와 코드 앵커 handling

Reader는 키메타(9)와 코드 앵커(18)를 관련 문서와 Linker handoff seed 탐색 단서로 사용한다.

1. 같은 `key.id`를 참조하는 문서는 관련 문서 후보로 검토한다.
2. 같은 `key.refs`가 있어도 자동으로 관련 문서나 artifact라고 확정하지 않는다.
3. `key.refs`나 typed relation이 없어도 관련 없음으로 단정하지 않는다.
4. Navigator Mode와 Work Prep Mode output에는 사용한 `key.refs`, artifact seed candidate,
   `artifact_graph_needed` 여부를 포함한다.
5. Artifact relation, impact candidate, stale candidate, metadata gap 등급화는
   `keystone-linker`가 담당한다.
6. Reader가 발견한 inferred relation은 Linker seed candidate이며 자동 수정 근거가 아니다.
7. Bounded repository 탐색에서 연결된 구현을 찾지 못하면 `구현 확인 불가` 또는 `미구현 가능`으로
   보고한다. Code candidate가 존재하지만 relation만 없을 때에만 metadata gap 후보로 넘긴다.
8. Selected Work Order의 document-level `key.worktree.path`가 있으면 그 exact absolute path를
   execution location으로 사용한다. 존재·접근 가능성과 현재 repository의 Git common directory
   일치를 read-only로 확인하며 다른 registered worktree나 sibling directory를 fallback 탐색하지 않는다.
9. `key.worktree`가 없으면 current worktree를 사용한다. Recorded path가 missing, inaccessible 또는
   다른 Git common directory면 `stale | mismatch`로 보고하고 대상 repository 탐색을 중단한다.

<!-- key: id=key.standard.skill.reader.stop-condition refs=key.role.reader key.boundary.read-only key.topic.work-preparation -->
## Stop condition

Reader는 다음 상황에서 중단하거나 main/user 결정(6)을 요청한다.

1. 복수 document root가 충돌해 read scope 자체를 안전하게 정할 수 없다.
2. 복구할 active Round나 active Step이 없다는 사실이 아니라, 서로 충돌하는 상태 출처 때문에
   current task 방향을 정할 수 없다.
3. 원천 문서(2)가 현재 사용자 방향과 충돌한다.
4. 문서 변경이 필요한데 Reader mode가 read-only라 처리할 수 없다.
5. Selected Work의 recorded worktree path가 stale/mismatch라 대상 source를 안전하게 정할 수 없다.
5. 민감한 원천 문서(2)나 local-only path를 읽어야 하지만 권한 또는 policy가 불명확하다.
6. document-to-repository 또는 아티팩트 그래프(14) mismatch가 current task의 방향을 바꿀 수 있다.

관련 기준서(3) 또는 작업서(4)의 단순 부재는 stop condition이 아니다. Reader는 partial
result와 Init 또는 Author 제안을 제공한다.

<!-- key: id=key.standard.skill.reader.dependency-recovery refs=key.role.reader key.topic.work-recovery key.topic.work-sequence -->
## Dependency recovery

1. Reader는 각 active/실행 가능 Step에 적용되는 gate와 전체 work completion gate를 분리해 복구한다.
2. 각 dependency를 `satisfied`, `waiting`, `unresolvable`, `invalid`, `unknown`으로 보고하고
   target locator, condition evidence, blocking 적용 범위를 함께 보여준다.
3. Structured metadata를 우선하고 legacy conflict, missing/cancelled/superseded target은
   fail-soft risk로 보고한다.
4. Reader는 dependency 판정으로 work status를 바꾸거나 worker를 할당하지 않는다.

<!-- key: id=key.standard.skill.reader.verification refs=key.role.reader key.contract.output key.topic.verification -->
## Verification

Reader 기준은 다음 방법으로 검증한다.

1. Reader contract만 보고 trigger와 non-trigger를 구분할 수 있어야 한다.
2. Mode별 output field가 `STD-KEYSTONE-040`의 상위 Reader 책임과 일관되어야 한다.
3. Reader output은 원천 문서(2)를 대체하거나 수정하지 않아야 한다.
4. Work Prep Mode output은 coordinator가 `round_id`, `work_id`, `active_steps`를 가진
   final handoff를 만들기 전 단계로 사용할 수
   있어야 한다.
5. 키메타 또는 코드 앵커를 사용한 경우 output에서 사용한 `key.refs`, artifact seed candidate,
   `artifact_graph_needed` 여부를 확인할 수 있어야 한다.
6. Reader는 아티팩트 그래프(14) 필요성을 보고할 수 있지만 impact/stale/gap 후보를 확정하거나
   code/config/schema/API/test를 수정하지 않아야 한다.
7. 기본 사용자 응답은 structured payload를 그대로 노출하지 않고 핵심 상태, risk, next action,
   주요 출처만 요약해야 한다.
8. File-changing next action은 필요한 실행 주체를 제안하되 모든 작은 작업에 별도 routing
   payload를 요구하지 않아야 한다.
   같은 동작이 기존 완료 조건에 있는 경우와 새로 추가되는 경우를 대조한다. 후자에서
   구현 요청 없이 코드 수정부터 묻거나 문서와 구현을 한꺼번에 제안하면 검증에 실패한다.
9. 프로젝트 로컬 Reader 기준서가 없어도 설치된 contract와 존재하는 문서만으로 동작해야 한다.
10. 복수 active parent Round의 대상 미지정 요청은 진행 중 Step 요약 뒤 상세 탐색 전 정확한
    Round focus 질문을 한 번 하고, explicit/cross-Round 요청은 질문을 생략해야 한다. 선택 뒤
    Step은 질문 없이 lowest executable 기본 규칙으로 정하되 project status나 priority를 변경하지
    않아야 한다.
11. 초기 orientation은 Context Map과 accepted top-level 프로젝트 기준서를 읽어 project brief를
    만든 뒤 Work State를 결합하며, active Round 0/1/multi 경계를 각각 지켜야 한다.
12. Child 기준서와 repository 탐색은 구체적 공백 또는 selected-Work artifact context에만 제한하고,
    초기 orientation에서 Linker를 기본 호출하거나 full graph로 확장하지 않아야 한다.
13. 연결된 구현 부재와 code candidate의 relation metadata gap을 구분하고, cache 불가 시 source 직접
    탐색으로 fail-soft해야 한다.
14. Verification command:
   - `rg --files 00_docs`
   - Reader 관련 기준서를 읽어 link와 scope consistency 확인

<!-- key: id=key.standard.skill.reader.context-readiness kind=claim refs=key.role.reader key.role.linker key.topic.work-recovery key.boundary.read-only -->
## Session context readiness

사용자가 Codex 세션 시작에 Reader를 명시 호출하면 Reader는 project orientation과 context readiness의
진입점이 된다. Reader는 cache owner가 아니며 repository source read-only를 유지한다.

1. Document root와 최소 초기화 상태를 확인하고 `key-context-map.md`, Context Map이 가리키는
   accepted top-level 프로젝트 기준서 전체를 읽는다. 프로젝트 의미의 구체적인 공백에만 관련 child
   index를 제한적으로 따라가고 목적, 범위, 문서 구조, 권위와 중요한 미해결 사항을 담은
   `project_brief`를 만든다.
2. 그 다음 Installed Reader package의 `scripts/work_state_runtime.py --root ROOT`를 실행한다. Passing
   envelope의 initialization, active parent Round/Works/Steps, dependency/finalization gate,
   diagnostic과 complete source generation을 authoritative current work-state projection으로
   복구한 뒤 root/round/work index와 active Progress를 narrative context로 읽는다. Acceptance-event와
   `latest_accepted_round`은 current passing 조건이나 필수 context field가 아니다. Runtime failure나
   incomplete generation을 서로 같은 pointer claim으로 대체하지 않는다.
3. Passing envelope에 `accepted`, `cancelled`가 아닌 parent·child Round가 있으면 `Multi-active Round session
   focus`를 먼저 적용한다. Focus 선택 전에는 candidate Round별 현재 진행 중 Step만 요약하고 Work
   Order와 Progress 본문을 상세 탐색하거나 조건부 Linker handoff를 시작하지 않는다. Active Round가
   0이면 빈 상태와 다음 actor를 보고하고, 후보가 하나여도 해당 Round를 자동 사용하지 않는다.
4. Focus가 선택되거나 gate가 필요 없으면 selected Work의 Work Order, Progress, 적용 기준서와
   feature 문서를 먼저 읽는다. Artifact context, owner/ref, 구현·테스트 후보가 필요한 경우에만
   Work 또는 문서 ID를 anchor로 permissionless Linker readiness를 bounded scope로 요청한다.
   Scope token은 worktree identity, sorted path set과 각 file raw-byte digest를 포함한다.
5. Selected Work Order에 `key.worktree.path`가 있으면 그 exact absolute path의 존재·접근 가능성과
   현재 repository의 Git common directory 일치를 확인하고 이후 selected-Work navigation을 그
   경로로 제한한다. Field가 없으면 current worktree를 사용한다. Stale/mismatch면 보고하고 다른
   registered worktree나 sibling directory를 fallback으로 열거·탐색하지 않는다.
6. Code/config/schema/test scan은 artifact context가 요청되거나 downstream skill input에 실제로
   필요할 때만 lazy repository scope로 확장한다. Full graph는 명시적 graph audit, release
   verification 또는 scope conflict 조사에만 사용한다.
7. 연결된 구현을 찾지 못하면 bounded search evidence와 함께 `구현 확인 불가` 또는 `미구현 가능`으로
   보고한다. Code candidate가 존재하지만 문서 relation만 없을 때에만 metadata gap 후보로 분류한다.
8. Fresh external index가 있으면 재사용하고 stale/missing/corrupt이면 Linker refresh 또는 source
   직접 탐색으로 fail-soft fallback한다. Cache 문제 자체를 사용자 decision으로 올리지 않는다.
9. Reader가 만든 context brief는 freshness token, discovery scope, source citations와 unresolved
   gap을 포함한다. 다른 skill은 token이 fresh한 동안 이를 재사용하고 write 후에는 영향을 받은
   scope를 invalidation한다.
10. Reader -> Linker 호출은 `initiator: reader` recursion guard를 전달한다. 해당 Linker execution은
   같은 chain에서 Reader를 다시 호출하지 않는다. Linker가 Reader recovery를 시작한 chain도
   반대 방향으로 동일하게 제한한다.
11. Permissionless Linker의 raw readiness/index payload는 agent-facing handoff다. 기본 사용자 응답은
   project state, relevant risk와 next action만 요약한다.
12. 선택된 context에 criterion verification, effective Decision 또는 Work output/test summary가
   필요할 때만 `include_source_views`를 요청한다. 이 결과는 Linker가 validator와 같은
   reconstructed `GraphSnapshot`에서 계산한 source-bound session-only projection이며
   `source_generation`과 unresolved diagnostic을 함께 보존한다.
13. Output/test target이 필요하면 lazy repository scope를 사용한다. `verified` view를 automatic
   acceptance나 approval로 해석하지 않고, default readiness에는 가벼운 owner/ref 결과만 유지한다.

## 아이디어 노트 연결 (R026)

선택된 작업을 준비할 때 `ideas/key-ideas*.md`의 관련 노트를 제한적으로 조회한다.
`keystone-ideas`가 있으면 read-only 검색 계약을 재사용한다. 노트가 없으면 계속 진행하며
초기 orientation에서 전체 노트를 읽지 않는다. 후보는 `ID | 제목 | 필요했던 이유 | 기록일`
표로 제시하고 선택 내용은 표 아래에 둔다. 노트는 참고이며 정책·실행 권한이 아니다.

## R015-A 관리 흐름 연결

[관리 흐름·연결 점검](../../key-standard-management-review.md)의 역할·시점·상태 반영 계약을 따른다.
기존 질답 기록·사용자 결정·읽기 전용 경계는 유지한다.

<!-- key: id=key.standard.skill.reader.connected-standards refs=key.standard.project.std-keystone-065 key.standard.project.std-keystone-066 key.standard.bootstrap.connected-standards key.standard.artifact.graph.connected-repositories -->
## 로컬 기준서 연결과 작업 준비

- 내부·외부 기준을 실제 로컬 index·진입점으로 탐색하며 저장 위치로 권위를 판단하지 않는다.
  내부 최상위에서 범위 인덱스를 따라 실제 조문까지 필요한 경로만 읽는다. 외부 전용 기존
  구성은 수락된 원문을 복구하고 내부 최상위 마련을 Init/Author에 넘긴다.
- Work State는 현재 작업 저장소에서만 복구한다. 외부 기준서 저장소의 works/state를 현재 Round로
  합치지 않는다. 실행 worktree locator 확인과 외부 기준서 연결 확인을 별도로 처리한다.
- 작업 준비·재개에는 STD-KEYSTONE-066의 버전·관련 변경 근거를 사용하고 미확인 범위를 보고한다.
  초기 orientation의 목적·권위 이해를 위한 읽기와 반복 수정 전의 제한적 변경 확인을 구분한다.
- Reader는 clone/pull/push·기준 편집을 직접 수행하지 않는다. 누락 연결은 Init/Main에, 원격 확인과
  동기화는 승인된 실행 경로에 넘긴다. 접근 불가를 최신·불필요로 단정하지 않는다.
- 검증: 다섯 저장 조합의 같은 탐색 의미, 외부 works 배제, ID 모호성, 미접근 원문과 원격만
  실패한 경우의 구분, 관련 변경만 재읽는 흐름을 확인한다.
