---
doc_type: standard
created_at: "2026-07-20"
document_lifecycle: active
approval:
  state: accepted
  accepted_at: "2026-12-30"
  accepted_by: main
key:
  id: key.standard.skill.init
  refs:
    - key.role.init
    - key.role.author
    - key.role.clarify
    - key.topic.bootstrap
    - key.topic.initialization
    - key.topic.work-recovery
    - key.topic.runtime-independence
    - key.topic.temporal-metadata
---

# keystone-init 기준서

<!-- key: id=key.standard.skill.init.purpose refs=key.role.init key.topic.initialization key.topic.work-recovery -->
## 목적

`keystone-init`은 Keystone이 없는 프로젝트에 작업 복구가 가능한 최소 문서 기반과 R000을
만들고, 프로젝트 기준서 작성 흐름을 시작한다. Init의 설치된 skill package는 프로젝트 로컬
Keystone 문서 없이 실행 계약이 완결되어야 한다.

<!-- key: id=key.standard.skill.init.scope refs=key.role.init key.topic.initialization key.topic.bootstrap -->
## 적용 범위

1. `inspect`: 실제 파일과 설정을 읽어 초기화 상태만 판정한다.
2. `initialize`: 미초기화 프로젝트에 고정 scaffold와 R000을 만든다.
3. `repair`: partial scaffold를 보존적으로 보완한다.
4. `configure`: ready 프로젝트의 Init 단독 호출에서 프로젝트 진입 안내를 맞추거나, 명시적으로 요청한
   프로젝트 진입 안내 또는 선택적 integration을 설정한다.
5. 초기 설정 질문, Author/Clarify handoff, 검증과 원래 요청 resume context를 준비한다.

<!-- key: id=key.standard.skill.init.out-of-scope refs=key.role.init key.role.author key.topic.implementation -->
## 적용하지 않는 범위

1. 프로젝트 의미를 담은 기준서 내용을 직접 작성하거나 승인하기
2. 기존 문서 이동, 대규모 정규화, metadata 일괄 migration
3. 아래 프로젝트 진입 안내 및 `Codex project integration write authority` 밖의 code, config, schema, API, test 또는
   skill source 구현
4. Artifact relation 확정과 worker orchestration
5. 소비 프로젝트의 `standards/skills/**` 생성

<!-- key: id=key.standard.skill.init.runtime-independence refs=key.role.init key.topic.runtime-independence -->
## 런타임 독립성

Init은 프로젝트 기준서, Context Map, Init/Clarify/Author 기준서, 작업서, 진행 기록, Artifact
Graph를 선행 조건으로 요구하지 않는다. 이 저장소의 `key-standard-init.md`는 개발 명세이며,
소비 프로젝트 런타임에서는 설치된 `keystone-init` 패키지가 같은 계약을 자체 제공한다.


<!-- key: id=key.standard.skill.init.required-input refs=key.role.init key.topic.initialization -->
## Required input

1. 사용자 요청 또는 다른 skill에서 보존한 원래 요청
2. repository root와 현재 instruction context
3. 현재 사용자 지시, 존재하는 `.keystone` 설정과 문서 관례
4. 현재 workspace state와 기존 파일 변경 위험
5. mode: `inspect`, `initialize`, `repair`, 또는 `configure`

직접 Init 요청은 초기화 동의를 포함한다. 다른 file-changing skill에서 넘어온 경우에는 같은
대화와 범위에서 한 번 받은 초기화 동의를 보존한다.

<!-- key: id=key.standard.skill.init.state-detection refs=key.role.init key.topic.initialization key.topic.status -->
## 상태 탐지

`../../bootstrap/key-standard-bootstrap.md`의 `uninitialized`, `bootstrapping`, `partial`,
`conflicted`, `ready`를 실제 설정과 파일로 판정한다.

1. Flag 하나만으로 `ready`를 판정하지 않는다.
2. Config가 없어도 기존 문서 관례가 하나로 명확하면 initialize 후보로 채택할 수 있다.
3. 복수 root 후보나 기존 파일 의미 충돌은 `conflicted`다.
4. Artifact Graph metadata가 아직 없다는 사실만으로 `partial`이 되지 않는다.

<!-- key: id=key.standard.skill.init.write-authority refs=key.role.init key.boundary.bounded-edit key.topic.work-round -->
## Bootstrap write authority

Init이 직접 생성할 수 있는 고정 scaffold는 다음뿐이다.

1. `.keystone/config.yaml`
2. `<document_root>/key-context-map.md` bootstrap draft
3. `<document_root>/standards/00_key-index.md`
4. `<document_root>/works/00_key-index.md`
5. `<document_root>/works/key-decisions.md`
6. `<document_root>/works/r000-project-foundation/00_key-index.md`
7. `<document_root>/works/r000-project-foundation/project-foundation/00_key-index.md`
8. `<document_root>/works/r000-project-foundation/project-foundation/key-work-project-foundation.md`
9. `<document_root>/works/r000-project-foundation/project-foundation/key-progress.md`

