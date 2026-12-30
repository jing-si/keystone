# Claude Code용 Keystone

저장소 루트에서 `python3 hosts/claude-code/install.py`를 실행한 뒤 새 Claude Code 세션을 연다. macOS·Linux와 Python 3.9 이상을 지원한다. 같은 명령으로 갱신한다.

| 위치 | 관리 대상 |
|---|---|
| `hosts/claude-code/skills/keystone-*.md` | Claude에서 각 역할이 사용할 도구, 권한과 인계 방식 |
| 저장소의 `skills/keystone-*/` | 공통 역할 계약, 참조 문서와 Python 스크립트 원천 |
| `~/.claude/skills/keystone-*/SKILL.md` | Claude가 발견하는 11개 진입점. 각 패키지에 CONTRACT.md와 필요한 실행 파일이 함께 설치된다 |
| `~/.claude/keystone-packages/current` | 설치기가 11개 역할을 모아 전환하는 배포본 |
| `~/.claude/cache/keystone/` | Linker가 저장소별로 재생성하는 개인 캐시 |

`CLAUDE_CONFIG_DIR`를 지정하면 설치기와 Linker가 해당 Claude 설정 디렉터리를 사용한다. 설치기가 관리하는 패키지의 수정은 저장소 원천에 반영한 뒤 재설치한다. 이미 같은 이름의 다른 스킬이 있으면 설치기가 충돌 경로를 표시하고 중단한다. 실패 원인을 해소한 뒤 같은 명령으로 재시도한다. 설치 후에는 원천 저장소와 Codex CLI 없이 실행할 수 있다.

새 세션에서 `/keystone-reader`로 현재 Round를 조회한다. 나머지 진입점은 `/keystone-init`, `/keystone-clarify`, `/keystone-author`, `/keystone-linker`, `/keystone-coordinator`, `/keystone-ideas`, `/keystone-connect`, `/keystone-discuss`, `/keystone-mission`, `/keystone-orchestration`이다. 독립 세션 간 연락은 호스트의 허용된 전송·회신 경로가 확인된 경우에만 사용한다.

### 프로젝트 지침 파일

Claude Code에서 `/keystone-init`으로 처음 초기화하거나 기존 프로젝트에서 명령만 다시 실행하면
프로젝트 루트 `CLAUDE.md`의 Keystone 관리 구역을 생성·갱신한다. 관리 구역 밖의 사용자 지침은
보존하고, 설정만 조회하거나 내용이 같을 때는 지침 파일을 수정하지 않는다.

Codex는 같은 프로젝트에서 `AGENTS.md`를 관리한다. Claude Code는 이전 설치본이 만든
`AGENTS.md`도 그대로 둔다. 기존 `@AGENTS.md` 참조는 보존하며 자동으로 추가하지 않는다.
두 파일이 같은 파일을 가리키거나 사용자 지침이 충돌하면 쓰기를 보류한다.
새 세션에서 `/context all`의 Memory files 목록으로 [실제로 읽은 지침](https://code.claude.com/docs/en/memory#troubleshoot-memory-issues)을
확인한다. 두 파일이 함께 로드되면 중복과 충돌도 확인한다.

Round 선택은 대화에서 처리한다. Codex 제목 훅과 권한 설정 메뉴는 Claude 배포에서 사용하지 않는다. Claude의 기본 권한 확인을 따르며 위임은 승인된 범위에 한한다. [Claude Code 스킬 문서](https://code.claude.com/docs/en/skills)

### Round를 세션 이름으로 표시하기

신규·복구 또는 기존 프로젝트에서 `/keystone-init`을 실행하면 이 프로젝트의 Claude 제목 설정이 미결일 때 한 번 묻는다. `yes`는 Claude 훅을 켜고, `no`는 Claude의 거절만 기억한다. 나중에 “Keystone 세션 제목 표시를 켜줘”라고 요청해 변경할 수 있다. 같은 프로젝트에서 Codex Init도 자신의 선택을 별도로 확인한다.

설치할 때 바로 활성화하려면 소비 프로젝트 경로를 지정한다. 문서 루트가 `00_docs`와 다르면 `--document-root project-docs`처럼 함께 지정한다.

```sh
python3 hosts/claude-code/install.py --title-project /path/to/project
```

설치기는 프로젝트의 `.claude/settings.local.json`에 `UserPromptSubmit` 훅을 병합한다. 같은 명령을 반복해도 기존 훅과 권한 설정을 보존한다. 훅은 Claude Code 2.1.94 이상에서 동작한다. 신뢰한 프로젝트의 새 세션에서 다음과 같이 확인할 수 있다. [Claude Code 훅 문서](https://code.claude.com/docs/en/hooks#userpromptsubmit)

- `R031 세션 제목 작업을 진행하죠` → 선택 가능한 R031이 있으면 세션 이름이 `R031:세션제목`이 된다.
- `/keystone-reader`로 목록을 본 뒤 다음 메시지로 `R031-A`를 선택하면 해당 하위 Round 제목에서 주제를 가져온다. 주제는 단어 경계를 우선해 5자까지 표시한다.
- 상태 질문, 여러 Round를 언급한 요청, 현재 후보에 없는 Round는 이름을 유지한다. 훅 입력에 기존 사용자 지정 제목이 있으면 보존한다. 직접 바꾸려면 `/rename R031:새주제`를 사용한다.
