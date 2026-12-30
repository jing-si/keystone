---
doc_type: context_map
key:
  id: key.context-map
  refs:
    - key.topic.document-system
    - key.topic.artifact-graph
    - key.doc.source
    - key.topic.work-sequence
    - key.topic.work-round
    - key.topic.skill-contract
    - key.standard.subagent
    - key.topic.bootstrap
    - key.topic.initialization
    - key.topic.runtime-independence
---

# 프로젝트 컨텍스트 맵

활성 Keystone 계획 문서는 `00_docs/` 아래에 둔다. 현재 Work/Round/Step은 수동 pointer가 아니라
`scripts/work_state_runtime.py --root .`의 source-derived 결과에서 복구하고 accepted history는 각
Round source에서 확인한다.

<!-- key: id=key.context-map.project refs=key.doc.source key.topic.skill-contract key.topic.bootstrap -->
## 프로젝트

이 저장소는 `keystone` 스킬 시스템을 정의하고 구현하기 위한 저장소다. 최종 산출물은
사람이 읽을 수 있는 원천 문서(2)를 중심 인터페이스로 삼아 stable owner ID와 ref로 문서, code,
config, schema, test를 직접 탐색하고, 필요한 의미 연결만 선택적 아티팩트 그래프(14)로 해석하며
bounded worker 실행 결과를 worker assignment/report로 연결하는 독립 스킬들의 집합이다.

1. `keystone-init`: 새 프로젝트에 R000과 작업 복구 scaffold를 만들고 프로젝트 기준서 작성
   흐름을 시작한다.
2. `keystone-reader`: 세션 시작에 기준서(3), 작업서(4)를 읽고 docs-first context readiness와
   context brief를 준비하며 repository artifact scope는 필요할 때 lazy하게 요청한다.
3. `keystone-clarify`: 큰 검토 결과를 문서 수정 범위로 그룹화하고 실제 사용자 결정(6)을 한
   topic씩 정리해 질문별 log와 그룹별 Author handoff를 호출자에게 반환한다.
4. `keystone-author`: 기준서, 작업서, 진행 기록, 결정 기록, Change Set(17)을 작성·수정하고,
   Clarify 답변별 log append와 그룹 종료별 원천 문서 적용을 분리한다.
5. `keystone-linker`: Source-write-free internal role로 owner/ref external index readiness와 선택적
   Artifact Graph 해석, impact/stale/gap 및 validation을 수행하고 multi-surface change에서 exact
   graph mutation을 결정하되 repository source surface를 직접 수정하지 않는다.
6. `keystone-coordinator`: 사용자 허락이 있는 work scope에서 `direct_execution` 또는
   external-skill `orchestration`을 선택하고, bounded Keystone context와 worker report를
   Linker/Author document·metadata·graph·finalization closure supervision으로 회수한다.

7. `keystone-ideas`: 현재 작업 밖의 아이디어를 짧게 기록하고 공통 표로 검색·조회·수정·삭제한다.

- [`keystone-discuss`](standards/skills/discuss/key-standard-discuss.md)의 기준은 현재 대화에서 여러 관점을 검토하는 Talk와 사용자 허락으로 논의서(25)를 남기는 Discussion을 구분한다.
- [`keystone-mission`](standards/skills/mission/key-standard-mission.md)은 미션별 목표·검수 조건과 작업 참조를 보존하고 실행 담당이 이어받을 근거를 정리한다.
- [`keystone-orchestration`](standards/skills/orchestration/key-standard-orchestration.md)은 독립 세션의 실행 순서를 조율하고 목표별 근거를 대조한다.

설치된 skill package는 고유 runtime 계약을 자체 포함한다. 이 저장소의
`00_docs/standards/skills/**`는 개발·검수 명세이며 소비 프로젝트의 runtime 선행 문서가 아니다.

기존 `work-package-doc-architect`와 `subagent-work-coordinator` 스킬은 참고용 prototype이다.
이들은 최종 runtime dependency가 아니며 현재 Keystone 스킬 source의 이력 참고 자료다.

<!-- key: id=key.context-map.standards refs=key.topic.document-system key.doc.source key.topic.skill-contract key.standard.subagent -->
## 기준서

