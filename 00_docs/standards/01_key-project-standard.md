---
doc_type: standard
created_at: "2026-05-31"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-30", accepted_by: main}
key:
  id: key.standard.project
  refs:
    - key.doc.source
    - key.topic.document-system
    - key.topic.artifact-graph
    - key.topic.skill-contract
    - key.topic.key-prefix
    - key.topic.bootstrap
    - key.topic.initialization
    - key.topic.runtime-independence
    - key.topic.temporal-metadata
---

# Keystone 프로젝트 기준서

<!-- key: id=key.standard.project.purpose refs=key.doc.source key.topic.skill-contract key.topic.bootstrap -->
## 목적

이 기준서는 Keystone을 문서 기반 project control plane으로 정의하기 위한 프로젝트 공통
규칙을 정의한다. Keystone의 목표는 Main 또는 필요한 User Decision으로 수락한 의도와
결정(6), 원천 문서(2),
capability(16), code, config, schema, API, test artifact, bounded worker 실행 결과를 하나의
추적 가능한 작업 흐름으로 연결하는 것이다.

Keystone에서 문서는 단순 산출물이 아니라 사람, AI, 프로젝트가 공유하는 좌표계다.
기준서(3)와 작업서(4)는 의도와 규칙을 보존하고, 아티팩트 그래프(14)는 문서와 실제
code/config/schema/API/test 사이의 연결과 영향 후보를 드러내며, worker assignment는 bounded
worker가 같은 의도와 경계 안에서 작업하도록 context를 제공한다.

1. `keystone-reader`: 기준서(3), 작업서(4), artifact graph 필요 단서를 읽고 필요한 context
   brief를 만든다.
2. `keystone-clarify`: 사람의 high-impact 의도와 결정(6)을 topic 단위로 정리한다.
3. `keystone-author`: 수락된 결정(6)과 범위 안에서 원천 문서(2)와 Change Set(17)을 작성하거나
   수정한다.
4. `keystone-linker`: Source surface를 read-only로 조사해 Artifact Graph를 해석하고 문서,
   capability(16), code, config, schema, API, test artifact의 canonical graph mutation과
   impact/stale/gap 후보를 결정한다.
5. `keystone-coordinator`: Keystone context를 bounded worker assignment로 만들고 worker
   report를 Keystone workflow로 회수한다.
6. `keystone-init`: 새 프로젝트에 R000과 최소 문서 기반을 만들고 프로젝트 기준서 작성
   흐름을 시작한다.
7. `keystone-ideas`: 현재 작업 밖의 아이디어를 가벼운 메모로 기록·조회·수정·삭제한다.
8. `keystone-connect`: 외부 기준서 저장소를 생성·연결하고 변경 확인·동기화·원격 반영을 담당한다.
9. [`keystone-discuss`](skills/discuss/key-standard-discuss.md)는 현재 대화에서 여러 관점을 살피는 Talk와
   사용자가 개설을 허락한 Discussion을 주관한다. Discussion마다 사회자가 논의서(25) 한 부를 관리한다.
10. [`keystone-mission`](skills/mission/key-standard-mission.md)은 개발자의 목표와 검수 조건, 작업 참조, 근거와 인계 이력을 관리한다.
11. [`keystone-orchestration`](skills/orchestration/key-standard-orchestration.md)은 개발자가 맡긴 미션의 목표에 따라 독립 세션에 작업을 위임하고 결과를 통합 검수한다.

이 구현 저장소의 현재 기준서(3)와 작업서(4)는 최종 Keystone 스킬이 이미 존재한다고
가정했을 때 만들어졌을 문서 구조와 계약을 사람이 먼저 작성한 부트스트랩 기준 corpus(10)다.
개발 흐름은 이 corpus를 바탕으로 스킬을 구현한 뒤, 구현된 스킬이 같은 구조와 의미의 문서를
재생산하거나 유지할 수 있는지 검증하는 방향을 따른다.

<!-- key: id=key.standard.project.scope refs=key.doc.source key.topic.document-system key.topic.skill-contract -->
## 적용 범위

- 설정된 document root(1) 아래의 기준서(3), 작업서(4), 진행 기록(5), 결정(6) 기록
- 여러 Round의 논의를 복구하고 후속 작업의 근거를 찾는 논의서(25)
- 키메타(9)와 코드 앵커(18)로 연결되는 capability, code, config, schema, API, test artifact
- Keystone worker assignment와 worker report contract
- 향후 Keystone skill source file
- Keystone project setting과 target project local setting
- 문서 읽기, 문서 작성, clarification, coordination workflow
- 초기화 상태 탐지, R000 Project Foundation과 Init handoff/resume
- 향후 Keystone coordination 스킬과 호환되어야 하는 작업서 step

<!-- key: id=key.standard.project.out-of-scope refs=key.topic.skill-contract key.topic.external-assist -->
## 적용하지 않는 범위

- 관련 없는 로컬 IDE 파일
- 사용자가 명시적으로 요청하지 않은 package publishing, marketplace registration, global install
- 명시적으로 요청되지 않은 persistent worker handoff 문서
- 사용자 명시 호출이나 수락된 Keystone 문서의 허용 없이 외부 보조 스킬(12)을 자동으로 사용하는
  동작

<!-- key: id=key.standard.project.terms refs=key.doc.source key.topic.document-system key.topic.skill-contract key.topic.key-prefix key.topic.bootstrap key.topic.external-assist -->
## 표준 용어

표준 용어는 Keystone 문서 전체에서 같은 개념을 같은 이름으로 쓰기 위한 기준이다.

첨자 규칙은 다음과 같다.

1. `(1)`, `(2)` 같은 첨자가 붙은 용어는 이 section에 정의된 표준 용어로 판단한다.
2. 표준 용어 정의는 `(n) 선호 언어명(영문명): 짧은 설명` 형식을 따른다.
3. 본문에서는 `설정된 document root(1)`처럼 선호 언어명 바로 뒤에 첨자를 붙인다.
4. 새 표준 용어가 필요하면 기존 첨자와 충돌하지 않는 새 번호를 추가한다.

(1) 설정된 document root(configured document root): Keystone 원천 문서 root directory

- 의미: `STD-KEYSTONE-010`의 document root resolution 결과로 정해진 Keystone 원천 문서
  root directory
- 기본값: 별도 설정이 없을 때 `00_docs/`
- 사용 규칙: 기본값이나 예시 path를 보여줄 때만 `00_docs/`를 직접 언급한다.

(2) 원천 문서(source document): 사람이 읽을 수 있고 권위를 가지는 Keystone 문서

- 의미: 기준서, 작업서, 진행 기록, 결정 기록, 필요한 범위 문서처럼 사람이 유지하는 문서
- 사용 규칙: agent-facing runtime pack, handoff, reviewer brief와 구분한다.

(3) 기준서(standard): 재사용 가능한 정책, 표준, 도메인 규칙 문서

- 의미: 장기 정책과 반복 가능한 guidance를 담는 원천 문서
- 사용 규칙: 반복되는 작업서마다 같은 정책을 복사하지 않고 기준서를 참조한다.

(4) 작업서(work order): 현재 AI 작업의 목표, 범위, 순서, 검증 경로 문서

- 의미: AI 작업의 구체적 goal, execution unit, completion criteria, stop condition,
  verification path를 담는 원천 문서
- 사용 규칙: Round와 필수 Step의 실행 계약을 보존하며 필요한 경우 선택적 Work를 구분한다.
  Work라는 논리 단위와 작업서라는 문서 종류는 다르다. Work 없이도 작업서는 존재한다.

(5) 진행 기록(progress record): 활성 step들과 workflow 상태를 복구하는 문서

- 의미: `active_steps`, step status, main acceptance, `early_work`, 최근 report와 보류 결정을 담는 원천 문서
- 사용 규칙: worker `DONE`만으로 accepted 또는 complete로 표시하지 않는다.

(6) 결정(decision): 수락된 정책 또는 설계 선택

- 의미: 이후 문서와 구현에 영향을 주는 수락된 선택
- 사용 규칙: 여러 문서에 영향을 주면 관련 원천 문서와 함께 일관되게 기록한다.

(7) 범위 문서(scope document): 필요할 때만 추가하는 상세 범위 문서

- 의미: 작업서의 Scope만으로 부족한 복잡하거나 change-prone한 범위를 기록하는 원천 문서
- 사용 규칙: 기본 생성하지 않는다.

(8) 파생 에이전트 문서(derived agent document): 원천 문서에서 파생되는 agent-facing 문서

- 의미: agent pack, step context, worker handoff, reviewer brief 같은 runtime 보조 문서
- 사용 규칙: 원천 문서가 아니며 원천 문서와 충돌하면 원천 문서가 우선한다.

(9) 키스톤 메타데이터(Keystone metadata, 키메타): 원천 문서(2)와 section을 식별하고
연결하기 위한 구조화 메타데이터

- 의미: 문서 frontmatter의 `key.id`, `key.refs` 또는 Markdown comment의 `key: id=... refs=...`
  형태로 문서와 section의 canonical identifier와 관련 문서 후보를 선언한다.
- 권위 규칙: `STD-KEYSTONE-015`
- 사용 규칙: 키메타는 문서 탐색과 영향 분석의 evidence지만 자동 수정 또는 자동 수락 근거가
  아니다.

(10) 부트스트랩 기준 corpus(bootstrap reference corpus): 최종 Keystone 스킬이 재생산해야 할
문서 모델을 사람이 먼저 작성한 원천 문서(2) 집합

- 의미: 이 구현 저장소에서 현재 기준서(3), 작업서(4), 진행 기록(5), 결정(6) 기록은 Keystone
  스킬이 이미 동작했다면 만들어졌을 구조와 의미를 수작업으로 먼저 표현한 reference corpus다.
- 사용 규칙: 원천 문서(2)의 일부이며 파생 에이전트 문서(8)가 아니다. 구현된 스킬이 이
  corpus와 같은 문서 모델을 재생산하거나 유지할 수 있는지 검증하는 기준으로 사용한다.

(11) key prefix(key prefix): Keystone-managed 원천 문서(2)를 파일명으로 식별하기 위한
소문자 prefix

- 의미: 파일명이 `key-`로 시작하거나 정렬용 숫자 뒤에 `_key-`를 가진 Markdown 문서는
  Keystone 스킬로 읽기, 작성, 수정, 실행 routing을 해야 하는 Keystone-managed 원천 문서(2)다.
- 사용 규칙: `key`는 소문자로 쓰고, 그 뒤 이름은 소문자 kebab-case를 사용한다. 문서 순서를
  정해야 할 때만 앞에 두 자리 숫자와 `_`를 붙인다. 같은 위치에서 `00_`을 이미 사용했다면
  다음 순서 문서는 `01_`, 그 다음은 `02_`를 사용한다.
- 예: `00_key-index.md`, `01_key-project-standard.md`, `key-work-project-standard.md`,
  `key-progress.md`

(12) 외부 보조 스킬(external assist skill): Keystone 외부에서 내용 구상, 검토, 비교,
조사, 품질 보조를 제공하는 skill, workflow, tool

- 의미: 문서에 담을 후보 내용이나 판단 재료를 만들 수 있지만 Keystone 문서 형식, 기록 위치,
  상태 의미, metadata 규칙을 대신 정하지 않는다. Code/config/schema/test 수정 절차를 돕는 코딩
  workflow도 외부 보조 스킬에 포함된다.
- 사용 규칙: 사용자가 명시적으로 호출했거나 수락된 Keystone 기준서(3) 또는 작업서(4)가
  허용한 경우에만 보조 input 또는 injected skill로 사용한다.
- Coordinator 사용 규칙: 작은 명확한 code/config/schema/API/test 수정은 Main direct로 처리할
  수 있다. 사용자가 위임을 허락해 Coordinator를 사용할 때 명시된 외부 코딩 스킬은
  Coordinator를 대체하지 않고 worker assignment(19)의 injected skill contract로 주입한다.

(13) 작업 round(work round): 특정 시점의 기준서와 목표를 바탕으로 진행하는 작업 차수

- 의미: 기준서 개정, 기능 추가, 기능 변경, 검증처럼 사용자가 인지하고 구획하는 작업 묶음이다.
  부모·하위 Round 모두 사용자가 생성을 결정한다. AI는 필요하면 이유·범위를 제시해 권유하고
  사용자 결정을 기다린다. 작업 크기나 분할 필요만으로 자동 생성하지 않는다.
- 사용 규칙: folder는 `r{number}-{slug}` 형식을 사용한다. `r`은 round를 뜻한다. 각 round
  안에서는 작업 step을 `S01`부터 다시 번호 매긴다. `R000`은 최초 기준서가 아직 없는
  Project Foundation round를 나타내기 위해 예약한다.

(14) 아티팩트 그래프(artifact graph): 사람의 의도, 원천 문서(2), capability, code, config,
schema, API, test, verification evidence를 키메타(9), 코드 앵커(18), repository evidence로 연결한 typed
graph

- 의미: 문서와 프로젝트 구현을 하이퍼링크처럼 탐색하고 영향 분석을 수행하기 위한 관계 구조다.
- 사용 규칙: graph는 변경 후보를 찾는 데 사용하며, 변경 여부와 acceptance는 main 또는
  사용자가 판단한다.

(15) artifact node(artifact node): 아티팩트 그래프(14)에서 `key.id`를 가진 식별 가능한 대상

- 의미: 기준서 section, 결정, 작업 step, capability, API contract, code symbol, test artifact,
  config/schema 같은 추적 가능한 단위다.
- 사용 규칙: artifact node의 ID는 path나 line number가 아니라 의미와 책임을 기준으로 정한다.

(16) capability(capability): 사람이 이해하는 기능적 능력 또는 재사용 가능한 도메인 능력

- 의미: code symbol보다 안정적인 graph 중심 node다. 기준서는 capability를 govern하고, code는
  capability를 provide하거나 use하며, test는 capability를 verify한다.
- 사용 규칙: 새 기능을 만들기 전에는 관련 capability를 먼저 탐색한다.

(17) Change Set(Change Set): 하나의 사람 의도 또는 결정(6)을 문서, code/config/schema/API/test
변경 후보와 검증으로 묶는 변경 단위

- 의미: changed nodes, impact seeds, required/optional candidates, excluded scope,
  verification, acceptance 상태를 함께 담는 구조다.
- 사용 규칙: 큰 변경이나 문서-code/config/schema/API/test 동시 영향이 있는 변경은 Change Set으로
  조율한다.

(18) 코드 앵커(code anchor): code, test, config artifact 안에서 아티팩트 그래프(14)를 구성하기
위해 남기는 Keystone annotation

- 의미: code/config/schema/API/test artifact의 stable ID, kind, provides, uses, implements,
  governed_by, verifies 같은 typed relation을 선언하는 주석이다.
- 사용 규칙: 모든 코드에 붙이지 않고 public API, reusable core method, domain rule,
  shared service, 중요한 test, schema/config/auth/security boundary 같은 semantic anchor에만
  붙인다.
- 구분: 키메타(9)는 원천 문서(2)와 section을 위한 metadata이고, 코드 앵커는 code/config/schema/API/test
  artifact를 아티팩트 그래프(14)에 연결하기 위한 annotation이다.

(19) Worker assignment(worker assignment): Keystone context를 bounded worker가 수행할 수
있는 작업 입력으로 압축한 runtime output

- 의미: intent summary, source documents, decisions, artifact context, allowed edit scope,
  forbidden changes, verification, document sync requirement를 담는 실행 입력이다.
- 사용 규칙: 원천 문서(2)가 아니며, Keystone 기준서와 작업서에서 복구한 context를 외부
  worker에게 전달하기 위한 파생 runtime output이다.

(20) Worker report(worker report): bounded worker가 수행 결과를 Keystone workflow로 되돌리는
runtime output

- 의미: changed files, changed artifact IDs, tests run, verification result, scope check,
  document sync need, metadata sync need, residual risk를 담는 실행 결과 보고다.
- 사용 규칙: progress status나 Main acceptance를 대체하지 않는다.

(21) 명확화 로그(clarification log): 하나의 검토 주제의 질문 계획과 실제 질문·답변을
작업서가 있는 위치에 보존하는 기억 복구용 attachment

- 의미: AI가 대화 맥락을 잃어도 대주제, 수정 범위별 그룹과 실제 질문·답변을 다시 찾기 위한
  추적 가능한 Markdown log
- 사용 규칙: 원천 문서(2), 결정(6), 진행 기록(5), 평가 자료 또는 completion evidence가 아니다.
  내용이 원천 문서와 충돌하면 원천 문서가 우선한다.

(22) 과제(Work): Round 범위 안에서 선택적으로 구분하는 독립 과제

- 의미: 하나의 목표·범위·완료 조건으로 구분할 실익이 있는 Step 묶음이다.
- 사용 규칙: 사용자가 지정하거나 AI가 맡겨진 범위 안에서 생성 후 안내할 수 있다.
  별도 파일·별도 Round·별도 실행 승인을 뜻하지 않는다.

(23) 단계(Step): Goal·Scope·완료 조건·검증을 갖춘 필수 실행 단위

- 의미: Round에 직접 속하거나 선택적 Work에 속해 목표 달성의 단계를 표현한다.
- 사용 규칙: 사용자가 지정할 수 있으며 필수 계약은 STD-KEYSTONE-022를 따른다.

(24) 실행 항목(Task): AI가 Step 수행에 필요할 때 구성하는 선택적 세부 항목

- 의미: Step 목표 안에서 변경·분해·생략할 수 있는 실행 계획이다.
- 사용 규칙: 재개에 필요한 내용만 Step 기록에 남긴다. 독립 상태·수락·필수 식별자·전수
  기록을 요구하지 않으며 Task 완료 표시가 Step 검증·수락을 대신하지 않는다.

(25) 논의서(discussion): 사회자가 한 Discussion의 목적, 근거, 판단 변화와 미결 사항을 종합하는 원천 문서

- 의미: 패널들이 매 차례 함께 읽으며 종료 시 같은 문서가 사용자의 최종 보고서가 된다. Talk에는 논의서가 없다.
- 사용 규칙: `discussions/00_key-index.md`에서 각 `d{number}-{slug}/key-discussion.md`로 연결한다.
  질답·실험은 관련 절에서 참조한다. [Discuss 기준](skills/discuss/key-standard-discuss.md)에 따라
  사회자가 Author의 문서 규칙을 적용해 단독으로 작성한다.

(26) 미션(Mission): 개발자가 달성하고 검수할 목표를 독립적으로 보존하는 원천 문서

- 의미: 목표·범위·완료 조건과 인계를 기록한다. 연결할 Round가 없어도 만들 수 있다.
- 사용 규칙: `missions/00_key-index.md`에서 `m001-{slug}/key-mission.md`로 연결한다.
  [미션 기준](skills/mission/key-standard-mission.md)에 따라 목표 확인, 실행 위임과 최종 수락을 구분한다.

<!-- key: id=key.standard.project.core-rules refs=key.doc.source key.topic.document-system key.topic.skill-contract key.topic.key-prefix key.topic.bootstrap -->
## 핵심 규칙

<!-- key: id=key.standard.project.std-keystone-001 refs=key.doc.source -->
### STD-KEYSTONE-001: 사람이 읽을 수 있는 원천 문서(2)가 권위다

원천 문서(2)는 사람이 읽을 수 있어야 하며 intended behavior, policy, accepted decision의
normative truth다. 다음 문서를 포함한다.

1. 기준서(3)
2. 작업서(4)
3. 진행 기록(5)
4. 결정(6) 기록
5. 필요한 경우 범위 문서(7)
6. 논의서(25). 해당 논의의 경과와 사회자 판단의 출처다. 논의 종료나 문서 수락만으로
   정책을 채택하거나 Round 생성을 승인하지 않는다.
