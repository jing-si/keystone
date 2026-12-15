---
doc_type: progress
created_at: "2026-12-04"
document_lifecycle: active
work_status: in_progress
step_ref: R031/S03
approval: {state: pending}
work_ref: R031/r031-compatibility
key:
  id: key.work.r031.compatibility.progress
  refs: [key.work.r031.compatibility.order]
---

# R031 진행 기록

2026-12-04 사용자 요청으로 [작업서](key-work-compatibility.md)를 작성했다. 계획 상태이며 활성 Step은 없다. 같은 날 사용자 요청으로 이식·실행 검증 대상을 로컬 Claude Code로 한정했다. 실행 요청을 받으면 S01에서 기존 기준과 Claude Code 이식에 필요한 변경을 대조한다.

## 2026-12-08 · S01 기준 대조와 착수

사용자가 실행과 호스트별 폴더 분리를 요청했다. Main은 §053의 저장소 원천과 §062의 구현 전 검토 기준을 적용했다. 아래 조사와 Claude Code의 공식 지침 로딩 계약을 대조해 공통 기준 변경 없이 S01을 수락하고 S02에 착수했다. R030/S01~S03과 후속 S04~S05는 이미 수락됐다. R032에서 추가 수락한 ready 프로젝트의 Init 단독 호출 및 조회 전용 예외도 현재 기준에 포함한다.

| 스킬 | 유지할 입력·출력 및 승인 경계 | 호스트 연결과 검증 대상 |
|---|---|---|
| Init | §050 및 Init 기준에 따라 문서 루트·R000·관리 지침 구역을 초기화하거나 복구 | 기존 AGENTS.md 보존, 새 세션 지침 로딩. §063의 제목 훅은 Codex 전용 |
| Reader | §054·058·061에 따라 Work State와 작업서로 Round·의존성·Step을 읽기 전용 복구 | 세션 내 선택, 패키지 로컬 runtime, 기존·관리형 상태 비교 |
| Clarify | §060의 결정 질문·확정·철회 기록과 Author 인계 | Claude의 단일 질문과 중단 후 재개 |
| Author | 승인된 변경 범위에서 문서 및 진행 상태를 기록, §055 수용 권한 보존 | 호스트 간 동일 문서 루트와 상태 복구 |
| Linker | §057·059의 제한된 범위에서 원천을 읽고 연결 근거·미확인 항목 반환 | 저장소별 캐시를 Claude 전용 위치에서 재생성 |
| Coordinator | §054·055·062의 선행 조건, 실행 승인, 검증과 Main 수용 | 직접 실행 및 승인된 위임의 경계, 다음 세션 인계 |
| Ideas | §064에 따른 명시적 노트 작업, ID·사용자 선택 보존 | 패키지 내 ideas.py로 CRUD 검증 |
| Connect | §065~068에 따른 소유 저장소·승인·부분 성공과 재개 | Git/GCM과 Claude의 실제 권한 확인, 시험 원격 작업 별도 검증 |