| 영역 | 경로 | 읽는 시점 |
|---|---|---|
| 색인 | `00_docs/standards/00_key-index.md` | 사용 가능한 기준서를 탐색할 때 먼저 읽는다 |
| 프로젝트 | `00_docs/standards/01_key-project-standard.md` | 프로젝트 공통 규칙, 원천 문서(2) 정책, 아티팩트 그래프(14), 스킬군 역할, coordinator 호환성을 확인할 때 읽는다 |
| Python 컨벤션 | `00_docs/convention.md` | Python runtime을 추가·수정하거나 점진적으로 리팩터링할 때 읽는다 |
| Bootstrap | `00_docs/standards/bootstrap/key-standard-bootstrap.md` | 초기화 상태, R000, runtime authority, Main/User Decision, handoff/resume를 확인할 때 읽는다 |
| Subagent | `00_docs/standards/subagents/key-standard-subagents.md` | helper/subagent의 bounded worker model, purpose preset, authority, injected skill contract, report status, 실행 환경 경계를 확인할 때 읽는다 |
| Artifact Graph | `00_docs/standards/artifacts/key-standard-artifact-graph.md` | owner/ref index, optional graph model, declared/effective metadata, validation scope, direct refresh/transaction과 impact 기준을 확인할 때 읽는다 |
| 스킬별 | `00_docs/standards/skills/00_key-index.md` | 개별 Keystone 스킬의 상세 기준서를 찾을 때 읽는다 |
| Init | `00_docs/standards/skills/init/key-standard-init.md` | `keystone-init` 개발 계약, scaffold write authority와 통합 시나리오를 확인할 때 읽는다 |
| Reader | `00_docs/standards/skills/reader/key-standard-reader.md` | session orientation, docs-first context readiness, lazy repository scope와 read-only boundary를 확인할 때 읽는다 |
| Author | `00_docs/standards/skills/author/key-standard-author.md` | `keystone-author`의 문서 작성, clarification log, 그룹별 application과 progress update boundary를 확인할 때 읽는다 |
| Clarify | `00_docs/standards/skills/clarify/key-standard-clarify.md` | `keystone-clarify`의 수정 그룹, one-question flow, Q&A log와 Author handoff를 확인할 때 읽는다 |
| Linker | `00_docs/standards/skills/linker/key-standard-linker.md` | permissionless owner/ref index readiness, optional graph interpretation, validation과 source surface handoff를 확인할 때 읽는다 |
| Ideas | `00_docs/standards/skills/ideas/key-standard-ideas.md` | 아이디어 노트의 저장·CRUD·검색·공통 출력 계약을 확인할 때 읽는다 |
| Coordinator | `00_docs/standards/skills/coordinator/key-standard-coordinator.md` | `keystone-coordinator`의 worker assignment/report, bounded worker routing, report, review, verification, acceptance flow를 확인할 때 읽는다 |

<!-- key: id=key.context-map.work-order refs=key.topic.document-system key.doc.source key.topic.work-sequence key.topic.work-round -->
## 작업서