7. 미션(26). 개발자가 확인한 목표와 검수 범위의 출처다. 미션 생성·확인·참조로 Round의
   생성, 실행, 종료 권한이 생기지 않는다. 미션의 최종 수락은 개발자가 한다.

파생 에이전트 문서(8)는 원천 문서에서 파생되는 runtime 보조 자료다. 원천 문서와 충돌하면
원천 문서가 우선한다.

문서, code/config/schema/API/test의 권위는 다음처럼 구분한다.

1. 수락된 기준서(3)와 결정(6)은 intended behavior와 policy의 규범적 권위다.
2. Code, config, schema, API contract는 현재 실행 상태 또는 operative contract evidence다.
3. Test와 verification result는 behavior 검증 evidence다.
4. 키메타(9)와 코드 앵커(18)는 navigation and relation evidence이며 문서,
   code/config/schema/API/test의 의미를 대체하지 않는다.
5. 원천 문서(2), code/config/schema/API/test가 충돌하면 어느 한쪽을 조용히 덮어쓰지 않는다.
6. 충돌의 원인과 영향 범위를 분석한 뒤 Main 또는 사용자가 변경 방향을 결정한다.

<!-- key: id=key.standard.project.std-keystone-002 refs=key.topic.bootstrap key.doc.source key.topic.skill-contract -->
### STD-KEYSTONE-002: Keystone은 부트스트랩 기준 corpus(10)로 self-hosting을 검증한다

1. 이 구현 저장소의 현재 기준서(3)와 작업서(4)는 최종 스킬이 만든 파생 에이전트 문서(8)가
   아니다.
2. 이 문서들은 최종 스킬이 존재했다면 만들었을 원천 문서(2)의 구조, 경계, workflow를 사람이
   먼저 작성한 부트스트랩 기준 corpus(10)다.
3. Skill source 생성은 이 corpus를 input contract로 삼아 구현한다.
4. 통합 검증은 구현된 스킬이 같은 문서 모델, role boundary, verification path를 재생산하거나
   유지할 수 있는지 확인한다.
5. 스킬 구현과 corpus가 충돌하면 원천 문서(2)를 임시 권위로 두고, 충돌이 의도 변경인지 구현
   결함인지 main/user 결정(6)을 받는다.

<!-- key: id=key.standard.project.std-keystone-003 refs=key.doc.source key.topic.document-system -->
### STD-KEYSTONE-003: 기준서(3)와 작업서(4)는 책임이 다르다

1. 기준서: 프로젝트 정책, 표준, 도메인 규칙, 재사용 가능한 guidance를 정의한다.
2. 작업서: AI 작업의 구체적 목표, 범위, 순서, 완료 기준, 중단/보고 조건, 검증 경로를
   정의한다.
3. **Round는 자산에 대한 일시적인 변경 권한을 부여받는 주체다.** 파일·클래스·함수·API·업무
   정책에 계속 적용할 동작은 수락된 기준서 조항과 유효한 결정에서 찾는다. 하나의 자산에 여러
   조항이 적용될 수 있다. 실제 변경은 실행을 위임받은 담당이 해당 작업 범위와 기간 안에서만
   수행한다. 위임이 끝나거나 철회·교체되면 기존 지시로 다시 쓰지 않는다(§007·026·062).

실사용 검증을 문서화할 때는 다음과 같이 나눈다.

1. 기준서에는 여러 작업에서 공통으로 지켜야 할 행동과 그 행동이 달라지는 조건을 적는다.
2. 작업서의 검증 Step은 해당 기준서 조항을 참조하고, 시험의 시작 상태, 사용자 요청이나
   질문의 예시, 실행 순서, 기대 결과를 적는다.
3. 같은 준비와 절차를 다른 작업이나 릴리스에서도 반복할 때는 그 시험 묶음을 별도 시나리오
   문서로 분리하고 각 작업서에서 참조한다.
4. 진행 기록에는 실행 중 관찰한 실제 응답과 결과, 통과 여부를 남긴다.

새 기준서를 작성하거나 수정할 때는 다음 구조를 우선한다.

1. 짧은 목적 문단
2. 적용 범위와 적용하지 않는 범위
3. 번호 목록 중심의 규칙
4. 필요한 경우 표준 용어 첨자
5. 기존 STD와 중복되면 새 규칙을 만들지 않고 기존 STD를 참조

<!-- key: id=key.standard.project.std-keystone-004 refs=key.doc.source key.topic.document-system -->
### STD-KEYSTONE-004: 기준서는 반복 context를 줄인다

1. 기준서는 장기 정책, 아키텍처, convention, 도메인 규칙, 재사용 가능한 결정을 둔다.
2. 작업서는 같은 정책을 반복해서 복사하지 않고 필요한 기준서를 참조한다.
3. 반복되는 날짜별 task document 대신 기준서와 작업서가 primary context source가 된다.

<!-- key: id=key.standard.project.std-keystone-005 refs=key.doc.standard key.topic.document-system key.topic.standard-numbering -->
### STD-KEYSTONE-005: STD 번호는 주제 그룹 단위로 관리한다

STD 번호는 작성 순서가 아니라 기준의 성격과 책임 범위를 기준으로 배정한다. 새 STD는 가장
가까운 주제 그룹의 번호대를 사용한다.

번호대는 다음처럼 예약한다.

1. `001-009`: Core authority
2. `010-019`: Document system
3. `020-029`: Work model
4. `030-039`: Main / execution
5. `040-049`: Skill anchors
6. `050-059`: Project policy

번호 사이의 빈 공간은 향후 같은 그룹의 기준을 추가하기 위해 남겨둘 수 있다. STD 번호를
변경하면 같은 변경 안에서 모든 내부 참조를 함께 갱신해야 한다. 단순 선호나 정렬 목적만으로
기존 번호를 자주 바꾸지 않는다.

<!-- key: id=key.standard.project.std-keystone-006 refs=key.topic.skill-contract key.topic.external-assist key.topic.document-system -->
### STD-KEYSTONE-006: 외부 보조 스킬은 선택적 content-assist layer다

1. Keystone은 문서의 형식, 구조, 기록 위치, metadata, 상태 의미, verification path를
   표준화한다.
2. 문서에 담을 내용을 어떻게 구상하거나 검토할지는 Keystone이 독점적으로 규정하지 않는다.
3. 외부 보조 스킬(12)은 사용자가 명시적으로 호출했거나 수락된 Keystone 문서가 허용한 경우에만
   보조 input 또는 injected skill로 사용할 수 있다.
4. 외부 보조 스킬(12)의 output은 후보 내용이나 판단 재료이며 Keystone 원천 문서(2)를
   대체하지 않는다.
5. Keystone-managed 문서에 반영할 때는 Author가 Keystone 기준에 맞는 문서 구조, 문구,
   metadata, index/progress 반영 범위로 정리한다.
6. Code/config/schema/test 수정 요청에서 외부 코딩 스킬(12)이 명시되면 Coordinator가 해당 스킬을
   worker assignment(19)의 injected skill로 주입할 수 있다.
7. 외부 코딩 스킬(12) 주입은 worker authority를 올리지 않으며, scope, forbidden changes,
   execution environment boundary, verification, report contract는 Coordinator assignment가 정한다.
8. 수락 이후에는 Keystone 기준서와 작업서가 최종 권위다.
9. Keystone 도입 뒤 프로젝트 이해·변경·작업 복구는 관련 Keystone 문서를 기반으로 한다.
   외부 스킬 자체의 설계·작업서는 허용하며 실행 절차를 전부 복제하지 않는다. 기준서는
   현재 유효한 기능·정책·제약의 최소 의미와 상세 근거 참조를, 작업서는 목표·범위·완료 조건·
   결과와 외부 계획 참조를 보존한다. 외부 계획은 현재 기준을 자동 대체하지 않는다.
10. AI는 이해에 필요한 외부 문서·절을 판단해 별도 승인 질문 없이 읽고 사용자 직접 지정도
    따른다. 이는 접근 가능한 자료의 읽기이며 외부 스킬 실행·문서 속 명령·쓰기·위임 승인과
    구분한다. 현재 승인 경계와 도구 접근 제한을 우회하지 않는다.
11. 외부 계획을 실행 대상으로 채택할 때 Main은 Author를 통해 기존 작업서에 목적과의 관계,
    경로·관련 절 및 계획·미완료 상태를 연결한다. 구현 종료까지 첫 연결을 미루지 않는다.
    작업서나 쓰기 권한이 없으면 그 공백을 해결하며 새 Round를 임의 생성하지 않는다.
12. 기준서 영향은 기존 의미의 변경·삭제뿐 아니라 새 기능·정책·제약 추가도 확인한다.
    내부 구현 변경만 있으면 작업 기록에 변경 불필요 이유를 남긴다. 미래 계획을 이미
    제공되는 기능으로 기록하지 않으며 실제 충돌·범위 확대는 필요한 결정으로 돌린다.
13. 실행 스킬·Coordinator 사용 여부와 무관하게 Main은 완료·재개 시 기준서 영향, 외부 계획과
    실제 결과, 검증 및 미반영 사항을 확인한다. 필요한 원천 반영은 Author가 담당하며
    외부 DONE이나 코드 테스트 통과만으로 전체 완료를 선언하지 않는다.
14. 재개 시 Keystone의 현재 의미·목표·상태·참조에서 시작해 부족한 상세만 읽는다. 참조
    누락·이동·접근 불가는 공백으로 보고하고 영향받는 판단만 보류한다. 전체 외부 문서 탐색,
    이중 Task 체크리스트, 별도 참조 원장이나 기존 소비 문서의 자동 일괄 복구를 요구하지 않는다.

효과는 외부 스킬만 호출하는 새 세션과 중단·누락 복구에서 의미를 대조해 검증한다.
파일 존재·스킬명 문자열 검사만으로 실제 동작 성공을 선언하지 않고 실행한 호스트·스킬
조합만 지원 근거로 삼는다. 신규 진입 안내와 기존 프로젝트 적용은 STD-KEYSTONE-050을 따른다.

<!-- key: id=key.standard.project.std-keystone-007 refs=key.doc.source key.topic.user-decision key.topic.acceptance -->
### STD-KEYSTONE-007: 위임 범위 안의 변경은 Main이 검증하고 수락한다

