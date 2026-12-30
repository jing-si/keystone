---
doc_type: progress
created_at: "2026-12-30"
document_lifecycle: active
approval: {state: accepted, accepted_at: "2026-12-30", accepted_by: main}
work_status: complete
work_ref: R032/r032-guidance
step_ref: R032/S04
key:
  id: key.work.r032.guidance.progress.host-guidance-standard
  refs: [key.work.r032.guidance.order, key.standard.project.std-keystone-050, key.standard.bootstrap, key.standard.skill.init]
---

# R032/S04 지침 파일별 쓰기 범위 정리

2026-12-30 [작업서](key-work-guidance.md)의 도구별 쓰기 범위와 세 기준서를 대조했다.
원격 main은 `99a33c3`, 로컬 HEAD는 `686ed5a`이며 열린 PR은 없었다.
기존 작업 트리의 R030 승인 절차와 Talk 관련 변경을 포함한 판본에서 시작했다.

## 기준 대조 결과

[프로젝트 기준 §050](../../../standards/01_key-project-standard.md)은 문서 루트 해석과 안내 생성을
공유하고 호출한 도구의 파일만 관리하도록 정했다. [Bootstrap 기준](../../../standards/bootstrap/key-standard-bootstrap.md)은
지침 파일이나 관리 구역 누락과 재초기화 판단을 분리했다.
[Init 기준](../../../standards/skills/init/key-standard-init.md#프로젝트-진입-안내-쓰기-권한)에 따라
아래 사례에서 허용되는 쓰기를 대조했다.

| 사례 | 기준에 따른 처리 |
|---|---|
| 최초 초기화, 기존 프로젝트의 Init 단독 호출, 명시적 안내 갱신 | Codex는 루트 `AGENTS.md`, Claude Code는 루트 `CLAUDE.md`만 관리한다. 상대 파일이 이미 있어도 대상을 바꾸지 않는다. |
| 사용자 지침만 있거나 관리 구역이 오래됨 | 구역을 추가하거나 교체하고 다른 바이트와 줄바꿈을 보존한다. 내용이 같으면 쓰지 않는다. |
| 설정 조회, Reader 조회, 복구 | 조회는 항상 읽기 전용이다. 복구는 안내 갱신이 승인 범위에 포함된 경우에만 해당 구역을 보완한다. |
| 이전 Claude용 `AGENTS.md` 또는 기존 `@AGENTS.md` 참조 | 자동 이전·삭제나 참조 추가 없이 기존 내용을 보존한다. 함께 읽히는 지침의 중복과 충돌을 검토한다. |
| 미리보기 이후 도구·경로·원본 변경 | 기존 검토 결과를 재사용하지 않고 다시 검토한다. |
| 모호한 표식, 대상 심볼릭 링크, 두 경로가 같은 파일, 사용자 지침 충돌 | 쓰기를 보류하고 원인을 알린다. |

두 도구의 새 안내와 갱신 안내 모두 [R030에서 수락한 절차](../../r030-code-edit-work-orders/project-guidance/key-progress-approval-verification.md)를 따른다.
검토 결과 작업서 보완이 필요하고 구현 요청이 없으면 문서 반영만 묻는다. 그 질문에 동의하면
승인한 문서만 수정하고 보고 후 멈춘다. §062의 기존 판단 기준은 유지했다.

## R031과의 관계 및 S05 인계

[R031/S02](../../r031-skill-host-compatibility/compatibility/key-progress.md)에서 Claude Code가
`AGENTS.md`를 읽은 기록은 당시 설치본의 검증 이력으로 보존했다.
[R031/S03·S04](../../r031-skill-host-compatibility/compatibility/key-work-compatibility.md)는
Claude 패키지의 진입점 연결과 실제 스킬 동작을 다룬다. R032는 그중 Init의 대상 파일 선택과
도구별 보존·로딩을 검증한다. R031의 진행 상태, 세션 제목 선택과 훅은 변경하지 않았다.

현재 [공통 생성기](../../../../skills/keystone-init/scripts/project_guidance.py)는 대상을
`AGENTS.md`로 고정한다. [공통 Init](../../../../skills/keystone-init/SKILL.md)과
[Claude 진입 지침](../../../../hosts/claude-code/skills/keystone-init.md),
[Claude 설치 안내](../../../../hosts/claude-code/README.md) 및
[설치 검사](../../../../hosts/claude-code/tests/test_install.py)도 이 전제를 사용한다.
S05에서 이 경로들을 함께 대조하고, S06에서 파일 갱신과 실제 새 세션 로딩을 별도로 확인한다.

## 검증과 수락

Main은 세 기준과 위 사례를 대조하고 S04를 수락했다. 관련 검사 89건과 대상 39개 파일의
연결 검증을 통과했다. 착수 시 Author와 Reader가 R031/S03과 R032/S04를 함께 복구했다.
이번 검증은 기준서 정합성에 한정한다. 도구별 파일 선택 구현과 실제 동작 검증은 남아 있다.