| 작업 | 경로 | 상태 | 담당 영역 |
|---|---|---|---|
| Round 색인 | `00_docs/works/00_key-index.md` | current | 최신 round와 active work round 탐색 |
| R001 Bootstrap Keystone | `00_docs/works/r001-bootstrap-keystone/00_key-index.md` | superseded | S00-S07 accepted 이력과 S08-S09 대체 기록 |
| R002 Bootstrap and Runtime Independence | `00_docs/works/r002-bootstrap-runtime-independence/00_key-index.md` | accepted | Init, R000과 skill runtime independence |
| R003 Dependency and Work Gate | `00_docs/works/r003-dependency-work-gate/00_key-index.md` | accepted | `depends_on`, 단계별 work gate, runtime 계약과 통합 검증 완료 |
| R004 Acceptance Finalization | `00_docs/works/r004-acceptance-finalization/00_key-index.md` | accepted | acceptance finalization, runtime·validator·hook 통합 검증 |
| R005 Artifact Graph Synchronization | `00_docs/works/r005-artifact-graph-synchronization/00_key-index.md` | accepted | 기준서와 code/config/schema/API/test를 연결하는 graph synchronization 계약·runtime·검증 |
| R006 Reference Index and Context Readiness | `00_docs/works/r006-reference-index-context-readiness/00_key-index.md` | accepted | source-owned ID/ref 탐색, Reader context readiness와 선택적 graph/transaction 정합화 |
| R007 Contract Execution Reconciliation | `00_docs/works/r007-contract-execution-reconciliation/00_key-index.md` | accepted | 문서 계약 실행 정합화와 Python convention·점진적 리팩터링 완료 |
| R008 Skill Graph and Self-Host Runtime Closure | `00_docs/works/r008-skill-graph-traceability/00_key-index.md` | accepted | readiness부터 dependency·transaction·finalization까지 self-host workflow 정합화·검증 완료 |
| R009 Coordinator Keystone Closure | `00_docs/works/r009-coordinator-keystone-closure/00_key-index.md` | accepted | Coordinator context provisioning, closure gate와 local installation parity를 complete and accepted로 기록 |
| R010 Standards-to-Product Alignment | `00_docs/works/r010-production-control-plane-hardening/00_key-index.md` | accepted | accepted correctness 이력을 보존하면서 기준서↔산출물 trace, work recovery와 단순한 기본 신뢰 경계로 재정렬 완료 |
| R011 Parallel Work State and Hierarchical Rounds | `00_docs/works/r011-work-model-evolution/00_key-index.md` | accepted | 병렬 상태·Round hierarchy·triage와 projection/snapshot 경계를 구현·검증하고 닫음 |
| R012 Current Work State and Session Focus Simplification | `00_docs/works/r012-current-work-state-simplification/00_key-index.md` | accepted | active parent Round 중심 Work State, Round session focus와 실행자 Step 선택 계약을 구현·검증하고 닫음 |
| R013 Author Terminal Status Reconciliation | `00_docs/works/r013-author-terminal-status-reconciliation/00_key-index.md` | accepted | 상태 전이별 bounded projection 대조와 Clarify 그룹 종료별 문서 적용·Q&A log 경계를 구현·검증함 |
| R014 Reader Progressive Context Loading | `00_docs/works/r014-reader-progressive-context-loading/00_key-index.md` | accepted | progressive orientation, selected-Work bounded Linker와 contract parity 구현·검증 완료 |
| R015 Keystone Consumer Goal Effectiveness Review | `00_docs/works/r015-keystone-consumer-goal-effectiveness-review/00_key-index.md` | complete / pending | 수용된 개선 정책과 R015-A 관리 흐름 구현을 총괄 |
| R016 Worktree Locator and Targeted Work Discovery | `00_docs/works/r016-worktree-locator-navigation/00_key-index.md` | accepted | Worktree 선택 시 canonical Work Order에 exact path를 기록하고 locator 기반으로 대상 worktree만 탐색하는 계약을 구현·검증함 |
| R017 Standards-First Round Construction | `00_docs/works/r017-standards-first-round-construction/00_key-index.md` | accepted | Round 생성·실행 경계와 standards-first 제약, Excel column 방식 하위 Round·Step 작명을 구현·검증함 |
| R018 Keymeta-First Bounded Discovery | `00_docs/works/r018-keymeta-bounded-discovery/00_key-index.md` | accepted | 키메타 제한 탐색·파싱 최적화와 소비 규모 검증을 완료·수락함 |
| R019 Keystone Session Title Display | `00_docs/works/r019-keystone-session-title/00_key-index.md` | accepted | 프로젝트 로컬 Codex terminal title opt-in과 Round 기반 thread rename 제안을 구현·검증함 |
| R020 Keystone Session Title Automation | `00_docs/works/r020-keystone-session-title-automation/00_key-index.md` | accepted | Python helper로 current Round focus를 현재 Codex thread 이름에 자동 반영하도록 구현·검증함 |
| R021 Session Title Permission Hardening | `00_docs/works/r021-session-title-permission-hardening/00_key-index.md` | accepted | exact helper executable 권한 승인과 installer 검증으로 sandbox 자동 rename을 보강함 |
| R022 Session Title Assignment Gate | `00_docs/works/r022-session-title-assignment-gate/00_key-index.md` | accepted | 비종료 라운드를 안내하고 명시적 기존 라운드 수행에만 native title hint를 제공하도록 구현·검증함 |
| R023 Session Title Work Authoring Gate | `00_docs/works/r023-session-title-work-authoring-gate/00_key-index.md` | accepted | 작업서 생성·수정 착수를 예정 또는 기존 Round ref의 native title로 연결하도록 구현·검증함 |
| R024 상태 통합 관리 | `00_docs/works/r024-unified-state-management/00_key-index.md` | accepted | 2026-10-13 S05 단일 상태 파일 정정 수락·관리 종료; 설치와 corpus 개편은 후속 |
| R025 작업 계층 정의 | `00_docs/works/r025-work-hierarchy-definition/00_key-index.md` | accepted | 선택적 Work·Task와 사용자 Round 생성 권한의 정의·기준·사례 검증 완료; runtime 적용은 후속 |
| R026 아이디어 노트 | `00_docs/works/r026-idea-notes/00_key-index.md` | accepted | 아이디어 CRUD 및 R026-A 작업서 반영 직후 삭제 확인을 구현·검증함 |
| R027 질답 기록과 질문 변경 규칙 | `00_docs/works/r027-clarify-question-recording/00_key-index.md` | accepted | 2026-10-13 사용자 수락·클로즈; 질답 기록 계약 완료, 스킬 교체는 전체 작업 후 별도 진행 |
| R028 외부 AI 스킬 병용 사용성 강화 | `00_docs/works/r028-external-skill-interoperability/00_key-index.md` | accepted | A~D·부모 완료·수락; 병용·상태 복구 수정과 실제 행동 검증 완료 |
| R029 기준서·코드 저장소 분리 | `00_docs/works/r029-document-code-repository-separation/00_key-index.md` | accepted | A~F 수락. 실제 토큰 만료·재로그인 안내와 Windows 실기는 미검증으로 종료 |
| R030 코드 수정 전 작업서 필요 여부 판단 | [Round 색인](works/r030-code-edit-work-orders/00_key-index.md) | accepted | Init·Reader에 문서와 구현의 승인 범위를 구분해 반영하고 새 세션 7개에서 첫 질문과 편집 순서를 검증했다. |
| R031 Claude Code용 Keystone 8개 스킬 이식 및 검증 | [작업서](works/r031-skill-host-compatibility/compatibility/key-work-compatibility.md) | active | Claude Code 설치, 공통 절차 적용, 새 세션 재개와 병행 검증 |
| R032 Init 단독 호출 시 프로젝트 지침 갱신 | [Round 색인](works/r032-init-guidance-sync/00_key-index.md) | active | S04~S06에서 도구별 지침 파일의 쓰기 범위를 정하고 Init 갱신과 새 세션 로딩을 검증한다. |
| R033 Work·Step·Task 분할 기준과 번호 체계 | [작업서](works/r033-work-step-numbering/w01/key-work-numbering.md) | accepted | Work·Step 번호와 Reader 도식을 적용하고 독립 세션 세 개에서 확인했다. |
| R034 사회자가 진행하는 Round 간 논의 | [작업서](works/r034-discussion/w01/key-work-discussion.md) | complete / pending | 사용자 개입과 병렬 검증을 지원하는 Discuss |
| R035 Mission과 오케스트레이션 | [Round 색인](works/r035-mission-orchestration/00_key-index.md) | accepted | [A 소유권](works/r035-mission-orchestration/r035-A/00_key-index.md) · [B 미션](works/r035-mission-orchestration/r035-B/00_key-index.md) · [C 독립 세션 지휘](works/r035-mission-orchestration/r035-C/00_key-index.md) · [C/W02 지휘 권한과 자율성 개선](works/r035-mission-orchestration/r035-C/w02/key-work-authority.md) |
| R036 Discuss의 Talk 도입 및 실행 권한 개선 | [작업서](works/r036-discuss-talk/w01/key-work-talk.md) | complete / pending | 세션 안에서 진행하는 Talk와 사용자 허락으로 개설하는 Discussion의 경계를 정한다. |
| Document Tree Setup | `00_docs/works/r001-bootstrap-keystone/document-tree-setup/00_key-index.md` | accepted | `works/` tree 재정비 |
| Project Standard | `00_docs/works/r001-bootstrap-keystone/project-standard/00_key-index.md` | accepted | 전체 공통 기준서 |
| Reader Standard | `00_docs/works/r001-bootstrap-keystone/reader-standard/00_key-index.md` | accepted | `keystone-reader` 기준서 |
| Author Standard | `00_docs/works/r001-bootstrap-keystone/author-standard/00_key-index.md` | accepted | `keystone-author` 기준서와 작업서 생성 표준 |
| Clarify Standard | `00_docs/works/r001-bootstrap-keystone/clarify-standard/00_key-index.md` | accepted | `keystone-clarify` 기준서 |
| Coordinator Standard | `00_docs/works/r001-bootstrap-keystone/coordinator-standard/00_key-index.md` | accepted | `keystone-coordinator` 기준서 |
| Artifact Graph Standard | `00_docs/works/r001-bootstrap-keystone/artifact-graph-standard/00_key-index.md` | accepted | Artifact Graph 기준서 |
| Linker Standard | `00_docs/works/r001-bootstrap-keystone/linker-standard/00_key-index.md` | accepted | `keystone-linker` 기준서 |
| Skill Creation | `00_docs/works/r001-bootstrap-keystone/skill-creation/00_key-index.md` | superseded | 초기 skill source 이력, R002 S02로 대체 |
| Integration Verification | `00_docs/works/r001-bootstrap-keystone/integration-verification/00_key-index.md` | superseded | 미실행 R001 검증, R002 시나리오로 대체 |
| Bootstrap Runtime Standard | `00_docs/works/r002-bootstrap-runtime-independence/bootstrap-runtime-standard/00_key-index.md` | accepted | 기준서 개편과 문서 시나리오 검증 |
| Skill Runtime Implementation | `00_docs/works/r002-bootstrap-runtime-independence/skill-runtime-implementation/00_key-index.md` | accepted | 여섯 skill runtime contract 구현과 forward test |

