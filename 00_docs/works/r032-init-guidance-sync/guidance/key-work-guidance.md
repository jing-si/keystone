---
doc_type: work_order
created_at: "2026-12-04"
document_lifecycle: active
approval: {state: pending}
key:
  id: key.work.r032.guidance.order
  defined_steps: [S01, S02, S03, S04, S05, S06]
  refs: [key.work.round.r032.index, key.standard.project.std-keystone-050, key.standard.bootstrap, key.standard.skill.init, key.work.r031.compatibility.order, key.work.r030.guidance.order]
---

# R032 프로젝트 지침 자동 갱신 작업서

2026-12-04 사용자가 관리 구역 갱신, 기준서·작업서 개정 및 구현·검증을 승인했다.
일치할 때에는 별도 안내 없이 기존 현재 설정 화면을 유지한다.

| Step | 작업 | 완료 조건 |
|---|---|---|
| S01 | 프로젝트 기준 §050, Bootstrap, Init의 쓰기 권한과 요청별 진입 기준을 맞춘다. | 단독 호출·명시적 조회·충돌의 권한과 출력 차이를 대조해 Main이 수락한 뒤 S02를 시작한다. |
| S02 | 설치용 Init 지침과 기존 안내 비교 도구에 단독 호출 경로를 반영한다. | 누락·구버전이면 관리 구역만 갱신하고 변경 요약을 표시한다. 최신이면 파일 쓰기와 상태 알림이 없다. 명시적 조회는 구버전에서도 읽기만 한다. |
| S03 | 실행 결과와 문서 연결을 검토한다. | 설정 화면, 조회, 반복 적용, 충돌, 구역 밖 보존을 점검하고 기준·작업서·구현 연결을 확인한다. |

[Init 기준](../../../standards/skills/init/key-standard-init.md) · [진행 기록](key-progress.md)

## 2026-12-30 후속 계획 · 도구별 프로젝트 지침 관리

최초 초기화와 기존 프로젝트의 Init 단독 호출에서 **호출한 도구의 프로젝트 지침 파일만**
생성·갱신한다. 두 도구는 Keystone 안내를 만드는 로직과 실제 문서 루트 해석을 공유한다.
기존 S01~S03의 수락 이력은 유지한다. 이번 승인은 후속 계획 작성까지이며 실행은 별도 요청 후 시작한다.

| 호출한 도구 | 프로젝트 루트에서 관리할 파일 | 이 호출에서 생성·수정·삭제하지 않는 파일 |
|---|---|---|
| Codex `$keystone-init` | `AGENTS.md` | `CLAUDE.md` |
| Claude Code `/keystone-init` | `CLAUDE.md` | `AGENTS.md` |

### R032/S04 지침 파일별 쓰기 범위 정리

- [프로젝트 기준 §050](../../../standards/01_key-project-standard.md),
  [Bootstrap 기준](../../../standards/bootstrap/key-standard-bootstrap.md)과
  [Init 기준](../../../standards/skills/init/key-standard-init.md)에서 `AGENTS.md`로 고정된 대상과
  요청별 쓰기 권한을 대조하고 위 표에 맞게 정리한다. 명시적 지침 갱신에도 같은 경계를 적용한다.
  설정 조회·Reader 조회는 읽기 전용이고, 안내 누락만으로 기존 프로젝트를 재초기화하지 않는다.
- [R031/S02의 기존 검증](../../r031-skill-host-compatibility/compatibility/key-progress.md)은
  Claude Code가 `AGENTS.md`를 읽은 당시 결과로 보존한다. [R031/S03·S04](../../r031-skill-host-compatibility/compatibility/key-work-compatibility.md)와
  겹치는 Claude용 진입 지침·설치 검사 범위를 확인한다. 세션 제목 설정과 훅은 이번 변경에서 제외한다.
- [R030의 작업서 우선 승인 절차](../../r030-code-edit-work-orders/project-guidance/key-work-project-guidance.md)가
  양쪽 안내에 유지되는지 확인한다. 도구별 대상, 기존 지침 보존과 충돌 시 중단 조건을 기준서와
  대조해 진행 기록에 남긴다. Main이 S04 결과를 검증·수락한 뒤 S05를 시작한다.

### R032/S05 공통 생성기와 도구별 Init 진입점 반영

- [공통 Init](../../../../skills/keystone-init/SKILL.md), [안내 생성기](../../../../skills/keystone-init/scripts/project_guidance.py),
  [Claude용 Init](../../../../hosts/claude-code/skills/keystone-init.md)과 관련 설치 안내·검사를 맞춘다.
  파일 존재 여부로 도구를 추정하지 않는다. 미리보기와 실제 적용은 같은 도구·경로·검토한 원본을 사용한다.
- 대상이 없으면 최소 파일을 만들고, 있으면 Keystone 관리 구역만 추가·교체한다. 구역 밖의 사용자
  지침과 줄바꿈은 보존한다. 이전 Claude용 Init이 남긴 `AGENTS.md`도 자동 이전·삭제하지 않는다.
  `@AGENTS.md` 참조를 자동으로 추가하거나 기존 참조를 임의로 제거하지 않는다.
- 표식 오류, 사용자 지침과의 충돌, 두 경로가 같은 파일을 가리키는 경우 등 안전한 갱신이 어려우면
  쓰기 전에 멈추고 원인을 알린다. 변경 전 실패와 수정 후 통과를 관련 회귀 검사로 확인하고
  설치본별 생성·갱신 결과를 기록한다.

### R032/S06 독립 세션 검증과 연결 점검

| 검증 조건 | 완료 기준 |
|---|---|
| 각 도구의 최초 초기화와 기존 프로젝트의 Init 단독 호출 | 대상 없음·사용자 지침만 있음·구버전·최신 상태를 구분한다. 필요한 관리 구역만 바꾸고 재실행 시 중복과 불필요한 쓰기가 없다. |
| 같은 프로젝트에서 Codex → Claude Code, Claude Code → Codex 순으로 실행 | 각 호출 전후 두 파일의 존재 여부·내용·수정 시각을 대조한다. 상대 파일과 관리 구역 밖의 내용은 그대로다. |
| 명시적 설정 조회, 불완전한 표식, 연결된 파일과 기존 `@AGENTS.md` 참조 | 조회와 충돌 시 파일이 보존된다. 기존 참조가 있을 때 중복 로딩 여부와 충돌 처리 결과를 기록한다. |
| 도구별 새 세션에서 일반 요청으로 동작 확인 | 이전 대화나 저장된 메모리, 지침 열람을 유도하는 요청 없이 실제 로딩된 파일과 첫 승인 질문을 확인한다. 작업서 보완에만 동의하면 문서 반영 후 멈추는지 대조한다. |

파일 생성·갱신 검사와 실제 세션 로딩 결과를 도구별로 구분한다. 실행할 수 없거나 로딩 근거가
없는 경우 미검증으로 남긴다. 기준서·작업서·설치본·회귀 검사와 실제 관찰 결과의 연결을 점검하고
Work State와 함께 Main의 수락 근거를 진행 기록에 남긴다.