`<document_root>/standards/01_key-project-standard.md`의 프로젝트 의미는 Author가 작성한다.
Init template은 목적, scope, source evidence, User Decision 후보, completion criteria,
verification과 resume 지점을 담되 프로젝트 정책을 임의로 채우지 않는다.
Init이 새로 생성하는 scaffold 문서에는 생성 당일의 `created_at: YYYY-MM-DD`를 기록한다.
Draft/pending 문서에는 `approval.accepted_at`을 만들지 않으며, 새 결정이 실제로 기록되면
결정이 확정된 `결정일`을 사용한다.

### 프로젝트 진입 안내 쓰기 권한

1. [프로젝트 기준 §050](../../01_key-project-standard.md)에 따라 프로젝트 루트에서 Codex Init은
   `AGENTS.md`, Claude Code Init은 `CLAUDE.md`의 Keystone 관리 구역만 생성·갱신한다.
   호출한 도구의 진입점으로 대상을 정한다. 파일 유무로 도구를 추정하거나 다른 도구의 파일로
   대체하지 않는다. 신규 `initialize` 요청은 이 범위의 동의를 포함한다. 적용할 경로와 내용을
   알리고 진행하며 이미 받은 동일 범위의 동의를 반복 요청하지 않는다.
2. 기존 ready 프로젝트의 Init 단독 호출 및 명시적 안내 적용·갱신 요청은 안내에 한해 `configure`로 처리한다. `repair`는
   승인된 복구 범위에 안내가 포함된 경우만 보완한다. inspect·Reader 조회는 쓰기 권한이
   아니다. 이 기능은 세션 제목 표시 opt-in과 독립적이다.
3. 실제 document root와 Context Map·기준·작업 진입점을 참조한다. 내용은 코드 수정 전 작업서 필요 여부 판단, 관련 기준 확인,
   외부 계획 채택 시 연결, 현재 의미와 상세 근거의 분리, Main의 완료·재개 확인 및 Author의
   반영 책임, STD-KEYSTONE-066의 기준 버전 확인과 아래 Talk 활용 안내로 제한한다.
   프로젝트 정책 전문이나 외부 계획·Task를 복제하지 않는다.
4. 미리보기와 적용 시 호출 도구, 대상 경로, 검토한 원본이 일치해야 한다. 달라졌으면 쓰기 전에
   최신 상태로 다시 검토한다. 대상 파일이 없으면 최소 파일을 만든다. 기존 파일에 표식이 없으면
   관리 구역을 추가하고, 시작·끝 표식이 한 쌍이면 해당 구역만 교체한다. 줄바꿈을 포함한
   구역 밖 바이트를 보존하고 내용이 같으면 `no_change`로 쓰기를 생략한다.
   한쪽 표식만 있거나 중복·중첩 등으로 경계가 모호하면 쓰지 않고 원인을 알린다.
   대상이 심볼릭 링크이거나 프로젝트 밖을 가리킬 때, 두 경로가 같은 파일을 가리킬 때도 쓰지 않는다.
5. 이전 Claude Code Init이 작성한 `AGENTS.md`도 자동 이전하거나 정리하지 않는다.
   `CLAUDE.md`에 `@AGENTS.md`를 자동 추가하지 않으며 기존 참조는 보존한다.
   기존 참조가 있으면 함께 읽힐 지침의 중복과 의미 충돌을 검토한다. 사용자 지침과 충돌하거나
   안전하게 구역을 갱신할 수 없으면 쓰기를 보류하고 충돌과 필요한 결정을 알린다.
   관리 구역을 추가해 사용자 지침을 우회하거나 파일 전체를 재작성하지 않는다.