<!-- key: id=key.context-map.document-tree-policy refs=key.topic.document-system key.doc.source key.topic.work-round -->
## 문서 트리 정책

Keystone 문서는 영어 경로와 설정된 document root(1)를 사용한다. 현재 사용자 지시나
프로젝트 로컬 Keystone 설정이 이를 덮어쓰지 않으면 기본 root는 `00_docs/`다.

```text
00_docs/
  key-context-map.md
  standards/
    00_key-index.md
    01_key-project-standard.md
    bootstrap/
      00_key-index.md
      key-standard-bootstrap.md
    subagents/
      00_key-index.md
      key-standard-subagents.md
    artifacts/
      00_key-index.md
      key-standard-artifact-graph.md
    skills/
      00_key-index.md
      init/
        00_key-index.md
        key-standard-init.md
      reader/
        00_key-index.md
        key-standard-reader.md
      author/
        00_key-index.md
        key-standard-author.md
      clarify/
        00_key-index.md
        key-standard-clarify.md
      linker/
        00_key-index.md
        key-standard-linker.md
      coordinator/
        00_key-index.md
        key-standard-coordinator.md
  works/
    00_key-index.md
    key-decisions.md
    r001-bootstrap-keystone/
      00_key-index.md
      document-tree-setup/
        00_key-index.md
        key-work-document-tree-setup.md
        key-progress.md
      project-standard/
        00_key-index.md
        key-work-project-standard.md
        key-progress.md
      artifact-graph-standard/
        00_key-index.md
        key-work-artifact-graph-standard.md
        key-progress.md
      linker-standard/
        00_key-index.md
        key-work-linker-standard.md
        key-progress.md
    r002-bootstrap-runtime-independence/
      00_key-index.md
      bootstrap-runtime-standard/
        00_key-index.md
        key-work-bootstrap-runtime-standard.md
        key-progress.md
      skill-runtime-implementation/
        00_key-index.md
        key-work-skill-runtime-implementation.md
        key-progress.md
    ...
```