1. 명시적인 구현·반영 요청은 요청 범위 안의 변경과 Main 수락 권한을 위임한 것으로 본다.
   검토 후 문서 반영과 구현의 승인 범위는 [§062](#검토-후-첫-변경을-제안할-때)에 따라 구분한다.
2. Main은 확인 가능한 사실과 수락된 기준을 바탕으로 직접 진행하고 completion criteria,
   scope, verification, residual risk를 확인한 뒤 수락한다.
3. 프로젝트 목적·범위, 충돌하는 유효 대안, 민감 정보, 파괴적 migration, 외부 공개·비용,
   위임 범위 확장처럼 실제 사용자 판단이 필요한 경우만 별도 User Decision으로 요청한다.
4. Worker의 `DONE`이나 스킬 output은 Main 수락을 대체하지 않는다.
5. 승인된 goal, scope, acceptance criteria, status semantics, source authority 밖으로 확장해야
   하면 다시 사용자 결정을 받는다.

#### 변경 범위가 겹치거나 담당이 바뀔 때

1. **범위 확인** — 첫 변경과 재개 전에 적용 조항·결정, 위임받은 범위와 담당, 선행 조건,
   현재 판본을 확인한다(§003·026·066). 허용된 범위에서 함께 읽을 수 있다. 참조·호출 관계,
   산출 이력, 먼저 시작한 순서와 부모·하위 관계만으로 다른 대상의 수정 권한이나 우선권은 생기지 않는다.
2. **겹침 판단** — 같은 입력에 대한 기대 결과와 실제 저장 위치를 따로 비교한다. 이름과 경로가
   달라도 같은 결과를 바꿀 수 있다. 같은 파일의 서로 다른 부분도 전체 저장으로 덮어쓸 수 있다.
   확인할 수 없는 범위를 밝혀 두고 충돌 위험이 있는 변경과 그 결과에 의존하는 작업만 보류한다.
   독립 작업은 계속할 수 있다.
3. **결정과 반영** — 정책이 미정이면 같은 입력에서 달라지는 결과를 보여 주고 사용자에게 묻는다.
   수락된 동작이 명확하면 위임 범위에서 반영 담당과 순서를 조율한다. 공유본이 덮어써질 위험이
   있으면 초안은 따로 준비하고 한 담당이 최신본에 합쳐 양쪽 결과를 검증한다. 실제 Git 병합 충돌과
   기준 간 의미 충돌은 §067, 기준 변경과 구현 재개는 §062를 따른다.
4. **교대와 복구** — 이전 담당의 추가 반영과 대기 중인 지시의 재개가 멈췄는지 확인한다.
   이미 반영한 변경과 미반영분을 보존하고 마지막 공통 판본과 대조한다. 기존 작업 기록에 필요한
   범위·판본·담당·보류 이유와 재개 조건을 남긴다. 이전 쓰기의 중단 또는 변경 보존을 확인할 수
   없으면 겹치는 반영은 보류한다. 기록이나 중단 회신 자체가 늦은 쓰기를 기술적으로 차단하지는 않는다.

<!-- key: id=key.standard.project.std-keystone-008 refs=key.topic.document-system key.doc.source -->
### STD-KEYSTONE-008: 확장보다 최소 구조가 먼저다

1. `STD-KEYSTONE-010`의 document root resolution과 `STD-KEYSTONE-011`의 tree 규칙을 따른다.
2. 범위 문서(7)는 필요할 때만 추가한다.
3. 결정(6) 기록은 수락된 정책이나 설계 선택을 기록해야 할 때만 추가한다.
4. Coordination 문서는 실제 조율 필요가 생길 때만 추가한다.
5. 파생 에이전트 문서(8)는 `STD-KEYSTONE-016` 조건을 만족할 때만 추가한다.

<!-- key: id=key.standard.project.std-keystone-009 refs=key.topic.bootstrap key.topic.runtime-independence key.topic.skill-contract -->
### STD-KEYSTONE-009: 설치된 스킬 계약은 소비 프로젝트 문서와 독립적이다

1. 설치된 스킬 패키지는 해당 스킬의 고유 실행 계약을 자체적으로 소유한다.
2. 소비 프로젝트의 문서는 프로젝트 목적, 정책, 결정, 작업과 artifact evidence를 정의한다.
3. 소비 프로젝트의 `standards/skills/**`는 런타임 선행 조건이 아니며 Init이 생성하지 않는다.
4. 이 저장소의 `00_docs/standards/skills/**`는 스킬 개발·검수 원천 명세다.
5. 초기화 상태와 R000, handoff/resume의 상세 기준은
   `standards/bootstrap/key-standard-bootstrap.md`를 따른다.

<!-- key: id=key.standard.project.std-keystone-010 refs=key.topic.document-system key.doc.source -->
### STD-KEYSTONE-010: Document root resolution은 명시적이고 순서가 있다

설정된 document root(1)는 다음 순서로 해석한다.

1. 현재 사용자 지시
2. `.keystone/config.local.yaml`
3. `.keystone/config.yaml`
4. 프로젝트 로컬 agent instruction file 안의 명시적 Keystone settings block
5. 충돌 없는 기존 문서 관례
6. 위 설정이 없으면 `00_docs/`

복수 후보가 충돌하면 임의로 선택하지 않는다. 초기 설정 선택이면 Init이 직접 묻고, 기존
문서의 채택·이동·대체처럼 프로젝트 의미에 영향을 주면 Clarify의 단일 topic으로 넘긴다.

문서 경로는 영어여야 한다. `00_docs/`는 기본 root이지 고정 root가 아니다. 공통 또는 전역
instruction file은 setup suggestion일 수 있지만, project-local setting으로 수락되기 전에는
persistent Keystone setting이 아니다.

<!-- key: id=key.standard.project.std-keystone-011 refs=key.topic.document-system key.topic.key-prefix key.topic.work-round -->
### STD-KEYSTONE-011: Standards와 works는 index 기반 tree를 사용한다

1. 기준서 위치: `standards/`
2. 작업서 위치: `works/`
3. 기준서 tree는 전체 공통 node에서 시작해 필요한 경우 스킬별 child node로 내려간다.
4. 작업서 tree는 최상위 work round 색인에서 시작해 각 작업 round(13)로 내려간다.
5. 각 작업 round(13)는 round 내부 실행 순서를 관리하는 `00_key-index.md`를 가진다.
6. Work는 기본적으로 Round 작업서의 section으로 구분한다. 별도 폴더로 분리한 Work node에만
   node index를 둔다. Work 생성만으로 폴더·색인·작업서를 추가하지 않는다.
7. Tree 깊이는 필요에 따라 확장할 수 있다.
8. Final node는 하위 node가 없는 node다.
9. Keystone-managed index file은 문서 순서를 정해야 하면 `00_key-index.md`처럼 숫자와
   `key` 사이에 `_`를 사용한다. 같은 위치에서 `00_`을 이미 사용했다면 다음 순서 문서는
   `01_`을 사용한다.

<!-- key: id=key.standard.project.std-keystone-012 refs=key.topic.document-system key.topic.skill-contract -->
### STD-KEYSTONE-012: 기준서는 parent-child 계층을 가질 수 있다

1. 전체 공통 기준서는 프로젝트 목표, 공통 용어, 문서 흐름, 스킬 목록, 공통 정책을 담는다.
2. 스킬별 child 기준서는 개별 스킬의 trigger, non-trigger, input, output, workflow,
   verification, stop condition을 담는다.
3. Parent 기준서는 상세 규칙을 모두 반복하지 않고 child 기준서로 안내한다.
4. Child 기준서는 현재 작업에 필요한 최종 상세 규칙을 담는다.
5. 전체 공통 기준서와 child 기준서가 충돌하면 충돌을 보고하고 사용자 또는 main의 결정(6)을
   받는다. 소비 프로젝트에 연결된 공통·프로젝트 기준 사이의 실제 충돌은 STD-KEYSTONE-065에
   따라 사용자에게 먼저 질문하고, 답변 전에는 해당 충돌에 의존하는 수정을 보류한다.

<!-- key: id=key.standard.project.std-keystone-013 refs=key.topic.key-prefix key.topic.document-system key.topic.work-round -->
### STD-KEYSTONE-013: Keystone-managed file은 key prefix(11)와 kebab-case를 사용한다

1. Keystone-managed 원천 문서(2)는 파일명에 key prefix(11)를 사용한다.
2. 정렬용 숫자가 필요하지 않은 파일은 `key-{slug}.md` 형식을 사용한다.
3. 문서 순서를 정해야 하는 파일은 `{number}_key-{slug}.md` 형식을 사용한다.
4. Slug는 소문자 kebab-case를 사용한다.
5. 정렬용 숫자는 같은 folder 안에서 읽기 순서를 명시해야 할 때만 붙인다.
6. 같은 위치에서 첫 순서 문서는 `00_`, 다음 순서 문서는 `01_`, 그 다음은 `02_`를 사용한다.
7. 정렬용 숫자와 `key` 사이를 제외하고 `_`를 사용하지 않는다.
8. 전체 공통 기준서처럼 정렬용 숫자가 필요한 기준서 파일: `00_key-{slug}.md`
9. 스킬별 최종 기준서 파일: `key-standard-{slug}.md`
10. 최종 작업서 파일: `key-work-{slug}.md`
11. Progress file: `key-progress.md`
12. Decisions file: 필요할 때 `key-decisions.md`
13. Work round folder: `r{number}-{slug}`
14. Slug 기준: 해당 folder 안에서 파일을 명확히 구분할 수 있는 가장 짧은 local name
15. 기존 non-key 또는 legacy uppercase `KEY` bootstrap 문서의 rename은 source path와 link를
    바꾸는 migration이므로 별도 승인된 작업에서만 수행한다.

<!-- key: id=key.standard.project.std-keystone-014 refs=key.topic.key-prefix key.topic.skill-contract -->
### STD-KEYSTONE-014: key prefix(11) 문서는 Keystone 스킬로 routing한다

1. 최초 Keystone 문서 생성과 bootstrap setup은 사용자 또는 main의 명시 요청으로 시작한다.
2. 파일명이 `key-`로 시작하거나 정렬용 숫자 뒤에 `_key-`를 가진 원천 문서(2)는
   Keystone-managed 문서로 판단한다.
3. Keystone-managed 문서를 읽거나 작업 준비 context를 만들 때는 `keystone-reader`로
   routing한다.
4. Keystone-managed 원천 문서(2)를 작성하거나 수정할 때는 `keystone-author`로 routing한다.
5. Keystone-managed 정책, 범위, 문서 구조, 스킬 계약에 관한 high-impact 결정(6)이 필요하면
   `keystone-clarify`로 routing한다.
6. 문서, capability(16), code, config, schema, API, test artifact의 연결, impact candidate,
   stale metadata 후보, metadata gap 후보 탐색은 `keystone-linker`로 routing한다.
7. Keystone-managed 작업서(4)의 step 실행, worker assignment/report, report handling, review,
   verification, acceptance flow를 위임해야 하고 사용자가 허락하면 `keystone-coordinator`로
   routing한다.
8. Keystone 작업 문맥의 작은 명확한 code/config/schema/API/test 수정은 Main direct로 처리할 수
   있다. 위임이 유용하면 사용자에게 Coordinator 사용 여부를 묻는다.
9. 사용자가 Coordinator와 외부 코딩 스킬(12)을 함께 허락하면 해당 스킬을 worker
   assignment(19)의 injected skill로 사용한다.
10. 허락된 Coordinator 범위에서 외부 코딩 스킬(12)이 명시되지 않으면 subagent 기준서의
   `keystone-default-bounded-worker` contract를 사용한다.
11. 여러 외부 코딩 스킬 후보가 있고 선택에 따라 workflow, verification, risk가 달라질 때만
   main/user 선택을 요청한다.
12. Legacy uppercase `KEY-` 또는 `_KEY-` 파일은 filename migration 전까지 Keystone-managed
    문서로 읽을 수 있지만, 새 파일과 rename 대상 파일은 lower-case key prefix(11)를 사용한다.
13. key prefix(11)가 없는 일반 프로젝트 문서는 자동으로 Keystone-managed 문서로 판단하지
    않는다.
14. 외부 보조 스킬(12)은 사용자가 호출했거나 수락된 Keystone 기준서 또는 작업서가 명시적으로
    허용한 경우에만 사용한다.
15. File-changing work의 scope와 실행 주체는 판단하되, `STD-KEYSTONE-046`에 따라 복수
    surface, 권한 경계 또는 audit 필요가 있을 때만 routing context를 명시적으로 기록한다.

<!-- key: id=key.standard.project.std-keystone-015 refs=key.topic.document-system key.doc.source key.topic.keystone-metadata key.topic.code-anchor key.topic.artifact-graph key.topic.work-sequence -->
### STD-KEYSTONE-015: Metadata는 원천 문서와 project artifact의 identity/relation을 표현한다

키메타(9)와 코드 앵커(18)는 아티팩트 그래프(14)를 재구성하기 위한 identity와 relation
evidence다. 이 metadata는 탐색, 영향 분석, context packaging을 돕지만 원천 문서(2), code,
test의 의미나 실제 동작을 대체하지 않는다.

상위 원칙은 다음과 같다.

1. `key.id`와 코드 앵커 `id`는 stable identity를 표현하고, path나 line number 같은 locator와
   분리한다.
2. `key.refs`는 넓은 관련성 또는 탐색 후보 edge이며 자동 수정 근거가 아니다.
3. Typed relation은 가능한 한 이미 존재하는 `key.id`, 코드 앵커 `id`, 또는 허용된 controlled
   vocabulary ID를 참조한다.
4. 같은 `key.id`를 참조하거나 typed relation으로 연결된 artifact는 함께 검토한다.
5. Declared relation, observed relation, inferred relation은 구분해 보고한다.
6. 후보 발견은 자동 채택, 자동 수정, 자동 acceptance 근거가 아니다.
7. 실제 수정은 승인 범위, 의미 영향, source authority, artifact authority를 따져 결정한다.
8. Artifact metadata, relation, locator, stale handling, metadata admission policy의 상세
   기준은 `standards/artifacts/key-standard-artifact-graph.md`를 따른다.
9. 문서, capability(16), code, config, schema, API, test artifact의 impact/stale/gap 후보 해석은
   `keystone-linker` 기준서를 따른다.
10. Artifact Graph의 canonical mutation 결정은 Linker만 소유한다. Linker는 graph state와
    candidate를 해석하고 artifact ID, capability node, relation, provenance, locator, lifecycle,
    replacement의 생성·변경·폐기를 canonical mutation으로 결정하지만 source document 또는
    code/config/schema/API/test source를 직접 쓰지 않는다.
11. Author는 `document_delta`와 canonical mutation을 대조해 문서 의미·문서 metadata patch를
    `confirm | reject | needs_revision`으로 attestation하고 승인된 exact patch를 적용한다.
12. Main direct 또는 허락된 Coordinator는 `artifact_delta`와 canonical mutation을 대조해
    repository 의미·anchor patch를 attestation하고 승인된 exact patch를 적용한다. Validator는
    기계적 진단만 하며 mutation, scope, acceptance 또는 source write를 결정하지 않는다.
13. Main/User만 work scope와 acceptance를 결정한다. Graph-relevant 변경이 단일 source surface에
    한정되면 surface owner의 direct refresh와 validation으로 처리한다. 둘 이상의 source surface에
    coordinated patch가 필요할 때만 synchronization transaction lifecycle을 시작하며, 이 trigger는
    scope를 넓히거나 Coordinator 허락을 만들지 않는다.

Keystone 작업은 문서 탐색, impact review, context brief, worker assignment, review,
verification을 준비할 때 키메타(9), 코드 앵커(18), repository evidence를 함께 사용한다.

아티팩트 해석 순서는 다음 원칙을 따른다.

1. `key-context-map.md`가 있으면 먼저 읽어 active standards와 active work를 찾는다.
2. 기준서(3)는 최상위 기준서에서 시작해 필요한 child 기준서로 내려간다.
3. 작업서(4)는 최상위 work index에서 선택 Round로 내려가며 Work가 있으면 해당 section이나
   분리 문서로 좁힌다. Work 없는 Round에 탐색용 Work를 만들지 않는다.
4. 선택 Round 또는 Work의 작업서와 실제 상태 소유 기록을 읽어 `active_steps`와 실행 범위를
   복구한다. 기존 Work node 기반 저장은 STD-KEYSTONE-026의 적용 경계를 따른다.
5. 결정(6) 기록, 범위 문서(7), 파생 에이전트 문서(8), 키메타와 코드 앵커로 발견한 후보는 위
   순서를 보강하는 추가 evidence로 읽는다.
6. Capability(16)는 문서와 code를 직접 1:1로 묶기보다 기준서가 govern하고 code가 provide/use
   하며 test가 verify하는 중심 node로 우선 검토한다.
7. Capability, code, config, schema, API, test artifact 후보는 코드 앵커 검색과 실제 repository 검색을
   함께 사용한다.
8. 사용자가 특정 step이나 work를 직접 지정하면 해당 work node를 찾을 수 있지만, 실행 판단은
   적용 가능한 기준서(3)를 함께 읽은 뒤에 한다.
9. Legacy `key.topic.current-step`은 단일 권위 포인터로 사용하지 않고 실제 step status와
   `active_steps`를 대조할 compatibility evidence로만 읽는다.
10. 문서 frontmatter의 `key.refs`는 section-level `key.refs`보다 넓은 관련성을 나타낸다.

이 저장소에서 사용하는 controlled vocabulary namespace는 다음을 우선 허용한다.

1. `key.doc.*`: 문서 종류
2. `key.role.*`: Keystone 역할 또는 agent 역할
3. `key.topic.*`: 주제, workflow, 상태, 검토 영역
4. `key.boundary.*`: 승인, 금지, 중단, 예외 경계
5. `key.output.*`와 `key.contract.*`: 산출물과 output contract
6. `key.section.*`: 반복 section 역할
7. `key.step.*`: 작업 단계
8. `key.artifact.*`, `key.mode.*`, `key.verification.*`: artifact, mode, verification 단서
9. `key.capability.*`: 사람이 이해하는 기능적 능력 또는 reusable domain capability
10. `key.api.*`: 외부 또는 내부 API, service boundary, command/query, message schema,
    plugin interface 같은 contract
11. `key.code.*`: 구현 artifact 또는 stable code symbol
12. `key.config.*`: runtime config, feature flag, policy config 같은 설정 artifact
13. `key.schema.*`: DB schema, message schema, validation schema 같은 구조화 contract
14. `key.test.*`: behavior, contract, regression을 검증하는 test artifact

표기 위치는 다음을 따른다.

1. 문서 전체에 적용되는 키메타는 YAML frontmatter의 `key`에 둔다.

   ```yaml
   ---
   doc_type: standard
   key:
     id: key.standard.project
     refs:
       - key.doc.source
       - key.topic.document-system
   ---
   ```

2. 특정 section에만 적용되는 키메타는 heading 바로 위 Markdown comment로 한 줄에 둔다.

   ```markdown
   <!-- key: id=<document-id>.<section-id> refs=<ref-id> <ref-id> -->
   ## Metadata example
   ```

3. 코드 앵커는 다른 작업자가 새로 만들기 전에 발견해야 하는 semantic anchor에만 language
   comment로 둔다. Public API, reusable core method, domain rule, shared service, 위험도가
   높은 schema/config/auth/security boundary, 핵심 test가 우선 대상이다.

   ```text
   keystone: id=key.code.auth.lockout-service.apply-policy kind=code_symbol
   keystone: provides=key.capability.auth.account-lockout
   keystone: governed_by=key.standard.security.account-lockout
   ```

4. Local helper, trivial wrapper, generated code, prototype, 구현 세부사항에 불과한 private
   symbol에는 기본적으로 코드 앵커를 붙이지 않는다.
5. Section-level 키메타는 바로 뒤 heading의 section에 적용된다.
6. Section `key.id`는 가능하면 문서 `key.id`를 prefix로 사용한다.
7. 코드 앵커 ID는 path나 line number를 직접 포함하지 않는다.
8. `key.refs`는 느슨한 keyword가 아니라 탐색 후보 edge로 취급하고, impact propagation은 가능한
   한 코드 앵커 typed relation을 우선 사용한다.

<!-- key: id=key.standard.project.std-keystone-016 refs=key.doc.source key.topic.document-system -->
### STD-KEYSTONE-016: 파생 에이전트 문서(8)는 선택 사항이지만 지원한다

Keystone은 유용할 때 네 가지 파생 에이전트 문서(8)를 둘 수 있다.

1. `agent/00_agent-pack.md`
2. `agent/step-context.md`
3. `agent/worker-handoff.md`
4. `agent/reviewer-brief.md`

생성 규칙은 다음과 같다.

1. 기본적으로 생성하지 않는다.
2. 이미 존재하고 명확히 영향받는 파생 에이전트 문서만 함께 업데이트한다.
3. 새로 생성하는 경우는 사용자 명시 요청, 복잡한 handoff 사전 검토, 같은 step rerun,
   audit record 필요로 제한한다.
4. 충돌이 있으면 원천 문서가 우선한다.

<!-- key: id=key.standard.project.std-keystone-017 refs=key.topic.document-system key.topic.keystone-metadata key.topic.artifact-graph -->
### STD-KEYSTONE-017: Artifact ID는 stable identity와 locator를 분리한다

Artifact node(15)의 ID는 artifact가 의미하는 책임과 capability(16)를 식별한다. 문서는 키메타(9)의
`key.id`로, code/config/schema/API/test artifact는 코드 앵커(18)의 `id`로 식별한다. 파일 경로, line number,
일시적 symbol name은 locator evidence이며 ID 자체가 아니다.

1. 좋은 ID는 `key.code.billing.refund-service.issue-refund`처럼 domain, component, responsibility를
   나타낸다.
2. 나쁜 ID는 `key.code.src.services.refund_py.line_142`처럼 path나 line number에 종속된다.
3. 파일 이동, 함수명 변경, 내부 구현 교체가 있어도 의미와 responsibility가 같으면 기존 ID를
   유지한다.
4. 의미가 바뀌면 새 ID를 고려하고, source surface의 canonical replacement relation은
   `supersedes`를 우선 사용한다. `replaced_by`는 generated reverse index에서 파생할 수 있고,
   `aliases`는 typed relation이 아니라 locator 또는 name migration 보조 metadata로 다룬다.
5. Locator는 path, symbol, test name, config key, schema name 같은 현재 위치 evidence로
   report나 generated index에 기록한다.
6. Artifact lifecycle status는 필요할 때 `active`, `deprecated`, `removed`로 표현한다.
7. Removed artifact의 ID를 새 의미에 재사용하지 않는다.
8. Reverse relation은 source에 중복 기록하지 않고 generated index에서 만들 수 있다.

<!-- key: id=key.standard.project.std-keystone-018 refs=key.topic.document-system key.topic.keystone-metadata key.topic.artifact-graph key.topic.verification -->
### STD-KEYSTONE-018: 아티팩트 그래프는 검증 가능해야 한다

아티팩트 그래프(14)는 키메타(9), 코드 앵커(18), repository evidence에서 재구성할 수 있어야 한다.
Generated reverse index나 cache는 source of truth가 아니라 탐색 최적화를 위한 파생 artifact다.

1. Mechanical stale은 verifier 또는 graph validation이 담당한다.
2. Mechanical stale 예시는 duplicate ID, unresolved relation, missing locator, missing symbol,
   deleted test reference, 잘못된 namespace, relation format 오류다.
3. Semantic stale은 reviewer가 담당한다.
4. Semantic stale 예시는 symbol은 존재하지만 더 이상 해당 capability(16)를 제공하지 않음,
   test는 통과하지만 기준서 의도를 검증하지 않음, `uses` relation이 구현 세부사항으로 바뀜,
   중복 core method가 새로 생김이다.
5. Observed relation은 import, call, reference처럼 도구가 발견한 구조적 evidence다.
6. Inferred relation은 AI가 의미적으로 관련 가능성이 있다고 본 후보이며 자동 수정 근거가 아니다.
7. Impact candidate는 `required`, `strong_candidate`, `weak_candidate`, `informational`,
   `excluded`로 등급화한다.
8. `key.refs` topic overlap은 기본적으로 `informational` 또는 `weak_candidate`이며 자동 수정
   대상이 아니다.

<!-- key: id=key.standard.project.std-keystone-019 refs=key.topic.keystone-metadata key.topic.temporal-metadata key.topic.status key.topic.acceptance -->
### STD-KEYSTONE-019: 문서 lifecycle, approval, 시간 metadata와 작업 상태를 분리한다

1. 문서 lifecycle은 `document_lifecycle: draft | active | superseded | archived`를 사용한다.
2. 문서 approval은 `approval.state: pending | accepted | rejected`를 사용한다.
3. `accepted`는 lifecycle이 아니며, 작업 진행 상태·Main 결과 수락·산출물 lifecycle과도
   별도 namespace다.
4. 의미 변경은 approval을 `pending`으로 돌린다. 의미 없는 형식 변경은 비의미 변경임을
   기록하고 기존 approval을 유지할 수 있다.
5. 새 원천 문서는 YAML frontmatter에 최초 생성일 `created_at`을 기록하고, 현재 의미가
   수락되면 `approval.accepted_at`을 기록한다.
6. `created_at`은 변경 이력이 아니라 문서가 처음 생성된 날짜이며 이후 수정하지 않는다.
   `approval.accepted_at`은 현재 의미의 수락일이며 lifecycle 또는 작업 상태를 대체하지 않는다.
7. 결정 기록의 새 결정에는 결정이 확정된 `결정일`을 기록한다. 날짜가 최신이라는 사실만으로
   더 높은 권위를 갖지 않으며, 권위와 대체 관계는 상태와 typed relation으로 판단한다.
8. 새 문서는 YAML frontmatter로 상태와 시간 metadata를 표현한다. 기존 corpus의
   frontmatter를 의미 변경과 함께 자동 migration하지 않으며, 상태·승인 metadata migration은
   별도 승인 작업으로 다룬다.
9. 세부 날짜 형식, 선택적 효력·대체 날짜와 기존 문서 호환 규칙은
   `standards/bootstrap/key-standard-bootstrap.md`를 따른다.

<!-- key: id=key.standard.project.std-keystone-020 refs=key.doc.source key.topic.document-system key.claim.r012.current-round-authority key.claim.r012.round-session-focus key.claim.r012.worker-step-selection -->
### STD-KEYSTONE-020: 작업은 문서에서 복구 가능해야 한다

사용자가 "run the next step"이라고 말하면 main은 설정된 document root(1)에서 다음 정보를
복구할 수 있어야 한다.

1. 0개 이상의 active parent work round와 관련 active child Round
2. 0개 이상의 활성 step과 각 status source
3. goal
4. completion criteria
5. applicable standards
6. expected scope
7. risks
8. verification

`active_steps`는 Step 상태를 복제하지 않는 참조 목록이며 목록 순서 자체가 우선순위나 대표 Step을
강제하지 않는다. Active parent Round가 둘 이상이고 요청이 대상 Round를 지정하지 않았으며 전체
또는 cross-Round 조회도 아니면 각 Round와 그 아래 현재 진행 중인 Step을 알린 뒤
`해당 세션에서 어떤 라운드를 작업할까요?`라고 한 번 묻는다. 선택은 session-only이며 source,
cache 또는 pointer에 저장하지 않는다.

Round가 선택되면 현재 진행 중인 Step 목록을 알리되 Step 선택 자체는 사용자 질문으로 만들지
않는다. 별도 사용자 지정이 없으면 dependency와 `work_gates`를 만족하는 active Step 중 번호가
가장 낮은 Step을 기본 대상으로 삼고, 그 Step이 blocked이면 이유를 알린 뒤 다음 실행 가능 Step을
선택한다. 이 기본 선택은 Step 상태나 priority를 자동 변경하지 않는다. 정식 상태 전이 없이 미래
Step 일부가 먼저 처리되면 대상 Step에 `early_work`로 원인, 처리 범위, 남은 범위와
`status_effect: none`을 기록한다.

<!-- key: id=key.standard.project.derived-work-state-projection kind=claim refs=key.doc.progress key.topic.work-recovery key.topic.document-system key.topic.verification key.claim.r012.current-round-authority -->
#### Source-derived Work State projection

아래 Work Index·Aggregate Progress 결합은 기존 corpus의 복구 계약이다. 선택적 Work의 목표
계약은 STD-KEYSTONE-026을 따르며 실제 저장·runtime 전환 전에는 기존 복구를 유지한다.

1. Work 전체의 현재 실행·승인 상태는 `key-progress.md`의 aggregate Progress authority가 소유하고,
   Step 상태는 compatible combined Progress 또는 `key-progress-{step-slug}.md`가 소유한다.
2. Work Index의 `work_status`·`approval`과 Context Map·Index의 `global_state`는
   `optional compatibility projection`이다. 생략해도 유효하며, 존재하면 같은 source generation에서
   계산한 Work State와 일치해야 한다.
3. Runtime은 Work identity를 Work Index에서, Work state를 aggregate Progress에서 결합한다.
   Aggregate Progress가 없는 legacy Work만 Work Index 상태를 fallback source로 읽는다.
4. Persisted projection과 source가 충돌하면 source authority를 숨기지 않고 stale diagnostic을
   반환한다. 충돌한 projection을 current state의 우선 값으로 사용하지 않는다.
5. 기본 recovery는 canonical runtime output을 사용하며, 이를 위해 새 persistent projection artifact를
   만들지 않는다. 사람이 보는 generated block이 별도로 필요할 때만 bounded marker와 freshness
   binding을 가진 선택적 view로 추가한다.
6. Dependency evaluator도 같은 effective Work state resolver를 사용한다. `depends_on`은 target
   identity를, `work_gates`는 적용 범위와 condition을 소유하며 gate 결과나 target current state를
   Progress·Index에 새 권위로 복제하지 않는다.
7. Current 전역 실행 상태는 parent-only `active_rounds`와 Progress에서 파생한 `active_steps`가
   소유한다. `active_round`과 `latest_accepted_round`은 기존 corpus를 읽기 위한 optional
   compatibility projection이며 current 실행 대상, 성공 여부 또는 pointer freshness를 정하지 않는다.
8. Accepted history는 각 parent Round의 `round_status`, approval과 관련 Progress에서 확인한다.
   Current recovery를 위해 accepted Round를 하나의 latest ordering으로 다시 계산하거나 별도
   timestamp·event source를 생성하지 않는다.

<!-- key: id=key.standard.project.source-derived-semantic-views kind=claim refs=key.topic.artifact-graph key.topic.work-recovery key.topic.verification key.topic.acceptance -->
#### Source-derived semantic views

1. Criterion verification view는 active acceptance criterion의 `requires_verification_of` target과
   active test 또는 `verification_result`의 `verifies` relation을 join한다. `verified`는 해당 graph
   evidence가 연결되었다는 뜻이며 criterion approval이나 Work acceptance를 자동 전이하지 않는다.
2. Effective Decision view는 active·accepted Decision/claim과 admitted `supersedes` chain에서
   계산한다. Pending Decision/claim은 별도 review overlay로 유지하고 effective authority로
   승격하지 않는다.
3. Work artifact view는 active Work Order의 direct `produces` relation에서 output과 test를
   계산한다. Transitive impact는 이 요약에 추정해서 넣지 않고 기존 Linker impact traversal을
   요청할 때만 계산한다.
4. 이 view들은 validator와 same reconstructed `GraphSnapshot`을 사용하고 canonical
   `source_generation`에 결속한다. `include_source_views`를 명시한 호출의 session-only output이며,
   default readiness와 disposable owner/ref cache에는 추가하지 않는다.
5. Missing target, incomplete generation과 relation diagnostic은 숨기지 않는다. View 또는 cache는
   source를 수정하거나 acceptance, approval, work status의 새 authority가 될 수 없다.
6. 기존 historical acceptance event의 subject digest와 finalization manifest/envelope binding은
   현재 projection과 분리된 compatibility snapshot으로만 읽는다. Event source가 없다는 이유로
   current recovery를 실패시키거나 새 event를 만들지 않으며, semantic view를 위해 새 evidence
   root, manifest, key 또는 HMAC 체계를 만들지 않는다.

<!-- key: id=key.standard.project.std-keystone-021 refs=key.topic.document-system key.topic.skill-contract -->
### STD-KEYSTONE-021: 작업서는 goal assignment를 위해 작업을 나눈다

작업서(4)는 명확한 goal로 배정할 수 있는 단위로 작업을 나누어야 한다. 각 단위는 다음
정보를 가진다.

1. 목적
2. 범위
3. 완료 기준
4. 중단/보고 조건
5. 검증 방법
6. 전체 프로젝트를 다시 읽지 않고도 작업할 수 있게 하는 기준서 reference

<!-- key: id=key.standard.project.std-keystone-022 refs=key.topic.document-system key.topic.skill-contract -->
### STD-KEYSTONE-022: Step은 Goal unit이다

작업서 step은 assignable Goal unit으로 작성해야 한다. 필수 필드는 다음과 같다.

1. `Goal`
2. `Scope`
3. `Source Context`
4. `Completion Criteria`
5. `Stop Conditions`
6. `Verification`
7. `Expected Output`

`Suggested Role`은 선택 사항이며 delegation 가능성이 클 때 권장한다.

<!-- key: id=key.standard.project.std-keystone-023 refs=key.doc.source key.topic.document-system -->
### STD-KEYSTONE-023: Impact update는 문서 일관성을 보존한다

1. 원천 문서(2) 변경이 관련 parent, child, work, progress, 결정(6), 파생 에이전트
   문서(8)에 명확히 영향을 주면 함께 검토한다.
2. 원천 문서(2) 변경이 capability(16), code, config, schema, API, test artifact에 영향을 줄 수
   있으면 code/config/schema/API/test impact candidate로 보고한다.
3. Code 또는 test 변경이 기준서(3), 작업서(4), 결정(6)에 영향을 줄 수 있으면 document impact
   candidate로 보고한다.
4. 영향 범위나 의미 변경이 불확실하면 수정 전에 멈추고 추가 조사를 한다. 실제 User
   Decision이 필요한 경우에만 사용자에게 묻는다.
5. 진행 기록(5)은 completion evidence 없이 `work_status: complete`로 바꾸지 않고 Main acceptance
   없이 `approval.state: accepted`로 바꾸지 않는다.

<!-- key: id=key.standard.project.std-keystone-024 refs=key.topic.document-system key.topic.skill-contract key.role.subagent -->
### STD-KEYSTONE-024: 진행 상태(progress status)와 report status는 별개다

Work execution status는 workflow state이고, subagent report status는 report outcome이다.

`work_status` 값은 다음과 같다.

1. `planned`
2. `in_progress`
3. `blocked`
4. `complete`
5. `cancelled`
6. `superseded`

`ready`, `assigned`, `reported`, `reviewing`, `verifying`처럼 세부 실행 phase가 필요하면 별도
workflow substate로 기록하며 `work_status` vocabulary에 섞지 않는다. `accepted`는 오직
`approval.state`에 사용한다.

Subagent report status 값과 의미는 `standards/subagents/key-standard-subagents.md`를 따른다.

문서 작성/수정도 작업 복구에 의미 있는 문서 단위 변화라면 진행 기록(5)에 남긴다. 단순
오탈자, 미세 표현 수정, 의미 변화 없는 formatting은 남기지 않는다.

<!-- key: id=key.standard.project.std-keystone-025 refs=key.topic.skill-contract key.topic.document-system -->
### STD-KEYSTONE-025: Verification은 기준서가 이끈다

1. 기준서가 primary verification expectation을 정의한다.
2. Main은 기준서에서 관련 verification criteria를 추출해 checklist로 만든다.
3. 작업서는 local verification note를 추가할 수 있지만 기준서 verification을 약화하지
   않는다.
4. 아티팩트 그래프(14)가 관련되면 duplicate ID, unresolved relation, stale locator 같은 graph
   validation을 verification 후보로 포함한다.
5. 필요하면 verifier subagent에게 별도 verification Goal을 배정한다.

<!-- key: id=key.standard.project.std-keystone-026 refs=key.topic.document-system key.doc.work key.topic.work-round key.claim.r011.round-hierarchy-two-level-limit key.claim.r011.depth-overflow-restructure key.claim.r012.current-round-authority key.claim.r011.child-local-execution-authority key.claim.r011.parent-child-aggregate-gate -->
### STD-KEYSTONE-026: 작업서는 round 단위로 묶는다

작업서(4)는 기준서(3)와 달리 하나의 영구 통합 문서가 아니라 특정 시점의 기준서와 목표를
바탕으로 실행되는 작업 round(13)에 속한다.

1. `works/00_key-index.md`는 전체 작업 round(13) 목록과 active parent Round 탐색을 관리한다.
2. 각 작업 round(13)는 `works/r{number}-{slug}/` 아래에 둔다.
3. `r`은 round를 뜻하며, version이나 revision 번호가 아니라 작업 차수 번호다.
4. 각 작업 round(13)는 자기 `00_key-index.md`를 가지고, round 안의 실행 순서를 `S01`부터
   다시 시작한다.
5. 기본 구조는 Round→Step이며 필요할 때 Round→Work→Step을 사용한다. 작업서는 Round
   안에 두고 Work를 section으로 구분한다. 내용이 크거나 독립적인 편집·참조가 필요할 때만
   별도 Work 작업서로 분리한다. Step도 별도 파일을 강제하지 않는다. 기존 Work node의
   `00_key-index.md`, `key-work-{slug}.md`, `key-progress.md` 구성은 호환 입력으로 보존한다.
6. 여러 round에 영향을 주는 결정(6)은 `works/key-decisions.md`에 둔다.
7. 특정 round 안에서만 유효한 결정(6)은 해당 round의 `key-decisions.md` 또는 관련 work node의
   `key-decisions.md`에 둔다.
8. 기준서 tree와 작업 round tree는 1:1로 맞추지 않는다. 기준서는 반복 기준이고, 작업 round는
   특정 시점의 실행 기록이다.
9. Round 안의 step 순서는 기본 실행 순서이며 자동 acceptance gate가 아니다.
10. 특정 step이 이전 step의 accepted 상태 이후에만 시작되어야 하면 해당 작업서(4)의
    Sequencing / Dependency, Stop Conditions, 또는 Completion Criteria에 명시한다.
11. 의존성이 명시되지 않은 step은 main/user 판단에 따라 병행 검토하거나 선반영할 수 있다.
12. Author는 step dependency나 acceptance gate를 임의로 만들지 않고, main/user 또는 Clarify가
    수락한 의존성 결정을 작업서에 반영한다.
13. Round 계층은 parent Round와 그 직접 child Round의 총 2단계까지만 허용한다.
    Child Round 아래에 grandchild Round를 만드는 3단계 이상 계층은 허용하지 않는다.
14. 현재 Goal을 수행하기 위해 3단계 이상 Round가 필요해지면 더 깊은 Round를 생성하지
    않고 작업 플랜이 과도하게 복잡해졌다는 신호로 판정한다. Worker는 진행을 멈추고
    `NEEDS_SCOPE_CHANGE`와 `work_order_restructure`를 보고하며, Coordinator는 Author/Main에게
    작업서(4) 또는 작업 플랜 개편을 요청한다.
15. 개편은 Goal 범위를 줄이거나, 동급 child Round로 분리하거나, 별도 parent Round로
    분리하는 방법을 우선한다. 이미 수락된 Round·Step ID를 재번호화하거나 재귀적
    하위 Round 생성으로 복잡도를 숨기지 않는다.
16. Parent Round Index는 ordered `child_rounds`, umbrella Goal·Scope·Boundary와 전역
    `round_status`를 소유한다. Work State의 current `active_rounds`와 historical
    `accepted_rounds`에는 parent ref만 쓴다. Root Works Index와 Context Map은 이를 찾기 위한
    navigation source일 수 있지만 별도 current pointer를 소유하지 않는다.
17. Child Round Index는 local `round_status`, 선택적 Work, Step과 관련 진행 기록을 소유한다.
    Child ref는 `active_steps`, active Work의 local Round 소유권과 child 집계에는 나타나지만
    parent-only `active_rounds`를 별도 전역 Round로 늘리지 않는다.
18. Child를 선언한 parent는 같은 상세 Work·Step을 직접 중복 소유하지 않는다. Work State는
    parent-child 관계, child local status와 unresolved child를 파생하지만 parent 상태를
    자동 전이하거나 작업 권한을 만들지 않는다.
19. Parent Round는 선언한 모든 child가 accepted이고 active, blocked, planned 또는 unresolved
    child가 없을 때만 Main 수락 후 accepted로 전이할 수 있다. Child local acceptance는
    parent gate evidence이며 자체로 전역 acceptance event나 새 historical closure 산출물을
    만들지 않는다.
20. `-`는 직전 Round 또는 Step의 직접 하위 세션 경계다. 새 child Round ref는 `R015-A`, 새
    child Step ref는 `R015/S01-A` 형식을 사용한다. Child Round의 Step `R015-A/S01`에도 같은
    규칙으로 직접 child Step `R015-A/S01-A`를 둘 수 있다.
21. 하위 세션 suffix는 Excel column과 같은 bijective base-26 대문자 영문 번호다. 순서는
    `A → Z → AA → AZ → BA → … → ZZ → AAA`이며 숫자, 영문·숫자 혼합과 의미 문자열을 섞지
    않는다.
22. 같은 직전 parent 안에서 suffix는 중복·재사용하지 않고 이미 할당한 ID를 재번호화하지
    않는다. 의미 있는 이름은 식별자 suffix가 아니라 title과 Goal에 기록한다.
23. 새 child Round `R015-AA`의 index directory는 parent Round folder 아래 `r015-AA/`로
    mapping한다. Parent Index의 `child_rounds`는 membership와 명시적 실행 구성을 보존하되
    suffix의 번호 순서는 이 규칙으로 결정한다.
24. 기존 `R010-a` 단일 소문자 child Round와 과거 Step ref는 historical compatibility 입력으로
    읽고 이동·대소문자 변경·재번호화하지 않는다. 새 생성에는 대문자 영문 suffix만 사용한다.
    Parent→direct child의 2단계 제한과 parent/child 상태·수락 권위는 유지한다.

#### 선택적 Work·Task의 생성과 책임

1. Round는 사용자 결정으로 생성한다. 기존 Round 안의 Work는 사용자 지정 또는 AI 판단으로
   생성할 수 있다. AI는 생성 후 분할 기준·이유, 각 Work의 목표·범위 및 Round·Work·Step
   관계와 실제 의존성을 안내한다. 사전 Work 생성 승인을 별도 의무로 만들지 않는다.
2. 서로 다른 결과·완료 조건·담당 범위·의존성을 독립적으로 관리할 실익이 있으면 Work로
   나눈다. Step은 확인 가능한 중간 결과를 인계하거나 다음 세션에서 재개할 지점이다.
   같은 Step의 완료 조건을 함께 입증하는 세부 항목은 Task로 둔다. Task에 독립적인
   인계 결과와 재개 지점이 생기면 새 Step으로 승격한다.
   작업량·파일 수·worker 수만으로 Work를 강제하지 않는다.
3. Work가 없으면 Round 작업서가 전체 목표·범위·완료 조건과 Step 소속을 직접 보존한다.
   Work가 있으면 해당 과제의 목표·범위·완료 조건·Step 소속을 Work section 또는 작업서에
   기록하고 Round는 전체 구성을 보존한다. 같은 Step의 논리적 소유자를 중복 지정하지 않는다.
4. Work 없는 경우에도 Round와 Step의 실행·승인·최종 정리 책임은 남는다. 이를 표현하려고
   숨은 기본 Work를 생성하지 않는다. 상태 저장 위치·전환은 관리 상태 계약을 따른다.
5. 각 local Round에서 새 Work는 W01부터, 새 Step은 S01부터 각 종류의 마지막 할당 번호 다음을
   사용한다. Work 소속과 Round 직속 Step은 한 번호열을 공유한다. W01-S01, W01-S02 다음
   W02의 첫 Step은 W02-S03이다. S39 다음은 S40이며 Work용 S 번호 대역은 없다.
   소속 표기 W02-S03의 Step 참조는 `Round/S03`이다. 새 관리형 Work W02는 `Round/w02`로
   저장한다. 실행 중 앞 단계에 Step을 삽입하면 새 번호를 부여하고 순서·실제 선행 관계를 명시한다.
   기존 ID·Step 번호·수락 이력은 보존하며 모호한 legacy 참조는 정확한 source path로 좁힌다.
6. AI는 상위 목표·범위 안에서 Work·Task 구성을 조정할 수 있지만 완료 조건을 약화하거나
   범위를 넓히지 않는다. 사용자가 명시한 구분과 충돌하면 사용자 판단을 받는다. 수락된 결과를
   삭제·재판정하거나 새 Round를 Work라는 이름으로 우회 생성하지 않는다.
7. Task는 Work 유무와 독립적으로 필요할 때만 만든다. 재개에 필요한 남은 항목·처리 결과·
   제약만 기존 Step 기록에 남기며 독립 상태·수락·필수 고유 ID·별도 파일·전수 이력을 만들지
   않는다. 사용자에게 Task 관리 의무를 부과하지 않는다. Task 목록이 없어도 Step을 수행하고
   수락할 수 있으며, 목록 완료만으로 Step의 완료 조건·검증이 충족됐다고 보지 않는다.
8. Round·Work의 전체 완료는 각 단위의 완료 조건과 명시적 gate로 검증한다. Task 또는 하위
   항목의 완료가 상위 수락을 자동 전이하지 않는다. Step의 기존 Goal unit 책임을 유지한다.

#### R025 정의와 구현 적용 경계

이 정의는 수락된 목표 계약이다. R025는 기준 정합화만 수행하며 설치된 스킬·runtime·schema와
기존 corpus를 자동 전환하지 않는다. 기존 Work node 기반 복구와 R024의 저장 wire는 후속
구현·검증·명시적 전환 전까지 유지한다. Work 없는 Round, 한 작업서의 복수 Work와 정확한
Step 소속·locator를 처리하지 못하는 runtime에 새 형식을 기계적으로 적용하지 않는다.
해당 구현 지원이 필요하면 후속 범위를 사용자에게 제시한다. 이를 위해 AI가 새 Round를
자동 생성하지 않는다. 기존 문서 이동·재번호화·전체 상태 이전은 별도 승인 범위다.

<!-- key: id=key.standard.project.std-keystone-027 refs=key.doc.work key.topic.work-round key.topic.artifact-graph key.topic.impact-review key.topic.verification key.topic.acceptance -->
### STD-KEYSTONE-027: Change Set은 artifact 변경과 impact propagation을 묶는다

Change Set(17)은 하나의 사람 의도, 결정(6), 또는 work step이 문서, capability(16), code,
config, schema, API, test artifact에 미치는 영향을 한 변경 단위로 묶는다.

1. Change Set(17)은 큰 변경이나 문서-code/config/schema/API/test 동시 영향이 있는 변경에 사용한다.
2. Change Set(17)은 `intent`, `changed_nodes`, `impact_seeds`, `required_candidates`,
   `optional_candidates`, `excluded`, `verification`, `acceptance`를 포함할 수 있다.
3. `changed_nodes`는 실제로 바뀐 artifact node(15)다.
4. `impact_seeds`는 traversal을 시작할 capability(16), API, standard, decision, code, test
   artifact다.
5. `required_candidates`는 직접 typed relation이나 강한 evidence로 반드시 검토할 대상이다.
6. `optional_candidates`는 scope와 risk에 따라 검토할 대상이다.
7. `excluded`는 현재 scope에서 수정하지 않을 artifact나 topic이다.
8. 문서에서 시작한 변경은 capability(16), API, code, test를 후보로 찾는다.
9. Code에서 시작한 변경은 capability(16), API, test, 기준서(3), 결정(6)을 후보로 찾는다.
10. Test에서 시작한 변경은 capability(16), API, code, acceptance criteria를 후보로 찾는다.
11. Candidate 발견은 수정 허가가 아니다. Main이 scope, authority, verification을 기준으로
    직접 처리하거나, 사용자 허락이 있으면 Coordinator가 후속 workflow를 조율한다.
12. Final acceptance 전에는 Change Set(17)의 acceptance 상태를 accepted로 보지 않는다.

<!-- key: id=key.standard.project.std-keystone-030 refs=key.topic.skill-contract key.topic.formal-workflow key.topic.acceptance -->
### STD-KEYSTONE-030: Main은 최종 조율과 수락 책임을 가진다

Main은 Keystone 작업의 최종 판단 지점이다. 스킬의 책임과 실제 실행자 역할은 분리한다.

1. Main은 원천 문서(2)를 읽고, 작업 방향을 판단하고, 사용자와 필요한 결정(6)을 정리한다.
2. Reader, Clarify, Author, Coordinator의 output은 Main의 판단을 돕는 입력이며 원천 문서(2)를
   대체하지 않는다.
3. Main은 작업을 스킬이나 bounded helper/subagent에게 맡길 수 있지만, 맡기기 전에 goal,
   context, 범위, 중단 조건을 분명히 해야 한다.
4. 맡겨진 역할은 받은 범위 밖으로 작업을 넓히거나 전체 작업서(4)를 재해석하지 않는다.
5. Report, review, verification, acceptance가 이어지는 formal workflow를 위임하고 사용자가
   허락하면 Coordinator가 조율한다.
6. 작업 결과의 최종 수락은 Main이 한다. `STD-KEYSTONE-007`의 User Decision이 필요한
   경우에만 사용자 판단을 먼저 받는다.
7. Main은 [Discuss의 선택 기준](skills/discuss/key-standard-discuss.md#talk와-discussion의-선택)에 따라
   허용된 범위에서 Talk를 자율적으로 활용할 수 있다. 새 Discussion을 개설하거나 Talk를 전환하려면
   사용자의 명시적 허락이 필요하다. 두 방식 모두 기존 위임·접근·비용 한도를 지킨다.

<!-- key: id=key.standard.project.std-keystone-031 refs=key.topic.skill-contract -->
### STD-KEYSTONE-031: Main agent는 supervisor다

Main agent는 context를 보존하고 supervisor로 동작해야 한다.

1. Goal을 복구한다.
2. 필요한 문서만 읽는다.
3. Assignment를 준비한다.
4. 필요한 경우 Coordinator를 통해 bounded worker에게 작업을 routing한다.
5. Report나 작업 결과를 받는다.
6. Repair를 결정한다.
7. Final acceptance decision을 내린다.

<!-- key: id=key.standard.project.std-keystone-032 refs=key.topic.skill-contract key.topic.formal-workflow key.role.subagent key.standard.subagent -->
### STD-KEYSTONE-032: 위임된 실행자는 bounded worker assignment로 제한한다

Main은 작고 명확한 작업을 직접 수행할 수 있다. Helper 또는 subagent에게 위임할 때는
bounded worker assignment(19)를 사용한다. Purpose preset, authority, injected skill contract,
report status, 공통 금지는 `standards/subagents/key-standard-subagents.md`를 따른다.

1. Main, Author, Coordinator는 ad hoc runtime role을 만들지 않는다.
2. Role은 worker 종류가 아니라 assignment의 purpose hint다.
3. 실제 경계는 authority, scope, forbidden changes, injected skill contract, stop condition,
   report contract가 정한다.
4. 필요한 purpose preset이나 authority가 기준서에 없으면 subagent 기준서를 먼저 수정하거나
   main/user 결정(6)을 받는다.
5. 모든 helper/subagent/worker는 받은 Goal 밖으로 scope를 넓히거나 추가 subagent를 생성하지
   않는다.
6. Worker output은 원천 문서(2), 기준서(3), 작업서(4), Main acceptance를 대체하지 않는다.

<!-- key: id=key.standard.project.std-keystone-033 refs=key.topic.document-system key.topic.skill-contract -->
### STD-KEYSTONE-033: 작업서는 Coordinator가 바로 실행 계획을 세울 수 있게 쓴다

작업서(4)의 각 step은 Coordinator가 바로 실행 계획으로 바꿀 수 있을 만큼 분명해야 한다.
즉 작업서를 읽으면 다음 질문에 답할 수 있어야 한다.

1. 지금 해야 하는 일은 무엇인가?
2. 그 일을 하려면 어떤 기준서와 작업서를 읽어야 하는가?
3. 작업자에게 맡긴다면 어디까지 맡길 수 있고, 어디부터는 맡기면 안 되는가?
4. 검토자는 무엇을 중점적으로 확인해야 하는가?
5. 어떤 상황이 오면 작업을 멈추고 main이나 사용자에게 물어야 하는가?
6. 완료 후 무엇으로 제대로 끝났는지 확인할 수 있는가?

<!-- key: id=key.standard.project.std-keystone-040 refs=key.topic.skill-contract key.doc.source key.role.reader key.boundary.read-only -->
### STD-KEYSTONE-040: Reader는 read-only context brief preparation을 담당한다

`keystone-reader`는 read-only로 원천 문서(2)를 읽어 project orientation, document navigation,
work preparation, context brief 생성을 지원한다. Reader는 아티팩트 그래프(14)가 필요한지를
판단할 수 있지만, 깊은 artifact impact/stale/gap 해석은 `keystone-linker`로 넘긴다. Reader는
원천 문서(2), code, config, 진행 기록(5), 결정(6)을 수정하지 않는다.

초기 orientation은 progressive context loading을 따른다. Reader는 설정된 document root(1)와
최소 초기화 상태를 확인한 뒤 `key-context-map.md`, accepted top-level 프로젝트 기준서(3) 전체를
순서대로 읽는다. Child 기준서는 프로젝트 목적, 범위, 문서 구조 또는 권위 해석에 구체적인 공백이
있을 때만 관련 index를 따라 제한적으로 읽는다. 그 결과로 목적, 범위, 문서 구조, 권위와 중요한
미해결 사항을 담은 간결한 project brief를 먼저 만들고, 그 다음 canonical Work State를 결합한다.

선택 가능한 Round가 없으면 빈 상태와 열려 있는 Discussion을 안내하고 상세 Work 문서나 Linker를 확장하지
않는다. 하나 이상이면 해당 parent·child Round를 안내하되 하나뿐이어도 자동으로
세션 focus를 선택하지 않는다. 사용자가 기존 Round 수행을 명시하거나 자유로운 검토·조사·확인
범위를 제시한 뒤에만 그 문맥으로 진행한다. 선택된 Work를 준비할 때는 Work Order, Progress, 적용
기준서와 feature 문서를 먼저 읽는다. Artifact context, owner/ref, 구현·테스트 후보가 실제로 필요할
때만 선택된 Work 또는 문서 ID를 anchor로 `keystone-linker`에 bounded handoff한다.

Reader의 mode, workflow, output field, stop condition의 상세 계약은
`skills/reader/key-standard-reader.md`를 따른다.

초기화 전에는 Main이 일반 repository 조사 능력으로 code, README와 설정을 읽는다. 이 조사를
Reader의 선행 책임이나 Keystone 전용 절차로 강제하지 않는다. Keystone 문서가 존재할 때
Reader가 그 문서를 바탕으로 더 나은 navigation과 work recovery를 제공한다.

<!-- key: id=key.standard.project.std-keystone-041 refs=key.topic.skill-contract key.doc.source key.topic.user-decision -->
### STD-KEYSTONE-041: Clarify는 실제 User Decision을 한 topic씩 다룬다

`keystone-clarify`는 topic-scoped high-impact 결정(6)을 수집하고, 수락된 decision summary와
edit plan을 바탕으로 `keystone-author`가 관련 원천 문서(2)를 업데이트할 수 있게 준비한다.
상세 계약은 `skills/clarify/key-standard-clarify.md`를 따른다.

1. 안전한 기본값, 명시된 우선순위, repository evidence로 정할 수 있는 사항은 질문하지 않는다.
2. 질문이 필요하면 한 번에 하나의 실제 결정 topic만 다룬다.
3. 결정이 충분하면 호출자에게 결과를 반환하고 중단한 Init 또는 Author 흐름을 resume한다.
4. 특정 호스트의 내부 실행 mode나 질문 UI를 Clarify 계약으로 만들지 않는다.

<!-- key: id=key.standard.project.std-keystone-042 refs=key.topic.skill-contract key.doc.source -->
### STD-KEYSTONE-042: Author는 승인된 원천 문서(2) 작성을 담당한다

`keystone-author`는 수락된 요청과 결정(6)을 바탕으로 기준서(3), 작업서(4), 진행 기록(5),
결정(6) 기록, Change Set(17)을 만들거나 수정한다. 문서 수정 기준, 승인 범위, 영향 문서,
키메타/index/progress 반영 범위는 Author가 소유한다. code/config/schema/API/test impact candidate의
깊은 탐색은 `keystone-linker` report를 입력으로 사용한다. 상세 계약은
`skills/author/key-standard-author.md`를 따른다.

1. Creation: 새 기준서, 작업서, 진행 기록, 결정 기록, index를 만든다.
2. Revision: 승인된 범위 안에서 기존 원천 문서(2)를 수정한다.
3. Clarify result 적용: 수락된 decision summary와 edit plan을 관련 원천 문서에 반영한다.
4. Author Edit Contract: 큰 문서 수정은 대상, 범위, 영향 문서, 검증 기준을 먼저 정리한다.
5. Bounded doc helper: 승인 범위가 명확하면 `investigate` 또는 `document_edit` worker 도움을
   받을 수 있으며, purpose preset과 authority는 subagent 기준서를 따른다. 실행 isolation과
   concurrency 전략은 사용자 지시, 주입된 skill, host 환경에 맡긴다.
6. Change Set: 큰 문서 변경, code/config/schema/API/test 영향이 있는 문서 변경, 여러 artifact에 걸친 변경은
   추적 가능한 Change Set(17)으로 정리한다.
7. Impact candidates: 문서 변경이 capability(16), code, config, schema, API, test artifact에 영향을 줄 수
   있으면 Linker report나 impact seed로 남긴다. 실제 code 수정은 Main direct로 처리하거나
   위임 허락이 있으면 Coordinator로 넘긴다.
8. Progress update: main acceptance 전에는 accepted 또는 complete로 표시하지 않는다.
9. Initialization: `uninitialized` 또는 `partial`이면 Init handoff 후 원래 Author 요청으로
   resume한다.

<!-- key: id=key.standard.project.std-keystone-043 refs=key.topic.skill-contract key.contract.output key.contract.report key.role.coordinator -->
### STD-KEYSTONE-043: Coordinator는 bounded worker assignment broker다

`keystone-coordinator`는 작업서(4)의 Goal unit, Reader context brief, Linker report,
Author가 작성한 Change Set(17)을 바탕으로 worker assignment(19)를 만들고, worker report(20)를
Keystone workflow로 회수하는 bounded assignment broker다. 코드 작업은 대표적인 실행 작업이지만,
Coordinator는 코딩 방법론 자체를 독점하지 않는다. 외부 코딩 스킬(12)은 Coordinator를
대체하지 않고 injected skill contract로 주입한다. 상세 계약은
`skills/coordinator/key-standard-coordinator.md`를 따른다.

1. Assignment: Current Step Brief, Context Pack, handoff boundary, reviewer focus를 준비한다.
2. Worker assignment: bounded worker가 수행할 goal, intent, artifact context, allowed scope,
   forbidden changes, injected skill contract, verification, return report contract를 만든다.
3. Purpose routing: 목적에 맞는 purpose preset, authority, injected skill contract를 고른다.
4. Worker report handling: report status를 progress status와 분리해 처리한다.
5. Review/verification: Linker report, worker report, 기준서-led verification을 기준으로
   review와 verification을 조율한다.
6. Permission: work scope마다 사용자 허락을 받는다. 직접 Coordinator 호출은 해당 요청 범위의
   허락이며, 같은 범위의 assignment/review/repair에서 반복하지 않는다.
7. Execution strategy: worktree, branch, workspace, concurrency는 Keystone이 강제하지 않는다.
   주입된 skill이나 host가 자기 계약으로 선택할 수 있다.
8. Acceptance: main acceptance 조건을 만족한 뒤에만 진행 기록(5)을 accepted로 바꿀 수 있다.

<!-- key: id=key.standard.project.std-keystone-044 refs=key.topic.skill-contract key.topic.artifact-graph key.role.linker -->
### STD-KEYSTONE-044: Linker는 artifact relation과 impact/stale/gap 후보를 해석한다

`keystone-linker`는 Artifact Graph의 canonical mutation decision owner다. Linker는 source를 read-only로
원천 문서(2), 결정(6), 작업서(4), 키메타(9), 코드 앵커(18), repository evidence를 함께 사용해
문서가 만들거나 통제하는 output artifact와 그 영향 후보를 탐색한다. Output artifact는
skill source, code, config, schema, API, test, generated file, 문서 산출물 같은 surface를 가질
수 있지만, Linker의 1차 관심사는 `문서/결정/작업서 -> 산출물` 관계다. Linker는 artifact
graph의 해석·후보 보고와 exact canonical mutation 결정을 소유하지만 원천 문서(2)나 산출물을
직접 수정하지 않는다. Surface owner attestation과 baseline 검증 없이는 mutation을 적용하거나
`verified`로 판정하지 않는다.

1. Artifact discovery: 현재 요청과 관련된 capability와 output artifact 후보를 찾는다.
2. Impact analysis: 문서, 결정(6), 작업서(4), output artifact diff가 다른 artifact에 줄 영향
   후보를 등급화한다.
3. Stale/gap review: locator, relation, metadata gap, semantic mismatch 후보를 보고한다.
4. Worker assignment seed: Coordinator가 worker assignment(19)를 만들 수 있게 artifact context와
   reuse/test/stale/gap 후보를 정리한다.
5. Handoff: 문서 metadata 수정은 Author에게, output artifact 수정은 Main direct 또는 사용자
   허락을 받은 Coordinator로 넘긴다.
6. Invocation: Linker는 source-write authority가 없으므로 Main이 필요하다고 판단하면 별도 사용자 승인 없이
   사용할 수 있다. Graph evidence가 적으면 확인 가능한 범위와 gap을 fail-soft로 보고한다.

<!-- key: id=key.standard.project.std-keystone-045 refs=key.topic.skill-contract key.contract.output key.topic.external-assist -->
### STD-KEYSTONE-045: 사용자 응답과 structured payload는 분리한다

Keystone skill output은 사람이 읽는 기본 응답과 agent-facing structured payload를 구분한다.

1. 기본 사용자 응답은 결론, 핵심 근거, 주요 risk, 다음 행동, 주요 출처를 짧게 보여준다.
2. `reader_output`, `clarify_result`, `author_patch_report`, `linker_report`,
   `worker_assignment`, `worker_report`, `worker_report_review`, `keystone_routing_decision`,
   `main_direct_change_report` 같은 structured payload는 handoff, audit, debugging,
   verification evidence를 위한 agent-facing contract다.
3. Structured payload는 사용자가 요청했거나, 다른 Keystone skill 또는 Main이 handoff input으로
   필요로 하거나, audit/debug 목적으로 필요할 때만 전체를 노출한다.
4. Payload Disclosure Gate: 기본 사용자 응답을 만들기 전에 다음 질문을 확인한다.
   - 사용자가 full payload를 명시적으로 요청했는가?
   - handoff, audit, debugging, verification evidence에 원문 payload가 실제로 필요한가?
   - 원문 payload가 필요하다면 그 이유를 사용자 응답 또는 handoff context에 짧게 밝혔는가?
   - 위 조건이 아니면 `*_output`, `*_result`, `*_report`, `worker_assignment`,
     `keystone_routing_decision` 원문을 fenced block이나 YAML block으로 노출하지 않았는가?
5. 기본 사용자 응답은 structured payload의 semantic content에서 파생되어야 하며, 별도 판단으로
   risk, recommended next action, source authority, acceptance status를 바꾸지 않는다.
6. 사용자 응답이 후보나 risk를 줄여 보여줄 때는 required item을 조용히 제거하지 않고 요약
   count, 대표 항목, full payload availability를 남긴다.
7. 기본 사용자 응답은 structured payload 원문 대신 변경 또는 판단 요약, 대상 파일이나 후보 수,
   검증 결과 요약, 남은 risk, 다음 행동, 주요 출처를 보여준다. Full payload는 요청 시 제공할 수
   있음을 필요한 경우 한 문장으로만 남긴다.
8. Optional presentation/helper skill인 `keystone-viewer`는 structured payload를 audience와
   detail level에 맞게 렌더링할 수 있지만 core runtime dependency가 아니며, 의미 판단,
   source authority, handoff payload, acceptance status를 바꾸지 않는다.
9. `keystone-viewer` 또는 동등한 presentation layer는 필요할 때만 사용한다. 모든 Keystone
   output이 반드시 viewer를 통과해야 하는 mandatory filter chain으로 만들지 않는다.

<!-- key: id=key.standard.project.std-keystone-046 refs=key.topic.skill-contract key.topic.work-execution key.topic.skill-source key.contract.report -->
### STD-KEYSTONE-046: Routing은 필요한 경계에서만 명시적으로 기록한다

Main은 요청의 target surface와 적절한 실행 주체를 판단하지만, 모든 작은 변경에 별도 routing
문서나 사용자 질문을 요구하지 않는다.

1. `source_document`: `00_docs/**` 원천 문서는 Author가 담당한다.
2. `skill_source`: `skills/keystone-*/SKILL.md`는 이번 저장소의 구현 산출물이며 작은 변경은
   Main direct로 처리할 수 있다.
3. `repository_source`: code, config, schema, API, test, generated/codegen source는 작은 범위가
   명확하면 Main direct로 처리할 수 있다.
4. `mixed`: 복수 surface나 권한 경계가 있으면 phase를 분리하거나 routing을 명시적으로 기록한다.
5. High-impact 프로젝트 결정이 필요하면 Clarify, graph 해석이 필요하면 Linker를 사용한다.
6. Coordinator는 위임, 여러 작업자, formal review/verification처럼 coordination이 실제로
   필요하고 사용자가 해당 work scope를 허락한 경우에만 사용한다.
7. 명시적인 사용자 요청으로 lane과 scope가 충분히 정해졌으면 routing 자체를 Clarify topic이나
   추가 승인 질문으로 만들지 않는다.
8. `keystone_routing_decision`, `main_direct_change_report`, lane별 report는 handoff, audit,
   debugging, verification에 실제 필요할 때만 내부 structured payload로 남긴다.
9. Structured payload를 남겨도 `STD-KEYSTONE-045`에 따라 기본 사용자 응답에는 원문을 노출하지
   않고 선택한 주체, 범위, 검증과 residual risk만 요약한다.
10. 특정 skill 기준서를 읽은 것만으로 해당 skill을 실행했다고 보지 않는다.

<!-- key: id=key.standard.project.std-keystone-050 refs=key.topic.document-system key.doc.source key.topic.initialization -->
### STD-KEYSTONE-050: Init은 config와 R000으로 프로젝트 기반을 만든다

이 규칙은 완성된 Keystone 스킬을 사용하는 target project에서의 동작을 설명한다. 이 구현
저장소는 fixture 또는 test step이 명시적으로 요구하지 않는 한 `.keystone/config.yaml`이
필요하지 않다.

Target project에서 Init은 다음을 다룬다.

1. document root
2. 기준서(3)와 작업서(4) tracking policy
3. 파생 에이전트 문서(8) tracking policy
4. Keystone output language policy
5. setup storage location
6. R000 Project Foundation과 원래 요청의 resume context

기본 shared config 예시는 다음과 같다.

```yaml
version: 1
document_root: 00_docs
source_docs_tracking_policy: track_standards_and_works
derived_agent_docs_tracking_policy: ignore
output_language_policy: dominant_conversation_language
```

Init은 고정 scaffold와 R000 template, 아래 프로젝트 진입 안내를 직접 만들고, 프로젝트 의미를 담은 기준서는
Author가 작성한다. 상태 탐지, write authority와 `ready` 판정은
`standards/bootstrap/key-standard-bootstrap.md`와
`standards/skills/init/key-standard-init.md`를 따른다.

1. Init은 호출한 도구에 따라 프로젝트 루트에서 지침 파일 하나만 관리한다. Codex는
   `AGENTS.md`, Claude Code는 `CLAUDE.md`를 사용한다. 다른 도구의 파일은 생성·수정·삭제하지 않는다.
   두 도구는 문서 루트 해석과 안내 생성 로직을 공유한다. 신규 초기화 시 해당 파일의 Keystone
   관리 구역에 실제 문서 루트와 진입점, 관련 기준 확인, 외부 계획 채택 시 연결, 변경 의미 반영,
   완료·재개 책임을 안내한다.
   초기화 요청 범위에서 변경 내용을 알리고 적용하며 같은 범위의 동의를 반복 요청하지 않는다.
2. 기존 ready 프로젝트에서 Init을 단독 호출하면 현재 설정을 표시하며 같은 관리 구역을 설치본과 맞춘다.
   명시적 안내 적용·갱신도 같은 범위로 제한한다. 일치하면 기존 설정 메뉴만 표시하고, 명시적 설정 조회와
   일반 Reader 조회는 파일을 보존한다.
3. 기존 사용자 지침과 구역 밖 내용을 보존하고 재실행해도 중복되지 않아야 한다.
   모호한 구역·기존 지침 충돌은 덮어쓰지 않는다. 세부 쓰기 계약은 Init 기준을 따른다.
4. 안내는 프로젝트 이해·변경·복구에 필요한 관련 문서만 연결한다. 일반 질문의 전수 읽기나
   외부 스킬 자동 실행을 강제하지 않으며 상세 정책을 지침 파일에 복제하지 않는다.
5. 지침 파일 작성과 실제 호스트 적용을 구분한다. 미로딩·미검증을 성공으로 보고하지 않고
   다른 호스트 파일·전역 설정·hook을 자동 추가하지 않는다. 기존 foundation의 ready 여부와
   안내의 적용·실증 상태는 별도로 보고한다.

<!-- key: id=key.standard.project.std-keystone-051 refs=key.doc.source key.topic.document-system -->
### STD-KEYSTONE-051: 원천 문서(2) tracking policy는 명시적이다

Target project는 기준서, 작업서, Context Map과 결정 기록의 tracking policy를 명시한다.
Keystone의 기본 정책은 작업 복구에 필요한 공유 원천 문서를 소유 저장소에서 추적하는 것이다.
외부 기준서의 상위 프로젝트 중복 추적 제외는 STD-KEYSTONE-065를 따른다.

1. 파생 에이전트 문서(8)는 명시 필요 전까지 source tracking 대상에 포함하지 않는다.
2. `.keystone/config.yaml`은 shared project policy이며 기본적으로 source tracking 대상이다.
3. `.keystone/config.local.yaml`은 local/private override이며 기본적으로 source tracking 대상에
   포함하지 않는다.
4. 민감한 내용은 쓰기, track, publish, derive 전에 사용자 확인이 필요하다.
5. 프로젝트 정책이 기본 tracking을 바꾸더라도 기준서와 현재 작업을 복구할 권위 위치는
   명확해야 한다.

<!-- key: id=key.standard.project.std-keystone-052 refs=key.topic.document-system -->
### STD-KEYSTONE-052: Output language policy는 Keystone artifact에만 적용한다

1. Target project는 Keystone output language policy를 project setting으로 선택한다.
2. 이 구현 저장소의 원천 문서(2) 작성과 검토는 한국어를 기본으로 한다.
3. 파일 경로, 설정 key, schema value, status value, skill name, step ID, decision ID,
   standard ID처럼 기계적으로 참조되는 literal은 영어 또는 기존 값을 유지한다.
4. Output language policy는 관련 없는 task, code comment, change summary, README,
   external tool, non-Keystone skill에는 적용하지 않는다.

<!-- key: id=key.standard.project.std-keystone-053 refs=key.topic.skill-contract -->
### STD-KEYSTONE-053: Skill source는 저장소에서 구현한다

이 저장소는 여섯 개 Keystone 스킬 계약의 개발 원천이다.

1. Reader skill: `skills/keystone-reader`
2. Author skill: `skills/keystone-author`
3. Clarify skill: `skills/keystone-clarify`
4. Linker skill: `skills/keystone-linker`
5. Coordinator skill: `skills/keystone-coordinator`
6. Init skill: 후속 R002 구현에서 `skills/keystone-init`으로 추가한다.

현재 다섯 skill source는 R001 산출 이력이며 R002 runtime independence 계약과 일치하도록 후속
구현해야 한다. 이번 기준서 개편에서는 `skills/**`를 수정하지 않는다. 초기 배포 형태는
repo-local skill source이며, publish/install은 별도 요청이 있을 때만 다룬다.

<!-- key: id=key.standard.project.expected-behavior refs=key.doc.source key.topic.document-system key.topic.skill-contract key.topic.bootstrap -->
## 기대 동작

1. Project initialization
   - Init은 새 프로젝트에 R000과 고정 scaffold를 만들고 Author가 프로젝트 기준서를 작성할
     수 있게 한다.
   - 초기화 전 repository 조사는 Main의 일반 능력에 맡기며 Reader를 선행 조건으로 요구하지
     않는다.
2. Project orientation
   - Reader는 document root와 최소 초기화 상태, `key-context-map.md`, accepted top-level 프로젝트
     기준서(3)를 순서대로 읽고 필요한 child 기준서만 제한적으로 확장한다.
   - 목적, 범위, 문서 구조, 권위와 중요한 미해결 사항을 담은 project brief를 만든 뒤 canonical
     Work State와 결합해 active parent Round와 current Step을 복구한다.
3. Document reading
   - Reader는 선택된 Work의 Work Order, Progress, 적용 기준서와 feature 문서를 먼저 읽고,
     관련 없는 하위 기준서를 불러오지 않으며, 필요한 context brief를 만든다.
   - 초기 orientation에서는 Linker를 기본 호출하지 않는다. Artifact context가 필요한 selected
     Work 또는 명시적 graph audit 범위에서만 bounded Linker 탐색을 사용한다.
4. Document authoring
   - Author는 승인된 범위 안에서 원천 문서(2)와 Change Set(17)을 작성하거나 수정한다.
5. Clarification
   - Clarify는 high-impact decision topic을 하나씩 정리하고 Author 적용 계획을 만든다.
6. Artifact linking
   - Linker는 문서, capability(16), code, config, schema, API, test artifact의 영향 후보,
     stale 후보, metadata gap 후보를 read-only로 보고한다.
7. Work execution
   - Coordinator는 작업서 step과 Linker report를 worker assignment(19)로 만들고 worker
     report(20)를 Keystone workflow로 회수한다. Work scope별 사용자 허락이 있을 때만
     Coordinator를 사용한다.
8. Supporting workflow
   - 외부 보조 스킬(12)은 명시적 supporting workflow로만 사용할 수 있다.
   - Optional `keystone-viewer` 같은 presentation/helper skill은 structured payload를
     사용자-facing view로 렌더링할 수 있지만 core skill의 의미 판단이나 handoff contract를
     대체하지 않는다.
9. Bootstrap verification
   - 현재 Keystone 원천 문서(2)는 부트스트랩 기준 corpus(10)로 사용되며, R002 Skill Runtime
     Implementation과 아홉 통합 시나리오에서 구현된 스킬이 같은 문서 모델을 재생산하거나
     유지할 수 있는지 검증한다.

<!-- key: id=key.standard.project.forbidden-without-approval refs=key.doc.source key.topic.document-system key.topic.skill-contract -->
## User Decision 없이 금지되는 변경

1. Keystone 스킬 시스템 goal의 의미 변경
2. 여섯 개 Keystone 스킬 계약을 사용자 결정 없이 합치기
3. Prototype skill을 최종 runtime dependency로 취급하기
4. 완료되지 않은 high-impact clarification topic을 근거로 원천 문서(2) 수정하기
5. 위임 범위 밖에서 document root, active work round, active work tree 변경하기
6. common/global instruction file에 Keystone setup result 쓰기
7. 민감한 원천 문서(2)를 승인 없이 track, publish, derive하기
8. Keystone output language가 관련 없는 작업을 override하게 하기
9. 사용자 허락 없이 Coordinator나 위임용 외부 보조 스킬(12)을 호출하기
10. 파생 에이전트 문서(8)를 원천 문서로 취급하기
11. Main acceptance 전에 work를 accepted 또는 complete로 표시하기
12. 승인 없이 API contract, schema, auth/security, generated/codegen, shared architecture로
    scope 확장하기

<!-- key: id=key.standard.project.escalation-conditions refs=key.doc.source key.topic.document-system key.topic.skill-contract -->
## Escalation 조건

1. 원천 문서(2)가 현재 사용자 방향과 충돌한다.
2. 여섯 스킬 사이 경계가 불명확하다.
3. high-impact clarification topic을 확신 있게 해결할 수 없다.
4. document root, tracking policy, output language policy를 안전하게 추론할 수 없다.
5. work unit을 reviewable output이 있는 명확한 goal로 배정할 수 없다.
6. 문서 변경의 impact 범위가 불명확하다.
7. high-risk implementation이 필요하다.
8. active/실행 가능 Step, completion criteria, applicable standard를 복구할 수 없다.
9. 기존 사용자 또는 다른 agent 변경을 덮어쓸 risk가 있다.
10. verification을 실행할 수 없거나 실패 원인이 불명확하다.

<!-- key: id=key.standard.project.std-keystone-054 refs=key.topic.artifact-graph key.topic.work-sequence key.topic.work-recovery key.topic.verification -->
### STD-KEYSTONE-054: Dependency 의미 관계와 work gate를 분리한다

1. `key.relations.depends_on`은 source artifact/work가 target artifact/work에 의미적으로 의존함을
   나타내는 source -> target typed relation이며 자동 status mutation이나 scheduling 명령이 아니다.
2. `work_gates`는 dependency target의 조건이 source의 어느 step 또는 work completion에
   적용되는지 표현하는 execution contract다.
3. Project가 별도 accepted exception을 정의하지 않으면 required gate는 target의
   `work_status: complete`와 `approval.state: accepted`를 모두 요구한다.
4. Legacy work-level `depends_on`에 명시적 gate가 없으면 source 시작을 차단하지 않고
   work completion gate 후보로 해석한다.
5. Dependency 판정은 `satisfied`, `waiting`, `unresolvable`, `invalid`, `unknown`을 사용하고
   lifecycle, approval, work status와 분리한다.
6. Structured metadata과 legacy HTML이 함께 있으면 structured metadata를 우선하고 충돌을 보고한다.
7. Missing target, duplicate, self-reference, invalid step은 `invalid` 또는 `unresolvable`로 분리하고
   dependency만으로 work status를 바꾸거나 worker를 자동 할당·취소하지 않는다.
8. Step gate cycle은 work node만이 아니라 source/target step과 completion event를 펼친
   expanded event graph에서 판정해 false cycle을 피한다.
9. 상세 schema, cancelled/superseded target과 compatibility 판정은 Artifact Graph 기준서를 따른다.

<!-- key: id=key.standard.project.std-keystone-055 refs=key.topic.acceptance key.topic.progress-update key.topic.verification key.topic.work-recovery -->
### STD-KEYSTONE-055: Acceptance finalization은 기존 상태 체계를 보강한다

1. 실행 완료는 `work_status: complete`, Main acceptance는 `approval.state: accepted`로 서로
   독립적으로 기록한다. `accepted`를 work execution status로 사용하지 않는다.
2. Finalization은 새 progress/work/lifecycle/approval 상태가 아니라 기존 Progress 또는 Change Set의
   `finalization.state: pending | in_progress | complete | waived` 하위 상태다.
3. 현재 Step 수용 후 해당 Step과 상태를 집계·노출하는 Work, Round, root index, Context Map을
   평가한다. 상위 소유자는 자체 완료 조건을 충족할 때만 상태를 전이한다.
4. 형제·미래 Step은 선작업이 있어도 상태를 바꾸지 않고 `early_work`만 기록한다.
5. `active_steps`는 0개 이상의 동등한 Step 참조를 허용하며 상태를 복제하지 않는다.
6. Author는 기존 Impact, Change Set과 Linker evidence로 영향 후보를 계산하고 각 후보에
   `updated`, `no_change`, `historical`, `out_of_scope`, `clarification_required`,
   `integration_gate` disposition과 근거를 남긴다.
7. Required finalization이 complete가 아니면 동일 work의 다음 implement 상태 전이를 차단하지만
   다른 work와 read-only 조사에는 자동 확장하지 않는다.
8. Validator는 Author package의 bundled diagnostic script이며 기계적 정합성만 검사한다.
   문서 수정, 의미 판단, acceptance와 finalization 완료 전이를 수행하지 않는다.

<!-- key: id=key.standard.project.std-keystone-056 refs=key.topic.artifact-graph key.topic.finalization key.topic.verification key.role.linker key.role.author key.role.coordinator -->
### STD-KEYSTONE-056: Graph synchronization은 acceptance finalization을 additive하게 확장한다

1. 단일 source surface 안에서 끝나는 ID/ref 또는 metadata 변경은 해당 surface owner가 직접
   갱신하고 Linker가 파생 index를 refresh한다. 둘 이상의 source surface를 함께 정합화해야
   할 때만 현재 Progress 또는 Change Set에 `graph_sync.required: true`와 disposition을 기록하고
   synchronization transaction을 시작한다.
2. Disposition은 최소 `required | not_applicable | deferred`를 사용한다. `not_applicable`과
   `deferred`에는 근거가 필요하며 required transaction은 `verified` evidence가 있어야
   finalization을 `complete`로 만들 수 있다.
3. Verified evidence는 transaction ID, attestation 결과, baseline digest 확인, 모든 required
   surface apply 결과, Linker reconstruction 결과와 mechanical validator 결과를 가리킨다.
4. Required graph sync가 미완료여도 이미 이루어진 Main acceptance를 취소하거나 기존 work
   status를 되돌리지 않는다. 다만 동일 acceptance의 finalization `complete` 전이는 차단한다.
5. 이 확장은 R004의 accepted 문서·진행 기록을 소급 수정하지 않고 이후 finalization runtime에
   additive하게 적용한다.

<!-- key: id=key.standard.project.std-keystone-057 refs=key.topic.artifact-graph key.topic.keystone-metadata key.topic.work-recovery -->
### STD-KEYSTONE-057: Source-owned owner/ref index를 기본 탐색 계약으로 사용한다

1. 독립적으로 참조하거나 변경할 의미가 있는 standard, code, config, schema, test artifact는
   stable `key.id`를 정확히 한 source owner에 선언한다. 다른 source는 같은 ID를 소유하지 않고
   `key.refs` 또는 안전한 language anchor의 `refs`로 참조한다.
2. Owner/ref index는 source path와 locator를 모은 재생성 가능한 외부 파생물이며 source of truth,
   acceptance evidence 또는 별도 중앙 registry가 아니다.
3. Typed relation은 multi-hop 탐색, semantic role, dependency, verification evidence 또는 reuse
   분석이 필요한 경우에만 선언한다. 단순 직접 탐색은 owner/ref index로 충족한다.
4. Declared metadata는 source가 소유하고 effective metadata는 document -> section -> item
   순서로 파생한다. `document_lifecycle`, `governed_by`, source authority와 approval은 상속할 수
   있지만 `id`, `supersedes`와 일반 typed relation은 상속하지 않는다. Effective `governed_by`는
   부모 effective set과 자식 declared set의 ordered union이며 자식의 새 governing target은 제약
   추가로 해석한다. 자식은 부모 source authority나 approval을 확대할 수 없다.

<!-- key: id=key.standard.project.std-keystone-058 refs=key.topic.progress-update key.topic.acceptance key.topic.work-sequence -->
### STD-KEYSTONE-058: 실행, 승인과 dependency 상태 namespace를 분리한다

1. 문서 상태는 `document_lifecycle`, 작업 실행 상태는 `work_status`, 승인은 `approval.state`로
   기록하고 initialization, context readiness, transaction, finalization, verification 상태와
   혼용하지 않는다.
2. 기본 required dependency gate는 target의 `work_status: complete`와
   `approval.state: accepted`를 모두 요구한다. 두 조건 중 하나만 충족하면 `waiting`이다.
3. `cancelled`와 `superseded`는 execution terminal state일 수 있지만 dependency 충족으로
   간주하지 않는다. 별도 accepted exception이 있을 때만 optional/alternative gate로 처리한다.

<!-- key: id=key.standard.project.std-keystone-059 refs=key.role.reader key.role.linker key.topic.work-recovery key.boundary.read-only -->
### STD-KEYSTONE-059: Reader context readiness와 permissionless Linker를 내부 관리 경계로 둔다

1. 사용자가 세션 시작에 Reader를 명시 호출하면 Reader는 document root와 최소 초기화 상태,
   Context Map, accepted top-level 프로젝트 기준서(3) 순서로 project brief를 만든 뒤 canonical
   Work State를 결합한다. 초기 orientation만으로 Linker를 기본 호출하지 않는다.
2. 선택된 Work를 계획할 때는 Work Order, Progress, 적용 기준서와 feature 문서를 먼저 읽는다.
   Artifact context, owner/ref, 구현·테스트 후보가 필요한 경우에만 Work 또는 문서 ID를 anchor로
   permissionless Linker의 bounded docs/repository scope를 요청한다. Full graph는 명시적 graph
   audit, release verification 또는 scope conflict 조사에만 사용한다.
3. Reader는 source read-only다. Source-write authority가 없는 Linker는 별도 사용자나 Coordinator
   허락 없이 해당 bounded scope의 scan, external index/cache refresh, graph interpretation과
   validation을 수행할 수 있다. Source 수정, scope 확장, worker 생성, 의미 결정과 acceptance는
   금지한다.
4. Repository source scan은 code/artifact context가 실제로 필요한 때 lazy하게 수행한다. Bounded
   탐색에서 연결된 구현을 찾지 못하면 `구현 확인 불가` 또는 `미구현 가능`으로 보고한다. Code
   candidate가 존재하지만 문서 relation만 없을 때에만 metadata gap 후보로 분류한다.
5. Cache 실패나 miss는 source 직접 탐색으로 fail-soft fallback하며 사용자 작업을 막지 않는다.
   Freshness token은 worktree identity, discovery scope의 path set과 각 source raw-byte digest를
   포함한다. Git HEAD, mtime 또는 cache timestamp만으로 fresh를 선언하지 않는다.
6. Reader -> Linker와 Linker -> Reader handoff는 serialized recursion guard를 전달한다. 호출된
   lane은 initiating lane을 다시 호출하지 않는다.

<!-- key: id=key.standard.project.std-keystone-060 kind=claim refs=key.role.clarify key.role.author key.topic.question-flow key.topic.document-authoring key.topic.work-recovery -->
### STD-KEYSTONE-060: Clarification log는 대주제별 기억 복구용 작업 attachment다

1. 정책·범위·문서 권위 등 중요한 결정이나 후속 작업의 근거를 보존해야 하는 질답은 최초
   시작 시, 첫 질문을 제시하기 전에 명확화 로그(21)를 생성한다. 질문 개수나 그룹 완료 여부로
   기록을 미루지 않는다. 중요성이 낮고 후속 근거가 필요 없는 일반 질답은 문서 없이 진행하며
   Clarify를 강제하지 않는다. 중요해진 시점부터 필요한 기존 맥락만 보존하고 기록을 시작한다.
   Round 또는 Work 작업서가 존재하거나 함께 생성되는 경우 그 위치를 사용한다. 연결할 작업서나
   별도로 승인된 기록 위치가 없으면 caller에 기록 위치·권한 미해결을 반환한다. 자동으로 위치를
   만들거나 기록 없는 중요 질답으로 우회하지 않으며 로그 자체를 위해 Work를 만들지 않는다.
2. 파일은 그룹별이 아니라 대주제별로 하나만 만들며 해당 작업서가 있는 위치 아래
   `clarify/{YYYYMMDDTHHmmssZ}-{topic-slug}.md`에 둔다. Timestamp는 UTC, topic slug는 lower-case
   kebab-case를 사용한다. 이 파일은 원천 문서가 아니므로 key prefix(11)를 붙이지 않는다.
3. 파일의 `#` heading은 대주제, `## G01 - {수정 범위}`는 함께 반영할 문서 수정 범위,
   `### Q01 - {질문 요약}`은 질문을 나타낸다. 현재 질문과 이미 알려진 예정 질문을 기록할 수
   있으나 미래 질문 전부를 미리 만들 필요는 없다. Group과 기본 질문 번호는 파일 내에서
   유일하게 증가하며 기존 번호는 유지한다. 파생 질문은 `Q01-A`, `Q01-B`, … `Q01-Z`,
   `Q01-AA`처럼 대문자 Excel-column suffix를 쓴다. 재파생도 기본 Q01 아래 다음 suffix로
   추가하고 직접 원인을 본문에 연결한다. 같은 그룹에서는 원 질문 가까이에 배치하고 다른
   적용 그룹이면 그 그룹에 두고 링크한다. 번호 인접성은 적용 그룹을 결정하지 않는다.
4. 각 질문에는 `질문`, `답변`, `답변일시`를 기본 기록한다. 예·아니요나 명확한 선택은 재확인
   없이 저장한다. 대화의 요약·추리·분석으로 답변을 재구성해야 하면 `답변`에 `[확인 대기]`
   해석을 먼저 저장하고 그 해석이 맞는지 하나만 묻는다. 확인·명확한 교정 뒤 같은 질문의
   답변을 확정한다. 확인 자체를 별도 파생 질문으로 만들지 않는다. 확인 전 해석은 결정이 아니다.
   빈 답변은 미응답을 뜻하며 별도 remaining-question 목록을 만들지 않는다.
5. 로그에는 `Group Decision`, `Author Application`, 질문 충분성, 평가, 점수, 그룹 완료나 작업
   상태를 기록하지 않는다. 로그 내용이나 날짜로 decision, priority, acceptance 또는 completion을
   판단하지 않는다. 답변 안의 `[확인 대기]`와 `[폐기]`는 기록 구분만 위한 제한적 표시이며
   Work/Step 상태·충분성·수락을 나타내지 않는다. 확정 답변도 현재 topic을 해결하기에 부족하면
   필요한 후속 질문은 추가할 수 있다.
6. 실제 원천 문서에 영향을 준 질문은 heading 바로 앞에 선택적 키메타(9)를 둘 수 있다. 이는
   탐색용 relation evidence일 뿐 source authority, edit permission 또는 평가 근거가 아니다.
7. 작업서(4)는 해당 Q&A가 scope·criterion·결정에 실질적으로 영향을 준 경우에만 로그를
   선택적으로 링크한다. 모든 로그를 index나 작업서에 의무적으로 등록하지 않는다.
8. Clarify가 원천 문서를 수정하지 않는 경계는 유지한다. Caller는 그룹 질문이 모두 끝났을 때
   그 그룹의 통합 edit plan을 Author에 한 번 적용하고 다음 그룹으로 이동한다.
9. 답변별 log append는 대상 파일과 질문 entry 확인으로 닫는다. 이것만으로 Work State, graph
   reconstruction, package/repository 검증 또는 source-document application을 실행하지 않는다.
10. Caller는 매 답변마다 Author를 통해 저장하고 해당 entry를 다시 읽어 확인한 뒤 다음
    질문으로 진행한다. 저장 실패·충돌 시 다음 질문과 의존하는 원문 적용을 멈추고 같은 entry의
    저장을 재개한다. 이미 저장된 답변을 중복 추가하거나 사용자에게 다시 설명하게 하지 않는다.
11. 질문 구조 변경은 폐기와 추가만 사용한다. 기존 질문의 삭제·덮어쓰기·재번호화는 하지 않는다.
    미응답 또는 확인 대기 질문은 답변에 `[폐기] 원인 질문 ID와 이유`를 남기며 대기 해석도
    필요한 맥락으로 보존한다. 이미 확정한 답변은 유지하고 새 질문·답변으로 변경 의도를
    연결한다. 단순 파생 추가는 기존 질문을 폐기하지 않는다. 파생이 전체 주제·승인 범위를
    벗어나면 별도 진행 범위를 확인하고, 원문 적용 후 결정 변경은 해당 영향 범위를 재검토한다.
12. `답변일시`는 실제 사용자 답변 시각을 사용하고 해석 확인으로 확정하면 확인 시각을 사용한다.
    정확한 과거 시각을 모르면 `미상`으로 두며 현재 저장 시각으로 꾸미지 않는다. AI의 폐기
    처리를 사용자 답변으로 기록하지 않는다. 이전 답변이 없으면 폐기 항목의 답변일시는 비워 둔다.
13. 새 세션 시작이나 일반 진행 상태 조회마다 로그를 읽지 않는다. 중단된 질답의 맥락 복구,
    현재 대화에 없는 과거 결정·답변 확인 또는 사용자 요청에 필요한 관련 부분만 읽는다.
    복구 시 확정 답변을 반복 질문하지 않고 확인 대기는 해석 확인부터 이어가며 폐기를 미응답으로
    취급하지 않는다. 기록 편집 전후의 대상 entry 확인은 이 선택적 의미 복구와 별개다.

<!-- key: id=key.standard.project.std-keystone-061 kind=claim refs=key.topic.work-execution key.topic.work-recovery key.topic.keystone-metadata key.role.coordinator key.role.author key.role.reader -->
### STD-KEYSTONE-061: 선택된 linked worktree는 Work Order locator로 먼저 고정한다

1. Keystone은 worktree, branch, writer 수와 integration 전략을 강제하지 않는다. 다만 구현
   환경으로 Git linked worktree를 생성하거나 선택한 Work에는 이 규칙을 적용한다.
2. Coordinator 또는 직접 실행하는 Main은 substantive code/config/schema/API/test/skill-source
   수정 전에 target worktree의 canonical absolute root와 현재 repository의 Git common directory가
   같은지 확인한다.
3. Author는 전달받은 exact root를 세션 시작점에서 읽을 수 있는 canonical Work Order document의
   `key.worktree.path`에 기록한다. Target branch에만 보이는 기록은 이 gate를 충족하지 않는다.
4. Coordinator 또는 Main은 fresh Work Order source에서 같은 locator를 다시 읽고 실제 target과
   일치하는지 확인한 뒤에만 구현 edit를 시작한다. Injected skill이 worktree를 만든 경우에도
   setup 결과를 먼저 회수하고 이 순서를 지킨다.
5. Reader와 실행자는 selected Work에 locator가 있으면 그 exact path만 확인한다. Locator가 없으면
   current worktree를 사용하며 등록된 모든 worktree나 sibling directory를 fallback으로 탐색하지
   않는다.
6. Recorded path가 missing, inaccessible 또는 다른 Git common directory를 가리키면
   stale/mismatch로 보고하고 자동으로 다른 worktree를 찾지 않는다.
7. 이 locator는 operational navigation metadata이며 atomic claim, lock, shared registry 또는
   중복 실행 방지를 보장하지 않는다. 기록되지 않은 별도 worktree 누락은 사용자 기억에 의존하는
   residual risk다.

<!-- key: id=key.standard.project.std-keystone-062 kind=claim refs=key.topic.work-round key.topic.work-sequence key.topic.document-authoring key.topic.verification key.role.author key.boundary.scope-control key.work.decisions.dec-works-034 key.work.decisions.dec-works-036 -->
### STD-KEYSTONE-062: Round 생성과 실행을 분리하고 production 구현을 standards-first로 구성한다

1. 사용자-facing 작업 단위는 Round와 Step을 우선한다. Work Order는 Round와 Step의 Goal, Scope,
   completion criteria와 verification을 보존하는 원천 문서이며 별도 사용자 실행 단계가 아니다.
2. Round 생성만 요청되면 Author는 필요한 원천 문서를 `planned / pending`, Active Step 없음으로
   만들고 중단한다. 계획 승인, 생성 결과 확인, 추가 문서 수정과 단순한 긍정을 실행 승인으로
   추론하지 않는다.
3. 같은 요청에 `작업서 생성 이후 작업을 바로 진행해주세요`처럼 생성과 실행이 함께 명시되거나
   이후 명시적 Round/Step 진행 요청이 오면 생성 뒤 첫 실행 가능 Step을 이어서 진행할 수 있다.
4. Round에 유지될 production code/config/schema/API/generated/codegen/skill-source 구현이 있으면
   첫 production 구현 전에 기준서 정합화를 수행한다. Accepted 기준서가 이미 충분하면 의미 없는
   수정 대신 근거 있는 `no_change`를 기록한다.
5. Round 완료 전 accepted 기준서 의미, 실제 구현과 필요한 verification evidence의 정합성을
   확인한다.
6. 공통 제약은 생성-실행 분리, production standards-first와 closure verification로 제한한다.
   이를 만족하면 Step 이름·개수, 구현·검증 분할, 독립 Step 병행과 production·문서·조사 Round의
   topology는 Goal에 맞게 구성하며 하나의 고정 pipeline을 강제하지 않는다.
7. 문서 전용 Round에는 구현 Step을 만들지 않는다. 조사·실험 Round가 production 구현을
   수락하지 않으면 조사와 사용자 판단 대기 구조를 사용할 수 있다.
8. 하위 Round·Step 식별자는 `STD-KEYSTONE-026`의 `-` 경계와 Excel column 방식 대문자 영문
   번호를 따른다. Goal별 topology 자율성은 숫자·혼합·의미 문자열 suffix를 허용하지 않는다.
9. 구현 중 작업서의 목표·범위·동작·완료 조건이 바뀌거나 기준과 구현 또는 기준 간 충돌이
   발견되면 관련 기준을 재검토한다. 최초 정합화 Step의 완료는 당시 검토 범위의 결과이며,
   이후 변경까지 검토됐다는 근거로 사용하지 않는다.
10. 기준서 변경이 필요하면 작업서에 추가 기준서 정합화 Step을 만들고, 영향을 받는 구현을
    보류한다. 해당 Step의 기준서·작업서 정합화, 검증과 수락이 끝난 뒤 관련 구현을 재개한다.
    실행 순서와 선행 조건을 명시해 추가 Step이 관련 구현보다 먼저 실행되도록 구성하며,
    기존 Step 식별자와 완료·수락 이력은 보존한다. 영향 없는 독립 작업까지 일괄 중단하지 않는다.
11. 기준서 변경이 불필요하면 검토한 기준과 이유를 해당 작업 기록에 남기고 별도 정합화 Step은
    만들지 않는다. 유효한 기준을 어긴 구현 결함은 구현에서 수정하며, 충돌을 없애기 위해
    기준서를 현재 구현에 맞춰 임의로 바꾸지 않는다. 미해결 정책·범위 결정은 Main/User에게 돌린다.
12. 정합화 Step과 수행 기록에는 발생 원인·변경 이유, 대상 기준서·조항, 변경 전후 의미,
    영향받는 작업서·구현 Step, 검증·수락 근거와 구현 재개 조건을 복구할 수 있게 남긴다.
    사용자 보고는 이 기록의 요약이며, 채팅의 수정 완료 문구만으로 기록을 대신하지 않는다.

#### 검토 후 첫 변경을 제안할 때

1. Main은 수정 동의를 묻기 전에 합의한 동작을 적용 기준과 기존 Step의 완료 조건에 대조한다.
   요구사항에 합의했다는 사실만으로 파일을 수정하지 않는다. 기존 동작의 복원인지 새 요구인지
   판단할 근거가 부족하고 그 구분에 따라 수정 범위가 달라지면 먼저 의도를 확인한다.
2. 기대 동작이나 완료 조건을 추가·변경하면 같은 Round의 목표 안에서는 작업서 보완을,
   독립 목표에는 새 Round 생성을 먼저 제안한다. 구현 요청이 없다면 첫 승인 질문에는
   작업서와 필요한 기준서의 변경 범위만 담는다. 코드 수정만 묻거나 문서와 구현을 묶어 묻지 않는다.
3. “네”는 직전 승인 질문에서 명시한 범위에만 적용한다. 문서 반영을 요청받았으면 같은 동의를
   다시 묻지 않는다. 문서만 승인받은 경우 Author가 반영한 결과를 보고하고 멈춘다.
   별도 실행 요청 전에는 구현 승인을 이어서 묻거나 코드·설정·테스트를 수정하지 않는다.
4. 구현만 승인받았는데 문서 개정이나 새 Round가 필요하면 첫 편집 전에 빠진 범위만 묻고
   답변을 기다린다. 문서와 구현이 모두 승인되면 같은 범위를 다시 묻지 않는다. 작업서 반영과
   필요한 기준서 정합화·검증·수락을 확인한 뒤 승인된 구현을 진행한다(§062 제4항과 제9~12항).
5. 구현이 기존 완료 조건에 미달하면 해당 Step을 근거로 결함을 수정한다. 기능에 영향이 없는
   오탈자·여백·좌표 교정은 작업서를 생략할 수 있다. 각각의 근거를 알리고, 구현이 실제
   다음 행동이며 아직 승인되지 않았을 때만 코드 수정 동의를 묻는다.

<!-- key: id=key.standard.project.std-keystone-063 kind=claim refs=key.topic.initialization key.topic.skill-contract key.topic.work-round key.role.init key.role.reader key.boundary.scope-control -->
### STD-KEYSTONE-063: Keystone 세션 제목 표시는 project-local opt-in으로 구성한다

1. `Keystone 세션 제목 표시`는 Codex와 Claude Code에서 프로젝트·도구별로 선택하는 기능이다.
   Keystone 초기화의 성공 조건이나 다른 host의 runtime 선행 조건으로 만들지 않는다.
2. 신규 초기화·복구와 ready 프로젝트의 Init 단독 호출에서 현재 도구의 선택을 확인한다.
   기존에 구성된 Keystone 제목 훅은 `yes`로 인식한다. 거절 표식이 있으면 `no`를 유지한다.
   둘 다 없을 때만 “이 프로젝트에서 Round를 선택하면 현재 도구의 세션 제목을 `R031:스킬이식` 형식으로 표시할까요? (yes/no)”라고 한 번 묻는다.
   `yes`는 현재 도구의 프로젝트 설정만 활성화한다. `no`는 현재 도구의
   `.codex/keystone-title.declined` 또는 `.claude/keystone-title.declined` 표식만 기록한다.
   명시적으로 켜 달라고 하면 해당 설정을 검증한 뒤 그 도구의 거절 표식을 지운다.
   설정 조회와 Reader는 질문·쓰기를 수행하지 않는다.
3. Ready 프로젝트에서 사용자가 자연어로 기능 활성화를 명시하면 그 요청 자체를 같은 bounded
   write 동의로 사용하고 yes/no를 다시 묻지 않는다.
4. Claude Code에서는 프로젝트의 `.claude/settings.local.json`에 Keystone Reader의 `UserPromptSubmit` 훅만 병합한다. Codex에서 허용된 target은 repository root의 `.codex/config.toml` 안 `tui.terminal_title`과 Keystone
   Reader 전용 `hooks.UserPromptSubmit` command다. Title 값은
   `["activity", "thread-title", "task-progress"]` 순서이며 다른 Codex key와 사용자 전역
   `~/.codex/config.toml`은 변경하지 않는다.
5. 기존 project config가 있으면 target key의 최소 create/replace만 수행하고 다른 table, key와
   comment를 보존한다. Invalid TOML, duplicate/conflicting table 또는 안전한 최소 edit가 불가능한
   구조는 no-write conflict로 보고한다.
6. Thread title hint는 최초 Reader gate에서 다음 중 하나가 명확할 때 적용한다.
   - 사용자가 선택 가능한 기존 parent 또는 child Round ref와 `진행`, `시작`,
     `계속`, `전환`, `착수`, `수행` 같은 수행 의미를 결합한다.
   - 사용자가 작업서 생성·작성·수정·개정을 실제로 시작하며 신규 또는 기존 Round 범위를
     명시한다.
   제목은 `R015-AE:{대표 문구}` 형식이며 대표 문구는 어떤 작업인지 사용자의 주 언어로
   `5자 이내`에 설명하고 `프로그래스` prefix를 넣지 않는다. 단순 Round 언급, 완료·dependency 확인,
   작업서 검토·확인·조사와 상태 조회는 할당이 아니다.
7. Work-authoring title에서 명시된 ref가 기존 Round이면 exact ref를 사용한다. 신규 child면 명시된
   parent의 선언된 모든 child 상태를 포함해 다음 Excel-column suffix를 계산하고, 신규 parent면
   선언된 모든 parent 다음 숫자를 계산한다. 계산값은 비권위 예정 ref이며 source에 예약하지
   않는다. Same-session 요청은 Author가 write 직전에 ref 충돌을 재검증하도록 명시한다. 충돌 시
   Author는 실제 source ref를 조정할 수 있지만 이미 생성된 native title의 retitle은 보장하지 않는다.
8. Bare `$keystone-reader`가 들어오면 trusted project의 `UserPromptSubmit` hook은 accepted Reader
   turn 전에 관리형은 등록된 Round를, 기존 문서 방식은 `accepted`, `cancelled`를 제외한 parent·child Round를 후보로 삼는다.
   기본 목록에서는 [✓ 완료]인 Round와 종결된 논의를 숨기며 [△ 검수]는 표시한다.
   사용자가 Round나 논의 목록을 별도로 요청하면 “완료된 것까지 표기할까요?”라고 한 번 묻고
   답변에 따라 이번 목록의 범위만 정한다. 이미 범위를 정했거나 특정 ID를 열 때는 묻지 않는다.
   Parent 번호 오름차순으로 정렬하고 각 parent 바로 아래에 child suffix를 Excel-column 오름차순으로
   들여써서 묶는다. 표시 범위에 속한 parent와 child를 개수 제한 없이 모두 표시하며 `외 N개`로 생략하지 않는다.
   후보가 하나여도 자동 선택하지 않는다. Hook fail-open으로 Reader가 직접 안내할 때도 같은 집합,
   정렬과 전체 표시 규칙을 사용한다. 첫 줄은 `Keystone ready · 선택 가능한 Round N개`이며, 후보는
   `╭─ Round 선택`으로 시작하는 오른쪽 테두리 없는 열린 박스에 표시한다. 각 항목은
   `{Round ref} [상태] 제목` 한 줄이다. 계획은 [○ 계획], 진행 중은 [● 진행]이다. 목록과 계층도에서 Round 자체의 실행 완료·승인 대기는
   [△ 검수]/[△ Review], 실행 완료·수락은 [✓ 완료]/[✓ Done]으로 표시한다. 정리 대기·진행과 하위 실행 상황은 제목 뒤에 덧붙인다. Parent 또는 독립 항목에는 번호를
   붙이고 child는
   parent 아래에서 `└─`로 연결하며 parent 그룹 사이는 빈 `│` 줄로 나눈다. 폭 맞춤용 공백은 넣지
   않는다. Round만 있으면 `╰─ 어느 Round에 집중할까요?`로 닫는다. 열려 있는 논의가 있으면
   첫 줄에 Discussion 개수를 덧붙이고 Round 아래 Discussion 목록에 번호를 이어 붙인다.
   각 D 아래 패널 ID, 한 단어 역할과 배정 자료를 표시하고 번호 또는 ID를 받는다. 논의를 선택하면
   제목 힌트 없이 논의서를 읽기 전용으로 연다. Pre-model hook은 canonical source 제목을 사용하고,
   Reader가 후보 목록을 직접 표시·반복·요약할 때는 모든 제목을 프로젝트 선호 언어로 반드시
   번역한다. 원천 제목의 언어는 표시 언어 권위가 아니며 식별자와 필요한 고유명사를 제외한 일반
   표현을 다른 언어로 남기거나 언어를 섞지 않는다. 후보 목록에 Step, Gate, 기준선, 출처와 상태
   근거를 별도 줄로 붙이지 않는다. 제외된 parent는
   grouping header로 다시 표시하지 않고, 그 child만 남으면 full local ref의 독립 번호 항목으로
   표시한다.
9. 사용자는 안내 뒤 기존 Round 수행, 작업서 authoring 착수 또는 자유로운 검토·조사·확인·상태
   조회를 입력할 수 있다. 앞의 두 경우는 title hint와 함께, 후자는 Keystone title hint 없이 원 Reader 요청과 결합해
   같은 session에 `codex queue`한다. 선택·후속 요청은 session ID별 OS 임시 파일에만 보관하고
   resume 성공 즉시 삭제한다. 선택 가능한 Round와 Discussion이 모두 없으면 원 요청을 즉시 통과시킨다.
10. Hook은 fail-open이다. Work State, 임시 상태 또는 `codex queue` 실패 시 원래 Reader 요청을 계속
   진행하며 `/rename`을 제안하지 않는다. 재진입 marker는 queue된 요청의 반복 차단을 방지한다.
   Codex SQLite, rollout, global config를 직접 수정하거나 plugin, MCP, daemon, watcher, App Server,
   외부 network service를 요구하지 않는다.

<!-- key: id=key.standard.project.std-keystone-064 refs=key.standard.skill.ideas key.work.idea-notes.order -->
### STD-KEYSTONE-064: 아이디어 노트는 가벼운 비규범적 메모다

1. `keystone-ideas`는 설정된 document root의 `ideas/key-ideas*.md`에 아이디어를 기록·조회·수정·삭제한다.
   상세 계약은 `skills/ideas/key-standard-ideas.md`를 따른다. 최초 저장은 단일 파일이며 주제 분할은 선택적이다.
2. Ideas는 해당 메모에 한해 직접 쓰기를 소유한다. `key-` prefix가 있어도 노트는 기준서·결정·작업
   승인이나 graph source가 아니며 frontmatter, keymeta, index, Work State를 요구하지 않는다.
   기존 Author source ownership 및 STD-KEYSTONE-013~015의 원천 문서 계약을 메모에 강제하지 않는다.
3. 기본 기록은 현재 최댓값+1 ID, 제목, 필요했던 이유, 최초 기록일이며 추가 내용은 선택적이다.
   중간 빈 번호는 채우지 않고 마지막 삭제 번호는 재사용할 수 있다. 삭제는 실제 제거다.
4. CRUD와 유사 후보 안내는 `ID | 제목 | 필요했던 이유 | 기록일` 표를 공통 사용한다.
   유사 후보가 있으면 사용자에게 기존 항목 추가 또는 별도 등록을 물은 뒤 쓴다.
5. Reader는 선택된 작업의 관련 노트만 참고한다. Author는 명시적 요청으로 작업을 구체화하며
   노트의 재사용 가능한 ID를 영구 관계 키로 삼지 않는다. 아이디어만으로 실행을 승인하지 않는다.

<!-- key: id=key.standard.project.active-work refs=key.topic.document-system key.topic.work-round -->
## 관련 active work

- `00_docs/works/00_key-index.md`
- `00_docs/works/r015-keystone-consumer-goal-effectiveness-review/00_key-index.md`

<!-- key: id=key.standard.project.child-standards refs=key.topic.skill-contract key.topic.document-system -->
## 관련 child 기준서

- `00_docs/standards/subagents/key-standard-subagents.md`
- `00_docs/standards/bootstrap/key-standard-bootstrap.md`
- `00_docs/standards/skills/reader/key-standard-reader.md`
- `00_docs/standards/skills/author/key-standard-author.md`
- `00_docs/standards/skills/clarify/key-standard-clarify.md`
- `00_docs/standards/skills/linker/key-standard-linker.md`
- `00_docs/standards/skills/coordinator/key-standard-coordinator.md`
- `00_docs/standards/skills/init/key-standard-init.md`
- `00_docs/standards/artifacts/key-standard-artifact-graph.md`


### 키메타 중심 제한 탐색 (R018)

1. 일반 작업 준비는 `targeted`를 명시한다. Anchor의 stable ID, 알려진 source path와 raw-byte
   digest, 명시적 source path set에서 시작하며 repository 전체를 열거하지 않는다.
2. Caller가 선택한 refs·relation 종류와 depth/file/byte budget 안에서만 확장한다. Owner locator는
   비권위 후보이며 해당 source의 현재 ID와 digest를 확인한다. 경로가 없는 ID는 추측하지 않는다.
3. `lookup`은 명시된 검색 root 안의 exact-ID owner 검색이다. 방문 source 수, byte 수와 검색 범위를
   보고하며 metadata admission으로 실제 owner를 확인한다. 문자열 출현만으로 owner로 인정하지 않는다.
4. `audit`만 전체 scope의 owner/ref/duplicate/coverage를 검사한다. 명시적 graph audit, release
   verification 또는 scope conflict가 있어야 사용하며 cache miss·stale·busy가 audit을 유발하지 않는다.
5. `targeted`·`lookup`은 repository completeness를 주장하지 않는다. 누락·budget 초과·unresolved
   owner·stale locator는 stable diagnostic과 bounded completeness로 반환하고 자동 mode 승격하지 않는다.
6. 기존 mode 없는 v2/v3 readiness 입력은 호환 경로로 보존한다. 신규 routine caller는 반드시
   `discovery_mode: targeted`를 사용하고 mode/anchor가 포함된 응답은 v4로 구분한다. 기존 전체 검사
   호출의 묵시적 의미를 바꾸거나 호환 경로를 제거하려면 별도 migration 검증이 필요하다.
7. Ignore directory, include root와 root/symlink 경계는 traversal 전에 적용한다. Source bytes는
   한 요청에서 한 번 lexical scan하고 owner/ref/graph/source view가 같은 parse 결과를 재사용한다.
8. Freshness는 worktree identity, 확인한 sorted source path set과 raw-byte SHA-256에 결속한다.
   Source view는 동일 immutable snapshot을 사용하며 cache/index는 폐기 가능한 비권위 locator다.

<!-- key: id=key.standard.project.std-keystone-065 refs=key.standard.project.std-keystone-010 key.standard.project.std-keystone-051 -->
### STD-KEYSTONE-065: 소비 프로젝트의 기준서는 로컬 트리와 소유 저장소로 연결한다

1. 내부·외부는 저장 위치의 차이이며 탐색·편집 대상의 권위를 결정하지 않는다. 공통·프로젝트는
   적용 역할이다. 지원 조합은 외부 공통+내부 프로젝트, 외부 공통+외부 프로젝트,
   외부 프로젝트+내부 프로젝트, 내부 프로젝트만, 외부 프로젝트만이다.
2. 설정된 document root의 `standards/` 아래에 의미별 기준서 묶음을 실제 로컬 파일로 둔다.
   index를 따라 필요한 깊이로 탐색하며 `internal/external` 이름이나 고정 깊이를 강제하지 않는다.
   참조는 복구 가능한 로컬 경로를 사용한다. 원격 URL은 연결·출처 정보이며 로컬 본문을 대체하지 않는다.
3. 내부 기준서는 현재 프로젝트 Git, 외부 묶음은 하위 독립 Git clone이 소유한다. 상위 Git은
   외부 파일을 추적하지 않으며 submodule은 기본 방식이 아니다. 이미 추적 중인 파일의 이동·
   추적 해제·이력 이전은 별도 승인 없이 수행하지 않는다. 같은 원천을 여러 작업 저장소에서
   각각 clone할 수 있고 모든 편집·commit·push 대상은 실제 소유 저장소로 확인한다.
4. 최초 설정자는 연결 식별, 원천 저장소, 로컬 묶음 경로, 기준 역할·진입점과 대상 branch를
   식별할 수 있게 한다. 이후 사용자는 등록된 로컬 트리로 작업한다. 연결 정보는 임의 명령이나
   등록 범위 밖 접근 권한이 아니다. 기존 clone을 확인·재사용하고 누락 clone은 승인 후 준비한다.
   schema·구체 도구는 구현 검증으로 정하며 경로/remote 불일치를 덮어쓰지 않는다.
5. `works/`와 현재 상태는 현재 작업 저장소가 소유한다. 외부 기준서 저장소의 works/state를
   현재 Work State에 합치지 않는다. 팀·개인 저장소 운영은 팀 정책이며 Keystone이 강제하지 않는다.
6. 내부 최상위가 적용을 선언한 하위 기준 사이에서는 공통 조문이 프로젝트 세부 조문에 우선한다. 실제 의미 충돌은 항상 사용자에게 먼저 묻는다.
   공통 수정 선택이면 공통 원문을 수정하고, 연결된 공통 기준에 대한 프로젝트 조정 선택이면
   해당 공통 조항의 예외이며 이 프로젝트에만 적용됨을 프로젝트 기준에 명시한다. 복수 프로젝트
   기준이 경합해도 연결 순서로 우선순위를 만들지 않고 답변에 따라 필요한 문서들을 조정한다.
7. 필요한 공통 기준이 미연결이면 연결을 요청한다. 사용자가 거절하고 조문 편입을 선택하면
   실제 내용을 프로젝트 기준에 옮기고 확인 가능한 출처를 남겨 링크 의존을 대체한다. 편입본은
   독립 프로젝트 기준이며 공통 기준의 예외나 자동 동기화 대상이 아니다. 가져올 원문이 없으면
   내용을 추측하지 않고 해당 의존 작업을 보류한다.
8. 소비 프로젝트의 최상위 기준서는 내부에 하나 두고 가장 높은 우선순위를 부여한다. 목적과
   직접 담당하는 범위, 하위에 맡긴 범위와 로컬 진입점을 제공한다. 위 다섯 저장 조합은 하위
   기준서에 적용한다. 외부 원문을 내부에 재작성하지 않는다. 기존 외부 전용 구성은 원문과
   기존 수락을 보존하면서 초기화·복구 시 내부 최상위 기준서로 연결한다.
9. 이 규칙은 소비 프로젝트 지원 계약이다. Keystone 개발 저장소 자체의 분리·실제 소비 자료
   이전을 승인하지 않는다. 저장소 분리 자체가 문서 공개 가능성이나 추가 접근 권한을 보증하지 않는다.
10. 새 기준서의 범위는 작성 전에 전체 또는 사용자가 정한 경계로 확인한다. 인덱스에 범위와
    로컬 원문 위치를 함께 두고, 한 조문의 본문은 한 소유처에서 관리한다. 다른 분야에는 필요한
    참조만 둔다. 귀속이 모호하면 작업자가 정하고 적합한 문서가 없으면 범위 조정 또는 신규 작성을 묻는다.
11. 외부 기준서가 선언한 하위 연결도 각 소유 저장소의 상대 위치에 전부 가져온다. 부모는 직속
    연결을 기록하고 자식 파일은 추적에서 제외한다. 경로상 조상 재등장은 차단하고 형제 경로의
    공유 원천은 허용한다. 같은 원천·branch·조문은 한 곳에서 수정·제출한다. 실패한 하위
    연결만 미완료로 보고하고 성공한 clone과 편집을 보존한다.

<!-- key: id=key.standard.project.std-keystone-066 refs=key.standard.project.std-keystone-065 key.standard.project.std-keystone-057 -->
### STD-KEYSTONE-066: Step 시작·재개와 수정 전에 작업 기준 버전을 확인한다

1. Author·Coordinator와 Coordinator 없는 Main 직접 실행 모두 Step 시작·재개 때 기준 버전을
   확인하고, 코드 수정 직전에도 확인 결과의 유효성을 보장한다. 문서 수정 역시 적용 기준과
   대상 source의 현재 바이트를 확인한다. Reader의 읽기 전용 orientation을 원격 쓰기로 확대하지 않는다.
2. 먼저 소유 저장소별 Git revision·변경 경로와 로컬 staged/unstaged/untracked 변경을 확인한다.
   원격 확인과 로컬 반영은 별개다. 확인을 이유로 자동 pull·reset·덮어쓰기를 하지 않고, 승인된
   동기화 범위에서 로컬 수정을 보존한 뒤 작업에 적용할 기준 버전을 정한다.
3. 현재 작업의 기준서·연결 문맥과 변경 경로를 대조하고 관련 변경만 필요한 주변 문맥과 함께
   읽는다. 변경 없으면 전체 본문이나 초기 orientation을 반복하지 않는다. 이동·삭제·새 기준·
   참조/역할/진입점 변경도 영향 후보다. 관련성 판단 근거가 부족하면 unknown으로 보고 필요한
   범위를 좁혀 추가 확인하며, 기존 참조 목록에 없다는 이유만으로 새 규칙을 무관하다고 보지 않는다.
4. 원격 확인 revision, 로컬 내용 digest, 실제 작업에 적용한 기준 버전을 구분한다. 확인 이후
   관련 source·branch·연결이 바뀌면 종전 확인을 재사용하지 않는다. 작업 기록에는 필요한 재개
   근거만 남기며 비밀정보나 기준서 전문을 복제하지 않는다.
5. 원격을 확인할 수 없으면 사유와 확인 가능한 로컬 범위를 알리고 현재 로컬로 진행해도 되는지
   한 번 질문한다. 답변 전에는 해당 작업을 진행하지 않는다. 허용은 현재 작업에만 유효하고
   세션 전체·다음 작업으로 이어지지 않는다. 거절하면 해당 의존 작업을 보류한다. 이 허용은
   원문 부재·의미 충돌·별도 원격 쓰기 승인을 대신하지 않으며 원격 최신 확인으로 보고하지 않는다.
6. Init이 만드는 프로젝트 진입 안내도 이 확인 조건을 연결해 Main 직접 수정 경로의 누락을 막는다.
   안내 파일 생성, 호스트의 실제 로딩, 수정 전 확인 행동은 각각 검증한다.
7. 적용 경로에 영향을 줄 수 있는 열린 PR과 병합된 변경을 구분해 보여주고 코드 수정 전에
   작업자에게 영향과 진행 방식을 묻는다. 원격 조회 실패에는 현재 작업 한정 로컬 사용 결정을 적용한다.
   외부 조문을 수정할 때에는 그 이유, 확인된 사용처와 영향 확인 한계를 제시하고 원문 편집
   전에 작업자의 선택을 받는다. 제출·병합 권한은 소유 저장소 정책이 결정한다.
8. 조문을 이동할 때 같은 ID를 유지하고 확인된 사용처의 링크를 함께 수정한다. 평소에는 읽는
   링크의 경로·ID·절을 로컬에서 대조한다. 이동 작업을 재개하거나 종료할 때에는 이미 확인한
   소유 저장소별 기준 브랜치 커밋에서 원문과 각 사용처도 대조한다. 한쪽만 반영됐으면 그
   저장소의 미완료 단계부터 재개한다. 누락·불일치가 있을 때만 해당 경로의 Git 이력과 관련
   PR 결과를 추적한다. 근거가 부족하면 확인된 범위와 남은 사용처를 기록하고 판단을 보류한다.

<!-- key: id=key.standard.project.std-keystone-067 refs=key.standard.project.std-keystone-065 key.standard.project.std-keystone-066 -->
### STD-KEYSTONE-067: GitHub 협업은 작업 범위 승인과 저장소별 결과로 관리한다

1. Windows·macOS에서 브라우저 GitHub 로그인과 OS 보안 저장소 보관을 지원 대상으로 한다.
   사용자가 토큰을 직접 발급·복사하는 것을 기본 절차로 요구하지 않는다. 자격 증명을 AI에게
   전달하거나 문서·로그·저장소에 기록하지 않는다. 보안 저장소 불가 시 평문 fallback을 성공으로
   취급하지 않으며 기존 계정·credential helper·host 설정을 승인 없이 변경하지 않는다.
2. Git 전송 인증과 GitHub PR API 인증, OS별 보관·재사용·만료·취소를 별도로 검증한다.
   특정 CLI나 helper 사용만으로 모두 충족한다고 주장하지 않는다. 도구 선택은 C의 검증 대상이다.
3. 사용자가 현재 작업의 저장소·branch·변경 범위를 승인하면 AI가 그 범위의 동기화·push·PR·
   병합을 담당할 수 있다. 동일 범위를 다시 승인받지 않되 호스트 필수 승인, 실제 접근 권한과
   GitHub branch protection·필수 review/check를 우회하지 않는다. 인증은 실행 위임이 아니다.
4. Git 병합 충돌이나 기준 의미 충돌은 해결 전에 사용자에게 먼저 한 가지씩 질문한다. AI는
   양쪽 변경과 선택 결과를 설명하고 답변 범위에서 수정·검증한다. 범위 확대·기준 선택을 임의로
   확정하지 않는다. 충돌 없는 기계적 병합도 의미 검증과 저장소 정책을 생략하지 않는다.
5. 저장소마다 base/head, 로컬 수정, 제출·PR·병합 결과와 남은 작업을 구분한다. 제출·병합 중
   원격 head가 달라지면 관련 차이를 다시 검토·검증한다. 일부 저장소만 성공하면 성공을 보존하고
   전체 작업은 미완료로 둔 채 승인된 나머지 작업을 복구한다. 자동 rollback·중복 병합은 하지 않는다.
6. 실제 저장소 생성·자료 이전·조직 권한 변경·전역 설치는 별도 승인 범위다. Word·PPT·이미지의
   자동 병합 지원을 이 규칙에서 추론하지 않는다. 이 기준의 수락과 구현·실환경 검증 완료는 구분한다.

<!-- key: id=key.standard.project.std-keystone-068 refs=key.standard.project.std-keystone-065 key.standard.project.std-keystone-066 key.standard.project.std-keystone-067 -->
### STD-KEYSTONE-068: Connect가 외부 기준서 저장소의 생성·연결·협업을 담당한다

1. `keystone-connect`는 외부 기준서 저장소 생성, 로컬 연결, 버전 확인, 가져오기,
   변경 제출·PR·정책에 따른 병합 및 부분 실패 재개를 담당한다. Init은 프로젝트 foundation,
   Author는 기준서 의미와 source 문서, Main/Coordinator는 실행·수락을 담당한다.
2. 최초 프로젝트와 기존 프로젝트의 추가 연결 모두 지원한다. 등록 설정과 상위 Git 제외는
   Connect의 승인된 연결 범위이며, 문서 진입점은 Author와 연계한다. 사용자에게 스킬 재호출을
   요구하지 않고 원래 요청과 승인된 범위를 전달하여 원래 작업으로 복귀한다.
3. 원격 생성 전 소유자·이름·공개 범위·로컬 경로·기준 역할과 대상 branch를 구체화한다.
   실제 생성은 그 대상에 대한 승인 범위에서만 수행한다. 새 저장소에는 최초 commit을 준비하고,
   서버가 선택한 기본 branch와 설정이 다르면 자동 변경하지 않고 연결 설정을 조정한다.
4. 저장소 생성, 로컬 연결, 유효한 기준서 준비, 원격 제출·병합의 완료는 각각 구분한다.
   README만 있는 새 저장소는 기준서 준비 완료가 아니다. 생성 응답 유실/실패 시 같은 대상의
   원격 상태부터 확인하며, 임의 이름 재생성·삭제·자동 rollback을 하지 않는다.
5. 기존 인증·freshness·충돌 선질문·작업별 오프라인 허용·부분 성공 보존 계약을 재사용한다.
   Author·Coordinator·Main 직접 수정 모두 Connect 절차를 적용하되 Reader/Linker는 읽기 전용이다.
   작업 저장소 생성, 기존 자료·이력 이전과 전역 설치는 외부 기준서 생성으로 묵시 승인되지 않는다.