6. 안내는 프로젝트 관련 이해·변경·복구에 필요한 범위만 읽도록 한다. 일반 질문마다 전체
   문서 읽기, 외부 스킬 자동 실행·위임, 승인되지 않은 파일 수정을 허용하지 않는다.
   [Discuss의 선택 기준](../discuss/key-standard-discuss.md#talk와-discussion의-선택)에 따라
   관점 비교가 유용할 때 Main이 허용 범위에서 기록 없는 Talk를 활용할 수 있음을 짧게 안내한다.
   직접 해결할 문제에는 Talk를 생략하고, 토큰 부족이 예상되면 호출 전에 묻는다. Discussion 개설·전환은
   사용자의 명시적 허락을 받는다. 이 안내로 호스트의 위임 제한이나 사용자 지침을 완화하지 않는다.
7. 각 도구의 신규 작성·기존 갱신·반복 적용·사용자 구역 보존·충돌 시 무변경·설정된 문서 루트
   반영을 검증한다. Codex부터 시작한 경우와 Claude Code부터 시작한 경우 모두 매 호출 전후
   상대 파일의 유무·내용·수정 시각을 대조한다. 파일 적용과 실제 새 세션의 지침 로딩·문서 반영 행동을
   구분해 보고하고, 기존 참조가 있는 경우 중복 로딩 여부도 확인한다.
8. 자동 로딩이 확인되지 않는 환경은 지원 확인 불가로 남긴다. 다른 host 파일·전역 설정·
   hook·daemon을 자동 생성하지 않는다. 안내 부재만으로 기존 ready corpus를 재초기화하지
   않으며 기존 소비 문서의 자동 복구·이전은 포함하지 않는다.

#### 코드 수정 전 작업서 필요 여부 판단

두 도구의 프로젝트 진입 안내는 Main이 첫 승인 질문 전에 적용 기준과 작업서의 완료 조건을
대조하도록 안내한다. 기존 Step 사용, 작업서 보완, 새 Round 제안, Round 없이 진행하는 경우
중 어떤 방식이 적합한지 근거와 함께 짧게 설명한다. 코드 수정에 이미 동의한 경우에도
첫 편집 전에 같은 판단과 설명을 한다.

1. 같은 수정에 적용할 기존 Step과 완료 조건을 이미 확인했으면 그 근거를 짚고 검토 결과를 재사용한다.
   작업서를 읽다가 발견했더라도 다른 동작에 관한 제안은 별도로 판단한다.
2. [프로젝트 기준 §062](../../01_key-project-standard.md#검토-후-첫-변경을-제안할-때)의 판단을
   신규·갱신 안내문에 담는다. 소비 프로젝트에 이 기준서가 없어도 Main이 첫 승인 질문의
   대상, 이미 승인된 범위와 문서 반영 후 멈출 시점을 구분할 수 있게 한다.
3. 기능 점검에서는 같은 SQL 조회 조건 수정도 명시된 대상을 복원하면 기존 Step의 조건으로
   검증하고, 조회 대상 자체가 바뀌면 작업서를 먼저 준비하도록 안내한다. 의미나 조작 결과가
   달라지는 편집에는 국소 교정 예외를 적용하지 않는다.
4. 기존 사용자 지침에 코드 수정 승인 문구가 있으면 실제 다음 행동이 코드 수정일 때만
   사용하도록 안내한다. 작업서 보완이 먼저라면 구현을 함께 요청받지 않은 한 문서 반영만
   제안한다. 관리 구역 밖의 문구는 보존한다.
5. 선택된 Round의 정책·동작·완료 조건이 바뀌면 Main은 사용자 재호출 없이 설치된
   Coordinator의 `Standards Realignment During Implementation` 절을 적용한다. 기준 개정이
   필요하면 추가 정합화 Step의 검증·수락이 작업 기록에서 확인된 뒤 관련 구현을 시작하거나
   재개한다. 기존 기준으로 충분하면 검토한 조항과 이유를 해당 작업 기록에 남긴다.

<!-- key: id=key.standard.skill.init.codex-session-title kind=claim refs=key.role.init key.topic.initialization key.boundary.bounded-edit key.standard.project.std-keystone-063 -->
## Codex project integration write authority 및 Claude Code 제목 설정

`Keystone 세션 제목 표시`는 fixed bootstrap scaffold와 분리된 optional integration이다.

1. 신규 초기화·복구와 ready 프로젝트의 Init 단독 호출에서 현재 도구의 선택을 확인한다.
   기존에 구성된 Keystone 제목 훅은 `yes`로 인식한다. 거절 표식이 있으면 `no`를 유지한다.
   둘 다 없을 때만 “이 프로젝트에서 Round를 선택하면 현재 도구의 세션 제목을 `R031:스킬이식` 형식으로 표시할까요? (yes/no)”라고 한 번 묻는다.
   `yes`는 현재 도구의 프로젝트 설정만 활성화한다. `no`는 현재 도구의
   `.codex/keystone-title.declined` 또는 `.claude/keystone-title.declined` 표식만 기록한다.
   명시적으로 켜 달라고 하면 해당 설정을 검증한 뒤 그 도구의 거절 표식을 지운다.
   설정 조회와 Reader는 질문·쓰기를 수행하지 않는다.
2. Ready 프로젝트에서 사용자가 자연어로 기능을 켜 달라고 명시하면 `configure`로 처리하고 같은
   질문을 반복하지 않는다.
3. Claude Code는 해당 프로젝트의 `.claude/settings.local.json`에 Keystone Reader 제목 훅을 병합한다. Codex의 target은 repository root의 `.codex/config.toml` 안 `tui.terminal_title`과 Keystone Reader 전용
   `hooks.UserPromptSubmit` command다. Title 값은
   `["activity", "thread-title", "task-progress"]` 순서를 사용한다.
   Hook command는 다음 TOML literal string을 사용한다. 경로를 감싸는 큰따옴표 앞에 literal
   backslash를 넣지 않는다. Backslash가 들어가면 shell이 따옴표를 command name 일부로 해석해
   exit code 127을 반환할 수 있다.

   ```toml
   command = '"$HOME/.codex/skills/keystone-reader/scripts/keystone_session_title.py" --hook'
   ```
4. 파일이 없으면 `.codex/`와 최소 config를 만들 수 있다. 파일이 있으면 다른 table, key와
   comment를 보존하고 두 target만 create 또는 replace한다.
5. Invalid TOML, duplicate/conflicting `[tui]` 구조 또는 current bytes에서 안전한 최소 patch를
   만들 수 없으면 쓰지 않고 conflict를 보고한다.
6. 제목 표시 선택만으로 사용자 전역 `~/.codex/config.toml`, 다른 project, profile/provider/auth/
   permission/notification/telemetry key와 IntelliJ 자체 설정을 수정할 수 없다. 아래 별도 Git 실행
   승인 옵션을 사용자가 선택한 경우에만 해당 프로젝트의 명시된 세 승인 항목을 다룬다.
7. 이 integration은 프로젝트가 Codex에 의해 trusted일 때만 host에 적용될 수 있고 command hook에
   대한 일회성 신뢰 확인이 나타날 수 있음을 보고하며 Keystone initialized/ready 판정과 분리한다.


<!-- key: id=key.standard.skill.init.workflow refs=key.role.init key.role.author key.role.clarify key.topic.initialization -->
## Workflow

1. 상태와 document root 후보를 inspect한다.
2. 현재 지시와 우선순위로 안전하게 결정되는 초기 설정은 질문 없이 적용한다.
3. Document root 등 내장 초기 설정에 실제 선택지가 있으면 Init이 사용자에게 직접 묻는다.
4. Initialize/repair와 ready 프로젝트 Init 단독 호출은 현재 도구의 제목 선택을 복구하고 미결인 경우만 묻는다.
5. `configure`에서는 명시적으로 요청한 진입 안내 또는 optional integration만 처리하고 bootstrap state를
   변경하거나 scaffold를 보완하지 않는다.
6. 복수의 유효한 문서 채택·이동·대체 선택이나 프로젝트 의미 결정은 Clarify에 한 topic씩
   handoff한다.
7. `uninitialized`이면 고정 scaffold와 R000을 만들고 프로젝트 진입 안내를 적용한다.
8. `partial`이면 기존 파일을 보존하고 누락 scaffold만 repair한다.
9. Main의 일반 repository 조사에서 얻은 사실과 사용자 지시를 R000의 Author input evidence로
   연결한다.
10. 기준서 준비 방식을 먼저 확인하고 필요한 Connect 생성·연결과 추가 묶음 선택을 마친 뒤,
    Author에 새 기준서 draft 작성 또는 기존 기준서 적용 범위·로컬 진입점 확인을 handoff한다.
11. 필요한 User Decision이 해결되고 Author 문서가 검증되면 Main이 수락한다.
12. R000과 전체 최소 구조를 검증해 `ready`를 판정한다.
13. Init을 요구한 원래 skill과 요청, 중단 단계로 resume한다.

질문 수집을 특정 호스트의 내부 mode로 규정하지 않는다. 사용할 수 있는 호스트 질문 기능은
자연스럽게 활용하되, skill이 실행 mode를 전환하거나 활성화했다고 주장하지 않는다.

<!-- key: id=key.standard.skill.init.safety refs=key.role.init key.topic.initialization key.boundary.stop-condition -->
## 안전성과 idempotency

1. 반복 실행해도 동일한 유효 scaffold를 중복 생성하지 않는다.
2. 기존 파일을 무조건 덮어쓰지 않는다.
3. 사용자 또는 다른 agent 변경을 보존한다.
4. 고정 scaffold의 repair는 충돌 없는 누락 부분만 보완한다. 프로젝트 진입 안내의 추가·갱신은
   별도 쓰기 권한 절에 따라 승인된 관리 구역에 한정한다.
5. 기존 문서의 이동과 대규모 정규화를 자동 수행하지 않는다.
6. 생성 후 실제 파일과 link를 검증한 뒤에만 다음 상태를 판정한다.
7. 사용자 초기화 거부 시 파일을 생성하지 않는다.
8. Repair 중 기존 문서의 `created_at`을 현재 실행일로 덮어쓰거나 근거 없이 과거 날짜를
   추정하지 않는다.
9. Codex project integration은 explicit yes/request 없이 쓰지 않고 target key 밖의 config를
   보존한다.

<!-- key: id=key.standard.skill.init.clarify-boundary refs=key.role.init key.role.clarify key.topic.user-decision -->
## Clarify 경계

Init이 직접 묻는 항목은 document root처럼 초기화를 실행하기 위한 설정이다. Clarify는 다음과
같은 실제 사용자 결정만 다룬다.

1. 복수의 유효한 기준문서 root 중 권위 있는 하나의 선택
2. 기존 문서를 채택·이동·대체할지 결정
3. 프로젝트 목적, 범위, 정책, 용어, 권위 관계
4. 민감 정보 저장 또는 외부 공개처럼 사용자 권한이 필요한 선택

기본 metadata, 기본 파일명/index 구조, skill 역할, `standards/skills/**` 부재, 내부 handoff
payload는 Clarify topic이 아니다.

<!-- key: id=key.standard.skill.init.fail-soft refs=key.role.init key.topic.initialization -->
## Fail-soft

1. `inspect`는 어떤 상태에서도 파일을 수정하지 않는다.
2. `partial`은 단순 오류가 아니라 `repair` 가능한 상태다.
3. `conflicted`에서는 안전한 파일만 보존하고 충돌 대상을 덮어쓰지 않는다.
4. 사용자 결정을 기다리는 동안 원래 요청과 resume context를 잃지 않는다.
5. 검증 불가능 항목은 확정 오류와 구분해 보고한다.

<!-- key: id=key.standard.skill.init.scenarios refs=key.role.init key.topic.integration-verification key.topic.initialization -->
## 통합 시나리오

1. 빈 저장소에서 직접 Init
   - 기본 root `00_docs`, 고정 scaffold와 R000 생성, Author project standard draft, Main 검증과
     수락 후 `ready`, `standards/skills/**` 미생성
2. 빈 저장소에서 Author
   - Author가 미초기화를 detect하고 한 번 동의를 받은 뒤 Init handoff, 검증, 원래 Author
     요청 resume
3. 빈 저장소에서 Reader
   - 파일을 만들지 않고 partial orientation, 상태, 읽지 못한 Keystone context와 Init 제안
4. 부분 초기화
   - 기존 파일 보존, 충돌 없는 누락 scaffold만 repair, 불필요한 질문 없음
5. Document root 충돌
   - 임의 선택 없이 Clarify가 권위 있는 root 한 topic을 처리하고 Init resume
6. 프로젝트 내용의 사용자 결정
   - Init 또는 Author가 프로젝트 의미 불확실성을 발견하면 Clarify가 해당 topic 하나를
     처리하고 원래 작성 흐름 resume
7. 작업서나 graph evidence가 아직 적은 프로젝트
   - R000과 프로젝트 기준서로 작업 복구 가능, Linker/Coordinator 산출물 부재는 초기화 오류가
     아님
8. 프로젝트 로컬 스킬 기준서 없음
   - Reader, Author, Clarify, Linker, Coordinator, Init이 설치된 계약으로 정상 동작
9. 사용자 초기화 거부
   - 파일을 생성하지 않고 가능한 partial 결과, 현재 제한, 후속 Init 방법만 안내
10. 세션 제목 표시 opt-in
   - yes는 project-local target key만 create/replace하고 no는 config를 변경하지 않은 채
     initialization을 계속함
11. Ready 프로젝트의 명시적 configure
   - 자연어 활성화 요청을 동의로 사용해 같은 bounded write를 수행하고 bootstrap source와 상태는
     변경하지 않음
12. Invalid 또는 conflicting Codex project config
   - 파일을 덮어쓰거나 전체 재직렬화하지 않고 no-write conflict와 후속 수동 확인을 보고함

<!-- key: id=key.standard.skill.init.stop-condition refs=key.role.init key.topic.initialization key.boundary.stop-condition -->
## Stop condition

1. 복수 document root나 기존 파일 의미 충돌을 안전하게 해소할 수 없다.
2. 기존 문서를 덮어써야만 진행할 수 있다.
3. 사용자 지시와 설정이 충돌한다.
4. 프로젝트 의미에 영향을 주는 필수 User Decision이 해결되지 않았다.
5. 고정 scaffold·프로젝트 진입 안내·명시된 optional integration의 쓰기 권한 밖 변경이 필요하다.
6. 민감 정보 저장, 파괴적 이동 또는 외부 공개가 필요하다.

<!-- key: id=key.standard.skill.init.dependency-boundary refs=key.role.init key.topic.initialization key.topic.work-sequence -->
## Dependency boundary

Init은 fixed R000 scaffold에 project-specific dependency나 `work_gates`를 추정해 생성하지 않는다.
기존 scaffold의 dependency target이 missing/conflicted이면 덮어쓰거나 status를 바꾸지 않고
repair 후 Reader/Author/Main이 복구할 risk로 보고한다.

<!-- key: id=key.standard.skill.init.verification refs=key.role.init key.topic.verification key.topic.initialization -->
## Verification

1. `inspect`, `initialize`, `repair`의 쓰기 권한 차이가 명확해야 한다.
2. 같은 상태에서 재실행해도 기존 파일 의미가 보존되어야 한다.
3. 고정 scaffold와 Author project standard 책임이 분리되어야 한다.
4. 열두 통합 시나리오의 기대 동작을 이 계약만으로 설명할 수 있어야 한다.
5. Init 이후 원래 요청, skill과 resume 단계가 복구되어야 한다.
6. 소비 프로젝트 로컬 Init 기준서를 required input으로 요구하지 않아야 한다.
7. 새 scaffold의 `created_at`, pending approval과 결정일이 Bootstrap temporal metadata 기준과
   일치해야 하며, repair가 기존 날짜를 바꾸지 않아야 한다.
8. 제목 설정은 현재 도구의 프로젝트에만 적용한다. no는 거절 표식만 기록한다. 충돌·모호한 설정과 전역 파일은 보존한다.
9. 진입 안내의 파일 검증과 실제 새 세션에서 Keystone을 명시하지 않아도 관련 기준·작업으로
   연결되는 행동 검증을 구분한다. 정적 검사로 행동 성공을 대체하지 않는다.

<!-- key: id=key.standard.skill.init.context-readiness-boundary refs=key.role.init key.role.reader key.role.linker key.topic.work-recovery -->
## Context readiness 경계

1. Usable Keystone foundation이 있는 프로젝트의 session orientation과 cache/index readiness는
   Init mode가 아니라 Reader가 수행한다.
2. Init은 external Linker cache를 scaffold, repair 또는 source-of-truth로 만들지 않는다.
3. Initialization inspection 중 graph/index cache가 없거나 stale해도 foundation state를 낮추지
   않는다. Source documents와 recovery invariants만 initialization state를 결정한다.
4. Initialize/repair 뒤 필요한 첫 orientation은 Reader handoff로 남긴다. Repository artifact scan은
   해당 후속 요청에 필요할 때만 lazy하게 수행한다.

## R015-A 관리 흐름 연결

[관리 흐름·연결 점검](../../key-standard-management-review.md)의 역할·시점·상태 반영 계약을 따른다.
기존 질답 기록·사용자 결정·읽기 전용 경계는 유지한다.

<!-- key: id=key.standard.skill.init.connected-standards refs=key.standard.project.std-keystone-065 key.standard.project.std-keystone-066 key.standard.project.std-keystone-067 key.standard.bootstrap.connected-standards -->
## 외부 기준서 연결 준비

최초 initialize에서는 기준서 본문 생성이나 Author의 기준서 작성 handoff 전에 현재 문서·연결
설정·사용자의 명시적 선택을 확인한다. 유효한 기존 구성이나 이번 요청의 선택이 있으면 이를
안내하고 재사용하며, 미결인 경우에만 다음 질문을 한 가지씩 묻는다.

> 이 프로젝트의 목적과 범위는 내부 최상위 기준서에 둡니다. 그 아래에 적용할 기준서는 어떻게 준비할까요?
> 1. 프로젝트 내부에 새로 작성
> 2. 별도 GitHub 저장소에 새로 작성
> 3. 기존 GitHub 기준서 저장소 연결

내부 작성은 Init의 최소 기반 준비 후 Author로, 별도 생성은 Connect의 생성·연결 후 Author로,
기존 연결은 Connect의 복제·연결 후 Author의 적용 범위·진입점 확인으로 이어진다. 답변 전에는
내부 기준서를 기본값으로 생성하거나 원격 생성하지 않는다. 한 선택은 첫 기준 묶음의 준비
방식이며 다른 저장 유형을 배제하지 않는다. 첫 묶음의 선택과 필요한 정보가 정리되면 추가
기준서 연결 필요 여부를 한 번 묻고, 추가 선택이 있으면 해당 묶음만 같은 흐름으로 준비한다.
처음부터 복수 묶음이나 추가 없음이 명확하면 반복 질문하지 않는다.

선택과 다음 작업은 기존 초기화 작업 기록에 보존하며 새 전역 설정·상태 파일을 만들지 않는다.
재개·repair에서는 이미 결정된 준비 방식을 다시 묻지 않는다. inspect는 현재 구성을 보고할
뿐 설정 질답·쓰기 흐름을 시작하지 않는다. 기존 문서의 채택·이전·충돌은 Clarify 대상이며,
외부 전용 구성에 내부 중복 기준서를 생성하지 않는다. 저장 방식 선택은 구체적 원격 생성
대상·공개 범위 승인이나 기준서 내용 수락을 대신하지 않는다. 다른 초기화 질문과 동시에 묻지 않는다.

1. 승인된 initialize/configure 범위에서 기준 묶음의 원천·로컬 위치·역할·진입점·branch를 연결한다.
   이 절차는 고정 scaffold 생성과 구분되는 연결 준비 권한이다. inspect는 clone·설정 쓰기를 하지 않는다.
2. 누락 clone은 사용자 승인 후 준비하고, 기존 clone은 identity와 경로를 확인해 재사용한다.
   기존 파일·다른 remote·부분 clone과 충돌하면 덮어쓰지 않는다. 상위 Git의 외부 묶음 제외를
   설정·검증하되 이미 추적한 파일을 자동 제거·이전하지 않는다. 외부 기준 원문은 Author가 다룬다.
3. Author가 프로젝트 내부의 유일한 최상위 기준서에 목적과 위임 범위를 작성한다. 새 기준서를
   만들 때마다 전체 또는 지정 범위를 묻고 명시된 답은 재사용한다. 인덱스에 범위와 로컬 진입점을
   기재한다. 기존 외부 전용 원문을 보존하며 연결 실패·거절은 해당 범위와 재개 방법을 보고한다.
4. 브라우저 인증·OS 보안 저장소 요구는 STD-KEYSTONE-067을 따른다. 설치·인증·전역 설정 변경은
   연결 목록 등록만으로 승인되지 않는다. 실제 Git과 PR API 인증의 성공 근거를 구분한다.
5. 프로젝트 진입 안내의 관련 기준 확인에는 STD-KEYSTONE-066의 Step 시작·재개·수정 직전 확인을
   포함한다. Main 직접 실행도 적용되도록 안내하되 기존 사용자 구역과 승인 경계는 유지한다.
6. 검증은 하위 기준의 다섯 저장 조합, 누락/기존 clone, 경로·remote 충돌, 추적 제외, 내부 최상위에서 외부 원문으로 이어지는 ready,
   사용자 구역 보존·반복 적용, 양 OS 보안 보관과 실제 호스트 확인 행동을 구분해 수행한다.

외부 기준서 생성·연결·가져오기·원격 제출은 `keystone-connect`의 생명주기 계약
(STD-KEYSTONE-068)을 사용한다. 원래 작업·승인 범위·재개 지점을 보존하고 완료 후 복귀하며,
사용자에게 별도 스킬 호출을 반복 요구하지 않는다. 기존 내용 작성·수락 책임은 유지한다.

## 요청 의도별 진입과 현재 설정 목록 (2026-11-20)

1. Init 호출 자체를 항상 신규 초기화로 해석하지 않는다. 사용자 요청의 목적과 현재 최소
   문서·설정·복구 상태를 먼저 확인한다. 코드 전체나 기준서 전문을 기본 탐색하지 않는다.
2. 미초기화는 현재 설정 목록 없이 최초 설정으로 진행한다. 중단된 bootstrapping/partial은
   기존 선택과 원래 요청을 복구하여 남은 단계부터 이어간다. 실제 충돌은 별도 결정 대상으로 둔다.
   최초 설정에서는 문서 루트와 사용자의 운영 방식이 정해지는 즉시 관리 상태의 `review.mode`를
   확인한다. 값이 없으면 중단·완료를 알리기 전에 `review configure`로 저장하고 다시 읽는다.
   중단된 최초 설정을 재개할 때도 작업 기록에 남은 선택을 사용한다. 값이 같으면 쓰기를 생략하고, 충돌하면 한 번
   확인한다. 저장 실패는 미완료로 기록한다. 단순 조회와 기존 프로젝트의 무관한 복구에서는
   기록과 실제 설정의 차이만 알리고 상태 파일이나 managed 전환 표식을 생성하지 않는다.
3. 초기화 완료 프로젝트에서 Init만 호출하거나, 요청 목적이 불명확하거나, 변경할 항목을 고르려는 경우
   번호별 `항목: 실제 값`과 바로 다음 줄의 짧은 설명으로 현재 설정 목록을 보여준다.
   이 메뉴에서만 마지막에 변경할 번호 또는 원하는 작업을 묻는다. “현재 설정을 보여 주세요”와
   “현재 설정만 보여 주세요”는 모두 조회 요청이다. 요청한 값을 보여주고 추가 질문 없이 끝낸다.
   확인 불가한 값은 미확인으로 표시하며,
   설정된 remote/branch와 실제 연결·원문 준비·원격 최신 여부를 구분한다.
   **ready 프로젝트의 직접 단독 호출**에서는 메뉴 표시 전에 실제 문서 루트로 설치본의 안내를
   생성해 현재 도구의 지침 파일에 있는 관리 구역과 비교한다. 누락된 구역을 추가하고 오래된 구역을
   교체하여 폐기 문구도 제거한다. 실제 변경을 확인한 경우에만 선택 질문 앞에 달라진 내용을 짧게 덧붙인다.
   일치하면 지침 파일 쓰기와 최신·무변경 안내를 생략한다. 현재 도구의 제목 선택이 미결이면 메뉴 전에 한 번 묻고, 이미 선택했으면 바로 기존 설정 메뉴를 표시한다.
   표식이나 사용자 지침이 충돌하면 파일을 보존하고 확인이 필요한 이유를 표시한다.
   명시적 설정 조회, 변경 메뉴 요청 및 다른 작업의 handoff에는 이 자동 갱신을 적용하지 않는다.
4. 목적이 명확하면 목록을 생략한다. 설정 변경은 명시한 항목만 configure/해당 소유 경로로,
   누락 기반은 repair로, 기준서 연결은 Connect로, 단순 확인은 inspect로 처리한다.
5. “코드에 맞춰 기준서를 다시 작성”은 bootstrap repair가 아니다. Main/Reader가 관련 코드·
   기준서 차이를 조사하고 Author가 승인 범위의 문서를 수정한다. 구현이 더 최근이라는 이유만으로
   기준의 권위를 바꾸거나 전체 재생성하지 않는다. 실제 의미 선택은 Clarify로 한 가지씩 묻는다.
6. 외부 연결이 필요하면 Init 경로에서도 Connect SKILL과 공통 설치/실행 경계 절차를 실제로
   읽고 적용한다. helper 실패를 사용자 수동 명령 요청으로 즉시 종료하지 않는다. missing tool은
   도구 준비로, 승인 가능한 호스트 제한은 구체 작업 승인으로 이어가고 원래 Init으로 복귀한다.
7. 네트워크·홈 쓰기 실패만으로 권한 확대 불가를 단정하지 않는다. 현재 호스트 정책의 명시적
   금지, 승인 기능 부재 또는 실제 거부를 확인한 경우에 수동 대안을 제시하며 그 근거를 설명한다.
   다른 세션 실패를 현재 정책으로 재사용하지 않는다. 선택적 제목 기능 실패는 독립적으로 기록한다.

## Git 준비와 프로젝트 실행 승인 옵션 (2026-11-20)

실행 환경별 복구(2026-11-23): 권한 요청 경로가 없으면 확인된 실행 화면에 맞춰 CLI의
`/permissions`, ChatGPT 앱의 대화 권한 메뉴, IDE 연동의 실행 모드를 안내한다. IDE 터미널과
IDE AI 채팅, 로컬 실행과 cloud 실행을 구분하며 `source` 값만으로 화면을 확정하지 않는다.
환경이 미확인이고 안내에 필요할 때만 한 번 질문한다. 사용자가 권한 모드를 선택하며 AI가
자기 권한을 대신 승인하지 않는다. 메뉴 부재·이미 선택된 모드·변경 후 동일 차단은 반복 안내
대신 제품 버전·연동·관리 정책 진단으로 전환한다. 변경 응답 뒤 실제 권한을 재확인하고 보존한
R000 작업부터 이어간다. 터미널 직접 실행은 사용자가 선택한 대안이며 기본 안내가 아니다.

최초 config 생성은 권한 요청의 선행 조건이 아니다. 명령 실행 승인과 별도 `request_permissions`
도구 제공 여부·정책을 각각 확인한다. `sandbox_approval: false`만으로 모든 요청이 금지됐다고
판단하지 않으며 `request_permissions: true`만으로 도구 제공을 확정하지 않는다. 승인된 config
생성에 필요한 경로 권한을 요청하고 실제 반환된 범위·기간 안에서 쓰기를 수행한다. 명시적
거부를 다른 경로로 우회하지 않는다. 수동 안내는 허용 경로 부재·거부·부분 승인·승인 후 실패를
구분해 근거와 재개 지점을 제시한다.

Init과 Connect는 동일한 공통 계약으로 필요한 도구, 작업 Git 저장소, OS 인증 재사용,
원격/branch 및 Git 작업에 필요한 실행 승인 설정을 준비한다. 내부 전용 프로젝트나 단순
inspect에서 필요 없는 도구 설치·로그인·승인 설정 질문을 강제하지 않는다. 기존 설정을
재사용하고 최초 설정은 필요한 질문만, ready/목적 불명확은 현재 설정 목록에서 접근한다.

외부 기준서 선택 직후에는 현재 세션의 실제 권한·승인 기능 확인 → 필요한 설정 준비 또는
차단 원인 확인 → 도구 발견·실행 확인과 필요한 설치 → 인증 → 연결 순서를 적용한다.
Init 앞부분에서 외부 연결 여부가 정해지지 않았어도 실제 연결 진입 전에 이 준비를 완료한다.
이미 승인 가능한 환경은 설정 파일 생성·재시작을 강제하지 않는다. 설정 변경에 의존하는
작업은 파일 작성만으로 진행하지 않고 새 세션의 실제 권한을 확인한다. 중단 시 기존 진행
기록에 완료 단계·차단 근거·기존 선택·다음 행동을 남기며 독립적인 로컬 작업은 계속한다.

사용자가 선택한 경우 `.codex/config.toml`의 top-level `approval_policy`, `approvals_reviewer`,
`sandbox_mode`만 변경하는 별도 configure 권한을 둔다. 제안 값은 각각 `on-request`, `user`,
`workspace-write`이며, 실제 현재 값·제안 값·대상 파일·효과를 보여준 뒤 동의를 받는다.
이 설정은 Keystone만이 아니라 그 프로젝트의 다른 Codex 작업에도 영향을 준다는 점을 알린다.
제목 표시 동의·도구 설치 동의·GitHub 로그인 동의와 혼합하지 않는다. 기존 granular 정책이나
다른 값이 있으면 그 차이와 바뀌는 승인 범위를 명시하고 묵시적으로 덮어쓰지 않는다.

TOML을 검증하고 최신 바이트를 재확인하여 정확한 항목만 수정한다. top-level 값을 기존 table
뒤에 잘못 추가하지 않으며 granular table/inline 표현 전환 시 중복 구조를 남기지 않는다.
안전한 최소 patch가 불가능하거나 TOML이 잘못됐으면 수정하지 않는다. 다른 설정·주석은 보존한다.
전역 config·관리 정책·trust 등록·호스트 override·network_access·writable_roots·위험한 전체 접근
설정은 이 옵션의 범위 밖이다. 상위 강제 정책을 우회하거나 현재 세션 권한을 자동 변경하지 않는다.

작성 성공과 실제 적용 성공을 구분한다. 프로젝트 신뢰와 새 세션의 실제 적용 정책을 확인하며,
호스트/관리 정책이 막으면 정확한 제한 근거와 사용자가 조정할 위치를 설명한다. `.codex` 쓰기도
현재 호스트 승인 범위를 따라야 하며 막힌 상태에서 파일을 수정해 자기 권한을 높이지 않는다.
선택을 거절해도 가능한 로컬 작업은 유지한다. 커밋 identity가 필요하고 없으면 실제 값을 묻고
승인된 저장소 로컬 설정만 다루며 GitHub 로그인과 commit author를 같은 것으로 추정하지 않는다.