기준서는 전체 공통 기준서에서 시작해 필요한 경우 스킬별 child 기준서로 내려간다. 작업서는
기준서 구조에 종속되지 않고 work round 안의 reviewable goal 단위로 만든다. Root works
index는 active round를 관리하고, round 내부 실행 순서는 해당 round의 `00_key-index.md`가
관리한다. 최종 작업서는 `key-work-{slug}.md` 형식을 사용한다.

<!-- key: id=key.context-map.section refs=key.topic.work-sequence key.topic.document-system key.topic.work-round -->
## 현재 작업 단계

현재 active parent Round/Work/Step은 canonical Work State Runtime의 `active_rounds`와
`active_steps`에서 복구한다. Accepted Round history는 각 Round source에서 확인하며
`latest_accepted_round`은 current pointer 권위를 갖지 않는다. 이 section의 나머지 설명은 accepted
history와 작업 목적을 위한 사람이 작성한 기록이다.
R015는 수용된 소비 프로젝트 검토 정책과 하위 구현을 총괄하며 현재 complete/pending으로 최종 수용을 기다리는 부모 Round다.
기존 검토 결과는 complete/accepted로 보존하고 R015-A 구현·검증을 complete/pending으로 정리했다.
R015-A/S01~S05를 완료했으며 Active Step은 없다. 설치·Uptendo 이전은 수행하지 않았다.
R017 Standards-First Round Construction은 사용자와의 계획·검토 뒤 Round를 생성할 때 기본적으로
작업 문서까지만 만들되 같은 요청의 명시적 즉시 진행도 허용하고, production 구현 전 기준서
정합화와 Round 종료 전 검증만 고정하도록 Project·Author 기준과 Author skill contract를
정렬했다. S01~S03 accepted 이력을 보존하면서 S04~S05에서 `-` 하위 세션 경계, 대문자 Excel
column suffix, legacy 소문자 읽기 호환을 기준서·runtime·test에 보정하고 `complete / accepted`로
닫았다. R015 상태와 우선순위는 변경하지 않았다.
R016 Worktree Locator and Targeted Work Discovery는 Coordinator가 선택한 linked worktree를
canonical Work Order의 `key.worktree.path`로 기록하고 Reader·실행자가 그 경로만 직접 탐색하는
계약을 standards, skill runtime, metadata parser와 regression에 구현·검증하고 `complete + accepted`로
닫혔다. R015의 상태와 우선순위는 변경하지 않았다.
R014 Reader Progressive Context Loading은 초기 Reader가 Context Map과 최상위 프로젝트 기준서를
중심으로 project brief를 준비하고, 선택된 작업에 따라 상세 기준서와 Linker를 점진적으로 읽도록
경량화했다. S01~S03, focused/shared regression과 graph 검증을 통과해 `complete + accepted`로 닫혔다.
R013 Author Terminal Status Reconciliation은 상태 전이 때만 owning Round subtree, root works
index와 Context Map의 exact Round/Step ref를 bounded하게 확인하는 Author 종료 계약과 Clarify의
관련성 기반 그룹·Q&A log·그룹 종료별 Author 적용 계약을 구현하고 complete + accepted로 닫았다.
R013/S03은 R012/S02-S04 navigation 상태를 authoritative source와 일치시켰으며 active Step은 없다.
R012 Current Work State and Session Focus Simplification은 2026-08-12 사용자 결정으로 시작해
S01-S04를 모두 complete + accepted로 닫았다. R012/S01은 active parent Round authority, Round별 진행 중 Step 안내와 session focus,
lowest executable Step 선택을 Project·Reader·Coordinator 기준에 반영하고 complete + accepted로
닫혔다. R012/S02는 Work State schema v5에서 acceptance event를 optional historical
compatibility로 격리하고 latest-accepted ordering을 current state와 pointer freshness에서 제거해
complete + accepted로 닫혔다. R012/S03은 Reader에 parent Round별 active Step 안내, 정확한
session-only Round 질문과 worker lowest-executable Step 선택을 구현하고 complete + accepted로
닫혔다. R012/S04는 event 없는 Uptendo형 병렬 Round 회귀와 package·repository·installer
production release gate를 통과하고 complete + accepted로 닫혔다. R012 자체의 active Step은 없다.
R010/S01은 complete and accepted이며 schema-v5 Author finalization을 별도 parent commit에
고정했다. R010/S02도 complete snapshot과 phase-separated actor attribution을 actual-state
authority chain으로 검증해 complete and accepted로 닫고 closure commit
`a201f410e03a4ffd80f6f7deb4573364067f1ace`에 고정했다. R010/S03과 S04는 별도 source generation에서
`in_progress`/Active로 활성화됐다. S03은 candidate
`ba47bc7833bfaa7988fd42e231a042bdd50528e0`와 current-HEAD verification을 근거로
`R010/S03/main-acceptance`에서 complete and accepted됐고 graph sync와 finalization을 완료했다.
S04는 canonical Work State Runtime, R009 migration genesis, four-consumer parity와 schema-v6
finalization을 `R010/S04/main-acceptance`로 complete and accepted했다. S05는 S02-S04 start gate를
충족해 `in_progress`/Active로 활성화된 뒤, `DEC-WORKS-029`에 따라 Actual Agent Behavior
Evaluation에서 Product Direction Realignment로 개편됐다. S05는 S01-S04/main과 frozen S05 branch를
`retain | simplify | optional_extension | retire`로 분류하고 S06-A~E exact Change Set을 작성했으며
code를 수정하지 않았다. Main은 2026-08-10 결과를 수락했고 Author finalization을
완료했다. S06은 accepted S05 Change Set을 standards-first로 구현하고 retained graph/work-state와
no-secret current path를 검증해 2026-08-11 `R010/S06/main-acceptance`로 complete + accepted됐다.
S07은 실제 기준서→영향→구현·검증→복구·수락 제품 흐름, terminal Work State와 fresh Reader
recovery를 검증해 2026-08-11 `R010/S07/main-acceptance`로 complete + accepted/finalized됐고
R010을 닫았다. R011 Parallel Work State and Hierarchical Rounds는 2026-08-11 사용자 진행 지시로
active가 됐고 S01-S04를 각각 Main acceptance로 complete + accepted했다. R011은 병렬 활성 상태
모델, `R010-a` 같은 하위 Round 문법과
프로젝트 중간 발견사항을 프로젝트 문서 수정과 Keystone 스킬 계약 수정으로 분류하는 절차를
다룬다. 같은 live/effective 의미의 반복은 source-derived projection으로 정규화하고 immutable
event/audit/history는 provenance-bound snapshot으로 보존하는 공통 경계도 독립 Work로 다뤘다.
R011 terminal acceptance event는 R010 event를 잇는 historical compatibility head로 보존한다.
R012 acceptance는 Round source에서 복구하며 새 event를 만들지 않았다. R009/S01은
사용자 independent-first direction으로 R008과 독립적으로 먼저 수락됐고, 이후 R008/S01-S07도
complete and accepted로 닫혔다. R001 S00-S07은 accepted 이력으로 보존되고, 미수락
S08 Skill Creation과 S09 Integration Verification은 superseded다. R002의
S01 기준서 개편과 S02 skill source 구현·검증은 모두 수락됐다. R003은 dependency 의미와
단계별 gate 기준과 repo-local runtime 구현·통합 검증을 R003에서 수락했다.
R004 Acceptance Finalization은 accepted round로, Main acceptance 후 영향 문서 자동 정합화,
scoped hard gate, package-owned validator와 hook 안전망을 구현·검증했다.
R005는 기준서가 존재하는 프로젝트에서 capability-first graph, canonical mutation, surface
attestation, source owner 적용과 finalization evidence를 연결하고 runtime·설치 layout·합성 규모
검증까지 accepted했다.
R006은 source-owned stable ID와 ref를 기본 탐색 계약으로 복구하고 Reader의 docs-first context
readiness, Linker의 외부 파생 index, 선택적 typed graph와 multi-surface transaction을 정합화하고
통합 검증까지 accepted했다.
R007은 재검토에서 확인된 상태·dependency·metadata·relation·validation·index 실행 불일치를
정합화하고, Python convention과 1~16차 점진적 모듈 리팩터링 및 최종 검증을 accepted했다.
R008은 compact metadata와 owner/ref readiness부터 Markdown hierarchy, dependency execution,
companion/repository validation, transaction/finalization, graph lifecycle과 wire compatibility를
순서대로 정합화하고, 마지막에 핵심 skill runtime traceability와 self-host E2E로 전체 경로를
검증한다.