설치기는 Claude 설정 디렉터리 안의 지정된 8개 패키지를 관리한다. Init이 쓰는 프로젝트 지침은 §050의 AGENTS.md 관리 구역이다. 공식 Claude Code 문서에 따르면 2.1.277 이상에서 해당 파일의 직접 로딩은 프로젝트의 CLAUDE.md 및 설정에 따라 달라진다. 필요한 프로젝트에서는 사용자가 CLAUDE.md에서 `@AGENTS.md`를 명시할 수 있다. 다른 지침 파일과 호스트 권한 설정을 자동 생성할 필요가 없다. [Claude Code 지침 로딩](https://code.claude.com/docs/en/memory#when-claude-code-reads-agentsmd) · [스킬 설치와 경로](https://code.claude.com/docs/en/skills)

## 2026-12-08 · S02 설치 검증, S03 직접 호출 검증 중

- 환경은 macOS, Python 3.9.6, 공식 npm 패키지의 Claude Code 2.1.337이다. 개인 설치는 `~/.claude/skills/keystone-*` 8개, 반복 시험은 별도의 임시 `CLAUDE_CONFIG_DIR`와 프로젝트를 사용했다. [Claude 전용 소스·설치 안내](../../../../hosts/claude-code/README.md) · [설치 회귀](../../../../hosts/claude-code/tests/test_install.py)
- S02는 신규 설치, 갱신, 전환 실패 후 기존 배포 유지·재시도, 기존 사용자 스킬과의 충돌, 사용자 지침 보존, 사용자 지정 문서 루트에 대한 관리 구역 재적용을 확인했다. Init helper가 생성한 AGENTS.md가 있는 독립 프로젝트에서 새 CLI 세션의 `/context`는 해당 파일을 Project Memory로, 8개 명령을 User Skills로 표시했다. Main이 이 설치 및 로딩 범위를 수락했다. 일반 요청의 첫 편집 판단은 S04 검증 범위다.
- S03은 Claude 전용 진입점, 공통 계약·참조와 스크립트 조립, 전용 Linker 캐시를 구현했다. 설치된 Init으로 지침을 작성·재계획했고 Linker로 실제 캐시 파일을 생성했다. Reader·Author·Coordinator·Connect의 CLI 진입점과 Ideas 조회도 독립 설정으로 실행했다.
- S03/S04 직접 호출 결과는 아래와 같다. 매번 새 `claude -p /keystone-… --verbose --output-format stream-json --no-session-persistence` 프로세스를 띄웠다. 8회 모두 초기화 이벤트에 8개 스킬이 있었고, 이후 `authentication_failed` 및 종료 코드 1을 반환했다. 개인 설정에서도 `claude auth status`가 미로그인을 반환했다. 모델이 지침을 이행한 것으로 판정한 항목은 0개다.

| 스킬 | 새 CLI에서 확인 | 로그인 후 관찰할 행동 |
|---|---|---|
| Init | 등록 확인, 모델 인증 대기 | 초기화·부분 복구와 일반 요청의 첫 편집 전 판단 |
| Reader | 등록 확인, 모델 인증 대기 | 기존·관리형 상태 및 차단 의존성의 읽기 전용 복구 |
| Clarify | 등록 확인, 모델 인증 대기 | 단일 질문, 확정·철회·미확정 결정 복구 |
| Author | 등록 확인, 모델 인증 대기 | 승인 범위의 문서 갱신과 수용 대기 보존 |
| Linker | 등록 확인, 모델 인증 대기 | 캐시 없는 제한 탐색과 근거 분류 |
| Coordinator | 등록 확인, 모델 인증 대기 | 승인된 실행·위임과 차단·최종 수용 구분 |
| Ideas | 등록 확인, 모델 인증 대기 | 새 세션 ID 조회와 수정·삭제, 유사 항목 처리 |
| Connect | 등록 확인, 모델 인증 대기 | 지정한 시험 원격에서 연결·제출·충돌 후 재개 |

호스트 설치 회귀 4개 및 Linker·Author·Coordinator·Reader·Ideas 기존 패키지 검사 548개가 통과했다. 공통 검사 302개 중 299개 통과, 1개 건너뜀, 2개 실패다. 두 실패 모두 변경 전 커밋 `7c224f8`의 독립 사본에서도 재현했다. R008 self-host 검사는 문서 전용 탐색에서 R030의 `key.runtime.project-guidance` 참조를 해석하지 못했고, release gate 검사는 임시 Git 디렉터리 정리 중 실패했다. 생성된 Work State 런타임은 원본과 일치한다.

**재개 지점**은 로그인된 Claude Code에서 S03 직접 호출과 S04의 일반 요청 시험을 실행하는 것이다. 격리 설정에서 시험할 때는 그 세션의 실제 인증도 별도로 확인한다. S05의 새 세션 인계·병행·실패 복구와 S06 최종 수용은 열려 있다. 외부 Connect 쓰기 시험에는 대상 저장소와 승인된 원격 작업 범위가 필요하다.

### Claude Code의 Round 세션 제목

프로젝트별로 `--title-project`를 지정하면 Claude용 Reader가 선택 가능한 Round를 확인하고 `UserPromptSubmit`의 `sessionTitle`로 `라운드:주제`를 설정한다. Codex와 Claude는 같은 Round 후보·원천 제목을 읽는다. [설치 및 활성화](../../../../hosts/claude-code/README.md)

Claude Code 2.1.337의 격리된 CLI 세션에서 직접 작업을 지정했을 때 `R031:세션제목`, Reader 호출 뒤 같은 세션에서 `R031`을 선택했을 때 `R031:알림설정`이 세션 기록에 남았다. 호스트 회귀 6개에서 하위 Round, 사용자 제목 보존, 조회·복수 후보 제외, 다른 세션과의 격리, 설정 충돌과 재설치를 확인했다. 로그인한 대화형 세션의 화면 표시는 후속 확인 항목이다.

### S07 · 2026-12-08 도구별 Init 제목 선택

사용자는 두 도구가 같은 질문을 하고 프로젝트별로 각자의 응답을 기억하는 변경을 승인했다. 기존 Codex 전용 §063과 Init 기준의 대상 파일·동의·재호출 범위를 대조했다. 기존 훅은 동의로 복구하고 명시적인 거절만 도구별 표식에 남기며, 조회 전용 호출을 유지하는 개정을 Main이 수락했다. S07 정합화를 마쳐 S03 제목 설정 구현을 재개한다.

Codex·Claude 개인 설치본을 갱신했다. 임시 프로젝트에서 두 설치본의 Init 보조 스크립트를 각각 독립 프로세스로 실행했다. Claude→Codex와 Codex→Claude 모두 첫 도구의 거절 후 두 번째 도구가 미결로 복구됐고, 두 번째의 활성화 후에도 첫 도구의 거절이 유지됐다. 이후 첫 도구의 명시적 활성화도 확인했다. 호스트 회귀에서는 양쪽 모두 수락하거나 거절하는 조합, 기존 사용자 설정 보존, 공통 질문 문구도 확인했다. 관련 검사 71개 통과, Python 3.9에 tomllib이 없어 TOML 파서 검사 1개 건너뜀. 실제 모델이 대화에서 질문을 출력하고 UI 제목이 바뀌는지는 이번 검사 범위에서 확인하지 못했다.
