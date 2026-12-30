---
doc_type: progress
created_at: "2026-12-30"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-30", accepted_by: main}
work_status: complete
work_ref: R032/r032-guidance
step_ref: R032/S05
key:
  id: key.work.r032.guidance.progress.host-guidance
  refs: [key.work.r032.guidance.order, key.work.r032.guidance.progress.host-guidance-standard, key.runtime.project-guidance, key.test.project-guidance]
---

# R032/S05 공통 생성기와 도구별 Init 진입점 반영

2026-12-30 [작업서](key-work-guidance.md)와 [S04 수락 기록](key-progress-host-guidance-standard.md)을
대조했다. 원격 main은 `99a33c3`, 로컬 HEAD는 `686ed5a`이며 열린 PR은 없었다.
R030의 승인 절차와 기존 미커밋 변경을 포함한 로컬 판본에서 시작했다.

## 구현 범위

- [공통 생성기](../../../../skills/keystone-init/scripts/project_guidance.py)는 도구별로 프로젝트 루트의
  파일 하나를 선택한다. Codex는 기존 진입점으로 `AGENTS.md`를 관리한다.
  [Claude 설치기](../../../../hosts/claude-code/install.py)는 공통 코드를 `project_guidance_core.py`로
  패키징하고 [Claude 전용 진입점](../../../../hosts/claude-code/claude_project_guidance.py)을
  `scripts/project_guidance.py`에 둔다. 이 진입점은 `CLAUDE.md`만 대상으로 삼는다.
  두 설치본은 같은 문서 루트와 공통 안내 생성 로직을 사용한다.
- 미리보기의 `summary.baseline`에 도구별 대상의 절대 경로, 원본과 적용 예정 내용을 반영했다.
  다른 도구·프로젝트·제안의 값이나 이전 버전에서 받은 값으로 적용하면 `stale_baseline`을
  반환하므로 새로 검토해야 한다. 대상이 심볼릭 링크이거나 두 파일이 연결돼 한쪽 변경이 다른 쪽에
  영향을 주는 경우 미리보기와 적용에서 `unsafe_target`으로 중단한다.
- [공통 Init](../../../../skills/keystone-init/SKILL.md),
  [Claude용 Init](../../../../hosts/claude-code/skills/keystone-init.md)과
  [설치 안내](../../../../hosts/claude-code/README.md)에 대상 확인과 사용자 지침 보존 원칙을 반영했다.
  예전 `AGENTS.md`를 옮기거나 지우지 않는다. 기존 `@AGENTS.md` 참조는 보존하고 새로 추가하지 않는다.
  함께 읽힐 지침의 의미 충돌은 적용 전에 Init이 검토한다.

## 검증과 수락

수정 전 [공통 검사](../../../../skills/tests/test_project_guidance.py)와
[Claude 설치 검사](../../../../hosts/claude-code/tests/test_install.py)에서 Claude 설치본이
신규·기존 프로젝트 모두 `AGENTS.md`를 선택했다. 두 파일이 모두 없거나 원본이 같으면 검토한
대상과 다른 파일에 적용할 수 있었고, 두 파일이 연결된 경우에도 쓰기를 차단하지 못했다.

수정 후 두 설치기를 임시 경로에서 실행했다. Codex 먼저, Claude Code 먼저 두 순서로
파일 없음·사용자 지침만 있음·오래된 관리 구역이 있음 세 조건을 각 도구에서 확인했다.
총 12번의 갱신에서 대상만 바뀌었고 상대 파일의 존재 여부·내용·수정 시각은 그대로였다.
사용자 구역과 줄바꿈, 한글·공백이 있는 문서 루트, R030의 승인 안내가 보존됐다.
재적용은 모두 `no_change`였고 서로 다른 설치본의 미리보기 값은 적용되지 않았다.

Python 3.12에서 관련 검사 105건을 통과했다. 그중 공통 생성기 18건과 Claude 설치 12건은
Python 3.9에서도 통과했다. 수정한 Python 파일 5개의 컴파일과 공백 검사, 대상 파일 44개의
연결 검증을 통과했다. 착수 시 Author와 Reader 모두 R031/S03과 R032/S05를 복구했다.

Main이 S05를 수락했다. 실제 사용 중인 설치본과 소비 프로젝트는 변경하지 않았다.
새 세션의 지침 로딩, 중복 여부와 첫 승인 질문은 S06의 검증 범위다.