Current `active_steps`는 Work State Runtime 결과를 사용한다. 아래 표는 작업 이력과 navigation
요약이며 active pointer source가 아니다.

| Step | 제목 | 목적 |
|---|---|---|
| R008/S01 | Metadata Parser and Readiness Repair | complete — compact metadata, owner/ref readiness와 cache completeness를 정합화했다 |
| R008/S02 | Markdown Hierarchy and Governance | complete — 실제 heading hierarchy와 governance relation 의미를 정합화했다 |
| R008/S03 | Dependency Execution Graph | complete — Work/Step registry, legacy gate, expanded-event SCC와 readiness gate를 구현했다 |
| R008/S04 | Companion and Repository Validation | complete — binary companion과 full/subset repository coverage를 fail-closed로 검증한다 |
| R008/S05 | Transaction and Finalization Hardening | complete — executable patch replay, typed retry와 schema-v4 multi-Step/global closure를 구현했다 |
| R008/S06 | Graph Lifecycle and Wire Compatibility | complete — lifecycle/evidence impact, retired relation validation과 graph wire v2 compatibility를 정합화했다 |
| R008/S07 | Skill Runtime Traceability and Self-Host E2E | complete — 최소 runtime·test relation과 actual-corpus self-host workflow를 검증했다 |
| R010/S01 | Production Control Plane Hardening | complete, accepted — zero-base review의 P0/P1 actual-state correctness와 production gate 기반을 구현·검증하고 finalization했다 |
| R010/S02 | Authority Chain and Snapshot Closure | complete, accepted — complete snapshot과 phase-separated actor attribution을 actual-state evidence로 검증하고 finalization했다 |
| R010/S03 | Graph, Transaction and Source Correctness | complete, accepted — package-owned classification, optional patch, SourceUnit, lifecycle와 canonical mutation을 정합화하고 finalization했다 |
| R010/S04 | Deterministic Work State Runtime | complete, accepted — repository-derived state와 Reader·Coordinator·Author·release parity를 schema-v6 finalization으로 닫았다 |
| R010/S05 | Product Direction Realignment | complete, accepted, finalized — main/frozen source와 consumer disposition 및 S06-A~E Change Set을 수락·최종화했다 |
| R010/S06 | Standards-to-Product Core Simplification | complete, accepted — graph/work-state 핵심을 보존하고 HMAC·external key·agent gate를 기본 경로에서 분리했다 |
| R010/S07 | Product Workflow Verification and Closure | complete, accepted, finalized — 기준서→영향→구현·검증→Progress→복구·수락 흐름과 terminal recovery로 R010을 닫았다 |
| R011/S01 | Parallel Active State | complete, accepted — Lean Core 경계에서 복수 활성 Work/Round와 unresolved active Step을 손실 없이 복구했다 |
| R011/S02 | Hierarchical Rounds | complete, accepted — `R010-a` 형식 child Round와 parent umbrella 상태·수락 권위를 구현·검증했다 |
| R011/S03 | Project Signal and Contract Triage | complete, accepted — four-way triage, 4개 lean contract와 외부 project-repair handoff를 수용했다 |
| R011/S04 | Derived Projections and Document Normalization | complete, accepted, finalized — live projection을 source owner에서 파생하고 immutable audit snapshot은 기존 binding으로 보존했다 |
| R012/S01 | Current State Authority and Decision Alignment | complete, accepted — active parent Round 집합, Round session focus와 실행자 Step 선택을 current 기준에 반영했다 |
| R012/S02 | Work State Runtime Simplification | complete, accepted — event 없는 저장소를 정상 처리하고 latest-accepted ordering을 current 상태 권위에서 제거했다 |
| R012/S03 | Round Session Focus and Step Selection | complete, accepted — Round 후보·진행 중 Step 안내, session-only 질문과 실행자 기본 Step 선택을 구현했다 |
| R012/S04 | Integration Verification and Rollout Readiness | complete, accepted — no-event·multi-Round·legacy compatibility와 생성 사본·설치 경로를 검증했다 |

<!-- key: id=key.context-map.planned-keystone-skills refs=key.topic.skill-contract key.topic.bootstrap -->
## Keystone 스킬 구현 상태

| 스킬 | 상태 | 목적 |
|---|---|---|
| `keystone-init` | repo source implemented | R000과 최소 scaffold를 만들고 원래 요청 resume를 준비한다 |
| `keystone-reader` | repo source implemented | Keystone 문서를 탐색하고 pre-init에서는 read-only partial 결과를 만든다 |
| `keystone-author` | repo source implemented | 기준서와 작업서를 생성하고 Init handoff 뒤 원래 작업을 resume한다 |
| `keystone-clarify` | repo source implemented | 실제 User Decision을 한 topic씩 수집해 호출자에게 반환한다 |
| `keystone-linker` | repo source implemented | Artifact Graph를 해석하고 canonical mutation을 결정하되 source surface는 read-only로 다룬다 |
| `keystone-coordinator` | repo source implemented | 사용자 허락 범위에서 direct execution 또는 external-skill orchestration, Linker/Author closure supervision을 조율한다 |

<!-- key: id=key.context-map.prototype-skill-reference refs=key.topic.bootstrap key.topic.skill-contract -->
## Prototype 스킬 참고

| 스킬 | 이 프로젝트에서의 목적 |
|---|---|
| `work-package-doc-architect` | authoring 계약의 역사적 참고용 prototype |
| `subagent-work-coordinator` | coordination 계약의 역사적 참고용 prototype |
